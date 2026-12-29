import sys,os,glob,json,math,base64
sys.path.insert(0,'/home/claude/avana/tondo');cwd=os.getcwd();os.chdir('/home/claude/avana/tondo')
import city as C
from city import *
os.chdir(cwd);OFF=np.load('/home/claude/avana/off.npy');U_ind=U('ind')|(cv2.dilate(U('ind').astype(np.uint8),np.ones((41,41)))>0)
D='/tmp/claude-tool-results/62ef5988-0240-5887-8d6b-dfab091cc686/'
im=lambda k:cv2.imread(glob.glob(D+f'*{k}*')[0])
def webp(n,a,q=82): cv2.imwrite(f'a/{n}.webp',a,[cv2.IMWRITE_WEBP_QUALITY,q]);print(n,a.shape,os.path.getsize(f'a/{n}.webp')//1024,'KB')
def luce(a,g=.72,s=1.12,k=1.06):   # schiarisce le riprese, molto scure
    f=(a.astype(np.float32)/255)**g*k;m=f.mean(2,keepdims=True);return (np.clip(m+(f-m)*s,0,1)*255).astype(np.uint8)
# --- mondo e regione (Nasa Blue Marble)
q=[im(x) for x in('fo9p66','vby7rg','4b7acf','7wea60')];q=[a[:776,:1552] for a in q]
w=np.vstack([np.hstack(q[:2]),np.hstack(q[2:])]);webp('mondo',luce(w,.74),80)
r=np.vstack([im('r7txyk')[:776,:1552],im('rgf7v3')[:776,:1552]]);r=luce(r,.74)
webp('regione',r,84)                                     # 3857: -9700000..-8500000, 2300000..3500000
# --- Sentinel-2: costa dell'Avana (140 km) e citta' (20 km)
def sent(a):
    a=a.astype(np.float32);b,g_,r_=a[...,0],a[...,1],a[...,2]
    acqua=((b>g_+6)&(b>r_+8)&(a.sum(2)<215)).astype(np.uint8)
    acqua=cv2.morphologyEx(acqua,cv2.MORPH_OPEN,np.ones((3,3)));n,cc,st,_=cv2.connectedComponentsWithStats(acqua);gr=np.zeros_like(acqua)
    for i in range(1,n):
        if st[i,4]>400: gr[cc==i]=1
    return gr
def patch(n,a,q=84):
    gr=sent(a);col=luce(a,.78,1.18,1.0).astype(np.float32);ma=np.array([92,50,20],np.float32)  # mare uniforme, senza giunte tra i passaggi
    m=cv2.GaussianBlur(gr.astype(np.float32),(0,0),1.6)[...,None];col=col*(1-m)+ma*m
    h,w_=a.shape[:2];X,Y=np.meshgrid(np.linspace(0,1,w_),np.linspace(0,1,h));e=np.minimum(np.minimum(X,1-X)*w_/h,np.minimum(Y,1-Y));al=np.clip(e/.2,0,1);al=al*al*(3-2*al)
    webp(n,np.dstack([col,al*255]).astype(np.uint8),q);return gr
patch('costa',im('fr3s66')[:776,:1552])                  # -9237000..-9097000, 2602000..2672000
cit=np.vstack([im('dtpcja')[:776,:1552],im('simppw')[:776,:1552]]);patch('area',cit,q=86) # -9175000..-9155000, 2637500..2657500
# --- suolo della baia: Sentinel per i colori, OpenStreetMap per il disegno
s2=im('eiafga')[:886,:1360];s2=cv2.resize(s2,(W,H),interpolation=cv2.INTER_CUBIC);sl=luce(s2,.62,1.2,1.12).astype(np.float32)
rng=np.random.RandomState(2)
def rum(s,a): 
    k_=max(1,int(s/2));n=rng.randn(H//k_+2,W//k_+2).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),1.1);n=cv2.resize(n,(W,H),interpolation=cv2.INTER_LINEAR);return a*n/n.std()
opn=lambda m,n=3: cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((n,n)));cl=lambda m,n=3: cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((n,n)))
soft=lambda m,s_=1.6: cv2.GaussianBlur(m.astype(np.float32),(0,0),s_)
land=(1-water).astype(np.uint8);col=sl*.55+np.array([128,146,154],np.float32)*.45
def met(m,bgr,mix,n1=5,n2=5,s_=1.6):
    global col
    a=soft(m,s_)[...,None];t=np.array(bgr,np.float32)*(1-mix)+sl*mix+(rum(3,n1)+rum(14,n2))[...,None];col=col*(1-a)+t*a
met(U('land'),(142,160,170),.45,7,8);met(U('res'),(138,150,158),.40,8,6);met(U('ind'),(138,148,152),.40,7,8);met(U('mil','edu','park'),(134,152,156),.45,6,6)
met(opn(cl(U('grass','marsh'),9),5),(62,118,100),.35,11,13);met(opn(cl(U('pit'),7),5),(72,132,96),.2,5,5);wd=opn(cl(U('wood'),13),7)&land;met(wd,(40,82,58),.25,11,12)
rd=opn(cl(U('road')&(land>0),9),5);met(rd,(112,114,116),.12,4,4,1.1)
eg=cv2.morphologyEx(rd,cv2.MORPH_GRADIENT,np.ones((3,3)));col*= (1-.10*soft(eg,.8)[...,None])
# edifici: tinta reale dei tetti, altezze stimate
rs=np.random.RandomState(4)
def ht(b,x,y):
    a=b['a'];r_=rs.rand()
    if b['k']=='tank': return 12.
    if 640<x<800 and 1085<y<1240 and a>300: return 16.
    if x<1720 and y>1500 or x<1300: return 12+4*r_ if a<700 else 15+4*r_
    if 2470<x<3330 and 1590<y<2140: return 5+3*r_ if a<250 else(8+3*r_ if a<1400 else 13.)
    if x>1500 and y>2150: return 6+4*r_ if a<700 else 10.
    return 4+3*r_ if a<260 else 8+4*r_
dw=cv2.distanceTransform(land,cv2.DIST_L2,5);O=(2748.,1859.);pts=[];rec=[];bm=np.zeros((H,W),np.uint8);sh=np.zeros((H,W),np.uint8);SX,SY=.92,-.42
# --- immagine di riferimento della redazione: georeferenziata sulle darsene e sull'officina grande
RI=cv2.imread('/mnt/user-data/uploads/dd345edd-image.png')[:,:,:3]
_s=math.sin(math.radians(23.1435));_N=256*2**17;_c=np.array([(-82.3315+180)/360*_N-OFF[0],(.5-math.log((1+_s)/(1-_s))/(4*math.pi))*_N-OFF[1]])
z18=lambda q:(np.array(q,float)-[740,427.5])/2+_c
A_=np.float32([(445,246),(494,246),(527,250),(592,250),(517,170),(608,170),(608,213),(517,213)]);B_=np.float32([z18(q) for q in[(486,390),(621,391),(714,396),(894,399),(682,188),(910,194),(907,303),(679,298)]])
AF,_=cv2.estimateAffinePartial2D(A_,B_);er=np.hypot(*(cv2.transform(A_[None],AF)[0]-B_).T);print('scarto medio m',round(er.mean()*M,1),'scala m/px',round(np.hypot(AF[0,0],AF[1,0])*M,3))
bb,gg,rr=[RI[...,i].astype(int) for i in range(3)];rosso=((rr-np.maximum(bb,gg))>98).astype(np.uint8);rosso[:120]=0;rosso[262:]=0;rosso[:,:305]=0;rosso[:,412:]=0;cv2.circle(rosso,(368,197),11,0,-1)
rosso=cv2.morphologyEx(rosso,cv2.MORPH_CLOSE,np.ones((3,3)));cs_,_=cv2.findContours(rosso,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);RM=np.zeros(rosso.shape,np.uint8);cv2.drawContours(RM,[c for c in cs_ if cv2.contourArea(c)>60],-1,1,-1);print('capannoni in rosso',sum(cv2.contourArea(c)>60 for c in cs_))
CAPP=[np.float32([(300+x/4,120+y/4) for x,y in q]) for q in([(55,45),(185,38),(197,200),(70,205)],[(200,62),(378,40),(382,108),(208,128)],[(248,138),(425,122),(428,165),(250,190)],[(257,205),(388,195),(392,258),(262,270)],[(262,300),(395,290),(396,355),(265,362)],[(322,385),(392,378),(395,420),(320,426)],[(85,230),(195,220),(197,255),(88,265)],[(85,285),(215,275),(220,395),(90,402)],[(85,428),(210,418),(220,548),(90,545)])]
RM[:]=0
for q in CAPP: cv2.fillPoly(RM,[q.round().astype(np.int32)],1)
RMm=cv2.warpAffine(RM,AF,(W,H),flags=cv2.INTER_LINEAR);RIm=cv2.warpAffine(RI,AF,(W,H),flags=cv2.INTER_AREA);RIv=cv2.warpAffine(np.ones(RI.shape[:2],np.uint8),AF,(W,H));CEN_=cv2.transform(np.float32([[[368,197]]]),AF)[0,0];print('centro',CEN_,ll(*CEN_) if 'll' in globals() else '')
vie=set();scelti=[]
for b in B:
    p=np.array(b['p']);x,y=p.mean(0);
    if not(4<x<W-4 and 4<y<H-4) or len(p)>40: continue
    dd=dw[int(y),int(x)]
    if x>3930 and y>2760: continue
    if (x>800 and y<960 and dd<150 and x<3000) or (x<600 and y<1800 and dd<50) or land[int(y),int(x)]==0: continue
    if b['a']>150 and b['k']=='poly' and x<1760 and y>1450:
        q=cv2.approxPolyDP(p.astype(np.float32),2.2,True)[:,0,:]
        if len(q)>3: p=q.astype(float)
    if cv2.contourArea(p.astype(np.float32),True)<0: p=p[::-1]
    h=ht(b,x,y);ip=np.round(p).astype(np.int32);x0,y0=ip.min(0).clip(0);x1,y1=ip.max(0)+1;m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(m,[ip-[x0,y0]],1)
    cc=sl[y0:y1,x0:x1][:m.shape[0],:m.shape[1]];m=m[:cc.shape[0],:cc.shape[1]];t=cc[m>0].mean(0) if m.any() else sl[int(y),int(x)]
    k_=3 if b['k']=='tank' else 2 if U_ind[int(y),int(x)] else 0 if (x<1760 and y>1450) else 1 if True else 1
    lum=t.mean();t=lum+(t-lum)*1.7;t=t*rs.uniform(.86,1.16)+rs.uniform(-9,9,3)
    if k_==3: t=np.array([222,226,228])-rs.uniform(0,22)
    elif k_==0 and rs.rand()<.30: t=t*.55+np.array([84,112,178])*.45      # coppi
    elif rs.rand()<.18: t=t*.5+np.array([205,208,210])*.5
    t=np.clip(t*1.10,40,242);mk_=RMm[y0:y1,x0:x1][:m.shape[0],:m.shape[1]];in_=int(mk_[m>0].mean()>.30) if m.any() else 0
    if m.any() and mk_[m>0].mean()>.15: scelti.append(round(float(b['a']*M*M)));continue   # al loro posto i capannoni ricavati dalla mappa
    z0=hz(x,y)*M;e=(p[:,0]-O[0])*M;n_=-(p[:,1]-O[1])*M
    rec.append([len(p),int(h*10),int(round((z0+2.0)*10)),int(t[2]),int(t[1]),int(t[0]),k_,int(in_)]);pts+=np.round(np.stack([e,n_],1)*5).astype(int).ravel().tolist()
    cv2.fillPoly(bm,[ip],1);qq=p+np.array([SX,SY])*h/M*.95
    for i in range(len(p)): cv2.fillConvexPoly(sh,cv2.convexHull(np.round(np.vstack([p[[i,(i+1)%len(p)]],qq[[i,(i+1)%len(p)]]])).astype(np.int32)),1)
print('scelti',scelti);print('edifici',len(rec),'punti',len(pts)//2)
# --- alberi
tr=[];cell=set();ys,xs=np.where(cv2.erode(wd,np.ones((5,5))));
for i in rs.permutation(len(ys))[:60000]:
    x,y=xs[i],ys[i];c_=(x//11,y//11)
    if c_ in cell or bm[y,x]: continue
    cell.add(c_);tr.append((x,y,3.6+3*rs.rand()))
    if len(tr)>=6500: break
gm=cv2.erode(opn(cl(U('grass','park','res'),7),5)&land&(1-cv2.dilate(bm,np.ones((5,5))))&(1-cv2.dilate(rd,np.ones((3,3)))),np.ones((3,3)));ys,xs=np.where(gm)
for i in rs.permutation(len(ys))[:30000]:
    x,y=xs[i],ys[i];c_=(x//22,y//22)
    if c_ in cell: continue
    cell.add(c_);tr.append((x,y,2.4+2.4*rs.rand()))
    if len(tr)>=11000: break
tr=[t for t in tr if not(t[0]>3930 and t[1]>2760)]
for x,y,r_ in tr: cv2.ellipse(sh,(int(x+r_*1.1),int(y-r_*.5)),(int(r_*1.1),int(r_*.8)),0,0,360,1,-1)
ta=np.array([[(x-O[0])*M*5,-(y-O[1])*M*5,(hz(x,y)*M+2)*10,r_*M*20] for x,y,r_ in tr]).round().astype(np.int16)
# ombre e occlusione cotte nel suolo, rilievo
ao=cv2.GaussianBlur(cv2.dilate(bm,np.ones((3,3))).astype(np.float32),(0,0),6);col*=(1-.30*np.clip(ao*1.4,0,1))[...,None]
col*=(1-.50*soft(sh&land,.9))[...,None]
gy,gx=np.gradient(cv2.GaussianBlur(C.HF,(0,0),4)/k);hs=cv2.resize((gx*.75-gy*.35).astype(np.float32),(W,H));col*=np.clip(1+hs*.55,.72,1.25)[...,None]
# bagnasciuga e banchine piu' chiari
bq=soft((dw<5)&(land>0),1.2);col=col*(1-.35*bq[...,None])+np.array([176,190,196])*.35*bq[...,None]
X,Y=np.meshgrid(np.arange(W),np.arange(H));e=np.minimum(np.minimum(X,W-1-X),np.minimum(Y,H-1-Y));al=np.clip(e/260,0,1);al=al*al*(3-2*al)
ma_=np.ones((H,W),np.uint8);ma_[2790:,3985:]=0;al=al*np.clip(cv2.distanceTransform(ma_,cv2.DIST_L2,5)/160,0,1)   # riquadro non cartografato
a=cv2.GaussianBlur(land.astype(np.float32),(0,0),.7)*al
sc=(4096,int(4096*H/W));tex=np.dstack([np.clip(col,0,255),a*255]).astype(np.uint8);webp('suolo',cv2.resize(tex,sc,interpolation=cv2.INTER_AREA),80)
# distanza dalla riva per l'acqua (chiarisce i bassi fondali)
dd=np.clip(cv2.distanceTransform(water,cv2.DIST_L2,5)/90,0,1);cv2.imwrite('a/riva.webp',cv2.resize(np.dstack([(al*255),(dd*255),(dd*255)]).astype(np.uint8),(1024,int(1024*H/W)),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,70])
# banchine: profilo di costa
cs,_=cv2.findContours(land,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);co=[]
for c in cs:
    if cv2.contourArea(c)<60: continue
    p=cv2.approxPolyDP(c,.8,True)[:,0,:]
    if len(p)>2: co.append(np.round(np.stack([(p[:,0]-O[0])*M*5,-(p[:,1]-O[1])*M*5],1)).astype(int).ravel().tolist())
gw,gh=270,176;G=np.array([[hz(i*(W-1)/(gw-1),j*(H-1)/(gh-1))*M for i in range(gw)] for j in range(gh)])
cg=lambda R_,n:[(CEN_[0]+R_/M*math.cos(a),CEN_[1]+R_/M*math.sin(a)) for a in np.linspace(0,2*math.pi,n)]
E_=lambda x,y,z:[round(float((x-O[0])*M),1),round(float(-(y-O[1])*M),1),round(float(z),1)]
per=[E_(x,y,hz(x,y)*M+2) for x,y in cg(100,73)[:-1]]
def archi(R_):   # solo i tratti sull'acqua, compresi tra terra e terra
    o=[];cur=[]
    for x,y in cg(R_,721):
        w_=0<=x<W and 0<=y<H and dw[int(y),int(x)]==0 and not(x<900 and y<1500)
        if w_: cur.append(E_(x,y,.5))
        else:
            if len(cur)>3:o.append(cur)
            cur=[]
    if len(cur)>3:o.append(cur)
    return o
cap=[]
for q in CAPP:
    k_=cv2.transform(q[None],AF)[0];z_=max(hz(x,y) for x,y in k_)*M;cap.append([E_(x,y,z_) for x,y in k_])
eti={n:E_(*nyt([(a,b)])[0],8) for n,a,b in(('cantiere',610,322),('installazione',452,398),('darsena1',569,450),('darsena2',661,450))} if False else {}
# --- infografica Withub su dati del New York Times: simboli e perimetro
MI=np.load('a_inf.npy');nyt=lambda q:cv2.transform(cv2.transform(np.float32([q]),MI),AF)[0]
colp=[E_(x,y,hz(x,y)*M+9) for x,y in nyt([(483,228),(394,254),(386,279),(402,341),(425.5,336),(443.5,336),(334,405),(352,402)])]
armi=[E_(x,y,hz(x,y)*M+9) for x,y in nyt([(410,254),(429.5,318),(434,350)])]
PER_=[(38,517),(48,626),(53,625),(54,620),(62,618),(59,549),(163,526),(172,597),(180,596),(174,523),(210,515),(218,510),(224,523),(240,520),(247,590),(253,588),(253,581),(260,581),(251,515),(257,506),(290,502),(320,489),(349,479),(352,466),(358,462),(384,462),(386,511),(395,515),(376,574),(383,576),(401,514),(412,515),(425,523),(427,534),(414,578),(421,580),(438,534),(450,532),(464,536),(467,544),(481,545),(484,587),(492,587),(490,543),(500,542),(508,524),(516,518),(524,520),(530,525),(533,536),(531,562),(527,564),(527,585),(544,584),(544,377),(593,377),(594,537),(602,537),(603,504),(619,505),(620,515),(626,536),(631,536),(628,379),(693,380),(697,532),(786,534),(770,267),(516,262),(516,182),(495,171),(470,171),(440,175),(415,184),(395,197),(378,217),(362,245),(350,285),(342,325),(326,360),(306,395),(285,420),(250,445),(180,467)]
# verso terra vale il tracciato dell'infografica, verso il mare la costa della mappa: cosi' il perimetro segue moli e banchine
TERRA=[(786,534),(770,267),(516,262),(516,182),(495,171),(470,171),(440,175),(415,184),(395,197),(378,217),(362,245),(350,285),(342,325),(326,360),(306,395),(285,420),(250,445),(180,467),(38,517)]
zona_=np.zeros((H,W),np.uint8);cv2.fillPoly(zona_,[np.round(nyt([(792,640)]+TERRA+[(26,522),(26,640)])*8).astype(np.int32)],1,shift=3);zona_&=land.astype(np.uint8)
nc,lb,stt,_=cv2.connectedComponentsWithStats(zona_);zona_=(lb==1+stt[1:,4].argmax()).astype(np.uint8)
zona_=cv2.morphologyEx(zona_,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));cz,_=cv2.findContours(zona_,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cz=max(cz,key=cv2.contourArea);cz=cv2.approxPolyDP(cz,1.8,True)[:,0].astype(float)
print('perimetro',len(cz),'punti, M',M);peri=[E_(x,y,hz(x,y)*M+2.5) for x,y in cz]
_v=cv2.cvtColor((land>0).astype(np.uint8)*150,cv2.COLOR_GRAY2BGR);cv2.polylines(_v,[np.round(cz).astype(np.int32)],True,(0,255,255),3);cv2.polylines(_v,[np.round(nyt(PER_)).astype(np.int32)],True,(0,0,255),1);_x,_y=cz.min(0).astype(int)-60;_X,_Y=cz.max(0).astype(int)+60;cv2.imwrite('zp.png',_v[max(0,_y):_Y,max(0,_x):_X])
eti={n:E_(*nyt([(a,b)])[0],8) for n,a,b in(('cantiere',640,322),('installazione',452,418),('darsena1',569,450),('darsena2',661,450))}
AR_={str(R_):archi(R_) for R_ in(250,500,1000)};print('archi',{k_:[len(a) for a in v] for k_,v in AR_.items()})
b64=lambda a_:base64.b64encode(np.asarray(a_).tobytes()).decode()
def ll(px,py):
    N_=256*2**17;X_=px+OFF[0];Y_=py+OFF[1];return X_/N_*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*Y_/N_))))
json.dump(dict(O=O,ll=ll(*O),M=M,W=W,H=H,est=[-9168767.44,2647433.56,-9162338.37,2651618.49],gw=gw,gh=gh,G=b64((G*10).round().astype(np.int16)),rec=b64(np.array(rec,np.int16)),pts=b64(np.array(pts,np.int16)),alb=b64(ta),coste=co,per=per,archi=AR_,cap=cap,eti=eti,colp=colp,armi=armi,peri=peri,cen=E_(*CEN_,hz(*CEN_)*M+2)),open('a/baia.json','w'),separators=(',',':'))
print('origine',ll(*O),os.path.getsize('a/baia.json')//1024,'KB','alberi',len(tr))
