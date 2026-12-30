"""Marca-páginas de três pinturas (2x2 pol. cada) e folhas de impressão por dobra e de adesivos."""
import json,pathlib,subprocess,random
from PIL import Image,ImageOps,ImageDraw,ImageFont
import numpy as np
R=pathlib.Path('/home/claude/little-hive-house'); C=json.load(open(R/'functions/catalog.json'))['designs']
L=('-pt','-es','-fr','-fil','-vi','-zh','-ko','-ru','-ar'); D=300
FORA={'_gift','bumper-stickers'}
def unicos():
    by={}
    for i in C:
        col,s=i.split('/')
        if i.endswith(L) or col in FORA: continue
        if col in('places','world') and not s.endswith('-poster'): continue
        if not (R/f'assets/art/{i}.webp').exists(): continue
        by.setdefault(col,[]).append(i)
    return by
def base(s):
    for x in('-painted','-poster','-classic'): s=s.replace(x,'')
    return s
def trios():
    out=[]
    for col,ids in unicos().items():
        g={}
        for i in ids: g.setdefault('p' if i.endswith(('-painted','-poster')) else 'c',[]).append(i)   # mesmo estilo no mesmo marcador
        for t,l in g.items():
            for k in range(0,len(l)-2,3): out.append(l[k:k+3])
    return out
def cor(ims):
    a=np.concatenate([np.asarray(i.resize((40,40))).reshape(-1,3) for i in ims]).astype(float); m=a[(a.mean(1)<130)]
    c=(m if len(m)>200 else a).mean(0); return tuple(int(v*.62+14) for v in c)
def trio(ids,escala=2):
    ims=[Image.open(R/f'assets/art/{i}.webp').convert('RGB') for i in ids]; q=D*escala
    W,H=2*q,7*q; fundo=cor(ims); im=Image.new('RGB',(W,H),(250,244,230)); m=round(.13*q); g=round(.26*q); lado=W-2*m; topo=(H-3*lado-2*g)//2
    d=ImageDraw.Draw(im)
    for n,a in enumerate(ims):
        y=topo+n*(lado+g); d.rectangle([m-escala*2,y-escala*2,m+lado+escala*2-1,y+lado+escala*2-1],fill=fundo); im.paste(a.resize((lado,lado),Image.LANCZOS),(m,y))
    return im,fundo
def sangra(im,px):
    a=np.asarray(im); b=np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)])
    if np.abs(b.astype(int)-b[0].astype(int)).max()<4: return ImageOps.expand(im,px,tuple(int(v) for v in b[0]))   # borda lisa   # continua a arte para fora do corte (espelhada), para nunca sobrar fio branco
    return Image.fromarray(np.pad(np.asarray(im),((px,px),(px,px),(0,0)),mode='reflect'))
F=str(R/'tools/fonts/')+'/'
def verso(c,escala=2,bg=(250,244,230)):
    q=D*escala; im=Image.new('RGB',(2*q,7*q),bg); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F+'PlayfairDisplay-Italic[wght].ttf',int(.31*q)); f.set_variation_by_axes([600])
    d.text((q,int(.82*q)),'books',font=f,fill=c,anchor='ms'); d.text((q,int(1.12*q)),'I loved',font=f,fill=c,anchor='ms')
    cl=tuple(int(v*.5+b*.5) for v,b in zip(c,bg))
    for i in range(14): y=int((1.6+.33*i)*q); d.rectangle([int(.34*q),y,int(1.66*q),y+escala*2],fill=cl)
    j=ImageFont.truetype(F+'JosefinSans[wght].ttf',int(.077*q)); j.set_variation_by_axes([600]); t='LITTLE HIVE HOUSE'; sp=.017*q
    w=sum(j.getlength(x)+sp for x in t)-sp; x=q-w/2
    for ch in t: d.text((x,int(6.69*q)),ch,font=j,fill=c,anchor='ls'); x+=j.getlength(ch)+sp
    return im
def folha_dobra(pares):
    """Letter em pé, tudo de um lado só. Dobra no meio (5,5 pol.). Frentes em cima, versos embaixo, à mesma distância da dobra."""
    q=D*2; P=Image.new('RGB',(int(8.5*q),11*q),'white'); d=ImageDraw.Draw(P); s=round(.125*q); x0=int(1.25*q)
    for n,(fr,vs) in enumerate(pares):
        dist=.5+n*2.45    # da dobra até a borda mais perto
        for im,y in((fr,5.5-dist-2),(vs,5.5+dist)):
            P.paste(sangra(im,s).rotate(90,expand=True),(x0-s,int(y*q)-s))
        for y in(5.5-dist-2,5.5-dist):       # guias só na frente: corta as duas camadas juntas
            yy=round(y*q)
            for a,b in((x0-s-round(.3*q),x0-s-round(.06*q)),(x0+6*q+s+round(.06*q),x0+6*q+s+round(.3*q))): d.line([a,yy,b,yy],fill=(60,60,60),width=4)
    for x in(x0,x0+6*q):
        for a,b in((.18,.42),): d.line([x,int(a*q),x,int(b*q)],fill=(60,60,60),width=4)
        d.line([x,int(5.12*q),x,int(5.36*q)],fill=(60,60,60),width=4)
    yy=int(5.5*q)
    for k in range(0,int(8.5*q),36): d.line([k,yy,k+18,yy],fill=(150,150,150),width=3)
    j=ImageFont.truetype(F+'Jost[wght].ttf',58); d.text((int(4.25*q),yy-14),'dobre aqui, para trás',font=j,fill=(150,150,150),anchor='ms')
    return P
def folha_adesivos(ids,lado=2.0,cols=4,lin=5):
    q=D*2; P=Image.new('RGB',(int(8.5*q),11*q),'white'); d=ImageDraw.Draw(P); t=round(lado*q); x0=(P.width-cols*t)//2; y0=(P.height-lin*t)//2; m=round(.07*q)
    for n,i in enumerate(ids[:cols*lin]):
        a=Image.open(R/f'assets/art/{i}.webp').convert('RGB').resize((t-2*m,t-2*m),Image.LANCZOS); P.paste(a,(x0+n%cols*t+m,y0+n//cols*t+m))
    for c in range(cols+1):
        x=x0+c*t; d.line([x,y0-round(.24*q),x,y0-round(.05*q)],fill=(60,60,60),width=4); d.line([x,y0+lin*t+round(.05*q),x,y0+lin*t+round(.24*q)],fill=(60,60,60),width=4)
    for l in range(lin+1):
        y=y0+l*t; d.line([x0-round(.1*q),y,x0-round(.03*q),y],fill=(60,60,60),width=4); d.line([x0+cols*t+round(.03*q),y,x0+cols*t+round(.1*q),y],fill=(60,60,60),width=4)
    return P
def pdf(ps,out): ps[0].save(out,save_all=True,append_images=ps[1:],resolution=D*2,quality=90)
