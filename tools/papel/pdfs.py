import trio as T, lote as B, arte as A, img2pdf, io, gc
from PIL import Image
def grava(gen,out):
    js=[]
    for p in gen:
        p=p.resize((int(8.5*450),11*450),Image.LANCZOS); b=io.BytesIO(); p.save(b,'JPEG',quality=88,dpi=(450,450),subsampling=0); js.append(b.getvalue()); del p; gc.collect()
    open(out,'wb').write(img2pdf.convert(js,layout_fun=img2pdf.get_fixed_dpi_layout_fun((450,450)))); print(out,len(js),'folhas',sum(map(len,js))//10**6,'MB')
h=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
def meu(k):
    bg,c=A.VERSO[B.V[k][0] if k in B.V else k]
    if k in B.V:
        for x,y in B.V[k][1]:
            if x==bg: bg=y
            if x==c: c=y
    return Image.open(f'png/{k}.png').convert('RGB'),T.verso(h(c),2,h(bg))
def tr(x): im,c=T.trio(x); return im,T.verso(c)
t=T.trios(); u=T.unicos(); lug=[x for x in t if x[0].startswith(('places/','world/'))]; ad=u['places']+u['world']
grava((T.folha_dobra([meu(k) for k in B.K[i:i+2]]) for i in range(0,len(B.K),2)),'Marca-paginas 53 desenhos - dobrar no meio.pdf')
grava((T.folha_dobra([tr(x) for x in lug[i:i+2]]) for i in range(0,len(lug),2)),'Marca-paginas lugares - dobrar no meio.pdf')
grava((T.folha_adesivos(ad[i:i+20]) for i in range(0,len(ad),20)),'Adesivos lugares 2x2 - corte reto.pdf')
