"""Video SIN abrir el juego: Kaia baja la escalera nueva del mapa 45, aparece en el metro (mapa 46), espera al tren, entra por la LUZ del borde de arriba del tren (desde su lado del anden) y el tren se va.

  python3 video_entrada.py <carpeta del juego> <salida.mp4>

Imita lo que hace el juego: pantalla de 682x384 (con la camara siguiendo a Kaia y sin salirse del mapa), corte seco entre mapas (sin fundido), la oscuridad de 029 en el 45,
el efecto de los escalones (mas lento y un saltito), y el tren con la MISMA logica que 050_TrenMetro.rb (40 fps de juego: llega a los 4 s, frena 7,5 s, al parar se enciende la luz de entrada, espera 7 s y
sale en 6,5 s; las luces del tren no parpadean). Meterse en el tren es un invento del video: el teleport al interior no esta hecho.
"""
import math
import os
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from PIL import Image

JUEGO, ARCHIVO = sys.argv[1], sys.argv[2]
AQUI = os.path.dirname(os.path.abspath(__file__))
FPS, VW, VH, ESC = 30, 682, 384, 2
T_PASO, LENTO = 0.27, 1.5                      # una casilla andando (velocidad 3); en escalera tarda 1,5 veces mas
FILA = {2: 0, 4: 1, 6: 2, 8: 3}
DIRS = {"abajo": 2, "izq": 4, "der": 6, "arriba": 8}
PASO = {"abajo": (0, 1), "izq": (-1, 0), "der": (1, 0), "arriba": (0, -1)}


def carga(r):
    return Image.open(os.path.join(JUEGO, r)).convert("RGBA")


def mapa(mid):
    ruta = os.path.join(AQUI, "_mapa%d.png" % mid)
    subprocess.run([sys.executable, os.path.join(AQUI, "..", "ciudad_mejoras", "dibuja_mapa.py"), JUEGO, str(mid), ruta, "--sin-eventos"],
                   check=True, capture_output=True)
    return Image.open(ruta).convert("RGBA")


M45, M46 = mapa(45), mapa(46)
OSC45 = carga("Graphics/Pictures/Tunel/oscuro_45.png")
KAIA = carga("Graphics/Characters/kaia.png")
KW = KAIA.width // 4
TREN = [carga("Graphics/Pictures/Metro/tren_0.png")]
LUZ = carga("Graphics/Pictures/Metro/tren_luz.png")


def kaia_cuadro(d, pat):
    return KAIA.crop((pat * KW, FILA[DIRS[d]] * KW, pat * KW + KW, FILA[DIRS[d]] * KW + KW))


# ---------------- el recorrido de Kaia: lista de (tipo, ...) ----------------
def ruta(x, y, pasos, lento_fn=lambda x, y: False, tiempo0=0.0):
    """pasos: [(dir, n)]; devuelve los tramos [(t0, t1, x0, y0, x1, y1, dir, lento, indice)]."""
    out, t, k = [], tiempo0, 0
    for d, n in pasos:
        for _ in range(n):
            dx, dy = PASO[d]
            lento = lento_fn(x, y)
            dur = T_PASO * (LENTO if lento else 1.0)
            out.append((t, t + dur, x, y, x + dx, y + dy, d, lento, k))
            t += dur; x += dx; y += dy; k += 1
    return out, t, x, y


def estado(tramos, t, final, dir_final="abajo"):
    for (t0, t1, x0, y0, x1, y1, d, lento, k) in tramos:
        if t0 <= t < t1:
            f = (t - t0) / (t1 - t0)
            pat = (k * 2 + (1 if f >= 0.5 else 0)) % 4
            salto = -3 * abs(math.sin(2 * math.pi * f)) if lento else 0
            return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, d, pat, salto
    return final[0], final[1], dir_final, 0, 0


# ---------------- ESCENA A: la escalera del 45 ----------------
escalon45 = lambda x, y: (28 <= x <= 31 and 10 <= y <= 12) or (3 <= x <= 6 and 9 <= y <= 12) or (15 <= x <= 18 and 1 <= y <= 4)  # noqa: E731
trA, durA, xA, yA = ruta(24, 7, [("der", 5), ("abajo", 6)], escalon45)
DUR_A = durA + 0.6

# ---------------- ESCENA B: el metro y el tren (la logica de 050_TrenMetro.rb) ----------------
F_JUEGO = 40.0
PRIMERO, LLEGADA, PARADO, SAL_F, ENTRE = 160, 300, 280, 260, 800
X_INI, X_PARADA, X_DER, X_IZQ = 128 - TREN[0].width, 180, 1150, 128
LUZ_DX, LUZ_Y, LUZ_ENTRA, PEGAR, Y_TREN = [71, 229, 370, 528, 667, 827], 296, 24, 4, 330
escalon46 = lambda x, y: 19 <= x <= 22 and 2 <= y <= 5  # noqa: E731
trB1, tB, xB, yB = ruta(20, 3, [("abajo", 6), ("der", 2)], escalon46)         # baja al anden y va a la puerta mas cercana a la escalera (casilla 22, fila 9)
T_PARADO = (PRIMERO + LLEGADA) / F_JUEGO                                          # el tren para
T_LUZ = T_PARADO + LUZ_ENTRA / F_JUEGO                                            # la luz de entrada ya esta del todo
trB2, tB2, xB2, yB2 = ruta(xB, yB, [("abajo", 1)], tiempo0=T_LUZ + 0.5)           # un paso: a la linea amarilla (fila 10), justo encima de la luz
T_ENTRA = tB2 + 0.25
T_DENTRO = T_ENTRA + 0.45                                                         # entra al tren (se funde en la luz)
T_SALE = T_PARADO + PARADO / F_JUEGO
DUR_B = T_SALE + SAL_F / F_JUEGO * 0.92 + 0.8


def tren(t):
    """(x, modo) segun la logica del plugin (el parpadeo de luces del tren se quito)."""
    f = t * F_JUEGO
    if f < PRIMERO:
        return None
    if f < PRIMERO + LLEGADA:
        k = (f - PRIMERO) / LLEGADA
        return X_INI + (X_PARADA - X_INI) * (1 - (1 - k) ** 3), "mueve"
    if t < T_SALE:
        return X_PARADA, "parado"
    k = min((t - T_SALE) * F_JUEGO / SAL_F, 1.0)
    return X_PARADA + (X_DER - X_PARADA) * (k ** 3), "mueve"


def kaia_B(t):
    if t < T_LUZ + 0.5:
        return estado(trB1, t, (xB, yB), "abajo") + (1.0,)
    if t < T_DENTRO:
        x, y, d, pat, salto = estado(trB2, t, (xB2, yB2), "abajo")
        alfa = 1.0 if t < T_ENTRA else max(0.0, 1 - (t - T_ENTRA) / (T_DENTRO - T_ENTRA))
        return x, y, d, pat, salto, alfa
    return xB2, yB2, "abajo", 0, 0, 0.0


# ---------------- dibujo ----------------
def ventana(base, kx, ky):
    cx = int(min(max(kx * 32 + 16 - VW // 2, 0), base.width - VW))
    cy = int(min(max(ky * 32 + 16 - VH // 2, 0), base.height - VH))
    return cx, cy


def pega(dest, img, x, y, alfa=1.0):
    if alfa < 1.0:
        a = img.getchannel("A").point(lambda v: int(v * alfa))
        img = img.copy(); img.putalpha(a)
    dest.paste(img, (int(x), int(y)), img)


def suma_luz(im, x, y, fuerza):
    """Mezcla ADITIVA (blend_type 1 del juego) de la luz de entrada en (x, y) de la ventana."""
    w, h = LUZ.size
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, im.width), min(y + h, im.height)
    if x1 <= x0 or y1 <= y0:
        return
    src = np.array(LUZ.crop((x0 - x, y0 - y, x1 - x, y1 - y))).astype(float)
    dst = np.array(im.crop((x0, y0, x1, y1))).astype(float)
    dst[..., :3] = np.minimum(255, dst[..., :3] + src[..., :3] * (src[..., 3:4] / 255.0) * fuerza)
    im.paste(Image.fromarray(dst.astype(np.uint8), "RGBA"), (x0, y0))


def fotograma(t):
    if t < DUR_A:
        base = M45
        x, y, d, pat, salto = estado(trA, t, (xA, yA), "abajo")
        cx, cy = ventana(base, x, y)
        im = base.crop((cx, cy, cx + VW, cy + VH))
        pega(im, kaia_cuadro(d, pat), x * 32 + 16 - KW // 2 - cx, y * 32 + 32 - KW + salto - cy)
        im.alpha_composite(OSC45.crop((cx, cy, cx + VW, cy + VH)))             # la oscuridad de 029 por encima de todo
        return im
    tt = t - DUR_A
    x, y, d, pat, salto, alfa = kaia_B(tt)
    cx, cy = ventana(M46, x, y) if tt < T_DENTRO else ventana(M46, xB2, yB2)
    im = M46.crop((cx, cy, cx + VW, cy + VH))
    if T_PARADO <= tt < T_SALE:                                                # la luz de entrada: SOLO sobre el suelo; se enciende al parar y late suave
        f = tt * F_JUEGO
        fuerza = min((tt - T_PARADO) * F_JUEGO / LUZ_ENTRA, 1.0) * (200 + 55 * math.sin(f / 14.0)) / 255.0
        for dx in LUZ_DX:                                                      # una luz por cada puerta del tren (6)
            suma_luz(im, X_PARADA + dx - LUZ.width // 2 - cx, LUZ_Y - cy, fuerza)
    if alfa > 0:
        pega(im, kaia_cuadro(d, pat), x * 32 + 16 - KW // 2 - cx, y * 32 + 32 - KW + salto - cy, alfa)
    tr = tren(tt)                                                              # el tren va POR ENCIMA de Kaia (z 800 en el juego)
    if tr:
        tx, modo = tr
        izq = int(round(tx)); der = izq + TREN[0].width
        vi, vd = max(izq, X_IZQ), min(der, X_DER)
        if vd > vi:
            vib = 1 if (modo == "mueve" and int(tt * F_JUEGO / 5) % 2 == 1) else 0
            pega(im, TREN[0].crop((vi - izq, PEGAR, vd - izq, 96)), vi - cx, Y_TREN - cy + vib)
    return im


total = DUR_A + DUR_B
n = int(total * FPS)
cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (VW * ESC, VH * ESC), "-r", str(FPS), "-i", "-",
       "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium", ARCHIVO]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
fotos = {int(DUR_A * FPS) - 2: "escalera", int((DUR_A + 1.0) * FPS): "llegada", int((DUR_A + T_PARADO - 1.5) * FPS): "tren_frenando",
         int((DUR_A + T_LUZ + 0.35) * FPS): "luz_de_entrada", int((DUR_A + T_ENTRA + 0.2) * FPS): "entrando", int((DUR_A + T_SALE + 2.2) * FPS): "tren_saliendo"}
for i in range(n):
    im = fotograma(i / FPS).convert("RGB").resize((VW * ESC, VH * ESC), Image.LANCZOS)
    p.stdin.write(im.tobytes())
    if i in fotos:
        im.save(ARCHIVO.replace(".mp4", "_%s.png" % fotos[i]))
p.stdin.close(); p.wait()
print("video:", ARCHIVO, "%.1f s" % total, "(escena A %.1f s, escena B %.1f s)" % (DUR_A, DUR_B))
