"""As fotos de exemplo de cartões, marca-páginas e adesivos nas páginas de empresa, casamento, festa e formatura (nomes inventados)."""
import pathlib, bases as B, santos as S, linguas as G, arte as A
from PIL import Image
O=B.R/'assets/occasions'
X={'business':[('card','thank-you-sage','Thank you','Juniper Café'),('bookmark','leaf-dad-kraft','Juniper Books','read slowly'),('sticker','wreath-birthday-marigold','Made with love','Juniper Café')],
'weddings':[('card','wedding-eucalyptus','Thank you','Ana & Marco'),('bookmark','leaf-wedding-eucalyptus','Ana & Marco','June 12, 2027'),('sticker','adl-wedding','Ana & Marco','06 · 12 · 2027')],
'parties':[('card','birthday-balloons','Thank you!','Leo turns 5'),('bookmark','mpl-dino-reader','Leo','turns 5'),('sticker','adl-balloons','Luna','is one!')],
'graduation':[('card','graduation-midnight','Class of 2027','Maya Torres'),('bookmark','leaf-birthday-night','Class of 2027','Lincoln High'),('sticker','adl-pinecones' if 0 else 'wreath-birthday-night','Maya','Class of 2027')]}
L={(t,s):(o,m) for t,s,g,o,m in B.lista()}
for p,ls in X.items():
    for t,s,a,b in ls:
        o,m=L[(t,s)]; w,h,W,H=B.TAM[t]; x,y,bw,bh=m['t']; c=m['c']
        corpo=o+S.cabe(a,x,y-bh*.12,bw,bh*.62,'en',c,{'card':140,'bookmark':110,'sticker':190}[t])+S.cabe(b,x,y+bh*.32,bw*.8,bh*.22,'en',c,{'card':60,'bookmark':50,'sticker':80}[t])
        k={'card':(500,700),'bookmark':(300,1050),'sticker':(500,500)}[t]
        A.shot(G.css()+f'<div style="width:{k[0]}px;height:{k[1]}px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="display:block">{corpo}</svg></div>'+G.JS,'/tmp/ex.png',*k,1)
        Image.open('/tmp/ex.png').convert('RGB').save(O/f'paper-{p}-{t}.webp',quality=86,method=6)
