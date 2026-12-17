"""Arregla los cuadros de la hoja de la mega en que la dama sale despegada de la jaula (mega2/g1_nat.png y g2_nat.png): se separa la dama (con su halo y su velo) de la jaula por componentes
conexas y se desplaza hacia la jaula hasta que se toquen, igual que en los cuadros que Firefly ya dibujo pegados (g3, g4). Solo mueve la dama como una pieza; no se redibuja nada.
  python3 unir_mega2.py <carpeta con gN_nat.png> <salida>"""
import os
import sys
from collections import deque

import numpy as np
from PIL import Image

ENT, SAL = sys.argv[1], sys.argv[2]
os.makedirs(SAL, exist_ok=True)


def componentes(op):
    h, w = op.shape
    lab = np.zeros((h, w), int); n = 0
    for y in range(h):
        for x in range(w):
            if op[y, x] and not lab[y, x]:
                n += 1; q = deque([(y, x)]); lab[y, x] = n
                while q:
                    cy, cx = q.popleft()
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            yy, xx = cy + dy, cx + dx
                            if 0 <= yy < h and 0 <= xx < w and op[yy, xx] and not lab[yy, xx]:
                                lab[yy, xx] = n; q.append((yy, xx))
    return lab, n


for i in range(1, 5):
    im = Image.open(os.path.join(ENT, "g%d_nat.png" % i)).convert("RGBA")
    a = np.array(im); op = a[..., 3] > 0
    lab, n = componentes(op)
    tam = [(int((lab == k).sum()), k) for k in range(1, n + 1)]
    tam.sort(reverse=True)
    print("g%d" % i, "componentes", [t for t, _ in tam[:6]])
    if len(tam) >= 2 and tam[1][0] > 400:                 # hay una dama aparte (no esta pegada): se junta
        jaula, dama = tam[0][1], tam[1][1]
        # el halo (componente pequeno violeta encima de la dama) y las llamas se mueven con quien este a su lado
        grupo = {dama}
        xs_d = np.where(lab == dama)[1]
        for t, k in tam[2:]:
            ys, xs = np.where(lab == k)
            if xs.min() >= xs_d.min() - 4 and ys.mean() < np.where(lab == dama)[0].min() + 6:
                grupo.add(k)                                  # halo: queda encima de la dama
        dm = np.isin(lab, list(grupo)); jm = (lab == jaula)
        gap = 10 ** 6
        for y in range(op.shape[0]):
            xd, xj = np.where(dm[y])[0], np.where(jm[y])[0]
            if len(xd) and len(xj):
                gap = min(gap, xd.min() - xj.max() - 1)
        print("   hueco entre la dama y la jaula:", gap, "px")
        if gap > 0:
            b = a.copy(); b[dm] = (0, 0, 0, 0)
            ys, xs = np.where(dm)
            for y, x in zip(ys, xs):
                b[y, x - gap] = a[y, x]
            a = b
    Image.fromarray(a, "RGBA").save(os.path.join(SAL, "g%d_fix.png" % i))
