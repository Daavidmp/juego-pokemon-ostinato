"""Ciudad Sonaja (mapa 44) igual que el plano de Firefly, con todo a la escala de Kaia.
   python3 construir_sonaja.py [--escribir]           (piezas en piezas/, salida en salida/)

ESCALA: 12 px de la imagen de Firefly (plano_firefly.png, 1376x768) = 1 casilla -> mapa 115x64. A esa escala las casas
y los pisos de la foto miden lo mismo que los nuestros (a escala de Kaia), asi que todo cae donde esta en la foto.

SUELO: cada casilla de 12 px se clasifica por color (asfalto, acera, hierba, arena, bosque, montaña); lo que tapa un
edificio u objeto toma la clase de alrededor. Cada clase se pinta con sus tiles segun los vecinos:
- asfalto y acera en 9 trozos del tileset 58 (el bordillo va del lado que da a otra cosa), arena en 9 trozos,
  hierba de Exterior1;
- BOSQUE y MONTAÑAS como en Villa Bambalina: los arboles redondos de Exterior1 (copa, cuerpo que se repite y tronco, de
  dos en dos columnas) y el montículo de tierra de Exterior1 (borde, tierra, pared y pie). Se copian del tileset de Villa Bambalina
  (filas 39-49) al final del 58 con su paso y su prioridad.
OBJETOS: en el sitio de la foto (centro y pie en pixeles de la foto). Centro Pokemon y tienda SIN TOCAR.
Gimnasio y metro: los de la foto pasados a pixel art a su tamaño. Casas y pisos: PixelLab a escala de Kaia.
El tileset se rehace entero desde piezas/Ciudad_Sonaja_base.png cada vez.
"""
import colorsys
import os
import shutil
import sys
import time

import numpy as np

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
PIEZAS, SAL = os.path.join(AQUI, "piezas"), os.path.join(AQUI, "salida")
ESCRIBIR = "--escribir" in sys.argv
J = os.path.join(AQUI, "..", "..", "Pokémon Ostinato") + "/"
TS_PNG = J + "Graphics/Tilesets/Ciudad_Sonaja.png"
T, W, H, ESC = 32, 115, 64, 12
F = T / ESC                                    # pixeles del mapa por pixel de la foto
os.makedirs(SAL, exist_ok=True)
hoja = Image.open(os.path.join(PIEZAS, "Ciudad_Sonaja_base.png")).convert("RGBA")
FILAS0 = hoja.height // T
tilesets = marshal.load_file(J + "Data/Tilesets.rxdata")
ts25 = tilesets[25]
hoja25 = Image.open(J + "Graphics/Tilesets/Villa Bambalina.png").convert("RGBA")


def tid(c, r):
    return 384 + r * 8 + c


def recorte(h, i):
    k = i - 384
    return h.crop(((k % 8) * T, (k // 8) * T, (k % 8) * T + T, (k // 8) * T + T))


# ------------------------------------------------------------------ 1. plano de la foto
foto = np.asarray(Image.open(os.path.join(AQUI, "plano_firefly.png")).convert("RGB")).astype(float) / 255


def clase(p):
    h, s, v = colorsys.rgb_to_hsv(*p)
    if s < 0.09 and 0.36 < v < 0.62:
        return "A"
    if 0.08 < h < 0.20 and s < 0.30 and v > 0.70:
        return "S"
    if 0.09 < h < 0.17 and s >= 0.30 and v > 0.80:
        return "R"
    if 0.05 < h < 0.12 and s > 0.30 and 0.30 < v < 0.65:
        return "M"
    if 0.22 < h < 0.48 and s > 0.25:
        return "F" if v < 0.58 else "G"
    return "?"


cl = np.full((H, W), "?")
for y in range(H):
    for x in range(W):
        c = foto[y * ESC + 3:y * ESC + 9, min(x * ESC + 3, 1370):min(x * ESC + 9, 1376)].reshape(-1, 3)[::2]
        votos = {}
        for p in c:
            k = clase(p)
            votos[k] = votos.get(k, 0) + 1
        cl[y, x] = max(votos, key=votos.get)


def componentes(mask):
    lab = np.zeros(mask.shape, int)
    n = 0
    for y in range(H):
        for x in range(W):
            if mask[y, x] and not lab[y, x]:
                n += 1
                pila = [(y, x)]
                lab[y, x] = n
                while pila:
                    a, b = pila.pop()
                    for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if 0 <= c < H and 0 <= d < W and mask[c, d] and not lab[c, d]:
                            lab[c, d] = n
                            pila.append((c, d))
    return lab, n


# bosque y montaña: solo las manchas grandes pegadas al borde (lo de dentro son arboles, macetas, setos)
for k, minimo in (("F", 60), ("M", 30), ("R", 8), ("G", 4)):
    lab, n = componentes(cl == k)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        borde = ys.min() == 0 or xs.min() == 0 or ys.max() == H - 1 or xs.max() == W - 1
        if len(ys) < minimo or (k in "FM" and not borde):
            cl[ys, xs] = "?"
# el bosque llena los huecos de hierba entre sus copas
for _ in range(2):
    for y in range(H):
        for x in range(W):
            if cl[y, x] in "G?":
                v = [cl[y + a, x + b] for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))
                     if 0 <= y + a < H and 0 <= x + b < W]
                if v.count("F") >= 3:
                    cl[y, x] = "F"
# lo que tapa un edificio u objeto: la clase de alrededor
for _ in range(40):
    cambio = False
    nuevo = cl.copy()
    for y in range(H):
        for x in range(W):
            if cl[y, x] == "?":
                v = [cl[y + a, x + b] for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))
                     if 0 <= y + a < H and 0 <= x + b < W and cl[y + a, x + b] not in "?FM"]
                if v:
                    nuevo[y, x] = max(set(v), key=lambda k: (v.count(k), k == "S"))
                    cambio = True
    cl = nuevo
    if not cambio:
        break
cl[cl == "?"] = "G"
# el bosque llega hasta 2 casillas de la acera/calle/arena: todo lo verde mas lejos es bosque
lejos = np.ones((H, W), bool)
for y, x in zip(*np.where(np.isin(cl, list("SAR")))):
    lejos[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
cl[(cl == "G") & lejos] = "F"
# una casilla suelta rodeada de otra clase toma la de alrededor
for _ in range(2):
    nuevo = cl.copy()
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            v = [cl[y + a, x + b] for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))]
            moda = max(set(v), key=v.count)
            if v.count(moda) >= 3 and moda != cl[y, x]:
                nuevo[y, x] = moda
    cl = nuevo
# limpieza: trocitos sueltos de acera/asfalto/arena fuera, bordes de acera-hierba y montaña sin escalones
for k, minimo in (("S", 8), ("A", 8), ("R", 6)):
    lab, n = componentes(cl == k)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(ys) < minimo:
            cl[ys, xs] = "G"
for _ in range(3):
    nuevo = cl.copy()
    for y in range(H):
        for x in range(W):
            if cl[y, x] not in "SGM":
                continue
            v = [cl[y + a, x + b] for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and 0 <= y + a < H and 0 <= x + b < W]
            for k in "SGM":
                if k != cl[y, x] and v.count(k) >= 6 and (k != "M" or cl[y, x] == "G") and (cl[y, x] != "M" or k == "G"):
                    nuevo[y, x] = k
    cl = nuevo
# retoques a mano donde los colores de la foto engañan (los muros grises de la tienda parecen asfalto)
RETOQUES = [
    # bloque del Centro y la tienda: acera alrededor y el aparcamiento de la tienda cerrado por arriba
    ("F", 86, 0, 100, 9), ("S", 74, 9, 99, 25), ("A", 86, 10, 98, 24), ("G", 85, 15, 88, 24),
    # bloque del metro: una sola acera y el aparcamiento dentro, como en la foto
    ("S", 48, 42, 72, 56), ("A", 63, 44, 70, 55),
]
for k, x0, y0, x1, y1 in RETOQUES:
    cl[y0:y1, x0:x1] = k
# bosque en parejas de columnas (los arboles de Exterior1 miden 2 de ancho)
for y in range(H):
    for x in range(0, W - 1, 2):
        a, b = cl[y, x], cl[y, x + 1]
        if (a == "F") != (b == "F"):
            otro = b if a == "F" else a
            if otro in "SAR":
                cl[y, x] = cl[y, x + 1] = "G"
            else:
                cl[y, x] = cl[y, x + 1] = "F"
with open(os.path.join(SAL, "plano.txt"), "w") as f:
    for y in range(H):
        f.write("".join(cl[y]) + "\n")

# ------------------------------------------------------------------ 2. tiles nuevos
nuevos, n_pas, n_pri = [], [], []
base_id = 384 + FILAS0 * 8


def bloque(tiles, pas, pri):
    filas, cols = len(tiles), len(tiles[0])
    while len(nuevos) % 8:
        nuevos.append(None); n_pas.append(0); n_pri.append(0)
    ids = np.zeros((filas, cols), int)
    for c0 in range(0, cols, 8):
        for r in range(filas):
            for c in range(c0, c0 + 8):
                if c < cols and tiles[r][c] is not None:
                    ids[r, c] = base_id + len(nuevos)
                    nuevos.append(tiles[r][c]); n_pas.append(int(pas[r][c])); n_pri.append(int(pri[r][c]))
                else:
                    nuevos.append(None); n_pas.append(0); n_pri.append(0)
    return ids


EXT = {}
for r0, r1 in ((39, 50),):
    ids25 = [[tid(c, r) for c in range(8)] for r in range(r0, r1)]
    tiles = [[recorte(hoja25, i) for i in fila] for fila in ids25]
    pas = [[ts25["passages"][i] for i in fila] for fila in ids25]
    pri = [[ts25["priorities"][i] for i in fila] for fila in ids25]
    nuevo_ids = bloque(tiles, pas, pri)
    for r, fila in enumerate(ids25):
        for c, i in enumerate(fila):
            EXT[i] = int(nuevo_ids[r, c])

# ------------------------------------------------------------------ 3. suelo
L0 = np.zeros((H, W), int)
L1 = np.zeros((H, W), int)
L2 = np.zeros((H, W), int)
for y in range(H):
    for x in range(W):
        L0[y, x] = tid(x % 4, 2 + y % 4)
ACERA = {"tl": tid(2, 0), "t": tid(3, 0), "tr": tid(4, 0), "l": tid(5, 0), "c": tid(6, 0), "r": tid(7, 0),
         "bl": tid(0, 1), "b": tid(1, 1), "br": tid(2, 1)}
ARENA = {"tl": tid(0, 6), "t": tid(1, 6), "tr": tid(2, 6), "l": tid(0, 7), "c": tid(1, 7), "r": tid(2, 7),
         "bl": tid(0, 8), "b": tid(1, 8), "br": tid(2, 8)}


def es(y, x, k):
    if not (0 <= y < H and 0 <= x < W):
        return True
    return cl[y, x] in k


def nueve(y, x, k, piezas, otra="A"):
    n, s, o, e = not es(y - 1, x, k), not es(y + 1, x, k), not es(y, x - 1, k), not es(y, x + 1, k)
    if n and s:
        n, s = es(y - 1, x, otra), not es(y - 1, x, otra)
    if o and e:
        o, e = es(y, x - 1, otra), not es(y, x - 1, otra)
    v = "t" if n else "b" if s else ""
    h = "l" if o else "r" if e else ""
    return piezas[(v + h) or "c"]


for y in range(H):
    for x in range(W):
        k = cl[y, x]
        if k == "A":
            L0[y, x] = tid(0, 0)
        elif k == "S":
            L0[y, x] = nueve(y, x, "S", ACERA)
        elif k == "R":
            L0[y, x] = nueve(y, x, "R", ARENA, otra="G")


def corrida(y, x, k, dy):
    n = 0
    while 0 <= y + dy * (n + 1) < H and cl[y + dy * (n + 1), x] == k:
        n += 1
    return n


for y in range(H):
    for x in range(W):
        if cl[y, x] == "F":
            arriba, abajo = corrida(y, x, "F", -1), corrida(y, x, "F", 1)
            if y - arriba == 0:
                arriba = 9
            if y + abajo == H - 1:
                abajo = 9
            i = 736 if abajo == 0 else 728 if abajo == 1 else 696 if arriba == 0 else 704 if arriba == 1 \
                else (712 if y % 2 == 0 else 720)
            L2[y, x] = EXT[i + x % 2]
        elif cl[y, x] == "M":
            arriba, abajo = corrida(y, x, "M", -1), corrida(y, x, "M", 1)
            if y - arriba == 0:
                arriba = 9
            if y + abajo == H - 1:
                abajo = 9
            # el montículo de tierra de Exterior1 (filas 45-49): borde, tierra (753/754, sin costura), pared y pie
            fr = 49 if abajo == 0 else 48 if abajo == 1 else 47 if abajo == 2 else 45 if arriba == 0 else 46
            fc = 0 if not es(y, x - 1, "M") else 3 if not es(y, x + 1, "M") else 1 + x % 2
            L1[y, x] = EXT[tid(fc, fr)]

# ------------------------------------------------------------------ 4. piezas
def lienzo(img, desp_x):
    img = img.crop(img.getbbox())
    ancho = -(-(desp_x + img.width) // T) * T
    alto = -(-img.height // T) * T
    out = Image.new("RGBA", (ancho, alto))
    out.alpha_composite(img, (desp_x, alto - img.height))
    return out


def abre(n):
    im = Image.open(os.path.join(PIEZAS, n)).convert("RGBA")
    return im.crop(im.getbbox())


def seto_h(n):
    izq, der, mid = hoja.crop((192, 896, 224, 960)), hoja.crop((224, 896, 256, 960)), hoja.crop((64, 896, 96, 960))
    im = Image.new("RGBA", (n * T, 64))
    im.alpha_composite(izq, (0, 0))
    for k in range(1, n - 1):
        im.alpha_composite(mid, (k * T, 0))
    im.alpha_composite(der, ((n - 1) * T, 0))
    return im.crop(im.getbbox())


def seto_v(n):
    mata = hoja.crop((160, 896, 192, 958))
    filas = np.where((np.asarray(mata)[..., 3] > 0).any(1))[0]
    top, bot = mata.crop((0, filas[0], T, filas[0] + 24)), mata.crop((0, filas[-1] - 23, T, filas[-1] + 1))
    lado = hoja.crop((0, 960, 32, 992))
    im = Image.new("RGBA", (T, n * T))
    for k in range(n):
        im.alpha_composite(lado, (0, k * T))
    im.alpha_composite(top, (0, 0))
    im.alpha_composite(bot, (0, n * T - 24))
    return im


def pino_limpio():
    a = np.asarray(hoja.crop((192, 1376, 256, 1472))).copy()
    claro = (a[..., 1] > 150) & (a[..., 0] > 90) & (np.arange(a.shape[0])[:, None] > a.shape[0] - 8)
    a[claro, 3] = 0
    return Image.fromarray(a)


IMG = {
    "gimnasio": abre("gimnasio_ff.png"), "metro": abre("metro_ff.png"), "casa": abre("casa.png"),
    "pisos_amarillo": abre("pisos_amarillo.png"), "pisos_rojo": abre("pisos_rojo.png"),
    "pisos_azul": abre("pisos_azul.png"), "pisos_verde": abre("pisos_verde.png"), "pino": pino_limpio(),
}
for n in (4, 5, 8):
    IMG[f"seto_v{n}"] = seto_v(n)
for n in (4, 6, 7, 8):
    IMG[f"seto_h{n}"] = seto_h(n)
EXIST = {
    "centro": ((1, 55), 7, 8, "edificio"), "tienda": ((0, 64), 6, 6, "edificio"), "fuente": ((0, 106), 5, 5, "edificio"),
    "farola": ((6, 126), 1, 4, "alto"), "maceta": ((4, 126), 2, 3, "alto"), "papeleras": ((0, 126), 3, 2, "edificio"),
    "banco": ((0, 130), 3, 2, "edificio"), "jardinera": ((3, 130), 3, 2, "edificio"), "tablon": ((6, 130), 2, 2, "alto"),
    "poste": ((0, 132), 1, 1, "alto"), "pantalla": ((1, 132), 1, 2, "alto"),
    "buzon": ((5, 26), 1, 2, "alto"), "info": ((4, 26), 1, 2, "alto"), "reciclaje": ((2, 126), 1, 2, "edificio"),
    "coche_rosa": ((0, 142), 4, 2, "edificio"), "coche_gris": ((0, 144), 4, 2, "edificio"),
    "coche_morado": ((0, 140), 4, 2, "edificio"),
    "flores_rosa": ((5, 5), 1, 1, "suelo"), "flores_mix": ((6, 6), 1, 1, "suelo"),
}
TIPO = {"pino": "alto"}


def propiedades(img, tipo):
    cols, filas = img.width // T, img.height // T
    a = np.asarray(img)[..., 3] > 0
    cob = a.reshape(filas, T, cols, T).mean((1, 3))
    abajo = a.reshape(filas, T, cols, T)[:, T // 2:].mean((1, 3))
    pas = np.zeros((filas, cols), int)
    pri = np.zeros((filas, cols), int)
    ult = np.where(cob.any(1))[0][-1]
    for r in range(filas):
        for c in range(cols):
            if cob[r, c] == 0 or tipo == "suelo":
                continue
            if tipo == "edificio":
                if cob[r, c] >= 0.35:
                    pas[r, c] = 0x0f
                elif abajo[r, c] > cob[r, c]:
                    pri[r, c] = 1
            elif r == ult:
                pas[r, c] = 0x0f
            else:
                pri[r, c] = min(5, ult - r)
    return pas, pri


PROP_EXIST, cache_bloques, OBJ = {}, {}, []


def pon(nombre, fx, fy_pie, ancla="centro"):
    """la pieza con su centro (o su borde izquierdo) en fx y el pie en fy_pie, en pixeles de la foto."""
    mx, my = fx * F, fy_pie * F
    if nombre in EXIST:
        (c0, r0), cols, filas, tipo = EXIST[nombre]
        ids = np.array([[tid(c0 + c, r0 + r) for c in range(cols)] for r in range(filas)])
        pas, pri = propiedades(hoja.crop((c0 * T, r0 * T, (c0 + cols) * T, (r0 + filas) * T)), tipo)
        for r in range(filas):
            for c in range(cols):
                PROP_EXIST[ids[r, c]] = (int(pas[r, c]), int(pri[r, c]))
        x0 = mx - (cols * T / 2 if ancla == "centro" else 0)
        col = int(round(x0 / T))
    else:
        img, tipo = IMG[nombre], TIPO.get(nombre, "edificio")
        x0 = mx - (img.width / 2 if ancla == "centro" else 0)
        col, desp = int(x0 // T), int(x0 % T)
        if (nombre, desp) not in cache_bloques:
            lz = lienzo(img, desp)
            pas, pri = propiedades(lz, tipo)
            tiles = [[lz.crop((c * T, r * T, c * T + T, r * T + T)) for c in range(lz.width // T)]
                     for r in range(lz.height // T)]
            tiles = [[t_ if t_.getbbox() else None for t_ in f_] for f_ in tiles]
            cache_bloques[(nombre, desp)] = (bloque(tiles, pas, pri), pas, pri)
        ids, pas, pri = cache_bloques[(nombre, desp)]
    fila = int(round(my / T)) - ids.shape[0]
    OBJ.append((ids, pas, pri, tipo, col, fila, nombre))


# edificios (centro x y pie, en pixeles de la foto)
pon("casa", 314, 330); pon("casa", 441, 250); pon("casa", 314, 510); pon("casa", 441, 510)
pon("gimnasio", 700, 292)
pon("centro", 975, 284); pon("tienda", 1107, 284)
pon("metro", 688, 642)
for x, n in ((226, "pisos_amarillo"), (315, "pisos_rojo"), (440, "pisos_azul"),
             (981, "pisos_amarillo"), (1066, "pisos_verde"), (1151, "pisos_rojo")):
    pon(n, x, 688)
# plaza del gimnasio
for x in (584, 814):
    pon("pino", x, 220); pon("pino", x, 268)
for x, y in ((584, 326), (652, 326), (744, 326), (814, 326), (583, 447), (813, 447)):
    pon("maceta", x, y)
pon("fuente", 700, 412)
pon("banco", 619, 446); pon("banco", 780, 446)
# casas de arriba
pon("seto_h4", 265, 206, "izq"); pon("seto_v4", 371, 248, "izq")
pon("banco", 463, 332)
pon("flores_rosa", 378, 240); pon("flores_mix", 380, 318)
# casas de abajo
pon("buzon", 380, 504); pon("info", 400, 504)
# farolas y carteles
for x, y in ((178, 336), (500, 336), (258, 522), (500, 522), (590, 652), (1197, 336)):
    pon("farola", x, y)
pon("tablon", 120, 340); pon("tablon", 1255, 340)
pon("poste", 650, 76); pon("info", 733, 76)
# Centro y tienda
pon("jardinera", 940, 128); pon("banco", 975, 128); pon("jardinera", 1010, 128)
pon("reciclaje", 1112, 144); pon("reciclaje", 1135, 144); pon("papeleras", 1160, 144)
pon("info", 1044, 292)
pon("seto_v5", 1185, 300, "izq")
# parque
pon("banco", 963, 374)
pon("seto_v4", 920, 388, "izq"); pon("seto_h6", 987, 395, "izq")
pon("seto_v8", 1103, 500, "izq"); pon("seto_h8", 943, 522, "izq")
pon("reciclaje", 928, 432); pon("info", 928, 516)
pon("flores_mix", 1085, 362); pon("flores_rosa", 1095, 365)
# metro y aparcamiento
pon("seto_h7", 600, 520, "izq"); pon("seto_v5", 600, 640, "izq")
pon("pantalla", 631, 536)
for y, n in ((556, "coche_rosa"), (598, "coche_gris"), (638, "coche_morado")):
    pon(n, 790, y)
# flores de los pisos
for x, y in ((370, 630), (385, 650), (370, 668), (492, 630), (492, 650), (492, 670), (928, 630), (928, 650)):
    pon("flores_mix" if (x + y) % 3 else "flores_rosa", x, y)
pon("info", 389, 682); pon("info", 928, 682)

# rayas del aparcamiento
raya = hoja.crop((0, 0, 32, 32))
ImageDraw.Draw(raya).rectangle([0, 1, 31, 2], fill=(236, 236, 226, 255))
raya_v = hoja.crop((0, 0, 32, 32))
ImageDraw.Draw(raya_v).rectangle([1, 0, 2, 31], fill=(236, 236, 226, 255))
raya_esq = raya.copy()
ImageDraw.Draw(raya_esq).rectangle([1, 0, 2, 31], fill=(236, 236, 226, 255))
id_raya, id_raya_v, id_raya_esq = (int(i) for i in bloque([[raya, raya_v, raya_esq]], [[0, 0, 0]], [[0, 0, 0]])[0])
# aparcamiento del metro: linea a la izquierda y una raya entre plaza y plaza
for y in range(44, 55):
    L0[y, 63] = id_raya_v
# aparcamiento de la tienda: tres plazas marcadas arriba
for x in (87, 89, 91):
    L0[10, x] = id_raya_v
    L0[11, x] = id_raya_v
for fy in (538, 578, 618, 658):
    y = int(round(fy * F / T))
    for x in range(int(757 * F // T), int(825 * F // T) + 1):
        if cl[y, x] == "A":
            L0[y, x] = id_raya_esq if L0[y, x] == id_raya_v else id_raya

avisos = []
for ids, pas, pri, tipo, col, fila, nombre in OBJ:
    for r in range(ids.shape[0]):
        for c in range(ids.shape[1]):
            i, x, y = int(ids[r, c]), col + c, fila + r
            if not i or not (0 <= x < W and 0 <= y < H):
                continue
            if i < base_id and not recorte(hoja, i).getbbox():
                continue
            capa = L1 if tipo == "suelo" or not pri[r, c] else L2
            if capa[y, x]:
                capa = L2 if capa is L1 else L1
                if capa[y, x]:
                    avisos.append((nombre, x, y))
                    continue
            capa[y, x] = i
if avisos:
    print("avisos (casilla llena en las dos capas):", len(avisos), avisos[:10])

# ------------------------------------------------------------------ 5. hoja, propiedades, previa
filas_n = -(-len(nuevos) // 8)
hoja2 = Image.new("RGBA", (256, hoja.height + filas_n * T))
hoja2.paste(hoja, (0, 0))
for k, im in enumerate(nuevos):
    if im is not None:
        hoja2.paste(im, ((k % 8) * T, hoja.height + (k // 8) * T))
assert hoja2.height <= 32768
total = base_id + filas_n * 8
ts = tilesets[58]
P, Q = ts["passages"], ts["priorities"]
pas_tot = list(P.values[:base_id]) + [0] * (base_id - min(len(P.values), base_id)) + n_pas + [0] * (filas_n * 8 - len(n_pas))
pri_tot = list(Q.values[:base_id]) + [0] * (base_id - min(len(Q.values), base_id)) + n_pri + [0] * (filas_n * 8 - len(n_pri))
for i, (pa, pr) in PROP_EXIST.items():
    pas_tot[i], pri_tot[i] = pa, pr
for i in list(ACERA.values()) + list(ARENA.values()) + [tid(0, 0)] + [tid(c, r) for c in range(4) for r in range(2, 6)]:
    pas_tot[i], pri_tot[i] = 0, 0
for i in set(L1[cl == "M"].tolist()):
    pas_tot[i] = 0x0f
print("tiles añadidos:", sum(1 for n in nuevos if n is not None), "hoja", hoja2.size)
cache = {}
prev = Image.new("RGBA", (W * T, H * T), (0, 0, 0, 255))
for capa in (L0, L1, L2):
    for y in range(H):
        for x in range(W):
            i = capa[y, x]
            if i:
                if i not in cache:
                    cache[i] = recorte(hoja2, i)
                prev.alpha_composite(cache[i], (x * T, y * T))
prev.convert("RGB").save(os.path.join(SAL, "sonaja_previa.png"))
vista = prev.copy()
for y in range(H):
    for x in range(W):
        for capa in (L2, L1, L0):
            i = capa[y, x]
            if not i:
                continue
            if pas_tot[i] & 0x0f == 0x0f:
                vista.alpha_composite(Image.new("RGBA", (T, T), (255, 0, 0, 80)), (x * T, y * T))
                break
            if pri_tot[i] == 0:
                break
vista.convert("RGB").save(os.path.join(SAL, "sonaja_paso.png"))
print("previa en", SAL)

if ESCRIBIR:
    DATA = J + "Data/"
    copia = os.path.join(SAL, "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    for f in ("Map044.rxdata", "Tilesets.rxdata"):
        shutil.copy2(DATA + f, copia)
    shutil.copy2(TS_PNG, copia)
    mapa = marshal.load_file(DATA + "Map044.rxdata")
    D = mapa["data"]
    D.xsize, D.ysize, D.zsize = W, H, 3
    D.values = [int(c[y, x]) for c in (L0, L1, L2) for y in range(H) for x in range(W)]
    mapa["width"], mapa["height"] = W, H
    P.values, Q.values = pas_tot, pri_tot
    tt = ts["terrain_tags"]
    tt.values = list(tt.values[:base_id]) + [0] * (total - min(len(tt.values), base_id))
    for tabla in (P, Q, tt):
        tabla.xsize = total
    marshal.dump_file(DATA + "Map044.rxdata", mapa)
    marshal.dump_file(DATA + "Tilesets.rxdata", tilesets)
    hoja2.save(TS_PNG)
    print("escrito; copia en", copia)
