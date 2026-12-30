"""Marca-páginas nas 10 línguas (29 dez 2026). O inglês fica como foi aprovado; as outras línguas são a frase que se diz de
verdade em cada uma, nunca palavra por palavra. As palavras de um povo (saudade, amore, merci...) ficam na língua delas.
"|" marca onde a linha pode quebrar melhor."""
import re,pathlib,html
import arte as A, lote as B
LG=['pt','es','fr','fil','vi','zh','ko','ru','ar']
t=lambda *v: dict(zip(LG,v))
FR={
'one-more-chapter':t('só mais|um|capítulo','un capítulo|más','encore|un chapitre','isang kabanata|na lang','thêm một|chương nữa','再看|一章','딱|한 장만 더','ещё одна|глава','فصل واحد|بعد'),
'dream-a-little':t('sonhe|mais um|pouquinho','sueña|un poco|más','rêve encore|un peu','mangarap pa|nang kaunti','mơ thêm|chút nữa','再多做|一会儿梦','조금만 더|꿈꿔요','помечтай|ещё немного','احلم|قليلًا بعد'),
'good-night-stories':t('histórias|de boa-noite','cuentos|de buenas|noches','histoires|du soir','mga kuwento|bago matulog','chuyện kể|trước giờ ngủ','睡前|故事','잠자리|이야기','сказки|на ночь','حكايات|قبل النوم'),
'one-page-at-a-time':t('uma página|de cada vez','una página|a la vez','une page|à la fois','isa-isang|pahina','từng trang|một','一页一页|慢慢读','한 번에|한 쪽씩','страница|за страницей','صفحة|بعد صفحة'),
'stay-up-read-late':None,
'stay-up-late':t('durma tarde,|leia mais','trasnocha|leyendo','veille tard,|lis encore','magpuyat|sa pagbabasa','thức khuya|đọc sách','熬夜|看书','밤늦도록|책 읽기','читай|допоздна','اسهر|مع كتاب'),
'bloom':t('floresça|no seu|tempo','florece|a tu ritmo','fleuris|à ton rythme','mamukadkad|sa sarili mong|panahon','nở hoa|theo nhịp|của bạn','按自己的|节奏绽放','나만의 속도로|피어나요','расцветай|в своём|ритме','أزهر|على مهلك'),
'grow-slowly':t('cresça|devagar|e forte','crece|despacio|y fuerte','grandis|lentement|et sûrement','lumago nang|dahan-dahan|at matatag','lớn chậm|mà vững','慢慢长|稳稳长','천천히|단단하게|자라요','расти|медленно,|но крепко','انمُ ببطء|وبقوة'),
'wild-and-free':t('livre|e selvagem','salvaje|y libre','sauvage|et libre','malaya|at ligaw','hoang dã|và tự do','自由|自在','자유롭게','дикая|и свободная','حُرّ|وطليق'),
'this-too-shall-pass':t('isso também|vai passar','esto también|pasará','ça aussi,|ça passera','lilipas|din ito','rồi chuyện này|cũng sẽ qua','这也会|过去的','이 또한|지나가리라','и это|пройдёт','وهذا أيضًا|سيمضي'),
'for-you-mom':t('para a|melhor mãe|do mundo','para la|mejor mamá|del mundo','à la meilleure|maman|du monde','para sa|pinakamahusay|na nanay','tặng mẹ|tuyệt vời|nhất','献给|最棒的|妈妈','세상에서|제일 좋은|엄마에게','лучшей|маме|на свете','إلى أفضل|أم في العالم'),
'thank-you-teacher':t('obrigado por|me ajudar|a crescer','gracias por|ayudarme|a crecer','merci de|m’avoir aidé|à grandir','salamat sa|pagtulong|mong lumago ako','cảm ơn thầy cô|đã giúp em|trưởng thành','谢谢您|陪我成长','자라게|도와주셔서|감사해요','спасибо, что|помогли мне|вырасти','شكرًا لأنك|ساعدتني|على النمو'),
'grandma-garden':t('o jardim|de histórias|da vovó','el jardín|de cuentos|de la abuela','le jardin|d’histoires|de mamie','hardin ng|mga kuwento|ni lola','vườn chuyện|của bà','奶奶的|故事花园','할머니의|이야기 정원','бабушкин|сад историй','حديقة حكايات|جدتي'),
'lost-in-a-book':t('perdido|num bom|livro','perdido|en un buen|libro','perdu|dans un bon|livre','nawawala|sa magandang|aklat','lạc vào|một cuốn|sách hay','沉浸在|一本好书里','좋은 책에|푹 빠져','с головой|в книге','تائه في|كتاب جميل'),
'into-the-woods':t('no silêncio|da floresta','en la calma|del bosque','au calme|de la forêt','sa tahimik|na gubat','vào rừng|yên tĩnh','走进|安静的|森林','고요한|숲속으로','в тихий|лес','إلى هدوء|الغابة'),
'find-the-quiet':t('encontre|o seu|silêncio','encuentra|tu calma','trouve|ton calme','hanapin ang|iyong|katahimikan','tìm khoảng|lặng|của mình','找到自己的|那份宁静','나만의|고요를 찾아서','найди|свою|тишину','جِد|سكينتك'),
'the-mountains':t('as árvores|mandam|um oi','saludos|desde|los árboles','bonjour|de la part|des arbres','kumusta|mula sa|mga puno','lời chào|từ rừng cây','来自树林的|问候','나무들이|보내는|인사','привет|от деревьев','تحية|من الأشجار'),
'winter-reading':t('dias frios,|bons livros','días de frío,|buenos libros','jours d’hiver,|bons livres','malamig na araw,|magandang aklat','ngày đông|đọc sách','冬日|读书天','겨울날의|독서','зимние дни|с книгой','أيام الشتاء|والكتب'),
'be-still':t('Aquietai-vos|e sabei que|eu sou Deus','Estad quietos,|y conoced que|yo soy Dios','Arrêtez, et|sachez que|je suis Dieu','Magsitigil kayo,|at kilalanin na|ako ang Dios','Hãy yên lặng|và biết rằng ta là|Đức Chúa Trời','你们要休息，|要知道|我是神','가만히 있어|내가 하나님 됨을|알지어다','Остановитесь|и познайте,|что Я — Бог','كفّوا واعلموا|أني أنا الله'),
'love-never-fails':t('O amor|nunca falha','El amor|nunca deja|de ser','L’amour|ne périt|jamais','Ang pag-ibig ay|hindi nagkukulang','Tình yêu thương|chẳng hề|hư mất','爱是|永不止息','사랑은 언제까지든지|떨어지지 아니하나','Любовь|никогда|не перестаёт','المحبة|لا تسقط أبداً'),
'the-lord-is-my-shepherd':t('O Senhor|é o meu|pastor','El Señor|es mi pastor','L’Éternel|est mon|berger','Ang Panginoon|ay aking|pastor','Đức Giê-hô-va|là Đấng|chăn giữ tôi','耶和华是|我的牧者','여호와는|나의 목자시니','Господь —|Пастырь мой','الرب|راعيّ'),
'faith-hope-love':t('fé,|esperança|e amor','fe,|esperanza|y amor','foi,|espérance,|amour','pananalig,|pag-asa,|pag-ibig','đức tin,|hy vọng,|yêu thương','信、望、爱','믿음,|소망, 사랑','вера,|надежда,|любовь','الإيمان|والرجاء|والمحبة'),
'be-strong':t('Seja forte|e corajoso','Esfuérzate|y sé valiente','Fortifie-toi|et prends|courage','Magpakalakas ka|at magpakatapang','Hãy vững lòng|bền chí','你当|刚强壮胆','강하고|담대하라','Будь твёрд|и мужествен','تشدّد|وتشجّع'),
'tudo-posso':t('Tudo posso|naquele que|me fortalece','Todo lo puedo|en Cristo que|me fortalece','Je puis tout|par celui qui|me fortifie','Lahat ay magagawa ko|sa kaniya na|nagpapalakas sa akin','Tôi làm được|mọi sự nhờ Đấng|ban thêm sức','我靠着那加给我|力量的，|凡事都能做','내게 능력 주시는 자|안에서 모든 것을|할 수 있느니라','Всё могу|в укрепляющем|меня Иисусе','أستطيع كل شيء|في المسيح|الذي يقويني'),
'page-by-page':t('devagar,|página|por página','despacio,|página|a página','doucement,|page|après page','dahan-dahan,|pahina|bawat pahina','chậm rãi,|từng trang|một','慢慢来，|一页又一页','천천히,|한 쪽 한 쪽','не спеша,|страница|за страницей','على مهل،|صفحة|بعد صفحة'),
'breathe':t('respire|e leia','respira|y lee','respire|et lis','huminga|at magbasa','hít thở|và đọc','呼吸，|阅读','숨 쉬고|읽어요','дыши|и читай','تنفّس|واقرأ'),
'one-day':t('um dia|de cada|vez','un día|a la vez','un jour|à la fois','isang araw|sa bawat|pagkakataon','từng ngày|một','一天|一天来','하루|하루씩','день|за днём','يومًا|بيوم'),
}
FR.pop('stay-up-read-late')
REF={'be-still':t('SALMO 46:10','SALMO 46:10','PSAUME 46:10','AWIT 46:10','THI THIÊN 46:10','诗篇 46:10','시편 46:10','ПСАЛОМ 45:11','مزمور 46:10'),
'love-never-fails':t('1 CORÍNTIOS 13:8','1 CORINTIOS 13:8','1 CORINTHIENS 13:8','1 CORINTO 13:8','1 CÔ-RINH-TÔ 13:8','哥林多前书 13:8','고린도전서 13:8','1 КОР. 13:8','1 كورنثوس 13:8'),
'faith-hope-love':t('1 CORÍNTIOS 13:13','1 CORINTIOS 13:13','1 CORINTHIENS 13:13','1 CORINTO 13:13','1 CÔ-RINH-TÔ 13:13','哥林多前书 13:13','고린도전서 13:13','1 КОР. 13:13','1 كورنثوس 13:13'),
'the-lord-is-my-shepherd':t('SALMO 23:1','SALMO 23:1','PSAUME 23:1','AWIT 23:1','THI THIÊN 23:1','诗篇 23:1','시편 23:1','ПСАЛОМ 22:1','مزمور 23:1'),
'be-strong':t('JOSUÉ 1:9','JOSUÉ 1:9','JOSUÉ 1:9','JOSUE 1:9','GIÔ-SUÊ 1:9','约书亚记 1:9','여호수아 1:9','ИИСУС НАВИН 1:9','يشوع 1:9'),
'tudo-posso':t('FILIPENSES 4:13','FILIPENSES 4:13','PHILIPPIENS 4:13','FILIPOS 4:13','PHI-LÍP 4:13','腓立比书 4:13','빌립보서 4:13','ФИЛИПП. 4:13','فيلبي 4:13')}
# "tudo-posso" era português: agora é a versão em inglês do desenho, com as outras línguas ao lado
B.V['tudo-posso']=('be-still',[(a,b) for a,b in B.V['tudo-posso'][1] if not a.startswith('>')]+[B.tx('Be still','I can do'),B.tx('and know','all things through'),B.tx('that I am God','Christ'),B.tx('PSALM 46:10','PHILIPPIANS 4:13')])
B.V['tudo-posso']=('be-still',[x for x in B.V['tudo-posso'][1] if not x[0].startswith('font-size')]+[('font-size="96"','font-size="86"'),('font-size="60"','font-size="46"'),('font-size="56"','font-size="64"')])
# a coleção da noite também com um cachorrinho em cima dos livros (Thiago, 30/dez/2026)
CAO=['one-more-chapter','dream-a-little','good-night-stories','one-page-at-a-time','stay-up-late']
for _k in CAO:
    FR[_k+'-dog']=FR[_k]
    if _k in B.V: B.V[_k+'-dog']=('one-more-chapter-dog',B.V[_k][1])
SO_EMPRESA=[k for k in B.K if k=='bee-still' or (k in B.V and B.V[k][0]=='bee-still')]
REPETE=['so-mais-um-capitulo','un-capitulo-mas','para-minha-mae','o-senhor-e-o-meu-pastor']   # já são línguas de outro desenho
PALAVRAS=[k for k in B.K if k=='saudade' or (k in B.V and B.V[k][0]=='saudade')]+['waheguru','ganbatte']
BASE=list(FR)
VENDA=BASE+PALAVRAS
NO={'one-more-chapter':(300,985,430,330),'one-more-chapter-dog':(300,985,430,330),'bloom':(300,300,430,300),'lost-in-a-book':(300,300,480,320),'page-by-page':(300,1555,320,280),'be-still':(300,1348,365,230)}
FON={'zh':'nsc','ko':'nkr','ar':'ami'}
TEXTO=re.compile(r'<text [^>]*>[^<]*</text>')
def base(k): return B.V[k][0] if k in B.V else k
def corpo(k,l):
    """A arte com as palavras em inglês trocadas pela frase da língua, que o navegador ajusta ao espaço (class=cabe)."""
    s=B.out(k); b=base(k); cor=re.search(r'<text [^>]*font-family="(?:play|cor)"[^>]*fill="(#\w+)"',s) or re.search(r'<text [^>]*fill="(#\w+)"',s); c=cor.group(1)
    ref=re.findall(r'<text [^>]*fill="(#\w+)"[^>]*>[^<]*</text>',s)[-1]
    s=TEXTO.sub('',s); x,y,w,h=NO[b]; f=FON.get(l,'play'); est='italic' if f=='play' else 'normal'
    s+=f'<g class="cabe" data-w="{w}" data-h="{h}" data-x="{x}" data-y="{y}" data-l="{l}" font-family="{f}" font-style="{est}" font-weight="{600 if f=="play" else 700}" fill="{c}" text-anchor="middle" {"direction=rtl" if l=="ar" else ""} data-t="{html.escape(FR[k][l])}"></g>'
    if k in REF: s+=f'<g class="ref" data-t="{html.escape(REF[k][l])}" data-l="{l}" fill="{ref}" font-family="{ {"zh":"nsc","ko":"nkr","ar":"ami","ru":"jost"}.get(l,"jos")}" text-anchor="middle" font-weight="600"></g>'
    return s
def sem_palavras(k):
    """A mesma arte sem a frase, para o personalizador: (svg, [x,y,largura,altura], cor da letra)."""
    s=B.out(k); c=(re.search(r'<text [^>]*font-family="(?:play|cor)"[^>]*fill="(#\w+)"',s) or re.search(r'<text [^>]*fill="(#\w+)"',s)).group(1); u='b-'+k
    return TEXTO.sub('',s).replace('id="','id="'+u+'_').replace('url(#','url(#'+u+'_'),list(NO[base(k)]),c
def svg(k,l):
    if l=='en' or k not in FR: return B.svgk(k)
    u=f'{k}-{l}'; return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 2100" width="100%" height="100%" style="display:block">'+corpo(k,l).replace('id="','id="'+u+'_').replace('url(#','url(#'+u+'_')+'</svg>'
JS=r'''<script>document.fonts.ready.then(async()=>{const NS='http://www.w3.org/2000/svg';
const fam=new Set([...document.querySelectorAll('.cabe,.ref')].map(g=>[g.getAttribute('font-style')||'normal',g.getAttribute('font-weight'),g.getAttribute('font-family'),g.dataset.t].join('~')));
await Promise.all([...fam].map(x=>{const[s,w,f,t]=x.split('~');return document.fonts.load(`${s} ${w} 40px ${f}`,t)}));
document.querySelectorAll('.cabe').forEach(g=>{let L=g.dataset.t.split('|');const d=g.dataset,W=+d.w,H=+d.h,k={zh:1.28,ko:1.3,ar:1.5}[d.l]||1.08,mx=+d.max||{zh:104,ko:92,ar:104}[d.l]||100;
let L2=L;if(d.l!=='zh'&&!d.fixo){const W0=d.t.replace(/\|/g,' ').split(' '),m=document.createElementNS(NS,'text');m.setAttribute('font-size',100);g.append(m);const len=t=>{m.textContent=t;return m.getComputedTextLength()};
const sz=A=>Math.min(mx,100*W/Math.max(...A.map(len)),H/(A.length*k));let best=sz(L)*1.16;for(let b=0;b<(1<<(W0.length-1));b++){const A=[[W0[0]]];for(let i=1;i<W0.length;i++)(b>>(i-1)&1)?A.push([W0[i]]):A[A.length-1].push(W0[i]);if(A.length>4)continue;if(A.length>1&&A.some(x=>x.join('').replace(/[^\p{L}]/gu,'').length<3))continue;const T=A.map(x=>x.join(' ')),z=sz(T);if(z>best+.5){best=z;L2=T}}m.remove()}L=L2;
const els=L.map(t=>{const e=document.createElementNS(NS,'text');e.textContent=t;e.setAttribute('font-size',100);g.append(e);return e});
const w=Math.max(...els.map(e=>e.getComputedTextLength())),s=Math.min(mx,100*W/w,H/(L.length*k));const T=L.length*s*k;let y=+d.y-T/2;
els.forEach(e=>{e.setAttribute('font-size',s.toFixed(1));e.setAttribute('x',d.x);e.setAttribute('y',(y+s*k*({ar:.68}[d.l]||.77)).toFixed(1));y+=s*k});g.dataset.s=s.toFixed(0)});
document.querySelectorAll('.ref').forEach(g=>{const e=document.createElementNS(NS,'text');e.textContent=g.dataset.t;if(g.dataset.l==='ar')e.setAttribute('direction','rtl');e.setAttribute('x',300);e.setAttribute('y',1514);e.setAttribute('font-size',26);if(!['ar','zh','ko'].includes(g.dataset.l))e.setAttribute('letter-spacing',4);g.append(e);const w=e.getComputedTextLength();if(w>340)e.setAttribute('font-size',26*340/w)})});</script>'''
N=pathlib.Path('/home/claude/papel/f/node_modules/@fontsource')
def css():
    o=''
    for p,f in(('noto-serif-sc','nsc'),('noto-serif-kr','nkr'),('amiri','ami')):
        c=(N/p/'700.css').read_text(); o+=re.sub(r"font-family: '[^']+'",f'font-family: {f}',c).replace('./files/',f'file://{N}/{p}/files/')
    return '<style>'+o+'</style>'
LV={'en':'books|I loved','pt':'livros|que amei','es':'libros|que amé','fr':'livres que|j’ai aimés','fil':'mga aklat na|minahal ko','vi':'sách|tôi yêu','zh':'我喜欢的书','ko':'내가 사랑한|책들','ru':'любимые|книги','ar':'كتب|أحببتها'}
def verso(k,l):
    """Verso na língua da frente; sem moldura perto da borda, para um milímetro de diferença não aparecer."""
    bg,c=A.VERSO[base(k)]
    if k in B.V:
        for x,y in B.V[k][1]:
            if x==bg: bg=y
            if x==c: c=y
    return papel_verso(l,bg,c)
def papel_verso(l,bg,c):
    f=FON.get(l,'play'); o=A.R(0,0,600,2100,bg)+f'<g class="cabe" data-w="440" data-h="230" data-x="300" data-y="265" data-l="{l}" font-family="{f}" font-style="{"italic" if f=="play" else "normal"}" font-weight="{600 if f=="play" else 700}" fill="{c}" text-anchor="middle" data-t="{LV[l]}"></g>'
    for i in range(14): o+=A.R(90,470+i*100,420,3,c,0,'opacity=".45"')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 2100" width="100%" height="100%" style="display:block">'+o+A.P(A.hexa(300,1925,30),'none',A.st(c,4))+A.T(300,2008,'LITTLE HIVE HOUSE','jos',23,c,600,5)+'</svg>'
if __name__=='__main__':
    print(len(BASE),'frases x 10 =',len(BASE)*10,'+',len(PALAVRAS),'palavras; empresa',SO_EMPRESA)
    todos=[(k,l) for k in BASE for l in ['en']+LG]
    for a in range(0,len(todos),60):
        A.shot(css()+'<div style="padding:10px;background:#ddd;display:flex;flex-wrap:wrap;gap:8px;width:2000px">'+''.join(f'<div style="width:190px;height:665px">{svg(k,l)}</div>' for k,l in todos[a:a+60])+'</div>'+JS,f'/tmp/L{a//60}.png',2000,4060)
