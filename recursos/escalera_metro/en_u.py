# base_z_800.png (Firefly en Z, ya limpio) -> escalera en U: el tramo 2 pasa a la derecha y BAJA por la pantalla
# hasta la salida (abajo), para que Kaia salga a Sonaja andando hacia abajo, como sale por la boca del metro.
import sys
from PIL import Image, ImageOps
base, out, prev = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(base).convert('RGB')
NEGRO = im.getpixel((300, 20))
lamp = im.crop((444, 126, 486, 180))
def mezcla(a, b, t): return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))
def osc(c, f): return tuple(max(0, min(255, int(c[i] * f))) for i in range(3))
# 1) arriba a la derecha (el tramo viejo): vacio negro y la pared sigue, con su borde crema y una cuarta lampara
tira = im.crop((488, 102, 508, 192))
crema_top = im.crop((300, 102, 301, 122))
im.paste(NEGRO, (480, 0, 680, 102))
for x in range(490, 640, 20): im.paste(tira, (x, 102))

cr = im.crop((641, 300, 666, 301)).resize((25, 1))
for y in range(80, 448): im.paste(cr, (641, y))                     # borde crema de la derecha, entero
for y in range(80, 102): 
    for x in range(641, 666): im.putpixel((x, y), NEGRO)
for x in range(480, 666): im.paste(crema_top, (x, 102))             # borde crema de arriba hasta la esquina
for y in range(102, 448):
    for x in range(666, 680): im.putpixel((x, y), NEGRO)
im.paste(lamp, (562, 126))
# pared: borde derecho oscuro donde se junta con el crema
for y in range(122, 192): im.putpixel((640, y), osc(im.getpixel((630, y)), 0.6))
# 2) la barandilla dobla hacia abajo en la columna 15 (espejo de la de la columna 7)
pieza = ImageOps.mirror(im.crop((224, 284, 262, 448)))
im.paste(NEGRO, (474, 320, 512, 448)); im.paste(pieza, (474, 284))
# 3) tramo 2: columnas 16-19, filas 9-12, sube HACIA la camara (hacia la calle); fila 13 = la luz de la calle
PIEDRA, NARIZ, SURCO, LADO, DIA = (184, 182, 174), (222, 220, 210), (110, 106, 102), (78, 74, 74), (255, 244, 214)
x0, x1, y0, y1 = 512, 640, 288, 416
per = 16
for y in range(y0, y1):
    t = (y - y0) / (y1 - y0 - 1)                 # 0 arriba (rellano), 1 abajo (la calle)
    k = (y - y0) % per
    if k < 2: b = NARIZ                          # canto del escalon (el mas alto queda mas cerca)
    elif k >= per - 2: b = SURCO                 # rincon contra el escalon siguiente
    else: b = PIEDRA
    for x in range(x0, x1):
        c = b
        if x - x0 < 4 or x1 - 1 - x < 4: c = LADO if k >= 2 else osc(NARIZ, 0.62)
        elif x - x0 < 9 or x1 - 1 - x < 9: c = osc(c, 0.86)
        c = osc(c, 0.92 + 0.1 * t)
        if t > 0.4: c = mezcla(c, DIA, 0.7 * ((t - 0.4) / 0.6) ** 1.6)
        im.putpixel((x, y), c)
for y in range(416, 448):
    for x in range(512, 640):
        e = min(x - 512, 639 - x)
        im.putpixel((x, y), mezcla((236, 222, 190), DIA, min(1, e / 12)) if e < 12 else mezcla(DIA, (255, 250, 236), (y - 416) / 31))
im.save(out); im.resize((1600, 896), Image.NEAREST).save(prev)
print('ok')
