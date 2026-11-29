# Fondo de la banda de info del ataque (diseno C6 / D2): 760 x 121, corte inclinado como la ficha,
# degradado 100deg del color del tipo a casi negro y sombra 0 3px 6px rgba(0,0,0,.3). Margen 12 (abajo 20).
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = 'C:/Users/ASUS/Music/Pokemon Ostinato/Pokémon Ostinato/Graphics/UI/Ostinato/Combate/ataque_info/'
os.makedirs(OUT, exist_ok=True)
W, H, M, MB, SS = 760, 121, 12, 20, 4
COL = {'NORMAL': (130, 130, 130), 'FIGHTING': (219, 149, 62), 'FLYING': (125, 171, 207), 'POISON': (137, 103, 202),
       'GROUND': (160, 117, 69), 'ROCK': (169, 163, 133), 'BUG': (162, 156, 55), 'GHOST': (106, 77, 113),
       'STEEL': (120, 172, 200), 'FIRE': (217, 110, 76), 'WATER': (72, 156, 223), 'GRASS': (92, 145, 59),
       'ELECTRIC': (221, 186, 62), 'PSYCHIC': (220, 124, 148), 'ICE': (107, 196, 199), 'DRAGON': (88, 118, 187),
       'DARK': (78, 73, 70), 'FAIRY': (215, 156, 226)}
# forma: polygon(73px 0, 100% 0, calc(100% - 57px) 100%, 16px 100%)
m = Image.new('L', (W * SS, H * SS), 0)
ImageDraw.Draw(m).polygon([(73 * SS, 0), (W * SS, 0), ((W - 57) * SS, H * SS), (16 * SS, H * SS)], fill=255)
mask = np.array(m.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255.0
# degradado CSS 100deg: t a lo largo de (sin 100, -cos 100)
a = math.radians(100); dx, dy = math.sin(a), -math.cos(a)
L = abs(W * dx) + abs(H * dy)
ys, xs = np.mgrid[0:H, 0:W].astype(np.float32) + 0.5
t = ((xs - W / 2) * dx + (ys - H / 2) * dy) / L + 0.5
def degradado(c):
    paradas = [(0.0, c + (1.0,)), (0.22, c + (0.8,)), (0.55, (20, 20, 22, 0.9)), (1.0, (10, 10, 12, 0.92))]
    out = np.zeros((H, W, 4), np.float32)
    for (t0, c0), (t1, c1) in zip(paradas, paradas[1:]):
        sel = (t >= t0) & (t <= t1)
        k = ((t - t0) / (t1 - t0))[sel][:, None]
        p0 = np.array([c0[0] * c0[3], c0[1] * c0[3], c0[2] * c0[3], c0[3]])   # premultiplicado (como CSS)
        p1 = np.array([c1[0] * c1[3], c1[1] * c1[3], c1[2] * c1[3], c1[3]])
        out[sel] = p0 * (1 - k) + p1 * k
    return out
for tipo, c in COL.items():
    g = degradado(c)
    al = g[..., 3] * mask
    rgb = np.where(g[..., 3:4] > 0, g[..., :3] / np.maximum(g[..., 3:4], 1e-6), 0)
    banda = np.zeros((H, W, 4), np.uint8)
    banda[..., :3] = rgb.clip(0, 255).astype(np.uint8)
    banda[..., 3] = (al * 255).round().astype(np.uint8)
    lienzo = Image.new('RGBA', (W + 2 * M, H + M + MB), (0, 0, 0, 0))
    # sombra: la silueta (con su alfa) bajada 3 y difuminada (blur 6 = sigma 3), al 30 %
    sil = Image.new('L', lienzo.size, 0)
    sil.paste(Image.fromarray(banda[..., 3]), (M, M + 3))
    sil = sil.filter(ImageFilter.GaussianBlur(3))
    sombra = Image.new('RGBA', lienzo.size, (0, 0, 0, 0))
    sombra.putalpha(sil.point(lambda v: int(v * 0.3)))
    lienzo.alpha_composite(sombra)
    lienzo.alpha_composite(Image.fromarray(banda), (M, M))
    lienzo.save(OUT + tipo + '.png')
print('hecho', len(COL))
