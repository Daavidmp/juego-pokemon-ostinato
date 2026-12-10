import sys, numpy as np
from PIL import Image
d=sys.argv[1]
for n in ('12','23','34','45','56'):
    im=Image.open(f'{d}/frente_{n}_orig.png').convert('RGB'); a=np.asarray(im).astype(int)
    blanco=(a.min(2)>226)&((a.max(2)-a.min(2))<24)
    r=np.zeros_like(blanco); r[0,:]=r[-1,:]=True; r[:,0]=r[:,-1]=True; r&=blanco
    while True:
        e=r.copy(); e[1:]|=r[:-1]; e[:-1]|=r[1:]; e[:,1:]|=r[:,:-1]; e[:,:-1]|=r[:,1:]; e&=blanco
        if (e==r).all(): break
        r=e
    alfa=np.where(r,0,255).astype(np.uint8)
    # blanco encerrado entre hojas y briznas (no toca el borde): fuera tambien
    alfa[(a.min(2)>212)&((a.max(2)-a.min(2))<32)]=0
    # halo claro pegado a lo transparente: dos pasadas
    claro=(a.min(2)>165)&((a.max(2)-a.min(2))<50)
    for _ in range(3):
        t=alfa==0; v=t.copy(); v[1:]|=t[:-1]; v[:-1]|=t[1:]; v[:,1:]|=t[:,:-1]; v[:,:-1]|=t[:,1:]
        alfa[v&claro]=0
    if n=='56': alfa[620:,905:]=0
    # borde suave de 1 px para que no quede halo blanco
    o=Image.fromarray(np.dstack([a.astype(np.uint8),alfa]),'RGBA'); o=o.crop(o.getbbox())
    o.save(f'{d}/frente_{n}.png'); print(n,o.size, (alfa>0).mean().round(3))
