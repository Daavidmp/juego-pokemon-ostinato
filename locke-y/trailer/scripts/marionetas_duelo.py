"""Prueba del duelo con las marionetas de Firefly (ff_marioneta_heroe / ff_marioneta_rival, sobre verde) encima de
fondo_duelo_marionetas.png. Cada caballero es UNA imagen entera: se mueve a saltitos, se inclina, tiembla y cae,
sin trocearlo.

    python3 marionetas_duelo.py <carpeta imagenes> <salida.mp4> [--still t]    (--still: un fotograma a t s, PNG)
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg

IMG = Path(sys.argv[1]); SALIDA = Path(sys.argv[2])
STILL = float(sys.argv[sys.argv.index('--still') + 1]) if '--still' in sys.argv else None
W, H, FPS, DUR = 1920, 1080, 24, 11.0
FLOOR = 912          # línea de la hierba del fondo, donde apoyan los pies
ALTO = 500           # altura de cada caballero en pantalla (px)


def recortar(path, espejo=False):
    """quita el verde (con despill), recorta al contenido y escala a ALTO. Devuelve RGBA y el punto de los pies."""
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = g - np.maximum(r, b)
    alpha = 1 - np.clip((verde - 28) / (80 - 28), 0, 1)
    g2 = np.minimum(g, np.maximum(r, b) + 6)                 # despill: el reflejo verde del croma, fuera
    rgba = np.dstack([r, g2, b, alpha * 255]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(rgba, 'RGBA')
    im = im.crop(Image.fromarray(((alpha > 0.5) * 255).astype(np.uint8)).getbbox())
    if espejo: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    s = ALTO / im.height
    im = im.resize((round(im.width * s), ALTO), Image.LANCZOS)
    al = np.asarray(im)[..., 3] > 128                        # pies: centro de lo opaco en la fila de abajo
    cols = np.where(al[-6:].any(0))[0]
    return im, ((cols.min() + cols.max()) / 2, im.height)


fondo = Image.open(IMG / 'fondo_duelo_marionetas.png').convert('RGBA').resize((W, H))
heroe, pie_h = recortar(IMG / 'ff_marioneta_heroe.png')
rival, pie_r = recortar(IMG / 'ff_marioneta_rival.png', espejo=True)   # el rival mira a la izquierda


def poner(lienzo, spr, pie, x, y, ang=0.0, piv=None, tumbado=False):
    """pega spr con sus pies en (x, y), girado ang grados (positivo = antihorario) sobre piv (por defecto los pies).
    tumbado: lo apoya en el suelo (su punto más bajo en FLOOR), para cuando cae"""
    px, py = piv or pie
    D = int(np.hypot(spr.width, spr.height)) + 4
    tmp = Image.new('RGBA', (2 * D, 2 * D), (0, 0, 0, 0))
    tmp.paste(spr, (int(D - px), int(D - py)))
    if ang: tmp = tmp.rotate(ang, Image.BICUBIC, center=(D, D))
    ox, oy = pie[0] - px, pie[1] - py                       # el pivote no siempre es el pie
    if tumbado:
        fondo_y = y - oy - D + tmp.getchannel('A').point(lambda v: 255 if v > 128 else 0).getbbox()[3]
        y += FLOOR + 4 - fondo_y
    # sombra: el recorte, oscuro y borroso, desplazado sobre el decorado
    a = tmp.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 0.42)
    sh = Image.new('RGBA', tmp.size, (40, 18, 4, 0)); sh.putalpha(a)
    lienzo.alpha_composite(sh, (int(x - ox - D + 22), int(y - oy - D + 6)))
    lienzo.alpha_composite(tmp, (int(x - ox - D), int(y - oy - D)))


def suelo(lienzo, x, alto_salto, ancho=150):
    """sombra de contacto en la hierba; se encoge al saltar"""
    k = 1 - min(alto_salto, 60) / 90
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse([x - ancho * k, FLOOR - 12 * k, x + ancho * k, FLOOR + 12 * k], fill=(30, 14, 2, int(120 * k)))
    lienzo.alpha_composite(ov.filter(ImageFilter.GaussianBlur(8)))


def chispa(lienzo, x, y, f):
    """destello del choque de espadas; f = 0..1 de vida"""
    if not 0 <= f <= 1: return
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    R = 30 + 90 * f; al = int(255 * (1 - f))
    for i in range(10):
        t = i * np.pi / 5 + 0.3
        d.line([x + np.cos(t) * R * 0.3, y + np.sin(t) * R * 0.3, x + np.cos(t) * R, y + np.sin(t) * R], fill=(255, 240, 170, al), width=5)
    d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(255, 255, 230, al))
    lienzo.alpha_composite(ov)


ease = lambda p: p * p * (3 - 2 * p)
seg = lambda t, a, b: min(1.0, max(0.0, (t - a) / (b - a)))


def fotograma(t):
    c = fondo.copy()
    # --- héroe (mira a la derecha: inclinarse hacia delante = ángulo negativo)
    hx, hy, ha, hpiv = 640.0, 0.0, 0.0, None
    p = seg(t, 0.5, 3.0); hx = -320 + (640 + 320) * ease(p)
    if 0 < p < 1: hy = abs(np.sin(np.pi * 6 * p)) * 26; ha = 4 * np.sin(np.pi * 6 * p)
    hy += 3 * np.sin(t * 3.1) * (t > 3)
    if 5.1 <= t < 6.0: hx -= 60 * (1 - ease(seg(t, 5.1, 6.0))) + 8 * np.sin(t * 90) * (t < 5.4); ha += 6 * (1 - seg(t, 5.1, 6.0))
    if 6.0 <= t < 7.0:
        q = seg(t, 6.0, 6.3) if t < 6.3 else 1 - seg(t, 6.3, 7.0)
        hx += 300 * ease(q); ha -= 12 * ease(q)
    if t >= 7.9:                                           # cae de espaldas, girando sobre el talón
        q = seg(t, 7.9, 8.7); q = q * q
        rebote = 4 * np.sin(np.pi * seg(t, 8.7, 9.0)) if t >= 8.7 else 0
        ha = 84 * q - rebote; hx += 120 * q; hpiv = (pie_h[0] - 60, pie_h[1])
    # --- rival (mira a la izquierda: inclinarse hacia delante = ángulo positivo)
    rx, ry, ra = 1280.0, 0.0, 0.0
    p = seg(t, 0.5, 3.0); rx = W + 320 - (W + 320 - 1280) * ease(p)
    if 0 < p < 1: ry = abs(np.sin(np.pi * 6 * p + 1)) * 26; ra = -4 * np.sin(np.pi * 6 * p + 1)
    ry += 3 * np.sin(t * 2.7 + 1) * (t > 3)
    if 4.2 <= t < 6.0:
        if t < 4.8: q = ease(seg(t, 4.2, 4.8)); ra -= 8 * q; rx += 30 * q
        elif t < 5.1: q = ease(seg(t, 4.8, 5.1)); ra += -8 + 22 * q; rx += 30 - 330 * q
        else: q = ease(seg(t, 5.1, 6.0)); ra += 14 * (1 - q); rx -= 300 * (1 - q)
    if 6.3 <= t < 7.0: rx += 35 * (1 - ease(seg(t, 6.3, 7.0))) + 6 * np.sin(t * 90) * (t < 6.5)
    if 7.0 <= t < 8.6:
        if t < 7.6: q = ease(seg(t, 7.0, 7.6)); ra -= 12 * q; ry += 24 * q; rx += 20 * q
        elif t < 7.9: q = ease(seg(t, 7.6, 7.9)); ra += -12 + 32 * q; ry += 24 * (1 - q); rx += 20 - 360 * q
        else: q = ease(seg(t, 7.9, 8.6)); ra += 20 * (1 - q); rx -= 340 * (1 - q)
    if t >= 9.0: ry += abs(np.sin(np.pi * 2 * seg(t, 9.0, 10.0))) * 20 * (t < 10)     # saltito de victoria
    # --- temblor de cámara en los golpes
    sx = sy = 0
    for th, amp in ((5.1, 8), (6.3, 5), (7.9, 16)):
        if th <= t < th + 0.35:
            k = (1 - (t - th) / 0.35) * amp; sx += k * np.sin(t * 97); sy += k * np.cos(t * 83)
    suelo(c, hx, hy if t < 7.9 else 0, 150 if t < 7.9 else 230); suelo(c, rx, ry)
    poner(c, rival, pie_r, rx, FLOOR - ry, ra)
    poner(c, heroe, pie_h, hx, FLOOR - hy, ha, hpiv, tumbado=t >= 8.3)
    chispa(c, 790, 600, (t - 5.1) / 0.3); chispa(c, 1150, 640, (t - 6.3) / 0.3); chispa(c, 760, 560, (t - 7.9) / 0.4)
    if sx or sy:
        z = 1 / 1.03                                          # un pelín de zoom para que el temblor no enseñe borde
        c = c.transform((W, H), Image.AFFINE, (z, 0, W * (1 - z) / 2 - sx, 0, z, H * (1 - z) / 2 - sy), Image.BICUBIC)
    # fundidos: entra de negro, al final la luz baja y funde a negro
    luz = min(1.0, t / 0.5) * (1 - 0.35 * seg(t, 9.0, 10.0)) * (1 - seg(t, 10.0, 11.0))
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
