"""Prueba del tráiler en pixel art: el duelo y la derrota bajo la lluvia (320x180, ampliado x4)."""
import random
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PX = Path(sys.argv[1])            # Downloads/trailer_locke/pixel
SALIDA = PX.parent / 'prueba_pixel.mp4'
FFMPEG = r'C:\Program Files\Krita (x64)\bin\ffmpeg.exe'
FUENTE = Path(__file__).with_name('PressStart2P.ttf')
W, H, ESC, FPS = 320, 180, 4, 24
SUELO = 148
random.seed(3)


def anim(quien, nombre, dire):
    d = PX / quien / 'Idle' / 'animations' / nombre / dire
    return [Image.open(f).convert('RGBA') for f in sorted(d.glob('frame_*.png'))]


def pies(img):
    """Fila más baja con píxeles (los pies), para apoyar el sprite en el suelo."""
    return img.getbbox()[3]


H_ANDA, H_CORRE, H_TAJO, H_CAE = (anim('heroe', n, 'east') for n in ('andar', 'correr', 'tajo', 'derrota'))
R_ESPERA, R_TAJO = anim('rival', 'espera', 'west'), anim('rival', 'tajo', 'west')


def poner(lienzo, img, cx, base_ref):
    """Pega el sprite con el centro en cx y los pies (de su primer frame) sobre el suelo."""
    lienzo.alpha_composite(img, (int(cx - img.width / 2), SUELO - base_ref))


# ---------- fondo pintado con código ----------
def mezcla(a, b, u):
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def cielo(colores, img):
    d = img.load()
    n = len(colores) - 1
    for y in range(H):
        v = y / (SUELO + 4) * n
        for x in range(W):
            i = min(int(v), n - 1)
            u = v - i
            # tramado ordenado: cada banda se mezcla con la siguiente por puntos
            d[x, y] = colores[i + 1] if u * 16 > BAYER[y % 4][x % 4] + 0.5 else colores[i]


def montes(img, color, base, alto, semilla, paso):
    r = random.Random(semilla)
    dr = ImageDraw.Draw(img)
    h = base - alto * r.random()
    for x in range(0, W, paso):
        h = max(base - alto, min(base - 4, h + r.uniform(-1, 1) * paso * 0.9))
        dr.rectangle([x, int(h), x + paso - 1, SUELO], fill=color)


def fondo(tormenta):
    img = Image.new('RGB', (W, H))
    if tormenta:
        cielo([(14, 14, 22), (26, 28, 44), (41, 48, 66), (58, 68, 86), (70, 82, 98)], img)
    else:
        cielo([(26, 20, 44), (60, 30, 66), (120, 44, 70), (190, 78, 70), (236, 150, 84)], img)
    nubes = ImageDraw.Draw(img)
    r = random.Random(11)
    for _ in range(14):
        x, y, l = r.randrange(-40, W), r.randrange(8, 80), r.randrange(30, 90)
        col = (36, 38, 56) if tormenta else (90, 40, 70)
        nubes.rectangle([x, y, x + l, y + 2], fill=col)
        nubes.rectangle([x + 8, y - 2, x + l - 10, y], fill=col)
    montes(img, (30, 30, 48) if tormenta else (70, 36, 72), SUELO - 18, 34, 5, 6)
    montes(img, (22, 22, 34) if tormenta else (44, 26, 52), SUELO - 4, 22, 9, 4)
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, SUELO, W, H], fill=(28, 26, 34) if tormenta else (44, 34, 42))
    dr.rectangle([0, SUELO, W, SUELO + 1], fill=(48, 46, 56) if tormenta else (78, 56, 60))
    for _ in range(60):                                  # piedras y matojos
        x, y = r.randrange(W), r.randrange(SUELO + 3, H)
        dr.point((x, y), fill=(52, 50, 60) if tormenta else (82, 60, 62))
    for x, inc in ((26, -2), (58, 1), (262, 2), (298, -1)):   # espadas clavadas del campo de batalla
        dr.line([(x, SUELO - 14), (x + inc, SUELO + 2)], fill=(120, 120, 132))
        dr.line([(x - 3 + inc // 3, SUELO - 10), (x + 3 + inc // 3, SUELO - 10)], fill=(90, 70, 60))
    return img


ATARDECER, TORMENTA = fondo(False), fondo(True)

# ---------- textos ----------
LETRA = ImageFont.truetype(str(FUENTE), 8)


def texto(img, frase, y=164, alfa=1.0):
    capa = Image.new('RGBA', img.size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(capa)
    dr.fontmode = '1'
    ancho = dr.textlength(frase, font=LETRA)
    x = int((W - ancho) / 2)
    a = int(255 * alfa)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)):
        dr.text((x + dx, y + dy), frase, font=LETRA, fill=(0, 0, 0, a))
    dr.text((x, y), frase, font=LETRA, fill=(250, 240, 220, a))
    img.alpha_composite(capa)


TEXTOS = [(0.3, 2.6, 'Érase una vez…', 86), (2.9, 6.2, 'un caballero que lo tenía', 157), (2.9, 6.2, 'todo para ganar.', 168),
          (9.6, 11.4, 'Y lo perdió todo…', 164), (11.6, 13.8, '…en un solo combate.', 164)]

# ---------- la escena por tiempo ----------
T_ENTRA, T_CORRE, T_CHOQUE, T_CAE, T_LLUVIA, T_FIN = 2.8, 5.4, 5.9, 6.8, 9.2, 14.2
X_RIVAL = 212


def cuadro(t):
    if t < T_ENTRA:                                      # 1. negro con «Érase una vez…»
        img = Image.new('RGBA', (W, H), (0, 0, 0, 255))
        return img, 0, 0
    if t < T_LLUVIA:
        img = ATARDECER.convert('RGBA')
        sx = sy = 0
        if t < T_CORRE:                                  # el héroe llega andando
            u = (t - T_ENTRA) / (T_CORRE - T_ENTRA)
            poner(img, H_ANDA[int(t * 8) % len(H_ANDA)], 40 + 90 * u, pies(H_ANDA[0]))
            poner(img, R_ESPERA[int(t * 6) % len(R_ESPERA)], X_RIVAL, pies(R_ESPERA[0]))
        elif t < T_CHOQUE:                               # carga
            u = (t - T_CORRE) / (T_CHOQUE - T_CORRE)
            poner(img, H_CORRE[int(t * 14) % len(H_CORRE)], 130 + 34 * u, pies(H_CORRE[0]))
            poner(img, R_ESPERA[int(t * 6) % len(R_ESPERA)], X_RIVAL, pies(R_ESPERA[0]))
        elif t < T_CAE:                                  # choque: los dos tajos a la vez
            k = min(len(H_TAJO) - 1, int((t - T_CHOQUE) * 10))
            poner(img, H_TAJO[k], 164, pies(H_TAJO[0]))
            poner(img, R_TAJO[min(len(R_TAJO) - 1, k)], X_RIVAL - 4, pies(R_TAJO[0]))
            if k in (6, 7):
                sx, sy = random.choice((-3, 3)), random.choice((-2, 2))
        else:                                            # el héroe cae, el rival vuelve a esperar
            k = min(len(H_CAE) - 1, int((t - T_CAE) * 9))
            poner(img, H_CAE[k], 160 - min(k, 5) * 3, pies(H_CAE[0]))
            poner(img, R_ESPERA[int(t * 6) % len(R_ESPERA)], X_RIVAL, pies(R_ESPERA[0]))
        return img, sx, sy
    img = TORMENTA.convert('RGBA')                       # 3. la derrota bajo la lluvia, con la cámara más cerca
    poner(img, H_CAE[-1], 150, pies(H_CAE[0]))
    z = 2.0 - 0.15 * (t - T_LLUVIA) / (T_FIN - T_LLUVIA)  # se aleja muy despacio
    cw, ch = int(W / z), int(H / z)
    cx, cy = 150, SUELO - 22
    img = img.crop((cx - cw // 2, cy - ch // 2, cx - cw // 2 + cw, cy - ch // 2 + ch)).resize((W, H), Image.NEAREST)
    lluvia = ImageDraw.Draw(img)
    r = random.Random(int(t * 12))                       # la lluvia cambia a 12 fps
    for _ in range(140):
        x, y = r.randrange(-20, W), r.randrange(-10, H)
        lluvia.line([(x, y), (x - 3, y + 7)], fill=(120, 140, 170, 170))
    for _ in range(10):                                  # salpicaduras en el suelo
        x = r.randrange(W)
        lluvia.point((x, SUELO + r.randrange(2, 30)), fill=(170, 190, 210, 255))
    return img, 0, 0


# ---------- render ----------
ff = subprocess.Popen([FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W * ESC}x{H * ESC}',
                       '-r', str(FPS), '-i', '-', '-c:v', 'h264_qsv', '-global_quality', '16', '-pix_fmt', 'nv12', str(SALIDA)],
                      stdin=subprocess.PIPE)
n = int(T_FIN * FPS)
for f in range(n):
    t = f / FPS
    img, sx, sy = cuadro(t)
    if T_CHOQUE + 0.6 <= t < T_CHOQUE + 0.6 + 2 / FPS:   # destello blanco del choque
        img = Image.new('RGBA', (W, H), (255, 255, 255, 255))
    if sx or sy:
        img = Image.new('RGBA', (W, H), (0, 0, 0, 255)).copy() if False else img.transform(img.size, Image.AFFINE, (1, 0, -sx, 0, 1, -sy))
    for a, b, frase, y in TEXTOS:
        if a <= t <= b:
            texto(img, frase, y, min(1, (t - a) / 0.3, (b - t) / 0.3))
    if t > T_FIN - 1.0:                                  # fundido final a negro
        img = Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 255)), img, max(0.0, (T_FIN - t) / 1.0))
    if T_ENTRA <= t < T_ENTRA + 0.5:                     # entrada desde negro
        img = Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 255)), img, (t - T_ENTRA) / 0.5)
    ff.stdin.write(img.convert('RGB').resize((W * ESC, H * ESC), Image.NEAREST).tobytes())
ff.stdin.close()
print('codigo', ff.wait(), 'segundos', T_FIN)
