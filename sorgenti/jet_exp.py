# F-35A: modello 3D a sezioni (metri, x dal muso verso coda, y semi-apertura, z alto)
import numpy as np,ctypes,cv2,math,json
I=lambda x,xs,ys: np.interp(x,xs,ys)
from scipy.interpolate import PchipInterpolator as Pc
def f(xs,ys): return Pc(xs,ys)
T=[];Mt=[];Nr=[]
def add(tri,nrm,m): pass
GR=[]
def surf(Pg,m,flip=False):
    GR.append((Pg,m,flip))
    if 1:
        _surf(Pg,m,flip)
def _surf(Pg,m,flip=False):
    # griglia (i,j,3) liscia
    du=np.gradient(Pg,axis=0);dv=np.gradient(Pg,axis=1);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-9
    if flip:n=-n
    a,b,c,d=Pg[:-1,:-1],Pg[1:,:-1],Pg[1:,1:],Pg[:-1,1:];A,B_,C,D_=n[:-1,:-1],n[1:,:-1],n[1:,1:],n[:-1,1:]
    t=np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)]);q=np.concatenate([np.stack([A,B_,C],2).reshape(-1,3,3),np.stack([A,C,D_],2).reshape(-1,3,3)]);add(t,q,m)
def loft(xs,w,t,b,c,eu,el,m,cy=0.,nth=72):
    G=np.zeros((len(xs),nth,3));th=np.linspace(0,2*np.pi,nth)
    for i,x in enumerate(xs):
        co,si=np.cos(th),np.sin(th);e=np.where(si>=0,eu(x),el(x))
        y=np.sign(co)*np.abs(co)**(2/e)*w(x);z=np.where(si>=0,np.abs(si)**(2/e)*(t(x)-c(x)),-np.abs(si)**(2/e)*(c(x)-b(x)))+c(x)
        G[i]=np.stack([np.full(nth,x),cy+y,z],1)
    surf(G,m)
K=lambda v:(lambda x:v)
xs=np.concatenate([np.linspace(.0,1,20)**1.6,np.linspace(1.05,13.6,90)])
w=f([0,.25,.8,1.6,2.6,3.8,4.8,5.6,6.6,8,10,11.5,12.6,13.6],[.0,.15,.36,.60,.82,.98,1.06,1.15,1.25,1.3,1.25,1.12,.92,.70])
t=f([0,.25,.8,1.6,2.4,3.4,4.6,5.6,7,9,11,12.6,13.6],[-.16,-.07,.07,.25,.40,.56,.76,.86,.82,.72,.64,.60,.56])
b=f([0,.25,.8,1.6,2.6,3.8,5,6.5,8,10,11.5,12.6,13.6],[-.17,-.29,-.43,-.58,-.72,-.84,-.95,-1.05,-1.08,-1.0,-.84,-.68,-.62])
c=f([0,.8,2,4,6,9,13.6],[-.165,-.16,-.12,-.02,.05,.05,.0])
loft(xs,w,t,b,c,f([0,1.5,4,13.6],[1.7,1.65,1.8,2.1]),f([0,1.5,4,13.6],[1.7,1.8,2.2,2.2]),1)
# gondole delle prese d'aria, con bocca obliqua
for s in(1,-1):
    x=np.linspace(4.95,13.2,40)
    ww=f([4.95,6,7.5,9.5,11.5,13.2],[.47,.60,.72,.74,.62,.40]);cy=f([4.95,6,7.5,9.5,11.5,13.2],[1.20,1.16,1.08,1.02,1.0,.98])
    tt=f([4.95,6,7.5,9.5,11.5,13.2],[.34,.46,.55,.55,.46,.30]);bb=f([4.95,6,7.5,9.5,11.5,13.2],[-.72,-.88,-.98,-.92,-.66,-.40]);cc=K(-.02)
    G=np.zeros((len(x),52,3));th=np.linspace(0,2*np.pi,52);e=f([4.95,7,13.2],[4.5,3.2,2.6])
    for i,q in enumerate(x):
        co,si=np.cos(th),np.sin(th);E=float(e(q));y=np.sign(co)*np.abs(co)**(2/E)*ww(q);z=np.where(si>0,np.abs(si)**(2/E)*(tt(q)+.02),-np.abs(si)**(2/E)*(-.02-bb(q)))-.02
        sh=(.55*(-z-.0)*(1)+.40*(y*1))*max(0,1-(q-4.95)/1.6)  # bocca a freccia
        G[i]=np.stack([q+sh,s*(cy(q)+y),z],1)
    surf(G,1,flip=(s<0))
    L=G[0];inn=L.copy();cen=L.mean(0);inn=cen+(L-cen)*np.array([1,.90,.93]);inn[:,0]+=.05
    surf(np.stack([L,inn]),2,flip=(s<0));dp=inn.copy();dp[:,0]+=.9;dp=np.stack([inn,dp,np.tile(dp.mean(0),(52,1))]);surf(dp,3)
# superfici portanti: contorno piano con spessore
def wing(root,tip,th_r,th_t,m,z0,z1,s,n=40,k=16,plane=None):
    (lr,tr,yr),(lt,tt_,yt)=root,tip;G1=np.zeros((n,k,3));G2=G1.copy();u=np.linspace(0,1,n);c_=(1-np.cos(np.linspace(0,np.pi,k)))/2
    for i,q in enumerate(u):
        L=lr+(lt-lr)*q;R=tr+(tt_-tr)*q;y=yr+(yt-yr)*q;z=z0+(z1-z0)*q;h=(th_r+(th_t-th_r)*q)
        pr=h*2.9*(np.sqrt(c_)*.28*(1-c_)**.9+.10*c_*(1-c_));X=L+(R-L)*c_
        G1[i]=np.stack([X,np.full(k,s*y),z+pr],1);G2[i]=np.stack([X,np.full(k,s*y),z-pr*.8],1)
    surf(G1,m,flip=(s>0));surf(G2,m,flip=(s<0))
    e=np.stack([G1[-1],G2[-1]]);surf(e,m)
def fin(s):
    # derive inclinate 25 gradi
    n,k=10,14;c_=np.linspace(0,1,k);a=math.radians(25);G1=np.zeros((n,k,3));G2=G1.copy()
    for i,q in enumerate(np.linspace(0,1,n)):
        L=10.2+(11.95-10.2)*q;R=12.95+(13.35-12.95)*q;r=2.2*q;y=1.18+r*math.sin(a);z=.42+r*math.cos(a);h=.16*(1-.65*q);pr=h*2.2*np.sqrt(c_)*(1-c_)**.8*.6
        X=L+(R-L)*c_;G1[i]=np.stack([X,s*(y+pr*math.cos(a)),z-pr*math.sin(a)],1);G2[i]=np.stack([X,s*(y-pr*math.cos(a)),z+pr*math.sin(a)],1)
    surf(G1,6,flip=(s<0));surf(G2,6,flip=(s>0))
for s in(1,-1):
    wing((5.55,11.75,1.35),(6.62,11.6,1.78),.30,.30,1,.24,.20,s,8)      # raccordo ala-presa
    wing((6.62,11.6,1.75),(9.13,10.62,5.35),.34,.11,1,.20,.12,s,16)
    wing((11.95,15.35,1.28),(13.42,14.72,3.43),.20,.07,1,.02,-.02,s,12)
    x=np.linspace(11.6,14.1,14);loft(x,f([11.6,12.6,14.1],[.36,.34,.20]),f([11.6,12.6,14.1],[.30,.24,.14]),f([11.6,12.6,14.1],[-.42,-.34,-.14]),K(0.),K(3.),K(3.),1,cy=s*1.10)
    fin(s)
# ugello
nu,nv=16,151;th=np.linspace(0,2*np.pi,nv);G=np.zeros((nu,nv,3));tri=np.abs(((th/(2*np.pi)*15)%1)*2-1)
for i,q in enumerate(np.linspace(0,1,nu)):
    x_=13.3+q*(1.12+.24*tri);r_=.655-.105*q**1.5+.010*(np.abs(np.cos(th*7.5))**6)*(1-q)*0;G[i]=np.stack([x_,r_*np.cos(th),-.03+r_*np.sin(th)*.98],1)
surf(G,4);G2=G.copy();G2[...,1]*=.93;G2[...,2]=(G2[...,2]+.03)*.93-.03;surf(G2,7,flip=True)
D_=np.stack([np.stack([np.full(nv,13.55),r_*np.cos(th),-.03+r_*np.sin(th)],1) for r_ in(.60,.42,.22,.01)]);surf(D_,8)
# tettuccio
x=np.linspace(2.05,5.35,34);loft(x,f([2.05,2.5,3.2,4.1,4.9,5.35],[.05,.33,.46,.47,.38,.22]),f([2.05,2.5,3.2,3.9,4.7,5.35],[.33,.70,1.06,1.17,1.05,.86]),f([2.05,5.35],[.1,.3]),f([2.05,3,5.35],[.30,.42,.60]),K(2.05),K(2.),5)
# EOTS sotto il muso
x=np.linspace(1.15,2.0,20);loft(x,f([1.15,1.5,2.0],[.03,.20,.05]),K(-.3),f([1.15,1.5,2.0],[-.50,-.72,-.66]),K(-.42),K(2.),K(1.4),5)

import base64
V=[];N=[];Mx=[];I_=[]
for P_,m,fl in GR:
    du=np.gradient(P_,axis=0);dv=np.gradient(P_,axis=1);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-9
    a,b=P_.shape[:2]
    # normali verso l'esterno: orientate rispetto al centro della sezione
    ce=P_.mean(1,keepdims=True) if b>30 or m in(1,) and b>20 else None
    if fl: n=-n
    o=sum(len(v) for v in V);V.append(P_.reshape(-1,3));N.append(n.reshape(-1,3));Mx.append(np.full(a*b,m))
    i,j=np.meshgrid(np.arange(a-1),np.arange(b-1),indexing='ij');q=(i*b+j).ravel()+o
    I_.append(np.stack([q,q+b,q+b+1,q,q+b+1,q+1],1).ravel())
V=np.concatenate(V);N=np.concatenate(N);Mx=np.concatenate(Mx);I_=np.concatenate(I_);print('velivolo',len(V),len(I_)//3)
e=lambda a:base64.b64encode(a.tobytes()).decode()
J=dict(v=e((V*1000).round().astype(np.int16)),n=e((N*127).round().astype(np.int8)),m=e(Mx.astype(np.uint8)),i=e(I_.astype(np.uint16)))
J['l']=json.load(open('a/ln.json'));json.dump(J,open('a/f35.json','w'),separators=(',',':'));import os;print(os.path.getsize('a/f35.json')//1024,'KB')
