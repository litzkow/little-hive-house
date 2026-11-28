"""Wise Words: the Latin stays Latin (as in the English magnet); the English lines in each language."""
from design_i18n import make, more

T = make([
    ("SEIZE THE DAY", "aproveite o dia", "aprovecha el día", "cueille le jour", "samantalahin ang araw", "hãy sống trọn hôm nay", "把握今天", "오늘을 즐겨라",
     "лови момент", "اغتنم اليوم"),
    ("HORACE · 65–8 BC", "horácio · 65–8 a.c.", "horacio · 65–8 a. c.", "horace · 65–8 av. j.-c.", "horace · 65–8 bc", "horace · 65–8 tcn", "贺拉斯 · 公元前65–8年",
     "호라티우스 · 기원전 65–8", "гораций · 65–8 до н. э.", "هوراس · 65–8 ق.م"),
    ("A journey of a thousand miles", "Uma jornada de mil milhas", "Un viaje de mil millas", "Un voyage de mille lieues", "Ang paglalakbay na sanlibong milya",
     "Hành trình vạn dặm", "千里之行，", "천 리 길도", "Путь в тысячу ли", "رحلة الألف ميل"),
    ("begins with a single step.", "começa com um único passo.", "comienza con un solo paso.", "commence par un premier pas.", "ay nagsisimula sa isang hakbang.",
     "bắt đầu từ một bước chân.", "始于足下。", "한 걸음부터.", "начинается с первого шага.", "تبدأ بخطوة واحدة."),
    ("LAO TZU · 6TH CENTURY BC", "lao-tsé · século vi a.c.", "lao-tse · siglo vi a. c.", "lao-tseu · 6e siècle av. j.-c.", "lao tzu · ika-6 na siglo bc",
     "lão tử · thế kỷ 6 tcn", "老子 · 公元前6世纪", "노자 · 기원전 6세기", "лао-цзы · vi век до н. э.", "لاو تزو · القرن السادس ق.م"),
    ("THROUGH HARDSHIPS TO THE STARS", "através das dificuldades até as estrelas", "a través de las dificultades hasta las estrellas",
     "par les épreuves jusqu'aux étoiles", "sa gitna ng hirap patungo sa mga bituin", "vượt gian nan đến các vì sao", "历经艰险，终达星辰", "역경을 넘어 별을 향해",
     "через тернии к звёздам", "عبر المشقات إلى النجوم"),
    ("A LATIN MOTTO", "um lema latino", "un lema latino", "une devise latine", "isang kasabihang latin", "châm ngôn latinh", "拉丁格言", "라틴어 격언", "латинский девиз", "شعار لاتيني"),
    ("We are such stuff", "Somos feitos da mesma matéria", "Estamos hechos de la misma materia", "Nous sommes de l'étoffe", "Tayo ay gawa sa bagay",
     "Chúng ta được làm nên", "我们都是", "우리는 꿈과 같은", "Мы созданы из вещества", "نحن مصنوعون"),
    ("as dreams are made on.", "que os sonhos.", "que los sueños.", "dont sont faits les rêves.", "na gaya ng mga panaginip.", "từ chất liệu của giấc mơ.",
     "梦织成的。", "재료로 만들어졌다.", "того же, что и сны.", "من مادة الأحلام."),
    ("WILLIAM SHAKESPEARE · THE TEMPEST", "william shakespeare · a tempestade", "william shakespeare · la tempestad", "william shakespeare · la tempête",
     "william shakespeare · ang bagyo", "william shakespeare · giông tố", "威廉·莎士比亚 · 暴风雨", "윌리엄 셰익스피어 · 템페스트", "уильям шекспир · буря",
     "وليام شكسبير · العاصفة"),
    ("This above all:", "Acima de tudo:", "Sobre todo:", "Avant tout,", "Higit sa lahat:", "Trên hết thảy:", "最要紧的是：", "무엇보다도", "Превыше всего:", "وفوق كل شيء:"),
    ("to thine own self", "sê fiel", "sé fiel", "sois fidèle", "maging tapat", "hãy thật lòng", "对你自己", "너 자신에게", "будь верен", "كن صادقًا"),
    ("be true.", "a ti mesmo.", "a ti mismo.", "à toi-même.", "sa iyong sarili.", "với chính mình.", "忠实。", "진실하라.", "самому себе.", "مع نفسك."),
    ("WILLIAM SHAKESPEARE · HAMLET", "william shakespeare · hamlet", "william shakespeare · hamlet", "william shakespeare · hamlet", "william shakespeare · hamlet",
     "william shakespeare · hamlet", "威廉·莎士比亚 · 哈姆雷特", "윌리엄 셰익스피어 · 햄릿", "уильям шекспир · гамлет", "وليام شكسبير · هاملت"),
    ("KNOW THYSELF", "conhece-te a ti mesmo", "conócete a ti mismo", "connais-toi toi-même", "kilalanin ang sarili", "hãy biết mình", "认识你自己",
     "너 자신을 알라", "познай себя", "اعرف نفسك"),
    ("THE DELPHIC MAXIM · TEMPLE OF APOLLO", "a máxima de delfos · templo de apolo", "la máxima délfica · templo de apolo", "la maxime de delphes · temple d'apollon",
     "ang kasabihan ng delphi · templo ni apollo", "châm ngôn delphi · đền apollo", "德尔斐箴言 · 阿波罗神庙", "델포이의 격언 · 아폴론 신전",
     "дельфийская максима · храм аполлона", "حكمة دلفي · معبد أبولو"),
    ("The unexamined life", "Uma vida sem reflexão", "Una vida sin examen", "Une vie sans examen", "Ang buhay na hindi sinusuri", "Một cuộc đời không tự vấn",
     "未经审视的人生", "성찰하지 않는 삶은", "Жизнь без исследования", "الحياة التي لا تُختبر"),
    ("is not worth living.", "não vale a pena ser vivida.", "no merece ser vivida.", "ne vaut pas d'être vécue.", "ay hindi karapat-dapat ipamuhay.",
     "thì không đáng sống.", "不值得过。", "살 가치가 없다.", "не стоит того, чтобы жить.", "لا تستحق أن تُعاش."),
    ("SOCRATES", "sócrates", "sócrates", "socrate", "socrates", "socrates", "苏格拉底", "소크라테스", "сократ", "سقراط"),
    ("c. 470–399 BC · PLATO, APOLOGY", "c. 470–399 a.C. · PLATÃO, APOLOGIA", "c. 470–399 a. C. · PLATÓN, APOLOGÍA", "v. 470–399 av. J.-C. · PLATON, APOLOGIE",
     "c. 470–399 BC · PLATO, APOLOHIYA", "k. 470–399 TCN · PLATO, BIỆN HỘ", "约公元前470–399年 · 柏拉图《申辩篇》", "기원전 470년경–399 · 플라톤, 변론",
     "ок. 470–399 до н. э. · ПЛАТОН, АПОЛОГИЯ", "نحو 470–399 ق.م · أفلاطون، الدفاع"),
    ("LOVE CONQUERS ALL", "o amor vence tudo", "el amor lo vence todo", "l'amour triomphe de tout", "nananaig ang pag-ibig sa lahat", "tình yêu chinh phục tất cả",
     "爱征服一切", "사랑은 모든 것을 이긴다", "любовь побеждает всё", "الحب ينتصر على كل شيء"),
    ("VIRGIL · 70–19 BC", "virgílio · 70–19 a.c.", "virgilio · 70–19 a. c.", "virgile · 70–19 av. j.-c.", "virgil · 70–19 bc", "virgil · 70–19 tcn",
     "维吉尔 · 公元前70–19年", "베르길리우스 · 기원전 70–19", "вергилий · 70–19 до н. э.", "فرجيل · 70–19 ق.م"),
    ("Philosophy", "A filosofia", "La filosofía", "La philosophie", "Ang pilosopiya", "Triết học", "哲学", "철학은", "Философия", "الفلسفة"),
    ("begins in wonder.", "começa no espanto.", "empieza en el asombro.", "commence dans l'étonnement.", "ay nagsisimula sa pagkamangha.", "bắt đầu từ sự kinh ngạc.",
     "始于惊奇。", "경이에서 시작된다.", "начинается с удивления.", "تبدأ بالدهشة."),
    ("PLATO · c. 428–348 BC", "PLATÃO · c. 428–348 a.C.", "PLATÓN · c. 428–348 a. C.", "PLATON · v. 428–348 av. J.-C.", "PLATO · c. 428–348 BC",
     "PLATO · k. 428–348 TCN", "柏拉图 · 约公元前428–348年", "플라톤 · 기원전 428년경–348", "ПЛАТОН · ок. 428–348 до н. э.", "أفلاطون · نحو 428–348 ق.م"),
])
TITLE = {"carpe-diem": ["SEIZE THE DAY"], "a-single-step": ["A journey of a thousand miles"], "per-aspera-ad-astra": ["THROUGH HARDSHIPS TO THE STARS"],
         "such-stuff-as-dreams": ["We are such stuff", "as dreams are made on."], "to-thine-own-self-be-true": ["to thine own self", "be true."],
         "know-thyself": ["KNOW THYSELF"], "the-unexamined-life": ["The unexamined life"], "omnia-vincit-amor": ["LOVE CONQUERS ALL"],
         "philosophy-begins-in-wonder": ["Philosophy", "begins in wonder."]}

# ---- the designs behind "See more" (the Latin, French and Greek lines stay as they are, like the English magnet)
more(T, """
The heart has its reasons, | O coração tem suas razões | El corazón tiene razones | Le cœur a ses raisons | May sariling dahilan ang puso | Trái tim có những lý lẽ | 心有其理， | 마음은 이성이 알지 못하는 | У сердца есть свои доводы, | للقلب أسبابه
which reason does not know. | que a própria razão desconhece. | que la razón no entiende. | que la raison ne connaît point. | na hindi alam ng katwiran. | mà lý trí không hiểu được. | 非理性所能知。 | 그 나름의 이유가 있다. | которых не знает разум. | التي لا يعرفها العقل.
BLAISE PASCAL · 1623–1662 | BLAISE PASCAL · 1623–1662 | BLAISE PASCAL · 1623–1662 | BLAISE PASCAL · 1623–1662 | BLAISE PASCAL · 1623–1662 | BLAISE PASCAL · 1623–1662 | 布莱兹·帕斯卡 · 1623–1662 | 블레즈 파스칼 · 1623–1662 | БЛЕЗ ПАСКАЛЬ · 1623–1662 | بليز باسكال · 1623–1662
I cannot live | Não consigo viver | No puedo vivir | Je ne peux pas vivre | Hindi ako mabubuhay | Tôi không thể sống | 没有书， | 나는 책 없이는 | Я не могу жить | لا أستطيع العيش
without books. | sem livros. | sin libros. | sans livres. | nang walang aklat. | thiếu sách. | 我无法生活。 | 살 수 없다. | без книг. | بدون كتب.
THOMAS JEFFERSON · 1743–1826 | THOMAS JEFFERSON · 1743–1826 | THOMAS JEFFERSON · 1743–1826 | THOMAS JEFFERSON · 1743–1826 | THOMAS JEFFERSON · 1743–1826 | THOMAS JEFFERSON · 1743–1826 | 托马斯·杰斐逊 · 1743–1826 | 토머스 제퍼슨 · 1743–1826 | ТОМАС ДЖЕФФЕРСОН · 1743–1826 | توماس جيفرسون · 1743–1826
Hitch your wagon to a star. | Atrele sua carroça a uma estrela. | Engancha tu carro a una estrella. | Attelle ta charrette à une étoile. | Ikabit ang iyong kariton sa isang bituin. | Hãy buộc cỗ xe của bạn vào một vì sao. | 把你的马车拴在星星上。 | 네 마차를 별에 매어라. | Привяжи свою повозку к звезде. | اربط عربتك بنجمة.
RALPH WALDO EMERSON · 1803–1882 | RALPH WALDO EMERSON · 1803–1882 | RALPH WALDO EMERSON · 1803–1882 | RALPH WALDO EMERSON · 1803–1882 | RALPH WALDO EMERSON · 1803–1882 | RALPH WALDO EMERSON · 1803–1882 | 拉尔夫·沃尔多·爱默生 · 1803–1882 | 랠프 월도 에머슨 · 1803–1882 | РАЛЬФ УОЛДО ЭМЕРСОН · 1803–1882 | رالف والدو إمرسون · 1803–1882
EUCLID | EUCLIDES | EUCLIDES | EUCLIDE | EUCLID | EUCLID | 欧几里得 | 유클리드 | ЕВКЛИД | إقليدس
PTOLEMY | PTOLOMEU | PTOLOMEO | PTOLÉMÉE | PTOLEMY | PTOLEMY | 托勒密 | 프톨레마이오스 | ПТОЛЕМЕЙ | بطليموس
COPERNICUS | COPÉRNICO | COPÉRNICO | COPERNIC | COPERNICUS | COPERNICUS | 哥白尼 | 코페르니쿠스 | КОПЕРНИК | كوبرنيكوس
KEPLER | KEPLER | KEPLER | KEPLER | KEPLER | KEPLER | 开普勒 | 케플러 | КЕПЛЕР | كبلر
GALILEO | GALILEU | GALILEO | GALILÉE | GALILEO | GALILEO | 伽利略 | 갈릴레오 | ГАЛИЛЕЙ | غاليليو
If I have seen further, | Se vi mais longe, | Si he visto más lejos, | Si j'ai vu plus loin, | Kung nakakita ako nang mas malayo, | Nếu tôi nhìn xa hơn, | 如果说我看得更远， | 내가 더 멀리 보았다면 | Если я видел дальше, | إن كنت قد رأيت أبعد،
it is by standing on | foi por estar sobre | es porque estoy subido | c'est en montant | ito'y dahil nakatayo ako | đó là nhờ đứng trên | 那是因为我站在 | 그것은 거인들의 | то потому, что стоял | فذلك لأنني أقف
the shoulders of giants. | ombros de gigantes. | a hombros de gigantes. | sur des épaules de géants. | sa balikat ng mga higante. | vai những người khổng lồ. | 巨人的肩膀上。 | 어깨 위에 섰기 때문이다. | на плечах гигантов. | على أكتاف العمالقة.
ISAAC NEWTON · 1643–1727 | ISAAC NEWTON · 1643–1727 | ISAAC NEWTON · 1643–1727 | ISAAC NEWTON · 1643–1727 | ISAAC NEWTON · 1643–1727 | ISAAC NEWTON · 1643–1727 | 艾萨克·牛顿 · 1643–1727 | 아이작 뉴턴 · 1643–1727 | ИСААК НЬЮТОН · 1643–1727 | إسحاق نيوتن · 1643–1727
I THINK, THEREFORE I AM | PENSO, LOGO EXISTO | PIENSO, LUEGO EXISTO | JE PENSE, DONC JE SUIS | NAG-IISIP AKO, KAYA AKO AY NARIRITO | TÔI TƯ DUY, NÊN TÔI TỒN TẠI | 我思故我在 | 나는 생각한다, 고로 존재한다 | Я МЫСЛЮ, СЛЕДОВАТЕЛЬНО, СУЩЕСТВУЮ | أنا أفكر إذن أنا موجود
RENÉ DESCARTES · 1596–1650 | RENÉ DESCARTES · 1596–1650 | RENÉ DESCARTES · 1596–1650 | RENÉ DESCARTES · 1596–1650 | RENÉ DESCARTES · 1596–1650 | RENÉ DESCARTES · 1596–1650 | 勒内·笛卡尔 · 1596–1650 | 르네 데카르트 · 1596–1650 | РЕНЕ ДЕКАРТ · 1596–1650 | رينيه ديكارت · 1596–1650
I HAVE FOUND IT! | ENCONTREI! | ¡LO ENCONTRÉ! | J'AI TROUVÉ ! | NAHANAP KO NA! | TÔI TÌM RA RỒI! | 我找到了！ | 찾았다! | НАШЁЛ! | وجدتها!
ARCHIMEDES · c. 287–212 BC | ARQUIMEDES · c. 287–212 a.C. | ARQUÍMEDES · c. 287–212 a. C. | ARCHIMÈDE · v. 287–212 av. J.-C. | ARCHIMEDES · c. 287–212 BC | ARCHIMEDES · k. 287–212 TCN | 阿基米德 · 约公元前287–212年 | 아르키메데스 · 기원전 287년경–212 | АРХИМЕД · ок. 287–212 до н. э. | أرخميدس · نحو 287–212 ق.م
MAKE HASTE SLOWLY | APRESSA-TE DEVAGAR | APRESÚRATE DESPACIO | HÂTE-TOI LENTEMENT | MAGMADALI NANG DAHAN-DAHAN | HÃY VỘI VÀNG TỪ TỪ | 慢慢地赶快 | 천천히 서둘러라 | ТОРОПИСЬ МЕДЛЕННО | تمهّل في عجلتك
AUGUSTUS CAESAR · 63 BC – AD 14 | CÉSAR AUGUSTO · 63 a.C. – 14 d.C. | CÉSAR AUGUSTO · 63 a. C. – 14 d. C. | CÉSAR AUGUSTE · 63 av. J.-C. – 14 apr. J.-C. | AUGUSTUS CAESAR · 63 BC – AD 14 | AUGUSTUS CAESAR · 63 TCN – 14 SCN | 奥古斯都 · 公元前63年–公元14年 | 아우구스투스 · 기원전 63–서기 14 | АВГУСТ · 63 до н. э. – 14 н. э. | أغسطس قيصر · 63 ق.م – 14 م
While we are postponing, | Enquanto adiamos, | Mientras aplazamos, | Pendant qu'on remet à plus tard, | Habang ipinagpapaliban natin, | Trong khi ta trì hoãn, | 当我们拖延时， | 우리가 미루는 동안 | Пока мы откладываем, | بينما نؤجّل،
life speeds by. | a vida passa depressa. | la vida pasa deprisa. | la vie passe en courant. | mabilis na lumilipas ang buhay. | cuộc đời trôi qua vội vã. | 生命飞逝而过。 | 삶은 빠르게 지나간다. | жизнь проходит мимо. | تمضي الحياة مسرعة.
SENECA · c. 4 BC – AD 65 | SÊNECA · c. 4 a.C. – 65 d.C. | SÉNECA · c. 4 a. C. – 65 d. C. | SÉNÈQUE · v. 4 av. J.-C. – 65 apr. J.-C. | SENECA · c. 4 BC – AD 65 | SENECA · k. 4 TCN – 65 SCN | 塞涅卡 · 约公元前4年–公元65年 | 세네카 · 기원전 4년경–서기 65 | СЕНЕКА · ок. 4 до н. э. – 65 н. э. | سينيكا · نحو 4 ق.م – 65 م
LETTERS TO LUCILIUS · I | CARTAS A LUCÍLIO · I | CARTAS A LUCILIO · I | LETTRES À LUCILIUS · I | MGA LIHAM KAY LUCILIUS · I | THƯ GỬI LUCILIUS · I | 致卢基里乌斯书信 · 一 | 루킬리우스에게 보내는 편지 · I | ПИСЬМА К ЛУЦИЛИЮ · I | رسائل إلى لوسيليوس · 1
No man is free who is | Ninguém é livre | Nadie es libre | Nul n'est libre | Walang taong malaya | Không ai được tự do | 不能主宰自己的人， | 자기 자신의 주인이 아닌 사람은 | Не свободен тот, | لا أحد حرّ
not master of himself. | se não é senhor de si. | si no es dueño de sí mismo. | s'il n'est maître de lui-même. | kung hindi niya hawak ang sarili. | nếu không làm chủ chính mình. | 就不是自由的人。 | 자유롭지 않다. | кто не владеет собой. | ما لم يكن سيّد نفسه.
EPICTETUS · c. 50–135 | EPICTETO · c. 50–135 | EPICTETO · c. 50–135 | ÉPICTÈTE · v. 50–135 | EPICTETUS · c. 50–135 | EPICTETUS · k. 50–135 | 爱比克泰德 · 约50–135年 | 에픽테토스 · 50년경–135 | ЭПИКТЕТ · ок. 50–135 | إبكتيتوس · نحو 50–135
No man ever steps in | Ninguém entra | Nadie se baña | On ne se baigne jamais | Walang taong tumatapak | Không ai tắm | 人不能 | 누구도 같은 강물에 | Нельзя дважды войти | لا أحد ينزل
the same river twice. | duas vezes no mesmo rio. | dos veces en el mismo río. | deux fois dans le même fleuve. | nang dalawang beses sa iisang ilog. | hai lần trên cùng một dòng sông. | 两次踏进同一条河流。 | 두 번 들어갈 수 없다. | в одну и ту же реку. | النهر نفسه مرتين.
AFTER HERACLITUS · c. 535–475 BC | SEGUNDO HERÁCLITO · c. 535–475 a.C. | SEGÚN HERÁCLITO · c. 535–475 a. C. | D'APRÈS HÉRACLITE · v. 535–475 av. J.-C. | AYON KAY HERACLITUS · c. 535–475 BC | THEO HERACLITUS · k. 535–475 TCN | 据赫拉克利特 · 约公元前535–475年 | 헤라클레이토스 · 기원전 535년경–475 | ПО ГЕРАКЛИТУ · ок. 535–475 до н. э. | عن هيراقليطس · نحو 535–475 ق.م
CANDIDE · GARDEN SEEDS · 1759 | CÂNDIDO · SEMENTES DE JARDIM · 1759 | CÁNDIDO · SEMILLAS DE JARDÍN · 1759 | CANDIDE · GRAINES DE JARDIN · 1759 | CANDIDE · BINHI NG HARDIN · 1759 | CANDIDE · HẠT GIỐNG VƯỜN · 1759 | 老实人 · 花园种子 · 1759 | 캉디드 · 정원 씨앗 · 1759 | КАНДИД · СЕМЕНА ДЛЯ САДА · 1759 | كانديد · بذور الحديقة · 1759
WE MUST CULTIVATE OUR GARDEN | É PRECISO CULTIVAR NOSSO JARDIM | HAY QUE CULTIVAR NUESTRO JARDÍN | CANDIDE, CHAPITRE XXX | DAPAT NATING LINANGIN ANG ATING HARDIN | TA PHẢI VUN XỚI KHU VƯỜN CỦA MÌNH | 我们必须耕种自己的园地 | 우리는 우리의 정원을 가꾸어야 한다 | НАДО ВОЗДЕЛЫВАТЬ НАШ САД | يجب أن نزرع حديقتنا
VOLTAIRE · 1694–1778 | VOLTAIRE · 1694–1778 | VOLTAIRE · 1694–1778 | VOLTAIRE · 1694–1778 | VOLTAIRE · 1694–1778 | VOLTAIRE · 1694–1778 | 伏尔泰 · 1694–1778 | 볼테르 · 1694–1778 | ВОЛЬТЕР · 1694–1778 | فولتير · 1694–1778
A thing of beauty | Uma coisa bela | Lo bello | Un objet de beauté | Ang bagay na maganda | Cái đẹp | 美的事物 | 아름다운 것은 | Прекрасное | الشيء الجميل
is a joy | é uma alegria | es una alegría | est une joie | ay kagalakan | là niềm vui | 是永恒的 | 영원한 | радует | بهجة
for ever. | para sempre. | para siempre. | pour toujours. | magpakailanman. | mãi mãi. | 喜悦。 | 기쁨이다. | вечно. | إلى الأبد.
JOHN KEATS · 1795–1821 | JOHN KEATS · 1795–1821 | JOHN KEATS · 1795–1821 | JOHN KEATS · 1795–1821 | JOHN KEATS · 1795–1821 | JOHN KEATS · 1795–1821 | 约翰·济慈 · 1795–1821 | 존 키츠 · 1795–1821 | ДЖОН КИТС · 1795–1821 | جون كيتس · 1795–1821
Heaven is under our feet | O céu está sob nossos pés | El cielo está bajo nuestros pies | Le ciel est sous nos pieds | Ang langit ay nasa ilalim ng ating paa | Thiên đường ở dưới chân ta | 天堂在我们脚下， | 천국은 우리 머리 위에도, | Небо у нас под ногами, | السماء تحت أقدامنا
as well as over our heads. | tanto quanto sobre nossas cabeças. | y también sobre nuestras cabezas. | aussi bien qu'au-dessus de nos têtes. | gayundin sa ibabaw ng ating ulo. | cũng như trên đầu ta. | 也在我们头顶。 | 발아래에도 있다. | как и над головой. | كما هي فوق رؤوسنا.
HENRY DAVID THOREAU · WALDEN | HENRY DAVID THOREAU · WALDEN | HENRY DAVID THOREAU · WALDEN | HENRY DAVID THOREAU · WALDEN | HENRY DAVID THOREAU · WALDEN | HENRY DAVID THOREAU · WALDEN | 亨利·戴维·梭罗 · 瓦尔登湖 | 헨리 데이비드 소로 · 월든 | ГЕНРИ ДЭВИД ТОРО · УОЛДЕН | هنري ديفيد ثورو · والدن
THE SOUL IS DYED | A ALMA SE TINGE | EL ALMA SE TIÑE | L'ÂME SE TEINT | ANG KALULUWA AY KINUKULAYAN | TÂM HỒN NHUỐM MÀU | 灵魂被 | 영혼은 | ДУША ОКРАШИВАЕТСЯ | تتلوّن الروح
BY THE THOUGHTS | DOS PENSAMENTOS | DE LOS PENSAMIENTOS | DE SES PENSÉES | NG MGA KAISIPAN | BỞI NHỮNG Ý NGHĨ | 思想所染 | 생각으로 물든다 | МЫСЛЯМИ | بالأفكار
MARCUS AURELIUS · 121–180 | MARCO AURÉLIO · 121–180 | MARCO AURELIO · 121–180 | MARC AURÈLE · 121–180 | MARCUS AURELIUS · 121–180 | MARCUS AURELIUS · 121–180 | 马可·奥勒留 · 121–180 | 마르쿠스 아우렐리우스 · 121–180 | МАРК АВРЕЛИЙ · 121–180 | ماركوس أوريليوس · 121–180
ART IS LONG, LIFE IS SHORT | A ARTE É LONGA, A VIDA É BREVE | EL ARTE ES LARGO, LA VIDA ES BREVE | L'ART EST LONG, LA VIE EST BRÈVE | MAHABA ANG SINING, MAIKLI ANG BUHAY | NGHỆ THUẬT DÀI LÂU, ĐỜI NGƯỜI NGẮN NGỦI | 艺术长久，生命短暂 | 예술은 길고 인생은 짧다 | ЖИЗНЬ КОРОТКА, ИСКУССТВО ВЕЧНО | الفن طويل والحياة قصيرة
HIPPOCRATES · c. 460–370 BC | HIPÓCRATES · c. 460–370 a.C. | HIPÓCRATES · c. 460–370 a. C. | HIPPOCRATE · v. 460–370 av. J.-C. | HIPPOCRATES · c. 460–370 BC | HIPPOCRATES · k. 460–370 TCN | 希波克拉底 · 约公元前460–370年 | 히포크라테스 · 기원전 460년경–370 | ГИППОКРАТ · ок. 460–370 до н. э. | أبقراط · نحو 460–370 ق.م
THE ANALECTS · II.15 | OS ANALECTOS · II.15 | LAS ANALECTAS · II.15 | LES ENTRETIENS · II.15 | ANG ANALECTS · II.15 | LUẬN NGỮ · II.15 | 论语 · 为政 | 논어 · 위정 15 | БЕСЕДЫ И СУЖДЕНИЯ · II.15 | المختارات · 2.15
Learning without thought | Aprender sem pensar | Aprender sin pensar | Apprendre sans réfléchir | Ang pag-aaral nang walang pag-iisip | Học mà không nghĩ | 学而不思 | 배우기만 하고 생각하지 않으면 | Учиться и не думать | التعلّم بلا تفكير
is labour lost; | é trabalho perdido; | es trabajo perdido; | est peine perdue ; | ay sayang na pagod; | thì uổng công; | 则罔， | 얻는 것이 없고, | — напрасный труд; | جهد ضائع؛
thought without learning | pensar sem aprender | pensar sin aprender | réfléchir sans apprendre | ang pag-iisip nang walang pag-aaral | nghĩ mà không học | 思而不学 | 생각만 하고 배우지 않으면 | думать и не учиться | والتفكير بلا تعلّم
is perilous. | é perigoso. | es peligroso. | est périlleux. | ay mapanganib. | thì nguy hiểm. | 则殆。 | 위태롭다. | — опасно. | خطر.
CONFUCIUS · 551–479 BC | CONFÚCIO · 551–479 a.C. | CONFUCIO · 551–479 a. C. | CONFUCIUS · 551–479 av. J.-C. | CONFUCIUS · 551–479 BC | KHỔNG TỬ · 551–479 TCN | 孔子 · 公元前551–479年 | 공자 · 기원전 551–479 | КОНФУЦИЙ · 551–479 до н. э. | كونفوشيوس · 551–479 ق.م
WHAT DO I KNOW? | QUE SEI EU? | ¿QUÉ SÉ YO? | LA DEVISE DE MONTAIGNE | ANO BA ANG ALAM KO? | TÔI BIẾT GÌ? | 我知道什么？ | 나는 무엇을 아는가? | ЧТО Я ЗНАЮ? | ماذا أعرف؟
MICHEL DE MONTAIGNE · 1533–1592 | MICHEL DE MONTAIGNE · 1533–1592 | MICHEL DE MONTAIGNE · 1533–1592 | MICHEL DE MONTAIGNE · 1533–1592 | MICHEL DE MONTAIGNE · 1533–1592 | MICHEL DE MONTAIGNE · 1533–1592 | 米歇尔·德·蒙田 · 1533–1592 | 미셸 드 몽테뉴 · 1533–1592 | МИШЕЛЬ ДЕ МОНТЕНЬ · 1533–1592 | ميشيل دي مونتين · 1533–1592
The Love which moves | O Amor que move | El Amor que mueve | L'Amour qui meut | Ang Pag-ibig na nagpapagalaw | Tình Yêu làm chuyển động | 爱，推动着 | 해와 다른 별들을 | Любовь, что движет | الحب الذي يحرّك
the sun and the other stars. | o sol e as outras estrelas. | el sol y las demás estrellas. | le soleil et les autres étoiles. | sa araw at sa iba pang bituin. | mặt trời và muôn vì sao. | 太阳和其他群星。 | 움직이는 사랑. | солнце и светила. | الشمس وسائر النجوم.
DANTE ALIGHIERI · 1265–1321 | DANTE ALIGHIERI · 1265–1321 | DANTE ALIGHIERI · 1265–1321 | DANTE ALIGHIERI · 1265–1321 | DANTE ALIGHIERI · 1265–1321 | DANTE ALIGHIERI · 1265–1321 | 但丁·阿利吉耶里 · 1265–1321 | 단테 알리기에리 · 1265–1321 | ДАНТЕ АЛИГЬЕРИ · 1265–1321 | دانتي أليغييري · 1265–1321
DRIPPING WATER HOLLOWS OUT STONE | A GOTA D'ÁGUA FURA A PEDRA | LA GOTA HORADA LA PIEDRA | LA GOUTTE CREUSE LA PIERRE | ANG PATAK NG TUBIG AY BUMUBUTAS SA BATO | NƯỚC CHẢY ĐÁ MÒN | 滴水穿石 | 낙숫물이 바위를 뚫는다 | КАПЛЯ КАМЕНЬ ТОЧИТ | قطرة الماء تثقب الحجر
OVID · 43 BC – AD 17 | OVÍDIO · 43 a.C. – 17 d.C. | OVIDIO · 43 a. C. – 17 d. C. | OVIDE · 43 av. J.-C. – 17 apr. J.-C. | OVID · 43 BC – AD 17 | OVID · 43 TCN – 17 SCN | 奥维德 · 公元前43年–公元17年 | 오비디우스 · 기원전 43–서기 17 | ОВИДИЙ · 43 до н. э. – 17 н. э. | أوفيد · 43 ق.م – 17 م
ONE SWALLOW DOES NOT MAKE A SUMMER | UMA ANDORINHA SÓ NÃO FAZ VERÃO | UNA GOLONDRINA NO HACE VERANO | UNE HIRONDELLE NE FAIT PAS LE PRINTEMPS | HINDI NAGIGING TAG-INIT SA ISANG LANGAY-LANGAYAN | MỘT CON ÉN KHÔNG LÀM NÊN MÙA XUÂN | 一燕不成夏 | 제비 한 마리가 여름을 만들지 않는다 | ОДНА ЛАСТОЧКА ВЕСНЫ НЕ ДЕЛАЕТ | سنونو واحد لا يصنع الربيع
ARISTOTLE · 384–322 BC | ARISTÓTELES · 384–322 a.C. | ARISTÓTELES · 384–322 a. C. | ARISTOTE · 384–322 av. J.-C. | ARISTOTLE · 384–322 BC | ARISTOTLE · 384–322 TCN | 亚里士多德 · 公元前384–322年 | 아리스토텔레스 · 기원전 384–322 | АРИСТОТЕЛЬ · 384–322 до н. э. | أرسطو · 384–322 ق.م
POOR RICHARD · 1737 | POBRE RICARDO · 1737 | EL POBRE RICARDO · 1737 | LE PAUVRE RICHARD · 1737 | POOR RICHARD · 1737 | RICHARD NGHÈO · 1737 | 穷理查年鉴 · 1737 | 가난한 리처드 · 1737 | БЕДНЫЙ РИЧАРД · 1737 | ريتشارد الفقير · 1737
Well done | Bem feito | Bien hecho | Bien faire | Ang mahusay na gawa | Làm tốt | 做得好 | 잘한 일이 | Хорошо сделанное | العمل الجيد
is better than | é melhor que | es mejor que | vaut mieux que | ay mas mabuti kaysa | hơn là | 胜过 | 잘한 말보다 | лучше, чем | خير من
well said. | bem dito. | bien dicho. | bien dire. | mahusay na salita. | nói hay. | 说得好。 | 낫다. | хорошо сказанное. | القول الجيد.
BENJAMIN FRANKLIN · 1706–1790 | BENJAMIN FRANKLIN · 1706–1790 | BENJAMIN FRANKLIN · 1706–1790 | BENJAMIN FRANKLIN · 1706–1790 | BENJAMIN FRANKLIN · 1706–1790 | BENJAMIN FRANKLIN · 1706–1790 | 本杰明·富兰克林 · 1706–1790 | 벤저민 프랭클린 · 1706–1790 | БЕНДЖАМИН ФРАНКЛИН · 1706–1790 | بنجامين فرانكلين · 1706–1790
""")
