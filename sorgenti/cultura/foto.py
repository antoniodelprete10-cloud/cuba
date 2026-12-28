# ritagli delle foto delle opere e degli autori, in webp dentro la pagina
from PIL import Image
import base64,io
def b64(im,q=78):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
# centro e scala del ritaglio: (cx, cy, frazione della larghezza)
C={'a1':(.5,.55,1),'a2':(.5,.42,1),'a4':(.55,.3,.8),'a7':(.5,.52,1),'b1':(.5,.45,.8),'b2':(.62,.5,.76),'b3':(.55,.42,.6),'b4':(.42,.5,.8),'b5':(.52,.55,1),'b7':(.5,.42,1),'a3s':(.6,.5,.75),'a5':(.47,.31,.96),'a6':(.55,.3,1),'b6':(.5,.38,.9),'b8':(.5,.55,.55)}
def opera(k,w,h):
    im=Image.open(f'img/{k}-o.png').convert('RGB');W,H=im.size;cx,cy,f=C[k];a=W*f;b=a*h/w
    if b>H:b=H;a=b*w/h
    x=min(max(cx*W-a/2,0),W-a);y=min(max(cy*H-b/2,0),H-b)
    return b64(im.crop((int(x),int(y),int(x+a),int(y+b))).resize((w*2,h*2),Image.LANCZOS))
def copertina(k,h):
    im=Image.open(f'img/{k}-c.png').convert('RGB');w=h*im.size[0]/im.size[1];r=min(1,h*2.4/im.size[1]);im=im.resize((int(im.size[0]*r),int(im.size[1]*r)),Image.LANCZOS)
    p=im.resize((9,9)).getpixel((0,4));return b64(im,86),w,'#%02x%02x%02x'%tuple(int(v*.62) for v in p)
def autore(k,h):
    im=Image.open(f'img/{k}-a.png');im.thumbnail((9999,int(h*2.2)),Image.LANCZOS);return b64(im,82),im.size[0]/im.size[1]*h
