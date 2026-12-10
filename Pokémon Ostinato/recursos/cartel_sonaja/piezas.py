from PIL import Image
from collections import deque
import colorsys
f=Image.open('cartel_final.png').convert('RGBA'); W,H=f.size; px=f.load()
# letras: componentes en la zona del titulo que son negro/blanco/amarillo pandereta
X0,Y0,X1,Y1=560,214,1380,480
lab={}; letras=set()
for y in range(Y0,Y1):
    for x in range(X0,X1):
        if px[x,y][3]>0 and (x,y) not in lab:
            q=deque([(x,y)]); lab[(x,y)]=1; pts=[]
            while q:
                cx,cy=q.popleft(); pts.append((cx,cy))
                for dx in (-1,0,1):
                    for dy in (-1,0,1):
                        nx,ny=cx+dx,cy+dy
                        if X0<=nx<X1 and Y0<=ny<Y1 and (nx,ny) not in lab and px[nx,ny][3]>0:
                            lab[(nx,ny)]=1; q.append((nx,ny))
            op=[px[p] for p in pts if px[p][3]>200]
            if len(pts)<40 or not op: continue
            bw=sum(1 for r,g,b,a in op if max(r,g,b)-min(r,g,b)<40)/len(op)
            if bw>0.6: letras.update(pts)
L=Image.new('RGBA',(W,H)); B=f.copy(); pl=L.load(); pb=B.load()
for p in letras: pl[p]=px[p]; pb[p]=(0,0,0,0)
L.save('p_letras.png')
# banderines: cuerda (oscura) y banderas (de color)
C=Image.new('RGBA',(W,H)); F=Image.new('RGBA',(W,H)); pc=C.load(); pf=F.load()
for y in range(H):
    for x in range(W):
        r,g,b,a=pb[x,y]
        if not a: continue
        s=max(r,g,b)-min(r,g,b)
        if s>60 and max(r,g,b)>150: pf[x,y]=(r,g,b,a)
        else: pc[x,y]=(r,g,b,a)
C.save('p_cuerda.png'); F.save('p_banderas.png')
# separar banderas
pf=F.load(); seen=set(); flags=[]
for y in range(H):
    for x in range(W):
        if pf[x,y][3]>0 and (x,y) not in seen:
            q=deque([(x,y)]); seen.add((x,y)); pts=[]
            while q:
                cx,cy=q.popleft(); pts.append((cx,cy))
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
                    nx,ny=cx+dx,cy+dy
                    if 0<=nx<W and 0<=ny<H and (nx,ny) not in seen and pf[nx,ny][3]>0:
                        seen.add((nx,ny)); q.append((nx,ny))
            if len(pts)>200:
                xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; bb=(min(xs),min(ys),max(xs)+1,max(ys)+1)
                im=Image.new('RGBA',(bb[2]-bb[0],bb[3]-bb[1])); pi=im.load()
                for p in pts: pi[p[0]-bb[0],p[1]-bb[1]]=pf[p]
                n=len(flags); im.save('p_flag_%02d.png'%n); flags.append(bb)
open('p_flags.txt','w').write('\n'.join('%d %d %d %d'%b for b in flags))
print(len(letras),len(flags))
