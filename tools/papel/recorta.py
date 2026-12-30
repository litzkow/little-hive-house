"""Recorta um elemento da pintura da capa para a página branca de dentro (desenho/<cartão>.png, fundo transparente)."""
import numpy as np, sys
from PIL import Image, ImageFilter
from rembg import new_session, remove
from scipy import ndimage as nd
D='/home/claude/papel/gpt/ct/'; S='/home/claude/papel/desenho/'
Q={'graduation-books':('CT-FORMATURA-01',(0,.32,1,1)),'get-well-tea':('CT-MELHORAS-01',(.27,.55,.9,.88)),'christmas-window':('CT-NATAL-01',(.71,.58,1,.93)),'thinking-of-you':('CT-PENSANDO-01',(0,.49,.43,.89)),'sympathy-lilies':('CT-PESAMES-01',(.27,.60,.73,.87)),'teacher-pear':('CT-PROFESSOR-01',(.6,.37,.95,.65)),'thanksgiving-pears':('CT-ACAO-DE-GRACAS-01',(0,.44,.56,.91)),'halloween-porch':('CT-HALLOWEEN-01',(.25,.6,.86,.91)),'easter-nest':('CT-PASCOA-01',(.17,.44,.93,.91)),'confirmation-dove':('CT-FE-CRISMA-01',(.05,.36,.95,.76)),'communion-chalice':('CT-FE-PRIMEIRA-COMUNHAO-01',(.42,.3,.95,.95)),'cozy-cat':('CT-PET-01',(.2,.4,1,.95)),'feast-candle':('CT-FE-DIA-DO-SANTO-01',(.02,.53,.92,.98)),'baptism-shell':('CT-FE-BATIZADO-01',(.55,.3,1,.64)),'risen-lilies':('CT-FE-PASCOA-01',(0,.42,.42,.95))}
if __name__=='__main__':
    ses=new_session('isnet-general-use')
    for k,(f,(a,b,c,d)) in Q.items():
        if sys.argv[1:] and k not in sys.argv[1:]: continue
        im=Image.open(D+f+'.png').convert('RGB'); w,h=im.size; q=im.crop((int(a*w),int(b*h),int(c*w),int(d*h)))
        r=remove(q,session=ses,post_process_mask=False); al=np.array(r)[...,3]
        l,n=nd.label(al>110); 
        if n: 
            t=nd.sum(np.ones_like(l),l,range(1,n+1)); g=1+int(np.argmax(t)); al=np.where(nd.binary_dilation(l==g,iterations=3),al,0).astype(np.uint8)
        o=np.array(q.convert('RGBA')); o[...,3]=al; r=Image.fromarray(o); r=r.crop(r.getchannel('A').point(lambda v:255*(v>20)).getbbox()); r.save(S+k+'.png'); print(k,r.size)
