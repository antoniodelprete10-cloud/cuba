# F-35A: modello 3D a sezioni (metri, x dal muso verso coda, y semi-apertura, z alto)
import numpy as np,ctypes,cv2,math,json
I=lambda x,xs,ys: np.interp(x,xs,ys)
from scipy.interpolate import PchipInterpolator as Pc
def f(xs,ys): return Pc(xs,ys)
T=[];Mt=[];Nr=[]
def add(tri,nrm,m): T.append(tri);Nr.append(nrm);Mt.append(np.full(len(tri),m))
def surf(Pg,m,flip=False):
    # griglia (i,j,3) liscia
    du=np.gradient(Pg,axis=0);dv=np.gradient(Pg,axis=1);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-9
    if flip:n=-n
    a,b,c,d=Pg[:-1,:-1],Pg[1:,:-1],Pg[1:,1:],Pg[:-1,1:];A,B_,C,D_=n[:-1,:-1],n[1:,:-1],n[1:,1:],n[:-1,1:]
    t=np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)]);q=np.concatenate([np.stack([A,B_,C],2).reshape(-1,3,3),np.stack([A,C,D_],2).reshape(-1,3,3)]);add(t,q,m)
def loft(xs,w,t,b,c,eu,el,m,cy=0.,nth=96):
    G=np.zeros((len(xs),nth,3));th=np.linspace(0,2*np.pi,nth)
    for i,x in enumerate(xs):
        co,si=np.cos(th),np.sin(th);e=np.where(si>=0,eu(x),el(x))
        y=np.sign(co)*np.abs(co)**(2/e)*w(x);z=np.where(si>=0,np.abs(si)**(2/e)*(t(x)-c(x)),-np.abs(si)**(2/e)*(c(x)-b(x)))+c(x)
        G[i]=np.stack([np.full(nth,x),cy+y,z],1)
    surf(G,m)
K=lambda v:(lambda x:v)
xs=np.concatenate([np.linspace(.0,1,24)**1.6,np.linspace(1.05,13.6,190)])
w=f([0,.25,.8,1.6,2.6,3.8,4.8,5.6,6.6,8,10,11.5,12.6,13.6],[.0,.15,.36,.60,.82,.98,1.06,1.15,1.25,1.3,1.25,1.12,.92,.70])
t=f([0,.25,.8,1.6,2.4,3.4,4.6,5.6,7,9,11,12.6,13.6],[-.16,-.07,.07,.25,.40,.56,.76,.86,.82,.72,.64,.60,.56])
b=f([0,.25,.8,1.6,2.6,3.8,5,6.5,8,10,11.5,12.6,13.6],[-.17,-.29,-.43,-.58,-.72,-.84,-.95,-1.05,-1.08,-1.0,-.84,-.68,-.62])
c=f([0,.8,2,4,6,9,13.6],[-.165,-.16,-.12,-.02,.05,.05,.0])
loft(xs,w,t,b,c,f([0,1.5,4,13.6],[1.7,1.65,1.8,2.1]),f([0,1.5,4,13.6],[1.7,1.8,2.2,2.2]),1)
# gondole delle prese d'aria, con bocca obliqua
for s in(1,-1):
    x=np.linspace(4.95,13.2,120)
    ww=f([4.95,6,7.5,9.5,11.5,13.2],[.47,.60,.72,.74,.62,.40]);cy=f([4.95,6,7.5,9.5,11.5,13.2],[1.20,1.16,1.08,1.02,1.0,.98])
    tt=f([4.95,6,7.5,9.5,11.5,13.2],[.34,.46,.55,.55,.46,.30]);bb=f([4.95,6,7.5,9.5,11.5,13.2],[-.72,-.88,-.98,-.92,-.66,-.40]);cc=K(-.02)
    G=np.zeros((len(x),80,3));th=np.linspace(0,2*np.pi,80);e=f([4.95,7,13.2],[4.5,3.2,2.6])
    for i,q in enumerate(x):
        co,si=np.cos(th),np.sin(th);E=float(e(q));y=np.sign(co)*np.abs(co)**(2/E)*ww(q);z=np.where(si>0,np.abs(si)**(2/E)*(tt(q)+.02),-np.abs(si)**(2/E)*(-.02-bb(q)))-.02
        sh=(.55*(-z-.0)*(1)+.40*(y*1))*max(0,1-(q-4.95)/1.6)  # bocca a freccia
        G[i]=np.stack([q+sh,s*(cy(q)+y),z],1)
    surf(G,1,flip=(s<0))
    L=G[0];inn=L.copy();cen=L.mean(0);inn=cen+(L-cen)*np.array([1,.90,.93]);inn[:,0]+=.05
    surf(np.stack([L,inn]),2,flip=(s<0));dp=inn.copy();dp[:,0]+=.9;dp=np.stack([inn,dp,np.tile(dp.mean(0),(80,1))]);surf(dp,3)
# superfici portanti: contorno piano con spessore
def wing(root,tip,th_r,th_t,m,z0,z1,s,n=40,k=26,plane=None):
    (lr,tr,yr),(lt,tt_,yt)=root,tip;G1=np.zeros((n,k,3));G2=G1.copy();u=np.linspace(0,1,n);c_=(1-np.cos(np.linspace(0,np.pi,k)))/2
    for i,q in enumerate(u):
        L=lr+(lt-lr)*q;R=tr+(tt_-tr)*q;y=yr+(yt-yr)*q;z=z0+(z1-z0)*q;h=(th_r+(th_t-th_r)*q)
        pr=h*2.9*(np.sqrt(c_)*.28*(1-c_)**.9+.10*c_*(1-c_));X=L+(R-L)*c_
        G1[i]=np.stack([X,np.full(k,s*y),z+pr],1);G2[i]=np.stack([X,np.full(k,s*y),z-pr*.8],1)
    surf(G1,m,flip=(s>0));surf(G2,m,flip=(s<0))
    e=np.stack([G1[-1],G2[-1]]);surf(e,m)
def fin(s):
    # derive inclinate 25 gradi
    n,k=30,22;c_=np.linspace(0,1,k);a=math.radians(25);G1=np.zeros((n,k,3));G2=G1.copy()
    for i,q in enumerate(np.linspace(0,1,n)):
        L=10.2+(11.95-10.2)*q;R=12.95+(13.35-12.95)*q;r=2.2*q;y=1.18+r*math.sin(a);z=.42+r*math.cos(a);h=.16*(1-.65*q);pr=h*2.2*np.sqrt(c_)*(1-c_)**.8*.6
        X=L+(R-L)*c_;G1[i]=np.stack([X,s*(y+pr*math.cos(a)),z-pr*math.sin(a)],1);G2[i]=np.stack([X,s*(y-pr*math.cos(a)),z+pr*math.sin(a)],1)
    surf(G1,1,flip=(s<0));surf(G2,1,flip=(s>0))
for s in(1,-1):
    wing((5.55,11.75,1.35),(6.62,11.6,1.78),.30,.30,1,.24,.20,s,8)      # raccordo ala-presa
    wing((6.62,11.6,1.75),(9.13,10.62,5.35),.34,.11,1,.20,.12,s,60)
    wing((11.95,15.35,1.28),(13.42,14.72,3.43),.20,.07,1,.02,-.02,s,36)
    x=np.linspace(11.6,14.1,40);loft(x,f([11.6,12.6,14.1],[.36,.34,.20]),f([11.6,12.6,14.1],[.30,.24,.14]),f([11.6,12.6,14.1],[-.42,-.34,-.14]),K(0.),K(3.),K(3.),1,cy=s*1.10)
    fin(s)
# ugello
x=np.linspace(13.3,14.55,30);loft(x,f([13.3,14.55],[.68,.56]),f([13.3,14.55],[.62,.52]),f([13.3,14.55],[-.70,-.56]),K(-.02),K(2.),K(2.),4)
# tettuccio
x=np.linspace(2.05,5.35,90);loft(x,f([2.05,2.5,3.2,4.1,4.9,5.35],[.05,.33,.46,.47,.38,.22]),f([2.05,2.5,3.2,3.9,4.7,5.35],[.33,.70,1.06,1.17,1.05,.86]),f([2.05,5.35],[.1,.3]),f([2.05,3,5.35],[.30,.42,.60]),K(2.05),K(2.),5)
# EOTS sotto il muso
x=np.linspace(1.15,2.0,20);loft(x,f([1.15,1.5,2.0],[.03,.20,.05]),K(-.3),f([1.15,1.5,2.0],[-.50,-.72,-.66]),K(-.42),K(2.),K(1.4),5)
T=np.concatenate(T).astype(np.float32);Nr=np.concatenate(Nr).astype(np.float32);Mt=np.concatenate(Mt).astype(np.int32);print(len(T),'triangoli')
lib=ctypes.CDLL('/home/claude/avana/ras.so');fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float));ip=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
def rast(V,W,H):
    z=np.full((H,W),1e9,np.float32);N=np.zeros((H,W,3),np.float32);M=np.zeros((H,W),np.int32);P=np.zeros((H,W,3),np.float32)
    V=np.ascontiguousarray(V,np.float32);lib.ras(len(V),fp(V),fp(Nr),ip(Mt),W,H,fp(z),fp(N),ip(M),fp(P),fp(T));return z,N,M,P
cen=np.array([7.6,0,0.])
def cam(az,el,roll,dist,sc,W,H,oy=0,ox=0):
    a,e,r=map(math.radians,(az,el,roll))
    # direzione dalla scena all'osservatore
    d=np.array([-math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]);up=np.array([0,0,1.]);R=np.cross(up,d);R/=np.linalg.norm(R);U=np.cross(d,R)
    R,U=R*math.cos(r)+U*math.sin(r),U*math.cos(r)-R*math.sin(r)
    def pr(p):
        q=np.asarray(p)-cen;z=dist-q@d;k=dist/z;return np.stack([W/2+ox+q@R*sc*k,H/2+oy-q@U*sc*k,z],-1)
    return pr,d

RS=110;tp=lambda p:np.stack([(p[...,0]+.5)*RS,(p[...,1]+6)*RS,10-p[...,2]],-1)
zt,_,_,_=rast(tp(T),int(17*RS),int(12*RS));zt=10-zt
def seg(pts,mir=True):
    o=[]
    for s in((1,-1) if mir else (1,)):
        P_=[]
        for a,b in zip(pts,pts[1:]):
            n=max(2,int(math.hypot(b[0]-a[0],b[1]-a[1])/.14));P_+=[(a[0]+(b[0]-a[0])*t_,a[1]+(b[1]-a[1])*t_) for t_ in np.linspace(0,1,n,endpoint=False)]
        P_.append(pts[-1]);c=[]
        for x,y in P_:
            Z=float(zt[int((s*y+6)*RS),int((x+.5)*RS)])
            if Z<-3 or (c and abs(Z-c[-1][2])>.35):
                if len(c)>1:o.append(c)
                c=[]
                if Z<-3: continue
            c.append((round(x,3),round(s*y,3),round(Z+.018,3)))
        if len(c)>1:o.append(c)
    return o
le=lambda y:6.62+(y-1.75)*(9.13-6.62)/3.6
te=lambda y:11.6+(y-1.75)*(10.62-11.6)/3.6
ht=lambda y:(11.95+(y-1.28)*(13.42-11.95)/2.15,15.35+(y-1.28)*(14.72-15.35)/2.15)
LN=[]
LN+=seg([(le(1.95)+.42,1.95),(le(5.2)+.30,5.2)])          # ipersostentatore di bordo d'attacco
LN+=seg([(te(1.95)-.95,1.95),(te(4.35)-.72,4.35),(te(4.35),4.35)])   # flaperon
LN+=seg([(te(1.95)-.95,1.95),(te(1.95),1.95)])
LN+=seg([(le(3.1)+.36,3.1),(te(3.1)-.84,3.1)])+seg([(le(4.35)+.33,4.35),(te(4.35)-.72,4.35)])
LN+=seg([(.95,0),(1.15,.17),(1.0,.36)])+seg([(2.0,.02),(1.75,.35),(1.95,.62)])
LN+=seg([(3.05,.52),(3.9,.80),(5.1,.86),(5.6,.62)])
LN+=seg([(5.6,0),(5.9,.28),(5.7,.55),(6.1,.80)])
LN+=seg([(6.4,.42),(7.6,.42),(7.75,.25),(7.6,.08)])+seg([(8.1,.0),(8.4,.32),(9.6,.36),(9.9,.0)])
LN+=seg([(6.1,1.05),(6.9,1.18),(6.8,1.5)])+seg([(7.3,1.0),(8.6,1.0),(8.75,1.3),(8.6,1.55),(7.3,1.55),(7.15,1.3),(7.3,1.0)])
LN+=seg([(9.4,.55),(9.6,.95),(9.4,1.45)])+seg([(11.1,.0),(11.35,.3),(11.15,.6),(11.4,.95)])
LN+=seg([(12.5,.0),(12.75,.3),(12.55,.55)])
LN+=seg([(ht(1.6)[0]+.25,1.6),(ht(3.3)[0]+.18,3.3)])+seg([(ht(1.6)[1]-.3,1.6),(ht(3.3)[1]-.2,3.3)])

import json;json.dump(LN,open('/home/claude/viaggio/a/ln.json','w'));print('linee',len(LN))
