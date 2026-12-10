# Plano de bloques de la escalera en U (25x14), las mismas casillas que el mapa 45 ya montado.
import sys
from PIL import Image, ImageDraw
W, H = 25, 14
g = [['='] * W for _ in range(H)]
def poner(c, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): g[y][x] = c
poner('c', 2, 3, 20, 13)          # borde crema
poner('#', 3, 4, 19, 5)           # pared
poner('.', 3, 6, 19, 8)           # rellano
poner('E', 3, 9, 6, 12); poner('.', 3, 13, 6, 13)     # tramo 1 + suelo de llegada del tunel
poner('E', 16, 9, 19, 12); poner('W', 16, 13, 19, 13)  # tramo 2 + luz de la calle
poner('h', 7, 9, 15, 9); poner('h', 7, 10, 7, 13); poner('h', 15, 10, 15, 13)   # barandilla
poner('=', 8, 10, 14, 13)         # el hueco de la escalera (vacio)
poner('L', 4, 4, 4, 4); poner('L', 9, 4, 9, 4); poner('L', 14, 4, 14, 4); poner('L', 18, 4, 18, 4)
poner('P', 6, 4, 7, 5); poner('Q', 11, 4, 12, 5)
COL = {'=': (10, 9, 12), 'c': (246, 240, 222), '#': (86, 84, 92), '.': (160, 158, 150), 'E': (196, 196, 188),
       'W': (255, 248, 220), 'h': (110, 130, 160), 'L': (255, 210, 90), 'P': (230, 40, 180), 'Q': (70, 140, 220)}
im = Image.new('RGB', (W * 64, H * 64)); d = ImageDraw.Draw(im)
for y in range(H):
    for x in range(W):
        c = g[y][x]; d.rectangle([x * 64, y * 64, x * 64 + 63, y * 64 + 63], fill=COL[c])
        if c == '.': d.rectangle([x * 64, y * 64, x * 64 + 63, y * 64 + 63], outline=(140, 138, 130), width=2)
        if c == 'E':
            for k in range(0, 64, 16): d.line([x * 64, y * 64 + k + 12, x * 64 + 63, y * 64 + k + 12], fill=(120, 118, 112), width=4)
im.save(sys.argv[1]); print('\n'.join(''.join(r) for r in g))
