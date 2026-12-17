"""Une los 4 cuadros ya muestreados de la hoja de Firefly (hoja2/f1..f4_nat.png, cada uno con su rejilla) en una tira de 4 cuadros alineados por la dama (esquina de abajo a la derecha: el bajo del
vestido y la punta del brazo no cambian entre poses), con una paleta compartida.   python3 unir_hoja2.py <carpeta con f1..f4_nat.png> <salida>"""
import os
import sys

import numpy as np
from PIL import Image

ENT, SAL = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(SAL, "frames"), exist_ok=True)
fs = [Image.open(os.path.join(ENT, "f%d_nat.png" % i)).convert("RGBA") for i in range(1, 5)]
CW, CH = max(f.width for f in fs) + 4, max(f.height for f in fs) + 4
lienzos = []
for f in fs:
    L = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    L.alpha_composite(f, (CW - 2 - f.width, CH - 2 - f.height))     # pegados abajo a la derecha
    lienzos.append(L)
FIEL = "--fiel" in sys.argv
# paleta compartida (22 colores) a partir de todos los pixeles opacos (con --fiel no se toca ningun color)
if not FIEL:
    todos = np.concatenate([np.array(L)[np.array(L)[..., 3] > 0][:, :3] for L in lienzos]).astype(np.uint8)
    pal = Image.fromarray(todos.reshape(-1, 1, 3), "RGB").quantize(colors=22, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
fin = []
for L in lienzos:
    if FIEL:
        fin.append(L)
        continue
    a = np.array(L); q = np.array(Image.fromarray(a[..., :3], "RGB").quantize(palette=pal, dither=Image.Dither.NONE).convert("RGB"))
    fin.append(Image.fromarray(np.dstack([q, a[..., 3]]), "RGBA"))
for i, f in enumerate(fin):
    f.save(os.path.join(SAL, "frames", "frame_%d.png" % i))
tira = Image.new("RGBA", (CW * 4, CH), (0, 0, 0, 0))
for i, f in enumerate(fin):
    tira.alpha_composite(f, (i * CW, 0))
tira.save(os.path.join(SAL, "tira.png"))
S = 6
gif = []
for f in fin:
    g = Image.new("RGBA", (CW * S + 40, CH * S + 40), (70, 70, 95, 255)); g.alpha_composite(f.resize((CW * S, CH * S), Image.NEAREST), (20, 20)); gif.append(g.convert("RGB"))
gif[0].save(os.path.join(SAL, "previa.gif"), save_all=True, append_images=gif[1:], duration=150, loop=0)
print("listo", SAL, CW, "x", CH)
