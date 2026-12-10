from PIL import Image, ImageChops
import math
W,H=1920,1080; FPS=30
fondo=Image.open('C:/Users/ASUS/Downloads/taller/letras_sonaja/captura_llegada_sonaja.png').convert('RGBA')
cuerda=Image.open('p_cuerda.png'); letras=Image.open('p_letras.png')
P=40
flags=[]
for i,l in enumerate(open('p_flags.txt')):
    x0,y0,x1,y1=map(int,l.split()); im=Image.open('p_flag_%02d.png'%i)
    pad=Image.new('RGBA',(im.width+2*P,im.height+2*P)); pad.paste(im,(P,P))
    flags.append((pad,x0-P,y0-P,i))
import math as _m
TOPE={}
for pad,x,y,i in flags:
    al=pad.getchannel('A').load(); pts=[]
    for cx in range(pad.width):
        for cy in range(pad.height):
            if al[cx,cy]>128: pts.append((cx,cy)); break
    n=len(pts); mx=sum(p[0] for p in pts)/n; my=sum(p[1] for p in pts)/n
    m=sum((p[0]-mx)*(p[1]-my) for p in pts)/sum((p[0]-mx)**2 for p in pts)
    TOPE[i]=(m,my-m*mx)
def balanceo(pad,i,a):
    # cizalla anclada en el borde de arriba (pegado a la cuerda): ese borde no se mueve
    if abs(a)<0.05: return pad
    m,c=TOPE[i]; t=_m.tan(_m.radians(a))
    return pad.transform(pad.size,Image.AFFINE,(1+t*m,-t,t*c,0,1,0),resample=Image.BICUBIC)
def clamp(v): return max(0.0,min(1.0,v))
def rampa(f):
    row=Image.new('L',(W,1)); row.putdata([int(255*clamp(f(x))) for x in range(W)]); return row.resize((W,H))
def enmascarar(im,m):
    r,g,b,a=im.split(); return Image.merge('RGBA',(r,g,b,ImageChops.multiply(a,m)))
# caida de la guirnalda: gravedad hasta tocar, luego rebote amortiguado
T_CAE=0.55; ALTO=480
def caida(t):
    if t<=0: return -ALTO-40
    if t<T_CAE: u=t/T_CAE; return -ALTO*(1-u*u)
    s=t-T_CAE; return -14*math.exp(-5*s)*abs(math.sin(9*s))
def giro(t,i):    # balanceo de cada bandera tras el golpe
    if t<T_CAE: return 0.0
    s=t-T_CAE; fase=(i%5)*0.6; amp=10+(i*7)%6
    return amp*math.exp(-2.6*s)*math.sin(7.5*s+fase)
LX0,LX1,LT0,LT1=583,1356,0.9,2.2; SUAVE=120
T_FIN=2.6
def frame(ta):
    im=fondo.copy()
    if ta<=0: return im
    dy=round(caida(ta))
    im.alpha_composite(cuerda.crop((0,max(0,-dy),W,H)),(0,max(0,dy)))
    for pad,x,y,i in flags:
        a=giro(ta,i)
        f=balanceo(pad,i,a)
        yy=y+dy
        if yy+pad.height<=0: continue
        if yy<0: f=f.crop((0,-yy,f.width,f.height)); yy=0
        im.alpha_composite(f,(x,yy))
    u=clamp((ta-LT0)/(LT1-LT0))
    if u>=1: im.alpha_composite(letras)
    elif u>0:
        frente=LX0-SUAVE+(LX1-LX0+2*SUAVE)*u
        im.alpha_composite(enmascarar(letras,rampa(lambda x:(frente-x)/SUAVE)))
    return im
DUR=7.6; INV=4.5
for n in range(int(DUR*FPS)):
    t=n/FPS-0.3
    ta=t if t<=INV else T_FIN-(t-INV)
    ta=min(ta,max(T_FIN,0)) if t<=INV else ta
    frame(ta).convert('RGB').save('fr/f%04d.png'%n)
print('ok')
