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
def edge(W,H,seed,base=.55,amp=.22):
    rng=np.random.default_rng(seed)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    dx=(fbm(H,W,120,rng,3)-.5)*40; dy=(fbm(H,W,60,rng,3)-.5)*14
    line=fbm(1,W,700,rng,3)[0]           # slow, gentle wander
    mid=fbm(1,W,140,rng,3)[0]            # brush unevenness
    tiny=fbm(1,W,18,rng,2)[0]            # ragged dried edge
    ey=(base+amp*(line-.5)*1.4+.12*(mid-.5))*H+5*(tiny-.5)
    X=np.clip(xx+dx,0,W-1).astype(np.int32)
    f=ey[X]-(yy+dy)
    inside=(f>0).astype(np.uint8)
    inside=cv2.morphologyEx(inside,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    dist=cv2.distanceTransform(inside,cv2.DIST_L2,5)
    blot=fbm(H,W,150,rng,3); fine=fbm(H,W,35,rng,3)
    depth=np.clip(dist/(H*.45),0,1)                      # 0 at the edge, 1 deep inside
    lighten=(0.10+0.16*blot*blot*(0.7+0.6*fine))*(1-depth)**1.5
    a=1-lighten
    a=np.minimum(1,a+0.16*np.exp(-dist/2.0))             # dried rim
    a=np.where(inside>0,a,0).astype(np.float32)
    # a little bleed in a few places: fibrous, not blurred
    wet=np.clip((fbm(H,W,380,rng,2)-.56)/.14,0,1)
    out=(cv2.distanceTransform(1-inside,cv2.DIST_L2,5))
    fib=fbm(H,W,8,rng,2,aniso=3.0)
    bleed=np.exp(-out/9)*(0.35+0.5*fib)*(inside==0)*wet*0.8
    a=np.maximum(a,bleed)
    a+=0.018*(rng.random((H,W)).astype(np.float32)-.5)*(a>0.03)
    a=np.clip(cv2.GaussianBlur(a,(0,0),0.6),0,1)
    a[:int(H*.12),:]=1
    return a
for name,(W,H,seed) in {'edge-a':(1800,190,5),'edge-b':(1800,190,17)}.items():
    a=edge(W,H,seed)
    Image.fromarray((a*255).astype(np.uint8),'L').save(f'{out}/{name}.png'); print(name,W,H)
# preview: navy band with edge-a under it, edge-b flipped on top
W=1800
navy=np.array([0x0C,0x26,0x6D],np.float32)
def comp(alpha,bg=255):
    img=np.ones(alpha.shape+(3,),np.float32)*bg
    return img*(1-alpha[...,None])+navy*alpha[...,None]
a=np.array(Image.open(f'{out}/edge-a.png'),np.float32)/255
b=np.array(Image.open(f'{out}/edge-b.png'),np.float32)/255
band=np.ones((260,W),np.float32)
full=np.vstack([np.zeros((80,W)),b[::-1],band,a,np.zeros((80,W))])
Image.fromarray(comp(full).astype(np.uint8)).resize((1200,int(full.shape[0]*1200/W))).save(f'{out}/preview.png')
