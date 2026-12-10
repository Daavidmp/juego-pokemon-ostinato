import sys, os, numpy as np
from PIL import Image
T=sys.argv[1]; O=f'{T}/mudkip_frames'; os.makedirs(O,exist_ok=True)
def alfa(a):
    blanco=(a.min(2)>232)&((a.max(2)-a.min(2))<20)
    r=np.zeros_like(blanco); r[0,:]=r[-1,:]=True; r[:,0]=r[:,-1]=True; r&=blanco
    while True:
        e=r.copy(); e[1:]|=r[:-1]; e[:-1]|=r[1:]; e[:,1:]|=r[:,:-1]; e[:,:-1]|=r[:,1:]; e&=blanco
        if (e==r).all(): break
        r=e
    al=np.where(r,0,255).astype(np.uint8)
    al[(a.min(2)>246)]=0
    return al
def tramos(v, hueco):
    on=np.where(v>0)[0]; res=[]; ini=on[0]; prev=on[0]
    for x in on[1:]:
        if x-prev>hueco: res.append((ini,prev)); ini=x
        prev=x
    res.append((ini,prev)); return res
def sacar(nombre, filas):
    a=np.asarray(Image.open(f'{T}/mudkip_hoja_{nombre}.png').convert('RGB')).astype(int)
    al=alfa(a); n=0; info=[]
    for y0,y1 in filas:
        banda=al[y0:y1]
        for x0,x1 in tramos((banda>0).sum(0)>1, 18):
            if x1-x0<30: continue
            sub=al[y0:y1,x0:x1+1]; ys=np.where(sub.any(1))[0]
            n+=1
            rgba=np.dstack([a[y0:y1,x0:x1+1],sub]).astype(np.uint8)
            im=Image.fromarray(rgba,'RGBA'); im=im.crop(im.getbbox())
            im.save(f'{O}/{nombre}_{n:02d}.png'); info.append((n,im.size))
    print(nombre, info)
sacar('salto', [(60,390),(395,760)])
sacar('quieto', [(20,385),(390,760)])
