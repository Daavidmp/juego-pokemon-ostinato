# Saca las piezas del cartel nuevo (guirnalda + letras) para el juego.
# Uso: python piezas_juego.py <carpeta con p_cuerda/p_letras/p_flag_NN/p_flags.txt> <salida>
import sys, os
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
lin = []
for nombre in ("cuerda", "letras"):
    im = Image.open(os.path.join(src, "p_%s.png" % nombre)).convert("RGBA")
    bb = im.getchannel("A").getbbox()
    im.crop(bb).save(os.path.join(out, nombre + ".png"))
    lin.append("%s %d %d" % (nombre, bb[0], bb[1]))
for i, l in enumerate(open(os.path.join(src, "p_flags.txt"))):
    x0, y0, x1, y1 = map(int, l.split())
    im = Image.open(os.path.join(src, "p_flag_%02d.png" % i)).convert("RGBA")
    al = im.getchannel("A").load()
    # punto de cuelgue: el centro del borde de arriba (pegado a la cuerda)
    cx = im.width // 2
    cy = next(y for y in range(im.height) if al[cx, y] > 128)
    im.save(os.path.join(out, "bandera_%02d.png" % i))
    lin.append("bandera_%02d %d %d %d %d" % (i, x0, y0, cx, cy))
open(os.path.join(out, "piezas.txt"), "w").write("\n".join(lin) + "\n")
print("\n".join(lin))
