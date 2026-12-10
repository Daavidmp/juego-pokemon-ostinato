# Marshal 4.8 de Ruby, lo justo para PluginScripts.rxdata (y que reescriba identico).
import struct
class Sym(str): pass
class RStr:
    def __init__(s, b, iv=None): s.b = b; s.iv = iv or []
class Raw:   # cualquier otro tipo: se guarda tal cual
    def __init__(s, t, data): s.t = t; s.data = data

class Lector:
    def __init__(s, d): s.d = d; s.p = 2; s.syms = []; s.objs = []
    def byte(s): b = s.d[s.p]; s.p += 1; return b
    def lng(s):
        c = struct.unpack('b', bytes([s.byte()]))[0]
        if c == 0: return 0
        if 5 <= c <= 127: return c - 5
        if -128 <= c <= -5: return c + 5
        if c > 0:
            x = 0
            for i in range(c): x |= s.byte() << (8 * i)
            return x
        x = -1
        for i in range(-c): x &= ~(0xff << (8 * i)); x |= s.byte() << (8 * i)
        return x
    def bytes_(s):
        n = s.lng(); b = s.d[s.p:s.p + n]; s.p += n; return b
    def obj(s):
        t = chr(s.byte())
        if t == '0': return None
        if t == 'T': return True
        if t == 'F': return False
        if t == 'i': return s.lng()
        if t == ':':
            v = Sym(s.bytes_().decode('utf-8', 'surrogateescape')); s.syms.append(v); return v
        if t == ';': return s.syms[s.lng()]
        if t == '"': o = RStr(s.bytes_()); s.objs.append(o); return o
        if t == '@': return s.objs[s.lng()]
        if t == 'I':
            o = s.obj(); n = s.lng()
            iv = [(s.obj(), s.obj()) for _ in range(n)]
            o.iv = iv; return o
        if t == '[':
            o = []; s.objs.append(o); n = s.lng()
            for _ in range(n): o.append(s.obj())
            return o
        if t == '{':
            o = dict_(); s.objs.append(o); n = s.lng()
            for _ in range(n): o.append((s.obj(), s.obj()))
            return o
        raise ValueError('tipo no soportado %r en %d' % (t, s.p))

class dict_(list): pass

class Escritor:
    # guarda los objetos vivos para que id() no se reutilice

    def __init__(s): s.o = bytearray(b'\x04\x08'); s.syms = {}; s.objs = {}
    def lng(s, x):
        if x == 0: s.o.append(0); return
        if 0 < x < 123: s.o.append(x + 5); return
        if -124 < x < 0: s.o += struct.pack('b', x - 5); return
        bs = []
        y = x
        for i in range(4):
            bs.append(y & 0xff); y >>= 8
            if (x >= 0 and y == 0) or (x < 0 and y == -1): break
        s.o += struct.pack('b', len(bs) if x >= 0 else -len(bs)); s.o += bytes(bs)
    def obj(s, v):
        if v is None: s.o += b'0'
        elif v is True: s.o += b'T'
        elif v is False: s.o += b'F'
        elif isinstance(v, Sym):
            if v in s.syms: s.o += b';'; s.lng(s.syms[v])
            else:
                s.syms[v] = len(s.syms); b = v.encode('utf-8', 'surrogateescape')
                s.o += b':'; s.lng(len(b)); s.o += b
        elif isinstance(v, int): s.o += b'i'; s.lng(v)
        elif id(v) in s.objs: s.o += b'@'; s.lng(s.objs[id(v)])
        elif isinstance(v, RStr):
            s.objs[id(v)] = len(s.objs)
            if v.iv: s.o += b'I'
            s.o += b'"'; s.lng(len(v.b)); s.o += v.b
            if v.iv:
                s.lng(len(v.iv))
                for k, x in v.iv: s.obj(k); s.obj(x)
        elif isinstance(v, dict_):
            s.objs[id(v)] = len(s.objs)
            s.o += b'{'; s.lng(len(v))
            for k, x in v: s.obj(k); s.obj(x)
        elif isinstance(v, list):
            s.objs[id(v)] = len(s.objs)
            s.o += b'['; s.lng(len(v))
            for x in v: s.obj(x)
        else: raise ValueError(type(v))

def load(d): return Lector(d).obj()
def dump(v): e = Escritor(); e.vivos = []; e.obj(v); return bytes(e.o)

class RObj:
    """Objeto de Ruby: clase (nombre) y variables de instancia [(":@x", valor)]."""
    def __init__(s, cls, ivars): s.cls = cls; s.ivars = ivars

def _obj_ext(e, v):
    e.objs[id(v)] = len(e.objs)
    e.o += b'o'; e.obj(Sym(v.cls)); e.lng(len(v.ivars))
    for k, x in v.ivars: e.obj(Sym(k)); e.obj(x)

_viejo_obj = Escritor.obj
def _obj(s, v):
    if isinstance(v, RObj):
        if id(v) in s.objs: s.o += b'@'; s.lng(s.objs[id(v)]); return
        return _obj_ext(s, v)
    return _viejo_obj(s, v)
Escritor.obj = _obj
