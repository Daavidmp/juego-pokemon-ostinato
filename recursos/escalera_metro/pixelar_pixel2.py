# Firefly (2752x1536, rejilla 25x14 ya alineada con el plano) -> pixel art a pixel 2 (400x224 nativo -> 800x448)
# y escalones redibujados con codigo: borde de luz, contrahuella, huella, y de oscuro (abajo) a claro (arriba).
import sys, random
from PIL import Image
src, out, prev = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(src).convert('RGB'); px = im.load()
NW, NH = 400, 224
sx, sy = im.width / NW, im.height / NH
nat = Image.new('RGB', (NW, NH)); np_ = nat.load()
for y in range(NH):
    for x in range(NW):
        cx, cy = (x + 0.5) * sx, (y + 0.5) * sy
        ms = [px[int(cx + dx * sx * 0.25), int(cy + dy * sy * 0.25)] for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
        np_[x, y] = tuple(sorted(c[i] for c in ms)[4] for i in range(3))
orig = nat.copy(); op = orig.load()
np_ = nat.load()

def mezcla(a, b, t): return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))
def oscurece(c, f): return tuple(int(c[i] * f) for i in range(3))
PIEDRA = (178, 176, 168)            # huella
CONTRA = (126, 123, 118)            # contrahuella (la cara que mira a la camara)
NARIZ  = (214, 212, 202)            # el canto del escalon, con luz
SURCO  = (88, 84, 82)               # el rincon donde la huella toca la contrahuella
LADO   = (70, 66, 66)               # las zancas a los lados
DIA    = (255, 244, 214)

def escalera(x0, x1, y0, y1, luz_arriba, luz_abajo, calor_arriba=0.0, desgaste=0.0, semilla=1):
    rnd = random.Random(semilla)
    per = 8
    for y in range(y0, y1):
        t = (y - y0) / max(1, (y1 - y0 - 1))            # 0 arriba, 1 abajo
        f = luz_arriba + (luz_abajo - luz_arriba) * t
        k = (y1 - 1 - y) % per                          # 0 = fila de abajo de cada escalon
        if k == per - 1: base = NARIZ                  # canto con luz
        elif k >= per - 4: base = CONTRA               # contrahuella (3 px)
        elif k == per - 5: base = SURCO                # rincon
        else: base = PIEDRA                            # huella (3 px)
        for x in range(x0, x1):
            c = base
            if x - x0 < 2 or x1 - 1 - x < 2:            # zancas
                c = LADO if k != per - 1 else oscurece(NARIZ, 0.62)
            elif x - x0 < 4 or x1 - 1 - x < 4:          # sombra de las paredes en los extremos del escalon
                c = oscurece(c, 0.86)
            c = oscurece(c, f)
            if calor_arriba and t < 0.55:               # la luz de la calle sobre los escalones de arriba
                c = mezcla(c, DIA, calor_arriba * (1 - t / 0.55) ** 1.6)
            if desgaste and base is PIEDRA and rnd.random() < desgaste:
                c = oscurece(c, 0.9)
            np_[x, y] = c

# tramo 1 (cols 3-6, filas 9-12): sube del tunel (oscuro, gastado) al rellano (claro)
escalera(48, 112, 144, 208, 1.0, 0.70, desgaste=0.10, semilla=3)
# grietas y hiedra del dibujo original, encima de los escalones nuevos
for y in range(144, 208):
    for x in range(48, 112):
        r, g, b = op[x, y]
        if g > r + 8 and g > b + 4: np_[x, y] = nat.getpixel((x, y)) if False else orig.getpixel((x, y))
# tramo 2 (cols 16-19, filas 1-5): sube del rellano (luz de lampara) a la calle (luz del dia)
escalera(256, 320, 16, 96, 1.06, 0.88, calor_arriba=0.75)
# la boca de la calle (fila 0): luz que se funde con el primer escalon
for y in range(0, 16):
    for x in range(256, 320):
        e = min(x - 256, 319 - x)
        np_[x, y] = mezcla((236, 222, 190), DIA, min(1, e / 6)) if e < 6 else mezcla(DIA, (255, 250, 236), y / 15)
# requantizar con la paleta comun para que todo case
fin = nat
fin = fin.resize((800, 448), Image.NEAREST); fin.save(out)
fin.resize((1600, 896), Image.NEAREST).save(prev)
print('ok', fin.size)
# sin letras: el titulo del plano del metro (letras inventadas por Firefly) se tapa con el fondo del cartel
from collections import Counter
f2 = Image.open(out).convert('RGB'); p2 = f2.load()
X0, Y0, X1, Y1 = 352, 134, 414, 177                       # el cartel, a 800x448
fondo = Counter(p2[x, y] for x in range(X0 + 3, X1 - 3) for y in range(Y0 + 3, Y1 - 3)).most_common(1)[0][0]
for y in range(Y0 + 4, Y0 + 14):
    for x in range(X0 + 2, X0 + 40):
        c = p2[x, y]
        if sum(abs(c[i] - fondo[i]) for i in range(3)) > 14 and c[2] >= c[0] and c[0] > 120: p2[x, y] = fondo
for y in range(138, 148):              # las letras, enteras (mismo azul que las lineas: se borra el recuadro)
    for x in range(354, 389): p2[x, y] = fondo
for y in range(Y0, Y0 + 4):            # el marco de arriba, entero (las letras lo tapaban)
    for x in range(X0 + 2, X0 + 40): p2[x, y] = p2[X0 + 50, y]
f2.save(out); f2.resize((1600, 896), Image.NEAREST).save(prev)
print('cartel', fondo)
