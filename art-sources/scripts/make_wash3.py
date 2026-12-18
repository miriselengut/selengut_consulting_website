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
def layer(h,w,fn,rng,body=.32,rim=.16):
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    dx=(fbm(h,w,240,rng,3)-.5)*90; dy=(fbm(h,w,240,rng,3)-.5)*90
    f=fn(xx+dx,yy+dy,h,w)+(fbm(h,w,50,rng,3)-.5)*.08
    inside=(f>0).astype(np.uint8)
    inside=cv2.morphologyEx(inside,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    dist=cv2.distanceTransform(inside,cv2.DIST_L2,5)
    blot=fbm(h,w,200,rng,3); fine=fbm(h,w,60,rng,3)
    d=body*(0.25+1.1*blot*blot)*(0.85+0.3*fine)          # thin, uneven pigment, pale centres
    d+=rim*np.exp(-dist/2.2)                                # a faint dried edge
    d=np.where(inside>0,d,0).astype(np.float32)
    # wet-in-wet: feather the edge where a slow noise says the paper was wet
    soft=cv2.GaussianBlur(d,(0,0),9)
    wet=np.clip((fbm(h,w,260,rng,2)-.45)/.2,0,1)
    d=d*(1-wet)+soft*wet*1.15
    d+=0.025*(rng.random((h,w)).astype(np.float32)-.5)*(d>0.02)   # paper grain
    return np.clip(cv2.GaussianBlur(d,(0,0),0.8),0,1)
def ellipse(cx,cy,rx,ry,rot=0):
    def fn(x,y,h,w):
        X=(x-cx*w); Y=(y-cy*h); c,s=np.cos(rot),np.sin(rot)
        u=(X*c+Y*s)/(rx*w); v=(-X*s+Y*c)/(ry*h); return 1-(u*u+v*v)
    return fn
def union(*fs): return lambda x,y,h,w: np.maximum.reduce([f(x,y,h,w) for f in fs])
def stroke(x0,y0,x1,y1,r0,r1):
    def fn(x,y,h,w):
        ax,ay,bx,by=x0*w,y0*h,x1*w,y1*h; vx,vy=bx-ax,by-ay; L2=vx*vx+vy*vy
        t=np.clip(((x-ax)*vx+(y-ay)*vy)/L2,0,1); px,py=ax+t*vx,ay+t*vy
        r=(r0+(r1-r0)*t)*w; return 1-np.hypot(x-px,y-py)/r
    return fn
jobs={
 'wash-blot':(620,660,[union(ellipse(.48,.50,.36,.35,.3),ellipse(.40,.62,.22,.2,-.4)), ellipse(.62,.42,.25,.24,.2)],11),
 'wash-swash':(760,560,[stroke(.24,.86,.76,.16,.18,.12), ellipse(.46,.62,.22,.16,-.9)],23),
 'wash-pool':(440,1200,[union(ellipse(.30,.55,.28,.34,.05),ellipse(.58,.5,.30,.3,-.04)), ellipse(.80,.56,.20,.30,0)],7),
}
for name,(h,w,fns,seed) in jobs.items():
    rng=np.random.default_rng(seed)
    a=layer(h,w,fns[0],rng); b=layer(h,w,fns[1],rng,body=.26,rim=.13)
    g=1-(1-a)*(1-b)                      # two glazes: where they overlap it deepens
    g=g/ max(g.max(),1e-6)*0.92
    Image.fromarray((g*255).astype(np.uint8),'L').save(f'{out}/{name}.png'); print(name,(w,h))
