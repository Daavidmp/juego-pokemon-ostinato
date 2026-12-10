# escalera_800x448.png -> Graphics/Tilesets/EscaleraMetro.png (un tile por casilla, 8 por fila) + paso.txt
import sys, glob
from PIL import Image
D = sys.argv[1]
JUEGO = glob.glob('C:/Users/ASUS/Music/Pokemon Ostinato/Pok*mon Ostinato')[0]
img = Image.open(D + '/escalera_800x448.png').convert('RGBA')
W, H = 25, 14
n = W * H
hoja = Image.new('RGBA', (256, (n + 7) // 8 * 32), (0, 0, 0, 0))
for i in range(n):
    x, y = i % W, i // W
    hoja.paste(img.crop((x * 32, y * 32, x * 32 + 32, y * 32 + 32)), ((i % 8) * 32, (i // 8) * 32))
hoja.save(JUEGO + '/Graphics/Tilesets/EscaleraMetro.png')
# '.' se pisa, '#' no
g = [['#'] * W for _ in range(H)]
def pisa(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): g[y][x] = '.'
pisa(16, 0, 19, 5)      # salida a la calle (fila 0) + tramo 2
pisa(3, 6, 19, 8)       # rellano
pisa(3, 9, 6, 13)       # tramo 1 + llegada del tunel
open(D + '/paso.txt', 'w').write('\n'.join(''.join(r) for r in g) + '\n')
print(open(D + '/paso.txt').read())
