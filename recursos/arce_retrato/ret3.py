# variante simple: ampliar el dibujo tal cual (alfa premultiplicado, LANCZOS) + enfoque suave
import sys; sys.path.insert(0, sys.argv[1])
import kra, numpy as np
from PIL import Image, ImageFilter
S=float(sys.argv[3]); W,H=int(sys.argv[4]),int(sys.argv[5]); tx,ty=float(sys.argv[6]),float(sys.argv[7]); ESP=sys.argv[8]=='1'
a=kra.leer('y/unnamed/layers/layer4',2484,1200)
if ESP: a=a[:,::-1].copy()
ex,ey=(2483-1071.5 if ESP else 1071.5),349.8
f=a[...,3:]/255.0; pm=np.dstack([a[...,:3]*f,a[...,3]]).astype(np.float32)
big=np.dstack([np.asarray(Image.fromarray(pm[...,i]).resize((round(2484*S),round(1200*S)),Image.LANCZOS)) for i in range(4)])
ox=round(ex*S-tx); oy=round(ey*S-ty)
c=big[max(oy,0):oy+H, ox:ox+W]
if oy<0: c=np.vstack([np.zeros((-oy,W,4),np.float32),c])
al=c[...,3].clip(0,255); rgb=c[...,:3]/np.maximum(al,1)[...,None]*255
rgb=rgb.clip(0,255)
img=Image.fromarray(rgb.astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=1.6,percent=70,threshold=2))
out=np.dstack([np.asarray(img),al.astype(np.uint8)])
Image.fromarray(out).save(sys.argv[2])
