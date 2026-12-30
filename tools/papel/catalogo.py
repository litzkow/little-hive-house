"""O catálogo da papelaria: escreve tools/papel/catalogo.json (lido por tools/build.py) e as imagens da loja.
assets/art/_paper/<id>.webp (site), assets/email/paper/<id>.jpg (e-mails, Stripe), assets/print/_paper/<id>.jpg e <id>_v.jpg (impressão)."""
import os; LOTE=f'/tmp/lote-{os.getpid()}.png'
import json,pathlib,sys
from PIL import Image
import linguas as G, lugares as U, arte as A, dentro as N, cartas as K
R=pathlib.Path('/home/claude/little-hive-house')
TIPOS={'bookmark':{'name':'Bookmark','size':'2 × 7 in','price':4.99,'bundle':{'size':3,'price':12}},'sticker':{'name':'Sticker','size':'2 × 2 in','price':3.5,'bundle':{'size':3,'price':9}},
 'sticker-big':{'name':'Large sticker','size':'3 × 3 in','price':4.5,'bundle':{'size':3,'price':12}},'card':{'name':'Card','size':'5 × 7 in','price':5.99,'bundle':{'size':5,'price':20}}}
EN={'one-more-chapter':'Just one more chapter','dream-a-little':'Dream a little longer','good-night-stories':'Good night stories','one-page-at-a-time':'One page at a time','stay-up-late':'Stay up, read late','bloom':'Bloom at your own pace','grow-slowly':'Grow slowly and strong','wild-and-free':'Wild and free, always','this-too-shall-pass':'This too shall pass','for-you-mom':'To the best mom','thank-you-teacher':'Thank you for helping me grow','grandma-garden':'Grandma’s garden of stories','lost-in-a-book':'Lost in a good book','into-the-woods':'Into the quiet woods','find-the-quiet':'Find your own quiet','the-mountains':'Hello from the trees','winter-reading':'Winter reading days','be-still':'Be still and know','love-never-fails':'Love never fails','the-lord-is-my-shepherd':'The Lord is my shepherd','faith-hope-love':'Faith, hope and love','be-strong':'Be strong and of good courage','tudo-posso':'I can do all things','page-by-page':'Slowly, page by page','breathe':'Breathe and read','one-day':'One day at a time'}
SLUG={'tudo-posso':'i-can-do-all-things','the-mountains':'hello-from-the-trees'}
TEMA={**{k:'reading' for k in ('one-more-chapter','dream-a-little','good-night-stories','one-page-at-a-time','stay-up-late','lost-in-a-book','winter-reading','page-by-page','breathe')},**{k:'nature' for k in ('bloom','grow-slowly','wild-and-free','this-too-shall-pass','into-the-woods','find-the-quiet','the-mountains','one-day')},**{k:'gifts' for k in ('for-you-mom','thank-you-teacher','grandma-garden')},**{k:'faith' for k in ('be-still','love-never-fails','the-lord-is-my-shepherd','faith-hope-love','be-strong','tudo-posso','waheguru')}}
PAL={'saudade':'pt','cafune':'pt','aconchego':'pt','gratidao':'pt','amore':'it','dolce-vita':'it','gracias':'es','te-quiero':'es','mi-isla':'es','merci':'fr','mon-amour':'fr','salamat':'fil','mahal-kita':'fil'}
FLOR=[v[0] for v in U.FRASES.values()]   # no lugar dos meus desenhos com a mesma frase
NOME={'cafune':'Cafuné','gratidao':'Gratidão','slainte':'Sláinte','dolce-vita':'Dolce vita','te-quiero':'Te quiero','mi-isla':'Mi isla','mon-amour':'Mon amour','mahal-kita':'Mahal kita'}
cap=lambda s:s[:1].upper()+s[1:]
junta=lambda t,l:t.replace('|','' if l=='zh' else ' ')
def pecas():
    """(slug, língua, tema, título, frente, verso) na ordem da vitrine"""
    for c,(slug,_,_,_,t) in U.L.items():
        for l in ['en']+G.LG: yield slug,l,(TEMA[slug] if c in U.FRASES else 'places'),(EN[slug] if c in U.FRASES and l=='en' else cap(junta(t[l][0],l))),(lambda c=c,l=l:U.svg(c,l)),(lambda c=c,l=l:U.verso(c,l))
    for k in G.BASE:
        if k in FLOR: continue
        for l in ['en']+G.LG: yield SLUG.get(k,k),l,TEMA[k],(EN[k] if l=='en' else cap(junta(G.FR[k][l],l))),(lambda k=k,l=l:G.svg(k,l)),(lambda k=k,l=l:G.verso(k,l))
    for k in G.PALAVRAS: yield k,'*',TEMA.get(k,'words'),NOME.get(k,cap(k)),(lambda k=k:G.svg(k,'en')),(lambda k=k:G.verso(k,PAL.get(k,'en') if PAL.get(k)!='it' else 'en'))
JOGOS={'readers':('The reader’s set',['one-more-chapter','lost-in-a-book','stay-up-late']),'garden':('The garden set',['bloom','grow-slowly','wild-and-free']),'faith':('The faith set',['the-lord-is-my-shepherd','be-still','faith-hope-love']),'calm':('The calm set',['page-by-page','breathe','one-day']),'usa':('The city set',['new-york','san-francisco','nashville'])}
nid=lambda s,l:'bookmark/'+s+('' if l in('en','*') else '-'+l)
CARTOES={'birthday':'holidays/happy-birthday birth-flowers/january-carnation-painted birth-flowers/february-violet-painted birth-flowers/march-daffodil-painted birth-flowers/april-daisy-painted birth-flowers/may-lily-of-the-valley-painted birth-flowers/june-rose-painted birth-flowers/july-larkspur-painted birth-flowers/august-poppy-painted birth-flowers/september-aster-painted birth-flowers/october-cosmos-painted birth-flowers/november-chrysanthemum-painted birth-flowers/december-holly-painted',
 'thanks':'holidays/thank-you-teacher home-notes/thank-you-for-being-you holidays/grateful holidays/thankful','love':'holidays/be-mine-painted night-sky/to-the-moon-and-back holidays/xoxo holidays/be-my-valentine wise-words/better-together-painted home-notes/you-are-my-sunshine home-notes/love-you-more',
 'family':'holidays/best-mom-ever holidays/best-dad-ever holidays/welcome-baby holidays/new-home holidays/just-married holidays/happy-anniversary holidays/congrats-grad furry-friends/dog-mom-classic furry-friends/cat-mom-classic',
 'kind':'wise-words/you-are-enough-painted home-notes/hugs-are-free-painted wise-words/take-a-breath-painted home-notes/youve-got-this wise-words/this-too-shall-pass-painted wise-words/look-for-the-light-painted home-notes/you-are-loved',
 'season':'christmas/merry-christmas-painted christmas/santas-workshop-painted holidays/happy-new-year-painted holidays/happy-easter-painted halloween/happy-halloween-painted holidays/give-thanks-painted christmas/warm-wishes-painted christmas/the-nutcracker-painted christmas/noel-painted christmas/seasons-greetings-painted christmas/let-it-snow-painted christmas/silent-night-painted holidays/happy-hanukkah holidays/happy-fourth-painted',
 'faith':'faith-christian/the-lord-bless-thee faith-jewish/shalom faith-islamic/eid-mubarak faith-hindu/happy-diwali faith-buddhist/like-the-lotus faith-sikh/happy-gurpurab faith-umbanda-candomble/odoya-iemanja faith-bahai/happy-naw-ruz faith-taoist/harmony faith-spiritist/peace-and-light faith-christian/love-never-fails faith-jewish/happy-hanukkah faith-islamic/ramadan-kareem faith-hindu/namaste faith-buddhist/happy-vesak faith-sikh/happy-vaisakhi faith-umbanda-candomble/ora-ye-ye-o-oxum faith-bahai/happy-ridvan faith-taoist/blessings faith-spiritist/gratitude faith-christian/faith-hope-love faith-christian/be-still-and-know'}
CARTOES={k:v.split() for k,v in CARTOES.items()}
FORA_ADESIVO=['bee-kind','_gift']
KITS={'sticker':{'coffee':('The coffee set, 3 stickers',9,['kitchen-words/but-first-coffee-classic','kitchen-words/just-a-pinch-painted','home-notes/slow-mornings-painted']),'travel':('The travel set, 3 stickers',9,['places/new-york-poster','world/paris-poster','world/santorini-poster']),'pets':('The pet set, 3 stickers',9,['furry-friends/dog-mom-classic','furry-friends/cat-mom-classic','furry-friends/walk-time-painted']),'stars':('The night sky set, 3 stickers',9,['night-sky/to-the-moon-and-back','night-sky/leo','night-sky/pisces']),'classics':('The art set, 3 stickers',9,['great-masters/the-great-wave-painted','great-masters/the-starry-night-painted','great-masters/almond-blossom-painted'])},
 'card':{'birthday':('The birthday set, 5 cards',20,CARTOES['birthday'][:1]+CARTOES['birthday'][5:9]),'holiday':('The holiday set, 5 cards',20,CARTOES['season'][:1]+CARTOES['season'][1:2]+['christmas/warm-wishes-painted','christmas/the-nutcracker-painted','christmas/noel-painted']),'kind':('The kind words set, 5 cards',20,CARTOES['kind'][:5]),'love':('The love set, 5 cards',20,CARTOES['love'][:5])}}
D=json.load(open(R/'functions/catalog.json'))['designs']
def catalogo():
    it={}
    for s,l,t,n,_,_ in pecas(): it[nid(s,l)]={'type':'bookmark','title':n,'theme':t,'lang':l,'base':s}
    for j,(n,ks) in JOGOS.items():
        for l in ['en']+G.LG: it['bookmark-set/'+j+('' if l=='en' else '-'+l)]={'type':'bookmark','title':f'{n}, 3 bookmarks','theme':'sets','lang':l,'base':j,'price':12,'set':[nid(k,l) for k in ks]}
    ha=lambda d,l:d+'-'+l if l!='en' and d+'-'+l in D else d
    for t,ks in KITS.items():
        for j,(n,p,ds) in ks.items():
            assert all(d in D for d in ds),[d for d in ds if d not in D]
            for l in ['en']+G.LG: it[f'{t}-set/{j}'+('' if l=='en' else '-'+l)]={'type':t,'title':n,'theme':'sets','lang':l,'base':j,'price':p,'set':[t+'/'+ha(d,l) for d in ds]}
    for c,v in K.C.items():   # pintura na frente toda
        for l in ['en']+G.LG: it['card/'+v[0]+('' if l=='en' else '-'+l)]={'type':'card','title':K.titulo(c,l),'theme':v[1],'lang':l,'base':v[0],'in':v[2]}
    cs=[d for v in CARTOES.values() for d in v]; assert all(d in D for d in cs),[d for d in cs if d not in D]
    # toda arte de fé pode ser cartão (faith.html); a vitrine de cartões mostra duas de cada religião
    lg=tuple('-'+l for l in G.LG); fe=[d for d in D if d.startswith('faith-') and not d.endswith(lg)]; cs+=[d for d in fe if d not in cs]
    dentro={d:N.qual(d,next((t for t,v in CARTOES.items() if d in v),None)) for d in cs}
    return {'types':TIPOS,'items':it,'cards':cs,'cardIn':dentro,'cardThemes':CARTOES,'off':FORA_ADESIVO}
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
    if len(sys.argv)<2: K.imagens(); N.tudo()
