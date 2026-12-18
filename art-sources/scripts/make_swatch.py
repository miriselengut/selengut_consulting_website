import numpy as np, sys, cv2
from PIL import Image
out=sys.argv[1]
def vnoise(h,w,sy,sx,rng):
    g=rng.random((max(2,int(h/sy)+2),max(2,int(w/sx)+2))).astype(np.float32)
    return cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC)
def fbm(h,w,scale,rng,oct=4,pers=.5,aniso=1.0):
    t=np.zeros((h,w),np.float32); a=1; n=0; s=scale
    for _ in range(oct):
        t+=a*vnoise(h,w,s/aniso,s,rng); n+=a; a*=pers; s/=2
    return t/n
def swatch(W,H,seed,m=.06):
    rng=np.random.default_rng(seed)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    dx=(fbm(H,W,90,rng,3)-.5)*26; dy=(fbm(H,W,90,rng,3)-.5)*26
    X=xx+dx; Y=yy+dy
    mx,my=m*W,m*H
    # rounded-rectangle signed distance, positive inside
    qx=np.abs(X-W/2)-(W/2-mx); qy=np.abs(Y-H/2)-(H/2-my)
    r=10
    sd=-(np.hypot(np.maximum(qx+r,0),np.maximum(qy+r,0))+np.minimum(np.maximum(qx,qy)+r,0)-r)
    sd+= (fbm(H,W,14,rng,2)-.5)*4                        # ragged dried edge
    inside=(sd>0).astype(np.uint8)
    dist=cv2.distanceTransform(inside,cv2.DIST_L2,5)
    blot=fbm(H,W,120,rng,3); fine=fbm(H,W,30,rng,3)
    streak=fbm(H,W,60,rng,3,aniso=4.0)                    # faint horizontal brush direction
    a=1-(0.22*blot*blot+0.08*streak)*(0.7+0.6*fine)
    a=np.minimum(1,a+0.18*np.exp(-dist/2.2))              # dried rim
    a=np.where(inside>0,a,0).astype(np.float32)
    wet=np.clip((fbm(H,W,260,rng,2)-.58)/.14,0,1)
    outd=cv2.distanceTransform(1-inside,cv2.DIST_L2,5)
    fib=fbm(H,W,7,rng,2,aniso=3.0)
    a=np.maximum(a,np.exp(-outd/7)*(0.3+0.5*fib)*(inside==0)*wet*0.7)
    a+=0.018*(rng.random((H,W)).astype(np.float32)-.5)*(a>0.03)
    return np.clip(cv2.GaussianBlur(a,(0,0),0.6),0,1)
jobs={'swatch-a':(720,460,3),'swatch-b':(720,460,9),'swatch-c':(720,460,31),'swatch-wide':(1400,440,12)}
for name,(W,H,seed) in jobs.items():
    a=swatch(W,H,seed, m=.05 if W>1000 else .06)
    Image.fromarray((a*255).astype(np.uint8),'L').save(f'{out}/{name}.png'); print(name,W,H)
