"""Gente de fondo en la discoteca (mapa 20), colocada de forma IRREGULAR para que quede natural, y el TORNEO.

  python3 poblar_mapa20.py <carpeta del juego> [--escribir] [--previa <carpeta>] [--semilla N]

Sin --escribir solo calcula y comprueba (no toca nada). La semilla decide la colocacion; la misma semilla da siempre lo mismo.

- A mano (FIJOS): el camarero, la barra, los reservados, el guardarropa y los que miran la tarima. El resto de la gente se
  genera: casillas al azar con mas densidad en la pista y menos en los bordes, parejas que charlan mirandose, bailarines en la
  pista, cada uno con su fase de animacion. Siempre quedan libres carriles de 1 casilla (con curvas) de la puerta a la escalera de
  la tarima, a la barra, a los reservados y al guardarropa, y la columna x=15 del pasillo de Kaia.
- TORNEO (escena 10 del guion de Sonaja): interruptor 96 «Sonaja: torneo (corro en la pista)». En ON, toda la gente de la sala se
  ACERCA andando entre 1 y 4 casillas al centro (cada uno distinto, saliendo en momentos distintos) sin entrar en el CIRCULO central
  (centro 15,15, radio 2,6): los que estaban dentro del circulo desaparecen y su gemelo aparece en el borde. Queda libre el hueco del
  sur (x 14-16, filas 17-22) por donde Kaia entra al corro. Interruptor 97 «Sonaja: el corro se deshace»: con el 96 y el 97 en ON, todos
  VUELVEN andando; despues se apagan los dos. Quien lleve el torneo enciende y apaga esos interruptores.
- Rutas con pasos relativos y «saltar si no se puede»: aunque alguien tropiece con otro, nadie entra en el circulo (cada paso solo
  acerca por un eje sin pasar del objetivo).
"""
import heapq
import os
import random
import shutil
import sys
import time
from collections import deque

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal, rpg  # noqa: E402
from devkit.events import commands as c  # noqa: E402

JUEGO = sys.argv[1]
SEMILLA = int(sys.argv[sys.argv.index("--semilla") + 1]) if "--semilla" in sys.argv else 20261216
AQUI = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(JUEGO, "Data", "Map020.rxdata")
ABAJO, IZQ, DER, ARRIBA = 2, 4, 6, 8
AVANCE = {ABAJO: (0, 1), IZQ: (-1, 0), DER: (1, 0), ARRIBA: (0, -1)}
SW_TORNEO, SW_FIN = 96, 97
CENTRO, R_CIRCULO = (15, 15), 2.6
HUECO_SUR = {(x, y) for x in (14, 15, 16) for y in range(17, 23)}          # por aqui entra Kaia al corro
SIN_PASO = HUECO_SUR | {(15, y) for y in range(9, 13)}                       # tampoco se ocupan en el torneo
rnd = random.Random(SEMILLA)

# (nombre, grafico, x, y, direccion, animado): a mano
FIJOS = [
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
    ]
CAMARERO = ("camarero", "disco_camarero", 2, 9, ABAJO, [ABAJO] * 5 + [ARRIBA] * 5)
NO_SE_MUEVEN = {"camarera", "chico barra", "camarero", "traje", "pelirroja", "dormida", "abuelo reservado", "tiquera"}

BAILE = ["disco_baile_dedo", "disco_baile_giro", "disco_baile_robot", "disco_baile_salto", "disco_baile_abuelo"]
SONAJA = ["sonaja_amiga1", "sonaja_amiga2", "sonaja_chaval", "sonaja_chico_bola", "sonaja_corro_chica", "sonaja_corro_chico",
          "sonaja_senor_banco", "sonaja_senora_altavoz", "sonaja_fregona"]
VECINOS = ["hombre1", "mujer1", "mujer2", "chaval1", "chaval2", "chaval3", "chavala1", "chica1", "campista", "campista_chica",
           "campista_chico", "campistaa", "criadora", "operario", "operaria", "ornitologo", "pescador", "anciano1", "anciano2",
           "anciana1", "anciana2", "veterano", "veterana", "marinero", "pintora", "cocinero", "montanero", "asistente", "vecina",
           "minero", "fotografo", "cientifica", "cientifico", "panadero", "tendero", "musico", "tecnico", "tramoyista",
           "espeleologa", "enfermera", "profesora", "senora_negro", "montanero_veterano", "disco_charla_chica"]


def existe(g):
    return os.path.exists(os.path.join(JUEGO, "Graphics", "Characters", g + ".png"))


BAILE, SONAJA, VECINOS = [[g for g in L if existe(g)] for L in (BAILE, SONAJA, VECINOS)]


def pagina(grafico, direccion, animado, ruta=None, fase=0, fija=True, cond=None, repetir=True, espera=0):
    pasos = [rpg.move_command(c.STEP_BY_DIRECTION[d]) for d in (ruta or [])]
    if espera and not repetir:
        pasos.insert(0, rpg.move_command(c.MV_WAIT, [espera]))
    return rpg.event_page(
        commands=[], graphic=rpg.page_graphic(grafico, direction=direccion, pattern=fase), condition=cond, trigger=0,
        move_type=3 if ruta else 0, move_speed=3, move_frequency=5 if not repetir else 3,
        route=rpg.move_route(pasos, repeat=repetir, skip=True) if ruta else None,
        walk_anime=True, step_anime=animado, direction_fix=bool(animado and not ruta and fija))


def invisible(cond=None):
    return rpg.event_page(commands=[], graphic=rpg.page_graphic(""), condition=cond, through=True)


def cond(*sw):
    k = {}
    if len(sw) > 0:
        k.update(switch1_valid=True, switch1_id=sw[0])
    if len(sw) > 1:
        k.update(switch2_valid=True, switch2_id=sw[1])
    return rpg.page_condition(**k)


mapa = marshal.load_file(F)
ev = mapa["events"]
ts = marshal.load_file(os.path.join(JUEGO, "Data", "Tilesets.rxdata"))[mapa["tileset_id"]]
D, ANCHO, ALTO = mapa["data"], mapa["width"], mapa["height"]


def libre(x, y):
    if not (0 <= x < ANCHO and 0 <= y < ALTO):
        return False
    for z in (2, 1, 0):
        t = D[x, y, z]
        if t == 0:
            continue
        if ts["passages"][t] & 0x0f == 0x0f:
            return False
        if ts["priorities"][t] == 0:
            return True
    return True


def dist(x, y):
    return ((x - CENTRO[0]) ** 2 + (y - CENTRO[1]) ** 2) ** 0.5


for k in [k for k, e in ev.items() if str(e["name"]).startswith("Gente:")]:
    del ev[k]
puertas = {(e["x"], e["y"]) for e in ev.values()}
PUERTA = (15, 21)

# ---------- personas: (nombre, grafico, x, y, direccion, animado, mueve) ----------
gente = []
ocupadas = set(puertas)
for nombre, g, x, y, d, a in FIJOS:
    assert (x, y) not in ocupadas, (nombre, x, y)
    assert existe(g), g
    gente.append([nombre, g, x, y, d, a, nombre not in NO_SE_MUEVEN])
    ocupadas.add((x, y))
reservadas_camarero = {(2, y) for y in range(9, 15)}
ocupadas |= reservadas_camarero


# ---------- carriles libres: caminos de 1 casilla con curvas ----------
def camino(a, b, bloq):
    """Dijkstra con costes al azar: caminos distintos y con curvas."""
    coste = {a: 0.0}
    pq = [(0.0, a)]
    prev = {a: None}
    while pq:
        cst, p = heapq.heappop(pq)
        if p == b:
            break
        if cst > coste.get(p, 1e9):
            continue
        for dx, dy in AVANCE.values():
            n = (p[0] + dx, p[1] + dy)
            if not libre(*n) or n in bloq:
                continue
            nc = cst + 1 + rnd.random() * 1.6
            if nc < coste.get(n, 1e9):
                coste[n] = nc
                prev[n] = p
                heapq.heappush(pq, (nc, n))
    out, p = [], b
    while p is not None and p in prev:
        out.append(p)
        p = prev[p]
    return out


def cercana(x, y, cond_x=lambda px, py: True):
    cand = [(px, py) for py in range(ALTO) for px in range(ANCHO)
            if libre(px, py) and (px, py) not in ocupadas and cond_x(px, py)]
    return min(cand, key=lambda p: abs(p[0] - x) + abs(p[1] - y))


bloq_fijas = set(ocupadas)
anclas = [(15, 10), cercana(8, 13, lambda px, py: px <= 10), cercana(24, 14, lambda px, py: px >= 22),
          cercana(24, 18, lambda px, py: px >= 22), cercana(7, 20, lambda px, py: py >= 19 and px <= 12), (15, 11)]
reservadas = {(15, y) for y in range(9, 22)}
for a in anclas:
    reservadas |= set(camino(PUERTA, a, bloq_fijas))
reservadas |= {PUERTA}

# ---------- relleno irregular ----------
def densidad(x, y):
    if 10 <= x <= 21 and 12 <= y <= 19:
        return 0.88                                  # la pista
    if y == 11:
        return 0.72                                  # delante de la tarima
    if 8 <= x <= 10 and 11 <= y <= 17:
        return 0.68                                  # junto a la barra
    if x >= 22 and 11 <= y <= 19:
        return 0.66                                  # lado de los reservados
    if y >= 20:
        return 0.68                                  # entrada
    return 0.58


def zona(x, y):
    if 10 <= x <= 21 and 12 <= y <= 19:
        return "pista"
    if y <= 12:
        return "tarima"
    if x <= 10:
        return "barra"
    if x >= 22:
        return "derecha"
    return "abajo"


cand = [(x, y) for y in range(ALTO) for x in range(ANCHO)
        if libre(x, y) and (x, y) not in ocupadas and (x, y) not in reservadas and y >= 6 and y != 22
        and not (x >= 8 and y <= 10)]      # nadie en la tarima, la escalera ni el paso al primer reservado
rnd.shuffle(cand)
mezcla = []
while len(mezcla) < 400:
    lote = VECINOS * 2 + SONAJA * 2 + BAILE * 2
    rnd.shuffle(lote)
    mezcla += lote
cuenta = {}
usadas = set()


def grafico_para(z):
    pref = (SONAJA + BAILE) if z == "pista" and rnd.random() < 0.6 else None
    for _ in range(60):
        g = rnd.choice(pref) if pref else mezcla.pop()
        if cuenta.get(g, 0) < (5 if g in BAILE else 7):
            cuenta[g] = cuenta.get(g, 0) + 1
            return g
    return rnd.choice(VECINOS)


def hacia(x, y, tx, ty):
    dx, dy = tx - x, ty - y
    return (DER if dx > 0 else IZQ) if abs(dx) > abs(dy) else (ABAJO if dy > 0 else ARRIBA)


n_auto = 0
for (x, y) in cand:
    if (x, y) in usadas or (x, y) in ocupadas or rnd.random() > densidad(x, y):
        continue
    z = zona(x, y)
    vecinos = [(x + dx, y + dy) for dx, dy in AVANCE.values()
               if (x + dx, y + dy) in cand and (x + dx, y + dy) not in usadas and (x + dx, y + dy) not in ocupadas]
    if vecinos and rnd.random() < 0.26:                 # pareja charlando, mirandose
        bx, by = rnd.choice(vecinos)
        for (px, py, qx, qy) in ((x, y, bx, by), (bx, by, x, y)):
            gente.append(["auto %d" % (len(gente) + 1), grafico_para(z), px, py, hacia(px, py, qx, qy), False, True])
            usadas.add((px, py))
            ocupadas.add((px, py))
        continue
    if z == "pista":
        d = rnd.choice([ABAJO, IZQ, DER, ARRIBA]) if rnd.random() < 0.6 else hacia(x, y, *CENTRO)
        anim = rnd.random() < 0.85
    elif z == "tarima":
        d, anim = (ARRIBA if rnd.random() < 0.7 else rnd.choice([IZQ, DER, ABAJO])), rnd.random() < 0.2
    elif z == "barra":
        d, anim = (IZQ if rnd.random() < 0.55 else rnd.choice([ABAJO, ARRIBA, DER])), rnd.random() < 0.3
    elif z == "derecha":
        d, anim = (IZQ if rnd.random() < 0.45 else rnd.choice([ABAJO, ARRIBA, DER])), rnd.random() < 0.3
    else:
        d, anim = (ARRIBA if rnd.random() < 0.5 else rnd.choice([IZQ, DER, ABAJO])), rnd.random() < 0.4
    gente.append(["auto %d" % (len(gente) + 1), grafico_para(z), x, y, d, anim, True])
    usadas.add((x, y))
    ocupadas.add((x, y))

# ---------- torneo: a donde va cada uno ----------
originales = {(g[2], g[3]) for g in gente} | puertas | reservadas_camarero
fijos_quietos = {(g[2], g[3]) for g in gente if not g[6]}
objetivos = set()
ruta_de, gemelos = {}, []
orden = list(range(len(gente)))
rnd.shuffle(orden)
for i in orden:
    nombre, g, x, y, d, anim, mueve = gente[i]
    if not mueve or not (8 <= x <= 25 and 11 <= y <= 21):
        continue
    if dist(x, y) <= R_CIRCULO:
        gemelos.append(i)
        continue
    pasos, cx, cy = [], x, y
    for _ in range(rnd.randint(1, 4)):
        dx, dy = CENTRO[0] - cx, CENTRO[1] - cy
        ejes = ["x", "y"] if abs(dx) > abs(dy) or (abs(dx) == abs(dy) and rnd.random() < 0.5) else ["y", "x"]
        dado = False
        for eje in ejes:
            if eje == "x" and dx != 0:
                dd, nx, ny = (DER if dx > 0 else IZQ), cx + (1 if dx > 0 else -1), cy
            elif eje == "y" and dy != 0:
                dd, nx, ny = (ABAJO if dy > 0 else ARRIBA), cx, cy + (1 if dy > 0 else -1)
            else:
                continue
            if (libre(nx, ny) and dist(nx, ny) > R_CIRCULO and (nx, ny) not in SIN_PASO and (nx, ny) not in fijos_quietos
                    and (nx, ny) not in objetivos and (nx, ny) not in puertas):
                pasos.append(dd)
                cx, cy = nx, ny
                dado = True
                break
        if not dado:
            break
    objetivos.add((cx, cy))
    if pasos:
        ruta_de[i] = pasos
# los que estaban dentro del circulo: su gemelo aparece en una casilla libre de siempre, junto al borde
vacias = [(x, y) for y in range(ALTO) for x in range(ANCHO) if libre(x, y) and (x, y) not in originales and (x, y) not in objetivos
          and (x, y) not in SIN_PASO and R_CIRCULO < dist(x, y) <= R_CIRCULO + 4.5]
gem_pos = {}
for i in gemelos:
    if not vacias:
        break
    p = min(vacias, key=lambda q: abs(q[0] - gente[i][2]) + abs(q[1] - gente[i][3]) + rnd.random())
    vacias.remove(p)
    gem_pos[i] = p

# ---------- escribir eventos ----------
libre_id = max(ev.keys()) + 1
for i, (nombre, g, x, y, d, anim, mueve) in enumerate(gente):
    fase = (x * 7 + y * 3) % 4 if anim else 0
    pgs = [pagina(g, d, anim, fase=fase)]
    if i in ruta_de:
        ida = ruta_de[i]
        vuelta = [{DER: IZQ, IZQ: DER, ABAJO: ARRIBA, ARRIBA: ABAJO}[p] for p in reversed(ida)]
        e1, e2 = rnd.randint(0, 50), rnd.randint(0, 50)
        pgs.append(pagina(g, d, anim, ruta=ida, fase=fase, fija=False, cond=cond(SW_TORNEO), repetir=False, espera=e1))
        pgs.append(pagina(g, d, anim, ruta=vuelta, fase=fase, fija=False, cond=cond(SW_TORNEO, SW_FIN), repetir=False, espera=e2))
    elif i in gemelos:                     # dentro del circulo: desaparece (y, si hay sitio, su gemelo sale en el borde)
        pgs.append(invisible(cond(SW_TORNEO)))
    ev[libre_id] = rpg.event(libre_id, "Gente: " + nombre, x, y, pgs)
    libre_id += 1
for i, (px, py) in gem_pos.items():
    nombre, g = gente[i][0], gente[i][1]
    d = hacia(px, py, *CENTRO)
    ev[libre_id] = rpg.event(libre_id, "Gente: gemelo de " + nombre, px, py,
                             [invisible(), pagina(g, d, True, fase=(px * 7 + py * 3) % 4, cond=cond(SW_TORNEO))])
    libre_id += 1
nombre, g, x, y, d, ruta = CAMARERO
ev[libre_id] = rpg.event(libre_id, "Gente: " + nombre, x, y, [pagina(g, d, True, ruta)])

# ---------- comprobaciones ----------
def alcanzables(bloq):
    seen, q = {PUERTA}, deque([PUERTA])
    while q:
        px, py = q.popleft()
        for dx, dy in AVANCE.values():
            n = (px + dx, py + dy)
            if n not in seen and libre(*n) and n not in bloq:
                seen.add(n)
                q.append(n)
    return seen


normal = {(g[2], g[3]) for g in gente} | puertas | reservadas_camarero
r1 = alcanzables(normal - {PUERTA})
assert all(a in r1 for a in anclas), [a for a in anclas if a not in r1]
final = ({(g[2], g[3]) for i, g in enumerate(gente) if i not in ruta_de and i not in gem_pos and i not in gemelos}
         | objetivos | set(gem_pos.values()) | puertas)
r2 = alcanzables(final - {PUERTA})
assert all((15, y) in r2 for y in range(17, 22)), "el hueco sur del torneo esta tapado"
assert any(dist(*p) <= R_CIRCULO + 1.5 for p in r2 if p in HUECO_SUR), "Kaia no llega al corro"
dentro = [p for p in final if dist(*p) <= R_CIRCULO]
assert not dentro, ("alguien en el circulo", dentro)
print("semilla %d: %d personas (%d a mano), %d se acercan en el torneo, %d gemelos; eventos: %d"
      % (SEMILLA, len(gente) + 1, len(FIJOS), len(ruta_de), len(gem_pos), len(ev)))
print("alcanzables normal: %d, torneo: %d; en el circulo central al empezar: %d"
      % (len(r1), len(r2), sum(1 for g in gente if dist(g[2], g[3]) <= R_CIRCULO)))

if "--previa" in sys.argv:        # un juego de pega (solo Data/Map020 y Tilesets + enlace a Graphics) para sacar fotos sin tocar el real
    P = sys.argv[sys.argv.index("--previa") + 1]
    os.makedirs(os.path.join(P, "Data"), exist_ok=True)
    shutil.copy(os.path.join(JUEGO, "Data", "Tilesets.rxdata"), os.path.join(P, "Data"))
    if not os.path.exists(os.path.join(P, "Graphics")):
        os.symlink(os.path.join(JUEGO, "Graphics"), os.path.join(P, "Graphics"))
    marshal.dump_file(os.path.join(P, "Data", "Map020.rxdata"), mapa)
    print("previa escrita en", P)

if "--escribir" in sys.argv:
    copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    shutil.copy(F, copia)
    marshal.dump_file(F, mapa)
    print("escrito; copia en", copia)
    FS = os.path.join(JUEGO, "Data", "System.rxdata")
    sistema = marshal.load_file(FS)
    nombres = {SW_TORNEO: "Sonaja: torneo (corro en la pista)", SW_FIN: "Sonaja: el corro se deshace"}
    cambia = False
    for k, nom in nombres.items():
        w = sistema["switches"][k]
        if not str(getattr(w, "value", w)).strip("b'\" "):
            if not cambia:
                shutil.copy(FS, copia)
            w.value = nom.encode("utf-8")
            cambia = True
    if cambia:
        marshal.dump_file(FS, sistema)
        print("interruptores 96 y 97 nombrados en System.rxdata")
