"""Santos nos marca-páginas (MPS) e nos adesivos (SQ-SANTO), nas 10 línguas. Os nomes estão em humor.py (S e MP)."""
import html,pathlib
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import lote10, lote11, lote12, humor as H, linguas as G, arte as A
D=pathlib.Path('/home/claude/papel/gpt'); LG=H.LG; ORA=H.ORA.split('|')
def fundo(s):
    f=D/f'{H.MP[s][0]}-2x7.png'
    if not f.exists():
        im=Image.open(D/f'mps/{H.MP[s][0]}.png').convert('RGB'); w,h=im.size; nw=round(h*2/7); im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h)) if nw<=w else im; im.resize((900,3150),Image.LANCZOS).save(f)
    return f
def cabe(t,x,y,w,h,l,c,mx=0,cl='cabe'):
    f=G.FON.get(l,'play'); return f'<g class="{cl}" {f"data-max={chr(34)}{mx}{chr(34)}" if mx else ""} data-w="{w}" data-h="{h}" data-x="{x}" data-y="{y}" data-l="{l}" data-t="{html.escape(t)}" font-family="{f}" font-style="{"italic" if f=="play" else "normal"}" font-weight="{600 if f=="play" else 700}" fill="{c}" text-anchor="middle"></g>'
def marca(s,l,texto=True):
    _,t,y,c,placa=H.MP[s]; n=t.split('|')[LG.index(l)]; o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 2100" width="100%" height="100%" style="display:block"><image href="file://{fundo(s)}" width="600" height="2100" preserveAspectRatio="none"/>'
    if placa: o+=f'<rect x="50" y="{y-150}" width="500" height="290" rx="14" fill="{placa}"/><rect x="64" y="{y-136}" width="472" height="262" rx="8" fill="none" stroke="{c}" stroke-width="2.5" opacity=".6"/>'
    if texto: o+=cabe(n,300,y-34,440 if placa else 470,150,l,c)+cabe((lote12.ORA[s].split('|') if s in lote12.ORA else ORA)[LG.index(l)],300,y+80,400,60,l,c,44)
    return o+'</svg>'
def verso(s,l):
    im=Image.open(fundo(s)).resize((1,7)); p=[im.getpixel((0,i)) for i in range(7)]; c=H.MP[s][3]; esc=c if sum(int(c[i:i+2],16) for i in(1,3,5))<380 else '#1a2450'; r=lambda q,k:'#%02x%02x%02x'%tuple(int(v*(1-k)+255*k) for v in q)
    return G.papel_verso(l,r(p[3],.84),esc)
def quadro(s,l,texto=True):
    a,t,c=H.S[s]; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="100%" height="100%" style="display:block"><image href="file://{D}/sq/SQ-SANTO-{a}.png" width="1000" height="1000"/>'+(cabe(t.split('|')[LG.index(l)],500,917,860,104,l,c,92) if texto else '')+'</svg>'
def imagens(so=None):
    R=pathlib.Path('/home/claude/little-hive-house')
    for s in H.S:
        if so and s not in so: continue
        for a in range(0,10,5):
            ls=LG[a:a+5]; tmp='/tmp/santo.png'; A.shot(G.css()+'<div style="display:flex;width:2250px">'+''.join(f'<div style="width:450px;height:450px;flex:none">{quadro(s,l)}</div>' for l in ls)+'</div>'+G.JS,tmp,2250,450,3); im=Image.open(tmp).convert('RGB')
            for n,l in enumerate(ls):
                f=im.crop((n*1350,0,n*1350+1350,1350)); m=Image.new('RGB',(240,240),(255,246,229)); m.paste(f.resize((200,200),Image.LANCZOS),(20,20)); i=s+('' if l=='en' else '-'+l)
                for pasta,ext,x,kw in(('assets/art/_paper','webp',f.resize((600,600),Image.LANCZOS),{'quality':84,'method':6}),('assets/print/_paper','jpg',f,{'quality':93,'subsampling':0,'dpi':(450,450)}),('assets/email/paper','jpg',m,{'quality':84})): x.save(R/pasta/'sticker'/f'{i}.{ext}',**kw)
if __name__=='__main__': import sys; imagens(sys.argv[1:])
