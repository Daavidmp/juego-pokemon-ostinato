"""Gente de fondo en la discoteca (mapa 20): los 12 personajes nuevos (disco_*) y vecinos que ya había (los de la cola del
teatro y la tiquera). Son eventos sin texto, con su animación en el sitio (step_anime) los que bailan, beben o charlan.

  python3 poblar_mapa20.py <carpeta del juego> [--escribir]

- Se quitan antes los eventos que puso este script (nombre que empieza por «Gente:»); los de la puerta (1-3) no se tocan.
- Pasillo libre para Kaia: de la puerta (x 14-16, fila 22) a la escalera de la tarima (x 14-16, filas 9-10).
- El reservado del medio (mesa en 27,13) se deja libre: ahí se sienta Kaia con Lira en el guion de Sonaja.
Sin --escribir solo dibuja la previa (mapa con la gente) en la carpeta del script.
"""
import os
import shutil
import sys
import time

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal, rpg  # noqa: E402
from devkit.events import commands as c  # noqa: E402

JUEGO = sys.argv[1]
AQUI = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(JUEGO, "Data", "Map020.rxdata")
ABAJO, IZQ, DER, ARRIBA = 2, 4, 6, 8

# (nombre, gráfico, x, y, dirección, animado)
GENTE = [
    # barra
    ("camarera", "disco_camarera", 3, 11, DER, True),
    ("chico barra", "disco_barra_chico", 8, 11, IZQ, True),
    ("chica gafas", "disco_charla_chica", 8, 14, DER, True),
    ("vecina charla", "mujer1", 9, 14, IZQ, False),
    ("veterano", "veterano", 13, 20, ARRIBA, False),    # en (8,16) cerraba el paso a la barra
    # pista (el pasillo x 14-16 queda libre)
    ("baile setentero", "disco_baile_dedo", 12, 14, ABAJO, True),
    ("baile lentejuelas", "disco_baile_giro", 18, 13, ABAJO, True),
    ("baile robot", "disco_baile_robot", 19, 16, IZQ, True),
    ("baile saltos", "disco_baile_salto", 12, 17, DER, True),
    ("baile abuelo", "disco_baile_abuelo", 17, 17, ABAJO, True),
    ("baile chaval", "chaval1", 11, 15, DER, True),
    ("baile chica", "chica1", 20, 14, IZQ, True),
    ("baile mujer", "mujer2", 13, 18, ARRIBA, True),
    # delante de la tarima, mirando al DJ
    ("mira tarima 1", "chaval2", 10, 11, ARRIBA, False),
    ("mira tarima 2", "criadora", 19, 11, ARRIBA, False),
    ("mira tarima 3", "operario", 21, 11, ARRIBA, False),
    # alrededor
    ("junto barandilla", "ornitologo", 23, 12, DER, False),
    ("mira pista", "campista", 9, 19, ARRIBA, False),
    ("mira pista 2", "pescador", 22, 18, IZQ, False),
    # reservados (el del medio, libre)
    ("traje", "disco_sentado_traje", 27, 6, ABAJO, True),
    ("pelirroja", "disco_sentada_risa", 28, 8, IZQ, True),
    ("dormida", "disco_sentada_dormida", 27, 18, ABAJO, True),
    ("abuelo reservado", "anciano1", 28, 20, IZQ, False),
    # guardarropa
    ("tiquera", "tiquera", 6, 20, IZQ, False),
    # --- segunda tanda (David: «necesito más gente») ---
    # pista
    ("baile chavala", "chavala1", 11, 13, DER, True),
    ("baile campista", "campista_chica", 13, 12, ABAJO, True),
    ("baile hombre", "hombre1", 17, 14, IZQ, True),
    ("baile campistaa", "campistaa", 20, 17, IZQ, True),
    ("baile chaval3", "chaval3", 18, 18, ARRIBA, True),
    ("baile veterana", "veterana", 11, 17, DER, True),
    ("baile operaria", "operaria", 19, 12, ABAJO, True),
    ("baile anciana", "anciana2", 13, 15, IZQ, True),
    # delante de la tarima
    ("mira tarima 4", "musico", 12, 11, ARRIBA, False),
    ("mira tarima 5", "tecnico", 17, 11, ARRIBA, False),
    ("mira tarima 6", "tramoyista", 22, 11, ARRIBA, False),
    # barra
    ("barra marinero", "marinero", 8, 13, IZQ, False),
    ("barra pintora", "pintora", 9, 12, IZQ, False),
    ("barra cocinero", "cocinero", 9, 16, IZQ, False),
    # arriba a la izquierda, junto a los altavoces
    ("altavoces 1", "montanero", 2, 7, ABAJO, False),
    ("altavoces 2", "anciano2", 5, 7, IZQ, False),
    ("altavoces 3", "asistente", 4, 7, DER, False),
    # abajo, entre el guardarropa y la pista
    ("guardarropa 1", "vecina", 5, 18, IZQ, False),
    ("guardarropa 2", "minero", 4, 18, DER, False),
    ("fotos", "fotografo", 11, 20, ARRIBA, False),
    ("charla 1", "cientifica", 20, 20, DER, False),
    ("charla 2", "cientifico", 21, 20, IZQ, False),
    ("panadero", "panadero", 19, 21, ARRIBA, False),
    ("tendero", "tendero", 12, 21, ARRIBA, False),
    # junto a las barandillas de los reservados
    ("barandilla 2", "espeleologa", 24, 19, DER, False),
    ("barandilla 3", "campista_chico", 24, 20, DER, False),
    # --- tercera tanda (David: «más gente»): vecinos repetidos, en otro sitio y mirando a otro lado ---
    # pista
    ("baile 3-1", "mujer1", 12, 13, DER, True),
    ("baile 3-2", "chaval2", 13, 16, ARRIBA, True),
    ("baile 3-3", "chica1", 11, 18, DER, True),
    ("baile 3-4", "hombre1", 12, 16, ABAJO, True),
    ("baile 3-5", "campista", 17, 12, ABAJO, True),
    ("baile 3-6", "mujer2", 18, 15, IZQ, True),
    ("baile 3-7", "chaval1", 19, 14, ABAJO, True),
    ("baile 3-8", "chavala1", 20, 16, IZQ, True),
    ("baile 3-9", "asistente", 18, 17, ARRIBA, True),
    ("baile 3-10", "criadora", 20, 12, ABAJO, True),
    # entre la barra y la pista
    ("barra 3-1", "anciana1", 10, 13, IZQ, False),
    ("barra 3-2", "chaval3", 10, 15, ARRIBA, True),
    ("barra 3-3", "veterana", 9, 17, IZQ, False),
    ("barra 3-4", "campista_chica", 10, 17, DER, False),
    # a la derecha de la pista
    ("derecha 3-1", "operaria", 21, 13, IZQ, True),
    ("derecha 3-2", "hombre1", 22, 15, IZQ, False),
    ("derecha 3-3", "mujer1", 21, 16, ARRIBA, True),
    ("derecha 3-4", "chica1", 22, 17, IZQ, False),
    # fondo de abajo
    ("abajo 3-1", "chaval2", 7, 21, ARRIBA, False),
    ("abajo 3-2", "mujer2", 8, 20, DER, False),
    ("abajo 3-3", "campistaa", 17, 21, ARRIBA, False),
    ("abajo 3-4", "anciano2", 22, 21, IZQ, False),
    # arriba a la izquierda
    ("altavoces 3-1", "vecina", 7, 7, IZQ, False),
    ("altavoces 3-2", "chavala1", 1, 7, DER, False),
]
# el camarero va y viene por detrás de la barra (x 2, filas 9-14)
CAMARERO = ("camarero", "disco_camarero", 2, 9, ABAJO, [ABAJO] * 5 + [ARRIBA] * 5)


def pagina(grafico, direccion, animado, ruta=None, fase=0):
    # fase: el fotograma con el que empieza; si todos empezaran en el 0 bailarian sincronizados
    p = rpg.event_page(
        commands=[], graphic=rpg.page_graphic(grafico, direction=direccion, pattern=fase), trigger=0,
        move_type=3 if ruta else 0, move_speed=3, move_frequency=3,
        route=rpg.move_route([rpg.move_command(c.STEP_BY_DIRECTION[d]) for d in ruta], repeat=True, skip=True) if ruta else None,
        walk_anime=True, step_anime=animado, direction_fix=bool(animado and not ruta))
    return p


mapa = marshal.load_file(F)
ev = mapa["events"]
for k in [k for k, e in ev.items() if str(e["name"]).startswith("Gente:")]:
    del ev[k]
libre = max(ev.keys()) + 1
ocupadas = {(e["x"], e["y"]) for e in ev.values()}
for nombre, grafico, x, y, d, anim in GENTE:
    assert (x, y) not in ocupadas, (nombre, x, y)
    assert not (14 <= x <= 16 and 9 <= y <= 22), ("pasillo de Kaia", nombre)
    assert os.path.exists(os.path.join(JUEGO, "Graphics", "Characters", grafico + ".png")), grafico
    ev[libre] = rpg.event(libre, "Gente: " + nombre, x, y, [pagina(grafico, d, anim, fase=(x * 7 + y * 3) % 4 if anim else 0)])
    ocupadas.add((x, y))
    libre += 1
nombre, grafico, x, y, d, ruta = CAMARERO
ev[libre] = rpg.event(libre, "Gente: " + nombre, x, y, [pagina(grafico, d, True, ruta)])
print(len(GENTE) + 1, "personas; eventos ahora:", sorted(ev.keys()))

if "--escribir" in sys.argv:
    copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    shutil.copy(F, copia)
    marshal.dump_file(F, mapa)
    print("escrito; copia en", copia)
