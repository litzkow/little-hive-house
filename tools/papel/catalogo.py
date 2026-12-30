"""O catálogo da papelaria: escreve tools/papel/catalogo.json (lido por tools/build.py) e as imagens da loja.
assets/art/_paper/<id>.webp (site), assets/email/paper/<id>.jpg (e-mails, Stripe), assets/print/_paper/<id>.jpg e <id>_v.jpg (impressão)."""
import os; LOTE=f'/tmp/lote-{os.getpid()}.png'
import json,pathlib,sys
from PIL import Image
import linguas as G, lugares as U, arte as A, dentro as N, cartas as K
R=pathlib.Path('/home/claude/little-hive-house')
TIPOS={'bookmark':{'name':'Bookmark','size':'2 × 7 in','price':4.99,'bundle':{'size':3,'price':12}},'sticker':{'name':'Sticker','size':'2 × 2 in','price':3.5,'bundle':{'size':3,'price':9},'more':[[6,15],[12,24]]},
 'sticker-big':{'name':'Large sticker','size':'3 × 3 in','price':4.5,'bundle':{'size':3,'price':12},'more':[[6,21],[12,36]]},'card':{'name':'Card','size':'5 × 7 in','price':5.99,'bundle':{'size':5,'price':20}}}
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
FORA_ADESIVO=['bee-kind','_gift']
# adesivo se vende em pacote (pesquisa de 30/dez/2026): 6 por $12 e 12 (uma folha inteira) por $18
KITS={'sticker':{
 'dogs':('The dog lover pack, 6 stickers',12,['furry-friends/dog-mom-classic', 'furry-friends/who-rescued-who-classic', 'furry-friends/life-is-ruff', 'furry-friends/walk-time-painted', 'furry-friends/fetch-expert-painted', 'bumper-stickers/dog-on-board']),
 'cats':('The cat lover pack, 6 stickers',12,['furry-friends/cat-mom-classic', 'furry-friends/crazy-cat-lady-classic', 'furry-friends/if-i-fits-i-sits', 'furry-friends/personal-space-painted', 'furry-friends/purr-more-painted', 'furry-friends/bird-watcher']),
 'readers':('The book lover pack, 6 stickers',12,['home-notes/just-one-more-chapter-painted', 'fall/falling-for-books-painted', 'home-notes/quiet-time-painted', 'home-notes/tea-for-two-painted', 'storybook-classics/the-secret-garden-painted', 'storybook-classics/little-women-painted']),
 'coffee':('The coffee pack, 6 stickers',12,['kitchen-words/but-first-coffee-classic', 'kitchen-words/rise-and-shine-painted', 'kitchen-words/life-happens-coffee-helps', 'bumper-stickers/running-on-coffee-painted', 'home-notes/slow-mornings-painted', 'americana/pie-and-coffee-painted']),
 'road-trip':('The road trip pack, 6 stickers',12,['bumper-stickers/take-the-scenic-route-painted', 'bumper-stickers/adventure-awaits-painted', 'bumper-stickers/road-trip-ready', 'bumper-stickers/keep-it-weird-painted', 'bumper-stickers/i-brake-for-coffee', 'americana/the-mother-road-painted']),
 'faith':('The faith pack, 6 stickers',12,['faith-christian/faith-hope-love', 'faith-christian/be-still-and-know', 'faith-christian/i-can-do-all-things', 'faith-christian/love-never-fails', 'faith-christian/the-joy-of-the-lord', 'faith-christian/trust-in-the-lord']),
 'parks':('The national parks pack, 12 stickers',18,['places/yellowstone-poster', 'places/yosemite-poster', 'places/grand-canyon-poster', 'places/zion-poster', 'places/arches-poster', 'places/glacier-poster', 'places/grand-teton-poster', 'places/acadia-poster', 'places/rocky-mountains-poster', 'places/great-smoky-mountains-poster', 'places/everglades-poster', 'places/crater-lake-poster']),
 'cities':('The American cities pack, 12 stickers',18,['places/new-york-poster', 'places/san-francisco-poster', 'places/chicago-poster', 'places/new-orleans-poster', 'places/nashville-poster', 'places/boston-poster', 'places/seattle-poster', 'places/miami-beach-poster', 'places/las-vegas-poster', 'places/austin-poster', 'places/savannah-poster', 'places/los-angeles-poster']),
 'world':('The world traveler pack, 12 stickers',18,['world/paris-poster', 'world/santorini-poster', 'world/kyoto-poster', 'world/venice-poster', 'world/london-poster', 'world/rome-poster', 'world/rio-de-janeiro-poster', 'world/lisbon-poster', 'world/amsterdam-poster', 'world/prague-poster', 'world/machu-picchu-poster', 'world/cape-town-poster']),
 'art':('The great art pack, 12 stickers',18,['great-masters/the-starry-night-painted', 'great-masters/the-great-wave-painted', 'great-masters/almond-blossom-painted', 'great-masters/water-lilies-painted', 'great-masters/sunflowers-painted', 'great-masters/red-fuji-painted', 'great-masters/cafe-terrace-at-night-painted', 'great-masters/strawberry-thief-painted', 'great-masters/the-goldfinch-painted', 'great-masters/irises-painted', 'great-masters/impression-sunrise-painted', 'great-masters/birch-forest-painted']),
 'words':('The kind words pack, 12 stickers',18,['wise-words/grow-at-your-own-pace-painted', 'wise-words/choose-joy-painted', 'wise-words/bloom-where-you-are-painted', 'wise-words/stay-curious-painted', 'wise-words/find-the-good-painted', 'wise-words/you-are-enough-painted', 'wise-words/be-a-little-kinder-painted', 'wise-words/joy-lives-here-painted', 'wise-words/take-a-breath-painted', 'wise-words/keep-going-painted', 'wise-words/one-day-at-a-time-painted', 'wise-words/start-where-you-are-painted']),
 'food':('The American food pack, 12 stickers',18,['american-flavors/apple-pie-painted', 'american-flavors/mac-and-cheese-painted', 'american-flavors/lobster-roll-painted', 'american-flavors/cheeseburger-painted', 'american-flavors/hot-dog-painted', 'american-flavors/deep-dish-pizza-painted', 'american-flavors/pancakes-painted', 'american-flavors/key-lime-pie-painted', 'american-flavors/smores-painted', 'american-flavors/chocolate-chip-cookies-painted', 'american-flavors/lemonade-painted', 'american-flavors/sweet-tea-painted']),
 'classics':('The storybook pack, 12 stickers',18,['storybook-classics/alice-in-wonderland-painted', 'storybook-classics/the-secret-garden-painted', 'storybook-classics/treasure-island-painted', 'storybook-classics/peter-pan-painted', 'storybook-classics/little-women-painted', 'storybook-classics/pride-and-prejudice-painted', 'storybook-classics/anne-of-green-gables-painted', 'storybook-classics/sherlock-holmes-painted', 'storybook-classics/the-jungle-book-painted', 'storybook-classics/the-wind-in-the-willows-painted', 'storybook-classics/frankenstein-painted', 'storybook-classics/don-quixote-painted']),
 'fairy-tales':('The fairy tale pack, 12 stickers',18,['fairy-tales/cinderella-painted', 'fairy-tales/sleeping-beauty-painted', 'fairy-tales/snow-white-painted', 'fairy-tales/rapunzel-painted', 'fairy-tales/the-little-mermaid-painted', 'fairy-tales/beauty-and-the-beast-painted', 'fairy-tales/little-red-riding-hood-painted', 'fairy-tales/thumbelina-painted', 'fairy-tales/puss-in-boots-painted', 'fairy-tales/the-snow-queen-painted', 'fairy-tales/the-frog-prince-painted', 'fairy-tales/jack-and-the-beanstalk-painted']),
 'christmas':('The Christmas pack, 12 stickers',18,['christmas/merry-christmas-painted', 'christmas/let-it-snow-painted', 'christmas/holly-jolly-painted', 'christmas/noel-painted', 'christmas/santas-workshop-painted', 'christmas/christmas-magic-painted', 'christmas/nice-list-painted', 'christmas/merry-and-bright-painted', 'christmas/warm-wishes-painted', 'christmas/christmas-cookies-painted', 'christmas/oh-christmas-tree-painted', 'christmas/peace-on-earth-painted'])},
 'card':{'occasions':('The every occasion set, 5 cards',20,['birthday-blush','thank-you-sage','thinking-of-you','love-burgundy','get-well-tea'])}}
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
    if len(sys.argv)<2: K.imagens()
