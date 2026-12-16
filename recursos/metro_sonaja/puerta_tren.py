"""Dibuja por codigo la puerta del tren abriendose (3 pasos) sobre el fotograma 0 del tren: la puerta doble del vagon del medio (la de las casillas 17 aprox. con el tren parado).

  python3 puerta_tren.py <carpeta del tren (tren/)> <carpeta del juego>

Sale tren_puerta_1..3.png (914x96, el tren entero con la puerta a 1/3, 2/3 y abierta del todo) en la carpeta del tren y en Graphics/Pictures/Metro.
La puerta doble esta en x 561-620, y 60-135 del tren a tamano de Firefly (1513x159); al tamano del juego (x0,6038) queda en x 339-374, y 36-81.
"""
import os
import sys

from PIL import Image, ImageDraw

D, JUEGO = sys.argv[1], sys.argv[2]
nat = Image.open(os.path.join(D, "tren_nativo_0.png")).convert("RGBA")
X0, X1, Y0, Y1 = 561, 620, 60, 135            # marco de la puerta doble
MARCO = 5                                      # el borde del marco no se toca
ix0, ix1, iy0, iy1 = X0 + MARCO, X1 - MARCO, Y0 + MARCO + 1, Y1 - MARCO


def interior(ancho, alto):
    """Lo que se ve dentro: techo oscuro, pared calida con luz, suelo y una barra vertical."""
    im = Image.new("RGBA", (ancho, alto))
    d = ImageDraw.Draw(im)
    for y in range(alto):
        t = y / max(alto - 1, 1)
        if t < 0.18:
            c = (34, 26, 22)
        elif t < 0.82:
            u = (t - 0.18) / 0.64
            c = (int(232 - 40 * u), int(190 - 50 * u), int(110 - 40 * u))
        else:
            c = (122, 92, 64)
        d.line([(0, y), (ancho, y)], fill=c + (255,))
    d.line([(ancho // 2, 0), (ancho // 2, alto)], fill=(150, 154, 164, 255), width=2)        # barra
    for k in range(3):                                                                        # sombra en los lados
        d.line([(k, 0), (k, alto)], fill=(30, 24, 20, 255 - 60 * k))
        d.line([(ancho - 1 - k, 0), (ancho - 1 - k, alto)], fill=(30, 24, 20, 255 - 60 * k))
    return im


for paso, f in ((1, 0.34), (2, 0.67), (3, 1.0)):
    t = nat.copy()
    ancho = ix1 - ix0
    ab = max(2, round(ancho * 0.86 * f))         # ancho de la abertura (el 86 % como mucho: quedan los cantos de las hojas)
    lado = (ancho - ab) // 2
    cx0 = ix0 + lado
    # lo de las hojas que queda a los lados se conserva; la abertura se rellena con el interior
    t.paste(interior(ab, iy1 - iy0), (cx0, iy0))
    # las hojas que se meten dejan un borde oscuro junto a la abertura
    d = ImageDraw.Draw(t)
    d.line([(cx0 - 1, iy0), (cx0 - 1, iy1)], fill=(12, 14, 20, 255))
    d.line([(cx0 + ab, iy0), (cx0 + ab, iy1)], fill=(12, 14, 20, 255))
    t.save(os.path.join(D, "tren_puerta_nativo_%d.png" % paso))
    g = t.resize((round(t.width * 96 / t.height), 96), Image.LANCZOS)
    g.save(os.path.join(D, "tren_puerta_%d.png" % paso))
    g.save(os.path.join(JUEGO, "Graphics", "Pictures", "Metro", "tren_puerta_%d.png" % paso))
print("listo", g.size)
