from PIL import Image,ImageOps,ImageFilter
import numpy as np,sys
U='/mnt/user-data/uploads/'
AUT={'a1':'a3924756-image.jpg','a2':'ee54c690-image.jpg','a3':'bb6dc9a3-image.jpg','a6':'541ad593-image.jpg','a6-2':'95e6ffa9-image.jpg','a6-3':'b506c04e-image.jpg','a7':'0612df6b-image.jpg','b6':'b0dc6167-image.jpg','b7':'8983d0c4-image.jpg','b8':'bb5d6ff2-image.jpg','b8-2':'50287a6d-image.jpg'}
OP={'a1':'d6a0bd40-image.jpg','a2':'a38f6eb5-image.jpg','a3':'a2945114-image.png','a3s':'cc93291d-image.jpg','a4':'90ce173b-image.jpg','a5':'6361ff86-image.jpg','a6':'b2b1574d-image.jpg','a7':'25a20865-image.jpg','b1':'cfdab8ad-image.jpg','b2':'b2716597-image.jpg','b3':'e47af472-image.jpg','b4':'327e744a-image.jpg','b5':'11e80c61-image.jpg','b6':'a3535bfc-image.jpg','b7':'745f9b35-image.jpg','b8':'a238013f-image.png'}
def ap(f,m):
    im=ImageOps.exif_transpose(Image.open(U+f)).convert('RGB');im.thumbnail((m,m),Image.LANCZOS);return im
