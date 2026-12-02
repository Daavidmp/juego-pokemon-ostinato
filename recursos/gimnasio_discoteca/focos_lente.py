"""Los focos de la discoteca (mapa 20) con la lente hacia la pista.

David: «las luces de los focos salen del culo, no de donde deben». En foco_giro0-5 (PixelLab) la cara plana de la lente
mira hacia arriba y el extremo ancho de abajo es la parte de atrás; el plugin 039 sacaba el haz de ahí. Aquí, en cada
fotograma, se separa la cabeza del pie (la zona de pixeles claros mas grande del cuerpo, con su borde), se le da la
vuelta en vertical (la lente queda abajo, hacia la pista) y se mide dónde queda la lente: el centro del extremo de la
cabeza que mira hacia abajo. Eso va a LENTES en 039_Discoteca.rb.

  python3 focos_lente.py <carpeta Graphics/Pictures/Discoteca> <carpeta de salida> [--escribir]
Sin --escribir deja los fotogramas nuevos y una previa en la salida. Con --escribir copia los originales a
<salida>/originales y escribe los nuevos en el juego.
"""
import os
import shutil
import sys
from collections import deque

import numpy as np
from PIL import Image, ImageDraw

DIR, SALIDA = sys.argv[1], sys.argv[2]
os.makedirs(SALIDA, exist_ok=True)
PIE = (32, 64)


def componentes(m):
    """Componentes conexas (4 vecinos) de una máscara booleana, de mayor a menor."""
    h, w = m.shape
    visto = np.zeros_like(m)
    out = []
    for y in range(h):
        for x in range(w):
            if m[y, x] and not visto[y, x]:
                q, comp = deque([(y, x)]), []
                visto[y, x] = True
                while q:
                    cy, cx = q.popleft()
                    comp.append((cy, cx))
                    for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                        if 0 <= ny < h and 0 <= nx < w and m[ny, nx] and not visto[ny, nx]:
                            visto[ny, nx] = True
                            q.append((ny, nx))
                out.append(comp)
    return sorted(out, key=len, reverse=True)


def crece(m, dentro, veces=1):
    for _ in range(veces):
        n = m.copy()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                n |= np.roll(np.roll(m, dy, 0), dx, 1)
        m = n & dentro
    return m


def cabeza(a):
    """Máscara de la cabeza: el cuerpo claro de la lata (tonos 74 y 98), su sombra pegada (59), el borde negro
    y el filo rojizo de fuera."""
    alfa = a[..., 3] > 128
    mx = a[..., :3].max(2)
    m = np.zeros(alfa.shape, bool)
    for y, x in componentes(alfa & (mx >= 70))[0]:
        m[y, x] = True
    m = crece(m, alfa & (mx >= 55), 3)                      # la sombra de la lata
    m = crece(m, alfa, 1)                                   # el borde negro
    rojizo = alfa & (a[..., 0].astype(int) > a[..., 2].astype(int) + 20)
    return m | crece(m, rojizo, 2)


def girar(a):
    """La cabeza girada 180 grados sobre el centro de su caja: la cara plana de la lente pasa abajo a la izquierda."""
    m = cabeza(a)
    ys, xs = np.where(m)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    out = a.copy()
    out[m] = 0
    cab = np.zeros_like(a)
    cab[m] = a[m]
    vuelta = cab[y0:y1 + 1, x0:x1 + 1][::-1, ::-1]
    sitio = out[y0:y1 + 1, x0:x1 + 1]
    pon = vuelta[..., 3] > 0
    sitio[pon] = vuelta[pon]
    mitad = (y1 - y0 + 1) // 2                              # arriba solo la cabeza (fuera restos del pie)
    arriba = sitio[:mitad]
    arriba[~pon[:mitad]] = 0
    m2 = np.zeros(m.shape, bool)
    m2[y0:y1 + 1, x0:x1 + 1] = m[y0:y1 + 1, x0:x1 + 1][::-1, ::-1]
    ys, xs = np.where(m2)
    pts = np.stack([xs, ys], 1).astype(float)
    c = pts.mean(0)
    _, _, v = np.linalg.svd(pts - c)
    eje = v[0] if v[0][1] > 0 else -v[0]                   # el eje de la lata, hacia abajo
    t = (pts - c) @ eje
    punta = pts[t > t.max() - 3].mean(0)
    return out, punta


lentes = []
previa = Image.new('RGBA', (6 * 2 * 64 * 4 + 40, 64 * 4), (40, 34, 60, 255))
d = ImageDraw.Draw(previa)
nuevos = []
for k in range(6):
    a = np.array(Image.open(os.path.join(DIR, f'foco_giro{k}.png')).convert('RGBA'))
    b, (lx, ly) = girar(a)
    nuevos.append(Image.fromarray(b))
    lentes.append((round(float(lx) - PIE[0], 1), round(float(ly) - PIE[1], 1)))
    x0 = k * (2 * 64 * 4 + 8)
    previa.alpha_composite(Image.fromarray(a).resize((256, 256), Image.NEAREST), (x0, 0))
    previa.alpha_composite(nuevos[-1].resize((256, 256), Image.NEAREST), (x0 + 256, 0))
    d.ellipse((x0 + 256 + lx * 4 - 6, ly * 4 - 6, x0 + 256 + lx * 4 + 6, ly * 4 + 6), outline=(0, 255, 255), width=3)
    nuevos[-1].save(os.path.join(SALIDA, f'foco_giro{k}.png'))
previa.save(os.path.join(SALIDA, 'previa_focos.png'))
print('LENTES =', lentes)

if '--escribir' in sys.argv:
    orig = os.path.join(SALIDA, 'originales')
    os.makedirs(orig, exist_ok=True)
    for k in range(6):
        if not os.path.exists(os.path.join(orig, f'foco_giro{k}.png')):
            shutil.copy(os.path.join(DIR, f'foco_giro{k}.png'), orig)
        nuevos[k].save(os.path.join(DIR, f'foco_giro{k}.png'))
    print('escrito en', DIR)
