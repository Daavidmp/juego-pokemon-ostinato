"""Video de muestra: Kaia andando y corriendo por Ciudad Sonaja con las hojas nuevas, como en el juego
(camara de 682x384 que la sigue, 4 cuadros por fila, medio paso por cada media casilla). Sin abrir el juego.

  python3 video.py <mapa renderizado (Downloads/ciudad_sonaja_mapa44.png)> <salida.mp4>
"""
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg
from PIL import Image

AQUI = Path(__file__).resolve().parent
FPS, ESC = 30, 2
VW, VH = 682, 384
T_ANDAR, T_CORRER = 0.267, 0.133           # segundos por casilla (como el andar y correr de los Pokemon de GBA)
FILA = {'abajo': 0, 'izq': 1, 'der': 2, 'arriba': 3}
# (accion, direccion, casillas o segundos)
RUTA = [('quieta', 'abajo', 1.2), ('andar', 'der', 34), ('andar', 'arriba', 9), ('quieta', 'arriba', 0.6),
        ('correr', 'abajo', 22), ('correr', 'izq', 24), ('quieta', 'izq', 0.6), ('andar', 'arriba', 4),
        ('quieta', 'abajo', 1.5)]
INICIO = (10, 31)
# python3 video.py <mapa> <salida> vertical: sobre todo arriba y abajo por la calle de x 44 (para mirar el eje Y)
RUTAS = {'vertical': ((44, 12), [('quieta', 'abajo', 1.2), ('andar', 'abajo', 16), ('quieta', 'abajo', 0.8),
                                 ('andar', 'arriba', 12), ('quieta', 'arriba', 0.8), ('correr', 'abajo', 26),
                                 ('quieta', 'abajo', 0.8), ('correr', 'arriba', 22), ('quieta', 'arriba', 0.6),
                                 ('andar', 'abajo', 6), ('quieta', 'abajo', 1.5)]),
         # parada en las tres direcciones con cara, para ver el parpadeo (045_Parpadeo.rb: cada 2-6 s, a veces doble)
         'parpadeo': ((44, 30), [('quieta', 'abajo', 6), ('andar', 'der', 1), ('quieta', 'der', 6), ('andar', 'izq', 2),
                                 ('quieta', 'izq', 6), ('andar', 'abajo', 1), ('quieta', 'abajo', 6)])}
PASO = {'abajo': (0, 1), 'izq': (-1, 0), 'der': (1, 0), 'arriba': (0, -1)}


def cuadros(hoja):
    h = Image.open(AQUI / hoja).convert('RGBA')
    return [[h.crop((c * 64, r * 64, c * 64 + 64, r * 64 + 64)) for c in range(4)] for r in range(4)]


def main(mapa, salida):
    fondo = Image.open(mapa).convert('RGBA')
    hojas = {'andar': cuadros('kaia.png'), 'correr': cuadros('kaia_correr.png')}
    hojas['quieta'] = hojas['andar']
    cerrados = cuadros('kaia_parp2.png')
    import random
    az = random.Random(3)
    proximo, cerrado_hasta, reloj = 2 + az.random() * 4, 0, 0.0
    inicio, ruta = RUTAS.get(sys.argv[3] if len(sys.argv) > 3 else '', (INICIO, RUTA))
    x, y = inicio[0] * 32.0, inicio[1] * 32.0
    ff = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{VW * ESC}x{VH * ESC}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                           '-crf', '16', salida], stdin=subprocess.PIPE)
    andado = 0.0                                   # casillas recorridas: el patron cambia cada media casilla
    for accion, dir_, n in ruta:
        t_casilla = T_CORRER if accion == 'correr' else T_ANDAR
        total = n if accion == 'quieta' else n * t_casilla
        dx, dy = PASO[dir_]
        for f in range(round(total * FPS)):
            if accion != 'quieta':
                x += dx * 32 / (t_casilla * FPS)
                y += dy * 32 / (t_casilla * FPS)
                andado += 1 / (t_casilla * FPS)
                patron = int(andado * 2) % 4
            else:
                patron = 0
            reloj += 1 / FPS
            if accion != 'quieta':
                cerrado_hasta = 0
            elif reloj >= proximo:                 # como 045_Parpadeo.rb
                cerrado_hasta = reloj + 0.12
                proximo = reloj + 0.3 if az.random() < 0.2 else reloj + 2 + az.random() * 4
            cx = min(max(x + 16 - VW / 2, 0), fondo.width - VW)
            cy = min(max(y + 16 - VH / 2, 0), fondo.height - VH)
            vista = fondo.crop((int(cx), int(cy), int(cx) + VW, int(cy) + VH))
            hoja = cerrados if accion == 'quieta' and reloj < cerrado_hasta else hojas[accion]
            vista.alpha_composite(hoja[FILA[dir_]][patron], (int(x + 16 - 32 - cx), int(y + 32 - 64 - cy)))
            ff.stdin.write(vista.convert('RGB').resize((VW * ESC, VH * ESC), Image.NEAREST).tobytes())
        if accion != 'quieta':
            x, y = round(x / 32) * 32.0, round(y / 32) * 32.0
    ff.stdin.close()
    ff.wait()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
