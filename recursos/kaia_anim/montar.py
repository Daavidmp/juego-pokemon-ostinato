"""Hojas de Kaia con las animaciones de PixelLab (animate_image, 8 cuadros por direccion; 0 = el quieto de kaia_original).

  python3 montar.py [--escribir]

frames/<andar|correr>_<abajo|izq|der|arriba>/0..8.png  ->
  kaia_andar_8f.png / kaia_correr_8f.png   las 8 de cada fila (material, el juego usa 4)
  Graphics/Characters/kaia.png             andar, 4 por fila: el quieto de siempre y los cuadros 2, 4 y 6
  Graphics/Characters/kaia_correr.png      correr, igual (RunCharset del jugador 2)
"""
import sys
from pathlib import Path
from PIL import Image

AQUI = Path(__file__).resolve().parent
CHARS = AQUI.parent.parent / 'Pokémon Ostinato' / 'Graphics' / 'Characters'
FILAS = ['abajo', 'izq', 'der', 'arriba']          # orden de RPG Maker XP: abajo, izquierda, derecha, arriba
JUEGO = [0, 2, 4, 6]                               # patron 0 = quieto (vuelve a el al pararse)
# el eje Y se rehizo (2.a tanda, con el quieto como ultimo cuadro; la 1.a, en frames/v1_vertical): correr hacia abajo
# deforma la cara en los cuadros del medio, asi que su patron 2 es el 8 (casi el quieto)
CUALES = {('correr', 'abajo'): [0, 2, 8, 6]}


def cuadro(modo, fila, i):
    return Image.open(AQUI / 'frames' / f'{modo}_{fila}' / f'{i}.png').convert('RGBA')


# EJE Y A MANO (2.a correccion de David: «los pies no se le mueven, parece que vaya dando saltitos»): las filas de abajo
# y arriba del juego salen de los pasos de kaia_original (que si alternan los pies) moviendo solo las coletas, en
# bloques de 2 px (el arte es 32x32 al doble). Coletas = x < 20 y x >= 44 por encima de y 40.
# (desplazamiento coleta izquierda, derecha) por columna: 0 quieto, 1 paso, 2 quieto de paso, 3 el otro paso
COLETAS = {'andar': [(0, 0), (2, 0), (0, 0), (0, 2)],
           'correr': [(0, 0), (4, 2), (-2, -2), (2, 4)]}


def coletas(f, dl, dr):
    """f con la coleta izquierda bajada dl px y la derecha dr (negativo = sube)."""
    import numpy as np
    a = np.array(f)
    b = a.copy()
    for x0, x1, d in ((0, 20, dl), (44, 64, dr)):
        if not d:
            continue
        trozo = a[:40, x0:x1].copy()
        b[:40, x0:x1] = 0
        sitio = b[max(d, 0):40 + d, x0:x1]
        fuente = trozo[max(-d, 0):max(-d, 0) + sitio.shape[0]]
        m = fuente[..., 3] > 0
        sitio[m] = fuente[m]
    return Image.fromarray(b)


def vertical(modo, fila):
    o = Image.open(AQUI / 'kaia_original.png').convert('RGBA')
    r = FILAS.index(fila)
    return [coletas(o.crop((c * 64, r * 64, c * 64 + 64, r * 64 + 64)), *COLETAS[modo][c]) for c in range(4)]


def hoja(modo, cuales, juego=False):
    h = Image.new('RGBA', (64 * len(cuales), 256))
    for r, fila in enumerate(FILAS):
        if juego and fila in ('abajo', 'arriba'):
            for c, f in enumerate(vertical(modo, fila)):
                h.alpha_composite(f, (c * 64, r * 64))
            continue
        for c, i in enumerate(CUALES.get((modo, fila), cuales) if juego else cuales):
            h.alpha_composite(cuadro(modo, fila, i), (c * 64, r * 64))
    return h


if __name__ == '__main__':
    for modo in ('andar', 'correr'):
        hoja(modo, range(1, 9)).save(AQUI / f'kaia_{modo}_8f.png')
    andar, correr = hoja('andar', JUEGO, True), hoja('correr', JUEGO, True)
    andar.save(AQUI / 'kaia.png')
    correr.save(AQUI / 'kaia_correr.png')
    if '--escribir' in sys.argv:
        andar.save(CHARS / 'kaia.png')
        correr.save(CHARS / 'kaia_correr.png')
        print('escrito en', CHARS)
