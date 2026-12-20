"""Escribe ESPADA_DATOS.md con lo que junta extraer.py."""
import re

ORDEN_GIMNASIOS = ['Percy', 'Cathy', 'Naboru', 'Judith', 'Sally', 'Morris', 'Nerio', 'Roy', 'Lionel']


def tabla(cab, filas):
    out = ['| ' + ' | '.join(cab) + ' |', '|' + '|'.join('---' for _ in cab) + '|']
    for f in filas:
        out.append('| ' + ' | '.join(str(x if x is not None else '—').replace('|', '/') for x in f) + ' |')
    return '\n'.join(out)


def escribir(ruta, pokemon, movimientos, salvajes, fijos, entrenadores, bloques, MT, DT, TUTOR_TIPO, TUTOR_ESPECIAL,
             TIPOS, NATURALEZAS, OBJETOS, MOVS):
    galar = sorted((p for p in pokemon if p['dex_galar'] and p['forma'] == 0 or p['dex_galar'] and p['forma_regional']),
                   key=lambda p: (p['dex_galar'], p['forma']))
    vistos, galar_unicos = set(), []
    for p in galar:
        if (p['dex_galar'], p['nombre'], p['forma']) not in vistos:
            vistos.add((p['dex_galar'], p['nombre'], p['forma']))
            galar_unicos.append(p)
    L = []
    w = L.append

    w('# Pokémon Espada: todos los datos del juego para Pokelocke Sword')
    w('')
    w('Documento para trabajar **sin el juego delante** (randomizador, vial, lectura de la partida, level caps). '
      'Se rehace con `python espada/datos_juego/extraer.py`; los mismos datos, para usarlos desde código, están en `espada/datos_juego/json/`.')
    w('')
    w('## 0. De dónde sale cada cosa (léelo antes de fiarte de un número)')
    w('')
    w('- **El juego que tenemos**: `C:\\Users\\ASUS\\Juegos\\Switch\\Pokemon Sword\\Pokemon Sword.xci` (10,6 GB, sin la '
      'actualización: v1.0.0). Title ID **0100ABF008968000** (Espada). Escudo es 01008DB008C2C000. Se juega en Ryujinx 1.4 '
      '(Pokelocke lo abre; claves y firmware en `tools/ryujinx/publish/portable`).')
    w('- **No se ha podido abrir el .xci** (hactool no se llegó a instalar), así que **ningún número de aquí se ha leído de '
      'nuestro .xci**. Salen de:')
    w('  - **PKHeX** (`fuente_pkhex/`, GPLv3): estadísticas, tipos, habilidades, MT/DT, movimientos por nivel y huevo, '
      'evoluciones, encuentros salvajes de Espada, encuentros fijos/regalos/intercambios, textos en español y la estructura '
      'de la partida. PKHeX los saca del propio juego, pero **de la última versión (1.3.2, con los DLC)**: en la v1.0.0 no '
      'están los Pokémon ni las zonas de la Isla de la Armadura y las Nieves de la Corona (`dex_isla_armadura` y '
      '`dex_corona_nieves` en los json), y algún dato pudo cambiar con los parches.')
    w('  - **PokeAPI** (`fuente_pokeapi/`): potencia, precisión, PP y prioridad de los movimientos, con los cambios de '
      'Escarlata/Púrpura deshechos para dejarlos como en Espada/Escudo.')
    w('  - **WikiDex** (`fuente_wikidex/`): equipos de líderes, rivales y Lionel (los entrenadores no están en PKHeX).')
    w('- **Lo que falta y solo sale del .xci**: los entrenadores de verdad (todos, con sus IA y objetos), las tiendas, los '
      'objetos del suelo, los regalos con su script y los textos del juego. Para eso hay que sacar el RomFS (ver § 11).')
    w('- Nombres: en castellano, como en el juego. En el layout de Pokelocke se usaron los ingleses: Milo = **Percy**, '
      'Nessa = **Cathy**, Kabu = **Naboru**, Bea = **Judith**, Opal = **Sally**, Gordie = **Morris**, Piers = **Nerio**, '
      'Raihan = **Roy**, Leon = **Lionel**, Hop = **Paul**, Marnie = **Roxy**, Bede = **Berto**, Sonia = **Mary**.')
    w('- Lugares: Pueblo Yarda = Postwick, Pueblo Par = Wedgehurst, Ciudad Pistón = Motostoke, Pueblo Hoyuelo = Turffield, '
      'Pueblo Amura = Hulbury, Ciudad Artejo = Hammerlocke, Pueblo Ladera = Stow-on-Side, Pueblo Plié = Ballonlea, '
      'Pueblo Auriga = Circhester, Pueblo Crampón = Spikemuth, Ciudad Puntera = Wyndon.')
    w('')

    # ---- 1. gimnasios y level caps
    w('## 1. Gimnasios, campeón y level caps')
    w('')
    w('Level cap propuesto = nivel del Pokémon más alto del líder en el combate del gimnasio (WikiDex). '
      'El que está ahora en `app/espada.py` (COMBATES) es provisional.')
    w('')
    filas = []
    for e in entrenadores:
        if e['nombre'] in ORDEN_GIMNASIOS and e['combates']:
            tope = lambda c: max(p['nivel'] for p in c['equipo'])
            if e['nombre'] == 'Lionel':
                c = next((c for c in e['combates'] if re.search(r'campe|título', c['combate'] + c['detalle'], re.I) and tope(c) < 70),
                         min((c for c in e['combates'] if tope(c) >= 60), key=tope, default=e['combates'][0]))
            else:
                c = next((c for c in e['combates'] if 'gimnasio' in c['combate'].lower()), min(e['combates'], key=tope))
            filas.append((e['nombre'], e['nombre_ingles'], e['quien'], tope(c),
                          ', '.join(f"{p['pokemon']} {p['nivel']}" for p in c['equipo'])))
    w(tabla(['Líder', 'En inglés', 'Dónde', 'Cap', 'Equipo (nivel)'], filas))
    w('')

    # ---- 2. entrenadores
    w('## 2. Equipos de líderes, rivales y Lionel (WikiDex)')
    w('')
    w('Cada página de WikiDex trae todos los combates del personaje (gimnasio, revanchas del Torneo, etc.). Van en orden de '
      'la página; el título es la sección de la que sale.')
    w('')
    for e in entrenadores:
        w(f"### {e['nombre']} ({e['nombre_ingles']}) · {e['quien']}")
        w('')
        if not e['combates']:
            w('_Sin equipos en la página._')
            w('')
        for c in e['combates']:
            w(f"**{c['combate'] or 'Combate'}**" + (f" · {c['detalle']}" if c['detalle'] else ''))
            w('')
            w(tabla(['Pokémon', 'Nv.', 'Movimientos', 'Habilidad', 'Objeto'],
                    [(p['pokemon'], p['nivel'], ', '.join(p['movimientos']), p['habilidad'], p['objeto']) for p in c['equipo']]))
            w('')

    # ---- 3. pokédex de galar
    w('## 3. Pokédex de Galar (la del juego base)')
    w('')
    w('Total = suma de estadísticas. Evoluciona: a qué y cómo. «Personal» es el índice de la entrada en `personal_total.bin` '
      '(las formas van a partir del 899).')
    w('')
    w(tabla(['Galar', 'Nac.', 'Pokémon', 'Forma', 'Tipos', 'PS', 'At', 'Def', 'AtE', 'DefE', 'Vel', 'Total', 'Habilidades', 'Oculta',
             'Captura', 'Evoluciona'],
            [(p['dex_galar'], p['especie'], p['nombre'], p['forma'] or '', '/'.join(p['tipos']), p['stats']['ps'], p['stats']['ataque'],
              p['stats']['defensa'], p['stats']['at_esp'], p['stats']['def_esp'], p['stats']['velocidad'], p['total'],
              ' / '.join(dict.fromkeys(p['habilidades'])), p['habilidad_oculta'], p['ratio_captura'],
              '; '.join(f"{x['a']} ({x['como']})" for x in p['evoluciona'])) for p in galar_unicos]))
    w('')

    # ---- 4. movimientos por nivel
    w('## 4. Movimientos por nivel (Pokédex de Galar)')
    w('')
    w('Nivel 0 = al evolucionar. Movimientos huevo detrás.')
    w('')
    for p in galar_unicos:
        forma = f" (forma {p['forma']})" if p['forma'] else ''
        w(f"**{p['dex_galar']:03d} {p['nombre']}{forma}**: " + ', '.join(f"{m['nivel']} {m['mov']}" for m in p['por_nivel'])
          + (f" · _Huevo_: {', '.join(p['huevo'])}" if p['huevo'] else ''))
        w('')

    # ---- 5. todos los pokémon del juego (v1.3.2)
    w('## 5. Todos los Pokémon que existen en el juego (v1.3.2, con DLC)')
    w('')
    w('Los que no son de Galar solo llegan con los DLC o por HOME. Para el randomizador: si se quiere la v1.0.0 sin DLC, '
      'quedarse con los que tienen número de Galar (§ 3).')
    w('')
    w(tabla(['Nac.', 'Pokémon', 'Forma', 'Tipos', 'Total', 'Galar', 'Armadura', 'Corona'],
            [(p['especie'], p['nombre'], p['forma'] or '', '/'.join(p['tipos']), p['total'], p['dex_galar'] or '', p['dex_isla_armadura'] or '',
              p['dex_corona_nieves'] or '') for p in pokemon if p['en_el_juego']]))
    w('')

    # ---- 6. encuentros salvajes
    w('## 6. Encuentros salvajes de Espada')
    w('')
    w('«Símbolo» = Pokémon que se ven andando por el mapa; «oculto» = los que salen de la hierba alta que se mueve, '
      'de los árboles que se mueven o pescando. El tiempo que hace (lluvia, nieve...) cambia lo que sale.')
    w('')
    for a in salvajes:
        w(f"### {a['lugar']} (lugar {a['lugar_id']}, {a['tabla']})")
        w('')
        w(tabla(['Pokémon', 'Niveles', 'Cómo', 'Tiempo'],
                [(e['especie'] + (f" (forma {e['forma']})" if e['forma'] else ''), f"{e['nivel_min']}-{e['nivel_max']}", e['como'],
                  ', '.join(e['tiempo'])) for e in a['encuentros']]))
        w('')

    # ---- 7. fijos, regalos, intercambios
    w('## 7. Encuentros fijos, regalos e intercambios')
    w('')
    w(tabla(['Tipo', 'Pokémon', 'Nv.', 'Lugar', 'Movimientos', 'Gigamax', 'Solo Espada', 'Nota'],
            [(f['tipo'], f['especie'] + (f" (forma {f['forma']})" if f['forma'] else ''), f['nivel'], f['lugar'],
              ', '.join(f['movimientos']), 'sí' if f['gigamax'] else '', 'sí' if f['solo_espada'] else '', f['nota']) for f in fijos]))
    w('')

    # ---- 8. MT, DT y tutores
    w('## 8. MT, DT y tutores')
    w('')
    w('Qué Pokémon aprende cada una: campos `mt`, `dt`, `tutor_tipo` y `tutor_especial` de `json/pokemon.json`.')
    w('')
    w(tabla(['MT', 'Movimiento', 'DT', 'Movimiento'], [(f'MT{i:02d}', MOVS[MT[i]], f'DT{i:02d}', MOVS[DT[i]]) for i in range(100)]))
    w('')
    w('Tutores de tipo (Ciudad Artejo): ' + ', '.join(MOVS[m] for m in TUTOR_TIPO) + '.')
    w('')
    w('Tutores especiales (Isla de la Armadura, DLC): ' + ', '.join(MOVS[m] for m in TUTOR_ESPECIAL) + '.')
    w('')

    # ---- 9. movimientos
    w('## 9. Movimientos')
    w('')
    w('Solo los que se pueden usar en Espada/Escudo (PKHeX marca como no usables los que el juego tiene pero no deja aprender). '
      'Números de PokeAPI.')
    w('')
    w(tabla(['ID', 'Movimiento', 'Tipo', 'Clase', 'Pot.', 'Prec.', 'PP', 'Prio.', 'MT/DT'],
            [(m['id'], m['nombre'], m['tipo'], m['clase'], m['potencia'], m['precision'], m['pp'], m['prioridad'] or '',
              m['mt'] or m['dt'] or '') for m in movimientos if m['usable_en_espada']]))
    w('')

    # ---- 10. partida
    w('## 10. La partida (`main`) y los Pokémon en memoria: para el vial y para leer vidas y equipo')
    w('')
    w('- La partida de Espada es un archivo `main` cifrado con SwishCrypto (XOR con una tabla fija + hash SHA-256 al final). '
      'Por dentro son **bloques con clave de 32 bits** (SCBlock). En Ryujinx está en '
      '`tools/ryujinx/publish/portable/bis/user/save/<id>/0/main`.')
    w('- **Equipo**: bloque `KParty` = **0x2985FE5D**: 6 Pokémon de 0x158 bytes (PK8 cifrado) y después el número de Pokémon.')
    w('- **Cajas**: `KBox` = **0x0D66012C**, 32 cajas de 30, 0x158 bytes cada uno.')
    w('- **Objetos**: `KItem` = **0x1177C2C4**: bolsillos de 4 bytes por objeto (u32: id en los 15 bits bajos, cantidad '
      'después; ver `InventoryPouch8.cs`).')
    w('- **Medallas y dinero**: `KMisc` = **0x1B882B09**: byte 0x00 = medallas (bits), u32 0x04 = dinero, u16 0x11C = PB.')
    w('- **Entrenador**: `KMyStatus` = **0xF25C070E** (nombre, ID, sexo, idioma).')
    w('')
    w('### PK8: un Pokémon (0x148 guardado, 0x158 en el equipo)')
    w('')
    w(tabla(['Offset', 'Campo'], [
        ('0x00', 'Clave de cifrado (u32)'), ('0x06', 'Suma de comprobación (u16)'), ('0x08', 'Especie (u16)'), ('0x0A', 'Objeto (u16)'),
        ('0x0C', 'ID/SID (u32)'), ('0x10', 'Experiencia (u32)'), ('0x14', 'Habilidad (u16)'), ('0x16', 'Hueco de habilidad (bits 0-2), puede gigamax (bit 4)'),
        ('0x1C', 'PID (u32)'), ('0x20', 'Naturaleza'), ('0x21', 'Naturaleza de estadísticas (menta)'), ('0x22', 'Sexo (bits 2-3)'),
        ('0x24', 'Forma'), ('0x26-0x2B', 'EV (PS, At, Def, Vel, AtE, DefE)'), ('0x72-0x78', 'Movimientos 1-4 (u16)'),
        ('0x7A-0x7D', 'PP 1-4'), ('0x7E-0x81', 'Más PP 1-4'), ('0x8A', 'PS actuales (u16)'), ('0x8C', 'IV (u32, 5 bits cada uno) + huevo (bit 30)'),
        ('0x90', 'Nivel dinamax'), ('0x94', 'Estado alterado (u32)'), ('0x112', 'Amistad'), ('0x148', 'Nivel (solo equipo)'),
        ('0x14A', 'PS máximos (solo equipo)'), ('0x14C-0x154', 'At, Def, Vel, AtE, DefE (solo equipo)')]))
    w('')
    w('El PK8 va cifrado igual que en Y (barajado de bloques de 0x50 con la clave de 0x00 y XOR con LCRNG): '
      'mismo algoritmo que PK6/PK7, con 4 bloques de 0x50. El vial de Y escribe PS y PP en memoria; en Espada habría que '
      'encontrar el equipo en la memoria de Ryujinx (buscar el bloque del equipo descifrado) o escribir la partida.')
    w('')
    w('### Todos los bloques conocidos de la partida')
    w('')
    w(tabla(['Bloque', 'Clave', 'Qué es'], [(b['nombre'], b['clave'], b['nota']) for b in bloques]))
    w('')

    # ---- 11. romfs
    w('## 11. Dónde está cada cosa dentro del juego (para el randomizador)')
    w('')
    w('Rutas del RomFS según pkNX (el editor de Espada/Escudo de la misma gente que PKHeX). **Sin comprobar en nuestro .xci**.')
    w('')
    w(tabla(['Qué', 'Ruta en el RomFS', 'Formato'], [
        ('Estadísticas, tipos, habilidades, MT/DT', 'bin/pml/personal/personal_total.bin', '0xB0 por entrada, como § 3 (offsets en PersonalInfo8SWSH.cs)'),
        ('Movimientos por nivel', 'bin/pml/waza_oboe/wazaoboe_total.bin', '0x104 por entrada: (u16 movimiento, u16 nivel) hasta 0xFFFF'),
        ('Movimientos huevo', 'bin/pml/tamago_waza/', 'u16 lista por especie'),
        ('Evoluciones', 'bin/pml/evolution/evo_XXX.bin', '8 entradas de 8 bytes: u16 método, u16 argumento, u16 especie, u8 forma, u8 nivel'),
        ('Movimientos (potencia, tipo...)', 'bin/pml/waza/waza0000.wazabin ...', 'FlatBuffers, uno por movimiento'),
        ('Entrenadores', 'bin/trainer/trainer_data/, trainer_poke/', 'datos del entrenador + 0x20 por Pokémon'),
        ('Encuentros salvajes, fijos, regalos, tiendas', 'bin/archive/field/resident/data_table.gfpak', 'gfpak (comprimido con Oodle) con FlatBuffers: encount_k.bin, encount_t.bin, ...'),
        ('Textos', 'bin/message/Spanish/', '.dat cifrados (formato de Gen 7/8)')]))
    w('')
    w('Los cambios se cargan sin tocar el .xci con **LayeredFS** de Ryujinx: '
      '`portable/mods/contents/0100abf008968000/<nombre del mod>/romfs/<misma ruta>`. Así funciona también el mod de Y en Citra.')
    w('')
    w('Para sacar el RomFS: `hactool -k prod.keys --romfsdir=romfs <el .nca del programa>` (primero `hactool -t xci --securedir=secure '
      'Pokemon Sword.xci`), o en Ryujinx: clic derecho en el juego > Extraer datos > RomFS.')
    w('')

    # ---- 12. referencia
    w('## 12. Tablas de referencia')
    w('')
    w('Tipos (número del juego): ' + ', '.join(f'{i} {t}' for i, t in enumerate(TIPOS)) + '.')
    w('')
    w('Naturalezas (número del juego): ' + ', '.join(f'{i} {t}' for i, t in enumerate(NATURALEZAS)) + '.')
    w('')
    w('### Objetos (número del juego)')
    w('')
    w(', '.join(f'{i} {o}' for i, o in enumerate(OBJETOS) if o and i) + '.')
    w('')
    ruta.write_text('\n'.join(L) + '\n', encoding='utf-8')
