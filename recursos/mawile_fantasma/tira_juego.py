"""Monta la tira EN EL FORMATO DEL JUEGO (como Graphics/Pokemon/Animados/Front/MAWILE_1.png: cuadros CUADRADOS de 96x96 en fila; 033_PokemonAnimados trocea por la altura) con las poses de la hoja
de Firefly (hoja2/f1..f4_nat.png, ya con su rejilla recuperada y sin tocar sus formas ni ventanas): 16 cuadros de bucle (pose cerrada, media, abierta, media, con mantenidos y un balanceo de 1 px),
alineados por los pies, paleta compartida de pocos colores (el juego usa ~14 por cuadro; aqui 28 en total) y fondo transparente.
  python3 tira_juego.py <carpeta f1..f4_nat.png> <salida> [--lado 96] [--colores 28]
Sale tira_<lado>.png, fijo_<2*lado>.png (cuadro 0 al doble, como Graphics/Pokemon/Front) y frames/."""
import os
import sys

import numpy as np
from PIL import Image

ENT, SAL = sys.argv[1], sys.argv[2]
LADO = int(sys.argv[sys.argv.index("--lado") + 1]) if "--lado" in sys.argv else 96
COLORES = int(sys.argv[sys.argv.index("--colores") + 1]) if "--colores" in sys.argv else 28
os.makedirs(os.path.join(SAL, "frames"), exist_ok=True)
# --poses a.png,b.png,... (de la menos a la mas abierta); sin ella, hoja2/f1..f4
if "--poses" in sys.argv:
    poses = [Image.open(p).convert("RGBA") for p in sys.argv[sys.argv.index("--poses") + 1].split(",")]
else:
    poses = [Image.open(os.path.join(ENT, "f%d_nat.png" % i)).convert("RGBA") for i in range(1, 5)]
# paleta compartida de TODAS las poses (solo cambia el color, no las formas)
todos = np.concatenate([np.array(p)[np.array(p)[..., 3] > 0][:, :3] for p in poses]).astype(np.uint8)
pal = Image.fromarray(todos.reshape(-1, 1, 3), "RGB").quantize(colors=COLORES, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)


def reduce(p):
    a = np.array(p)
    q = np.array(Image.fromarray(a[..., :3], "RGB").quantize(palette=pal, dither=Image.Dither.NONE).convert("RGB"))
    return Image.fromarray(np.dstack([q, np.where(a[..., 3] > 127, 255, 0).astype(np.uint8)]), "RGBA")


poses = [reduce(p) for p in poses]
# alineadas por la dama: abajo a la derecha de la caja comun
CW, CH = max(p.width for p in poses), max(p.height for p in poses)
alin = []
for p in poses:
    L = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    L.alpha_composite(p, (((CW - p.width) // 2) if "--centro" in sys.argv else (CW - p.width), CH - p.height))
    alin.append(L)
# el bucle de 16 cuadros: [pose, balanceo de 1 px]
NP = len(poses)
if NP == 6:       # cerrada, cuarto, media, tres cuartos, abierta, muy abierta: sube, se mantiene abierta y baja
    orden = [0, 0, 1, 2, 3, 4, 5, 5, 5, 4, 3, 2, 1, 0, 0, 0]
elif NP == 4 and "--suave" in sys.argv:   # sin mantenidos largos: sube, tope y baja (la mega, con cuadros con otro movimiento cada uno)
    orden = [0, 0, 1, 1, 2, 2, 3, 3, 3, 2, 2, 1, 1, 0, 0, 0]
else:
    orden = [0] * 6 + [1] * 2 + [2] * 5 + [3] * 2 + [0] * 1
bob = [0, 0, 0, -1, -1, -1, 0, 0, 0, 0, -1, -1, -1, 0, 0, 0]
assert len(orden) == 16 == len(bob)
x0, y0 = (LADO - CW) // 2, LADO - 4 - CH
tira = Image.new("RGBA", (LADO * 16, LADO), (0, 0, 0, 0))
for i, (o, b) in enumerate(zip(orden, bob)):
    c = Image.new("RGBA", (LADO, LADO), (0, 0, 0, 0))
    c.alpha_composite(alin[o], (x0, y0 + b))
    c.save(os.path.join(SAL, "frames", "frame_%d.png" % i))
    tira.alpha_composite(c, (i * LADO, 0))
tira.save(os.path.join(SAL, "tira_%d.png" % LADO))
Image.open(os.path.join(SAL, "frames", "frame_0.png")).resize((LADO * 2, LADO * 2), Image.NEAREST).save(os.path.join(SAL, "fijo_%d.png" % (LADO * 2)))
S = 5
gif = []
for i in range(16):
    f = Image.open(os.path.join(SAL, "frames", "frame_%d.png" % i))
    g = Image.new("RGBA", (LADO * S, LADO * S), (70, 70, 95, 255)); g.alpha_composite(f.resize((LADO * S, LADO * S), Image.NEAREST)); gif.append(g.convert("RGB"))
gif[0].save(os.path.join(SAL, "previa.gif"), save_all=True, append_images=gif[1:], duration=100, loop=0)
print("tira", tira.size, "colores", len(set(map(tuple, np.array(tira)[np.array(tira)[..., 3] > 0][:, :3]))))
