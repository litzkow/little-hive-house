"""Prepara cartões novos (slugs): desenho pequeno de dentro (usa o -DESENHO do ChatGPT ou recorta com rembg) e a cor escura da frase de dentro."""
import sys,colorsys,re,pathlib
import numpy as np
from PIL import Image
import novos as V
ses=None
for s in sys.argv[1:]:
    b='gpt/ct/CT-'+V.P[s][0]; d=pathlib.Path(b+'-DESENHO.png')
    if d.exists():
        im=Image.open(d).convert('RGBA')
        if im.getchannel('A').getextrema()[0]>200:   # veio com fundo branco
            a=np.asarray(im.convert('RGB')).astype(int); m=255-a.min(2); im.putalpha(Image.fromarray(np.clip((m-6)*12,0,255).astype(np.uint8)))
    else:
        from rembg import remove,new_session
        ses=ses or new_session('isnet-general-use'); im=remove(Image.open(b+'.png').convert('RGB'),session=ses)
    im=im.crop(im.getchannel('A').point(lambda v:255 if v>60 else 0).getbbox()); im.thumbnail((900,900)); im.save(f'desenho/{s}.webp',quality=90)
    c=V.P[s][5].lstrip('#'); L=sum(int(c[i:i+2],16)*w for i,w in((0,.3),(2,.59),(4,.11)))
    if L>120:
        a=np.asarray(Image.open(b+'.png').convert('RGB').resize((100,140)))[2:40].reshape(-1,3); r,g,bb=np.median(a,0)/255
        h,l,t=colorsys.rgb_to_hls(r,g,bb); x='#%02x%02x%02x'%tuple(int(q*255) for q in colorsys.hls_to_rgb(h,min(l,.27),min(max(t,.3),.75)))
        f=open('novos.py').read(); 
        if s not in V.DENTRO: open('novos.py','w').write(re.sub(r"\nDENTRO=\{",f"\nDENTRO={{'{s}': '{x}',\n ",f,1))
