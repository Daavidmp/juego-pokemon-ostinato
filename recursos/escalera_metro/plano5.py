# Plano de la escalera del metro de Sonaja (mapa nuevo, 25x14 casillas de 32 px = 800x448).
# Sube desde el tunel (mapa 18, escalera 36-39) y sale a Ciudad Sonaja (mapa 44, boca del metro 48-51, 53).
# Escalera en U: el primer tramo sube hacia ARRIBA por la izquierda, rellano arriba, giro, y el segundo tramo
# sube hacia ABAJO por la derecha hasta la salida a la calle (luz de dia abajo a la derecha).
import sys
from PIL import Image, ImageDraw
W, H = 25, 14
g = [['='] * W for _ in range(H)]
def poner(c, x0, y0, x1=None, y1=None):
    for y in range(y0, (y1 if y1 is not None else y0) + 1):
        for x in range(x0, (x1 if x1 is not None else x0) + 1):
            g[y][x] = c
poner('#', 3, 0, 21, 0)        # la cara de la pared del fondo
poner('.', 3, 1, 21, 3)        # el rellano de arriba (el giro)
poner('E', 3, 4, 6, 11)        # tramo 1: sube hacia arriba (viene del tunel)
poner('.', 3, 12, 6, 13)       # descansillo de abajo: por aqui se llega del tunel (y se vuelve, fila 13)
poner('D', 18, 4, 21, 11)      # tramo 2: sube hacia abajo, hacia la calle
poner('.', 18, 12, 21, 12)     # el ultimo escalon / la boca
poner('W', 18, 13, 21, 13)     # la luz de la calle: por aqui se sale a Sonaja
poner('M', 7, 4, 17, 13)       # el muro de en medio entre los dos tramos (macizo)
poner('#', 7, 4, 17, 4)        # ...con su cara de pared mirando al rellano
poner('h', 7, 3, 17, 3)        # barandilla a lo largo del rellano, sobre el muro
poner('L', 4, 0); poner('L', 12, 0); poner('L', 20, 0)     # lamparas en la pared
poner('P', 9, 0, 10, 0)        # cartel: el neon del gimnasio de Sonaja
poner('P', 14, 0, 15, 0)       # cartel: plano del metro
poner('R', 7, 9, 7, 13)             # hiedra y raices bajando por el muro, junto al tramo de abajo (viene del tunel)
poner('S', 17, 0)              # placa de la estacion: "Sonaja"
COL = {'=': (12, 10, 14), '#': (86, 84, 92), '.': (160, 158, 150), 'E': (196, 196, 188), 'D': (214, 212, 200),
       'W': (252, 250, 232), 'M': (40, 38, 46), 'h': (120, 128, 140), 'L': (255, 222, 80), 'P': (230, 40, 160),
       'R': (60, 110, 50), 'S': (40, 90, 170)}
im = Image.new('RGB', (W * 32, H * 32)); d = ImageDraw.Draw(im)
for y in range(H):
    for x in range(W):
        c = g[y][x]; d.rectangle([x * 32, y * 32, x * 32 + 31, y * 32 + 31], fill=COL[c])
        if c in 'ED':   # los escalones: rayas horizontales; la sombra va del lado de abajo de cada escalon
            for k in range(0, 32, 8):
                yy = y * 32 + k + (6 if c == 'E' else 0)
                d.line([x * 32, yy, x * 32 + 31, yy], fill=(120, 118, 112), width=2)
        if c == '.': d.rectangle([x * 32, y * 32, x * 32 + 31, y * 32 + 31], outline=(142, 140, 132))
# flechas de subida
d.polygon([(4.5 * 32, 5 * 32), (4 * 32, 6 * 32), (5 * 32, 6 * 32)], fill=(255, 255, 255))
d.polygon([(19.5 * 32, 11 * 32), (19 * 32, 10 * 32), (20 * 32, 10 * 32)], fill=(255, 255, 255))
im.save(sys.argv[1])
im.resize((W * 64, H * 64), Image.NEAREST).save(sys.argv[2])
print('\n'.join(''.join(r) for r in g))
