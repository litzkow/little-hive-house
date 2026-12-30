"""Conserta o céu das artes do ChatGPT: a faixa clara colada numa noite vira a própria noite; a faixa escura no topo de um céu claro some."""
import numpy as np
from PIL import Image,ImageFilter
P='/home/claude/papel/gpt/mpu/MPU-%03d.png'
NOITE=[5,6,11,17,23,29,35,41,47,59,71,77,83]      # faixa rosa ou dourada em cima de noite
TOPO=[12,24,36,51,54,69,72,75,78,30,52,76]              # faixa escura no topo
def noite(im,fixo=None):
    a=np.asarray(im).astype(float); h,w,_=a.shape
    lum=a.mean(2); med=np.median(lum[:int(h*.5)],axis=1)
    claro=np.median(a[int(h*.12):int(h*.22)].reshape(-1,3),axis=0)           # a cor da faixa
    d=np.abs(np.median(a[:int(h*.55)],axis=1)-claro).sum(1); fim=int(h*.2)
    while fim<h*.5 and d[fim]<150: fim+=1
    esc=np.median(a[fim+int(h*.005):fim+int(h*.03)].reshape(-1,3),axis=0)
    ref=np.array([24,38,80.]); esc=np.array(fixo,float) if fixo else esc*.6+ref*.4 if esc.mean()<110 else ref
    v=claro-esc; t=((a-esc)@v)/(v@v); res=np.abs(a-(esc+t[...,None]*v)).sum(2)
    al=np.clip(t,0,1.15)*np.clip(1-(res-70)/80,0,1)
    y=np.arange(h)[:,None]; al=al*np.clip((fim+h*.05-y)/(h*.04),0,1)
    al=np.asarray(Image.fromarray((np.clip(al,0,1.15)/1.15*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6))).astype(float)/255*1.15
    grad=esc*(.78+.22*np.clip(y/fim,0,1))[...,None] if False else esc[None,None,:]*(.8+.2*np.clip(y/max(fim,1),0,1))[...,None]
    n=a-al[...,None]*(claro-grad); 
    return Image.fromarray(np.clip(n,0,255).astype('uint8'))
def topo(im):
    a=np.asarray(im).copy(); h=a.shape[0]; L=np.median(a[:int(h*.3)].astype(float),axis=1); ref=np.median(L[int(h*.14):int(h*.24)],axis=0)
    k=next((y for y in range(int(h*.14),0,-1) if np.abs(L[y]-ref).sum()>14),0)
    if k: k+=6; a[:k]=a[k:2*k][::-1]
    return Image.fromarray(a)
def flor(n):
    im=Image.open('/home/claude/papel/gpt/mpr/MPR-%03d.png'%n).convert('RGB')
    if n in (5,6): return noite(im,(30,42,84) if n==6 else (38,56,96))
    if n in (1,2,7,8):
        a=np.asarray(im).copy(); h=a.shape[0]; L=np.median(a.astype(float),axis=1); r=(.13,.22) if n!=8 else (.2,.26)
        ref=np.median(L[int(h*r[0]):int(h*r[1])],axis=0); k=next(y for y in range(int(h*r[0]),0,-1) if np.abs(L[y]-ref).sum()>10)+8
        p=int(h*.09); a[:k]=a[[k+(lambda d:min(d%(2*p),2*p-1-d%(2*p)))(k-1-y) for y in range(k)]]; return Image.fromarray(a)
    return im
def certo(n):
    im=Image.open(P%n).convert('RGB'); return noite(im) if n in NOITE else topo(im) if n in TOPO else im
if __name__=='__main__':
    L=NOITE+TOPO; c=Image.new('RGB',(12*170,4*600),'#ddd')
    for i,n in enumerate(L):
        x,y=(i%12)*170,(i//12)*1200
        for k,im in enumerate((Image.open(P%n).convert('RGB'),certo(n))): c.paste(im.resize((165,round(165*im.height/im.width))),(x,y+k*595))
    c.save('/tmp/ceu.png')
