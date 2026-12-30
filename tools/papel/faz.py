import trio as T, lote as B, arte as A, json,subprocess
from PIL import Image
t=T.trios(); u=T.unicos(); print('trios',len(t),'adesivos',sum(map(len,u.values())),'coleções',len(u))
json.dump({'trios':t},open('trios.json','w'))
quer=['places','world','watercolor-cities','ink-cities','brasil','italia','japan','great-masters','birth-flowers','sabores-do-brasil','furry-friends','puerto-rico','mexico','night-sky','philippines','christmas']
am=[]
for c in quer:
    l=[x for x in t if x[0].startswith(c+'/')]; am+= l[:3] if c in('places','world') else l[:1]
W=Image.new('RGB',(10*200+20,2*610),(222,216,204))
for n,x in enumerate(am[:20]): W.paste(T.trio(x,1)[0].resize((190,570),Image.LANCZOS),(15+n%10*200,20+n//10*605))
W.save('Marca-paginas de lugares e colecoes.png')
# os 53 meus, em PNG de 600 dpi, dois por folha
import pathlib; pathlib.Path('png').mkdir(exist_ok=True)
for k in B.K:
    A.shot(f'<div style="width:600px;height:1800px">{B.svgk(k)}</div>',f'png/{k}.png',600,1800,2)
VC={k:v for k,v in A.VERSO.items()}
def dois(k):
    b=B.V[k][0] if k in B.V else k; bg,c=VC[b]
    for x,y in (B.V[k][1] if k in B.V else []): bg=bg.replace(x,y) if x.startswith('#') else bg; c=c.replace(x,y) if x.startswith('#') else c
    h=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5)); return Image.open(f'png/{k}.png').convert('RGB'),T.verso(h(c),2,h(bg))
ps=[T.folha_dobra([dois(k) for k in B.K[i:i+2]]) for i in range(0,len(B.K),2)]
T.pdf(ps,'Marca-paginas 53 desenhos - dobrar no meio.pdf')
lug=[x for x in t if x[0].startswith(('places/','world/'))]
def tr(x): im,c=T.trio(x); return im,T.verso(c)
ps=[T.folha_dobra([tr(x) for x in lug[i:i+2]]) for i in range(0,len(lug),2)]; print('lugares',len(lug))
T.pdf(ps,'Marca-paginas lugares - dobrar no meio.pdf')
ad=[i for i in u['places']+u['world']]
T.pdf([T.folha_adesivos(ad[i:i+20]) for i in range(0,len(ad),20)],'Adesivos lugares 2x2 - corte reto.pdf')
