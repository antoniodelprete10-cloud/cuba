import json,math,numpy as np,cv2
# limite delle 12 miglia: distanza dalla costa di Cuba (Natural Earth), approssimato
import os;os.chdir('/home/claude/cuba');import sys;sys.path.insert(0,'.')
from kit import *
import inspect,re

GEO=json.load(open('c10m.json'));cu=[f for f in GEO if f['n']=='Cuba'][0];k=4.;W_,H_=int(900*k/4),int(700*k/4)
P=Az(-81.8,22.9,450,350,1000,1000.)   # 1 px = 1 km
im=np.zeros((2800,3600),np.uint8)
for p in cu['p']:
    q=np.array([P(*z) for z in p[0]])*4;cv2.fillPoly(im,[np.round(q).astype(np.int32)],1)
d=cv2.distanceTransform(1-im,cv2.DIST_L2,5)/4;m=(d<22.22).astype(np.uint8);cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(cs,key=cv2.contourArea)[:,0,:]/4.
c=cv2.approxPolyDP((c*4).astype(np.int32).reshape(-1,1,2),2,True)[:,0,:]/4.
out=[]
for x,y in c:
    dx,dy=x-450,350-y;r=math.hypot(dx,dy)/6371;th=math.atan2(dx,dy);p0=math.radians(22.9);la=math.asin(math.sin(p0)*math.cos(r)+math.cos(p0)*math.sin(r)*math.cos(th));lo=math.radians(-81.8)+math.atan2(math.sin(th)*math.sin(r)*math.cos(p0),math.cos(r)-math.sin(p0)*math.sin(la))
    out.append((round(math.degrees(lo),4),round(math.degrees(la),4)))
out=[p for p in out]
json.dump(out,open('/home/claude/viaggio/a/dodici.json','w'));print(len(out));n=[p for p in out if -82.9<p[0]<-81.5 and p[1]>22.9];print('nord Avana',[p for p in n][:40])
hv=lambda a,b:2*6371*math.asin(math.sqrt(math.sin(math.radians(b[1]-a[1])/2)**2+math.cos(math.radians(a[1]))*math.cos(math.radians(b[1]))*math.sin(math.radians(b[0]-a[0])/2)**2))
print('Homestead-Avana',hv((-80.3836,25.4886),(-82.335,23.1436)))
