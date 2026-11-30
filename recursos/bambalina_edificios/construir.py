"""Villa Bambalina (mapa 12) con los edificios nuevos de PixelLab, a la escala de Kaia.
   python3 construir.py <carpeta edificios> <salida> [--escribir]

1. Quita los edificios viejos (menos el Centro Pokemon): en su rectangulo, los tiles que no salen fuera de el.
2. Mete 4 filas de arboles arriba (para el teatro) y 6 filas encima del barranco central (old y=19, para la tramoya).
   Filas pares: el cesped (bloques de 4x4) y las copas (2 filas) siguen su patron; la costura del cesped queda
   debajo del barranco.
3. Pega cada edificio con su puerta centrada en una casilla y el umbral en el borde de la fila; trocea en tiles
   nuevos al final del tileset 25 (los de antes no se mueven: las farolas se buscan por id).
   Paso: bloqueada la casilla con >= 35 % de pixeles del edificio, salvo la puerta y la escalinata del teatro.
4. Mueve los eventos y los traslados de los mapas 11 y 14 que llegan aqui.
"""
import os
import shutil
import sys
import time
from collections import Counter

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image  # noqa: E402

ED, SAL = sys.argv[1], sys.argv[2]
ESCRIBIR = "--escribir" in sys.argv
J = "/mnt/c/Users/david.martinez/Documents/juego-pokemon-ostinato/Pokémon Ostinato/"
DATA = J + "Data/"
TS_PNG = J + "Graphics/Tilesets/Villa Bambalina.png"
T = 32
ARRIBA, MEDIO_EN, MEDIO = 4, 19, 6           # filas nuevas arriba; filas nuevas antes de la fila vieja 19


def nueva_y(y):
    return y + ARRIBA + (MEDIO if y >= MEDIO_EN else 0)


# --- 1. quitar edificios viejos ---
VIEJOS = {"teatro": (2, 0, 15, 7), "telas": (31, 1, 39, 8), "piedra": (40, 3, 46, 10), "roja_ne": (48, 6, 54, 12),
          "verde": (5, 11, 11, 18), "tramoya": (44, 12, 53, 19), "pintura": (8, 21, 16, 27),
          "tienda": (32, 22, 39, 30), "roja_se": (43, 21, 49, 27)}
mapa = marshal.load_file(DATA + "Map012.rxdata")
tilesets = marshal.load_file(DATA + "Tilesets.rxdata")
ts = tilesets[25]
P, Q, TT = ts["passages"], ts["priorities"], ts["terrain_tags"]
D = mapa["data"]
W, H = D.xsize, D.ysize
viejo = [[[D[x, y, z] for z in range(3)] for y in range(H)] for x in range(W)]   # viejo[x][y][z]
dentro = lambda x, y: any(a <= x < c and b <= y < d for a, b, c, d in VIEJOS.values())
fuera = [Counter(viejo[x][y][z] for x in range(W) for y in range(H) if not dentro(x, y)) for z in range(3)]
CESPED = {}
for y in range(H):
    for x in range(W):
        t0 = viejo[x][y][0]
        if 384 <= t0 < 416 and not dentro(x, y):
            CESPED.setdefault((x % 4, y % 4), Counter())[t0] += 1
limpias = 0
for x in range(W):
    for y in range(H):
        for z in range(3):
            t = viejo[x][y][z]
            if dentro(x, y) and t and t not in fuera[z]:
                viejo[x][y][z] = CESPED[(x % 4, y % 4)].most_common(1)[0][0] if z == 0 else 0
                limpias += 1
print("tiles de edificios viejos quitados:", limpias)

# --- 2. filas nuevas ---
es_cesped = lambda t: 384 <= t < 416 and (t - 384) % 8 < 4


def avanza(t, n):                                   # el mismo tile de cesped n filas mas abajo en su bloque 4x4
    k = t - 384
    return 384 + k % 8 + 8 * ((k // 8 + n) % 4)


H2 = H + ARRIBA + MEDIO
nuevo = [[[0, 0, 0] for _ in range(H2)] for _ in range(W)]
for x in range(W):
    for y in range(H):
        nuevo[x][nueva_y(y)] = list(viejo[x][y])
    # arriba: dos filas mas de arboles como los del borde de arriba (copa 696/704 en capa 2, tronco 728/736 en 1)
    for y in range(ARRIBA):
        t0 = viejo[x][y][0]
        nuevo[x][y] = [t0 if es_cesped(t0) else CESPED[(x % 4, y % 4)].most_common(1)[0][0], 728 + x % 2 + 8 * (y % 2), 696 + x % 2 + 8 * (y % 2)]
    # medio: la fila vieja 18 (o la 17 en el camino de la escalera) repetida, sin objetos
    src = 17 if 28 <= x <= 30 else 18
    t0, t1, t2 = viejo[x][src]
    for i in range(MEDIO):
        y = nueva_y(18) + 1 + i
        if src == 17:
            c0 = t0
        else:
            c0 = avanza(t0, i + 1) if es_cesped(t0) else CESPED[(x % 4, (19 + i) % 4)].most_common(1)[0][0]
        copa = lambda t: (t + 8 if t < 720 else t - 8) if i % 2 == 0 else t      # las copas alternan 712/720
        c1 = t1 if t1 in (835, 801, 840, 833) else (copa(t1) if t1 in (712, 713, 720, 721) else 0)
        c2 = t2 if t2 in (835, 801) else (copa(t2) if t2 in (712, 713, 720, 721) else 0)
        nuevo[x][y] = [c0, c1, c2]

# --- 3. edificios ---
#  nombre, fichero, x de la puerta en el dibujo, y del umbral en el dibujo, casilla de la puerta (mapa nuevo)
EDIF = [("teatro", "teatro_c", 200, 300, (8, 9)), ("telas", "telas_alta", 135, 236, (36, 11)),
        ("piedra", "casa_piedra", 65, 245, (43, 13)), ("roja_ne", "casa_roja", 80, 168, (51, 15)),
        ("verde", "taller_verde_alta", 145, 204, (9, 21)), ("tramoya", "tramoya", 117, 312, (47, 28)),
        ("pintura", "pintura_alta", 63, 220, (10, 36)), ("tienda", "tienda", 103, 183, (35, 37)),
        ("roja_se", "casa_roja", 80, 168, (46, 36))]
PASO_TEATRO = {(8, 9), (7, 10), (8, 10), (9, 10), (7, 11), (8, 11), (9, 11)}
hoja = Image.open(TS_PNG).convert("RGBA")
filas_hoja = hoja.height // T
capa_edif = Image.new("RGBA", (W * T, H2 * T))
for n, f, cx, uy, (dx, dy) in EDIF:
    im = Image.open(os.path.join(ED, f + ".png")).convert("RGBA")
    im = im.crop(im.getbbox())
    x0, y0 = dx * T + T // 2 - cx, (dy + 1) * T - uy
    capa_edif.alpha_composite(im, (x0, y0))
    print(f"{n:8s} {im.size} -> casillas x {x0 / T:.1f}-{(x0 + im.width) / T:.1f}, y {y0 / T:.1f}-{(y0 + im.height) / T:.1f}")


def tile_de(t):
    i = t - 384
    return hoja.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T))


nuevos, n_paso, n_prio, n_ter, indice = [], [], [], [], {}


def alta(img, pas, pri, ter):
    clave = (img.tobytes(), pas, pri, ter)
    if clave not in indice:
        indice[clave] = 384 + filas_hoja * 8 + len(nuevos)
        nuevos.append(img); n_paso.append(pas); n_prio.append(pri); n_ter.append(ter)
    return indice[clave]


alfa = capa_edif.getchannel("A")
bloqueadas = 0
for y in range(H2):
    for x in range(W):
        caja = (x * T, y * T, x * T + T, y * T + T)
        pieza = capa_edif.crop(caja)
        lleno = sum(1 for v in alfa.crop(caja).get_flattened_data() if v > 0) / (T * T)
        if lleno == 0:
            continue
        t2 = nuevo[x][y][2]
        base = tile_de(t2) if t2 >= 384 else Image.new("RGBA", (T, T))
        base.alpha_composite(pieza)
        bloq = lleno >= 0.35 and (x, y) not in PASO_TEATRO
        pas = 0x0f if bloq else (P[t2] if t2 else 0)
        if (x, y) in PASO_TEATRO:
            pas = 0
            for z in (0, 1):                           # la escalinata tapa lo que hubiera debajo
                if nuevo[x][y][z] and P[nuevo[x][y][z]] & 0x0f:
                    nuevo[x][y][z] = 0 if z else nuevo[x][y][z]
        bloqueadas += bloq
        nuevo[x][y][2] = alta(base, pas, 0 if lleno >= 0.35 else (Q[t2] if t2 else 0), TT[t2] if t2 else 0)
print(f"tiles nuevos: {len(nuevos)} ({(len(nuevos) + 7) // 8} filas de hoja), casillas bloqueadas: {bloqueadas}")

filas = (len(nuevos) + 7) // 8
hoja2 = Image.new("RGBA", (hoja.width, hoja.height + filas * T))
hoja2.paste(hoja, (0, 0))
for k, im in enumerate(nuevos):
    hoja2.paste(im, ((k % 8) * T, hoja.height + (k // 8) * T))
assert hoja2.height <= 32768, hoja2.height

# --- vista previa (capas 0-2 + Kaia delante de cada puerta) ---
cache = {}


def tile2(t):
    if t not in cache:
        i = t - 384
        cache[t] = hoja2.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T)) if t >= 384 else \
            Image.new("RGBA", (T, T), (255, 0, 255, 90))
    return cache[t]


prev = Image.new("RGBA", (W * T, H2 * T), (0, 0, 0, 255))
for z in range(3):
    for y in range(H2):
        for x in range(W):
            if nuevo[x][y][z]:
                prev.alpha_composite(tile2(nuevo[x][y][z]), (x * T, y * T))
kaia = Image.open(J + "Graphics/Characters/kaia.png").convert("RGBA").crop((0, 0, 64, 64))
for n, f, cx, uy, (dx, dy) in EDIF:
    prev.alpha_composite(kaia, (dx * T - 16, (dy + 2) * T - 64))
os.makedirs(SAL, exist_ok=True)
prev.save(os.path.join(SAL, "mapa12_nuevo.png"))

# --- 4. eventos y traslados ---
for e in mapa["events"].values():
    e["y"] = nueva_y(e["y"])
traslados = []
otros = {}
for mid in (11, 14):
    om = marshal.load_file(DATA + "Map%03d.rxdata" % mid)
    otros[mid] = om
    for e in om["events"].values():
        for p in e["pages"]:
            for c in p["list"]:
                if c["code"] == 201 and c["parameters"][0] == 0 and c["parameters"][1] == 12:
                    antes = list(c["parameters"][2:4])
                    c["parameters"][3] = nueva_y(c["parameters"][3])
                    traslados.append((mid, antes, list(c["parameters"][2:4])))
print("traslados al mapa 12:", traslados)
ev_mal = [(i, e["x"], e["y"]) for i, e in mapa["events"].items()
          if 0 <= e["x"] < W and 0 <= e["y"] < H2 and nuevo[e["x"]][e["y"]][2] >= 384 + filas_hoja * 8
          and n_paso[nuevo[e["x"]][e["y"]][2] - 384 - filas_hoja * 8] & 0x0f]
print("eventos encima de un edificio:", ev_mal)

if ESCRIBIR:
    copia = os.path.join(J, "..", "recursos", "bambalina_edificios", "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    for f in ("Map011.rxdata", "Map012.rxdata", "Map014.rxdata", "Tilesets.rxdata"):
        shutil.copy2(DATA + f, copia)
    shutil.copy2(TS_PNG, copia)
    D.xsize, D.ysize = W, H2
    D.values = [nuevo[x][y][z] for z in range(3) for y in range(H2) for x in range(W)]
    mapa["height"] = H2
    total = 384 + filas_hoja * 8 + len(nuevos)
    for tabla, vals in ((P, n_paso), (Q, n_prio), (TT, n_ter)):
        tabla.values = tabla.values[:384 + filas_hoja * 8] + [0] * (384 + filas_hoja * 8 - len(tabla.values)) + vals
        tabla.xsize = total
    marshal.dump_file(DATA + "Map012.rxdata", mapa)
    for mid, om in otros.items():
        marshal.dump_file(DATA + "Map%03d.rxdata" % mid, om)
    marshal.dump_file(DATA + "Tilesets.rxdata", tilesets)
    hoja2.save(TS_PNG)
    print("escrito; copia en", os.path.normpath(copia))

# --- mapa de paso de la vista previa: rojo = bloqueada (todas las capas, como RMXP) ---
pasos = prev.copy()
velo = Image.new("RGBA", (T, T), (255, 0, 0, 90))
for y in range(H2):
    for x in range(W):
        bl = False
        for z in (2, 1, 0):
            t = nuevo[x][y][z]
            if not t:
                continue
            pp = n_paso[t - 384 - filas_hoja * 8] if t >= 384 + filas_hoja * 8 else P[t]
            pr = n_prio[t - 384 - filas_hoja * 8] if t >= 384 + filas_hoja * 8 else Q[t]
            if pp & 0x0f == 0x0f:
                bl = True; break
            if pr == 0:
                break
        if bl:
            pasos.alpha_composite(velo, (x * T, y * T))
pasos.save(os.path.join(SAL, "mapa12_paso.png"))
