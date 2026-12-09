# Site duotone for report photos: duo.py <src dir> <slug> key=filename-prefix ...  (c* -> 1400x840, l* -> 720x560)
import sys,os,shutil
from PIL import Image, ImageOps
import numpy as np
src,slug=sys.argv[1],sys.argv[2]; out=f'research/{slug}/img/'; os.makedirs(out,exist_ok=True)
stops=[(0,(0x1C,0x0A,0x45)),(0.45,(86,66,160)),(0.8,(190,176,240)),(1,(245,242,255))]
def duo(im):
    g=np.asarray(ImageOps.autocontrast(im.convert('L'),cutoff=1)).astype(float)/255
    xs=[s[0] for s in stops]; o=np.stack([np.interp(g,xs,[s[1][c] for s in stops]) for c in range(3)],-1)
    return Image.fromarray(o.astype('uint8'))
M=dict(a.split('=') for a in sys.argv[3:])
for k,p in M.items():
    f=[x for x in sorted(os.listdir(src)) if x.startswith(p)][0]
    im=Image.open(os.path.join(src,f)).convert('RGB'); size=(1400,840) if k[0]=='c' else (720,560)
    duo(ImageOps.fit(im,size,Image.LANCZOS,centering=(0.5,0.4))).save(out+k+'.webp',quality=82)
for n in ('mega2','phone2','coins2','drone'): shutil.copy('research/salesforce-video-marketing-strategy/img/'+n+'.webp',out)
W=Image.new('RGB',(1400,1160),'white')
for i,k in enumerate(M):
    t=Image.open(out+k+'.webp'); t.thumbnail((340,280)); W.paste(t,(i%4*350,i//4*290))
W.save(f'/tmp/{slug[:3]}_sheet.jpg',quality=80)
