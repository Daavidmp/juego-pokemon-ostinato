"""(Ya aplicado el 2026-11-30 sobre copias/20261130_122832: NO volver a ejecutarlo sobre el mapa actual.)
Parches de la Ciudad Gimnasio (mapa 19, 111x63) sobre lo troceado: restos y fondos de objetos mal recortados.
   python3 parches_ciudad.py <carpeta del juego> <carpeta de salida> [--escribir]
Sin --escribir deja la vista previa (mapa entero y un antes/despues de cada parche). Con --escribir guarda Map019,
Tilesets y Ciudad_Gimnasio_grande.png (RPG Maker cerrado; copia de lo anterior en recursos/ciudad_mejoras/copias).

Cada parche cambia pixeles del mapa: lo que se tapa se pinta en la capa 0 y se vacia en las capas 1 y 2 (asi lo de
encima no lo vuelve a tapar). Despues solo las casillas que han cambiado pasan a tiles nuevos, con el MISMO paso y
prioridad que el tile que habia en esa casilla y capa.
"""
import colorsys
import math
import os
import shutil
import sys
import time

import numpy as np

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

JUEGO, SALIDA = sys.argv[1], sys.argv[2]
ESCRIBIR = "--escribir" in sys.argv
T = 32
DATA = os.path.join(JUEGO, "Data")
TS_PNG = os.path.join(JUEGO, "Graphics", "Tilesets", "Ciudad_Gimnasio_grande.png")
mapa = marshal.load_file(os.path.join(DATA, "Map019.rxdata"))
tilesets = marshal.load_file(os.path.join(DATA, "Tilesets.rxdata"))
ts = tilesets[50]
D, P, Q, TT = mapa["data"], ts["passages"], ts["priorities"], ts["terrain_tags"]
hoja = Image.open(TS_PNG).convert("RGBA")
MW, MH = D.xsize, D.ysize
W, H = MW * T, MH * T


def tile_img(tid):
    i = tid - 384
    return hoja.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T))


# --- una imagen RGBA por capa ---
CAPAS = []
for z in range(3):
    im = Image.new("RGBA", (W, H))
    for y in range(MH):
        for x in range(MW):
            tid = D[x, y, z]
            if tid >= 384:
                im.paste(tile_img(tid), (x * T, y * T))
    CAPAS.append(np.asarray(im).copy())
ORIG = [c.copy() for c in CAPAS]


def compuesta():
    out = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    for c in CAPAS:
        out.alpha_composite(Image.fromarray(c))
    return np.asarray(out.convert("RGB")).astype(np.int32)


C = compuesta()                                     # se va actualizando tras cada parche


def hsv(px):
    r, g, b = [v / 255 for v in px[:3]]
    return colorsys.rgb_to_hsv(r, g, b)


def es_acera(px):
    h, s, v = hsv(px)
    return s < 0.14 and 0.62 < v < 0.88


def es_hierba(px):
    h, s, v = hsv(px)
    return 0.17 < h < 0.42 and s > 0.25 and v > 0.45


def pintar(x, y, rgb):
    """lo que se ve en (x, y) pasa a ser rgb: en la capa 0, y las capas de encima vacias en ese pixel"""
    CAPAS[0][y, x] = (rgb[0], rgb[1], rgb[2], 255)
    CAPAS[1][y, x, 3] = 0
    CAPAS[2][y, x, 3] = 0
    C[y, x] = rgb[:3]


def rellenar(caja, dx, dy, mascara=None):
    """copia lo que se ve desde (x+dx, y+dy) en los pixeles de la caja (los de la mascara si se da)"""
    x0, y0, x1, y1 = caja
    fuente = C.copy()
    for y in range(y0, y1):
        for x in range(x0, x1):
            if mascara is None or mascara(x, y):
                pintar(x, y, fuente[y + dy, x + dx])


PARCHES = []                                         # (nombre, caja para el antes/despues)

# 1. rayas blancas: filas casi blancas enteras
def raya(x0, x1, y0, y1, nombre):
    filas = [y for y in range(y0, y1)
             if np.mean([(min(C[y, x]) > 232) for x in range(x0, x1)]) > 0.4]
    if not filas:
        print("  (sin raya en", nombre, ")")
        return
    a, b = min(filas), max(filas) + 1
    alto = b - a
    blanco = lambda x, y: min(C[y, x]) > 205        # la raya, tambien donde se aclara sobre la acera
    rellenar((x0, a, x1, b), 0, alto if a + 2 * alto < H else -alto, blanco)
    PARCHES.append((nombre, (x0, a - 40, min(x1, x0 + 330), b + 40)))
    print(f"  {nombre}: filas {a}-{b - 1}")


raya(0, 323, 995, 1020, "raya blanca (izquierda)")
raya(3360, 3552, 1380, 1440, "barra blanca (derecha)")

# 2. contornos fantasma sobre el muro de ladrillo de arriba (sin tejados, hiedra, contadores ni vallas)
CONTADORES = (1945, 120, 2010, 195)
def fantasma(x, y):
    if CONTADORES[0] <= x < CONTADORES[2] and CONTADORES[1] <= y < CONTADORES[3]:
        return False
    h, s, v = hsv(C[y, x])
    return v > 0.70 and s < 0.40


fuente = C.copy()
for y in range(96, 210):
    for x in range(1440, 2112):
        if fantasma(x, y):
            for dx in (64, -64, 128, -128):                 # ladrillo de al lado (el dibujo se repite cada 32 px)
                fx = x + dx
                if 0 <= fx < W and not fantasma(fx, y) and hsv(fuente[y, fx])[1] > 0.3:
                    pintar(x, y, fuente[y, fx])
                    break
PARCHES.append(("contornos fantasma en el muro", (1440, 90, 1800, 260)))

# 3. postes y palos sueltos
rellenar((1462, 188, 1492, 297), -64, 0)                                          # x 46: palo y cuerda
PARCHES.append(("postes sueltos x 46", (1400, 150, 1560, 320)))
rellenar((606, 1076, 620, 1176), -64, 0)                                          # x 19: palo naranja
PARCHES.append(("palo x 19", (560, 1050, 700, 1200)))
rellenar((286, 896, 306, 1013), -32, 0, lambda x, y: not es_acera(C[y, x]))       # x 9: palito y punta
PARCHES.append(("palito junto a la senal", (240, 870, 360, 1030)))
rellenar((2060, 856, 2083, 977), 22, 0)                                           # x 64,7: tabla (adoquin y muro de su derecha)
PARCHES.append(("tabla x 64,7", (2020, 830, 2140, 1000)))
rellenar((2158, 1486, 2174, 1702), -64, 0, lambda x, y: not es_hierba(C[y, x]))   # x 67,8: palo y puntos
PARCHES.append(("palo x 67,8", (2110, 1460, 2250, 1720)))

# 4. franja de cesped junto al gimnasio: el adoquin entra con un borde ondulado (como en las filas 17-18)
y0, y1 = 333, 541
for y in range(y0, y1):
    xe = next((x for x in range(590, 660) if not es_hierba(C[y, x])), None)
    if xe is None:
        continue
    o = int(round(6 + 5 * math.sin(y / 9.0) + 3 * math.sin(y / 3.7 + 1.3)))   # 0-14 px de ondulacion
    o = max(0, min(14, o))
    for x in range(xe - o, xe):
        if es_hierba(C[y, x]):
            pintar(x, y, C[y, x + 64])
    if o > 0:
        pintar(xe - o, y, (93, 95, 104))                                       # contorno de la piedra
PARCHES.append(("borde del cesped del gimnasio", (540, 300, 720, 570)))

# 5. farolas con su trozo de acera pegado (una a una: el automatico confundia trozos de farola con suelo)
def es_farola(p):
    h, s_, v = hsv(p)
    return (v < 0.5 and s_ > 0.12) or (p[0] > 200 and p[1] > 140 and p[2] < 150)


def espejo(cx, ya, yb, media=26):
    """la acera dentro de la caja de la farola se rellena con lo que hay fuera de la caja, en espejo"""
    fuente = C.copy()
    x0, x1 = cx - media, cx + media
    for y in range(ya, yb):
        for x in range(x0, x1):
            p = fuente[y, x]
            if es_acera(p) and not (p[0] > 230 and p[1] > 200):
                borde = x0 - 1 if x - x0 < x1 - x else x1
                pintar(x, y, fuente[y, 2 * borde - x])
    PARCHES.append((f"farola {cx // T},{ya // T}", (cx - 60, ya - 20, cx + 60, yb + 20)))


espejo(1367, 242, 404)                                   # x 42, fila 8
def borde_cesped(cx, media=30, ya=1730, yb=1830):
    """detras del farol (fila 56) el borde ondulado acera/cesped quedo tapado por un rectangulo de acera: se une el
    borde de los dos lados en linea recta y por debajo de esa linea la acera pasa a cesped (de la columna de fuera)"""
    fuente = C.copy()
    x0, x1 = cx - media, cx + media
    def borde(x):
        return next((y for y in range(ya, yb) if es_hierba(fuente[y, x])), yb)
    e0, e1 = borde(x0 - 1), borde(x1)
    for x in range(x0, x1):
        ey = e0 + (e1 - e0) * (x - x0) / (x1 - x0)
        lado = x0 - 1 if x - x0 < x1 - x else x1
        for y in range(int(ey), yb):
            p = fuente[y, x]
            if es_acera(p) and not (p[0] > 230 and p[1] > 200):
                pintar(x, y, fuente[y, 2 * lado - x])
    PARCHES.append((f"farola {cx // T},56", (cx - 60, ya, cx + 60, yb)))


borde_cesped(1367)                                        # x 42, fila 56
borde_cesped(1607)                                        # x 50, fila 56
# x 42, fila 14: el rectangulo gris de la base, con lo de encima (cesped a la izquierda, asfalto a la derecha)
rellenar((1334, 512, 1366, 606), 0, -160, lambda x, y: es_acera(C[y, x]))
PARCHES.append(("farola 42,14", (1308, 417, 1428, 607)))

# 6. base cortada de la farola de x 7, fila 16 (le falta la mitad derecha): la mitad izquierda en espejo, solo
#    dentro de la farola; lo demas, acera de la derecha (a la izquierda esta la fachada).
cx, cy = 230, 528
fuente = C.copy()
poste = [x for y in range(cy + 40, cy + 60) for x in range(cx - 10, cx + 11) if es_farola(fuente[y, x])]
eje = int(round(np.mean(poste)))
for y in range(cy + 60, cy + 130):
    for x in range(eje - 18, eje + 19):
        izq = fuente[y, min(x, 2 * eje - x)]
        pintar(x, y, izq if not es_acera(izq) else fuente[y, x + 64])   # con sus brillos: todo lo que no es acera
PARCHES.append(("base de la farola x 7", (180, 470, 290, 680)))

# --- trocear lo que ha cambiado ---
siguiente = (hoja.height // T) * 8
nuevos, indice = [], {}
cambios = 0
for z in range(3):
    for y in range(MH):
        for x in range(MW):
            a = CAPAS[z][y * T:(y + 1) * T, x * T:(x + 1) * T]
            if np.array_equal(a, ORIG[z][y * T:(y + 1) * T, x * T:(x + 1) * T]):
                continue
            cambios += 1
            antes = D[x, y, z]
            if a[..., 3].max() == 0:
                D.values[x + y * MW + z * MW * MH] = 0
                continue
            pas, pri = (P[antes], Q[antes]) if antes else (0, 0)
            clave = (a.tobytes(), pas, pri)                # misma imagen con distinto paso = tiles distintos
            if clave not in indice:
                indice[clave] = 384 + siguiente + len(nuevos)
                nuevos.append((Image.fromarray(a), pas, pri))
            D.values[x + y * MW + z * MW * MH] = indice[clave]
print(f"casillas cambiadas: {cambios}, tiles nuevos: {len(nuevos)}")

filas = (len(nuevos) + 7) // 8
hoja2 = Image.new("RGBA", (hoja.width, (siguiente // 8 + filas) * T))
hoja2.paste(hoja, (0, 0))
total = 384 + siguiente + len(nuevos)
for tabla in (P, Q, TT):
    if total > tabla.xsize:
        tabla.values.extend([0] * (total - tabla.xsize))
        tabla.xsize = total
for k, (im, pas, pri) in enumerate(nuevos):
    i = siguiente + k
    hoja2.paste(im, ((i % 8) * T, (i // 8) * T))
    P.values[384 + i], Q.values[384 + i] = pas, pri
assert hoja2.height <= 32768, "el tileset pasa de 32768 px"
print("alto del tileset:", hoja2.height)

# --- vista previa ---
despues = Image.fromarray(compuesta().astype(np.uint8))
antes_img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
for c in ORIG:
    antes_img.alpha_composite(Image.fromarray(c))
antes_img = antes_img.convert("RGB")
despues.save(os.path.join(SALIDA, "parches_previa.png"))
fichas = []
for nombre, (x0, y0, x1, y1) in PARCHES:
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
    a, b = antes_img.crop((x0, y0, x1, y1)), despues.crop((x0, y0, x1, y1))
    e = 2 if max(a.width, a.height) < 260 else 1
    a, b = a.resize((a.width * e, a.height * e), Image.NEAREST), b.resize((b.width * e, b.height * e), Image.NEAREST)
    f = Image.new("RGB", (a.width * 2 + 8, a.height + 18), (25, 25, 25))
    f.paste(a, (0, 18)); f.paste(b, (a.width + 8, 18))
    ImageDraw.Draw(f).text((3, 3), nombre + "  (antes | despues)", fill=(255, 255, 255))
    fichas.append(f)
cols = 3
anchos = [max(f.width for f in fichas[i::cols]) for i in range(cols)]
altos = [max(f.height for f in fichas[i:i + cols]) for i in range(0, len(fichas), cols)]
hoja_prev = Image.new("RGB", (sum(anchos) + 10 * cols, sum(altos) + 10 * len(altos)), (0, 0, 0))
yy = 0
for fila_i, i in enumerate(range(0, len(fichas), cols)):
    xx = 0
    for j, f in enumerate(fichas[i:i + cols]):
        hoja_prev.paste(f, (xx, yy)); xx += anchos[j] + 10
    yy += altos[fila_i] + 10
hoja_prev.save(os.path.join(SALIDA, "parches_antes_despues.png"))
print("previa en", SALIDA)

if ESCRIBIR:
    copia = os.path.join(JUEGO, "..", "recursos", "ciudad_mejoras", "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    for f in (os.path.join(DATA, "Map019.rxdata"), os.path.join(DATA, "Tilesets.rxdata"), TS_PNG):
        shutil.copy2(f, copia)
    marshal.dump_file(os.path.join(DATA, "Map019.rxdata"), mapa)
    marshal.dump_file(os.path.join(DATA, "Tilesets.rxdata"), tilesets)
    hoja2.save(TS_PNG)
    print("escrito; copia de lo anterior en", os.path.normpath(copia))
