import numpy as np
def ojos(a, x0, x1, y0, y1):
    r=a[y0:y1,x0:x1].astype(int); 
    m=(r[...,3]>200)&(abs(r[...,0]-r[...,1])<20)&(r[...,1]-r[...,0]>=0)&(r[...,0]>80)&(r[...,0]<150)&(abs(r[...,2]-r[...,0])<20)
    ys,xs=np.nonzero(m); xs=xs+x0; ys=ys+y0
    mid=np.median(xs); L=xs<mid
    return (xs[L].mean(),ys[L].mean()),(xs[~L].mean(),ys[~L].mean()), m.sum()
