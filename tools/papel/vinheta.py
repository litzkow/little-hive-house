"""O desenhinho de dentro do cartão, quando a arte é uma cena: um pedaço da capa com a borda desfeita. uso: vinheta.py <slugs>"""
import sys, numpy as np, cartas as K, humor as H
from PIL import Image
for k in sys.argv[1:]:
    if k.startswith('saint'): im=Image.open(f'gpt/sq/SQ-SANTO-{H.S[k][0]}.png').convert('RGB'); w=im.width; b=(int(w*.12),0,int(w*.88),int(w*.84))
    else: im=Image.open('gpt/ct/'+K.P[k][0]+'.png').convert('RGB'); W,h=im.size; b=(0,int(h*(.34 if k in('ramadan-lantern','vaisakhi-khanda') else .42)),W,int(h*.985))
    im=im.crop(b); w,h=im.size; y,x=np.mgrid[0:h,0:w]; r=((abs((x-w/2)/(w/2))**2.6+abs((y-h/2)/(h/2))**2.6)**(1/2.6)); q=np.clip((1-r)/.22,0,1); q=q*q*(3-2*q)
    o=Image.fromarray(np.dstack([np.asarray(im),(q*255).astype(np.uint8)]),'RGBA'); o.thumbnail((900,900)); o.save(f'desenho/{k}.webp',quality=90)
