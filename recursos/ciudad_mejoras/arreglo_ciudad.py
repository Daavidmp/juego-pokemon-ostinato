"""Ciudad Gimnasio (mapa 19, 111x63): vuelve el metro de antes y se cierra el muro donde estaba la verja.
   python3 arreglo_ciudad.py <carpeta del juego> <carpeta con los ficheros viejos (Data + Graphics/Tilesets)> <salida previa.png> [--escribir]
Sin --escribir solo deja la vista previa. Con --escribir guarda Map019.rxdata, Tilesets.rxdata y
Ciudad_Gimnasio_grande.png (RPG Maker tiene que estar cerrado; copia de lo anterior en recursos/ciudad_mejoras/copias).

METRO: el de antes eran 6x8 casillas en la capa 1 del mapa viejo (74x42, x 26-31, y 29-36). El mapa nuevo es el viejo
x1,5, asi que va en px (1248, 1392) ampliado x1,5 (LANCZOS, alfa nitido). Se borra el metro nuevo de las capas 1 y 2
(rectangulo, sin tocar el banco de la izquierda ni la senal de la derecha) y las casillas que cambian pasan a tiles
nuevos al final del tileset. Paso y prioridad de cada casilla nueva: los de la casilla del mapa viejo que tenia debajo
(cupula por encima de Kaia, cuerpo bloqueado, escaleras libres; los eventos de llegada de la fila 51 caen en la escalera).
El suelo de la capa 0 bajo el metro pasa al adoquin normal (590) para que lo que bloquea sea solo el metro.
MURO: la verja (x 54-58, y 17-21) y los restos de x 51 se tapan copiando la columna sana x 52 (mismas filas, las tres
capas): mismos tiles, mismo paso y prioridad.
"""
import os
import shutil
import sys
import time

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image  # noqa: E402

JUEGO, VIEJO, PREVIA = sys.argv[1], sys.argv[2], sys.argv[3]
ESCRIBIR = "--escribir" in sys.argv
T = 32
DATA = os.path.join(JUEGO, "Data")
TS_PNG = os.path.join(JUEGO, "Graphics", "Tilesets", "Ciudad_Gimnasio_grande.png")

mapa = marshal.load_file(os.path.join(DATA, "Map019.rxdata"))
tilesets = marshal.load_file(os.path.join(DATA, "Tilesets.rxdata"))
ts = tilesets[50]
D, P, Q, TT = mapa["data"], ts["passages"], ts["priorities"], ts["terrain_tags"]
hoja = Image.open(TS_PNG).convert("RGBA")

viejo = marshal.load_file(os.path.join(VIEJO, "Data", "Map019.rxdata"))
vts = marshal.load_file(os.path.join(VIEJO, "Data", "Tilesets.rxdata"))[50]
vhoja = Image.open(os.path.join(VIEJO, "Graphics", "Tilesets", "Ciudad_Gimnasio.png")).convert("RGBA")
VD, VP, VQ = viejo["data"], vts["passages"], vts["priorities"]


def tile_de(img, tid):
    i = tid - 384
    return img.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T))


def pon(x, y, z, v):
    D.values[x + y * D.xsize + z * D.xsize * D.ysize] = v


# ---------------- 1. muro ----------------
for y in range(17, 22):
    for x in [51] + list(range(54, 59)):
        for z in range(3):
            pon(x, y, z, D[52, y, z])

# ---------------- 2. metro ----------------
RX0, RX1, RY0, RY1 = 37, 51, 43, 57                      # casillas de la zona que se rehace
def capa_img(z):
    im = Image.new("RGBA", ((RX1 - RX0) * T, (RY1 - RY0) * T))
    for y in range(RY0, RY1):
        for x in range(RX0, RX1):
            tid = D[x, y, z]
            if tid >= 384:
                im.alpha_composite(tile_de(hoja, tid), ((x - RX0) * T, (y - RY0) * T))
    return im


capas = {z: capa_img(z) for z in (1, 2)}
originales = {z: capas[z].copy() for z in (1, 2)}
# metro nuevo fuera (rectangulo en px del mapa), sin el banco de la izquierda
MX0, MX1, MY0, MY1 = 1266, 1548, 1470, 1774
BANCO = (1225, 1578, 1278, 1704)
for z in (1, 2):
    px = capas[z].load()
    for Y in range(MY0, MY1):
        fin = 1572 if Y >= 1705 else MX1                 # abajo, el lateral del metro nuevo llega a la x 48 (la senal empieza mas a la derecha)
        for X in range(MX0, fin):
            if BANCO[0] <= X < BANCO[2] and BANCO[1] <= Y < BANCO[3]:
                continue
            px[X - RX0 * T, Y - RY0 * T] = (0, 0, 0, 0)
# metro viejo: 6x8 tiles de la capa 1 vieja, ampliado x1,5
VX0, VY0, VW, VH = 26, 29, 6, 8
mv = Image.new("RGBA", (VW * T, VH * T))
for y in range(VH):
    for x in range(VW):
        tid = VD[VX0 + x, VY0 + y, 1]
        if tid >= 384:
            mv.alpha_composite(tile_de(vhoja, tid), (x * T, y * T))
mv = mv.resize((int(mv.width * 1.5), int(mv.height * 1.5)), Image.LANCZOS)
mv.putalpha(mv.getchannel("A").point(lambda a: 255 if a > 110 else 0))
capas[1].alpha_composite(mv, (VX0 * 48 - RX0 * T, VY0 * 48 - RY0 * T))

# ---------------- 3. trocear lo que cambia ----------------
nuevos = []                                             # imagenes de los tiles nuevos
indice_nuevo = {}
siguiente = ((hoja.height // T) * 8)                    # primer hueco tras la ultima fila entera
paso_nuevo, prio_nuevo = {}, {}


def huella(im):
    return im.tobytes()


def en_huella_metro(x, y):
    """la casilla nueva (x, y) cae sobre el metro viejo? devuelve su tile viejo de la capa 1"""
    ox, oy = int((x + 0.5) / 1.5), int((y + 0.5) / 1.5)
    if VX0 <= ox < VX0 + VW and VY0 <= oy < VY0 + VH:
        return VD[ox, oy, 1]
    return 0


cambios = 0
for z in (1, 2):
    for y in range(RY0, RY1):
        for x in range(RX0, RX1):
            caja = ((x - RX0) * T, (y - RY0) * T, (x - RX0) * T + T, (y - RY0) * T + T)
            nuevo, antes = capas[z].crop(caja), originales[z].crop(caja)
            if huella(nuevo) == huella(antes):
                continue
            cambios += 1
            if nuevo.getchannel("A").getextrema()[1] == 0:
                pon(x, y, z, 0)
                continue
            h = huella(nuevo)
            if h not in indice_nuevo:
                indice_nuevo[h] = 384 + siguiente + len(nuevos)
                nuevos.append(nuevo)
            tid = indice_nuevo[h]
            viejo_tid = en_huella_metro(x, y) if z == 1 else 0
            tid_antes = D[x, y, z]
            if viejo_tid:
                pas, pri = VP[viejo_tid], VQ[viejo_tid]
                mezcla = BANCO[0] // T <= x < -(-BANCO[2] // T) and BANCO[1] // T <= y < -(-BANCO[3] // T)
                if mezcla and tid_antes >= 384:          # casilla con banco y metro: bloquea si bloquea cualquiera
                    pas |= P[tid_antes]
            else:
                pas = P[tid_antes] if tid_antes else 0
                pri = Q[tid_antes] if tid_antes else 0
            paso_nuevo[tid], prio_nuevo[tid] = pas, pri
            pon(x, y, z, tid)

# restos del lateral del metro nuevo pintados en el suelo (x 48, y 54-55): adoquin normal
for y in (54, 55):
    pon(48, y, 0, 590)
# suelo bajo el metro: adoquin normal (590), lo que bloquea es el metro de la capa 1
for y in range(44, 56):
    for x in range(39, 48):
        if en_huella_metro(x, y) and D[x, y, 0] == 915:
            pon(x, y, 0, 590)

print('paso del adoquin 590:', P[590], ' del 915:', P[915], ' prioridad 915:', Q[915])
print(f"casillas cambiadas: {cambios}, tiles nuevos: {len(nuevos)} (ids {384 + siguiente}..{384 + siguiente + len(nuevos) - 1})")

# ---------------- 4. tileset y tablas ----------------
filas = (len(nuevos) + 7) // 8
hoja2 = Image.new("RGBA", (hoja.width, (siguiente // 8 + filas) * T))
hoja2.paste(hoja, (0, 0))
for k, im in enumerate(nuevos):
    i = siguiente + k
    hoja2.paste(im, ((i % 8) * T, (i // 8) * T))
assert hoja2.height <= 32768, "el tileset pasa de 32768 px"
total = 384 + siguiente + len(nuevos)
for tabla in (P, Q, TT):
    falta = total - tabla.xsize
    if falta > 0:
        tabla.values.extend([0] * falta)
        tabla.xsize = total
for tid in paso_nuevo:
    P.values[tid], Q.values[tid] = paso_nuevo[tid], prio_nuevo[tid]
# x 40 (filas 51-54) queda a medias entre el pilar izquierdo y la escalera al ampliar x1,5: bloqueada, como la x 46
for y in range(51, 55):
    if D[40, y, 1] >= 384:
        P.values[D[40, y, 1]] = 15

# ---------------- 5. vista previa ----------------
def render():
    img = Image.new("RGBA", (D.xsize * T, D.ysize * T), (0, 0, 0, 255))
    for z in range(3):
        for y in range(D.ysize):
            for x in range(D.xsize):
                tid = D[x, y, z]
                if tid >= 384:
                    img.alpha_composite(tile_de(hoja2, tid), (x * T, y * T))
    return img


render().convert("RGB").save(PREVIA)
print("previa:", PREVIA)

if ESCRIBIR:
    copia = os.path.join(JUEGO, "..", "recursos", "ciudad_mejoras", "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    for f in (os.path.join(DATA, "Map019.rxdata"), os.path.join(DATA, "Tilesets.rxdata"), TS_PNG):
        shutil.copy2(f, copia)
    marshal.dump_file(os.path.join(DATA, "Map019.rxdata"), mapa)
    marshal.dump_file(os.path.join(DATA, "Tilesets.rxdata"), tilesets)
    hoja2.save(TS_PNG)
    print("escrito; copia de lo anterior en", os.path.normpath(copia))
