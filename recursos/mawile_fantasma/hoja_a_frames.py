"""Pasa la hoja de Firefly (8 cuadros, 4x2, sobre verde #00FF00) a frames de pixel art para el juego.

  python3 hoja_a_frames.py <hoja.png> <carpeta de salida> [--alto 96] [--rejilla 4x2] [--ancla masa|pies] [--orden 1,0,3,2,3,0]
  --rejilla CxR: columnas por filas de la hoja (4x2 la normal; 2x2 las de la mega, de 4 cuadros). --ancla pies: alinea por la parte de abajo (el vestido, que no se mueve)
  en vez de por la silueta entera (si las mandibulas se mueven mucho, la masa baila). --orden: los cuadros de la tira, en el orden que se quiera (por si Firefly los
  pone desordenados o para repetir en ida y vuelta); numerados de 0 por filas.

Corta los 8 cuadros (las columnas no son de ancho igual: se cortan por los huecos), quita el verde (y su borde), alinea cada cuadro por el centro de su
silueta, reduce al lado cuadrado de --alto, reduce la paleta a una compartida y deja:
  frames/frame_0..7.png (RGBA), tira_<alto>.png (8 cuadros en fila; el formato de Graphics/Pokemon/Animados), fijo_<2*alto>.png (cuadro 0 al doble, como
  Graphics/Pokemon/Front), previa_x4.png y previa.gif (para verla).
"""
import os
import sys

import numpy as np
from PIL import Image

HOJA, SALIDA = sys.argv[1], sys.argv[2]
ALTO = int(sys.argv[sys.argv.index("--alto") + 1]) if "--alto" in sys.argv else 96
COLORES = 64 if "--nativo" in sys.argv else 48
CxR = sys.argv[sys.argv.index("--rejilla") + 1] if "--rejilla" in sys.argv else "4x2"
NC, NF = [int(v) for v in CxR.split("x")]
ANCLA = sys.argv[sys.argv.index("--ancla") + 1] if "--ancla" in sys.argv else "masa"
NATIVO = "--nativo" in sys.argv        # reduce EXACTAMENTE a la mitad (BOX): la rejilla de pixel de Firefly es de 2 px, asi se queda 1 pixel de arte = 1 px, sin remuestreo borroso (--alto se ignora)
EFECTO = "--efecto" in sys.argv        # un efecto (no un personaje): cada cuadro se queda centrado en SU casilla, cuadrado, sin alinear por la silueta
ORDEN = [int(v) for v in sys.argv[sys.argv.index("--orden") + 1].split(",")] if "--orden" in sys.argv else list(range(NC * NF))
os.makedirs(os.path.join(SALIDA, "frames"), exist_ok=True)

im = Image.open(HOJA).convert("RGB")
a = np.array(im).astype(int)
W, H = im.size
def verde(px):
    return (px[..., 1] > 140) & (px[..., 0] < 120) & (px[..., 2] < 120) & (px[..., 1] - np.maximum(px[..., 0], px[..., 2]) > 60)


# cortes: la fila por el hueco horizontal mas ancho cerca del medio y las columnas por los 3 huecos mas anchos de cada fila (si dos cuadros se tocan, cae al reparto igual)
def huecos(vacio, minimo=2):
    """tramos vacios [(inicio, fin)] de un perfil booleano"""
    r, i = [], None
    for k, v in enumerate(vacio):
        if v and i is None:
            i = k
        if not v and i is not None:
            r.append((i, k - 1))
            i = None
    if i is not None:
        r.append((i, len(vacio) - 1))
    return [t for t in r if t[1] - t[0] + 1 >= minimo]


ocupado = ~verde(a)


def cortes(vacio, n, largo):
    """n-1 cortes por los huecos mas anchos de un perfil vacio (en su centro); si no hay tantos, reparto igual"""
    if "--igual" in sys.argv:                  # hoja de cuadros iguales (las de efectos, con cuadros casi vacios, engañan a la busqueda de huecos)
        return [round(k * largo / n) for k in range(n + 1)]
    hs = [t for t in huecos(vacio) if 0 < t[0] and t[1] < largo - 1]
    hs = sorted(sorted(hs, key=lambda t: t[1] - t[0], reverse=True)[: n - 1], key=lambda t: t[0])
    if len(hs) == n - 1:
        return [0] + [(t[0] + t[1]) // 2 for t in hs] + [largo]
    return [round(k * largo / n) for k in range(n + 1)]


cf = cortes(ocupado.sum(1) < 3, NF, H)
FILAS = [(cf[k], cf[k + 1]) for k in range(NF)]
COLS = [cortes(ocupado[y0:y1].sum(0) < 3, NC, W) for (y0, y1) in FILAS]
print("filas", FILAS, "columnas", COLS)


cuadros = []
for f in range(NF):
    for c in range(NC):
        y0, y1 = FILAS[f]
        x0, x1 = COLS[f][c], COLS[f][c + 1]
        px = a[y0:y1, x0:x1].copy()
        v = verde(px)
        # el borde de antialias: lo muy verdoso se quita; el resto se limpia del tinte verde
        tinte = (px[..., 1] - np.maximum(px[..., 0], px[..., 2]))
        v |= (tinte > 40) & (px[..., 1] > 110)
        px[..., 1] = np.where(tinte > 0, np.maximum(px[..., 0], px[..., 2]), px[..., 1])
        alfa = np.where(v, 0, 255).astype(np.uint8)
        rgba = np.dstack([px.clip(0, 255).astype(np.uint8), alfa])
        cuadros.append(Image.fromarray(rgba, "RGBA"))

# centro de la silueta de cada cuadro
centros = []
for q in cuadros:
    m = np.array(q)[..., 3] > 0
    ys, xs = np.where(m)
    if EFECTO:
        centros.append((q.width / 2.0, q.height / 2.0))
    elif ANCLA == "pies":                       # la parte de abajo (3 de cada 10 filas): x del vestido y la linea del suelo
        bajo = ys > ys.max() - 0.30 * (ys.max() - ys.min())
        centros.append((xs[bajo].mean(), ys.max() - 0.15 * (ys.max() - ys.min())))
    else:
        centros.append((xs.mean(), ys.mean()))
# lienzo comun donde cada silueta queda centrada en su centro de masa
R = 330
lienzo = []
for q, (cx, cy) in zip(cuadros, centros):
    L = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0))
    L.alpha_composite(q, (int(round(R - cx)), int(round(R - cy))))
    lienzo.append(L)
# caja comun de todos los cuadros
union = None
for L in lienzo:
    b = L.getchannel("A").point(lambda v: 255 if v > 0 else 0).getbbox()
    union = b if union is None else (min(union[0], b[0]), min(union[1], b[1]), max(union[2], b[2]), max(union[3], b[3]))
if EFECTO:
    lado_e = max(cuadros[0].width, cuadros[0].height)
    union = (R - lado_e // 2, R - lado_e // 2, R + lado_e // 2, R + lado_e // 2)
ancho, alto = union[2] - union[0], union[3] - union[1]
lado = max(ancho, alto)
pad = 0 if EFECTO else int(lado * 0.02)
cx0 = (union[0] + union[2]) // 2 - lado // 2 - pad
cy0 = (union[1] + union[3]) // 2 - lado // 2 - pad if EFECTO else union[3] + pad - (lado + 2 * pad)      # los pies abajo del cuadro (las figuras anchas no flotan en un cuadrado vacio)
caja = (cx0, cy0, cx0 + lado + 2 * pad, cy0 + lado + 2 * pad)
print("caja comun", caja, "lado", lado + 2 * pad)


if NATIVO:
    ALTO = (lado + 2 * pad) // 2
    print("lado nativo", ALTO)


def reducir(L):
    c = L.crop(caja)
    arr = np.array(c).astype(float)
    pre = arr[..., :3] * (arr[..., 3:4] / 255.0)                  # alfa premultiplicado: sin halos
    pm = Image.fromarray(np.dstack([pre, arr[..., 3:4]]).clip(0, 255).astype(np.uint8), "RGBA")
    pm = pm.resize((ALTO, ALTO), Image.BOX if NATIVO else Image.LANCZOS)
    o = np.array(pm).astype(float)
    al = o[..., 3:4]
    rgb = np.where(al > 0, o[..., :3] * 255.0 / np.maximum(al, 1), 0)
    return rgb.clip(0, 255), (al[..., 0] > 128)


rgbs, mascaras = zip(*[reducir(L) for L in lienzo])
# paleta compartida
todos = np.concatenate([r[m] for r, m in zip(rgbs, mascaras)]).astype(np.uint8)
# los violetas (llamitas, ojos) son pocos pixeles y se los comeria el gris: se repiten en la muestra para que la paleta les reserve colores
f = todos.astype(int)
violeta = f[(f[:, 2] - f[:, 1] > 35) & (f[:, 0] - f[:, 1] > 15)]
if len(violeta):
    todos = np.concatenate([todos] + [violeta.astype(np.uint8)] * 12)
muestra = Image.fromarray(todos.reshape(-1, 1, 3), "RGB")
pal = muestra.quantize(colors=COLORES, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
finales = []
for r, m in zip(rgbs, mascaras):
    q = Image.fromarray(r.astype(np.uint8), "RGB").quantize(palette=pal, dither=Image.Dither.NONE).convert("RGB")
    arr = np.dstack([np.array(q), np.where(m, 255, 0).astype(np.uint8)])
    finales.append(Image.fromarray(arr, "RGBA"))
def limpia(f):
    """quita los pixeles opacos aislados (sin vecinos opacos arriba/abajo/izquierda/derecha): la 'sal' de la reduccion"""
    a = np.array(f)
    op = a[..., 3] > 0
    vec = np.zeros(op.shape, int)
    vec[1:, :] += op[:-1, :]; vec[:-1, :] += op[1:, :]; vec[:, 1:] += op[:, :-1]; vec[:, :-1] += op[:, 1:]
    suelto = op & (vec == 0)
    a[suelto, 3] = 0
    return Image.fromarray(a, "RGBA")


finales = [limpia(finales[k]) for k in ORDEN]
for i, f in enumerate(finales):
    f.save(os.path.join(SALIDA, "frames", "frame_%d.png" % i))
tira = Image.new("RGBA", (ALTO * len(finales), ALTO), (0, 0, 0, 0))
for i, f in enumerate(finales):
    tira.alpha_composite(f, (i * ALTO, 0))
tira.save(os.path.join(SALIDA, "tira_%d.png" % ALTO))
finales[0].resize((ALTO * 2, ALTO * 2), Image.NEAREST).save(os.path.join(SALIDA, "fijo_%d.png" % (ALTO * 2)))
# previas
S = 4
cols_p = 4 if len(finales) > 4 else len(finales)
fil_p = (len(finales) + cols_p - 1) // cols_p
prev = Image.new("RGBA", (cols_p * ALTO * S, fil_p * ALTO * S), (60, 60, 80, 255))
for i, f in enumerate(finales):
    prev.alpha_composite(f.resize((ALTO * S, ALTO * S), Image.NEAREST), ((i % cols_p) * ALTO * S, (i // cols_p) * ALTO * S))
prev.convert("RGB").save(os.path.join(SALIDA, "previa_x4.png"))
gif = []
for f in finales:
    g = Image.new("RGBA", (ALTO * 3, ALTO * 3), (60, 60, 80, 255))
    g.alpha_composite(f.resize((ALTO * 3, ALTO * 3), Image.NEAREST))
    gif.append(g.convert("RGB"))
gif[0].save(os.path.join(SALIDA, "previa.gif"), save_all=True, append_images=gif[1:], duration=120, loop=0)
print("listo en", SALIDA)
