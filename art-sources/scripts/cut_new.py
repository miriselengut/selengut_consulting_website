import sys, io, base64
import numpy as np, cv2
from PIL import Image, ImageOps
d=sys.argv[1]
def alpha_of(path):
    L=np.array(Image.open(path).convert('L')).astype(float)
    a=np.clip((255-L-12)*255/(255-12-20),0,255)   # drop paper noise, full ink = 255
    return a.astype(np.uint8)
def tight(a,box,pad=4):
    x0,y0,x1,y1=box
    sub=a[y0:y1,x0:x1]
    ys,xs=np.where(sub>40)
    return sub[max(ys.min()-pad,0):ys.max()+pad+1, max(xs.min()-pad,0):xs.max()+pad+1]
s1=alpha_of(f'{d}/sheet1.png'); s2=alpha_of(f'{d}/sheet2.webp')
H,W=s1.shape
out={}
out['waves']=np.fliplr(tight(s1,(0,0,W,760)))
out['bridge']=np.fliplr(tight(s1,(0,900,W,H)))
out['wheel']=tight(s2,(60,0,860,760))
# lighthouse group: everything below y=760 left of x=1100
s2l=s2.copy(); s2l[0:900,520:]=0
out['lighthouse']=tight(s2l,(0,760,1100,H))
# big coral only: silhouette of the largest component, filled
reg=s2[0:860,880:W].copy()
ink=(reg>60).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(ink,np.ones((3,3),np.uint8)),8)
big=1+np.argmax(st[1:,cv2.CC_STAT_AREA])
comp=(lab==big).astype(np.uint8)*255
cnts,_=cv2.findContours(comp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
sil=np.zeros_like(comp); cv2.drawContours(sil,cnts,-1,255,-1)
sil=cv2.dilate(sil,np.ones((5,5),np.uint8))
reg[sil==0]=0
ys,xs=np.where(reg>40)
out['sprig']=reg[ys.min()-4:ys.max()+5, xs.min()-4:xs.max()+5]
targets={'waves':1400,'bridge':1100,'wheel':600,'lighthouse':600,'sprig':340}
for k,a in out.items():
    im=Image.fromarray(a,'L')
    if targets[k] and im.width>targets[k]:
        im=im.resize((targets[k],round(im.height*targets[k]/im.width)),Image.LANCZOS)
    im.save(f'{d}/{k}-alpha.png')
    rgba=Image.new('RGBA',im.size,(0,0,0,0)); rgba.putalpha(im)
    rgba=Image.merge('RGBA',(Image.new('L',im.size,0),)*3+(im,))
    buf=io.BytesIO(); rgba.save(buf,'WEBP',quality=80,alpha_quality=80,method=6)
    open(f'{d}/{k}.webp','wb').write(buf.getvalue())
    print(k, im.size, f'{im.width}/{im.height}', len(base64.b64encode(buf.getvalue()))//1024,'KB b64')
