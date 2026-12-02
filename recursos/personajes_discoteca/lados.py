"""Filas de lado de una hoja ya montada: la de la izquierda con los cuadros que se digan (con espejo si miran al revés)
y la de la derecha, la de la izquierda en espejo (Firefly mezcla las dos).

  python3 lados.py <hoja.png> <salida.png> "r,c[,e] r,c[,e] r,c[,e] r,c[,e]"
Cada cuadro de la fila izquierda: fila r y columna c de la hoja (desde 0); con ,e se pone en espejo.
"""
import sys

from PIL import Image, ImageOps

hoja = Image.open(sys.argv[1]).convert("RGBA")
celda = lambda r, c: hoja.crop((c * 64, r * 64, c * 64 + 64, r * 64 + 64))
izq = []
for s in sys.argv[3].split():
    p = s.split(",")
    im = celda(int(p[0]), int(p[1]))
    izq.append(ImageOps.mirror(im) if len(p) > 2 else im)
out = hoja.copy()
for c, im in enumerate(izq):
    out.paste(im, (c * 64, 64))
    out.paste(ImageOps.mirror(im), (c * 64, 128))
out.save(sys.argv[2])
