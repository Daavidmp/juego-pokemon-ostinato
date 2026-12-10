import sys, json, numpy as np
from PIL import Image
d=sys.argv[1]
# por junta: ancho del fundido, escala del frente, cuanto se hunde por abajo, desplazamiento x
JUNTAS={'12':(240,0.78,40,0),'23':(240,0.80,70,0),'34':(40,0.80,5,0),'45':(260,0.66,10,0),'56':(140,0.75,60,0)}
ims=[np.asarray(Image.open(f'{d}/tira_{i:02d}.png').convert('RGB')).astype(np.float32) for i in range(1,7)]
# nubes cortadas por el borde de un tramo: se deshacen poco a poco hacia la junta
def sin_nubes(im, lado, ancho=220, alto=330):
    im=im.copy(); h,w,_=im.shape
    for y in range(alto):
        fila=im[y]; nube=(fila.min(1)>190)
        cielo=fila[(~nube)&(fila[:,2]>fila[:,0]+40)&(fila[:,2]>200)]
        if len(cielo)==0: continue
        col=np.median(cielo,axis=0)
        xs=np.arange(w)
        k=np.clip((xs-(w-ancho))/(ancho*0.7),0,1) if lado=='der' else np.clip(((ancho)-xs)/(ancho*0.7),0,1)
        k=(k*nube)[:,None]
        im[y]=fila*(1-k)+col*k
    return im
def tenir_cielo(a,b,largo=900,alto=440):
    a=a.copy(); w=a.shape[1]
    for y in range(alto):
        fa=a[y]; ca=fa[(fa[:,2]>fa[:,0]+40)&(fa[:,2]>200)]
        fb=b[y]; cb=np.median(fb,axis=0)
        if len(ca)==0: continue
        dif=cb-np.median(ca,axis=0)
        ref=np.median(ca,axis=0)
        dist=np.abs(fa-ref).sum(1)
        cielo=(dist<80)|((fa.min(1)>190)&((fa.max(1)-fa.min(1))<60))
        if 270<=y<=380: cielo[980:1140]=dist[980:1140]<40   # Swablu: solo el cielo de alrededor
        xs=np.arange(w); k=np.clip((xs-(w-largo))/largo,0,1); k=k*k*(3-2*k)
        a[y]=fa+dif[None,:]*(k*cielo)[:,None]
    return np.clip(a,0,255)
ims[4]=tenir_cielo(ims[4],ims[5])
for i in range(len(ims)):
    if i<5 and i!=4: ims[i]=sin_nubes(ims[i],'der')
    if i>0 and i!=5: ims[i]=sin_nubes(ims[i],'izq')
out=ims[0]; centros=[]
for i,im in enumerate(ims[1:],start=1):
    W=JUNTAS[f'{i}{i+1}'][0]
    x=np.arange(W)[None,:,None].astype(np.float32)
    if False:
        # cielo: fundido ancho; suelo y casas: fundido corto al final, detras del tronco
        Wg=120; y=np.arange(768)[:,None,None]
        ancho=np.clip((x)/(W-1),0,1); corto=np.clip((x-(W-Wg))/Wg,0,1)
        t=np.where(y<320, ancho, corto)
        c=out.shape[1]-Wg//2
    else:
        t=x/(W-1); c=out.shape[1]-W//2
    t=t*t*(3-2*t)
    out=np.concatenate([out[:,:-W], out[:,-W:]*(1-t)+im[:,:W]*t, im[:,W:]],axis=1)
    centros.append(c)
fondo=Image.fromarray(out.clip(0,255).astype(np.uint8)); fondo.save(f'{d}/tira_fondo.png')
comp=fondo.convert('RGBA'); info=[]
for (k,(W,esc,baja,dx)),c in zip(JUNTAS.items(),centros):
    f=Image.open(f'{d}/frente_{"23" if k=="56" else k}.png')
    if k=='56': f=f.transpose(Image.FLIP_LEFT_RIGHT)
    f=f.resize((round(f.width*esc),round(f.height*esc)),Image.NEAREST)
    x=c-f.width//2+dx; y=768+baja-f.height
    comp.alpha_composite(f,(x,max(y,0)),(0,max(-y,0)))
    info.append({'junta':k,'x':x,'y':y,'esc':esc})
comp.save(f'{d}/tira_compuesta.png'); json.dump(info,open(f'{d}/frentes.json','w'),indent=1)
print(fondo.size, info)
comp.resize((comp.width//4,comp.height//4),Image.LANCZOS).save(f'{d}/tira_vista.png')
