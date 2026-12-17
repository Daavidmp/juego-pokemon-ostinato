"""Recupera el pixel art NATIVO de una imagen de Firefly hecha en pixel grueso (los pixeles miden P px de la imagen; se busca el desfase de la rejilla y se toma el centro de cada casilla).

  python3 rejilla.py <imagen> <P> <salida.png> [--colores 20] [--fiel] [--mediana]

P se mide con la periodicidad de los bordes (en 1376x768 salio 11,46 / 14,33 / 19,64 segun la imagen). Quita el fondo blanco exterior (relleno desde el borde), deja el sprite recortado,
reduce la paleta (--colores) y quita los pixeles aislados. Las ventanas blancas grandes de dentro de la jaula (>= 10 casillas) se vuelven transparentes."""
import sys
from collections import Counter, deque

import numpy as np
from PIL import Image

RUTA, P, SALIDA = sys.argv[1], float(sys.argv[2]), sys.argv[3]
COLORES = int(sys.argv[sys.argv.index("--colores") + 1]) if "--colores" in sys.argv else 20
a = np.array(Image.open(RUTA).convert("RGB")).astype(float)
H, W = a.shape[:2]


def var(ox, oy):
    tot, n = 0.0, 0
    for j in range(0, int((H - oy) / P) - 1, 2):
        for i in range(0, int((W - ox) / P) - 1, 2):
            x0, y0, b = int(ox + i * P), int(oy + j * P), int(P)
            blk = a[y0 + 2:y0 + b - 2, x0 + 2:x0 + b - 2]
            if blk.size:
                tot += blk.std(); n += 1
    return tot / max(n, 1)


mejor = min(((var(ox, oy), ox, oy) for ox in np.arange(-P / 2, P / 2, 2.5) for oy in np.arange(-P / 2, P / 2, 2.5)))
_, ox, oy = mejor
nw, nh = int((W - ox) / P), int((H - oy) / P)
A = a.astype(np.uint8)
out = np.zeros((nh, nw, 3), np.uint8)
for j in range(nh):
    for i in range(nw):
        x, y = int(ox + (i + .5) * P), int(oy + (j + .5) * P)
        if "--mediana" in sys.argv:            # color mediano del centro de la casilla (la mitad de su lado): quita el ruido de las imagenes con bordes suavizados
            r = max(1, int(P * 0.25))
            blk = A[max(y - r, 0):min(y + r + 1, H), max(x - r, 0):min(x + r + 1, W)].reshape(-1, 3)
            out[j, i] = np.median(blk, axis=0).astype(np.uint8)
        else:
            out[j, i] = A[min(max(y, 0), H - 1), min(max(x, 0), W - 1)]
bl = out.astype(int).sum(2) >= 735
fuera = np.zeros((nh, nw), bool); q = deque()
for i in range(nw):
    for j in (0, nh - 1):
        if bl[j, i] and not fuera[j, i]:
            fuera[j, i] = True; q.append((j, i))
for j in range(nh):
    for i in (0, nw - 1):
        if bl[j, i] and not fuera[j, i]:
            fuera[j, i] = True; q.append((j, i))
while q:
    j, i = q.popleft()
    for dj, di in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        y, x = j + dj, i + di
        if 0 <= y < nh and 0 <= x < nw and bl[y, x] and not fuera[y, x]:
            fuera[y, x] = True; q.append((y, x))
spr = Image.fromarray(np.dstack([out, np.where(fuera, 0, 255).astype(np.uint8)]), "RGBA")
spr = spr.crop(spr.getbbox())
if "--fiel" in sys.argv:        # sin tocar nada: solo la rejilla recuperada y el fondo exterior quitado (colores, ventanas blancas y ruido, tal como los dibujo Firefly)
    spr.save(SALIDA)
    print(SALIDA, "%dx%d" % spr.size, "(fiel)")
    sys.exit()
arr = np.array(spr); h, w = arr.shape[:2]; op = arr[..., 3] > 0
pal = Image.fromarray(arr[..., :3], "RGB").quantize(colors=COLORES, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
idx = np.array(pal); Pal = np.array(pal.getpalette()[:COLORES * 3]).reshape(-1, 3)
idx2 = idx.copy()
for y in range(h):
    for x in range(w):
        if not op[y, x]:
            continue
        vec = [idx[y + dy, x + dx] for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= y + dy < h and 0 <= x + dx < w and op[y + dy, x + dx]]
        if vec and idx[y, x] not in vec:
            idx2[y, x] = Counter(vec).most_common(1)[0][0]
res = np.dstack([Pal[idx2].astype(np.uint8), arr[..., 3]])
bl = (res[..., :3].astype(int).sum(2) >= 735) & op
vis = np.zeros_like(bl)
for y in range(h):
    for x in range(w):
        if bl[y, x] and not vis[y, x]:
            comp = []; qq = deque([(y, x)]); vis[y, x] = True
            while qq:
                cy, cx = qq.popleft(); comp.append((cy, cx))
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    yy, xx = cy + dy, cx + dx
                    if 0 <= yy < h and 0 <= xx < w and bl[yy, xx] and not vis[yy, xx]:
                        vis[yy, xx] = True; qq.append((yy, xx))
            if len(comp) >= 10:
                for cy, cx in comp:
                    res[cy, cx, 3] = 0
Image.fromarray(res, "RGBA").save(SALIDA)
print(SALIDA, "%dx%d" % (w, h), "rejilla", nw, "x", nh, "desfase", round(ox, 1), round(oy, 1))
