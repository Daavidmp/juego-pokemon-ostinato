"""Anima el sprite nativo 70x47 (mawile_v2_nativo_70x47.png) SIN remuestrear: la mandibula se abre con un cizallado por columnas (la punta del hocico sube k pixeles y la bisagra, ninguno),
el hueco se rellena con el violeta del interior, el bajo del vestido ondea 1 px y la dama respira 1 px. Todo sobre los pixeles originales: la paleta y el pixel no cambian.

  python3 animar_v2.py <sprite.png> <carpeta de salida> [--espejo] [--corte 34] [--bisagra 25] [--dama 42]
  --espejo: el sprite tiene el hocico a la DERECHA (la vista de espaldas): se voltea, se anima y se vuelve a voltear. --corte: fila de abajo del hocico; --bisagra: x desde la que no se mueve nada;
  --dama: x desde la que empieza la dama (se mide en el sprite ya volteado).
Sale frames/frame_0..N.png (ida y vuelta: cerrada, media, abierta, muy abierta, abierta, media), tira.png, previa_x6.png y previa.gif.
"""
import os
import sys

import numpy as np
from PIL import Image

SPR, SALIDA = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(SALIDA, "frames"), exist_ok=True)
ESPEJO = "--espejo" in sys.argv
SOMBRA = "--sombra" in sys.argv            # vista de espaldas: dentro de la boca no brilla el violeta ni se ven colmillos, solo sombra
opt = lambda n, d: int(sys.argv[sys.argv.index(n) + 1]) if n in sys.argv else d  # noqa: E731
im0 = Image.open(SPR).convert("RGBA")
if ESPEJO:
    im0 = im0.transpose(Image.FLIP_LEFT_RIGHT)
a = np.array(im0)
h, w = a.shape[:2]
KMAX = 9
Y_CORTE = opt("--corte", 34)            # fila de abajo del hocico (el contorno negro de debajo); la mandibula de abajo empieza en la 35
X_BISAGRA = opt("--bisagra", 25)          # desde aqui hacia la derecha, nada se mueve
VIOLETA = (66, 72, 84) if SOMBRA else tuple(int(v) for v in a[38, 11][:3])        # (124, 65, 212)
OSCURO = (46, 52, 62) if SOMBRA else (74, 36, 132)                                 # la sombra de dentro de la boca, justo debajo del hocico (un color nuevo)
print("violeta", VIOLETA, "oscuro", OSCURO)
LADY_X = opt("--dama", 42)             # la dama: x >= 42 (cabeza, brazos y vestido)


def cuadro(k, vestido, respira):
    ABAJO = 4                                              # lo que puede bajar la mandibula de abajo
    H = h + KMAX + ABAJO
    out = np.zeros((H, w, 4), np.uint8)
    off = KMAX
    BLANCO = (238, 238, 246, 255)
    for x in range(w):
        f = max(0.0, (X_BISAGRA - x) / float(X_BISAGRA)) if x < X_BISAGRA else 0.0
        su = int(round(0.6 * k * f))                       # sube el hocico y la jaula de arriba
        sl = int(round(0.4 * k * f))                       # baja la mandibula de abajo
        for y in range(h):
            if a[y, x, 3] == 0:
                continue
            yy = y + off
            if x >= LADY_X:
                yy -= respira                              # la dama flota: sube 1 px entera
                if y >= 37:                                # el bajo del vestido ondea
                    xx = x + vestido * (1 if y >= 41 else 0)          # solo la franja de abajo del vestido ondea, entera (sin filas alternas, que parecian un borde de puntos)
                    if 0 <= xx < w:
                        out[yy, xx] = a[y, x]
                    continue
            elif x < X_BISAGRA and y <= Y_CORTE:
                yy -= su
            elif x < X_BISAGRA:
                yy += sl
            out[yy, x] = a[y, x]
        arriba, abajo = Y_CORTE + off - su, Y_CORTE + off + sl + 1
        if su + sl > 0 and out[arriba, x, 3] > 0 and out[abajo, x, 3] > 0:
            n = su + sl
            for g in range(1, n + 1):
                yy = arriba + g
                if out[yy, x, 3] == 0:
                    out[yy, x] = (*(OSCURO if g <= max(1, n // 3) else VIOLETA), 255)
            if n >= 4 and not SOMBRA:                      # colmillos: tres filas que se afinan, colgando del hocico y subiendo de la mandibula
                if x % 6 in (2, 3):
                    for g in (1, 2):
                        out[arriba + g, x] = BLANCO
                    if x % 6 == 2:
                        out[arriba + 3, x] = BLANCO
                elif x % 6 in (5, 0):
                    for g in (0, 1):
                        out[abajo - 1 - g, x] = BLANCO
                    if x % 6 == 5:
                        out[abajo - 3, x] = BLANCO
    r = Image.fromarray(out, "RGBA")
    return r.transpose(Image.FLIP_LEFT_RIGHT) if ESPEJO else r


orden = [(0, 0, 0), (3, 1, 0), (6, 0, 1), (9, -1, 1), (6, 0, 1), (3, 1, 0)]
fr = [cuadro(k, v, r) for k, v, r in orden]
for i, f in enumerate(fr):
    f.save(os.path.join(SALIDA, "frames", "frame_%d.png" % i))
tira = Image.new("RGBA", (w * len(fr), fr[0].height), (0, 0, 0, 0))
for i, f in enumerate(fr):
    tira.alpha_composite(f, (i * w, 0))
tira.save(os.path.join(SALIDA, "tira.png"))
S = 6
FH = fr[0].height
prev = Image.new("RGBA", (3 * (w + 6) * S, 2 * (FH + 4) * S), (70, 70, 95, 255))
for i, f in enumerate(fr):
    prev.alpha_composite(f.resize((f.width * S, f.height * S), Image.NEAREST), ((i % 3) * (w + 6) * S + 3 * S, (i // 3) * (FH + 4) * S + 2 * S))
prev.convert("RGB").save(os.path.join(SALIDA, "previa_x6.png"))
gif = []
for f in fr:
    g = Image.new("RGBA", (f.width * S + 40, f.height * S + 40), (70, 70, 95, 255))
    g.alpha_composite(f.resize((f.width * S, f.height * S), Image.NEAREST), (20, 20))
    gif.append(g.convert("RGB"))
gif[0].save(os.path.join(SALIDA, "previa.gif"), save_all=True, append_images=gif[1:], duration=130, loop=0)
print("listo", SALIDA, len(fr), "cuadros de", w, "x", fr[0].height)
