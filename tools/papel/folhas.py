"""Folha de marca-páginas para imprimir dos DOIS lados (nada de dobrar nem colar). Carta em pé, 4 por folha, virar pela borda comprida.
Frente e verso ocupam o mesmo lugar, os dois com sangria; marcas de corte só na frente. O verso não tem nada perto da borda."""
import io,gc,sys,img2pdf,subprocess
from PIL import Image,ImageDraw
import trio as T, linguas as G, arte as A
Q=450; SB=round(.14*Q)
def png(pares,pasta='/tmp/mp'):
    import os; os.makedirs(pasta,exist_ok=True); r={}
    for a in range(0,len(pares),4):
        g=pares[a:a+4]; h=''.join(f'<div style="width:300px;height:1050px;flex:none">{x}</div>' for k,l in g for x in (G.svg(k,l),G.verso(k,l)))
        A.shot(G.css()+f'<div style="display:flex;width:2400px">{h}</div>'+G.JS,'/tmp/lote.png',2400,1050,3)
        im=Image.open('/tmp/lote.png').convert('RGB')
        for n,(k,l) in enumerate(g):
            for v in (0,1):
                f=f'{pasta}/{k}-{l}-{v}.png'; x=(2*n+v)*900; im.crop((x,0,x+900,3150)).save(f); r[k,l,v]=f
    return r
def pagina(ims,frente):
    p=Image.new('RGB',(round(8.5*Q),11*Q),'white'); d=ImageDraw.Draw(p); x=round(.75*Q)
    for n,im in enumerate(ims):
        y=round((.75+2.5*n)*Q); p.paste(T.sangra(im.resize((2*Q,7*Q),Image.LANCZOS),SB).rotate(90 if frente else -90,expand=True),(x-SB,y-SB))
    if frente:
        for n in range(len(ims)):
            y=round((.75+2.5*n)*Q); a,b=round(.19*Q),round(.36*Q)
            for X in (x,x+7*Q):
                for Y in (y,y+2*Q):
                    sx=-1 if X==x else 1; d.line([(X+sx*a,Y),(X+sx*b,Y)],fill='#777',width=3)
                    # em cima e embaixo só cabe um risquinho entre uma peça e outra
                    sy=-1 if Y==y else 1; d.line([(X,Y+sy*round(.17*Q)),(X,Y+sy*round(.24*Q))],fill='#777',width=3)
    return p
def grava(gen,out):
    js=[]
    for p in gen:
        b=io.BytesIO(); p.save(b,'JPEG',quality=90,dpi=(Q,Q),subsampling=0); js.append(b.getvalue()); del p; gc.collect()
    open(out,'wb').write(img2pdf.convert(js,layout_fun=img2pdf.get_fixed_dpi_layout_fun((Q,Q)),viewer_prefs=None) if 0 else img2pdf.convert(js,layout_fun=img2pdf.get_fixed_dpi_layout_fun((Q,Q)))); print(out,len(js)//2,'folhas',sum(map(len,js))//10**6,'MB')
def lados(itens,f):
    for i in range(0,len(itens),4):
        g=[f(x) for x in itens[i:i+4]]
        yield pagina([a for a,_ in g],True); yield pagina([b for _,b in g],False)
if __name__=='__main__':
    L=[(k,'en') for k in G.VENDA]; r=png(L); ab=lambda f:Image.open(f).convert('RGB')
    grava(lados(L,lambda x:(ab(r[x[0],x[1],0]),ab(r[x[0],x[1],1]))),'Marca-paginas frases - frente e verso.pdf')
    t=[x for x in T.trios() if x[0].startswith(('places/','world/'))]
    def tr(x): im,c=T.trio(x); return im,T.verso(c)
    grava(lados(t,tr),'Marca-paginas lugares - frente e verso.pdf')
