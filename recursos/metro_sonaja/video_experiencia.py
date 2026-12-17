"""[EXPERIENCIA COMPLETA] Video SIN abrir el juego: Kaia baja la escalera nueva del mapa 45, aparece en el metro (mapa 46), espera al tren, entra por la LUZ del borde de arriba del tren (desde su lado del anden) y el tren se va.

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
OSC46 = carga("Graphics/Pictures/Tunel/oscuro_46.png")
LAMP = carga("Graphics/Pictures/Tunel/luz.png")
LAMP_F = carga("Graphics/Pictures/Tunel/luz_fria.png")
LAMP_K = LAMP.resize((192, 192), Image.LANCZOS)
APLIQUES = [(180, 118, "calida"), (527, 118, "parpadea"), (803, 118, "calida")]
KAIA = carga("Graphics/Characters/kaia.png")
KW = KAIA.width // 4
TREN = [carga("Graphics/Pictures/Metro/tren_0.png")]
LUZ = carga("Graphics/Pictures/Metro/tren_luz.png")
MLUZ = carga("Graphics/Pictures/Metro/maquina_luz.png")
ICONO = carga("Graphics/Pictures/Metro/icono_llamar.png")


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

# ---------------- ESCENA B: la experiencia (maquina, pregunta, espera, tren, entrada) ----------------
from PIL import ImageDraw, ImageFont  # noqa: E402

F_JUEGO = 40.0
RETRASO, LLEGADA, PARADO_V, SAL_F = 40, 300, 280, 260        # PARADO_V: en el video el tren espera 7 s (en el juego 15) para que dure menos
X_INI, X_PARADA, X_DER, X_IZQ = 128 - TREN[0].width, 68, 1150, 128
LUZ_DX, LUZ_Y, LUZ_ENTRA, PEGAR, Y_TREN = [86, 283, 460, 657, 831, 1031], 290, 24, 4, 326
escalon46 = lambda x, y: 19 <= x <= 22 and 2 <= y <= 5  # noqa: E731
trB1, tB, xB, yB = ruta(20, 3, [("abajo", 4), ("izq", 4)], escalon46)         # baja la escalera y va a (17, 7), debajo de la maquina de billetes
T_ARR = tB                                                                      # llega frente a la maquina (mira hacia arriba)
T_PREG0 = T_ARR + 0.9                                                           # pulsa la tecla de accion: sale la pregunta
T_SI = T_PREG0 + 2.4                                                            # elige Si: se llama al tren
T_MSG1 = T_SI + 1.5                                                             # se cierra «Esperas al metro...»
T_LLEGA = T_SI + RETRASO / F_JUEGO                                              # el tren empieza a llegar
T_PARADO = T_LLEGA + LLEGADA / F_JUEGO                                          # el tren para y se encienden las luces
trB2, tB2, xB2, yB2 = ruta(xB, yB, [("abajo", 2)], tiempo0=T_LLEGA + 4.0)        # mientras frena baja al borde del anden (17, 9)
trB3, tB3, xB3, yB3 = ruta(xB2, yB2, [("abajo", 1)], tiempo0=T_PARADO + 1.0)    # un paso a la linea amarilla (fila 10), encima de la luz de la puerta
T_ENTRA = tB3 + 0.25
T_DENTRO = T_ENTRA + 0.45
T_SALE = T_PARADO + PARADO_V / F_JUEGO
DUR_B = T_SALE + SAL_F / F_JUEGO * 0.92 + 0.8
FUENTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FUENTE_BANDA = os.path.join(JUEGO, "Fonts", "OstEtiqueta.ttf")
estado_icono = {"op": 0.0}


def tren(t):
    f = t * F_JUEGO
    if t < T_LLEGA:
        return None
    if t < T_PARADO:
        k = (t - T_LLEGA) * F_JUEGO / LLEGADA
        return X_INI + (X_PARADA - X_INI) * (1 - (1 - k) ** 3), "mueve"
    if t < T_SALE:
        return X_PARADA, "parado"
    k = min((t - T_SALE) * F_JUEGO / SAL_F, 1.0)
    return X_PARADA + (X_DER - X_PARADA) * (k ** 3), "mueve"


def kaia_B(t):
    if t < T_ARR:
        return estado(trB1, t, (xB, yB), "abajo") + (1.0,)
    if t < T_LLEGA + 4.0:
        mira = "arriba" if t < T_MSG1 + 0.4 else "abajo"
        return xB, yB, mira, 0, 0, 1.0
    if t < T_PARADO + 1.0:
        return estado(trB2, t, (xB2, yB2), "abajo") + (1.0,)
    if t < T_DENTRO:
        x, y, d, pat, salto = estado(trB3, t, (xB3, yB3), "abajo")
        alfa = 1.0 if t < T_ENTRA else max(0.0, 1 - (t - T_ENTRA) / (T_DENTRO - T_ENTRA))
        return x, y, d, pat, salto, alfa
    return xB3, yB3, "abajo", 0, 0, 0.0


def dialogo(tt):
    """(texto, opciones, seleccion) o None segun el instante."""
    if T_PREG0 <= tt < T_SI:
        sel = 0 if tt < T_PREG0 + 1.5 else 0
        return "Quieres esperar al metro?", ["Si", "No"], sel, (tt >= T_PREG0 + 1.9)     # a los 1,9 s pulsa para elegir Si
    if T_SI <= tt < T_MSG1:
        return "Esperas al metro...", None, 0, False
    return None


def pinta_dialogo(im, d):
    """La banda de los dialogos de los NPC (046_DialogoBanda), dibujada en su espacio de 1920x1080 y reducida: esquina izquierda
    cortada en diagonal, texto Barlow SemiBold a x 560 (sin retrato), opciones a x 1560 con el triangulito, flecha de seguir."""
    texto, ops, sel, pulsado = d
    G = 1920 / VW
    capa = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    dr = ImageDraw.Draw(capa)
    y0, h, pie, incl = 870, 210, 420, 0.458
    dr.polygon([(pie, y0 + h), (pie + h * incl, y0), (1920, y0), (1920, y0 + h)], fill=(0, 0, 0, 199))
    ft = ImageFont.truetype(FUENTE_BANDA, 44)
    for dy, col in ((2, (0, 0, 0, 160)), (0, (255, 255, 255, 255))):
        dr.text((560, 934 + dy), texto, font=ft, fill=col)
    if ops:
        for k, o in enumerate(ops):
            sy = 934 + k * 56
            a = 255 if k == sel else 120
            dr.text((1560, sy), o, font=ft, fill=(255, 255, 255, a))
        cy = 934 + sel * 56 + 14
        for q in range(13):
            dr.line([(1520 + q, cy + q), (1520 + q, cy + 24 - q)], fill=(255, 255, 255, 255))
    else:
        dr.polygon([(1830, 1020), (1856, 1020), (1843, 1038)], fill=(255, 255, 255, 255))
    capa = capa.resize((VW, VH), Image.LANCZOS)
    im.alpha_composite(capa)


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


def suma_luz(im, luz, x, y, fuerza):
    w, h = luz.size
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, im.width), min(y + h, im.height)
    if x1 <= x0 or y1 <= y0:
        return
    src = np.array(luz.crop((x0 - x, y0 - y, x1 - x, y1 - y))).astype(float)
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
        im.alpha_composite(OSC45.crop((cx, cy, cx + VW, cy + VH)))
        return im
    tt = t - DUR_A
    x, y, d, pat, salto, alfa = kaia_B(tt)
    cx, cy = ventana(M46, x, y) if tt < T_DENTRO else ventana(M46, xB3, yB3)
    im = M46.crop((cx, cy, cx + VW, cy + VH))
    f40 = tt * F_JUEGO
    libre = tt < T_SI                                                           # sin tren llamado ni presente
    if libre:                                                                   # pulso de luz en la pantalla de la maquina
        suma_luz(im, MLUZ, 525 - MLUZ.width // 2 - cx, 184 - MLUZ.height // 2 - cy, (150 + 70 * math.sin(f40 / 20.0)) / 255.0)
    dlg = dialogo(tt)
    quiere = libre and dlg is None and abs(x - 16.5) <= 2.5 and 6 <= round(y) <= 9           # el icono de accion
    estado_icono["op"] = min(255.0, max(0.0, estado_icono["op"] + (36 if quiere else -36) * 40 / FPS))
    if estado_icono["op"] > 0:
        pega(im, ICONO, 533 - ICONO.width // 2 - cx, 76 + round(3 * math.sin(f40 / 8.0)) - cy, estado_icono["op"] / 255.0)
    if T_PARADO <= tt < T_SALE:                                                 # las 6 luces de entrada, solo sobre el suelo
        fuerza = min((tt - T_PARADO) * F_JUEGO / LUZ_ENTRA, 1.0) * (200 + 55 * math.sin(f40 / 14.0)) / 255.0
        for dx in LUZ_DX:
            suma_luz(im, LUZ, X_PARADA + dx - LUZ.width // 2 - cx, LUZ_Y - cy, fuerza)
    if alfa > 0:
        pega(im, kaia_cuadro(d, pat), x * 32 + 16 - KW // 2 - cx, y * 32 + 32 - KW + salto - cy, alfa)
    tr = tren(tt)                                                               # el tren va por encima de Kaia
    if tr:
        tx, modo = tr
        izq = int(round(tx)); der = izq + TREN[0].width
        vi, vd = max(izq, X_IZQ), min(der, X_DER)
        if vd > vi:
            vib = 1 if (modo == "mueve" and int(f40 / 5) % 2 == 1) else 0
            pega(im, TREN[0].crop((vi - izq, PEGAR, vd - izq, TREN[0].height)), vi - cx, Y_TREN - cy + vib)
    # la iluminacion del tunel (029_TunelVivo): oscuridad con huecos de luz por ENCIMA de todo, los apliques (el del medio falla de vez en cuando) y la luz de Kaia
    im.alpha_composite(OSC46.crop((cx, cy, cx + VW, cy + VH)))
    for lx, ly, tipo in APLIQUES:
        op = 150 + 14 * math.sin(f40 / 20.0 + lx) + 8 * math.sin(f40 / 7.0 + lx)
        if tipo == "parpadea":
            ciclo = tt % 6.0
            if 5.0 < ciclo < 5.7:
                op = 25 if int(f40 / 3) % 2 == 0 else op * 0.6
            lz = LAMP_F
            op *= 0.9
        else:
            lz = LAMP
        suma_luz(im, lz, lx - lz.width // 2 - cx, ly - lz.height // 2 - cy, op / 255.0)
    if alfa > 0:
        suma_luz(im, LAMP_K, int(x * 32 + 16) - LAMP_K.width // 2 - cx, int(y * 32 + 32 - 20 - 20) - LAMP_K.height // 2 - cy, (62 + 6 * math.sin(f40 / 13.0)) / 255.0)
    if dlg:
        pinta_dialogo(im, dlg)
    return im


total = DUR_A + DUR_B
n = int(total * FPS)
cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (VW * ESC, VH * ESC), "-r", str(FPS), "-i", "-",
       "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium", ARCHIVO]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
fotos = {int((DUR_A + T_ARR - 0.2) * FPS): "1_icono_junto_a_la_maquina", int((DUR_A + T_PREG0 + 1.0) * FPS): "2_pregunta_si_no",
         int((DUR_A + T_SI + 0.8) * FPS): "3_esperas_al_metro", int((DUR_A + T_LLEGA + 3.0) * FPS): "4_el_tren_llega",
         int((DUR_A + T_PARADO + 1.4) * FPS): "5_luces_de_entrada", int((DUR_A + T_ENTRA + 0.2) * FPS): "6_entrando", int((DUR_A + T_SALE + 2.2) * FPS): "7_el_tren_se_va"}
for i in range(n):
    im = fotograma(i / FPS).convert("RGB").resize((VW * ESC, VH * ESC), Image.LANCZOS)
    p.stdin.write(im.tobytes())
    if i in fotos:
        im.save(ARCHIVO.replace(".mp4", "_%s.png" % fotos[i]))
p.stdin.close(); p.wait()
print("video:", ARCHIVO, "%.1f s" % total, "(escena A %.1f s, escena B %.1f s)" % (DUR_A, DUR_B))
