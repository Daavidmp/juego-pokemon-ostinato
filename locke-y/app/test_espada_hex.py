"""PokéHex de Sword contra una partida inventada (no hay juego): python app/test_espada_hex.py"""
import struct
import tempfile
from pathlib import Path

import comun
import espada
import espada_hex as h

tmp = Path(tempfile.mkdtemp())
comun.DATOS = tmp
d = bytearray(espada.TAM_PK8)
struct.pack_into('<I', d, 0, 0x12345678)                    # clave de cifrado
struct.pack_into('<H', d, 8, 810)                           # Grookey
struct.pack_into('<HH', d, 0x0C, 111, 222)
d[0x148] = 5
struct.pack_into('<6H', d, 0x14A, 20, 12, 10, 12, 9, 9)
struct.pack_into('<H', d, 0x8A, 20)
bloque = h.cifrar(d) + bytes(5 * espada.TAM_PK8) + bytes([1])


def partida():
    cab = struct.pack('<I', espada.KPARTY)
    x = espada._xorshift(espada.KPARTY)
    tipo = bytes([4 ^ next(x)])
    largo = bytes(a ^ next(x) for a in len(bloque).to_bytes(4, 'little'))
    datos = bytes(a ^ next(x) for a in bloque)
    return espada.cerrar((bytearray(cab + tipo + largo + datos + bytes(0x100000)), {}))


for n in '01':
    (tmp / 'save' / n).mkdir(parents=True)
    (tmp / 'save' / n / 'main').write_bytes(partida())
f = tmp / 'save' / '0' / 'main'
assert h.equipo(f)[0]['especie'] == 810 and h.cifrar(h.descifrar(bloque[:espada.TAM_PK8])) == bloque[:espada.TAM_PK8]
especies = {(p['especie'], p['forma']): p for p in h._json('pokemon')}
pp = {m['id']: m['pp'] for m in h._json('movimientos')}
h.guardar(f, 0, {'nivel': 27, 'shiny': True, 'mote': 'Mono', 'movimientos': [1, 0, 0, 0], 'ivs': [31] * 6}, especies, pp)
for n in '01':
    p = h.equipo(tmp / 'save' / n / 'main')[0]
    assert (p['nivel'], p['shiny'], p['mote'], p['movimientos'][0], p['ivs']) == (27, True, 'Mono', 1, [31] * 6), p
    assert p['stats'][0] == (2 * 50 + 31) * 27 // 100 + 27 + 10 and p['ps'] == p['stats'][0], p
    assert espada.equipo_de_partida((tmp / 'save' / n / 'main').read_bytes())[0]['nivel'] == 27
assert h.experiencia('Medio-lento', 100) == 1059860 and h.experiencia('Errático', 100) == 600000
assert h.experiencia('Fluctuante', 100) == 1640000
for mala in ({'nivel': 101}, {'evs': [252, 252, 252, 0, 0, 0]}):
    try:
        h.guardar(f, 0, mala, especies, pp)
        raise SystemExit(f'aceptó {mala}')
    except RuntimeError:
        pass
h._comprobar('Admin123!')
h.cambiar_clave('Admin123!', 'otra1')
h._comprobar('otra1')
try:
    h._comprobar('Admin123!')
    raise SystemExit('la inicial sigue valiendo')
except RuntimeError:
    pass
print('PokéHex de Sword: bien')
