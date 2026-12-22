"""Duelo de las marionetas (v2, más ataques). Cada caballero es UNA imagen de Firefly entera (sobre verde); se mueve
por claves (x, salto, giro, estirar/aplastar) sobre fondo_duelo_marionetas.png.

    python3 marionetas_duelo2.py <carpeta imagenes> <salida.mp4> [--still t]

Coreografía: entran a saltitos · el rival se pavonea · 1 salto en plancha del rival · 2 doble estocada del héroe ·
3 embestida con el escudo (el héroe sale volando) · 4 tajo desde arriba, el héroe lo esquiva y la espada levanta
polvo · 5 ataque giratorio del héroe · 6 intercambio rápido en el centro · se separan · golpe final en salto del
rival y el héroe cae · saltitos de victoria y fundido.
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg

IMG = Path(sys.argv[1]); SALIDA = Path(sys.argv[2])
STILL = float(sys.argv[sys.argv.index('--still') + 1]) if '--still' in sys.argv else None
W, H, FPS, DUR = 1920, 1080, 24, 14.5
FLOOR = 912          # línea de la hierba del fondo
ALTO = 500           # altura de cada caballero en pantalla


def recortar(path, espejo=False):
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    alpha = 1 - np.clip((g - np.maximum(r, b) - 28) / 52, 0, 1)
    g2 = np.minimum(g, np.maximum(r, b) + 6)                 # despill
    im = Image.fromarray(np.dstack([r, g2, b, alpha * 255]).clip(0, 255).astype(np.uint8), 'RGBA')
    im = im.crop(Image.fromarray(((alpha > 0.5) * 255).astype(np.uint8)).getbbox())
    if espejo: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.resize((round(im.width * ALTO / im.height), ALTO), Image.LANCZOS)
    cols = np.where((np.asarray(im)[..., 3] > 128)[-6:].any(0))[0]
    return im, ((cols.min() + cols.max()) / 2, im.height)


fondo = Image.open(IMG / 'fondo_duelo_marionetas.png').convert('RGBA').resize((W, H))
HEROE = recortar(IMG / 'ff_marioneta_heroe.png')
RIVAL = recortar(IMG / 'ff_marioneta_rival.png', espejo=True)

ease = lambda p: p * p * (3 - 2 * p)
seg = lambda t, a, b: min(1.0, max(0.0, (t - a) / (b - a)))


def pista(claves, t):
    """claves: [(t, x, y, ang, sx, sy)] -> valores en t (suavizado entre claves; sx/sy opcionales)"""
    claves = [c + (1.0, 1.0)[len(c) - 4:] if len(c) < 6 else c for c in claves]
    if t <= claves[0][0]: return claves[0][1:]
    for a, b in zip(claves, claves[1:]):
        if t <= b[0]:
            q = ease((t - a[0]) / (b[0] - a[0]))
            return tuple(u + (v - u) * q for u, v in zip(a[1:], b[1:]))
    return claves[-1][1:]


def saltitos(tramos, t):
    """[(t0, t1, n, alto)] -> altura de los saltitos y un balanceo"""
    for t0, t1, n, h in tramos:
        if t0 <= t < t1:
            s = np.sin(np.pi * n * (t - t0) / (t1 - t0))
            return abs(s) * h, 4 * s
    return 0.0, 0.0


# ---------------------------------------------------------------- coreografía
# héroe: mira a la derecha (inclinarse hacia delante = ángulo negativo). rival: mira a la izquierda (al revés).
H_CLAVES = [
    (0.0, 620, 0, 0), (3.0, 700, 0, 0),          # ya está en el campo: viene del prólogo
    (4.45, 700, 0, 0), (4.6, 620, 0, 12), (4.9, 610, 0, 0),                      # 1 recibe el salto en plancha
    (5.0, 610, 0, 0), (5.12, 720, 0, -14), (5.24, 650, 0, -2), (5.36, 740, 0, -16), (5.6, 680, 0, 0),   # 2 doble estocada
    (6.05, 680, 0, 0), (6.3, 540, 110, 22), (6.55, 470, 0, 6, 1.10, 0.86), (6.7, 470, 0, 0),           # 3 sale volando
    (7.0, 470, 0, 0), (7.2, 330, 70, 10), (7.35, 330, 0, 0, 1.08, 0.88), (7.5, 330, 0, 0),             # 4 esquiva
    (7.7, 340, 0, 0), (8.1, 520, 0, -10), (8.4, 520, 0, 0),                     # 5 giro (el giro va aparte)
    (8.7, 520, 0, 0), (9.0, 640, 0, 0), (9.9, 640, 0, 0),                        # 6 intercambio
    (10.0, 640, 0, 0), (10.4, 520, 0, 0),                                        # se separan
    (11.05, 520, 0, 0), (11.4, 640, 150, 60), (11.75, 720, 0, 86), (11.85, 720, 0, 80), (11.95, 720, 0, 86),  # cae
]
H_SALTOS = [(1.8, 3.0, 2, 14), (7.7, 8.1, 1, 30), (10.0, 10.4, 1, 40)]

R_CLAVES = [
    (0.5, 2240, 0, 0), (3.0, 1240, 0, 0),
    (3.8, 1240, 0, 0), (3.95, 1240, 0, -6, 1.06, 0.9), (4.25, 1070, 180, 14, 0.95, 1.08),
    (4.45, 1080, 0, 22, 1.08, 0.9), (4.9, 1100, 0, 0),                           # 1 salto en plancha
    (5.12, 1100, 0, 0), (5.2, 1128, 0, -6), (5.3, 1105, 0, 0), (5.44, 1138, 0, -7), (5.7, 1120, 0, 0),   # 2 encaja
    (5.8, 1150, 0, -8), (6.05, 950, 0, 12), (6.4, 1000, 0, 0),                  # 3 embestida con el escudo
    (6.6, 1000, 0, 0), (6.95, 1010, 0, -18, 1.0, 1.05), (7.18, 860, 0, 34), (7.6, 900, 0, 0),           # 4 tajo
    (8.1, 900, 0, 0), (8.25, 1010, 0, -12), (8.6, 1020, 0, 0),                  # 5 recibe el giro
    (9.0, 1020, 0, 0), (9.9, 1020, 0, 0),
    (10.0, 1020, 0, 0), (10.4, 1240, 0, 0),
    (10.5, 1240, 0, -6, 1.06, 0.9), (10.8, 1040, 210, -16, 0.95, 1.08), (11.05, 900, 0, 32, 1.08, 0.9),  # golpe final
    (11.5, 1060, 0, 0),
]
R_SALTOS = [(0.5, 3.0, 6, 26), (3.05, 3.75, 2, 30), (10.0, 10.4, 1, 40), (12.0, 13.2, 3, 28)]

GOLPES = [  # (t, x, y, fuerza): chispa + temblor
    (4.45, 880, 600, 9), (5.12, 960, 640, 4), (5.36, 985, 640, 5), (6.05, 800, 690, 10),
    (8.1, 800, 620, 9), (9.12, 830, 600, 4), (9.32, 830, 640, 4), (9.52, 830, 590, 4), (9.72, 830, 630, 4),
    (11.05, 720, 600, 20)]
POLVO = [(4.45, 1080), (6.55, 470), (7.18, 560), (7.35, 330), (11.05, 900), (11.75, 470)]


def poner(lienzo, spr, pie, x, y, ang=0.0, sx=1.0, sy=1.0, apoyar=False, sombra=True):
    """pies en (x, y); sx < 0 = de espaldas (para el giro); apoyar: que no se hunda en el suelo"""
    if sx < 0: spr = spr.transpose(Image.FLIP_LEFT_RIGHT); pie = (spr.width - pie[0], pie[1])
    ax, ay = max(abs(sx), 0.04), sy
    if (ax, ay) != (1.0, 1.0):
        spr = spr.resize((max(1, round(spr.width * ax)), max(1, round(spr.height * ay))), Image.BICUBIC)
        pie = (pie[0] * ax, pie[1] * ay)
    D = int(np.hypot(spr.width, spr.height)) + 4
    tmp = Image.new('RGBA', (2 * D, 2 * D), (0, 0, 0, 0))
    tmp.paste(spr, (int(D - pie[0]), int(D - pie[1])))
    if ang: tmp = tmp.rotate(ang, Image.BICUBIC, center=(D, D))
    if apoyar:
        bajo = y - D + tmp.getchannel('A').point(lambda v: 255 if v > 128 else 0).getbbox()[3]
        if bajo > FLOOR + 4: y -= bajo - (FLOOR + 4)
    if sombra:
        a = tmp.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 0.42)
        sh = Image.new('RGBA', tmp.size, (40, 18, 4, 0)); sh.putalpha(a)
        lienzo.alpha_composite(sh, (int(x - D + 22), int(y - D + 6)))
    lienzo.alpha_composite(tmp, (int(x - D), int(y - D)))


def capa():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def sombra_suelo(c, x, alto, ancho=150):
    k = 1 - min(alto, 80) / 110
    ov = capa()
    ImageDraw.Draw(ov).ellipse([x - ancho * k, FLOOR - 12 * k, x + ancho * k, FLOOR + 12 * k], fill=(30, 14, 2, int(120 * k)))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(8)))


def chispa(c, x, y, f, fuerza):
    if not 0 <= f <= 1: return
    ov = capa(); d = ImageDraw.Draw(ov)
    R = (20 + 9 * fuerza) * (0.4 + f); al = int(255 * (1 - f))
    for i in range(10):
        t = i * np.pi / 5 + 0.3 + fuerza
        d.line([x + np.cos(t) * R * 0.3, y + np.sin(t) * R * 0.3, x + np.cos(t) * R, y + np.sin(t) * R], fill=(255, 240, 170, al), width=5)
    d.ellipse([x - 8 - fuerza, y - 8 - fuerza, x + 8 + fuerza, y + 8 + fuerza], fill=(255, 255, 230, al))
    c.alpha_composite(ov)


def polvo(c, x, f):
    if not 0 <= f <= 1: return
    ov = capa(); d = ImageDraw.Draw(ov)
    rng = np.random.default_rng(int(x))
    for i in range(9):
        dx = rng.uniform(-1, 1); r = 14 + 26 * f * rng.uniform(0.6, 1.2)
        cx, cy = x + dx * 140 * (0.3 + f), FLOOR - 6 - 40 * f * rng.uniform(0.2, 1)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(190, 150, 95, int(150 * (1 - f))))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(4)))


def punta_local(spr, derecha):
    """punta de la espada en el recorte: la más a la derecha (héroe) o la más a la izquierda de arriba (rival)"""
    al = np.asarray(spr)[..., 3] > 128
    ys, xs = np.nonzero(al)
    if derecha:
        i = np.argmax(xs)
    else:
        arriba = ys < spr.height * 0.3
        i = np.flatnonzero(arriba)[np.argmin(xs[arriba])]
    return float(xs[i]), float(ys[i])


PUNTA_H = punta_local(HEROE[0], True)
PUNTA_R = punta_local(RIVAL[0], False)


def estado(t):
    """(x, alto, ang, sx, sy) del héroe y del rival en t"""
    hx, hy, ha, hsx, hsy = pista(H_CLAVES, t)
    rx, ry, ra, rsx, rsy = pista(R_CLAVES, t)
    s, b = saltitos(H_SALTOS, t); hy += s; ha += b
    s, b = saltitos(R_SALTOS, t); ry += s; ra -= b
    if 3.0 < t < 11.05: hy += 3 * np.sin(t * 3.1); ry += 3 * np.sin(t * 2.7 + 1)
    if 7.7 <= t < 8.1: hsx = np.cos(2 * np.pi * seg(t, 7.7, 8.1))          # giro: se da la vuelta y vuelve
    if 9.0 <= t < 9.9:                                                      # intercambio rápido
        w = np.sin(2 * np.pi * 2.5 * (t - 9.0))
        ha += -9 * max(0, w); hx += 30 * max(0, w) - 18 * max(0, -w)
        ra += 9 * max(0, -w); rx -= 30 * max(0, -w) - 18 * max(0, w)
    return (hx, hy, ha, hsx, hsy), (rx, ry, ra, rsx, rsy)


def punta(spr_pie, local, st):
    """posición en pantalla de la punta de la espada para el estado st (misma cuenta que poner())"""
    spr, pie = spr_pie
    x, y, ang, sx, sy = st
    px, py = local
    if sx < 0: px = spr.width - px; pie = (spr.width - pie[0], pie[1])
    ax = max(abs(sx), 0.04)
    dx, dy = (px - pie[0]) * ax, (py - pie[1]) * sy
    a = np.radians(ang)
    return (x + dx * np.cos(a) + dy * np.sin(a), FLOOR - y - dx * np.sin(a) + dy * np.cos(a))


def estela(c, pts, fuerza):
    """cinta que sigue a la punta: ancha y opaca en la punta, fina y transparente al final"""
    if fuerza <= 0 or len(pts) < 3: return
    ov = capa(); d = ImageDraw.Draw(ov)
    P = np.array(pts, np.float32)
    n = len(P)
    for i in range(n - 1):
        a, b = P[i], P[i + 1]
        t_ = np.array([b[0] - a[0], b[1] - a[1]]); L = np.hypot(*t_) + 1e-6
        nr = np.array([-t_[1], t_[0]]) / L
        w0, w1 = 26 * (1 - i / n), 26 * (1 - (i + 1) / n)
        al = int(210 * fuerza * (1 - i / n) ** 1.3)
        d.polygon([tuple(a + nr * w0 * 0.15), tuple(b + nr * w1 * 0.15), tuple(b - nr * w1), tuple(a - nr * w0)],
                  fill=(255, 248, 220, al))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1.6)))


def fantasma(c, spr_pie, st, alfa):
    spr, pie = spr_pie
    g = spr.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * alfa)))
    x, y, ang, sx, sy = st
    poner(c, g, pie, x, FLOOR - y, ang, sx, sy, sombra=False)


def fotograma(t):
    c = fondo.copy()
    (hx, hy, ha, hsx, hsy), (rx, ry, ra, rsx, rsy) = estado(t)
    for x in (hx,) if t < 11.05 else ():
        sombra_suelo(c, x, hy)
    if t >= 11.05: sombra_suelo(c, hx, 0, 240 * seg(t, 11.3, 11.75) + 60)
    sombra_suelo(c, rx, ry)
    for t0, x in POLVO: polvo(c, x, (t - t0) / 0.5)
    # tajos: estela que sigue la punta de la espada y arrastre de la figura, solo cuando la espada va rápida
    for k, (fig, loc) in enumerate(((RIVAL, PUNTA_R), (HEROE, PUNTA_H))):
        sts = [estado(t - i / 96)[1 - k] for i in range(12)]
        tips = [punta(fig, loc, st) for st in sts]
        v = np.hypot(tips[0][0] - tips[4][0], tips[0][1] - tips[4][1]) * 24      # px/s
        f = min(1.0, (v - 700) / 900)
        if f > 0:
            g = min(1.0, (v - 1600) / 800)                 # arrastre solo en los golpes más rápidos
            if g > 0:
                for j, al in ((8, 0.14 * g), (4, 0.24 * g)):
                    fantasma(c, fig, sts[j], al)
            estela(c, tips, f)
    poner(c, *RIVAL, rx, FLOOR - ry, ra, rsx, rsy)
    poner(c, *HEROE, hx, FLOOR - hy, ha, hsx, hsy, apoyar=t >= 11.05)
    sx = sy = 0
    for t0, x, y, fz in GOLPES:
        chispa(c, x, y, (t - t0) / 0.3, fz)
        if t0 <= t < t0 + 0.35:
            k = (1 - (t - t0) / 0.35) * fz; sx += k * np.sin(t * 97); sy += k * np.cos(t * 83)
    if 11.05 <= t < 11.25:                                                  # destello del golpe final
        ov = Image.new('RGBA', (W, H), (255, 250, 230, int(170 * (1 - seg(t, 11.05, 11.25)))))
        c.alpha_composite(ov)
    if sx or sy:
        z = 1 / 1.03
        c = c.transform((W, H), Image.AFFINE, (z, 0, W * (1 - z) / 2 - sx, 0, z, H * (1 - z) / 2 - sy), Image.BICUBIC)
    luz = (1 - 0.35 * seg(t, 12.5, 13.5)) * (1 - seg(t, 13.5, 14.5))
    rgb = c.convert('RGB')
    if luz < 1: rgb = Image.eval(rgb, lambda v: int(v * luz))
    return rgb


if STILL is not None:
    fotograma(STILL).save(SALIDA); print('guardado', SALIDA); sys.exit()
ff = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                       '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium',
                       '-pix_fmt', 'yuv420p', str(SALIDA)], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    ff.stdin.write(fotograma(i / FPS).tobytes())
ff.stdin.close(); ff.wait()
print('guardado', SALIDA)
