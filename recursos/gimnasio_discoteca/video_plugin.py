"""Video de como se ve el gimnasio discoteca (mapa 20) con su plugin 039_Discoteca, sin abrir el juego.
   PYTHONPATH=<imageio_ffmpeg> python3 video_plugin.py <mapa20.png> <carpeta Pictures/Discoteca> <salida.mp4> [segundos] [n_bola]
Reproduce update() del plugin sprite a sprite, con las mismas imagenes, posiciones, opacidades, mezclas (normal o
suma), colores (Sprite#color con alfa 255 = todo el sprite de ese color) y orden por z. Mapa entero, sin camara.
"""
import math
import random
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from PIL import Image

MAPA, DIR, SALIDA = sys.argv[1], sys.argv[2], sys.argv[3]
SEG = float(sys.argv[4]) if len(sys.argv) > 4 else 10.0
N_BOLA = int(sys.argv[5]) if len(sys.argv) > 5 else 24
FPS = 30
W, H = 992, 736

FOCOS = [[307.0, 280.0], [378.0, 280.0], [427.0, 280.0], [566.5, 280.0], [616.5, 280.0], [687.0, 280.0]]
LENTE = (12.5, -27.6)                     # foco_lente.png: lente abajo a la derecha, relativa al pie (32, 64)
BALDOSAS = [[349, 404, 0.0], [424, 404, 3.665], [499, 404, 1.047], [574, 404, 4.712],
            [349, 468, 0.524], [424, 468, 4.189], [499, 468, 1.571], [574, 468, 5.236],
            [349, 532, 1.047], [424, 532, 4.712], [499, 532, 2.094], [574, 532, 5.76]]
LAMPARAS = [[871.3, 225.1, 72.3], [870.5, 408.2, 72.3], [871.3, 591.4, 72.3],
            [947.4, 139.6, 53.7], [948.2, 321.2, 53.7], [948.6, 505.2, 53.7]]
COLORES = [[255, 64, 115], [77, 140, 255], [255, 217, 64], [90, 255, 140], [217, 77, 255], [64, 242, 255]]
CALIDA = [255, 184, 107]
BOLA_X, BOLA_Y = 498.0, 417.0
BOLA_ESQ = (448, 352)
N_PUNTOS = 90
PERSONAJES = None                                    # funcion (lienzo, t) que dibuja a la gente


def carga(n):
    return Image.open(f"{DIR}/{n}.png").convert("RGBA")


mapa = np.asarray(Image.open(MAPA).convert("RGB")).astype(np.float32) / 255
IM = {n: carga(n) for n in ("oscuridad", "brillan", "brillan_halo", "halo", "haz", "punto")}
FOCO = carga("foco_lente")
BOLA = [carga("bola%02d" % k) for k in range(N_BOLA)]

random.seed(7)                                       # como srand(7) del plugin (otros numeros, mismo reparto)
PUNTOS = []
for _ in range(N_PUNTOS):
    tam = 2.2 + random.random() * 1.8
    col = (255, 255, 255) if random.random() < 0.75 else tuple(128 + random.randrange(128) for _ in range(3))
    PUNTOS.append((tam / 3.3 * 0.83, col, random.random() * math.pi * 2, math.sqrt(0.04 + random.random() * 0.96)))


def sprite(lienzo, img, x, y, ox=0, oy=0, zx=1.0, zy=1.0, ang=0.0, espejo=False, opac=255, suma=False, color=None):
    """dibuja un Sprite de RGSS: origen (ox, oy) en (x, y), zoom, angulo en grados (antihorario), espejo"""
    if espejo:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    a = np.asarray(img).astype(np.float32) / 255
    rgb, al = a[..., :3], a[..., 3]
    if color is not None:
        rgb = np.broadcast_to(np.array(color, np.float32) / 255, rgb.shape)
    h, w = al.shape
    # caja de destino: las 4 esquinas transformadas
    r = math.radians(ang)
    c, s = math.cos(r), math.sin(r)
    def tr(px, py):
        dx, dy = (px - ox) * zx, (py - oy) * zy
        return x + dx * c + dy * s, y - dx * s + dy * c
    esq = [tr(0, 0), tr(w, 0), tr(0, h), tr(w, h)]
    x0, x1 = max(int(min(p[0] for p in esq)) - 1, 0), min(int(max(p[0] for p in esq)) + 2, W)
    y0, y1 = max(int(min(p[1] for p in esq)) - 1, 0), min(int(max(p[1] for p in esq)) + 2, H)
    if x0 >= x1 or y0 >= y1:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx, dy = xx - x, yy - y
    lx = (dx * c - dy * s) / zx + ox                  # inversa de tr
    ly = (dx * s + dy * c) / zy + oy
    dentro = (lx >= 0) & (lx < w) & (ly >= 0) & (ly < h)
    ix, iy = np.clip(lx.astype(int), 0, w - 1), np.clip(ly.astype(int), 0, h - 1)
    alfa = np.where(dentro, al[iy, ix], 0) * (opac / 255)
    src = rgb[iy, ix]
    zona = lienzo[y0:y1, x0:x1]
    if suma:
        zona += src * alfa[..., None]
    else:
        zona[:] = zona * (1 - alfa[..., None]) + src * alfa[..., None]


def fotograma(t):
    L = mapa.copy()
    # z 1: sombras de las baldosas (encima del suelo, debajo de los personajes)
    for bx, by, fase in BALDOSAS:
        pulso = 0.55 + 0.45 * (0.5 + 0.5 * math.sin(2 * math.pi * 2 * t + fase))
        op = round(175 * (1 - pulso)) / 255
        L[by:by + 64, bx:bx + 75] = L[by:by + 64, bx:bx + 75] * (1 - op) + np.array([10, 0, 25]) / 255 * op
    w, h = float(W), float(H)
    focos = []
    lx, ly = LENTE
    for i, (px, py) in enumerate(FOCOS):
        tx = w * 0.5 + w * 0.32 * math.sin(0.55 * t + i * 1.1) * (1 if i % 2 else -1)
        ty = h * 0.62 + h * 0.2 * math.sin(0.8 * t + i * 0.7)
        derecha = tx > px
        k = 0
        ox, oy = px + (lx if derecha else -lx), py + ly
        col = COLORES[(i + math.floor(t / 2)) % len(COLORES)]
        focos.append((px, py, tx, ty, ox, oy, k, derecha, col))
    # aparatos de los focos (como personajes, debajo del velo)
    for px, py, tx, ty, ox, oy, k, derecha, col in focos:
        sprite(L, FOCO, round(px), round(py), 32, 64, espejo=not derecha)
    if PERSONAJES:                                   # gente y Kaia (personajes_discoteca/video_gente.py), bajo el velo
        PERSONAJES(L, t)
    # 3000 velo, 3010 brillan, 3020 halo de los neones (suma)
    sprite(L, IM["oscuridad"], 0, 0)
    sprite(L, IM["brillan"], 0, 0)
    sprite(L, IM["brillan_halo"], 0, 0, opac=round(150 + 40 * math.sin(t * 3.1)), suma=True)
    # 3030 bola
    sprite(L, BOLA[int((t / 2.5) % 1.0 * N_BOLA) % N_BOLA], *BOLA_ESQ)
    # 3040 lamparas y charcos (suma)
    for lx_, ly_, rad in LAMPARAS:
        sprite(L, IM["halo"], round(lx_), round(ly_), 64, 64, rad / 29.0, rad / 29.0,
               opac=round(125 * (0.96 + 0.04 * math.sin(t * 13.0))), suma=True, color=CALIDA)
    for px, py, tx, ty, ox, oy, k, derecha, col in focos:
        sprite(L, IM["halo"], round(tx), round(ty), 64, 64, 1.7, 1.34, opac=105, suma=True, color=col)
    # 3050 haces
    for px, py, tx, ty, ox, oy, k, derecha, col in focos:
        vx, vy = tx - ox, ty - oy
        ang = 90 - math.degrees(math.atan2(vy, vx))
        sprite(L, IM["haz"], round(ox), round(oy), 48, 0, 1.0, math.hypot(vx, vy) / 256.0, ang, opac=120, suma=True, color=col)
    # 3060 lentes y puntos de la bola
    for px, py, tx, ty, ox, oy, k, derecha, col in focos:
        sprite(L, IM["halo"], round(ox), round(oy), 64, 64, 0.28, 0.28, opac=200, suma=True, color=col)
    giro = 0.35 * t
    for zoom, col, a0, r in PUNTOS:
        a = a0 + giro
        sprite(L, IM["punto"], round(BOLA_X + math.cos(a) * r * w * 0.55), round(BOLA_Y + math.sin(a) * r * h * 0.48),
               6, 6, zoom, zoom, opac=150, suma=True, color=col)
    return (np.clip(L, 0, 1) * 255).astype(np.uint8)


def grabar():
    ESC = 2                                              # al doble, pixel nitido
    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W * ESC}x{H * ESC}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium", SALIDA]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    n = int(SEG * FPS)
    for f in range(n):
        fr = fotograma(f / FPS)
        if ESC > 1:
            fr = fr.repeat(ESC, 0).repeat(ESC, 1)
        p.stdin.write(fr.tobytes())
        if f in (0, n // 2):
            Image.fromarray(fr).save(SALIDA.replace(".mp4", f"_{f // FPS:02d}s.png"))
    p.stdin.close()
    p.wait()
    print("video:", SALIDA, n, "fotogramas")


if __name__ == "__main__":
    grabar()
