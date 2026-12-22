"""Monta el tráiler completo con los actos conectados (sin negros entre medias):
prólogo y duelo van seguidos (mismo campo); luego fundidos encadenados, un barrido de decorado y un fundido a blanco.
A cada acto se le recortan su entrada y su salida a negro.

    python3 montar_trailer.py <carpeta imagenes> <salida.mp4>
"""
import sys, subprocess
from pathlib import Path
import imageio_ffmpeg

IMG = Path(sys.argv[1]); SALIDA = Path(sys.argv[2])

# (vídeo, desde, hasta, transición hacia el siguiente, duración de la transición)
# transición None = corte directo (el siguiente empieza donde acaba este)
ACTOS = [
    ('prueba_prologo.mp4', 0.0, 17.6, None, 0),
    ('prueba_marionetas2.mp4', 0.0, 13.5, 'fade', 1.0),        # el caballero tumbado se disuelve en la taberna
    ('prueba_taberna.mp4', 0.5, 10.0, 'fade', 1.0),           # del foco a la luz de la fragua
    ('prueba_forja.mp4', 0.5, 7.6, 'smoothleft', 1.0),        # cambio de decorado: se pone en camino
    ('prueba_camino.mp4', 0.5, 13.5, 'fade', 1.4),            # del atardecer a la tormenta
    ('prueba_torre.mp4', 0.6, 9.5, 'fadewhite', 0.8),         # el relámpago se vuelve la luz dorada
    ('prueba_puertas.mp4', 0.5, 11.8, None, 0),
]

entradas, filtros = [], []
for i, (f, a, b, _, _) in enumerate(ACTOS):
    entradas += ['-i', str(IMG / f)]
    filtros.append(f'[{i}:v]trim=start={a}:end={b},setpts=PTS-STARTPTS,fps=24,settb=AVTB,format=yuv420p[v{i}]')

actual, largo = 'v0', ACTOS[0][2] - ACTOS[0][1]
for i in range(1, len(ACTOS)):
    _, _, _, trans, dur = ACTOS[i - 1]
    f, a, b, _, _ = ACTOS[i]
    sig = f'x{i}'
    if trans is None:
        filtros.append(f'[{actual}][v{i}]concat=n=2:v=1:a=0,settb=AVTB[{sig}]')
        largo += b - a
    else:
        filtros.append(f'[{actual}][v{i}]xfade=transition={trans}:duration={dur}:offset={largo - dur:.3f}[{sig}]')
        largo += b - a - dur
    actual = sig

cmd = [imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', *entradas, '-filter_complex', ';'.join(filtros),
       '-map', f'[{actual}]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '24',
       str(SALIDA)]
subprocess.run(cmd, check=True)
print(f'guardado {SALIDA} ({largo:.1f} s)')
