# Lector de Marshal de Ruby para MIRAR .rxdata (solo lectura): objetos, tablas, etc.
import struct
class Obj:
    def __init__(s, cls): s.cls = cls; s.iv = {}
    def __getitem__(s, k): return s.iv.get('@' + k)
    def __repr__(s): return '<%s %s>' % (s.cls, list(s.iv)[:6])
class User:
    def __init__(s, cls, b): s.cls = cls; s.b = b
class L:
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
    def raw(s):
        n = s.lng(); b = s.d[s.p:s.p + n]; s.p += n; return b
    def sym(s):
        v = s.obj(); return v
    def obj(s):
        t = chr(s.byte())
        if t == '0': return None
        if t == 'T': return True
        if t == 'F': return False
        if t == 'i': return s.lng()
        if t == ':': v = s.raw().decode('utf-8', 'replace'); s.syms.append(v); return v
        if t == ';': return s.syms[s.lng()]
        if t == '@': return s.objs[s.lng()]
        if t == '"':
            v = s.raw(); s.objs.append(v); return v
        if t == 'I':
            o = s.obj(); n = s.lng()
            for _ in range(n): s.obj(); s.obj()
            if isinstance(o, bytes):
                try: return o.decode('utf-8')
                except: return o
            return o
        if t == '[':
            o = []; s.objs.append(o)
            for _ in range(s.lng()): o.append(s.obj())
            return o
        if t in '{}':
            o = {}; s.objs.append(o)
            for _ in range(s.lng()):
                k = s.obj(); o[k if not isinstance(k, (list, dict)) else id(k)] = s.obj()
            if t == '}': o['__default'] = s.obj()
            return o
        if t == 'f':
            v = s.raw(); s.objs.append(v); return float(v) if v not in (b'inf', b'-inf', b'nan') else v
        if t == 'l':
            sg = chr(s.byte()); n = s.lng(); b = s.d[s.p:s.p + 2 * n]; s.p += 2 * n
            v = int.from_bytes(b, 'little'); v = -v if sg == '-' else v; s.objs.append(v); return v
        if t == 'o':
            cls = s.obj(); o = Obj(cls); s.objs.append(o)
            for _ in range(s.lng()):
                k = s.obj(); o.iv[k] = s.obj()
            return o
        if t == 'u':
            cls = s.obj(); b = s.raw(); o = User(cls, b); s.objs.append(o); return o
        if t == 'S':
            cls = s.obj(); o = Obj(cls); s.objs.append(o)
            for _ in range(s.lng()):
                k = s.obj(); o.iv['@' + k] = s.obj()
            return o
        if t == 'e': s.obj(); return s.obj()
        if t in 'cm': v = s.raw(); s.objs.append(v); return v
        if t == '/': v = s.raw(); s.byte(); s.objs.append(v); return v
        raise ValueError('tipo %r en %d' % (t, s.p))
def load(path): return L(open(path, 'rb').read()).obj()
