"""Cartões 5 × 7 dobrados (30/dez/2026), no padrão do cartão de Natal que o Thiago fez para a Maria Clara e a Gabi: papel com cor
só na capa. Por dentro e atrás é papel branco, com pouca tinta (aprovado em 30/dez/2026): à esquerda um desenho pequeno da capa,
à direita a frase e um enfeite no pé, e atrás só o nome da loja.
Frente: pintura (ChatGPT, gpt/ct) ou desenho meu (coroa de folhas, árvore). C[nome] = um cartão; imagens() faz frente, dentro e verso."""
import base64,html,io,math,pathlib,random,re
from PIL import Image
import linguas as G, arte as A, dentro as N
LG=N.LG; D=pathlib.Path('/home/claude/papel/gpt/ct'); S=pathlib.Path(__file__).parent
T={k:v.split('|') for k,v in {
'birthday':'Happy Birthday|Feliz aniversário|Feliz cumpleaños|Joyeux anniversaire|Maligayang kaarawan|Chúc mừng sinh nhật|生日快乐|생일 축하해요|С днём рождения|عيد ميلاد سعيد',
'wedding':'To the two of you|Para vocês dois|Para ustedes dos|À vous deux|Para sa inyong dalawa|Gửi hai bạn|献给你们|두 분께|Вам двоим|إليكما',
'anniversary':'Happy Anniversary|Feliz aniversário de casamento|Feliz aniversario de bodas|Joyeux anniversaire de mariage|Maligayang anibersaryo|Mừng kỷ niệm ngày cưới|结婚纪念日快乐|결혼기념일을 축하해요|С годовщиной свадьбы|ذكرى زواج سعيدة',
'mom':'I love you, Mom|Eu te amo, mãe|Te quiero, mamá|Je t’aime, maman|Mahal kita, Nanay|Con yêu mẹ|妈妈，我爱你|엄마, 사랑해요|Мама, я тебя люблю|أحبك يا أمي',
'dad':'Thank you, Dad|Obrigado, pai|Gracias, papá|Merci, papa|Salamat, Tatay|Cảm ơn ba|谢谢你，爸爸|아빠, 고마워요|Спасибо, папа|شكرًا يا أبي',
'baby':'Welcome, little one|Bem-vindo, pequenino|Bienvenido, pequeñito|Bienvenue, petit trésor|Maligayang pagdating, munti|Chào bé yêu|欢迎你，小宝贝|반가워, 아가야|С рождением, малыш|أهلًا أيها الصغير',
'thanks':'Thank you|Obrigado|Gracias|Merci|Salamat|Cảm ơn|谢谢你|고마워요|Спасибо|شكرًا',
'love':'I love you|Eu te amo|Te amo|Je t’aime|Mahal kita|Anh yêu em|我爱你|사랑해|Я тебя люблю|أحبك',
'home':'Home, sweet new home|Lar, novo e doce lar|Hogar, nuevo y dulce hogar|Un nouveau chez-toi|Bagong tahanan, bagong saya|Mừng nhà mới|乔迁之喜|새 보금자리를 축하해요|С новосельем|بيت جديد مبارك',
'noel':'Merry Christmas|Feliz Natal|Feliz Navidad|Joyeux Noël|Maligayang Pasko|Giáng sinh an lành|圣诞快乐|메리 크리스마스|С Рождеством|عيد ميلاد مجيد',
'grad':'Congratulations, graduate!|Parabéns pela formatura!|¡Felicidades por tu graduación!|Félicitations pour ton diplôme !|Maligayang pagtatapos!|Chúc mừng tốt nghiệp!|毕业快乐！|졸업을 축하해요!|С выпуском!|مبارك التخرّج!',
'getwell':'Get well soon|Melhoras!|Que te mejores pronto|Bon rétablissement|Magpagaling ka|Mau khỏe nhé|早日康复|얼른 나으세요|Выздоравливай!|سلامتك',
'thinking':'Thinking of you|Pensando em você|Pensando en ti|Je pense à toi|Iniisip kita|Nhớ đến bạn|想念你|당신을 생각하며|Думаю о тебе|أفكّر فيك',
'sympathy':'With love and sympathy|Com carinho e pesar|Con cariño y consuelo|Avec toute notre affection|Taos-pusong pakikiramay|Xin chia buồn cùng bạn|深切慰问|깊은 위로를 전합니다|С любовью и сочувствием|مع المحبة والمواساة',
'cat':'Home is where the cat is|Lar é onde o gato está|Mi hogar es donde está el gato|Ma maison, c’est là où est le chat|Ang tahanan ay kung nasaan ang pusa|Nơi nào có mèo, nơi đó là nhà|有猫的地方就是家|고양이가 있는 곳이 집이에요|Дом там, где кот|البيت حيث تكون القطة',
'teacher':'Thank you, teacher|Obrigado por ensinar|Gracias por enseñar|Merci de m’avoir appris|Salamat po, guro|Cảm ơn thầy cô|谢谢老师|선생님, 감사합니다|Спасибо, учитель|شكرًا يا معلّمي',
'thanksgiving':'Happy Thanksgiving|Feliz Ação de Graças|Feliz Acción de Gracias|Joyeux Thanksgiving|Maligayang Thanksgiving|Mừng Lễ Tạ ơn|感恩节快乐|추수감사절을 축하해요|С Днём благодарения|عيد شكر سعيد',
'halloween':'Happy Halloween|Feliz Halloween|Feliz Halloween|Joyeux Halloween|Maligayang Halloween|Halloween vui vẻ|万圣节快乐|해피 핼러윈|Счастливого Хэллоуина|هالوين سعيد',
'easter':'Happy Easter|Feliz Páscoa|Felices Pascuas|Joyeuses Pâques|Maligayang Pasko ng Pagkabuhay|Phục sinh vui vẻ|复活节快乐|부활절을 축하해요|Счастливой Пасхи|فصح سعيد',
'risen':'He is risen|Ele ressuscitou|Ha resucitado|Il est ressuscité|Siya ay nabuhay|Người đã sống lại|他已复活|그가 부활하셨네|Христос воскрес|المسيح قام',
'baptism':'On your Baptism|No seu batizado|En tu bautizo|Pour ton baptême|Sa iyong binyag|Mừng ngày rửa tội|受洗之喜|세례를 축하합니다|С крещением|في يوم معموديتك',
'communion':'On your First Communion|Na sua Primeira Comunhão|En tu Primera Comunión|Pour ta première communion|Sa iyong Unang Komunyon|Mừng Rước lễ lần đầu|初领圣体之喜|첫영성체를 축하합니다|С Первым Причастием|في يوم مناولتك الأولى',
'confirmation':'On your Confirmation|Na sua Crisma|En tu Confirmación|Pour ta confirmation|Sa iyong Kumpil|Mừng ngày Thêm sức|坚振之喜|견진성사를 축하합니다|С Миропомазанием|في يوم تثبيتك',
'feast':'Happy Feast Day|Feliz dia do seu santo|Feliz día de tu santo|Bonne fête|Maligayang kapistahan|Mừng lễ bổn mạng|主保瞻礼快乐|축일을 축하합니다|С днём ангела|عيد شفيع مبارك'}.items()}
# pintura: arquivo, tema, frase de dentro, título, (x, y, largura, altura), cor do texto, papel de dentro
P={'graduation-books':('CT-FORMATURA-01','family','grad','grad',(500,235,820,300),'#26313f','#EEF5F6'),
'get-well-tea':('CT-MELHORAS-01','kind','getwell','getwell',(455,290,540,320),'#3f4f33','#FBF3DC'),
'christmas-window':('CT-NATAL-01','season','season','noel',(400,230,640,300),'#24465a','#EDF3F4'),
'thinking-of-you':('CT-PENSANDO-01','kind','thinking','thinking',(480,330,500,300),'#29484a','#FBEFEA'),
'sympathy-lilies':('CT-PESAMES-01','kind','sympathy','sympathy',(580,235,600,280),'#2c4460','#F0F3F1'),
'cozy-cat':('CT-PET-01','kind','pet','cat',(440,300,560,300),'#5a3d33','#FAEDEA'),
'teacher-pear':('CT-PROFESSOR-01','thanks','thanks','teacher',(420,290,560,300),'#4f4030','#F8F0E0'),
'thanksgiving-pears':('CT-ACAO-DE-GRACAS-01','season','season','thanksgiving',(505,340,520,300),'#4a3a22','#FAF1DC'),
'halloween-porch':('CT-HALLOWEEN-01','season','kind','halloween',(400,300,560,300),'#5a2f18','#FBEBDB'),
'easter-nest':('CT-PASCOA-01','season','season','easter',(500,270,820,320),'#3d5232','#FBF6DA'),
'baptism-shell':('CT-FE-BATIZADO-01','faith','faith','baptism',(400,235,620,280),'#6b5638',None),
'communion-chalice':('CT-FE-PRIMEIRA-COMUNHAO-01','faith','faith','communion',(500,240,800,280),'#F3DFA6',None),
'confirmation-dove':('CT-FE-CRISMA-01','faith','faith','confirmation',(500,290,820,280),'#FFF4E2',None),
'risen-lilies':('CT-FE-PASCOA-01','faith','peace','risen',(500,230,820,280),'#1f4474',None),
'feast-candle':('CT-FE-DIA-DO-SANTO-01','faith','faith','feast',(480,290,780,280),'#5f3b34',None)}
# coroa: tema, frase, título, papel, papel de dentro, folhas, frutinhas, texto, moldura, forma da folha, estrelas
W={'birthday-blush':('birthday','birthday','birthday','#F6D9D0','#FCF1EC',('#7f9a7c','#5f7d63','#a9bd9f'),('#c25b4e','#e39a86'),'#7a3b34','#c98d7d','olive',1),
'birthday-night':('birthday','birthday','birthday','#1F2F4F','#EDF0F5',('#c9a45c','#a98443','#e2c98d'),('#f3e6c4','#e8b7a0'),'#F6E7C1','#c9a45c','laurel',1),
'birthday-marigold':('birthday','birthday','birthday','#EDB95A','#FDF4E0',('#4f6b4a','#6d8a5c','#39543c'),('#b5432e','#fff3d6'),'#4a2c17','#9c6a22','euca',1),
'wedding-eucalyptus':('family','wedding','wedding','#F4EFE4','#FAF7F0',('#8fa596','#6f8a7c','#b5c5b8'),('#ffffff','#e6d3b3'),'#4d5f55','#b7a77f','euca',0),
'anniversary-gold':('family','anniversary','anniversary','#24483C','#EEF3EE',('#c9a45c','#dcc083','#a98443'),('#f5ead0','#c9605a'),'#F3E3B8','#c9a45c','laurel',0),
'mom-coral':('family','mom','mom','#F3C9BE','#FCF0EC',('#5f7d63','#84a083','#45624b'),('#fff3e8','#b9463f'),'#7b2f34','#bf7a6c','olive',0),
'dad-kraft':('family','dad','dad','#C9A57C','#F6EDE0',('#2f4a43','#48655a','#1f3832'),('#f4e6cb','#8f3b2c'),'#2b2a22','#6d5232','laurel',0),
'baby-stars':('family','baby','baby','#CFE0E8','#F1F6F8',('#7d9c92','#a3bcae','#5f8078'),('#ffffff','#f0c96b'),'#3d5a69','#8fb0bf','euca',1),
'thank-you-sage':('thanks','thanks','thanks','#BFCDB6','#F2F5EE',('#4d6a50','#6d8a68','#36513d'),('#fff8ea','#d98a5b'),'#2f4534','#7c9673','olive',0),
'love-burgundy':('love','love','love','#6B2230','#FAEEEC',('#e8c9b0','#d3a88c','#f5e2cf'),('#f2a19a','#fff1e0'),'#FBE6D3','#c98f7a','laurel',0),
'new-home-olive':('family','home','home','#F2E6CC','#FBF6EA',('#6f7f4e','#8b9a66','#54633a'),('#4b3a4f','#7a5f7b'),'#4b4a2c','#a9986a','olive',0),
'christmas-wreath':('season','season','noel','#A8322D','#FBEFEB',('#d9e2cf','#b8c9ae','#f1f3e6'),('#f3cf7a','#fff6e0'),'#FFF1DA','#e2a98f','olive',1)}
TREE={'christmas-tree':('season','season','noel','#F8F2E8','#F8F2E8','#A8322D','#2F4A3A')}
ordem=['birthday-blush','cozy-cat','wedding-eucalyptus','thank-you-sage','birthday-night','thinking-of-you','love-burgundy','get-well-tea','birthday-marigold','anniversary-gold','teacher-pear','christmas-tree','mom-coral','graduation-books','dad-kraft','christmas-wreath','baby-stars','sympathy-lilies','new-home-olive','easter-nest','christmas-window','thanksgiving-pears','halloween-porch','communion-chalice','baptism-shell','confirmation-dove','risen-lilies','feast-candle']
tema=lambda s:'saints' if s.startswith('saint-') else (P[s][1] if s in P else W[s][0] if s in W else TREE[s][0]); frase=lambda s:(P[s][2] if s in P else W[s][1] if s in W else TREE[s][1]); _tk=lambda s:(P[s][3] if s in P else W[s][2] if s in W else TREE[s][2])
def titulo(s,l): return T[_tk(s)][LG.index(l)]
import novos as V
assert all(len(v)==10 for d in(V.T,V.M) for v in d.values()),[k for d in(V.T,V.M) for k,v in d.items() if len(v)!=10]
T.update(V.T); N.M.update({k:dict(zip(LG,v)) for k,v in V.M.items()}); P.update({k:('CT-'+v[0],*v[1:],None) for k,v in V.P.items()})
nv=list(V.P); velhas=ordem; ordem=[]   # as novas entram no meio das outras
while velhas or nv: ordem+=velhas[:1]+nv[:2]; velhas=velhas[1:]; nv=nv[2:]
_c={}
def b64(f,corta=0):
    if f not in _c:
        im=Image.open(f).convert('RGB'); w,h=im.size
        if corta: im=im.crop((corta,corta,w-corta,h-corta)); w,h=im.size
        t=5/7; im=im.crop(((w-h*t)/2,0,(w+h*t)/2,h)) if w/h>t else im.crop((0,(h-w/t)/2,w,(h+w/t)/2))
        b=io.BytesIO(); im.resize((1500,2100),Image.LANCZOS).save(b,'JPEG',quality=95,subsampling=0); _c[f]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    return _c[f]
def cabe(t,l,x,y,w,h,cor,mx,peso=600):
    f=G.FON.get(l,'play'); t=t.replace(' ','|') if l=='zh' else t
    return f'<g class="cabe" data-max="{mx*{"zh":.95,"ko":.86,"ar":.95}.get(l,1):.0f}" data-w="{w}" data-h="{h}" data-x="{x}" data-y="{y}" data-l="{l}" {"direction=rtl" if l=="ar" else ""} data-t="{html.escape(t)}" font-family="{f}" font-style="{"italic" if f=="play" else "normal"}" font-weight="{peso if f=="play" else 700}" fill="{cor}" text-anchor="middle"></g>'
def moldura(cor,o=1): return f'<g fill="none" stroke="{cor}" opacity="{o}"><rect x="42" y="42" width="916" height="1316" rx="14" stroke-width="3.4"/><rect x="58" y="58" width="884" height="1284" rx="9" stroke-width="1.5" opacity=".75"/></g>'
FOLHA={'olive':'M0 0C10 -15 44 -20 84 0C44 14 12 12 0 0Z','laurel':'M0 0C6 -26 44 -36 88 -4C54 20 16 20 0 0Z','euca':'M0 0C-2 -34 26 -46 52 -30C72 -14 62 16 34 20C16 22 2 14 0 0Z'}
def _folhas(s,pts,r,passo=24,esc=1,fecha=.45,frutas=True):
    """Um ramo ao longo de uma linha de pontos: haste, folhas dos dois lados que diminuem para a ponta, e frutinhas."""
    F,B,bg,forma=W[s][5],W[s][6],W[s][3],W[s][9]; o=f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x,y in pts)}" fill="none" stroke="{F[1]}" stroke-width="{4.6*esc:.1f}" stroke-linecap="round" opacity=".9"/>'
    d=[0]
    for p,q in zip(pts,pts[1:]): d.append(d[-1]+math.dist(p,q))
    tot=d[-1]; fo=[]; fr=''; k=0; n=max(3,int(tot/passo))
    def em(c):
        i=max(1,next((j for j,v in enumerate(d) if v>=c),len(d)-1)); p,q=pts[i-1],pts[i]; u=(c-d[i-1])/((d[i]-d[i-1]) or 1)
        return p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u,math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]))
    for i in range(n+1):
        t=i/n; x,y,g=em(tot*t); lado=1 if i%2 else -1; ab=0 if i==n else lado*(42-14*t+r.uniform(-8,8)); e=esc*(1.15-fecha*t)*r.uniform(.88,1.1)*(.82 if forma=='euca' else 1)
        fo.append((x,y,g+ab,e,F[r.choice((0,0,1,2))],-1 if lado<0 else 1))
        if frutas and i%4==2 and i<n:
            an=math.radians(g-lado*62); L=esc*r.uniform(34,48); bx,by=x+L*math.cos(an),y+L*math.sin(an); q=esc*r.uniform(9,12.5); c=B[k%2]; k+=1
            fr+=f'<path d="M{x:.0f} {y:.0f}L{bx:.0f} {by:.0f}" stroke="{F[1]}" stroke-width="{2.6*esc:.1f}"/><circle cx="{bx:.0f}" cy="{by:.0f}" r="{q:.1f}" fill="{c}"/><circle cx="{bx-q*.3:.0f}" cy="{by-q*.35:.0f}" r="{q*.26:.1f}" fill="#fff" opacity=".55"/>'
    r.shuffle(fo); nerv={'olive':'M6 0L76 -1','laurel':'M6 -1L78 -5','euca':'M4 -2L48 -12'}[forma]
    for x,y,g,e,c,v in fo: o+=f'<g transform="translate({x:.1f} {y:.1f}) rotate({g:.1f}) scale({e:.2f} {e*v:.2f})"><path d="{FOLHA[forma]}" fill="{c}"/><path d="{nerv}" stroke="{bg}" stroke-width="1.8" opacity=".45" fill="none"/></g>'
    return o+fr
def _arco(cx,cy,R,a0,a1,n=50,onda=5): return [(cx+(R+onda*math.sin(i*.6))*math.cos(a0+(a1-a0)*i/n),cy+(R+onda*math.sin(i*.6))*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def _curva(p0,p1,p2,n=40): return [((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]) for t in (i/n for i in range(n+1))]
def _laco(x,y,c,e=1): return f'<g transform="translate({x} {y}) scale({e})" fill="{c}"><path d="M0 0C-26 -34 -84 -40 -88 -6C-90 26 -34 22 0 0Z"/><path d="M0 0C26 -34 84 -40 88 -6C90 26 34 22 0 0Z"/><path d="M-6 4C-20 40 -34 66 -52 92L-30 88L-18 106C-6 72 2 38 4 6Z"/><path d="M6 4C20 40 34 66 52 92L30 88L18 106C6 72 -2 38 -4 6Z"/><ellipse rx="15" ry="13"/><path d="M-70 -10C-50 -14 -30 -10 -14 -3M70 -10C50 -14 30 -10 14 -3" stroke="#000" stroke-width="2" opacity=".18" fill="none"/></g>'
def _estrelas(s,r,zonas):
    c=W[s][8] if W[s][3]!='#EDB95A' else '#fff3d6'; o=''
    for x0,y0,x1,y1,n in zonas:
        for _ in range(n):
            x,y,q=r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(4,12); a=q*.26
            o+=f'<path d="M{x:.0f} {y-q:.1f}L{x+a:.1f} {y-a:.1f}L{x+q:.1f} {y:.0f}L{x+a:.1f} {y+a:.1f}L{x:.0f} {y+q:.1f}L{x-a:.1f} {y+a:.1f}L{x-q:.1f} {y:.0f}L{x-a:.1f} {y-a:.1f}Z" fill="{c}" opacity=".85"/>'
    return o
def arte_folhas(s):
    """O desenho de um cartão de folhas e onde entra o título: coroa, topo (galhos caindo), pe (galhos subindo) ou quadro (moldura de folhas)."""
    f=FORMA[s]; r=random.Random(s); est=W[s][10]; P2=math.pi
    if f=='coroa':
        o=_folhas(s,_arco(500,660,350,P2/2+.12,P2*1.5-.07),r,27,1.12)+_folhas(s,_arco(500,660,350,P2/2-.12,-P2/2+.07),r,27,1.12)+_laco(500,1012,W[s][6][0] if W[s][6][0].lower()!='#ffffff' else W[s][8],1.05)
        return (_estrelas(s,r,[(95,90,905,250,12),(95,1160,905,1300,12)]) if est else '')+o,(500,660,500,400)
    if f=='topo':
        o=''.join(_folhas(s,_curva(a,b,c),r,25,e) for a,b,c,e in[((60,62),(210,250),(150,640),1.15),((190,62),(330,210),(330,480),1.05),((360,62),(430,150),(452,320),.95),((940,62),(790,250),(850,640),1.15),((810,62),(670,210),(670,480),1.05),((640,62),(570,150),(548,320),.95)])
        return (_estrelas(s,r,[(330,520,670,640,8),(120,1130,880,1290,14)]) if est else '')+o,(500,860,760,340)
    if f=='pe':
        o=''.join(_folhas(s,_curva((500,1335),b,c),r,26,e) for b,c,e in[((330,1180),(140,900),1.05),((400,1080),(300,740),1.12),((505,1000),(500,650),1.2),((600,1080),(700,740),1.12),((670,1180),(860,900),1.05)])
        return (_estrelas(s,r,[(100,100,900,190,9),(110,560,300,700,4),(700,560,890,700,4)]) if est else '')+o+_laco(500,1235,W[s][8],1.0),(500,380,780,330)
    o=''
    for a,b in(((118,128),(882,128)),((882,128),(882,1272)),((882,1272),(118,1272)),((118,1272),(118,128))):
        n=40; o+=_folhas(s,[(a[0]+(b[0]-a[0])*i/n+(7*math.sin(i*.7) if a[0]==b[0] else 0),a[1]+(b[1]-a[1])*i/n+(7*math.sin(i*.7) if a[1]==b[1] else 0)) for i in range(n+1)],r,29,.98,.1)
    return o,(500,690,590,420)
FORMA={'birthday-blush':'topo','birthday-night':'pe','birthday-marigold':'coroa','wedding-eucalyptus':'quadro','anniversary-gold':'coroa','mom-coral':'pe','dad-kraft':'quadro','baby-stars':'topo','thank-you-sage':'pe','love-burgundy':'coroa','new-home-olive':'topo','christmas-wreath':'coroa'}
def raminho(s,y=1255):
    """O enfeite de dentro: dois galhinhos com as mesmas folhas da capa."""
    r=random.Random(s+'in'); return _folhas(s,_curva((492,y),(410,y+26),(300,y-14)),r,22,.62)+_folhas(s,_curva((508,y),(590,y+26),(700,y-14)),r,22,.62)
def arvore():
    s=(S/'arvore.svg').read_text(); return s
abre='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1400" width="100%" height="100%" style="display:block">'
def svg(s,l):
    t=titulo(s,l)
    if s in P:
        a,_,_,_,(x,y,w,h),cor,_=P[s]; return abre+f'<image href="{b64(D/(a+".png"),22 if s=="teacher-pear" else 0)}" width="1000" height="1400"/>'+cabe(t,l,x,y,w,h,cor,122)+'</svg>'
    if s in W:
        o,(x,y,w,h)=arte_folhas(s); return abre+f'<rect width="1000" height="1400" fill="{W[s][3]}"/>'+('' if FORMA[s]=='quadro' else moldura(W[s][8]))+o+cabe(t,l,x,y,w,h,W[s][7],132)+'</svg>'
    _,_,_,bg,_,c1,c2=TREE[s]; return abre+f'<rect width="1000" height="1400" fill="{bg}"/>'+moldura(c2)+arvore()+cabe(t,l,500,1040,800,220,c1,118)+f'<g fill="none" stroke="{c2}" stroke-width="3"><path d="M400 1210H478M522 1210H600"/></g><circle cx="500" cy="1210" r="8" fill="#C9A24A"/></svg>'
def cor_dentro(s): return V.DENTRO[s] if s in V.DENTRO else ('#6b4a3a' if s in P and P[s][5] in('#F3DFA6','#FFF4E2') else P[s][5]) if s in P else (W[s][7] if W[s][3] not in('#1F2F4F','#24483C','#6B2230','#A8322D') else W[s][3]) if s in W else TREE[s][6]
FOLHAS_DE={'graduation-books':('#5d6b45','#7d8a5e','#454f33'),'get-well-tea':('#5f7d4b','#86a06c','#46603a'),'christmas-window':('#4c6a4a','#6f8a63','#35503a'),'thinking-of-you':('#6f9a6f','#93b58c','#547a56'),'sympathy-lilies':('#6d8f5c','#91ad7e','#507043'),'teacher-pear':('#77824a','#98a266','#5b6538'),'thanksgiving-pears':('#8a7d3c','#a99a58','#6b612e'),'halloween-porch':('#6f7a3a','#8f9a55','#535c2b'),'easter-nest':('#7a9a55','#9bb676','#5d7a3f'),'baptism-shell':('#a89a78','#c2b697','#8c7f60'),'communion-chalice':('#b08a34','#c9a653','#8f6e25'),'confirmation-dove':('#cf7a4a','#e09a6a','#b4602f'),'risen-lilies':('#1f4f86','#4a76a8','#163c68'),'feast-candle':('#6f8048','#8f9d66','#556434')}
def _pal(s):
    """As folhas do raminho de dentro, nas cores da capa (no papel branco não vai folha branca)."""
    if s in W: v=list(W[s]); esc={'wedding-eucalyptus':None}; v[3]='#ffffff'; return v
    f=FOLHAS_DE.get(s,('#6d8a68','#93ab8c','#4d6a50')); return ['','','','#ffffff','',f,(f[2],f[1]),'','','olive',0]
BRANCAS={'love-burgundy':(('#8d3b4a','#b0606d','#6B2230'),('#d98a86','#6B2230')),'christmas-wreath':(('#5d7a55','#7f9a74','#45613f'),('#A8322D','#c9a24a')),'christmas-tree':(('#2F4A3A','#4f6d5a','#213629'),('#A8322D','#C9A24A'))}
def _com(s,f):
    """Desenha com as folhas de s em papel branco."""
    v=_pal(s)
    if s in BRANCAS: v[5],v[6]=BRANCAS[s]
    v[6]=tuple('#d9b98a' if c.lower() in('#ffffff','#fff3d6','#fff3e8','#fff8ea','#fff1e0','#fff6e0','#f3e6c4','#f5ead0','#f4e6cb') else c for c in v[6])
    old=W.get(s); W[s]=tuple(v)
    try: return f()
    finally:
        if old: W[s]=old
        else: del W[s]
def pata(x,y,r,e=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({e})" fill="#b98a72"><path d="M0 6C-9 6 -17 17 -15 25C-13 33 -5 30 0 30C5 30 13 33 15 25C17 17 9 6 0 6Z"/><ellipse cx="-17" cy="4" rx="5.6" ry="8" transform="rotate(-24 -17 4)"/><ellipse cx="-6.5" cy="-6" rx="5.8" ry="8.6" transform="rotate(-7 -6.5 -6)"/><ellipse cx="6.5" cy="-6" rx="5.8" ry="8.6" transform="rotate(7 6.5 -6)"/><ellipse cx="17" cy="4" rx="5.6" ry="8" transform="rotate(24 17 4)"/></g>'
def pe(s):
    """O enfeite pequeno no pé da página de escrever."""
    if s=='cozy-cat': return pata(438,1256,62)+pata(500,1216,74)+pata(566,1250,66)
    r=random.Random(s+'in'); return _com(s,lambda:_folhas(s,_curva((492,1240),(430,1262),(345,1230)),r,19,.5)+_folhas(s,_curva((508,1240),(570,1262),(655,1230)),r,19,.5))
def miolo(s,l):
    """Por dentro, à direita: papel branco, a frase em cima, um enfeite pequeno no pé, e o resto livre para escrever à mão."""
    return abre+'<rect width="1000" height="1400" fill="#fff"/>'+cabe(N.linhas(N.M[frase(s)][l],l),l,500,300,760,300,cor_dentro(s),62).replace('data-t=','data-fixo="1" data-t=')+pe(s)+'</svg>'
def esquerda(s):
    """Por dentro, à esquerda: papel branco e um desenho pequeno da capa no meio (desenho/<cartão>.webp, tools/papel/recorta.py)."""
    o=abre+'<rect width="1000" height="1400" fill="#fff"/>'; f=S/'desenho'/f'{s}.webp'
    if s in P:
        im=Image.open(f); w,h=im.size; e=min(380/w,330/h); w,h=w*e,h*e
        return o+f'<image href="data:image/webp;base64,{base64.b64encode(f.read_bytes()).decode()}" x="{500-w/2:.0f}" y="{700-h/2:.0f}" width="{w:.0f}" height="{h:.0f}"/></svg>'
    if s in W:
        r=random.Random(s+'esq'); return o+_com(s,lambda:_folhas(s,_curva((500,860),(488,720),(512,545)),r,24,.95)+_folhas(s,_curva((497,800),(455,730),(405,665)),r,22,.7)+_folhas(s,_curva((501,770),(548,705),(598,650)),r,22,.7))+'</svg>'
    return o+f'<g transform="translate(500 700) scale(.42) translate(-500 -430)">{arvore()}</g></svg>'
def verso(s):
    return abre+'<rect width="1000" height="1400" fill="#fff"/><text x="500" y="1282" text-anchor="middle" font-family="jos" font-size="25" font-weight="600" letter-spacing="7" fill="#6a5845">LITTLE HIVE HOUSE</text><text x="500" y="1316" text-anchor="middle" font-family="jos" font-size="21" letter-spacing="1.5" fill="#6a5845">littlehivehouse.com</text></svg>'
def imagens(so=None):
    R=N.R; tmp=f'/tmp/carta-{__import__("os").getpid()}.png'; tudo=[]
    for s in ordem:
        if so and s not in so: continue
        for l in LG: tudo+= [('card/'+s+('' if l=='en' else '-'+l),svg,(s,l)),('card-in/'+s+('' if l=='en' else '-'+l),miolo,(s,l))]
        tudo+=[('card-back/'+s,verso,(s,)),('card-left/'+s,esquerda,(s,))]
    for a in range(0,len(tudo),5):
        g=tudo[a:a+5]; A.shot(G.css()+'<div style="display:flex;width:2500px">'+''.join(f'<div style="width:500px;height:700px;flex:none">{f(*x)}</div>' for _,f,x in g)+'</div>'+G.JS,tmp,2500,700,3)
        im=Image.open(tmp).convert('RGB')
        for n,(nome,_,_) in enumerate(g):
            f=im.crop((n*1500,0,n*1500+1500,2100)); m=Image.new('RGB',(240,240),(255,246,229)); m.paste(f.resize((157,220),Image.LANCZOS),(41,10))
            sai=[('assets/art/_paper','webp',f.resize((600,840),Image.LANCZOS),{'quality':84,'method':6})]
            if not nome.startswith('card-back/'): sai.append(('assets/print/_paper','jpg',f,{'quality':93,'subsampling':0,'dpi':(300,300)}))
            if nome.startswith('card/'): sai.append(('assets/email/paper','jpg',m,{'quality':84}))
            for pasta,ext,i,kw in sai: q=R/pasta/f'{nome}.{ext}'; q.parent.mkdir(parents=True,exist_ok=True); i.save(q,**kw)
if __name__=='__main__':
    import sys
    if sys.argv[1:2]==['prova']:
        g=ordem; k=10
        A.shot(G.css()+'<div style="display:flex;flex-wrap:wrap;gap:14px;padding:14px;background:#a89b8a;width:2400px">'+''.join(f'<div style="width:220px;height:308px;flex:none">{svg(s,sys.argv[2])}</div>' for s in g)+''.join(f'<div style="width:220px;height:308px;flex:none">{miolo(s,sys.argv[2])}</div>' for s in g[:10]+['communion-chalice','risen-lilies'])+'</div>'+G.JS,'/tmp/prova.png',2400,1330,1)
    else: imagens(sys.argv[1:])
