"""Piezas comunes del tráiler de marionetas: recortar las figuras de Firefly (sobre verde), animarlas por claves,
colocarlas con su sombra y escribir el vídeo. Cada figura es UNA imagen entera: nunca se trocea."""
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg

W, H, FPS = 1920, 1080, 24

ease = lambda p: p * p * (3 - 2 * p)
seg = lambda t, a, b: min(1.0, max(0.0, (t - a) / (b - a)))


def recortar(path, alto, espejo=False, escala=None, distancia=False):
    """quita el verde (con despill), recorta, escala a `alto` px (o por `escala`, para que varias poses del mismo
    muñeco salgan al mismo tamaño). -> (RGBA, punto de los pies)
    distancia: recorta por distancia al color exacto del croma (esquina de arriba) y limpia el reflejo verde solo en
    los bordes; para figuras que tienen verde propio (el estandarte de Planta)."""
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    if distancia:
        clave = np.median(a[:8, :8].reshape(-1, 3), axis=0)
        alpha = np.clip((np.linalg.norm(a - clave, axis=2) - 40) / 50, 0, 1)
        borde = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9))) < 250
        g2 = np.where(borde, np.minimum(g, np.maximum(r, b) + 6), g)     # despill solo cerca del borde
    else:
        alpha = 1 - np.clip((g - np.maximum(r, b) - 28) / 52, 0, 1)
        g2 = np.minimum(g, np.maximum(r, b) + 6)
    im = Image.fromarray(np.dstack([r, g2, b, alpha * 255]).clip(0, 255).astype(np.uint8), 'RGBA')
    im = im.crop(Image.fromarray(((alpha > 0.5) * 255).astype(np.uint8)).getbbox())
    if espejo: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    k = escala if escala else alto / im.height
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    cols = np.where((np.asarray(im)[..., 3] > 128)[-6:].any(0))[0]
    return im, ((cols.min() + cols.max()) / 2, im.height)


def fondo(path):
    return Image.open(path).convert('RGBA').resize((W, H), Image.LANCZOS)


def pista(claves, t):
    """claves [(t, x, y, ang[, sx, sy])] -> (x, y, ang, sx, sy) en t, suavizado entre claves"""
    cl = [tuple(c) + (1.0, 1.0)[len(c) - 4:] for c in claves]
    if t <= cl[0][0]: return cl[0][1:]
    for a, b in zip(cl, cl[1:]):
        if t <= b[0]:
            q = ease((t - a[0]) / (b[0] - a[0]))
            return tuple(u + (v - u) * q for u, v in zip(a[1:], b[1:]))
    return cl[-1][1:]


def saltitos(tramos, t):
    """[(t0, t1, n, alto)] -> (altura, balanceo) de n saltitos entre t0 y t1"""
    for t0, t1, n, h in tramos:
        if t0 <= t < t1:
            s = np.sin(np.pi * n * (t - t0) / (t1 - t0))
            return abs(s) * h, 4 * s
    return 0.0, 0.0


def giro(t, t0, dur=0.35, ida=True):
    """escala x para darse la vuelta empezando en t0 (1 -> -1 si ida, -1 -> 1 si no)"""
    q = seg(t, t0, t0 + dur)
    v = np.cos(np.pi * q)
    return v if ida else -v


def poner(lienzo, spr, pie, x, y, ang=0.0, sx=1.0, sy=1.0, sombra=True, suelo=None, sombra_dx=22):
    """pies en (x, y); ang en grados (positivo = antihorario); sx < 0 = de espaldas; suelo: que no se hunda"""
    if sx < 0: spr = spr.transpose(Image.FLIP_LEFT_RIGHT); pie = (spr.width - pie[0], pie[1])
    ax = max(abs(sx), 0.04)
    if (ax, sy) != (1.0, 1.0):
        spr = spr.resize((max(1, round(spr.width * ax)), max(1, round(spr.height * sy))), Image.BICUBIC)
        pie = (pie[0] * ax, pie[1] * sy)
    D = int(np.hypot(spr.width, spr.height)) + 4
    tmp = Image.new('RGBA', (2 * D, 2 * D), (0, 0, 0, 0))
    tmp.paste(spr, (int(D - pie[0]), int(D - pie[1])))
    if ang: tmp = tmp.rotate(ang, Image.BICUBIC, center=(D, D))
    if suelo is not None:
        bajo = y - D + tmp.getchannel('A').point(lambda v: 255 if v > 128 else 0).getbbox()[3]
        if bajo > suelo + 4: y -= bajo - (suelo + 4)
    if sombra:
        a = tmp.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 0.42)
        sh = Image.new('RGBA', tmp.size, (40, 18, 4, 0)); sh.putalpha(a)
        lienzo.alpha_composite(sh, (int(x - D + sombra_dx), int(y - D + 6)))
    lienzo.alpha_composite(tmp, (int(x - D), int(y - D)))


def capa():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def sombra_suelo(c, x, floor, alto=0.0, ancho=150):
    k = 1 - min(alto, 80) / 110
    ov = capa()
    ImageDraw.Draw(ov).ellipse([x - ancho * k, floor - 12 * k, x + ancho * k, floor + 12 * k], fill=(30, 14, 2, int(120 * k)))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(8)))


def oscurecer(rgb, luz):
    return rgb if luz >= 1 else Image.eval(rgb, lambda v: int(v * luz))


def video(fotograma, dur, salida):
    ff = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium',
                           '-pix_fmt', 'yuv420p', str(salida)], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        ff.stdin.write(fotograma(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
