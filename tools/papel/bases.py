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
def lista():
    out=[]
    for cod,(slug,_) in U.FRASES.items(): out.append(('bookmark',slug,'Painted',f'<image href="file://{U.fundo(cod)}" width="600" height="2100" preserveAspectRatio="none"/>',{'t':[300,U.AJ.get(cod,330),450,320],'c':U.cor(cod)}))
    for p in('birthday-night','thank-you-sage','love-burgundy','wedding-eucalyptus','dad-kraft','mom-coral'): o,m=marca_folha(p); out.append(('bookmark','leaf-'+p,'Leaves',o,{**m,'c':K.W[p][7]}))
    for p in('birthday-blush','anniversary-gold','new-home-olive','baby-stars','birthday-night'): o,m=marca_foto(p); out.append(('bookmark','photo-'+p,'Your photo',o,{**m,'c':K.W[p][7]}))
    for p in('wedding-eucalyptus','birthday-night','birthday-blush','anniversary-gold','thank-you-sage','love-burgundy','birthday-marigold','christmas-wreath'): o,m=adesivo_coroa(p); out.append(('sticker','wreath-'+p,'Leaves',o,{**m,'c':K.W[p][7]}))
    for p in('wedding-eucalyptus','birthday-night','birthday-blush','anniversary-gold','thank-you-sage','dad-kraft'): o,m=adesivo_foto(p); out.append(('sticker','photo-'+p,'Your photo',o,{**m,'c':K.W[p][7]}))
    for s in K.ordem:
        if s in K.P: f,_,_,_,b,cor,_=K.P[s]; out.append(('card',s,'Painted',f'<image href="{K.b64(K.D/(f+".png"),22 if s=="teacher-pear" else 0)}" width="1000" height="1400"/>',{'t':list(b),'c':cor}))
        elif s in K.W: o,b=K.arte_folhas(s); out.append(('card',s,'Leaves',bg(s,1000,1400)+('' if K.FORMA[s]=='quadro' else K.moldura(K.W[s][8]))+o,{'t':list(b),'c':K.W[s][7]}))
        else: _,_,_,b,_,c1,c2=K.TREE[s]; out.append(('card',s,'Leaves',f'<rect width="1000" height="1400" fill="{b}"/>'+K.moldura(c2)+K.arvore(),{'t':[500,1070,800,230],'c':c1}))
    for p in('wedding-eucalyptus','birthday-blush','anniversary-gold','birthday-night'): o,m=cartao_foto(p); out.append(('card','photo-'+p,'Your photo',o,{**m,'c':K.W[p][7]}))
    return out
if __name__=='__main__':
    O.mkdir(parents=True,exist_ok=True); J={}
    for t,s,g,o,m in lista():
        w,h,W,H=TAM[t]; tmp='/tmp/base.png'; z=2 if t!='bookmark' else 3
        A.shot(f'<div style="width:{W//z}px;height:{H//z}px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="display:block">{o}</svg></div>',tmp,W//z,H//z,z)
        im=Image.open(tmp).convert('RGB').resize((W,H)); im.save(O/f'{t}-{s}.webp',quality=90,method=5)
        if 'f' in m:   # a miniatura leva uma foto de exemplo
            from PIL import ImageDraw,ImageOps
            x,y,fw,fh,rr=[round(v*W/w) for v in m['f']]; ft=ImageOps.fit(Image.open(R/'assets/stock/dog-2.webp').convert('RGB'),(fw,fh),centering=(.5,.35)); k2=Image.new('L',(fw,fh),0); ImageDraw.Draw(k2).rounded_rectangle((0,0,fw,fh),rr,fill=255); im.paste(ft,(x,y),k2)
        k={'bookmark':150,'card':260,'sticker':240}[t]; im.resize((k,round(k*H/W)),Image.LANCZOS).save(O/f'{t}-{s}-s.webp',quality=80,method=5)
        J.setdefault(t,[]).append({'s':s,'g':g,**m})
    (R/'tools/papel/bases.json').write_text(json.dumps(J,ensure_ascii=False,indent=0)+'\n'); print({k:len(v) for k,v in J.items()})
