# Plano v2 de la escalera del metro de Sonaja (25x14 casillas de 32 px). En Z: los DOS tramos suben hacia
# arriba (asi se lee bien en vista cenital) y el giro es un rellano en medio.
#   llega del tunel abajo a la izquierda -> tramo 1 sube -> rellano: gira a la derecha -> tramo 2 sube -> calle (arriba)
import sys
from PIL import Image, ImageDraw
W, H = 25, 14
g = [['='] * W for _ in range(H)]
def poner(c, x0, y0, x1=None, y1=None):
    for y in range(y0, (y1 if y1 is not None else y0) + 1):
        for x in range(x0, (x1 if x1 is not None else x0) + 1):
            g[y][x] = c
poner('.', 3, 13, 6, 13)        # llegada desde el tunel (fila 13: volver al tunel)
poner('E', 3, 9, 6, 12)         # tramo 1, sube hacia arriba
poner('.', 3, 6, 19, 8)         # el rellano del giro
poner('#', 3, 5, 15, 5)         # pared del fondo del rellano, con lamparas y carteles
poner('L', 4, 5); poner('L', 9, 5); poner('L', 14, 5)
poner('P', 6, 5, 7, 5); poner('Q', 11, 5, 12, 5)
poner('h', 7, 9, 19, 9)         # barandilla al borde del rellano (debajo, el hueco de la escalera)
poner('E', 16, 1, 19, 5)        # tramo 2, sube hacia arriba
poner('W', 16, 0, 19, 0)        # la salida a la calle: luz de dia
COL = {'=': (12, 10, 14), '#': (86, 84, 92), '.': (160, 158, 150), 'E': (196, 196, 188),
       'W': (252, 250, 232), 'h': (120, 128, 140), 'L': (255, 222, 80), 'P': (230, 40, 160), 'Q': (60, 150, 220)}
im = Image.new('RGB', (W * 32, H * 32)); d = ImageDraw.Draw(im)
for y in range(H):
    for x in range(W):
        c = g[y][x]; d.rectangle([x * 32, y * 32, x * 32 + 31, y * 32 + 31], fill=COL[c])
        if c == 'E':
            for k in range(6, 32, 8): d.line([x * 32, y * 32 + k, x * 32 + 31, y * 32 + k], fill=(120, 118, 112), width=2)
        if c == '.': d.rectangle([x * 32, y * 32, x * 32 + 31, y * 32 + 31], outline=(142, 140, 132))
for ax, ay in ((4.5, 10), (17.5, 2)):
    d.polygon([(ax * 32, ay * 32), (ax * 32 - 16, ay * 32 + 32), (ax * 32 + 16, ay * 32 + 32)], fill=(255, 255, 255))
im.save(sys.argv[1]); im.resize((W * 64, H * 64), Image.NEAREST).save(sys.argv[2])
print('\n'.join(''.join(r) for r in g))
