"""Hoja de personaje de Firefly (4x4 sobre verde) -> charset del juego como el de Kaia (256x256, cuadros de 64x64).

  python3 hoja_firefly.py <imagen de Firefly> <salida.png> [--altura 50 | --factor 0.104] [--sin-ojos]

1. Quita el verde (y el filo verdoso de alrededor).
2. Parte la imagen en 4x4 casillas iguales; en cada una recorta el personaje.
3. Lo reduce a 32 px de cuadro (el dibujo de Kaia es 32x32 al doble) con el MISMO factor en todas las casillas (el de la
   casilla más alta, para que mida --altura/2 px), vecino más cercano sobre una versión suavizada para no perder líneas,
   y paleta reducida; luego lo dobla a 64. Pies en la misma línea (fila 62) y centrado en x.
4. Ojos (David: «que no sean esos puntos»): en cada cuadro, a 32 px, las rayitas oscuras dentro de la piel de la cara
   pasan a un ojo de 2x3 como los del juego: pestaña negra, iris oscuro y un brillo blanco. --sin-ojos lo salta.
"""
import sys

import numpy as np
from PIL import Image

ENTRADA, SALIDA = sys.argv[1], sys.argv[2]
ALTURA = int(sys.argv[sys.argv.index("--altura") + 1]) if "--altura" in sys.argv else 50


def sin_verde(im):
    """Quita solo el verde del fondo (casi puro: ~ (4, 248, 2)); un pelo o una ropa verdes (65, 150, 71) se quedan.
    En el filo pegado al fondo, el verde que sobra se baja."""
    a = np.array(im.convert("RGBA")).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g > 180) & (r < 120) & (b < 120) & (g - np.maximum(r, b) > 90)
    a[verde, 3] = 0
    toca = np.zeros_like(verde)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        toca |= np.roll(np.roll(verde, dy, 0), dx, 1)
    filo = toca & ~verde & (g - np.maximum(r, b) > 60)
    a[filo, 1] = np.maximum(a[filo, 0], a[filo, 2])
    return Image.fromarray(a.astype(np.uint8))


NEGRO, IRIS, BRILLO = (16, 8, 20), (58, 34, 28), (255, 255, 255)


def ojos(a):
    """Las rayitas de los ojos (oscuras, con piel encima y a un lado: el flequillo tiene pelo encima) -> ojo de 2x3.
    Como mucho dos, a la misma altura (la primera fila donde aparecen)."""
    rgb = a[..., :3].astype(int)
    vis = a[..., 3] > 0
    piel = vis & (rgb[..., 0] > 200) & (rgb[..., 1] > 150) & (rgb[..., 0] - rgb[..., 2] > 25)
    if piel.sum() < 6:
        return a                                     # de espaldas: sin cara
    oscuro = vis & ~piel & (rgb.sum(2) < 520)
    h, w = oscuro.shape
    cand = [(y, x) for y in range(1, h - 1) for x in range(1, w - 1)
            if oscuro[y, x] and piel[y - 1, x] and (piel[y, x - 1] or piel[y, x + 1])]
    if not cand:
        return a
    fila = min(y for y, _ in cand)
    xs = sorted({x for y, x in cand if y <= fila + 1})
    grupos = []
    for x in xs:                                     # columnas pegadas = el mismo ojo
        if grupos and x - grupos[-1][-1] <= 1:
            grupos[-1].append(x)
        else:
            grupos.append([x])
    grupos = grupos[:2] if len(grupos) <= 2 else sorted(grupos, key=lambda g: abs(np.mean(g) - w / 2))[:2]
    out = a.copy()
    centro = np.mean([np.mean(g) for g in grupos]) if len(grupos) == 2 else None
    for g in grupos:
        x = g[0]
        if len(g) >= 2:
            xa, xb = g[0], g[0] + 1
        else:
            # de frente crece hacia fuera de la cara; de lado, hacia donde hay piel
            hacia = (1 if x > centro else -1) if centro is not None else (1 if piel[fila, min(x + 1, w - 1)] else -1)
            xa, xb = sorted((x, x + hacia))
        brillo_der = (centro is None and xb == x) or (centro is not None and x < centro)
        top = fila
        dibujo = [(top, (NEGRO, NEGRO)), (top + 1, (IRIS, BRILLO) if brillo_der else (BRILLO, IRIS)), (top + 2, (IRIS, IRIS))]
        for yy, cols in dibujo:
            if yy < h:
                for xx, col in zip((xa, xb), cols):
                    if 0 <= xx < w and vis[yy, xx]:
                        out[yy, xx, :3] = col
    return out


im = sin_verde(Image.open(ENTRADA))
W, H = im.size
cw, ch = W / 4, H / 4
recortes = []
for r in range(4):
    for c in range(4):
        cel = im.crop((round(c * cw), round(r * ch), round((c + 1) * cw), round((r + 1) * ch)))
        al = np.array(cel)[..., 3] > 0
        ys, xs = np.where(al)
        recortes.append(cel.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)))
alto_max = max(c.height for c in recortes)
f = (ALTURA / 2) / alto_max                      # todas con el mismo factor
if "--factor" in sys.argv:                       # el mismo para todos los personajes (los sentados quedan más bajos)
    f = float(sys.argv[sys.argv.index("--factor") + 1]) * 1024 / W
hoja = Image.new("RGBA", (256, 256))
for i, c in enumerate(recortes):
    w, h = max(1, round(c.width * f)), max(1, round(c.height * f))
    p = c.resize((w, h), Image.LANCZOS)
    a = np.array(p)
    a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    p = Image.fromarray(a).quantize(colors=24, method=Image.Quantize.FASTOCTREE).convert("RGBA")
    a = np.array(p)
    a[..., 3] = np.where(np.array(Image.fromarray(np.array(Image.fromarray(a))[..., 3])) > 0, 255, 0)
    if "--sin-ojos" not in sys.argv:
        a = ojos(a)
    p = Image.fromarray(a).resize((w * 2, h * 2), Image.NEAREST)
    r, c_ = divmod(i, 4)
    x = c_ * 64 + (64 - p.width) // 2
    y = r * 64 + 62 - p.height
    hoja.alpha_composite(p, (x, max(r * 64, y)))
hoja.save(SALIDA)
print(SALIDA, "factor", round(f, 3))
