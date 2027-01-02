"""Adesivos redondos (2,5 pol, folha já cortada) e retangulares (3 x 2 pol) (1/jan/2027).

Cada arte daqui só existe no seu formato. O fundo é liso até a borda, sem linha perto do corte: se a folha andar um
pouco na impressora, não aparece. Os nomes só aparecem na loja, nas 10 línguas.

    python3 tools/papel/formatos.py           # põe os nomes e as frases em catalogo.json e tools/i18n
    python3 tools/papel/formatos.py imagens   # desenha (precisa das artes cute-* em assets/print; R=pasta delas)"""
import base64,io,json,os,pathlib,sys
AQUI=pathlib.Path(__file__).resolve().parents[2]
LG=['en','pt','es','fr','fil','vi','zh','ko','ru','ar']
S,J,C='DMSerifDisplay','JosefinSans','Caveat'
# redondo: (desenho, frase de cima, frase de baixo, corpo de cima, corpo de baixo), nomes
RED={
'one-more-chapter':(('book-01','Just one more','chapter',98,98),'Just one more chapter|Só mais um capítulo|Solo un capítulo más|Encore un chapitre|Isa pang kabanata|Thêm một chương nữa thôi|再读一章|딱 한 챕터만 더|Ещё одна глава|فصل واحد بعد'),
'first-coffee':(('cafe-01','But first','coffee',112,112),'But first, coffee|Primeiro, café|Primero, café|D’abord, un café|Kape muna|Cà phê trước đã|先来杯咖啡|일단 커피부터|Сначала кофе|القهوة أولًا'),
'dog-person':(('dog-07','Certified dog','person',98,98),'Certified dog person|Do time dos cachorros|Amante de los perros|Fan officiel des chiens|Certified na mahilig sa aso|Người yêu chó chính hiệu|认证爱狗人士|공인 강아지 덕후|Настоящий собачник|عاشق كلاب معتمد'),
'plant-parent':(('plant-02','Proud plant','parent',98,98),'Proud plant parent|Orgulho das minhas plantas|Orgullo de mis plantas|Fier parent de plantes|Proud plant parent|Tự hào nuôi cây|骄傲的植物家长|자랑스러운 식물 집사|Гордый родитель растений|فخور بنباتاتي'),
'good-night':(('frog-11','Good night','world',108,108),'Good night world|Boa noite, mundo|Buenas noches, mundo|Bonne nuit le monde|Good night, mundo|Chúc thế giới ngủ ngon|晚安，世界|잘 자요, 세상|Спокойной ночи, мир|تصبح على خير يا عالم'),
'if-i-fit':(('cat-01','If I fit','I sit',118,118),'If I fit, I sit|Coube, sentei|Si quepo, me siento|Si je rentre, je m’assois|Kasya ako, uupo ako|Vừa là ngồi|装得下就坐下|들어가면 앉는다|Влез — сел|إن اتسع لي جلست'),
'fueled-by-coffee':(('dino-01','Fueled by','coffee',108,108),'Fueled by coffee|Movido a café|Funciono con café|Je carbure au café|Kape ang lakas ko|Chạy bằng cà phê|咖啡驱动|커피로 충전|Работаю на кофе|أعمل بالقهوة'),
'rainy-days':(('frog-02','Rainy days','welcome',104,100),'Rainy days welcome|Dia de chuva é bem-vindo|Bienvenida la lluvia|Vive la pluie|Welcome ang tag-ulan|Chào ngày mưa|欢迎下雨天|비 오는 날 환영|Дождю рады|أهلًا بالمطر'),
'own-magic':(('magic-02','Make your','own magic',108,100),'Make your own magic|Faça a sua magia|Crea tu propia magia|Créez votre magie|Gumawa ng sariling mahika|Tự tạo phép màu|创造自己的魔法|나만의 마법을 만들어요|Твори своё волшебство|اصنع سحرك بنفسك'),
'currently-reading':(('book-10','Currently','reading',112,108),'Currently reading|Lendo agora|Leyendo ahora|En pleine lecture|Nagbabasa ngayon|Đang đọc sách|正在阅读|지금 읽는 중|Сейчас читаю|أقرأ الآن'),
'hibernation':(('forest-02','Hibernation','mode: on',104,98),'Hibernation mode: on|Modo hibernar: ligado|Modo hibernación: activado|Mode hibernation : activé|Hibernation mode: naka-on|Chế độ ngủ đông: bật|冬眠模式：开启|겨울잠 모드: 켜짐|Режим спячки: включён|وضع السبات: مفعّل'),
'more-space':(('space-02','I need more','space',102,102),'I need more space|Preciso de espaço|Necesito más espacio|J’ai besoin d’espace|Kailangan ko ng space|Tôi cần thêm không gian|我需要更多空间|공간이 더 필요해|Мне нужно больше пространства|أحتاج إلى مزيد من الفضاء'),
'take-it-slow':(('sea-03','Take it','slow',116,116),'Take it slow|Vai com calma|Tómalo con calma|Prenez votre temps|Dahan-dahan lang|Cứ từ từ thôi|慢慢来|천천히 해요|Не спеши|على مهلك'),
'out-of-office':(('space-01','Out of','office',116,112),'Out of office|Fora do escritório|Fuera de la oficina|Absent du bureau|Wala sa opisina|Không có ở văn phòng|不在办公室|부재중|Меня нет на работе|خارج المكتب'),
'free-hugs':(('plant-01','Free','hugs',124,124),'Free hugs|Abraços grátis|Abrazos gratis|Câlins gratuits|Libreng yakap|Ôm miễn phí|免费抱抱|프리 허그|Бесплатные обнимашки|أحضان مجانية'),
'long-dog':(('dog-03','Long dog','short legs',108,100),'Long dog, short legs|Cachorro comprido, perna curta|Perro largo, patas cortas|Chien long, pattes courtes|Mahabang aso, maikling paa|Chó dài, chân ngắn|长身短腿狗|긴 강아지, 짧은 다리|Длинный пёс, короткие лапки|كلب طويل بأرجل قصيرة'),
}
# retangular 3 x 2: (desenho, linhas de palavras (texto, y, corpo, letra, peso), linha para escrever (y) ou None, posição antiga), nomes
RET={
'this-book':(('book-03',[('This book',330,138,S,400),('belongs to',480,138,S,400)],730,1),'This book belongs to|Este livro é de|Este libro es de|Ce livre appartient à|Ang librong ito ay kay|Sách này của|本书属于|이 책의 주인은|Эта книга принадлежит|هذا الكتاب لـ'),
'made-with-love':(('cafe-05',[('Homemade',400,128,S,400),('with love',545,128,S,400),('BEST ENJOYED TODAY',690,46,J,600)],None,1),'Homemade with love|Feito em casa com amor|Hecho en casa con amor|Fait maison avec amour|Lutong-bahay na may pagmamahal|Nhà làm với tình yêu|用爱手工制作|사랑을 담은 홈메이드|Домашнее, с любовью|صُنع في البيت بحب'),
'do-not-disturb':(('dino-07',[('Do not',350,170,S,400),('disturb',515,170,S,400),('dinosaur sleeping',680,92,C,600)],None,1),'Do not disturb, dinosaur sleeping|Não perturbe, dinossauro dormindo|No molestar, dinosaurio durmiendo|Ne pas déranger, dinosaure endormi|Huwag istorbohin, natutulog ang dinosaur|Đừng làm phiền, khủng long đang ngủ|请勿打扰，恐龙在睡觉|방해 금지, 공룡이 자는 중|Не беспокоить, динозавр спит|الرجاء عدم الإزعاج، الديناصور نائم'),
'from-the-garden':(('plant-12',[('From the',320,138,S,400),('garden of',470,138,S,400)],725,1),'From the garden of|Do jardim de|Del jardín de|Du jardin de|Mula sa hardin ni|Từ khu vườn của|来自…的花园|정원에서 온 선물|Из сада|من حديقة'),
'happy-birthday':(('cafe-08',[('Happy',480,170,S,400),('birthday',650,150,S,400)],None,0),'Happy birthday|Feliz aniversário|Feliz cumpleaños|Joyeux anniversaire|Maligayang kaarawan|Chúc mừng sinh nhật|生日快乐|생일 축하해요|С днём рождения|عيد ميلاد سعيد'),
'thank-you':(('love-08',[('Thank you',470,145,S,400),('so much',625,145,S,400)],None,0),'Thank you so much|Muito obrigado|Muchas gracias|Merci beaucoup|Maraming salamat|Cảm ơn rất nhiều|非常感谢|정말 고마워요|Большое спасибо|شكرًا جزيلًا'),
'kitchen-boss':(('cat-09',[('Kitchen',475,160,S,400),('boss',645,160,S,400)],None,0),'Kitchen boss|Quem manda na cozinha|Jefe de la cocina|Chef de la cuisine|Boss ng kusina|Sếp nhà bếp|厨房老大|주방 대장|Босс на кухне|زعيم المطبخ'),
'whale-hello':(('sea-02',[('Whale,',475,175,S,400),('hello',655,175,S,400)],None,0),'Whale, hello|Baleia dando oi|Una ballena que saluda|Une baleine dit bonjour|Hello mula sa balyena|Cá voi chào bạn|鲸鱼说你好|고래의 인사|Привет от кита|حوت يقول مرحبًا'),
'fresh-eggs':(('farm-03',[('Farm fresh',470,128,S,400),('eggs',625,160,S,400)],None,0),'Farm fresh eggs|Ovos frescos da fazenda|Huevos frescos de granja|Œufs frais de la ferme|Sariwang itlog mula sa bukid|Trứng tươi từ trang trại|农场鲜蛋|농장 직송 달걀|Свежие фермерские яйца|بيض طازج من المزرعة'),
'grown-with-love':(('plant-05',[('Grown',470,160,S,400),('with love',630,140,S,400)],None,0),'Grown with love|Cultivado com amor|Cultivado con amor|Cultivé avec amour|Pinalaki nang may pagmamahal|Trồng bằng tình yêu|用爱种植|사랑으로 키웠어요|Выращено с любовью|زُرع بحب'),
'good-dog-club':(('dog-01',[('Good dog',470,142,S,400),('club',630,160,S,400)],None,0),'Good dog club|Clube do bom cachorro|Club de los buenos perros|Club des bons chiens|Club ng mabait na aso|Câu lạc bộ chó ngoan|乖狗狗俱乐部|착한 강아지 클럽|Клуб хороших собак|نادي الكلاب المطيعة'),
'stay-wild':(('forest-01',[('Stay',470,185,S,400),('wild',660,185,S,400)],None,0),'Stay wild|Seja livre|Sigue salvaje|Restez sauvage|Manatiling malaya|Cứ hoang dã|保持野性|야생 그대로|Оставайся диким|ابقَ حرًا'),
}
# artes do ChatGPT (1/jan/2027): código, nome do arquivo e nomes, em formatos.txt, na ordem da loja
GPT=[(l.split('|')[0].split(' ')[0],l.split('|')[0].split(' ')[1],l.split('|')[1:]) for l in (pathlib.Path(__file__).parent/'formatos.txt').read_text().strip().split('\n')]
# o desenho veio pequeno no meio do quadro: quanto dele aparece e onde fica o centro
PERTO={'RD-13':(.72,.5,.49),'RD-14':(.74,.5,.5),'RD-15':(.68,.49,.5),'RD-16':(.68,.49,.48),'RD-17':(.72,.5,.49),'RD-18':(.66,.49,.49),'RD-19':(.68,.49,.49),'RD-20':(.72,.47,.5),'RD-21':(.72,.49,.5),'RD-22':(.62,.49,.5),'RD-23':(.66,.52,.5),'RD-24':(.68,.48,.53),
 'RD-25':(.62,.5,.5),'RD-26':(.66,.49,.48),'RD-27':(.78,.5,.5),'RD-28':(.56,.55,.42),'RD-29':(.84,.5,.49),'RD-31':(.8,.5,.49),'RD-36':(.82,.5,.48),'RD-49':(.8,.52,.5),'RD-50':(.86,.5,.5),'RD-56':(.76,.48,.48),'RD-60':(.9,.5,.5)}
# as palavras das etiquetas, à direita do desenho: linhas (texto, corpo, letra) e quantas linhas para escrever
PAL={'RT-13':(['From the','library of'],1),'RT-14':(['Homemade','jam'],1),'RT-15':(['Fresh baked','bread'],0),'RT-16':(['Garden','herbs'],1),'RT-17':(['Sweet as','honey'],0),'RT-18':(['Adventure','awaits'],0),'RT-19':(['A little gift','for you'],0),
 'RT-20':(['This','belongs to'],1),'RT-21':(['Home','sweet','home'],0),'RT-22':(['Time','for tea'],0),'RT-23':(['Happy','gardening'],0),'RT-24':(['Christmas','cookies'],0),'RT-37':(['Fresh eggs','from our hens'],0),'RT-38':(['Handmade','soap'],0),
 'RT-39':(['Hand-poured','candle'],0),'RT-40':(['From the','kitchen of'],1),'RT-41':(['Hot &amp;','spicy'],0),'RT-42':(['Seeds','to grow'],1),'RT-43':(['Just','married'],0),'RT-44':(['Let’s','celebrate'],0),'RT-45':(['Thankful','&amp; grateful'],0),
 'RT-46':(['With love'],2),'RT-47':(['Beach','days'],0),'RT-48':(['Made of','music'],0)}
def itens():
    """O que entra no catálogo: sticker/round-* e sticker/wide-*. Duas pinturas, uma com frase, e assim por diante."""
    o={}
    pinta={p:[(k,v) for c,k,v in GPT if c[:2]==p] for p in ('RD','RT')}; assert all(len(v)==10 for _,_,v in GPT)
    for p,D,f in (('round',RED,'round'),('wide',RET,'wide')):
        fr=[(k,t.split('|')) for k,(_,t) in D.items()]; g=pinta['RD' if p=='round' else 'RT']; junto=[]; i=0
        while fr or g:
            junto+=g[:3]+fr[:1]; g,fr=g[3:],fr[1:]
        for k,v in junto:
            assert len(v)==10,(k,len(v)); o[f'sticker/{p}-{k}']={'type':'sticker','title':v[0],'theme':'cute','lang':'*','base':f'{p}-{k}','shape':f}
    return o
# frases novas da loja: inglês e as outras nove
FRASES="""Round sticker|Adesivo redondo|Sticker redondo|Autocollant rond|Bilog na sticker|Nhãn dán tròn|圆形贴纸|원형 스티커|Круглая наклейка|ملصق دائري
Rectangle sticker|Adesivo retangular|Sticker rectangular|Autocollant rectangulaire|Parihabang sticker|Nhãn dán chữ nhật|长方形贴纸|직사각형 스티커|Прямоугольная наклейка|ملصق مستطيل
2.5 in round|6,5 cm, redondo|6,5 cm, redondo|6,5 cm, rond|2.5 in, bilog|6,5 cm, tròn|直径 6.5 厘米|지름 6.5 cm|6,5 см, круглая|6.5 سم، دائري
2.5 in|6,5 cm|6,5 cm|6,5 cm|2.5 in|6,5 cm|6.5 厘米|6.5 cm|6,5 см|6.5 سم
3 × 2 in|7,5 × 5 cm|7,5 × 5 cm|7,5 × 5 cm|3 × 2 in|7,5 × 5 cm|7.5 × 5 厘米|7.5 × 5 cm|7,5 × 5 см|7.5 × 5 سم
Round sticker · 2.5 in round|Adesivo redondo · 6,5 cm|Sticker redondo · 6,5 cm|Autocollant rond · 6,5 cm|Bilog na sticker · 2.5 in|Nhãn dán tròn · 6,5 cm|圆形贴纸 · 6.5 厘米|원형 스티커 · 6.5 cm|Круглая наклейка · 6,5 см|ملصق دائري · 6.5 سم
Rectangle sticker · 3 × 2 in|Adesivo retangular · 7,5 × 5 cm|Sticker rectangular · 7,5 × 5 cm|Autocollant rectangulaire · 7,5 × 5 cm|Parihabang sticker · 3 × 2 in|Nhãn dán chữ nhật · 7,5 × 5 cm|长方形贴纸 · 7.5 × 5 厘米|직사각형 스티커 · 7.5 × 5 cm|Прямоугольная наклейка · 7,5 × 5 см|ملصق مستطيل · 7.5 × 5 سم
Square|Quadrado|Cuadrado|Carré|Parisukat|Vuông|方形|정사각형|Квадрат|مربع
Round|Redondo|Redondo|Rond|Bilog|Tròn|圆形|원형|Круг|دائري
Rectangle|Retângulo|Rectángulo|Rectangle|Parihaba|Chữ nhật|长方形|직사각형|Прямоугольник|مستطيل
2 to 4 in|5 a 10 cm|5 a 10 cm|5 à 10 cm|2 hanggang 4 in|5 đến 10 cm|5 至 10 厘米|5~10 cm|от 5 до 10 см|من 5 إلى 10 سم
2 to 4 inches|De 5 a 10 cm|De 5 a 10 cm|De 5 à 10 cm|2 hanggang 4 in|Từ 5 đến 10 cm|5 至 10 厘米|5~10 cm|От 5 до 10 см|من 5 إلى 10 سم
Shape of the stickers|Formato dos adesivos|Forma de los stickers|Forme des autocollants|Hugis ng mga sticker|Hình dạng nhãn dán|贴纸形状|스티커 모양|Форма наклеек|شكل الملصقات
Square, round or rectangle|Quadrado, redondo ou retangular|Cuadrado, redondo o rectangular|Carré, rond ou rectangulaire|Parisukat, bilog o parihaba|Vuông, tròn hoặc chữ nhật|方形、圆形或长方形|정사각형, 원형, 직사각형|Квадрат, круг или прямоугольник|مربع أو دائري أو مستطيل
Our designs, ready to stick on a laptop, a notebook or a water bottle. Printed on vinyl, square, round or rectangular.|Os nossos desenhos, prontos para colar no notebook, no caderno ou na garrafinha. Impressos em vinil, quadrados, redondos ou retangulares.|Nuestros diseños, listos para pegar en la laptop, el cuaderno o la botella. Impresos en vinilo, cuadrados, redondos o rectangulares.|Nos modèles, prêts à coller sur un ordinateur, un carnet ou une gourde. Imprimés sur vinyle, carrés, ronds ou rectangulaires.|Mga disenyo namin, handang idikit sa laptop, notebook o water bottle. Naka-print sa vinyl, parisukat, bilog o parihaba.|Mẫu của chúng tôi, sẵn sàng dán lên laptop, sổ tay hay bình nước. In trên vinyl, hình vuông, tròn hoặc chữ nhật.|我们的设计，可以贴在笔记本电脑、本子或水瓶上。乙烯印制，有方形、圆形和长方形。|노트북, 공책, 물병에 바로 붙이는 우리 디자인. 비닐에 인쇄하며 정사각형, 원형, 직사각형이 있어요.|Наши дизайны, готовые к наклейке на ноутбук, блокнот или бутылку. Напечатаны на виниле: квадратные, круглые или прямоугольные.|تصاميمنا، جاهزة للصق على اللابتوب أو الدفتر أو زجاجة الماء. مطبوعة على الفينيل، مربعة أو دائرية أو مستطيلة.
Square or rectangle|Quadrado ou retangular|Cuadrado o rectangular|Carré ou rectangulaire|Parisukat o parihaba|Vuông hoặc chữ nhật|方形或长方形|정사각형, 직사각형|Квадрат или прямоугольник|مربع أو مستطيل
Our designs, ready to stick on a laptop, a notebook or a water bottle. Printed on vinyl, square or rectangular.|Os nossos desenhos, prontos para colar no notebook, no caderno ou na garrafinha. Impressos em vinil, quadrados ou retangulares.|Nuestros diseños, listos para pegar en la laptop, el cuaderno o la botella. Impresos en vinilo, cuadrados o rectangulares.|Nos modèles, prêts à coller sur un ordinateur, un carnet ou une gourde. Imprimés sur vinyle, carrés ou rectangulaires.|Mga disenyo namin, handang idikit sa laptop, notebook o water bottle. Naka-print sa vinyl, parisukat o parihaba.|Mẫu của chúng tôi, sẵn sàng dán lên laptop, sổ tay hay bình nước. In trên vinyl, hình vuông hoặc chữ nhật.|我们的设计，可以贴在笔记本电脑、本子或水瓶上。乙烯印制，有方形和长方形。|노트북, 공책, 물병에 바로 붙이는 우리 디자인. 비닐에 인쇄하며 정사각형과 직사각형이 있어요.|Наши дизайны, готовые к наклейке на ноутбук, блокнот или бутылку. Напечатаны на виниле: квадратные или прямоугольные.|تصاميمنا، جاهزة للصق على اللابتوب أو الدفتر أو زجاجة الماء. مطبوعة على الفينيل، مربعة أو مستطيلة.
Choose how many and the shape, then tap the ones you love. You can repeat, and mix shapes and sizes in the same pack.|Escolha quantos e o formato, depois toque nos que você mais gostar. Pode repetir e misturar formatos e tamanhos no mesmo pacote.|Elige cuántos y la forma, y toca los que más te gusten. Puedes repetir y mezclar formas y tamaños en el mismo paquete.|Choisissez le nombre et la forme, puis touchez ceux que vous aimez. Vous pouvez répéter et mélanger formes et tailles dans le même lot.|Piliin kung ilan at ang hugis, tapos i-tap ang mga gusto mo. Puwedeng umulit at maghalo ng hugis at laki sa iisang pack.|Chọn số lượng và hình dạng, rồi chạm vào những mẫu bạn thích. Có thể lặp lại và trộn hình dạng, kích thước trong cùng một gói.|选择数量和形状，然后点选您喜欢的图案。可以重复，同一包里也可以混搭形状和尺寸。|개수와 모양을 고른 다음 마음에 드는 디자인을 누르세요. 같은 것을 여러 번 골라도 되고, 한 팩에 모양과 크기를 섞어도 돼요.|Выберите количество и форму, а потом нажимайте на те, что нравятся. Можно повторять и смешивать формы и размеры в одном наборе.|اختر العدد والشكل، ثم اضغط على ما يعجبك. يمكنك التكرار ومزج الأشكال والمقاسات في الحزمة نفسها.
Want to change one? Tap it in your pack.|Quer mudar algum? Toque nele no seu pacote.|¿Quieres cambiar alguno? Tócalo en tu paquete.|Envie d’en changer un ? Touchez-le dans votre lot.|Gusto mo bang palitan ang isa? I-tap ito sa pack mo.|Muốn đổi một chiếc? Chạm vào nó trong gói.|想更换某一张？在您的贴纸包里点它。|바꾸고 싶은 것이 있나요? 팩에서 그 스티커를 누르세요.|Хотите что-то поменять? Нажмите на наклейку в наборе.|تريد تغيير أحدها؟ اضغط عليه في حزمتك.
Vinyl stickers in several shapes, from 2 to 4 inches: places, pets, food, seasons, great paintings and kind words, in 10 languages. Pick each one: packs of 6, 12 or 20, from $9.|Adesivos de vinil em vários formatos, de 5 a 10 cm: lugares, bichos, comida, estações, grandes pinturas e palavras boas, em 10 línguas. Escolha cada um: pacotes de 6, 12 ou 20, a partir de $9.|Stickers de vinilo en varias formas, de 5 a 10 cm: lugares, mascotas, comida, estaciones, grandes pinturas y palabras lindas, en 10 idiomas. Elige cada uno: paquetes de 6, 12 o 20, desde $9.|Autocollants en vinyle de plusieurs formes, de 5 à 10 cm : lieux, animaux, cuisine, saisons, grands tableaux et mots doux, en 10 langues. Choisissez-les un par un : lots de 6, 12 ou 20, dès $9.|Vinyl stickers sa iba’t ibang hugis, 2 hanggang 4 in: mga lugar, alaga, pagkain, panahon, mga obra at magagandang salita, sa 10 wika. Piliin ang bawat isa: pack na 6, 12 o 20, mula $9.|Nhãn dán vinyl nhiều hình dạng, từ 5 đến 10 cm: địa danh, thú cưng, món ăn, các mùa, danh họa và lời hay, bằng 10 ngôn ngữ. Tự chọn từng chiếc: gói 6, 12 hoặc 20, từ $9.|乙烯贴纸，多种形状，5 至 10 厘米：地点、宠物、美食、四季、名画与暖心话语，10 种语言。逐张挑选：6、12 或 20 张一包，$9 起。|여러 모양의 비닐 스티커, 5~10 cm: 장소, 반려동물, 음식, 계절, 명화, 따뜻한 말까지 10개 언어로. 하나씩 골라 6, 12, 20장 팩, $9부터.|Виниловые наклейки разной формы, от 5 до 10 см. Места, питомцы, еда, времена года, великие картины и добрые слова на 10 языках. Выбирайте каждую: наборы по 6, 12 или 20, от $9.|ملصقات فينيل بأشكال متعددة، من 5 إلى 10 سم: أماكن وحيوانات أليفة وطعام وفصول ولوحات عظيمة وكلمات طيبة، بعشر لغات. اختر كل واحد: حزم من 6 أو 12 أو 20، ابتداءً من $9."""
def textos():
    T=[l.split('|') for l in FRASES.split('\n')]+[t.split('|') for D in (RED,RET) for _,t in D.values()]+[v for _,_,v in GPT]
    for v in T: assert len(v)==10,(v[0],len(v))
    P=AQUI/'tools/i18n'; perto={l:{k for f in P.glob(l+'-*.json') if f.name!=l+'-paper.json' for k in json.loads(f.read_text())} for l in LG[1:]}
    for i,l in enumerate(LG):
        if not i: continue
        f=P/f'{l}-paper.json'; bruto=f.read_text(); d=json.loads(bruto)
        for v in T:
            if v[0] not in perto[l]: d.setdefault(v[0],v[i])
        ind=1 if bruto.startswith('{\n "') else 2 if bruto.startswith('{\n  "') else None
        f.write_text(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if bruto.endswith('\n') else ''))
def catalogo():
    import re
    f=AQUI/'tools/papel/catalogo.json'; bruto=f.read_text(); c=json.loads(bruto)
    pk=[[6,13.5],[12,21],[20,30]]; t=c['types']
    novo={'sticker-round':{'name':'Round sticker','size':'2.5 in round','price':13.5,'packs':pk,'readyOnly':True},'sticker-wide':{'name':'Rectangle sticker','size':'3 × 2 in','price':13.5,'packs':pk,'readyOnly':True}}
    c['types']={k:v for a in t if a not in novo for k,v in ([(a,t[a])]+(list(novo.items()) if a=='sticker-xl' else []))}
    for k,v in c['items'].items():
        if k.startswith('sticker/cute-'): v['cute']=1   # fundo liso: também sai redondo
    c['items']={k:v for k,v in c['items'].items() if not v.get('shape')}; c['items'].update(itens()); ind=1 if bruto.startswith('{\n "') else 2 if bruto.startswith('{\n  "') else None
    f.write_text(json.dumps(c,ensure_ascii=False,indent=ind,separators=None if ind else ((',',':') if '": ' not in bruto[:200] else None))+('\n' if bruto.endswith('\n') else ''))
def imagens():
    import html
    from PIL import Image,ImageFont
    from playwright.sync_api import sync_playwright
    R=pathlib.Path(os.environ.get('R',AQUI)); I=AQUI/'assets'
    css=''.join(f"@font-face{{font-family:{k};src:url(data:font/ttf;base64,{base64.b64encode((AQUI/'assets/fonts'/(k+'.ttf')).read_bytes()).decode()});font-weight:100 900}}" for k in (S,J,C))
    def art(n):   # o desenho e a cor do fundo dele
        im=Image.open(R/f'assets/print/_paper/sticker/cute-{n}.jpg').convert('RGB'); q=im.resize((100,100)); e=[q.getpixel(p) for i in range(3,97) for p in ((i,3),(i,96),(3,i),(96,i))]
        c=tuple(sorted(v[k] for v in e)[len(e)//2] for k in range(3)); b=io.BytesIO(); im.save(b,'JPEG',quality=97); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode(),c
    lum=lambda c:.299*c[0]+.587*c[1]+.114*c[2]
    grad=lambda i,y,f:f"<linearGradient id='{i}' x1='0' x2='{0 if y else 1}' y1='0' y2='{1 if y else 0}'><stop offset='0' stop-color='#000'/><stop offset='{f}' stop-color='#fff'/><stop offset='{1-f}' stop-color='#fff'/><stop offset='1' stop-color='#000'/></linearGradient>"
    def foto(a,x,y,s,f): return f"<defs>{grad('lg',0,f)}{grad('lh',1,f)}"+''.join(f"<mask id='{m}'><rect x='{x}' y='{y}' width='{s}' height='{s}' fill='url(#{g})'/></mask>" for m,g in (('ma','lg'),('mb','lh')))+f"</defs><g mask='url(#mb)'><image mask='url(#ma)' href='{a}' x='{x}' y='{y}' width='{s}' height='{s}'/></g>"
    def red(n,top,bot,z,zb):
        a,c=art(n); t='#3a2618' if lum(c)>150 else '#fff6e5'; s=585; x=(1000-s)/2
        arco=lambda i,txt,q:f"<text font-family='{S}' font-size='{q}' letter-spacing='4' fill='{t}' text-anchor='middle'><textPath href='#{i}' startOffset='50%'>{txt}</textPath></text>"
        return 1000,c,"<defs><path id='u' d='M 165 500 A 335 335 0 0 1 835 500'/><path id='d' d='M 98 500 A 402 402 0 0 0 902 500'/></defs>"+foto(a,x,x,s,.05)+arco('u',top,z)+arco('d',bot,zb)
    def ret(n,linhas,risco,velho):
        a,c=art(n); t='#3a2618' if lum(c)>150 else '#fff6e5'; cx=1100 if velho else CX
        g=foto(a,-10,95,810,.06) if velho else foto(a,60,130,740,.06)
        g+=''.join(f"<text x='{cx}' y='{y}' font-family='{f}' font-weight='{w}' font-size='{z}' fill='{t}' text-anchor='middle'>{x}</text>" for x,y,z,f,w in linhas)
        return 1500,c,g+(f"<path d='M850 {risco}H1350' stroke='{t}' stroke-width='5' stroke-linecap='round' opacity='.8'/>" if risco else '')
    CX=1100
    GPTDIR=pathlib.Path(os.environ.get('GPT','/home/claude/redondo/gpt'))
    def pintura(c,pg):
        im=Image.open(next(GPTDIR.rglob(c+'.png'))).convert('RGB')
        if c in PERTO:
            z,x,y=PERTO[c]; s=round(im.width*z); a=max(0,min(im.width-s,round(im.width*x-s/2))); b=max(0,min(im.width-s,round(im.width*y-s/2))); im=im.crop((a,b,a+s,b+s))
        if c[:2]=='RD': return im.resize((1500,1500),Image.LANCZOS)
        if c not in PAL: return im.resize((2250,1500),Image.LANCZOS)
        # etiqueta: o desenho recortado com a beirada sumindo no fundo, mais para dentro, e as palavras à direita
        import numpy as np
        a=np.asarray(im).astype(int); f=np.median(np.concatenate([a[:60].reshape(-1,3),a[-60:].reshape(-1,3)]),0); d=(abs(a-f).max(2)>26); d[:,800:]=0
        ys=np.where(d.sum(1)>3)[0]; xs=np.where(d.sum(0)>3)[0]; q=26; x0,x1,y0,y1=max(0,xs[0]-q),xs[-1]+q,max(0,ys[0]-q),min(1024,ys[-1]+q)
        r0=a[y0:y1,x0:x1]; beira=np.concatenate([r0[:14].reshape(-1,3),r0[-14:].reshape(-1,3),r0[:,:14].reshape(-1,3),r0[:,-14:].reshape(-1,3)]); rec=Image.fromarray(np.clip(r0+(f-np.median(beira,0)),0,255).astype('uint8')); w,h=rec.size; k=min(590/w,800/h,1.75); alfa=np.minimum(np.minimum.outer(np.minimum(np.arange(h),np.arange(h)[::-1]),np.full(w,999)),np.minimum(np.arange(w),np.arange(w)[::-1])[None]); rec.putalpha(Image.fromarray(np.clip(alfa*255/20,0,255).astype('uint8')))
        b=io.BytesIO(); rec.save(b,'PNG'); W,H=w*k,h*k; X=110+(590-W)/2; Y=(1000-H)/2; L,n=PAL[c]
        larg=max(ImageFont.truetype(str(AQUI/f'assets/fonts/{S}.ttf'),100).getlength(html.unescape(l)) for l in L)/100; z=min(150,535/larg); passo=z*1.08; alto=len(L)*passo+n*110; y=500-alto/2+z*.8; t='#3a2618'
        g=f"<image href='data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}' x='{X}' y='{Y}' width='{W}' height='{H}'/>"
        for l in L: g+=f"<text x='1085' y='{y}' font-family='{S}' font-size='{z}' fill='{t}' text-anchor='middle'>{l}</text>"; y+=passo
        y+=20 if n else 0
        for i in range(n):
            r=('To','From')[i] if n==2 else ''
            if r: g+=f"<text x='800' y='{y+4}' font-family='{C}' font-size='72' fill='{t}'>{r}</text>"
            g+=f"<path d='M{960 if r else 850} {y}H1340' stroke='{t}' stroke-width='5' stroke-linecap='round' opacity='.75'/>"; y+=125
        pg.set_viewport_size({'width':1500,'height':1000}); pg.set_content(f"<style>{css}*{{margin:0}}</style><svg width='1500' height='1000' viewBox='0 0 1500 1000' style='background:rgb{tuple(int(v) for v in f)};display:block'>{g}</svg>"); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
        return Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    def guarda(im,n):
        for pasta,tam,ext,o in (('print/_paper/sticker',None,'jpg',dict(quality=95,subsampling=0,dpi=(600,600))),('art/_paper/sticker',600,'webp',dict(quality=88)),('email/paper/sticker',240,'jpg',dict(quality=86))):
            d=I/pasta; d.mkdir(parents=True,exist_ok=True); (im if not tam else im.resize((tam,round(tam*im.height/im.width)),Image.LANCZOS)).save(d/f'{n}.{ext}',**o)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1500,'height':1000},device_scale_factor=1.5)
        for nome,D,f in (('round',RED,red),('wide',RET,ret)):
            for k,(q,_) in D.items():
                w,c,g=f(*q); pg.set_viewport_size({'width':w,'height':1000})
                pg.set_content(f"<style>{css}*{{margin:0}}</style><svg width='{w}' height='1000' viewBox='0 0 {w} 1000' style='background:rgb{c};display:block'>{g}</svg>"); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
                guarda(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'),f'{nome}-{k}')
        for c,k,_ in GPT: guarda(pintura(c,pg),('round-' if c[:2]=='RD' else 'wide-')+k)
        b.close()
if __name__=='__main__':
    if 'imagens' in sys.argv: imagens()
    else: catalogo(); textos()
