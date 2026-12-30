"""As peças em branco do personalizador (make.html): a mesma arte da loja sem o título, no tamanho de impressão, e onde entra o texto e a foto.
Escreve assets/art/_paper/base/<tipo>-<nome>.webp (e -s.webp, a miniatura) e tools/papel/bases.json."""
import json,math,pathlib,random
from PIL import Image
import arte as A, linguas as G, cartas as K, lugares as U
R=pathlib.Path('/home/claude/little-hive-house'); O=R/'assets/art/_paper/base'
TAM={'bookmark':(600,2100,900,3150),'card':(1000,1400,1500,2100),'sticker':(1000,1000,900,900)}
c=K._curva
def bg(p,w,h): return f'<rect width="{w}" height="{h}" fill="{K.W[p][3]}"/>'
def fio(p,w,h,m=30): x=K.W[p][8]; return f'<g fill="none" stroke="{x}"><rect x="{m}" y="{m}" width="{w-2*m}" height="{h-2*m}" rx="12" stroke-width="3"/><rect x="{m+13}" y="{m+13}" width="{w-2*m-26}" height="{h-2*m-26}" rx="8" stroke-width="1.4" opacity=".75"/></g>'
def r(s): return random.Random(s)
def marca_folha(p):
    q=r(p+'m'); o=bg(p,600,2100)+fio(p,600,2100)
    for b,e,z in(((250,1720),(150,1230),.95),((302,1500),(296,930),1.08),((350,1720),(450,1230),.95)): o+=K._folhas(p,c((300,2010),b,e),q,34,z)
    return o+K._laco(300,1900,K.W[p][8],.85),{'t':[300,430,470,520]}
def marca_foto(p):
    q=r(p+'f'); o=bg(p,600,2100)+fio(p,600,2100)
    o+=K._folhas(p,c((300,1930),(230,1800),(95,1740)),q,22,.85)+K._folhas(p,c((300,1930),(370,1800),(505,1740)),q,22,.85)+K._folhas(p,c((300,1950),(296,1800),(300,1640)),q,22,.9)
    return o,{'f':[80,120,440,760,220],'t':[300,1250,460,480],'k':K.W[p][8]}
def adesivo_coroa(p):
    q=r(p+'a'); P2=math.pi; o=bg(p,1000,1000)+K._folhas(p,K._arco(500,500,392,P2/2+.1,P2*1.5-.06),q,29,1.12)+K._folhas(p,K._arco(500,500,392,P2/2-.1,-P2/2+.06),q,29,1.12)
    return o,{'t':[500,500,570,470]}
def adesivo_foto(p): return bg(p,1000,1000),{'f':[0,0,1000,790,0],'t':[500,893,860,150]}
def cartao_foto(p):
    q=r(p+'c'); o=bg(p,1000,1400)+fio(p,1000,1400,42)
    o+=K._folhas(p,c((500,1290),(330,1335),(150,1235)),q,25,.95)+K._folhas(p,c((500,1290),(670,1335),(850,1235)),q,25,.95)
    return o,{'f':[150,140,700,700,24],'t':[500,1025,760,250],'k':K.W[p][8]}
N={'birthday-blush':'Blush','birthday-night':'Night blue','birthday-marigold':'Marigold','wedding-eucalyptus':'Ivory','anniversary-gold':'Forest','mom-coral':'Coral','dad-kraft':'Kraft','baby-stars':'Sky','thank-you-sage':'Sage','love-burgundy':'Burgundy','new-home-olive':'Olive','christmas-wreath':'Red'}
TODAS=['wedding-eucalyptus','birthday-night','birthday-blush','anniversary-gold','thank-you-sage','love-burgundy','birthday-marigold','baby-stars','new-home-olive','mom-coral','dad-kraft','christmas-wreath']
def faixa_foto(p,w,h,f): return bg(p,w,h),f   # a foto ocupa o alto inteiro, a cor fica embaixo com as palavras
def moldura_foto(p,w,h,f,t):
    x,y,a,b=f[:4]; return bg(p,w,h)+f'<rect x="{x-26}" y="{y-26}" width="{a+52}" height="{b+52}" rx="{f[4]+16}" fill="#fff" opacity=".92"/>',{'f':f,'t':t}
def desenho(arq):
    """Um adesivo fofo menor, sobre a cor dele, com a faixa de baixo livre para o nome."""
    import humor as H; q='/tmp/base-'+arq+'.png'; im,c=H.fundo(H.D/f'ad/AD-{arq}.png',830,85,0,1000,1000); im.save(q)
    return f'<image href="file://{q}" width="1000" height="1000"/>',{'t':[500,892,900,170],'c':H.letra(c)}
TEMA_AD={'love':'Love','dino':'Dinosaurs','cat':'Cats','dog':'Dogs','book':'Books','cafe':'Sweets and coffee','forest':'Forest animals','sea':'Sea animals','space':'Space','farm':'Farm animals','plant':'Plants','frog':'Frogs','magic':'Magic','faith':'Faith'}
TEMA_CT={'birthday':'Birthday','thanks':'Thank you','love':'Love','family':'Family and big days','kind':'Kind words','season':'Holidays','faith':'Faith','funny':'Funny'}
def mpl(cod): return f'/home/claude/papel/gpt/mpl/{cod}.png'
def lista():
    import linguas as L, fofos as F, humor as H, santos as S
    out=[]
    # marca-páginas: noite, flores, bosque... sem a frase; as pinturas; folhas; lugares; santos; foto
    for k in L.BASE:
        if k in ('for-you-mom','thank-you-teacher','grandma-garden','bloom','grow-slowly','wild-and-free','this-too-shall-pass','breathe') : continue
        o,t,cor=L.sem_palavras(k); b=L.base(k); out.append(('bookmark',{'the-mountains':'hello-from-the-trees','tudo-posso':'i-can-do-all-things'}.get(k,k),{'one-more-chapter':'Cat on the books','one-more-chapter-dog':'Dog on the books','lost-in-a-book':'Nature','page-by-page':'Nature','be-still':'Faith'}.get(b,'Flowers'),o,{'t':t,'c':cor}))
    for k in ('bloom','grow-slowly','wild-and-free','this-too-shall-pass','for-you-mom','thank-you-teacher','grandma-garden'): o,t,cor=L.sem_palavras(k); out.append(('bookmark','garden-'+k,'Flowers',o,{'t':t,'c':cor}))
    for cod,(slug,_) in U.FRASES.items(): out.append(('bookmark',slug,'Flowers',f'<image href="file://{U.fundo(cod)}" width="600" height="2100" preserveAspectRatio="none"/>',{'t':[300,U.AJ.get(cod,330),450,320],'c':U.cor(cod)}))
    for p in TODAS: o,m=marca_folha(p); out.append(('bookmark','leaf-'+p,'Leaves',o,{**m,'c':K.W[p][7]}))
    for cod,(slug,*_) in U.L.items():
        if cod[:3]=='MPU': out.append(('bookmark',slug,'Places',f'<image href="file://{U.fundo(cod)}" width="600" height="2100" preserveAspectRatio="none"/>',{'t':[300,U.AJ.get(cod,330),460,300],'c':U.cor(cod)}))
    for k in S.H.MP:
        o=S.marca(k,'en',False); o=o[o.index('<image'):-6]; y=S.H.MP[k][2]; out.append(('bookmark',k,'Saints',o,{'t':[300,y if S.H.MP[k][4] is None else y-4,430 if S.H.MP[k][4] else 470,220],'c':S.H.MP[k][3]}))
    import lote10 as X, lote11, lote12
    for sl,cod,g,cor in X.BASE:
        f=mpl(cod); out.append(('bookmark',sl,g,f'<image href="file://{f}" width="600" height="2100" preserveAspectRatio="none"/>',{"t":[300,760 if cod in X.ALTO else 620,490,900 if cod in X.ALTO else 640],"c":cor}))
    for p in TODAS: o,m=marca_foto(p); out.append(('bookmark','photo-'+p,'Your photo',o,{**m,'c':K.W[p][7]}))
    for p in TODAS[:8]: out.append(('bookmark','full-'+p,'Your photo',bg(p,600,2100),{'f':[0,0,600,1500,0],'t':[300,1800,490,400],'c':K.W[p][7]}))
    # adesivos
    n=0
    for i in sorted(F.ARQ,key=lambda x:x[-2:]):
        t=i.split('-')[1]; arq=F.ARQ[i].stem[3:]; out.append(('sticker',i,TEMA_AD[t],(lambda arq=arq: desenho(arq)),None))
    for k in S.H.S: o=S.quadro(k,'en',False); out.append(('sticker',k,'Saints',o[o.index('<image'):-6],{'t':[500,917,880,120],'c':S.H.S[k][2]}))
    for sl,cod,g,cor,b in X.BASEA: out.append(('sticker',sl,g,f'<image href="file:///home/claude/papel/gpt/mpl/{cod}.png" width="1000" height="1000"/>',{'t':list(b),'c':cor}))
    for p in TODAS: o,m=adesivo_coroa(p); out.append(('sticker','wreath-'+p,'Leaves',o,{**m,'c':K.W[p][7]}))
    for p in TODAS: o,m=adesivo_foto(p); out.append(('sticker','photo-'+p,'Your photo',o,{**m,'c':K.W[p][7]}))
    for p in TODAS[:8]: o,m=moldura_foto(p,1000,1000,[110,80,780,640,22],[500,870,860,190]); out.append(('sticker','frame-'+p,'Your photo',o,{**m,'c':K.W[p][7]}))
    # cartões: todos os da loja sem as palavras, e os de foto
    for s in K.ordem:
        if s in K.P: f,g,_,_,b,cor,_=K.P[s]; out.append(('card',s,TEMA_CT[g],f'<image href="{K.b64(K.D/(f+".png"),22 if s=="teacher-pear" else 0)}" width="1000" height="1400"/>',{'t':list(b),'c':cor}))
        elif s in K.W: o,b=K.arte_folhas(s); out.append(('card',s,'Leaves',bg(s,1000,1400)+('' if K.FORMA[s]=='quadro' else K.moldura(K.W[s][8]))+o,{'t':list(b),'c':K.W[s][7]}))
        else: _,_,_,b,_,c1,c2=K.TREE[s]; out.append(('card',s,'Leaves',f'<rect width="1000" height="1400" fill="{b}"/>'+K.moldura(c2)+K.arvore(),{'t':[500,1070,800,230],'c':c1}))
    for p in TODAS: o,m=cartao_foto(p); out.append(('card','photo-'+p,'Your photo',o,{**m,'c':K.W[p][7]}))
    for p in TODAS[:8]: out.append(('card','full-'+p,'Your photo',bg(p,1000,1400),{'f':[0,0,1000,1060,0],'t':[500,1230,840,250],'c':K.W[p][7]}))
    return out
CAMERA='<g transform="translate({x},{y}) scale({s})" fill="none" stroke="#6a5845" stroke-width="9" stroke-linejoin="round"><path d="M-70 -34 H-36 L-20 -58 H20 L36 -34 H70 V54 H-70Z" fill="#fffcf4"/><circle r="27" cy="8"/></g>'
if __name__=='__main__':
    import sys,io,re,base64
    O.mkdir(parents=True,exist_ok=True); J={}; so=set(sys.argv[1:]); novo='novos' in so
    for t,s,g,o,m in lista():
        f=O/f'{t}-{s}.webp'; w,h,W,H_=TAM[t]
        if callable(o):   # um adesivo fofo: a imagem só é montada quando falta
            if novo and f.exists() and (O/f'{t}-{s}.json').exists(): m=json.loads((O/f'{t}-{s}.json').read_text()); o=''
            else: o,m=o(); (O/f'{t}-{s}.json').write_text(json.dumps(m))
        J.setdefault(t,[]).append({'s':s,'g':g,**m})
        if novo and f.exists() and 'f' not in m: continue
        if so-{'novos'} and s not in so: continue
        tmp=f"/tmp/base-{__import__("os").getpid()}.png"; z=2 if t!='bookmark' else 3
        def tira(corpo):
            q=re.match(r'<image href="(file://|data:image/\w+;base64,)([^"]+)" width="\d+" height="\d+"(?: preserveAspectRatio="none")?/>$',corpo)
            if q: return (Image.open(q.group(2)) if q.group(1)[0]=='f' else Image.open(io.BytesIO(base64.b64decode(q.group(2))))).convert('RGB').resize((W,H_),Image.LANCZOS)
            A.shot(f'<div style="width:{W//z}px;height:{H_//z}px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="display:block">{corpo}</svg></div>',tmp,W//z,H_//z,z); return Image.open(tmp).convert('RGB').resize((W,H_))
        im=tira(o); im.save(f,quality=88,method=5)
        if 'f' in m:   # a miniatura mostra onde entra a foto da pessoa, sem foto de exemplo (30/dez/2026)
            x,y,fw,fh,rr=m['f']; im=tira(o+f'<rect x="{x+8}" y="{y+8}" width="{fw-16}" height="{fh-16}" rx="{rr}" fill="#e9dcc2" stroke="#6a5845" stroke-width="7" stroke-dasharray="26 18"/>'+CAMERA.format(x=x+fw/2,y=y+fh/2,s=min(fw,fh)/260))
        k={'bookmark':150,'card':260,'sticker':240}[t]; im.resize((k,round(k*H_/W)),Image.LANCZOS).save(O/f'{t}-{s}-s.webp',quality=80,method=5)
    (R/'tools/papel/bases.json').write_text(json.dumps(J,ensure_ascii=False,indent=0)+'\n'); print({k:len(v) for k,v in J.items()})
