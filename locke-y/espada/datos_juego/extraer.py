"""Junta los datos de Pokémon Espada (Switch) en ESPADA_DATOS.md y en json/, para trabajar sin el juego delante.

Fuentes (todas en esta carpeta, para poder rehacerlo sin internet):
- fuente_pkhex/    datos sacados del juego por PKHeX (GPLv3): estadísticas, tipos, habilidades, MT/DT, movimientos por
                   nivel y huevo, evoluciones, encuentros salvajes de Espada, textos en español, y de su código:
                   encuentros fijos, regalos, intercambios, estructura de la partida (pkhex_cs/).
- fuente_pokeapi/  potencia, precisión y PP de los movimientos (con los cambios deshechos hasta Espada/Escudo).
- fuente_wikidex/  equipos de los líderes, rivales y Lionel (no salen de la ROM: de WikiDex).

Uso:  python extraer.py      (escribe ESPADA_DATOS.md y json/*.json)
"""
import csv
import html
import json
import re
import struct
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PK = AQUI / 'fuente_pkhex'
CS = PK / 'pkhex_cs'
PA = AQUI / 'fuente_pokeapi'
WD = AQUI / 'fuente_wikidex'
SALIDA = AQUI / 'json'


def lineas(nombre):
    return (PK / nombre).read_text(encoding='utf-8-sig').splitlines()


ESPECIES = lineas('text_Species_es.txt')
MOVS = lineas('text_Moves_es.txt')
HABS = lineas('text_Abilities_es.txt')
TIPOS = lineas('text_Types_es.txt')
OBJETOS = lineas('text_Items_es.txt')
NATURALEZAS = lineas('text_Natures_es.txt')
LUGARES = lineas('text_swsh_00000_es.txt')


def nombre(lista, i):
    return lista[i] if 0 <= i < len(lista) and lista[i] else f'#{i}'


# ---------- contenedores de PKHeX (BinLinker) ----------
def binlinker16(datos):
    n = struct.unpack_from('<H', datos, 2)[0]
    return [datos[struct.unpack_from('<H', datos, 4 + i * 2)[0]:struct.unpack_from('<H', datos, 6 + i * 2)[0]] for i in range(n)]


def binlinker32(datos):
    n = struct.unpack_from('<H', datos, 2)[0]
    return [datos[struct.unpack_from('<I', datos, 4 + i * 4)[0]:struct.unpack_from('<I', datos, 8 + i * 4)[0]] for i in range(n)]


# ---------- listas que están en el código de PKHeX ----------
def lista_cs(fichero, propiedad):
    t = (CS / fichero).read_text(encoding='utf-8')
    m = re.search(propiedad + r'\s*=>[^\[]*\[(.*?)\];', t, re.S)
    return [int(x, 16) if x.lower().startswith('0x') else int(x) for x in re.findall(r'0x[0-9A-Fa-f]+|\d+', re.sub(r'//[^\n]*', '', m.group(1)))]


MT = lista_cs('PersonalInfo8SWSH.cs', 'MachineMovesTechnical')
DT = lista_cs('PersonalInfo8SWSH.cs', 'MachineMovesRecord')
TUTOR_TIPO = lista_cs('PersonalInfo8SWSH.cs', 'TypeTutorMoves')
TUTOR_ESPECIAL = lista_cs('PersonalInfo8SWSH.cs', 'SpecialTutorMoves')
_dummy = lista_cs('MoveInfo8.cs', 'DummiedMoves')
NO_USABLE = {i for i in range(len(_dummy) * 8) if _dummy[i >> 3] >> (i & 7) & 1}

# ---------- Pokémon (personal_swsh, 0xB0 por entrada) ----------
P = (PK / 'personal_swsh').read_bytes()
TAM = 0xB0
CRECIMIENTO = ['Medio-rápido', 'Errático', 'Fluctuante', 'Medio-lento', 'Rápido', 'Lento']
GRUPOS_HUEVO = ['', 'Monstruo', 'Agua 1', 'Bicho', 'Volador', 'Campo', 'Hada', 'Planta', 'Humanoide', 'Agua 3', 'Mineral',
                'Amorfo', 'Agua 2', 'Ditto', 'Dragón', 'Desconocido']
COLORES = ['Rojo', 'Azul', 'Amarillo', 'Verde', 'Negro', 'Marrón', 'Morado', 'Gris', 'Blanco', 'Rosa']


def bits(b, desde, cuantos):
    return [i for i in range(cuantos) if b[desde + (i >> 3)] >> (i & 7) & 1]


def personal(idx):
    e = P[idx * TAM:(idx + 1) * TAM]
    ev = struct.unpack_from('<H', e, 0x0A)[0]
    g = e[0x12]
    return {
        'stats': {'ps': e[0], 'ataque': e[1], 'defensa': e[2], 'velocidad': e[3], 'at_esp': e[4], 'def_esp': e[5]},
        'total': sum(e[0:6]),
        'tipos': [TIPOS[e[6]]] + ([TIPOS[e[7]]] if e[7] != e[6] else []),
        'tipos_id': [e[6], e[7]],
        'ratio_captura': e[8], 'etapa_evolutiva': e[9],
        'ev_que_da': {k: (ev >> s) & 3 for k, s in (('ps', 0), ('ataque', 2), ('defensa', 4), ('velocidad', 6), ('at_esp', 8), ('def_esp', 10)) if (ev >> s) & 3},
        'objetos_salvaje': [nombre(OBJETOS, x) for x in struct.unpack_from('<3H', e, 0x0C) if x],
        'genero': 'sin género' if g == 255 else 'solo hembra' if g == 254 else 'solo macho' if g == 0 else f'{round(g / 254 * 100)} % hembra',
        'ciclos_huevo': e[0x13], 'amistad_base': e[0x14], 'crecimiento': CRECIMIENTO[e[0x15]] if e[0x15] < 6 else e[0x15],
        'grupos_huevo': sorted({GRUPOS_HUEVO[e[0x16]], GRUPOS_HUEVO[e[0x17]]}),
        'habilidades': [nombre(HABS, x) for x in struct.unpack_from('<2H', e, 0x18)],
        'habilidad_oculta': nombre(HABS, struct.unpack_from('<H', e, 0x1C)[0]),
        'habilidades_id': list(struct.unpack_from('<3H', e, 0x18)),
        'formas': e[0x20], 'primera_forma_extra': struct.unpack_from('<H', e, 0x1E)[0],
        'color': COLORES[e[0x21] & 0x3F] if (e[0x21] & 0x3F) < 10 else e[0x21] & 0x3F,
        'en_el_juego': bool(e[0x21] >> 6 & 1),
        'exp_base': struct.unpack_from('<H', e, 0x22)[0],
        'altura_m': struct.unpack_from('<H', e, 0x24)[0] / 100, 'peso_kg': struct.unpack_from('<H', e, 0x26)[0] / 10,
        'mt': [f'MT{i:02d}' for i in bits(e, 0x28, 100)],
        'dt': [f'DT{i:02d}' for i in bits(e, 0x3C, 100)],
        'tutor_tipo': [MOVS[TUTOR_TIPO[i]] for i in bits(e, 0x38, len(TUTOR_TIPO))],
        'tutor_especial': [MOVS[TUTOR_ESPECIAL[i]] for i in bits(e, 0xA8, len(TUTOR_ESPECIAL))],
        'dex_galar': struct.unpack_from('<H', e, 0x5C)[0],
        'dex_isla_armadura': struct.unpack_from('<H', e, 0xAC)[0],
        'dex_corona_nieves': struct.unpack_from('<H', e, 0xAE)[0],
        'forma_regional': bool(struct.unpack_from('<H', e, 0x5A)[0] & 1),
    }


APRENDE = binlinker16((PK / 'lvlmove_swsh.pkl').read_bytes())
HUEVO = binlinker16((PK / 'eggmove_swsh.pkl').read_bytes())
EVOS = binlinker16((PK / 'evos_ss.pkl').read_bytes())


def por_nivel(idx):
    d = APRENDE[idx] if idx < len(APRENDE) else b''
    n = len(d) // 3
    movs, nivs = struct.unpack_from(f'<{n}H', d), d[2 * n:3 * n]
    return [{'nivel': nivs[i], 'mov': MOVS[movs[i]], 'mov_id': movs[i]} for i in range(n)]


def huevo(idx):
    d = HUEVO[idx] if idx < len(HUEVO) else b''
    return [MOVS[m] for m in struct.unpack_from(f'<{len(d) // 2}H', d)]


METODO = {1: 'nivel con amistad', 2: 'amistad de día', 3: 'amistad de noche', 4: 'nivel', 5: 'intercambio',
          6: 'intercambio con objeto', 7: 'intercambio con Karrablast/Shelmet', 8: 'objeto', 9: 'nivel (Ataque > Defensa)',
          10: 'nivel (Ataque = Defensa)', 11: 'nivel (Defensa > Ataque)', 12: 'nivel (azar)', 13: 'nivel (azar)',
          14: 'nivel (Ninjask)', 15: 'nivel (Shedinja)', 16: 'belleza', 17: 'objeto (macho)', 18: 'objeto (hembra)',
          19: 'nivel con objeto de día', 20: 'nivel con objeto de noche', 21: 'nivel sabiendo el movimiento',
          22: 'nivel con un compañero', 23: 'nivel (macho)', 24: 'nivel (hembra)', 25: 'nivel en zona eléctrica',
          26: 'nivel en bosque', 27: 'nivel en zona fría', 28: 'nivel con la consola del revés',
          29: 'nivel con afecto y movimiento de un tipo', 30: 'nivel con un tipo en el equipo', 31: 'nivel con lluvia',
          32: 'nivel de día', 33: 'nivel de noche', 34: 'nivel (hembra)', 36: 'nivel en una versión',
          37: 'nivel de día en una versión', 38: 'nivel de noche en una versión', 39: 'nivel en la cumbre', 40: 'nivel al anochecer',
          43: '3 golpes críticos en un combate', 44: 'perder 49 PS y pasar bajo el arco', 45: 'girar con un confite',
          46: 'nivel (naturaleza Aguda)', 47: 'nivel (naturaleza Grave)', 48: 'Torre de la Oscuridad', 49: 'Torre del Agua'}


def evoluciones(idx):
    d = EVOS[idx] if idx < len(EVOS) else b''
    out = []
    for o in range(0, len(d), 8):
        tipo, arg, esp, forma, nivel = d[o], struct.unpack_from('<H', d, o + 2)[0], struct.unpack_from('<H', d, o + 4)[0], d[o + 6], d[o + 7]
        if not esp:
            continue
        txt = METODO.get(tipo, f'método {tipo}')
        if tipo in (6, 8, 17, 18, 19, 20) and arg:
            txt += f': {nombre(OBJETOS, arg)}'
        elif tipo == 21 and arg:
            txt += f': {MOVS[arg]}'
        elif tipo in (22,) and arg:
            txt += f': {ESPECIES[arg]}'
        elif tipo in (29, 30) and arg < len(TIPOS):
            txt += f': {TIPOS[arg]}'
        if nivel and tipo not in (5, 6, 7, 8, 17, 18):
            txt += f' {nivel}' if txt.startswith('nivel') else f' (nivel {nivel})'
        out.append({'a': ESPECIES[esp] + (f' (forma {forma})' if forma else ''), 'a_id': esp, 'forma': forma, 'como': txt,
                    'metodo': tipo, 'argumento': arg, 'nivel': nivel})
    return out


N_ESPECIES = 898
pokemon = []
for sp in range(1, N_ESPECIES + 1):
    base = personal(sp)
    entradas = [(0, sp)] + [(f, base['primera_forma_extra'] + f - 1) for f in range(1, base['formas']) if base['primera_forma_extra']]
    for forma, idx in entradas:
        d = personal(idx) if forma else base
        d.pop('primera_forma_extra', None)
        pokemon.append({'especie': sp, 'nombre': ESPECIES[sp], 'forma': forma, 'indice_personal': idx, **d,
                        'por_nivel': por_nivel(idx), 'huevo': huevo(idx) if idx < len(HUEVO) else [],
                        'evoluciona': evoluciones(idx)})

# ---------- movimientos (nombres de PKHeX; números de PokeAPI deshaciendo los cambios de después de Espada) ----------
TIPO_API = {i + 1: i for i in range(18)}     # PokeAPI 1..18 -> orden del juego 0..17
CLASE = {1: 'Estado', 2: 'Físico', 3: 'Especial'}
vg = {r['identifier']: int(r['id']) for r in csv.DictReader(open(PA / 'version_groups.csv', encoding='utf-8'))}
VG_ESPADA = vg['sword-shield']
api = {int(r['id']): r for r in csv.DictReader(open(PA / 'moves.csv', encoding='utf-8'))}
cambios = sorted(csv.DictReader(open(PA / 'move_changelog.csv', encoding='utf-8')), key=lambda r: -int(r['changed_in_version_group_id']))
for c in cambios:                                   # el registro guarda el valor de ANTES del cambio: se deshace de lo más nuevo a lo más viejo
    if int(c['changed_in_version_group_id']) > VG_ESPADA and int(c['move_id']) in api:
        for k in ('type_id', 'power', 'pp', 'accuracy', 'priority'):
            if c[k]:
                api[int(c['move_id'])][k] = c[k]
movimientos = []
for i in range(1, len(MOVS)):
    if i not in api or not MOVS[i]:
        continue
    r = api[i]
    movimientos.append({'id': i, 'nombre': MOVS[i], 'tipo': TIPOS[TIPO_API[int(r['type_id'])]] if r['type_id'] and int(r['type_id']) in TIPO_API else '',
                        'clase': CLASE.get(int(r['damage_class_id'] or 0), ''), 'potencia': int(r['power']) if r['power'] else None,
                        'precision': int(r['accuracy']) if r['accuracy'] else None, 'pp': int(r['pp']) if r['pp'] else None,
                        'prioridad': int(r['priority'] or 0), 'usable_en_espada': i not in NO_USABLE and i < 827,
                        'mt': next((f'MT{k:02d}' for k, m in enumerate(MT) if m == i), None),
                        'dt': next((f'DT{k:02d}' for k, m in enumerate(DT) if m == i), None)})

# ---------- encuentros salvajes de Espada ----------
TIEMPO = [(1, 'Normal'), (2, 'Nublado'), (4, 'Lluvia'), (8, 'Tormenta'), (16, 'Sol abrasador'), (32, 'Nieve'),
          (64, 'Ventisca'), (128, 'Tormenta de arena'), (256, 'Niebla'), (512, 'Árboles que se mueven'), (1024, 'Pesca')]
HUECO = ['Andando (símbolo)', 'Andando (símbolo 2)', 'Andando (símbolo 3)', 'Hierba alta (oculto)', 'Hierba alta (oculto 2)',
         'Surf', 'Surf 2', 'Volando', 'Volando 2', 'Suelo', 'Suelo 2', 'Sharpedo', 'Solo pesca', 'Inaccesible']


def areas(fichero, simbolo):
    out = []
    for a in binlinker32((PK / fichero).read_bytes()):
        lugar, n, ofs, slots = a[0], a[1], 2, []
        while len(slots) < n:
            flags, mn, mx, cnt, tipo = struct.unpack_from('<H', a, ofs)[0], a[ofs + 2], a[ofs + 3], a[ofs + 4], a[ofs + 5]
            ofs += 6
            for _ in range(cnt):
                v = struct.unpack_from('<H', a, ofs)[0]
                ofs += 2
                slots.append({'especie': ESPECIES[v & 0x3FF], 'especie_id': v & 0x3FF, 'forma': v >> 11, 'nivel_min': mn, 'nivel_max': mx,
                              'tiempo': [t for b, t in TIEMPO if flags & b], 'como': HUECO[tipo] if tipo < len(HUECO) else tipo})
        out.append({'lugar_id': lugar, 'lugar': nombre(LUGARES, lugar), 'tabla': 'símbolo' if simbolo else 'oculto', 'encuentros': slots})
    return out


salvajes = areas('encounter_sw_symbol.pkl', True) + areas('encounter_sw_hidden.pkl', False)

# ---------- encuentros fijos, regalos e intercambios (código de PKHeX: Encounters8.cs) ----------
t8 = (CS / 'Encounters8.cs').read_text(encoding='utf-8')
fijos = []
for bloque in ('StaticSWSH', 'StaticSW', 'TradeSWSH', 'TradeSW'):
    m = re.search(rf'{bloque} =\s*\[(.*?)\n    \];', t8, re.S)
    for ln in m.group(1).splitlines():
        sp = re.search(r'Species = (\d+)', ln)
        if not sp:
            continue
        g = lambda k: (re.search(k + r' = (\d+)', ln) or [None, None])[1]
        com = ln.split('//', 1)[1].strip() if '//' in ln else ''
        movs = re.search(r'Moves = new\(([\d, ]+)\)', ln)
        lugar = g('Location')
        fijos.append({'tipo': 'intercambio' if bloque.startswith('Trade') else 'regalo' if 'Gift = true' in ln else 'fijo',
                      'solo_espada': bloque.endswith('SW'), 'especie': ESPECIES[int(sp[1])], 'especie_id': int(sp[1]),
                      'forma': int(g('Form') or 0), 'nivel': int(g('Level') or 0),
                      'lugar': nombre(LUGARES, int(lugar)) if lugar else '', 'lugar_id': int(lugar) if lugar else None,
                      'movimientos': [MOVS[int(x)] for x in movs[1].split(',')] if movs else [],
                      'gigamax': 'CanGigantamax = true' in ln, 'shiny': 'Shiny = Never' not in ln and 'Shiny = Always' in ln,
                      'nota': com})

# ---------- entrenadores (WikiDex) ----------
QUIENES = [('Percy', 'Milo', 'Gimnasio de Pueblo Hoyuelo (Planta)'), ('Cathy', 'Nessa', 'Gimnasio de Pueblo Amura (Agua)'),
           ('Naboru', 'Kabu', 'Gimnasio de Ciudad Pistón (Fuego)'), ('Judith', 'Bea', 'Gimnasio de Pueblo Ladera (Lucha, solo Espada)'),
           ('Sally', 'Opal', 'Gimnasio de Pueblo Plié (Hada)'), ('Morris', 'Gordie', 'Gimnasio de Pueblo Auriga (Roca, solo Espada)'),
           ('Nerio', 'Piers', 'Gimnasio de Pueblo Crampón (Siniestro)'), ('Roy', 'Raihan', 'Gimnasio de Ciudad Artejo (Dragón)'),
           ('Lionel', 'Leon', 'Campeón'), ('Paul', 'Hop', 'Rival'), ('Roxy', 'Marnie', 'Rival'), ('Berto', 'Bede', 'Rival'),
           ('Mary', 'Sonia', 'Ayudante de la profesora'), ('Rose', 'Rose', 'Presidente de la Liga')]


def _norm(s):
    return s.replace('’', "'").lower()


def _trocear(texto, nombres):
    """Parte «Hoja mágica Follaje Canon -» en nombres conocidos, cogiendo siempre el más largo que encaje."""
    conocidos = {_norm(n): n for n in nombres if n}
    palabras, out, i = texto.replace(' - ', ' ').strip(' -').split(), [], 0
    while i < len(palabras):
        for j in range(min(len(palabras), i + 5), i, -1):
            if _norm(' '.join(palabras[i:j])) in conocidos:
                out.append(conocidos[_norm(' '.join(palabras[i:j]))])
                i = j
                break
        else:
            out.append(palabras[i])                     # no está en la lista del juego: se deja tal cual
            i += 1
    juntos = []                                         # «Remolino / Torbellino»: uno u otro según la versión
    for x in out:
        if juntos and (x == '/' or juntos[-1].endswith('/')):
            juntos[-1] = juntos[-1] + ('/' if x == '/' else x)
        else:
            juntos.append(x)
    return juntos


def _sobra(texto, nombres):
    """El nombre conocido más largo al principio de texto, y lo que queda detrás."""
    palabras = texto.split()
    for j in range(min(len(palabras), 5), 0, -1):
        cand = ' '.join(palabras[:j])
        if _norm(cand) in {_norm(n) for n in nombres if n}:
            return cand, ' '.join(palabras[j:])
    return (palabras[0] if palabras else ''), ' '.join(palabras[1:])


ESP_NORM = {_norm(e) for e in ESPECIES if e}


def _nombre_pokemon(previo):
    """Del texto de antes de «Nv.», el nombre: la cola que empieza por una especie (Weezing de Galar, Centiskorch Gigamax)."""
    palabras = previo.replace('♂', ' ').replace('♀', ' ').split()
    for k in range(max(0, len(palabras) - 4), len(palabras)):
        if _norm(palabras[k]) in ESP_NORM or _norm(' '.join(palabras[k:k + 2])) in ESP_NORM:
            return ' '.join(palabras[k:]), ' '.join(palabras[:k])
    return (palabras[-1] if palabras else ''), ' '.join(palabras[:-1])


def equipos_wikidex(nombre_es):
    """Cada equipo de la página, con la frase de WikiDex que va delante («Combate de gimnasio Tiene lugar en...»)."""
    f = WD / f'{nombre_es}.html'
    if not f.exists():
        return []
    t = re.sub(r'<style.*?</style>', ' ', f.read_text(encoding='utf-8'), flags=re.S)
    t = re.sub(r'<div class="equipo2', ' @@EQUIPO@@ <div class="equipo2', t)
    t = re.sub(r'<h[2-4][^>]*>', ' @@TITULO@@ ', t)
    texto = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    texto = re.sub(r'\[\s*editar[^\]]*\]', ' ', texto)
    texto = re.sub(r'\s+', ' ', texto)
    trozos = texto.split('@@EQUIPO@@')
    out, cola = [], trozos[0].split('@@TITULO@@')[-1]
    for trozo in trozos[1:]:
        trozo = trozo.split('@@TITULO@@')
        cuerpo, eq = trozo[0], []
        partes = re.split(r'Nv\.\s*(\d+)\s*Movimientos', cuerpo)
        previo = partes[0]
        for k in range(1, len(partes), 2):
            nivel, resto = int(partes[k]), partes[k + 1]
            nombre_pk, _ = _nombre_pokemon(previo)
            movs, _, resto = resto.partition('Habilidad')
            hab, _, resto = resto.partition('Objeto')
            objeto, despues = _sobra(resto.strip(), OBJETOS + ['Ninguno'])
            eq.append({'pokemon': nombre_pk, 'nivel': nivel, 'movimientos': _trocear(movs, MOVS),
                       'habilidad': _sobra(hab.strip(), HABS)[0] if hab.strip() else '', 'objeto': objeto})
            previo = despues
        limpio = re.sub(r'^(?:Equipo Pokémon|En Pokémon Espada y (?:Pokémon )?Escudo|En Pokémon Espada|Pokémon Espada y (?:Pokémon )?Escudo)\s*', '',
                        cola.strip())
        titulo = re.split(r'(?<=[a-záéíóú0-9)]) (?=[A-ZÁÉÍÓÚ¡¿])', limpio, maxsplit=1)
        if eq:
            out.append({'combate': titulo[0][-80:].strip(), 'detalle': titulo[1][:240].strip() if len(titulo) > 1 else '', 'equipo': eq})
        cola = (trozo[-1] if len(trozo) > 1 else previo)
    return out


entrenadores = [{'nombre': es, 'nombre_ingles': en, 'quien': q, 'combates': equipos_wikidex(es)} for es, en, q in QUIENES]

# ---------- la partida (código de PKHeX) ----------
tb = (CS / 'SaveBlockAccessor8SWSH.cs').read_text(encoding='utf-8')
bloques = [{'nombre': m[1], 'clave': m[2], 'nota': (m[3] or '').strip()}
           for m in re.finditer(r'const uint (K\w+) = (0x[0-9A-Fa-f]+);\s*(?://\s*(.*))?', tb)]

# ---------- escribir ----------
SALIDA.mkdir(exist_ok=True)
for n, d in (('pokemon', pokemon), ('movimientos', movimientos), ('encuentros_salvajes_espada', salvajes),
             ('encuentros_fijos_regalos_intercambios', fijos), ('entrenadores_wikidex', entrenadores), ('partida_bloques', bloques),
             ('mt_dt_tutores', {'mt': [{'mt': f'MT{i:02d}', 'mov': MOVS[m], 'mov_id': m} for i, m in enumerate(MT)],
                                'dt': [{'dt': f'DT{i:02d}', 'mov': MOVS[m], 'mov_id': m} for i, m in enumerate(DT)],
                                'tutor_tipo': [MOVS[m] for m in TUTOR_TIPO], 'tutor_especial': [MOVS[m] for m in TUTOR_ESPECIAL]}),
             ('textos', {'especies': ESPECIES, 'movimientos': MOVS, 'habilidades': HABS, 'tipos': TIPOS, 'objetos': OBJETOS,
                         'naturalezas': NATURALEZAS, 'lugares': LUGARES})):
    (SALIDA / f'{n}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')

import sys                                          # noqa: E402
sys.path.insert(0, str(AQUI))
import documento                                    # noqa: E402  (el .md, aparte para que se lea mejor)
documento.escribir(AQUI / 'ESPADA_DATOS.md', pokemon, movimientos, salvajes, fijos, entrenadores, bloques, MT, DT, TUTOR_TIPO,
                   TUTOR_ESPECIAL, TIPOS, NATURALEZAS, OBJETOS, MOVS)
print('pokemon', len(pokemon), '| movimientos', len(movimientos), '| zonas', len(salvajes), '| fijos', len(fijos),
      '| entrenadores', sum(len(e['combates']) for e in entrenadores), '| bloques', len(bloques))
