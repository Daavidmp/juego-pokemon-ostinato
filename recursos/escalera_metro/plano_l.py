# Plano v5 (25x14): tramo 1 sube hacia arriba (izquierda), rellano, tramo 2 sube DE LADO hacia la derecha,
# vestibulo de arriba y salida por ABAJO a la calle (Kaia sale andando hacia abajo, como en la boca del metro).
import sys
from PIL import Image, ImageDraw
W, H = 25, 14
g = [['='] * W for _ in range(H)]
def poner(c, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): g[y][x] = c
poner('c', 2, 1, 22, 13)                       # borde crema
poner('M', 3, 8, 21, 13)                       # macizo (debajo del tramo 2): negro
poner('#', 3, 2, 21, 3)                        # pared del fondo
poner('.', 3, 4, 10, 7)                        # rellano
poner('S', 11, 4, 16, 7)                       # tramo 2, de lado, sube hacia la derecha
poner('.', 17, 4, 21, 12)                      # vestibulo de arriba
poner('W', 17, 13, 21, 13)                     # salida a la calle (luz), todo el ancho del vestibulo
poner('E', 3, 8, 6, 12); poner('.', 3, 13, 6, 13)   # tramo 1 + llegada del tunel
poner('k', 7, 8, 16, 8)                        # murete con barandilla al borde del tramo 2 y del rellano
poner('k', 7, 9, 7, 13); poner('k', 16, 9, 16, 13)
for x in (5, 13, 19): poner('L', x, 2, x, 2)
poner('P', 8, 2, 9, 3); poner('Q', 18, 2, 19, 3) if False else None
poner('Q', 20, 2, 21, 3); poner('L', 19, 2, 19, 2)
for y in range(H):
    for x in range(W):
        if g[y][x] == 'M': g[y][x] = '='
COL = {'=': (10, 9, 12), 'c': (246, 240, 222), '#': (86, 84, 92), '.': (160, 158, 150), 'E': (196, 196, 188),
       'S': (196, 196, 188), 'W': (255, 248, 220), 'k': (110, 130, 160), 'L': (255, 210, 90), 'P': (230, 40, 180),
       'Q': (70, 140, 220)}
im = Image.new('RGB', (W * 64, H * 64)); d = ImageDraw.Draw(im)
for y in range(H):
    for x in range(W):
        c = g[y][x]; d.rectangle([x * 64, y * 64, x * 64 + 63, y * 64 + 63], fill=COL[c])
        if c == '.': d.rectangle([x * 64, y * 64, x * 64 + 63, y * 64 + 63], outline=(140, 138, 130), width=2)
        if c == 'E':
            for k in range(0, 64, 16): d.line([x * 64, y * 64 + k + 12, x * 64 + 63, y * 64 + k + 12], fill=(120, 118, 112), width=4)
        if c == 'S':
            for k in range(0, 64, 16): d.line([x * 64 + k + 12, y * 64, x * 64 + k + 12, y * 64 + 63], fill=(120, 118, 112), width=4)
im.save(sys.argv[1]); print('\n'.join(''.join(r) for r in g))
