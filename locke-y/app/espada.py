"""Pokelocke Sword: el juego base que se elige al entrar (Mega Pokelocke Y o Pokelocke Sword) y el locke de Espada.

El equipo se lee solo de la partida guardada de Ryujinx (se actualiza cada vez que el juego guarda); las vidas y el
siguiente combate se llevan a mano desde la app y salen en el layout (web/overlay-espada.html). Todo va en la biblioteca, en 'espada', y el juego
elegido en ajustes.base ('y' o 'espada').
"""
import comun
import ryujinx

BASES = ('y', 'espada')
VIDAS = 25
# los combates importantes de Espada, en orden; level cap = el Pokémon más alto del líder (WikiDex) con el +35 % de las
# normas (ryujinx.POKEFEUR_NORMAS), redondeado como PokeFeur
COMBATES = (
    ('Milo', 'Gimnasio · tipo Planta', 27),
    ('Nessa', 'Gimnasio · tipo Agua', 32),
    ('Kabu', 'Gimnasio · tipo Fuego', 36),
    ('Bea', 'Gimnasio · tipo Lucha', 49),
    ('Opal', 'Gimnasio · tipo Hada', 51),
    ('Gordie', 'Gimnasio · tipo Roca', 57),
    ('Piers', 'Gimnasio · tipo Siniestro', 62),
    ('Raihan', 'Gimnasio · tipo Dragón', 65),
    ('Leon', 'Campeón de Galar', 88),
)


def base():
    b = comun.biblio.get('ajustes', {}).get('base')
    return b if b in BASES else 'y'


def poner_base(b):
    if b not in BASES:
        raise ValueError('Juego no válido')
    comun.biblio.setdefault('ajustes', {})['base'] = b


def _datos():
    s = comun.biblio.setdefault('espada', {})
    s.setdefault('vidas', VIDAS)
    s.setdefault('combate', 0)
    s.setdefault('equipo', [None] * 6)
    return s


# --- el equipo, leído de la partida guardada de Ryujinx (Espada se autoguarda tras combates y capturas) ---
# Formato (PKHeX, kwsch): SwishCrypto (xor estático + bloques con xorshift32), bloque del equipo KParty, PK8.
XORPAD = bytes.fromhex(
    'a092d10607db32a1ae01f5c51e844fe353ca37f4a7b04da018b7c297da5f532b75fa4816f8d48a6f6105f4e2fd04b5a3'
    '0ffc4492cb32e61bb9b12e01b0565336d2d1503dde5b2e0e52fddf2f7bca6350a4675d2317c052e1a6307c2bb670365b'
    '2a276933f5637b363f269ba3ed7a5300a448b3509e14a052de7e102b1b776e')     # 0x7F bytes, se repite
INTRO = bytes.fromhex('9ec99cd70ed33c44fb9303dceb39b42a1947e9634ba2334416bf82a2ba6355b6'
                      '3d9df24b5f7b6ab2621dc21b68e5c8b53a059000e8a8103de2ecf00cb2ed4f6d')
OUTRO = bytes.fromhex('d6c01c598bc8b8cb46e153fc828c757513e045df32693c75f059f8d9a25fb217'
                      'e08052dbea8973997579afcb2e8007e6f126e0030ae66ff641bf7e59c2ae55fd')
KPARTY = 0x2985FE5D
TAM_PK8, TAM_TIPO = 0x158, {3: 1, 8: 1, 9: 2, 10: 4, 11: 8, 12: 1, 13: 2, 14: 4, 15: 8, 16: 4, 17: 8}
_leida = {}                               # ruta y fecha de la última partida leída, para no releerla


def _xorshift(clave):
    """Los bytes con los que va cifrado cada bloque de la partida."""
    def avanza(x):
        x ^= (x << 2) & 0xFFFFFFFF
        x ^= x >> 15
        return x ^ ((x << 13) & 0xFFFFFFFF)
    x = clave
    for _ in range(bin(clave).count('1')):
        x = avanza(x)
    while True:
        yield from x.to_bytes(4, 'little')
        x = avanza(x)


def _abrir(partida):
    """Quita la capa de fuera de un archivo «main» de Espada/Escudo y localiza sus bloques: (datos, {clave: (inicio,
    largo, bytes de cabecera)}), o None si no es una partida de Espada (el hash no cuadra)."""
    import hashlib
    if len(partida) < 0x1000 or hashlib.sha256(INTRO + partida[:-32] + OUTRO).digest() != partida[-32:]:
        return None
    n = len(partida) - 32
    pad = (XORPAD * (n // len(XORPAD) + 1))[:n]
    d = bytearray((int.from_bytes(partida[:n], 'little') ^ int.from_bytes(pad, 'little')).to_bytes(n, 'little'))
    bloques, i = {}, 0
    while i + 5 <= n:
        clave = int.from_bytes(d[i:i + 4], 'little')
        xk = _xorshift(clave)
        tipo, cab = d[i + 4] ^ next(xk), 1
        i += 5
        if tipo in (1, 2):                    # booleanos sin datos
            continue
        if tipo in (4, 5):                    # objeto (bytes) o lista (n elementos de un tipo)
            largo = int.from_bytes(bytes(b ^ next(xk) for b in d[i:i + 4]), 'little')
            i, cab = i + 4, 5
            if tipo == 5:
                largo *= TAM_TIPO.get(d[i] ^ next(xk), 0)
                i, cab = i + 1, 6
        elif tipo in TAM_TIPO:
            largo = TAM_TIPO[tipo]
        else:
            break                             # relleno del final (el hash ya dice que es de Espada)
        bloques[clave] = (i, largo, cab)
        i += largo
    return d, bloques


def _flujo(clave, cab, largo):
    xk = _xorshift(clave)
    for _ in range(cab):
        next(xk)
    return [next(xk) for _ in range(largo)]


def leer_bloque(abierta, clave):
    d, bloques = abierta
    if clave not in bloques:
        return None
    i, largo, cab = bloques[clave]
    return bytes(a ^ b for a, b in zip(d[i:i + largo], _flujo(clave, cab, largo)))


def poner_bloque(abierta, clave, claro):
    d, bloques = abierta
    i, largo, cab = bloques[clave]
    d[i:i + largo] = bytes(a ^ b for a, b in zip(claro[:largo], _flujo(clave, cab, largo)))


def cerrar(abierta):
    """La partida otra vez cifrada y con su hash, lista para escribir."""
    import hashlib
    d = abierta[0]
    n = len(d)
    pad = (XORPAD * (n // len(XORPAD) + 1))[:n]
    cuerpo = (int.from_bytes(bytes(d), 'little') ^ int.from_bytes(pad, 'little')).to_bytes(n, 'little')
    return cuerpo + hashlib.sha256(INTRO + cuerpo + OUTRO).digest()


def bloque_equipo(partida):
    """El bloque del equipo (en claro) de un archivo «main» de Espada/Escudo, o None si no lo es."""
    abierta = _abrir(partida)
    return abierta and leer_bloque(abierta, KPARTY)


def pk8(cifrado):
    """Un Pokémon del equipo (PK8 de 0x158 bytes cifrado) para el layout, o None si el hueco está vacío."""
    import struct
    import juego
    ec = int.from_bytes(cifrado[:4], 'little')
    claro = juego._xor(cifrado[8:0x148], ec)                     # los 4 bloques y, aparte, los datos de combate
    orden = juego.ORDEN[juego.bloque_orden(ec)]
    d = cifrado[:8] + b''.join(claro[0x50 * o:0x50 * o + 0x50] for o in orden) + juego._xor(cifrado[0x148:], ec)
    especie = int.from_bytes(d[8:10], 'little')
    if not 0 < especie <= 999 or sum(struct.unpack_from('<160H', d, 8)) & 0xFFFF != int.from_bytes(d[6:8], 'little'):
        return None
    if int.from_bytes(d[0x8C:0x90], 'little') >> 30 & 1:          # huevo
        return None
    mote = d[0x58:0x72].decode('utf-16-le', 'ignore').split('\0')[0]
    return {'especie': especie, 'nombre': mote[:20] or f'N.º {especie}', 'nivel': d[0x148] or None,
            'muerto': int.from_bytes(d[0x8A:0x8C], 'little') == 0}


def equipo_de_partida(partida):
    b = bloque_equipo(partida)
    if not b or len(b) < 6 * TAM_PK8:
        return None
    eq = [pk8(b[k * TAM_PK8:(k + 1) * TAM_PK8]) for k in range(min(b[6 * TAM_PK8], 6))]
    return eq + [None] * (6 - len(eq))


# normas que pone Pokelocke en la partida antes de abrir el juego (claves de PKHeX, SaveBlockAccessor8SWSH y MyItem8)
KITEM, KESTILO = 0x1177C2C4, 0x765468C3          # mochila; opción «estilo de combate» (0 Cambios, 1 Fijo)
OTROS, HUECOS_OTROS, CARAMELO = 0x2F8, 550, 50     # bolsillo «Otros objetos»: inicio y huecos; Caramelo Raro


def normas_en_partida(partida):
    """Estilo de combate Fijo y 999 Caramelos Raros (el caramelo infinito: se rellena cada vez que se abre el juego).
    Devuelve la partida cambiada, o None si no es de Espada o no hay nada que cambiar."""
    abierta = _abrir(partida)
    if not abierta or KITEM not in abierta[1]:
        return None
    cambia = False
    if KESTILO in abierta[1] and leer_bloque(abierta, KESTILO) != (1).to_bytes(4, 'little'):
        poner_bloque(abierta, KESTILO, (1).to_bytes(4, 'little'))
        cambia = True
    bolsa = bytearray(leer_bloque(abierta, KITEM))
    huecos = [OTROS + 4 * k for k in range(HUECOS_OTROS)]
    sitio = next((o for o in huecos if int.from_bytes(bolsa[o:o + 4], 'little') & 0x7FF == CARAMELO), None)
    if sitio is None:
        sitio = next((o for o in huecos if not int.from_bytes(bolsa[o:o + 4], 'little') & 0x7FF), None)
    if sitio is not None:
        viejo = int.from_bytes(bolsa[sitio:sitio + 4], 'little')
        nuevo = (viejo & 0xC0000000) | (999 << 15) | CARAMELO        # sin tocar las marcas «nuevo» y «favorito»
        if nuevo != viejo:
            bolsa[sitio:sitio + 4] = nuevo.to_bytes(4, 'little')
            poner_bloque(abierta, KITEM, bolsa)
            cambia = True
    return cerrar(abierta) if cambia else None


def preparar_partidas():
    """Antes de abrir Ryujinx (con el juego cerrado: si no, al guardar lo pisaría): las normas en cada partida de
    Espada que haya. Ryujinx guarda la buena en 0/ y la copia de trabajo en 1/; se cambian las dos."""
    p = ryujinx.portable()
    if not p:
        return 0
    hechas = 0
    for f in (p / 'bis' / 'user' / 'save').glob('*/*/main'):
        try:
            if f.stat().st_size < 0x100000:
                continue
            nueva = normas_en_partida(f.read_bytes())
            if nueva:
                f.with_suffix('.pokelocke-antes').write_bytes(f.read_bytes())     # copia por si acaso
                f.write_bytes(nueva)
                hechas += 1
        except OSError as e:
            print('no se pudieron poner las normas en', f, e, flush=True)
    return hechas


def leer_equipo(s):
    """Si Ryujinx ha guardado la partida desde la última vez, pone su equipo en s['equipo']."""
    p = ryujinx.portable()
    if not p:
        return
    try:
        partidas = sorted((p / 'bis' / 'user' / 'save').glob('*/*/main'), key=lambda f: f.stat().st_mtime, reverse=True)
        for f in partidas:
            marca = (str(f), f.stat().st_mtime)
            if _leida.get('marca') == marca:
                return
            if f.stat().st_size < 0x100000:              # las de Espada pesan ~1,5 MB
                continue
            eq = equipo_de_partida(f.read_bytes())
            if eq:
                _leida['marca'] = marca
                s['equipo'] = eq
                return
    except OSError:
        pass                                  # Ryujinx escribiendo justo ahora: a la próxima


def estado():
    """Lo que pinta el layout y el panel de Espada (llamar con comun.lock cogido)."""
    s = _datos()
    leer_equipo(s)
    i = min(max(int(s['combate']), 0), len(COMBATES) - 1)
    nombre, detalle, cap = COMBATES[i]
    return {'vidas': s['vidas'], 'vidas_iniciales': VIDAS, 'ryujinx': ryujinx.estado(s.get('rom')),
            'combate': {'indice': i, 'nombre': nombre, 'detalle': detalle, 'cap': cap},
            'combates': [{'nombre': n, 'detalle': d, 'cap': c} for n, d, c in COMBATES],
            'equipo': list(s['equipo'])}


def _miembro(p):
    if not p:
        return None
    especie = int(p.get('especie') or 0)
    if not 1 <= especie <= 999:
        raise ValueError('Número de Pokédex no válido')
    nombre = str(p.get('nombre') or '').strip()[:20]
    nivel = p.get('nivel')
    nivel = None if nivel in (None, '') else min(max(int(nivel), 1), 100)
    return {'especie': especie, 'nombre': nombre or f'N.º {especie}', 'nivel': nivel, 'muerto': bool(p.get('muerto'))}


def cambiar(d):
    """Cambia lo que venga en d: vidas, combate (índice) y equipo (6 huecos). Llamar con comun.lock cogido."""
    s = _datos()
    if 'vidas' in d:
        s['vidas'] = min(max(int(d['vidas']), 0), VIDAS)
    if 'combate' in d:
        s['combate'] = min(max(int(d['combate']), 0), len(COMBATES) - 1)
    if 'equipo' in d:
        eq = list(d['equipo'] or [])[:6]
        s['equipo'] = [_miembro(p) for p in eq] + [None] * (6 - len(eq))
    return estado()
