"""O catálogo da papelaria: escreve tools/papel/catalogo.json (lido por tools/build.py) e as imagens da loja.
assets/art/_paper/<id>.webp (site), assets/email/paper/<id>.jpg (e-mails, Stripe), assets/print/_paper/<id>.jpg e <id>_v.jpg (impressão)."""
import fofos as FO, santos as ST
import os; LOTE=f'/tmp/lote-{os.getpid()}.png'
import json,pathlib,sys
from PIL import Image
import linguas as G, lugares as U, arte as A, dentro as N, cartas as K
R=pathlib.Path('/home/claude/little-hive-house')
TIPOS={'bookmark':{'name':'Bookmark','size':'2 × 7 in','price':4.5,'bundle':{'size':3,'price':11},'deals':[[3,11],[6,20],[12,36],[24,66]]},'sticker':{'name':'Sticker','size':'2 × 2 in','price':9,'packs':[[6,9],[12,15],[20,20]]},
 'sticker-big':{'name':'Large sticker','size':'3 × 3 in','price':13.5,'packs':[[6,13.5],[12,21],[20,30]]},
 'sticker-xl':{'name':'Extra large sticker','size':'4 × 4 in','price':21,'packs':[[6,21],[12,36],[20,50]]},'sticker-round':{'name':'Round sticker','size':'2.5 in round','price':13.5,'packs':[[6,13.5],[12,21],[20,30]],'readyOnly':True},
 'sticker-wide':{'name':'Rectangle sticker','size':'3 × 2 in','price':13.5,'packs':[[6,13.5],[12,21],[20,30]],'readyOnly':True},'card':{'name':'Card','size':'5 × 7 in','price':4.99,'bundle':{'size':3,'price':12},'deals':[[3,12],[5,20],[10,36],[20,64],[50,140]]}}
EN={'one-more-chapter':'Just one more chapter','dream-a-little':'Dream a little longer','good-night-stories':'Good night stories','one-page-at-a-time':'One page at a time','stay-up-late':'Stay up, read late','bloom':'Bloom at your own pace','grow-slowly':'Grow slowly and strong','wild-and-free':'Wild and free, always','this-too-shall-pass':'This too shall pass','for-you-mom':'To the best mom','thank-you-teacher':'Thank you for helping me grow','grandma-garden':'Grandma’s garden of stories','lost-in-a-book':'Lost in a good book','into-the-woods':'Into the quiet woods','find-the-quiet':'Find your own quiet','the-mountains':'Hello from the trees','winter-reading':'Winter reading days','be-still':'Be still and know','love-never-fails':'Love never fails','the-lord-is-my-shepherd':'The Lord is my shepherd','faith-hope-love':'Faith, hope and love','be-strong':'Be strong and of good courage','tudo-posso':'I can do all things','page-by-page':'Slowly, page by page','breathe':'Breathe and read','one-day':'One day at a time'}
for _k in G.CAO: EN[_k+'-dog']=EN[_k]
SLUG={'tudo-posso':'i-can-do-all-things','the-mountains':'hello-from-the-trees'}
TEMA={**{k:'reading' for k in ('one-more-chapter','dream-a-little','good-night-stories','one-page-at-a-time','stay-up-late','lost-in-a-book','winter-reading','page-by-page','breathe')},**{k:'nature' for k in ('bloom','grow-slowly','wild-and-free','this-too-shall-pass','into-the-woods','find-the-quiet','the-mountains','one-day')},**{k:'gifts' for k in ('for-you-mom','thank-you-teacher','grandma-garden')},**{k:'faith' for k in ('be-still','love-never-fails','the-lord-is-my-shepherd','faith-hope-love','be-strong','tudo-posso','waheguru')}}
for _k in G.CAO: TEMA[_k+'-dog']='reading'
PAL={'saudade':'pt','cafune':'pt','aconchego':'pt','gratidao':'pt','amore':'it','dolce-vita':'it','gracias':'es','te-quiero':'es','mi-isla':'es','merci':'fr','mon-amour':'fr','salamat':'fil','mahal-kita':'fil'}
FLOR=[v[0] for v in U.FRASES.values()]   # no lugar dos meus desenhos com a mesma frase
NOME={'cafune':'Cafuné','gratidao':'Gratidão','slainte':'Sláinte','dolce-vita':'Dolce vita','te-quiero':'Te quiero','mi-isla':'Mi isla','mon-amour':'Mon amour','mahal-kita':'Mahal kita'}
cap=lambda s:s[:1].upper()+s[1:]
junta=lambda t,l:t.replace('|','' if l=='zh' else ' ')
def pecas():
    """(slug, língua, tema, título, frente, verso) na ordem da vitrine"""
    for c,(slug,_,_,_,t) in U.L.items():
        for l in ['en']+G.LG: yield slug,l,(TEMA[slug] if c in U.FRASES else 'places'),(EN[slug] if c in U.FRASES and l=='en' else cap(junta(t[l][0],l))),(lambda c=c,l=l:U.svg(c,l)),(lambda c=c,l=l:U.verso(c,l))
    for k in ST.H.MP:
        for l in ['en']+G.LG: yield k,l,'faith',ST.H.MP[k][1].split('|')[ST.LG.index(l)],(lambda k=k,l=l:ST.marca(k,l)),(lambda k=k,l=l:ST.verso(k,l))
    for k in G.BASE:
        if k in FLOR: continue
        for l in ['en']+G.LG: yield SLUG.get(k,k),l,TEMA[k],(EN[k] if l=='en' else cap(junta(G.FR[k][l],l))),(lambda k=k,l=l:G.svg(k,l)),(lambda k=k,l=l:G.verso(k,l))
    for k in G.PALAVRAS: yield k,'*',TEMA.get(k,'words'),NOME.get(k,cap(k)),(lambda k=k:G.svg(k,'en')),(lambda k=k:G.verso(k,PAL.get(k,'en') if PAL.get(k)!='it' else 'en'))
JOGOS={}   # sem conjuntos prontos: a pessoa escolhe cada um e o preço cai sozinho no carrinho (Thiago, 30/dez/2026)
nid=lambda s,l:'bookmark/'+s+('' if l in('en','*') else '-'+l)
FORA_ADESIVO=['bee-kind','_gift']
# adesivo só se vende em pacote que a pessoa monta, escolhendo cada um (Thiago, 30/dez/2026)
KITS={}
D=json.load(open(R/'functions/catalog.json'))['designs']
def catalogo():
    it={}
    for s,l,t,n,_,_ in pecas(): it[nid(s,l)]={'type':'bookmark','title':n,'theme':t,'lang':l,'base':s}
    for j,(n,ks) in JOGOS.items():
        for l in ['en']+G.LG: it['bookmark-set/'+j+('' if l=='en' else '-'+l)]={'type':'bookmark','title':f'{n}, 3 bookmarks','theme':'sets','lang':l,'base':j,'price':12,'set':[nid(k,l) for k in ks]}
    ha=lambda d,l:d+'-'+l if l!='en' and d+'-'+l in D else d
    for t,ks in KITS.items():
        for j,(n,p,ds) in ks.items():
            assert all(d in (K.ordem if t=='card' else D) for d in ds),ds
            for l in ['en']+G.LG: it[f'{t}-set/{j}'+('' if l=='en' else '-'+l)]={'type':t,'title':n,'theme':'sets','lang':l,'base':j,'price':p,'set':[t+'/'+(d+('' if l=='en' else '-'+l) if t=='card' else ha(d,l)) for d in ds]}
    for k in K.ordem:   # cartões dobrados: capa card/, dentro card-left/ e card-in/, contracapa card-back/
        for l in ['en']+G.LG: it['card/'+k+('' if l=='en' else '-'+l)]={'type':'card','title':K.titulo(k,l),'theme':K.tema(k),'lang':l,'base':k}
    for k,ts in sorted(FO.T.items(),key=lambda x:x[0][-2:]):   # desenhinhos sem palavras (ChatGPT, gpt/ad): sem versão por língua
        it['sticker/'+k]={'type':'sticker','title':ts[0],'theme':'cute','lang':'*','base':k,'cute':1}
    import formatos; it.update(formatos.itens())   # redondos e retangulares
    for k,(_,t,_) in ST.H.S.items():
        for l in ['en']+G.LG: it['sticker/'+k+('' if l=='en' else '-'+l)]={'type':'sticker','title':t.split('|')[ST.LG.index(l)],'theme':'faith','lang':l,'base':k}
    return {'types':TIPOS,'items':it,'off':FORA_ADESIVO}
def imagens(so=None):
    P=[p for p in pecas() if not so or p[0] in so]
    for a in range(0,len(P),4):
        g=P[a:a+4]
        A.shot(G.css()+'<div style="display:flex;width:2400px">'+''.join(f'<div style="width:300px;height:1050px;flex:none">{x()}</div>' for p in g for x in p[4:6])+'</div>'+G.JS,LOTE,2400,1050,3)
        im=Image.open(LOTE).convert('RGB')
        for n,(s,l,*_) in enumerate(g):
            i=nid(s,l); f,v=[im.crop(((2*n+k)*900,0,(2*n+k)*900+900,3150)) for k in(0,1)]
            for pasta,nome,img,kw in(('assets/art/_paper',i+'.webp',f.resize((400,1400),Image.LANCZOS),{'quality':82,'method':6}),('assets/email/paper',i+'.jpg',ImageMail(f),{'quality':84}),('assets/print/_paper',i+'.jpg',f,{'quality':93,'subsampling':0,'dpi':(450,450)}),('assets/print/_paper',i+'_v.jpg',v,{'quality':90,'subsampling':0,'dpi':(450,450)})):
                q=R/pasta/nome; q.parent.mkdir(parents=True,exist_ok=True); img.save(q,**kw)
def ImageMail(f):
    c=Image.new('RGB',(240,240),(255,246,229)); t=f.resize((63,220),Image.LANCZOS); c.paste(t,(88,10)); return c
if __name__=='__main__':
    c=catalogo(); (R/'tools/papel/catalogo.json').write_text(json.dumps(c,ensure_ascii=False,indent=1)+'\n'); print(len(c['items']))
    if 'json' not in sys.argv: imagens(set(sys.argv[1:]) or None)
    if len(sys.argv)<2: K.imagens(); FO.imagens()
