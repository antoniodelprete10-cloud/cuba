import cv2,numpy as np,os
from PIL import Image
from rembg import remove,new_session
from scontorna_f import AUT,ap
CR={'a6':(0,.28,.5,1),'a6-2':(.52,.05,.9,1)}
# ritocchi a mano, coordinate in frazioni della foto: (aggiungi, togli)
R={'a2':([[(.60,.30),(.80,.31),(.90,.345),(1,.42),(1,.45),(.955,.475),(.96,.505),(.90,.53),(.875,.575),(.862,.66),(.845,.695),(.80,.715),(.775,.695),(.735,.655),(.715,.60),(.725,.545),(.755,.50),(.70,.47)]],[[(.775,.72),(1,.52),(1,1),(.76,1),(.752,.78)]]),
 'b7':([],[[(.22,.955),(.44,.95),(.44,1),(.22,1)],[(0,.6),(.016,.6),(.016,.85),(0,.85)]]),
 'a6-2':([],[[(0,.68),(.14,.68),(.14,.78),(0,.78)]])}
ses={}
def m(im,k,n):
    p=f'img/{k}-{n[:4]}.png'
    if not os.path.exists(p):
        if n not in ses:ses.clear();ses[n]=new_session(n)
        remove(im,session=ses[n],only_mask=True).save(p)
    return cv2.imread(p,0)
src={}
for k in AUT:
    if k=='b6':continue
    im=ap(AUT[k],2400);w,h=im.size
    if k in CR:c=CR[k];im=im.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)))
    im.thumbnail((1300,1300),Image.LANCZOS);src[k]=im
for n in('u2net_human_seg','isnet-general-use'):
    for k,im in src.items():m(im,k,n)
for k,im in src.items():
    a,b=m(im,k,'u2net_human_seg'),m(im,k,'isnet-general-use');M=b if k in('a3','a7','b7') else np.maximum(a,b)
    H,W=M.shape;S=(M>128).astype('uint8');add,sub=R.get(k,([],[]))
    P=lambda q:np.array([(x*W,y*H) for x,y in q],'int32')
    for q in add:cv2.fillPoly(S,[P(q)],1)
    for q in sub:cv2.fillPoly(S,[P(q)],0)
    S=cv2.morphologyEx(S,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))
    c,_=cv2.findContours(S,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=cv2.contourArea)
    S=np.zeros_like(S);cv2.drawContours(S,[c],-1,255,-1)            # solo il profilo esterno: dentro è pieno
    S=cv2.copyMakeBorder(S,4,4,4,4,cv2.BORDER_REPLICATE);S=cv2.erode(S,cv2.getStructuringElement(2,(5,5)));S=cv2.GaussianBlur(S,(0,0),1.3)[4:-4,4:-4]
    o=im.convert('RGBA');o.putalpha(Image.fromarray(S));bb=Image.fromarray(S).point(lambda v:255*(v>40)).getbbox();o.crop(bb).save(f'img/{k}-a.png')
# Celia Cruz: la foto è già su nero, si toglie solo il nero attorno al profilo
im=ap(AUT['b6'],1300);g=cv2.GaussianBlur(np.array(im.convert('L')),(0,0),1);H,W=g.shape
S=(g>16).astype('uint8');cv2.fillPoly(S,[np.array([(270,70),(290,55),(335,55),(368,120),(368,170),(300,190),(255,205),(225,215),(222,160),(262,110)],'int32')],1)
S=cv2.morphologyEx(S,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(13,13)));c,_=cv2.findContours(S,cv2.RETR_EXTERNAL,2);c=max(c,key=cv2.contourArea)
S=np.zeros_like(S);cv2.drawContours(S,[c],-1,255,-1);S=cv2.GaussianBlur(S,(0,0),1);o=im.convert('RGBA');o.putalpha(Image.fromarray(S));o.crop(Image.fromarray(S).point(lambda v:255*(v>40)).getbbox()).save('img/b6-a.png')
W=Image.new('RGB',(6*330,2*420),(0,210,90))
for i,k in enumerate(AUT):
    r=Image.open(f'img/{k}-a.png');print(k,r.size,end=' ');r.thumbnail((322,412));W.paste(r,(i%6*330,i//6*420),r)
W.save('sc.png')
