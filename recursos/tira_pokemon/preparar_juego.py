import sys, os, math, numpy as np
from PIL import Image
T, G = sys.argv[1], sys.argv[2]          # taller, Graphics/Titles
FR=f'{T}/mudkip_frames'; os.makedirs(f'{G}/EscMud',exist_ok=True)
SX, SY = 1920/1376, 1080/768
AGUA_COL=np.array([255,236,178])          # brillo del agua del rio al atardecer
def limpiar(im,agua=0.0):
    a=np.asarray(im).astype(int); al=a[...,3].copy()
    # 1) halo claro del fondo blanco pegado al borde: fuera (3 pasadas)
    for _ in range(3):
        t=al==0; v=t.copy(); v[1:]|=t[:-1]; v[:-1]|=t[1:]; v[:,1:]|=t[:,:-1]; v[:,:-1]|=t[:,1:]
        claro=(a[...,:3].min(2)>200)&((a[...,:3].max(2)-a[...,:3].min(2))<45)
        al[v&claro&(al>0)]=0
    # 2) lo que no es el cuerpo (ondas, gotas, salpicadura): al color del agua
    m=al>0; lab=np.zeros(m.shape,int); n=0; tam={}
    for y in range(m.shape[0]):
        for x in range(m.shape[1]):
            if m[y,x] and not lab[y,x]:
                n+=1; pila=[(y,x)]; lab[y,x]=n; k=0
                while pila:
                    v_,u=pila.pop(); k+=1
                    for dv,du in ((1,0),(-1,0),(0,1),(0,-1)):
                        vv,uu=v_+dv,u+du
                        if 0<=vv<m.shape[0] and 0<=uu<m.shape[1] and m[vv,uu] and not lab[vv,uu]:
                            lab[vv,uu]=n; pila.append((vv,uu))
                tam[n]=k
    cuerpo=lab==max(tam,key=tam.get)
    rgb=a[...,:3].astype(float)
    palido=(rgb.min(2)>120)&(rgb[...,2]>rgb[...,0]+15)
    # (2026-12-10) antes tambien se teñia lo palido del 20 % de abajo del cuerpo, y eso se
    # comia la barriga clara y la punta de la cola de Mudkip (salian beige). Solo en el agua.
    fx=(~cuerpo)&m
    if agua>0: fx|=cuerpo&palido&(np.arange(m.shape[0])[:,None]>m.shape[0]*0.80)
    if agua>0:   # en el agua: lo azul de abajo son las ondas, no Mudkip
        abajo=np.arange(m.shape[0])[:,None]>m.shape[0]*agua
        azul=(rgb[...,2]>rgb[...,0]+30)|(rgb.min(2)>150)
        fx|=m&abajo&azul
    luz=rgb.mean(2,keepdims=True)/255.0
    rgb[fx]=(AGUA_COL*np.clip(luz[fx]*1.05,0.6,1.0))
    al=np.where(fx,(al*0.75).astype(int),al)
    # 3) borde suave: el pixel del contorno, medio transparente
    t=al==0; v=t.copy(); v[1:]|=t[:-1]; v[:-1]|=t[1:]; v[:,1:]|=t[:,:-1]; v[:,:-1]|=t[:,1:]
    al=np.where(v&(al>0),(al*0.55).astype(int),al)
    return Image.fromarray(np.dstack([rgb.clip(0,255),al]).astype(np.uint8),'RGBA')
def mayor(im):
    a=np.asarray(im)[...,3]>40; ys,xs=np.where(a)
    # centro y pie del cuerpo: la columna con mas pixeles opacos manda poco; vale la caja de lo opaco central
    lab=np.zeros(a.shape,int); n=0; best=(0,None)
    for y in range(a.shape[0]):
        for x in range(a.shape[1]):
            if a[y,x] and not lab[y,x]:
                n+=1; pila=[(y,x)]; lab[y,x]=n; pts=[]
                while pila:
                    v,u=pila.pop(); pts.append((v,u))
                    for dv,du in ((1,0),(-1,0),(0,1),(0,-1)):
                        vv,uu=v+dv,u+du
                        if 0<=vv<a.shape[0] and 0<=uu<a.shape[1] and a[vv,uu] and not lab[vv,uu]:
                            lab[vv,uu]=n; pila.append((vv,uu))
                if len(pts)>best[0]: best=(len(pts),pts)
    p=np.array(best[1]); return (p[:,1].min()+p[:,1].max())/2, p[:,0].max()
ALTO=174.0
e_s=ALTO/Image.open(f'{FR}/salto_09.png').height*SY
e_q=ALTO/Image.open(f'{FR}/quieto_01.png').height*SY
sprites={}
def hacer(nombre,src,esc,espejo=False):
    agua={'s01':0.80,'s02':0.84,'s03':0.80}.get(nombre[:3],0.0)
    im=Image.open(src)
    if espejo: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    im=im.resize((round(im.width*esc),round(im.height*esc)),Image.LANCZOS)
    im=limpiar(im,agua); im.save(f'{G}/EscMud/{nombre}.png'); sprites[nombre]=(im,)+mayor(im)
for i in range(1,10): hacer(f's{i:02d}',f'{FR}/salto_{i:02d}.png',e_s)
for i in range(1,10): hacer(f's{i:02d}i',f'{FR}/salto_{i:02d}.png',e_s,True)
for i in range(1,9): hacer(f'q{i:02d}',f'{FR}/quieto_{i:02d}.png',e_q,False)
# --- la ruta, igual que la muestra 5 (30 fps), en medidas de 1920 ---
FPS=40; AGUA=(960,600); PIE=(704,598); fot=[]
# nada en el agua que se ve: a la derecha de la piedra, por encima de la banda
def mantener(n,x,y,seg):
    for _ in range(max(1,round(seg*FPS))): fot.append((n,x,y))
mantener(None,0,0,0.6); mantener('s01',*AGUA,0.12)
RX,RY=150,14; CX,CY=AGUA[0]+RX,AGUA[1]; n=round(5.0*FPS)
for f in range(n):
    th=math.pi+2*math.pi*2*f/n
    x=CX+RX*math.cos(th); y=CY+RY*math.sin(th)
    izq=math.sin(th)>0; cab=(f//9)%2==0
    fot.append((('s02' if cab else 's01')+('i' if izq else ''),x,y))
mantener('s02i',*AGUA,0.08); mantener('s03i',*AGUA,0.06)
def arco(k): return AGUA[0]+(PIE[0]-AGUA[0])*k, AGUA[1]+(PIE[1]-AGUA[1])*k-120*math.sin(k*math.pi)
for f in range(5):
    k=(f+1)/5; fot.append((['s04i','s05i','s06i','s07i'][min(int(k*4),3)],*arco(0.05+0.95*k)))
mantener('s08i',*PIE,0.06); aterriza=len(fot); mantener('s09i',*PIE,0.17)
bucle=len(fot)
for q in [0,1,2,1]*4+[0,3,4,5,6,7]+[0,1,2,1]*2: mantener(f'q{q+1:02d}',*PIE,0.12)
with open(f'{G}/EscMud/ruta.txt','w') as o:
    o.write(f'ATERRIZA {aterriza}\nBUCLE {bucle}\n')
    for nom,x,y in fot:
        if nom is None: o.write('- 0 0\n'); continue
        im,cx,py=sprites[nom]
        o.write(f'{nom} {round(x*SX-cx)} {round(y*SY-py)}\n')
print('frames',len(fot),'aterriza',aterriza,'bucle',bucle)
# --- el rio y la tira ---
Image.open(f'{T}/rio_vacio.png').convert('RGB').resize((1920,1080),Image.LANCZOS).save(f'{G}/EscRio.png')
tira=Image.open(f'{T}/tira_compuesta.png').convert('RGB')
tira=tira.resize((round(tira.width*1080/768),1080),Image.LANCZOS); W=tira.width
TROZO=2048; k=0
for x in range(0,W,TROZO):
    tira.crop((x,0,min(W,x+TROZO),1080)).save(f'{G}/EscTira{k}.png'); k+=1
open(f'{G}/EscTira.txt','w').write(f'{W} {TROZO} {k}\n'); print('tira',W,k)
