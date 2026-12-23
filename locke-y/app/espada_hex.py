"""PokéHex de Pokelocke Sword: ver y cambiar el equipo de la partida guardada de Ryujinx, con contraseña.
Solo el equipo (ni cajas ni mochila) y sin cambiar de especie. Desplazamientos de PK8 según PKHeX."""
import hashlib
import hmac
import json
import os
import shutil
import struct

import comun
import espada
import juego
import online
import ryujinx

INICIAL = 'Admin123!'
tokens = set()


def _fichero():
    return comun.DATOS / 'pokehex_espada.json'


def _comprobar(clave):
    try:
        g = json.loads(_fichero().read_text(encoding='utf-8'))
    except (OSError, ValueError):
        g = None
    ok = (hmac.compare_digest(online._hash(str(clave or ''), g['sal']), g['hash']) if g
          else hmac.compare_digest(str(clave or '').encode(), INICIAL.encode()))
    if not ok:
        raise RuntimeError('Contraseña incorrecta')


def cambiar_clave(actual, nueva):
    _comprobar(actual)
    nueva = str(nueva or '')
    if len(nueva) < 4:
        raise RuntimeError('La contraseña nueva tiene que tener al menos 4 caracteres')
    sal = os.urandom(16).hex()
    _fichero().write_text(json.dumps({'sal': sal, 'hash': online._hash(nueva, sal)}), encoding='utf-8')
    tokens.clear()


def _json(nombre):
    f = comun.RECURSOS / 'espada' / 'datos_juego' / 'json' / f'{nombre}.json'
    return json.loads(f.read_text(encoding='utf-8'))


def experiencia(crecimiento, n):
    """Experiencia con la que se llega al nivel n en cada curva."""
    if n <= 1:
        return 0
    c = n ** 3
    if crecimiento == 'Rápido':
        return 4 * c // 5
    if crecimiento == 'Lento':
        return 5 * c // 4
    if crecimiento == 'Medio-lento':
        return 6 * c // 5 - 15 * n * n + 100 * n - 140
    if crecimiento == 'Errático':
        if n <= 50:
            return c * (100 - n) // 50
        if n <= 68:
            return c * (150 - n) // 100
        return c * ((1911 - 10 * n) // 3) // 500 if n <= 98 else c * (160 - n) // 100
    if crecimiento == 'Fluctuante':
        return c * ((n + 1) // 3 + 24 if n <= 15 else n + 14 if n <= 36 else n // 2 + 32) // 50
    return c                                                        # Medio-rápido


def estadisticas(base, ivs, evs, nivel, naturaleza, especie):
    """PS, Atq, Def, Vel, AtE, DfE (el orden de la partida)."""
    sube, baja = naturaleza // 5, naturaleza % 5
    r = []
    for k in range(6):
        v = (2 * base[k] + ivs[k] + evs[k] // 4) * nivel // 100
        if k == 0:
            r.append(1 if especie == 292 else v + nivel + 10)      # Shedinja
            continue
        v += 5
        if sube != baja and k - 1 == sube:
            v = v * 110 // 100
        elif sube != baja and k - 1 == baja:
            v = v * 90 // 100
        r.append(v)
    return r


def _trozos(claro, orden, cifrar):
    bloques = [claro[0x50 * k:0x50 * k + 0x50] for k in range(4)]
    if not cifrar:
        return b''.join(bloques[o] for o in orden)
    salida = [b''] * 4
    for k, o in enumerate(orden):
        salida[o] = bloques[k]
    return b''.join(salida)


def descifrar(c):
    ec = int.from_bytes(c[:4], 'little')
    orden = juego.ORDEN[juego.bloque_orden(ec)]
    return bytearray(c[:8] + _trozos(juego._xor(c[8:0x148], ec), orden, False) + juego._xor(c[0x148:], ec))


def cifrar(d):
    d = bytearray(d)
    struct.pack_into('<H', d, 6, sum(struct.unpack_from('<160H', d, 8)) & 0xFFFF)
    ec = int.from_bytes(d[:4], 'little')
    orden = juego.ORDEN[juego.bloque_orden(ec)]
    return bytes(d[:8]) + juego._xor(_trozos(bytes(d[8:0x148]), orden, True), ec) + juego._xor(bytes(d[0x148:]), ec)


def _u16(d, o):
    return struct.unpack_from('<H', d, o)[0]


def detalle(d):
    iv = struct.unpack_from('<I', d, 0x8C)[0]
    pid, tid, sid = struct.unpack_from('<I', d, 0x1C)[0], _u16(d, 0x0C), _u16(d, 0x0E)
    return {'especie': _u16(d, 8), 'mote': d[0x58:0x72].decode('utf-16-le', 'ignore').split('\0')[0],
            'nivel': d[0x148], 'naturaleza': d[0x21], 'objeto': _u16(d, 0x0A),
            'movimientos': [_u16(d, 0x72 + 2 * k) for k in range(4)], 'ivs': [iv >> 5 * k & 31 for k in range(6)],
            'evs': list(d[0x26:0x2C]), 'shiny': (pid >> 16 ^ pid & 0xFFFF ^ tid ^ sid) < 16,
            'ps': _u16(d, 0x8A), 'stats': [_u16(d, 0x14A + 2 * k) for k in range(6)], 'huevo': bool(iv >> 30 & 1)}


def aplicar(d, cambios, especies, pp):
    """Cambia un PK8 descifrado. especies: {(número, forma): ficha de pokemon.json}; pp: {movimiento: PP}."""
    antes = detalle(d)
    if antes['huevo']:
        raise RuntimeError('Un huevo sin abrir no se puede cambiar')

    def entero(v, lo, hi):
        v = int(v)
        if not lo <= v <= hi:
            raise RuntimeError(f'Valor fuera de rango: {v} (de {lo} a {hi})')
        return v
    ficha = especies.get((antes['especie'], d[0x24])) or especies[(antes['especie'], 0)]
    nivel = entero(cambios.get('nivel', antes['nivel']), 1, 100)
    nat = entero(cambios.get('naturaleza', antes['naturaleza']), 0, 24)
    ivs = [entero(v, 0, 31) for v in cambios.get('ivs', antes['ivs'])]
    evs = [entero(v, 0, 252) for v in cambios.get('evs', antes['evs'])]
    if len(ivs) != 6 or len(evs) != 6 or sum(evs) > 510:
        raise RuntimeError('Los EV no pueden sumar más de 510')
    if 'mote' in cambios and cambios['mote'] != antes['mote']:
        mote = str(cambios['mote']).strip()[:12]
        if not mote:
            raise RuntimeError('El mote no puede quedar vacío')
        d[0x58:0x72] = mote.encode('utf-16-le').ljust(26, b'\0')[:26]
        struct.pack_into('<I', d, 0x8C, struct.unpack_from('<I', d, 0x8C)[0] | 1 << 31)
    if 'objeto' in cambios:
        struct.pack_into('<H', d, 0x0A, entero(cambios['objeto'], 0, 0xFFFF))
    for k, m in enumerate(cambios.get('movimientos', [])[:4]):
        if int(m) != antes['movimientos'][k]:
            if int(m) and int(m) not in pp:
                raise RuntimeError('Movimiento no válido')
            struct.pack_into('<H', d, 0x72 + 2 * k, int(m))
            d[0x7A + k], d[0x7E + k] = pp.get(int(m), 0), 0
    if (nivel, nat, ivs, evs) != (antes['nivel'], antes['naturaleza'], antes['ivs'], antes['evs']):
        iv = struct.unpack_from('<I', d, 0x8C)[0] & 3 << 30
        struct.pack_into('<I', d, 0x8C, iv | sum(v << 5 * k for k, v in enumerate(ivs)))
        d[0x26:0x2C] = bytes(evs)
        d[0x21], d[0x148] = nat, nivel
        if nivel != antes['nivel']:
            struct.pack_into('<I', d, 0x10, experiencia(ficha['crecimiento'], nivel))
        base = [ficha['stats'][s] for s in ('ps', 'ataque', 'defensa', 'velocidad', 'at_esp', 'def_esp')]
        stats = estadisticas(base, ivs, evs, nivel, nat, antes['especie'])
        struct.pack_into('<6H', d, 0x14A, *stats)
        struct.pack_into('<H', d, 0x8A, max(0, min(stats[0], antes['ps'] + stats[0] - antes['stats'][0])) if antes['ps'] else 0)
    if 'shiny' in cambios and bool(cambios['shiny']) != antes['shiny']:
        lo = _u16(d, 0x1C)
        hi = lo ^ _u16(d, 0x0C) ^ _u16(d, 0x0E) if cambios['shiny'] else _u16(d, 0x1E) ^ 0x1000
        struct.pack_into('<H', d, 0x1E, hi)
    if cambios.get('curar'):
        struct.pack_into('<H', d, 0x8A, _u16(d, 0x14A))
        struct.pack_into('<I', d, 0x94, 0)                          # sin estados
        for k in range(4):
            d[0x7A + k] = pp.get(_u16(d, 0x72 + 2 * k), 0) * (5 + d[0x7E + k]) // 5
    return d


def _partida():
    p = ryujinx.portable()
    todas = [f for f in (p / 'bis' / 'user' / 'save').glob('*/*/main') if f.stat().st_size >= 0x100000] if p else []
    for f in sorted(todas, key=lambda f: f.stat().st_mtime, reverse=True):
        if espada.bloque_equipo(f.read_bytes()):
            return f
    raise RuntimeError('No encuentro ninguna partida de Espada guardada: guarda en el juego y ciérralo')


def equipo(f):
    b = espada.bloque_equipo(f.read_bytes())
    return [detalle(descifrar(b[k * espada.TAM_PK8:(k + 1) * espada.TAM_PK8])) for k in range(min(b[6 * espada.TAM_PK8], 6))]


def guardar(f, hueco, cambios, especies, pp):
    """Cambia el Pokémon del hueco en la partida buena y en su gemela (Ryujinx guarda 0/ y 1/)."""
    n, a = espada.TAM_PK8, hueco * espada.TAM_PK8
    viejo = espada.bloque_equipo(f.read_bytes())[a:a + n]
    nuevo = cifrar(aplicar(descifrar(viejo), cambios, especies, pp))
    for g in f.parent.parent.glob('*/main'):
        abierta = espada._abrir(g.read_bytes())
        bloque = abierta and espada.leer_bloque(abierta, espada.KPARTY)
        if not bloque or bloque[a:a + 4] != viejo[:4]:              # otro Pokémon en ese hueco: copia atrasada
            continue
        espada.poner_bloque(abierta, espada.KPARTY, bloque[:a] + nuevo + bloque[a + n:])
        shutil.copy2(g, g.with_suffix('.pokehex-antes'))
        g.write_bytes(espada.cerrar(abierta))


def accion(que, d):
    if que == 'entrar':
        _comprobar(d.get('clave'))
        token = os.urandom(20).hex()
        tokens.add(token)
        t = _json('textos')
        movs = _json('movimientos')
        return {'token': token, 'especies': t['especies'], 'naturalezas': t['naturalezas'], 'objetos': t['objetos'],
                'movimientos': [[m['id'], m['nombre']] for m in movs if m['usable_en_espada']]}
    if d.get('token') not in tokens:
        raise RuntimeError('Vuelve a entrar en el PokéHex')
    if que == 'clave':
        cambiar_clave(d.get('actual'), d.get('nueva'))
        return {'ok': True}
    if ryujinx.jugando():
        raise RuntimeError('Cierra el juego antes: si no, al guardar pisaría los cambios')
    f = _partida()
    if que == 'pokemon':
        especies = {(p['especie'], p['forma']): p for p in _json('pokemon')}
        pp = {m['id']: m['pp'] for m in _json('movimientos')}
        hueco = int(d['hueco'])
        if not 0 <= hueco < len(equipo(f)):
            raise RuntimeError('Ese hueco está vacío')
        guardar(f, hueco, d.get('cambios', {}), especies, pp)
    elif que != 'leer':
        raise RuntimeError('Acción desconocida')
    return {'equipo': equipo(f)}
