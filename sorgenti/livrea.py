import numpy as np,cv2,math
rng=np.random.RandomState(5);PX=127;OX,OY=.2,5.65;W,H=2048,1436;SS=2
im=np.full((H*SS,W*SS),128,np.uint8);tape=np.zeros_like(im);seam=np.zeros_like(im);ed=np.zeros_like(im);fine=np.zeros_like(im);seg_=np.zeros_like(im)
P=lambda p:np.round([[(x+OX)*PX*SS,(y+OY)*PX*SS] for x,y in p]).astype(np.int32)
def L(dst,p,w,mir=True,close=False):
    for s in((1,-1) if mir else (1,)): cv2.polylines(dst,[P([(x,s*y) for x,y in p])],close,255,w*SS,cv2.LINE_AA)
def pan(p,close=False,mir=True): L(tape,p,7,mir,close);L(seam,p,1,mir,close)
def zz(a,b,n,h):   # bordo a denti di sega
    a,b=np.array(a),np.array(b);d=b-a;m=np.array([-d[1],d[0]])/np.hypot(*d);return [tuple(a+d*i/(2*n)+m*(h if i%2 else 0)) for i in range(2*n+1)]
le=lambda y:6.62+(y-1.75)*(9.13-6.62)/3.6
te=lambda y:11.6+(y-1.75)*(10.62-11.6)/3.6
ht=lambda y:(11.95+(y-1.28)*(13.42-11.95)/2.15,15.35+(y-1.28)*(14.72-15.35)/2.15)
# ali
pan([(le(1.95)+.42,1.95),(le(5.2)+.30,5.2)]);pan([(te(1.95),1.95),(te(1.95)-.95,1.95),(te(4.35)-.72,4.35),(te(4.35),4.35)]);pan([(le(3.1)+.36,3.1),(te(3.1)-.84,3.1)]);pan([(le(4.35)+.33,4.35),(te(4.35)-.72,4.35)])
for y0,y1,f0,f1 in((2.1,2.95,.30,.52),(2.1,2.95,.58,.74),(3.25,4.2,.34,.60),(4.5,5.1,.34,.62)):
    X=lambda y,f:le(y)+.4+(te(y)-.8-le(y)-.4)*f;pan([(X(y0,f0),y0),(X(y1,f0),y1),(X(y1,f1),y1),(X(y0,f1),y0)],True)
# impennaggi
pan([(ht(1.6)[0]+.25,1.6),(ht(3.3)[0]+.18,3.3)]);pan([(ht(1.6)[1]-.3,1.6),(ht(3.3)[1]-.2,3.3)]);pan([(ht(2.4)[0]+.2,2.4),(ht(2.4)[1]-.26,2.4)])
# dorso e muso
pan(zz((.95,0),(1.12,.42),2,.09));pan(zz((1.85,0),(2.0,.64),3,.10));pan([(2.2,.44),(3.05,.60),(4.2,.66),(5.2,.52),(5.55,.0)])
pan(zz((5.62,0),(5.95,.92),4,.12));pan([(5.95,.92),(6.5,1.30),(6.62,1.75)]);pan(zz((8.0,0),(8.0,1.05),4,.12));pan(zz((10.0,0),(10.05,1.2),4,.12));pan(zz((11.35,0),(11.45,1.05),4,.12));pan(zz((12.6,0),(12.7,.7),3,.10))
pan([(6.35,.34),(7.55,.34),(7.72,.17),(7.72,0)]);pan([(6.35,.34),(6.2,.18),(6.2,0)]);pan([(6.7,.62),(7.7,.62),(7.82,.78),(7.7,.94),(6.7,.94),(6.58,.78)],True);pan([(8.35,.3),(9.55,.3),(9.7,.48),(9.55,.66),(8.35,.66),(8.2,.48)],True);pan([(8.4,.95),(9.5,.95),(9.62,1.12),(9.5,1.32),(8.4,1.32),(8.28,1.12)],True)
pan([(10.35,.25),(11.05,.25),(11.05,.62),(10.35,.62)],True);pan([(5.0,1.5),(6.9,1.62),(8.8,1.72),(11.5,1.70)])
for x in(6.9,7.9,8.9): pan([(x,1.1),(x,1.62)])
# rivettature e sportellini minuti
for _ in range(90):
    x=rng.uniform(1.2,13.2);y=rng.uniform(.1,1.6 if x>5 else .7);w,h=rng.uniform(.05,.16),rng.uniform(.04,.10);L(fine,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],1,True,True)
for _ in range(46):
    y=rng.uniform(2.0,5.0);x=rng.uniform(le(y)+.5,te(y)-.2);w,h=rng.uniform(.05,.18),rng.uniform(.04,.09);L(fine,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],1,True,True)
# bordi con materiale radar-assorbente
L(ed,[(le(1.75),1.75),(le(5.35),5.35),(te(5.35),5.35),(te(1.75),1.75)],24);L(ed,[(ht(1.3)[0],1.3),(ht(3.43)[0],3.43),(ht(3.43)[1],3.43),(ht(1.3)[1],1.3)],20)
# stella a bassa visibilita' sull'ala sinistra e destra, corsia "no step"
def stella(cx,cy,r,rot):
    p=[]
    for i in range(10):
        a=rot+math.pi*i/5;q=r if i%2==0 else r*.382;p.append((cx+q*math.cos(a),cy+q*math.sin(a)))
    c=P([(cx,cy)])[0];cv2.circle(seg_,tuple(int(v) for v in c),int(r*1.06*PX*SS),255,-1,cv2.LINE_AA)
    for s in(1,-1):
        cv2.fillPoly(seg_,[P([(cx-.10*r/.3,cy+s*r*1.0),(cx+.13*r/.3,cy+s*r*1.0),(cx+.13*r/.3,cy+s*r*1.95),(cx-.10*r/.3,cy+s*r*1.95)])],255,cv2.LINE_AA)
    cv2.fillPoly(seg_,[P(p)],0,cv2.LINE_AA);
stella(9.35,-3.72,.34,math.pi)
im=np.zeros((H,W,3),np.float32);dn=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def ru(s,W=W,H=H): 
    n=cv2.GaussianBlur(rng.randn(H,W).astype(np.float32),(0,0),s);return n/n.std()
def livrea(W,H,tape,seam,ed,fine,seg,strisce):
    b=np.full((H,W),104.,np.float32)+ru(1.0,W,H)*1.6+ru(9,W,H)*2.0+ru(60,W,H)*2.6
    st=cv2.GaussianBlur(rng.randn(H,W).astype(np.float32),(0,0),sigmaX=26,sigmaY=1.2);b+=st/st.std()*2.2
    b=b*(1-tape)+(b+21)*tape;b=b*(1-ed*.8)+80*ed*.8;b-=fine*17;b=b*(1-seg*.5)+78*seg*.5;b-=cv2.GaussianBlur(seam,(0,0),2.2)*20;b=b*(1-seam*.85)+38*seam*.85;b+=np.roll(seam,2,0)*16*(1-seam)
    c=np.dstack([b*1.045,b*1.012,b*.985]);return np.clip(c,0,255).astype(np.uint8)
top=livrea(W,H,dn(tape),dn(seam),dn(ed),dn(fine),dn(seg_),1)
# scarico: annerimento verso l'ugello
X=np.arange(W)/PX-OX;top=(top*(1-.35*np.clip((X-12.4)/1.4,0,1)*np.exp(-((np.arange(H)/PX-OY)/.55)**2)[:,None])[...,None]).astype(np.uint8)
cv2.imwrite('a/f35_alto.webp',top,[cv2.IMWRITE_WEBP_QUALITY,88])
# --- fianco: x, z
W2,H2=2048,590;OZ=1.35;tp=np.zeros((H2*SS,W2*SS),np.uint8);sm=tp.copy();e2=tp.copy();fi=tp.copy();sg=tp.copy()
Q=lambda p:np.round([[(x+OX)*PX*SS,(H2/PX-OZ-z)*PX*SS] for x,z in p]).astype(np.int32)
def l2(p,close=False):
    cv2.polylines(tp,[Q(p)],close,255,7*SS,cv2.LINE_AA);cv2.polylines(sm,[Q(p)],close,255,1*SS,cv2.LINE_AA)
l2([(0.4,-.16),(2,-.12),(4.9,-.02)]);l2(zz((1.0,-.5),(1.15,.1),2,.08));l2(zz((1.9,-.65),(2.05,.3),3,.08));l2([(2.3,-.3),(3.9,-.3),(4.05,-.45),(3.9,-.62),(2.3,-.62),(2.15,-.45)],True);l2(zz((4.4,-.9),(4.5,-.05),3,.08));l2([(5.4,-.45),(10.6,-.45)]);l2(zz((6.2,-1.05),(6.3,.4),4,.09));l2([(6.6,-.98),(10.2,-.9),(10.35,-.72),(10.2,-.55),(6.6,-.6),(6.45,-.78)],True);l2(zz((10.8,-.9),(10.9,.4),3,.09));l2(zz((12.4,-.6),(12.5,.5),3,.08));l2([(7.4,-.35),(8.2,-.35),(8.2,-.05),(7.4,-.05)],True);l2([(8.8,-.35),(9.7,-.35),(9.7,.0),(8.8,.0)],True)
# derive: timone, pannelli, bordi (quota proiettata)
z0,z1=.42,.42+2.2*math.cos(math.radians(25));A=lambda q,c:((10.2+1.75*q)+(12.95+.4*q-10.2-1.75*q)*c,z0+(z1-z0)*q)
l2([A(.08,1),A(.08,.68),A(.90,.64),A(.90,1)]);l2([A(.0,.35),A(.62,.35)]);l2([A(.62,.12),A(.62,.66)]);l2([A(.90,.05),A(.90,.95)])
cv2.polylines(e2,[Q([A(0,0),A(1,0),A(1,1),A(0,1)])],False,255,20*SS,cv2.LINE_AA)
for _ in range(80):
    x=rng.uniform(1.2,13);z=rng.uniform(-.9,.3);w,h=rng.uniform(.05,.16),rng.uniform(.04,.09);cv2.polylines(fi,[Q([(x,z),(x+w,z),(x+w,z+h),(x,z+h)])],True,255,SS,cv2.LINE_AA)
d2=lambda a:cv2.resize(a,(W2,H2),interpolation=cv2.INTER_AREA).astype(np.float32)/255
cv2.imwrite('a/f35_lato.webp',livrea(W2,H2,d2(tp),d2(sm),d2(e2),d2(fi),d2(sg),1),[cv2.IMWRITE_WEBP_QUALITY,88])
import os;print([os.path.getsize('a/'+f)//1024 for f in('f35_alto.webp','f35_lato.webp')])
