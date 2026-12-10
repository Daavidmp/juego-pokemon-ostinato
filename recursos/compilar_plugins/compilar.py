# Compila Plugins/Ostinato/*.rb en Data/PluginScripts.rxdata SIN abrir el juego.
# Uso: python compilar.py  (hace copia del rxdata en %LOCALAPPDATA%\rmxp_motor\copias)
import os, sys, zlib, shutil, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rmarshal import load, dump, RStr
JUEGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Pokémon Ostinato')
ruta = os.path.join(JUEGO, 'Data', 'PluginScripts.rxdata')
d = open(ruta, 'rb').read()
datos = load(d)
assert dump(datos) == d, 'el lector no reescribe identico: no toco nada'
if '--probar' in sys.argv: print('lectura/escritura identica, plugins:', [p[0].b.decode() for p in datos]); sys.exit()
pl = [p for p in datos if p[0].b == b'Pokemon Ostinato'][0]
base = os.path.join(JUEGO, 'Plugins', 'Ostinato')
viejos = {e[0].b.decode('utf-8'): e for e in pl[2]}
plantilla = pl[2][0]
nuevos = []
for f in sorted(os.listdir(base)):
    if not f.endswith('.rb'): continue
    code = open(os.path.join(base, f), 'rb').read().replace(b'\r\n', b'\n')
    if f in viejos:
        e = viejos[f]
        if zlib.decompress(e[1].b) != code:
            print('cambia:', f); e[1] = RStr(zlib.compress(code), e[1].iv)
        nuevos.append(e)
    else:
        print('nuevo:', f)
        nuevos.append([RStr(f.encode('utf-8'), plantilla[0].iv), RStr(zlib.compress(code), plantilla[1].iv)])
for f in viejos:
    if f not in [n[0].b.decode('utf-8') for n in nuevos]: print('quitado:', f)
pl[2] = nuevos
blob = dump(datos); assert dump(load(blob)) == blob
copia = os.path.join(os.environ['LOCALAPPDATA'], 'rmxp_motor', 'copias', 'PluginScripts_%s.rxdata' % time.strftime('%Y%m%d_%H%M%S'))
shutil.copy2(ruta, copia)
open(ruta, 'wb').write(blob)
print('ok', len(nuevos), 'ficheros; copia en', copia)
