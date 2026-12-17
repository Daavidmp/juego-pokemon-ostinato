"""Pule la imagen del mapa 46 (metro_1280x448.png) y rehace la hoja MetroSonaja.png del tileset 60 (misma rejilla; el paso no cambia).
  - quita el aplique que quedaba medio tapado por la columna de la derecha (x ~972),
  - dibuja el cartel naranja que estaba vacio (CIUDAD SONAJA / flecha / lineas),
  - un afilado suave (la imagen venia reducida con LANCZOS y blanda).
  python3 pulir_metro.py <carpeta del juego> [--probar]      (--probar: solo guarda metro_pulido_1280x448.png)
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
JUEGO = sys.argv[1]
img = Image.open(os.path.join(AQUI, "metro_1280x448_antes.png")).convert("RGB")

# 1. el aplique medio tapado: se tapa con trozo de pared de justo a su derecha (mismas filas de ladrillos)
img.paste(img.crop((1116, 84, 1148, 176)), (971, 84))

# 2. el cartel naranja (marco x 1006-1114, y 104-168): dentro, un cartel de la ciudad en pixel art
d = ImageDraw.Draw(img)
X0, Y0, X1, Y1 = 1013, 112, 1107, 161
d.rectangle([X0, Y0, X1, Y1], fill=(37, 33, 52))
d.rectangle([X0, Y0, X1, Y0 + 2], fill=(236, 120, 40))
LETRAS = {  # 3x5
    "S": ["111", "100", "111", "001", "111"], "O": ["111", "101", "101", "101", "111"], "N": ["1001", "1101", "1011", "1001", "1001"],
    "A": ["111", "101", "111", "101", "101"], "J": ["001", "001", "001", "101", "111"], " ": ["0", "0", "0", "0", "0"],
}


def texto(x, y, s, col, k=2):
    for ch in s:
        for j, fila in enumerate(LETRAS[ch]):
            for i, c in enumerate(fila):
                if c == "1":
                    d.rectangle([x + i * k, y + j * k, x + i * k + k - 1, y + j * k + k - 1], fill=col)
        x += (len(LETRAS[ch][0]) + 1) * k


texto(X0 + 11, Y0 + 9, "SONAJA", (255, 196, 90), 3)
d.line([X0 + 10, Y0 + 28, X1 - 10, Y0 + 28], fill=(120, 190, 190), width=1)
for k in range(5):                                         # un ecualizador: la ciudad de la musica
    h = (8, 15, 11, 18, 9)[k]
    d.rectangle([X0 + 52 + k * 7, Y1 - 5 - h, X0 + 56 + k * 7, Y1 - 5], fill=(214, 70, 170))
d.polygon([(X0 + 10, Y1 - 12), (X0 + 22, Y1 - 12), (X0 + 22, Y1 - 16), (X0 + 32, Y1 - 10), (X0 + 22, Y1 - 4), (X0 + 22, Y1 - 8), (X0 + 10, Y1 - 8)], fill=(120, 190, 190))

# 3. afilado suave
img = img.filter(ImageFilter.UnsharpMask(radius=1.2, percent=70, threshold=2))
img.save(os.path.join(AQUI, "metro_pulido_1280x448.png"))
if "--probar" in sys.argv:
    sys.exit()
img.save(os.path.join(AQUI, "metro_1280x448.png"))
T, W, H = 32, 40, 14
hoja = Image.new("RGBA", (256, (W * H + 7) // 8 * T), (0, 0, 0, 0))
rgba = img.convert("RGBA")
for i in range(W * H):
    x, y = i % W, i // W
    hoja.paste(rgba.crop((x * T, y * T, x * T + T, y * T + T)), ((i % 8) * T, (i // 8) * T))
hoja.save(os.path.join(JUEGO, "Graphics", "Tilesets", "MetroSonaja.png"))
print("MetroSonaja.png", hoja.size)
