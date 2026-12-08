"""Fairy Tales & Myths: each tale by its name in that language (Chapeuzinho Vermelho, ليلى والذئب, 小红帽)."""
from design_i18n import make, more

G = ("irmãos grimm", "hermanos grimm", "frères grimm", "magkapatid na grimm", "anh em grimm", "格林兄弟", "그림 형제", "братья гримм", "الأخوان غريم")
T = make([
    ("Little Red Riding Hood", "Chapeuzinho Vermelho", "Caperucita Roja", "Le Petit Chaperon rouge", "Si Pulang Kapa", "Cô bé quàng khăn đỏ", "小红帽", "빨간 모자",
     "Красная Шапочка", "ليلى والذئب"),
    ("A TALE FROM PERRAULT & GRIMM", "um conto de perrault e grimm", "un cuento de perrault y grimm", "un conte de perrault et grimm",
     "isang kuwento nina perrault at grimm", "truyện của perrault và grimm", "佩罗与格林童话", "페로와 그림 형제의 동화", "сказка перро и братьев гримм", "حكاية من بيرو وغريم"),
    ("“Don't stray from the path.”", "“Não saia do caminho.”", "“No te salgas del camino.”", "« Ne t'écarte pas du chemin. »", "“Huwag kang lilihis sa daan.”",
     "“Đừng đi lạc khỏi đường.”", "“别离开小路。”", "“길에서 벗어나지 마.”", "«Не сходи с тропинки.»", "«لا تحِد عن الطريق.»"),
    ("Rapunzel,", "Rapunzel,", "Rapunzel,", "Raiponce,", "Rapunzel,", "Rapunzel ơi,", "长发公主，", "라푼젤,", "Рапунцель,", "رابونزل،"),
    ("let down your hair.", "jogue suas tranças.", "suelta tu cabello.", "descends tes cheveux.", "ilaylay mo ang iyong buhok.", "thả tóc xuống nào.", "放下你的长发。",
     "머리카락을 내려 주렴.", "спусти косу.", "أرخي شعرك."),
    ("BROTHERS GRIMM",) + G,
    ("BROTHERS GRIMM · 1812",) + tuple(g + " · 1812" for g in G),
    ("Hansel & Gretel", "João e Maria", "Hansel y Gretel", "Hansel et Gretel", "Hansel at Gretel", "Hansel và Gretel", "糖果屋", "헨젤과 그레텔", "Гензель и Гретель", "هانسل وغريتل"),
    ("“Nibble, nibble, little mouse,", "“Rói, rói, ratinho,", "“Mordisquito, ratoncito,", "« Grignote, grignote, petite souris,", "“Kagat, kagat, munting daga,",
     "“Gặm gặm, chuột nhắt ơi,", "“咔嚓咔嚓，小老鼠，", "“사각사각 생쥐야,", "«Хрум-хрум, мышка,", "«قضمة قضمة يا فأرتي،"),
    ("who is nibbling at my house?”", "quem está roendo a minha casinha?”", "¿quién muerde mi casita?”", "qui grignote ma maison ? »", "sino ang kumakagat sa bahay ko?”",
     "ai đang gặm nhà ta đấy?”", "是谁在啃我的小屋？”", "누가 내 집을 갉아먹니?”", "кто грызёт мой домик?»", "من يقضم بيتي؟»"),
    ("The Little Mermaid", "A Pequena Sereia", "La Sirenita", "La Petite Sirène", "Ang Munting Sirena", "Nàng tiên cá", "海的女儿", "인어공주", "Русалочка", "حورية البحر الصغيرة"),
    ("Cinderella", "Cinderela", "Cenicienta", "Cendrillon", "Cinderella", "Lọ Lem", "灰姑娘", "신데렐라", "Золушка", "سندريلا"),
    ("AT THE STROKE OF MIDNIGHT", "ao bater da meia-noite", "al dar la medianoche", "aux douze coups de minuit", "sa pagsapit ng hatinggabi", "khi đồng hồ điểm nửa đêm",
     "午夜钟声敲响时", "자정을 알리는 종소리에", "с последним ударом полуночи", "مع دقات منتصف الليل"),
    ("“If the shoe fits…”", "“Se o sapato servir…”", "“Si el zapato te queda…”", "« Si la pantoufle te va… »", "“Kung kasya ang sapatos…”", "“Nếu chiếc giày vừa…”",
     "“如果鞋子合脚……”", "“구두가 맞는다면…”", "«Если туфелька впору…»", "«إن ناسبك الحذاء…»"),
    ("The Princess & the Pea", "A Princesa e a Ervilha", "La princesa y el guisante", "La Princesse au petit pois", "Ang Prinsesa at ang Gisantes",
     "Nàng công chúa và hạt đậu", "豌豆公主", "공주와 완두콩", "Принцесса на горошине", "الأميرة وحبة البازلاء"),
    ("BRIAR ROSE · BROTHERS GRIMM", "rosa-espinho · irmãos grimm", "rosita espinosa · hermanos grimm", "églantine · frères grimm", "briar rose · magkapatid na grimm",
     "hoa hồng gai · anh em grimm", "玫瑰公主 · 格林兄弟", "들장미 공주 · 그림 형제", "шиповничек · братья гримм", "وردة الشوك · الأخوان غريم"),
    ("Sleeping Beauty", "A Bela Adormecida", "La Bella Durmiente", "La Belle au bois dormant", "Ang Natutulog na Prinsesa", "Người đẹp ngủ trong rừng", "睡美人",
     "잠자는 숲속의 공주", "Спящая красавица", "الأميرة النائمة"),
    ("…and the whole castle slept a hundred years.", "…e o castelo inteiro dormiu cem anos.", "…y todo el castillo durmió cien años.",
     "…et tout le château dormit cent ans.", "…at natulog ang buong kastilyo nang sandaang taon.", "…và cả lâu đài ngủ suốt trăm năm.", "……整座城堡沉睡了一百年。",
     "…그리고 온 성이 백 년 동안 잠들었다.", "…и весь замок проспал сто лет.", "…ونام القصر كله مئة عام."),
    ("JACK AND THE BEANSTALK", "joão e o pé de feijão", "juan y las habichuelas mágicas", "jack et le haricot magique", "si jack at ang puno ng bitsuwelas",
     "jack và cây đậu thần", "杰克与魔豆", "잭과 콩나무", "джек и бобовый стебель", "جاك وشجرة الفاصولياء"),
    ("Snow White", "Branca de Neve", "Blancanieves", "Blanche-Neige", "Snow White", "Bạch Tuyết", "白雪公主", "백설공주", "Белоснежка", "بياض الثلج"),
    ("White as snow, red as blood,", "Branca como a neve, vermelha como o sangue,", "Blanca como la nieve, roja como la sangre,",
     "Blanche comme la neige, rouge comme le sang,", "Puti gaya ng niyebe, pula gaya ng dugo,", "Trắng như tuyết, đỏ như máu,", "白如雪，红如血，",
     "눈처럼 희고, 피처럼 붉고,", "Бела как снег, румяна как кровь,", "بيضاء كالثلج، حمراء كالدم،"),
    ("black as ebony.", "negra como o ébano.", "negra como el ébano.", "noire comme l'ébène.", "itim gaya ng ebano.", "đen như gỗ mun.", "黑如乌木。", "흑단처럼 검은.",
     "черноволоса, как эбеновое дерево.", "سوداء كالأبنوس."),
])
TITLE = {"little-red-riding-hood": ["Little Red Riding Hood"], "rapunzel": ["Rapunzel,"], "hansel-and-gretel": ["Hansel & Gretel"],
         "the-little-mermaid": ["The Little Mermaid"], "cinderella": ["Cinderella"], "the-princess-and-the-pea": ["The Princess & the Pea"],
         "sleeping-beauty": ["Sleeping Beauty"], "jack-and-the-beanstalk": ["JACK AND THE BEANSTALK"], "snow-white": ["Snow White"]}

# ---- the designs behind "See more"
more(T, """
The Snow Queen | A Rainha da Neve | La reina de las nieves | La Reine des neiges | Ang Reyna ng Niyebe | Bà chúa Tuyết | 冰雪女王 | 눈의 여왕 | Снежная королева | ملكة الثلج
HANS CHRISTIAN ANDERSEN · 1844 | HANS CHRISTIAN ANDERSEN · 1844 | HANS CHRISTIAN ANDERSEN · 1844 | HANS CHRISTIAN ANDERSEN · 1844 | HANS CHRISTIAN ANDERSEN · 1844 | HANS CHRISTIAN ANDERSEN · 1844 | 安徒生 · 1844 | 한스 크리스티안 안데르센 · 1844 | ГАНС ХРИСТИАН АНДЕРСЕН · 1844 | هانس كريستيان أندرسن · 1844
HANS CHRISTIAN ANDERSEN · 1843 | HANS CHRISTIAN ANDERSEN · 1843 | HANS CHRISTIAN ANDERSEN · 1843 | HANS CHRISTIAN ANDERSEN · 1843 | HANS CHRISTIAN ANDERSEN · 1843 | HANS CHRISTIAN ANDERSEN · 1843 | 安徒生 · 1843 | 한스 크리스티안 안데르센 · 1843 | ГАНС ХРИСТИАН АНДЕРСЕН · 1843 | هانس كريستيان أندرسن · 1843
HANS CHRISTIAN ANDERSEN · 1835 | HANS CHRISTIAN ANDERSEN · 1835 | HANS CHRISTIAN ANDERSEN · 1835 | HANS CHRISTIAN ANDERSEN · 1835 | HANS CHRISTIAN ANDERSEN · 1835 | HANS CHRISTIAN ANDERSEN · 1835 | 安徒生 · 1835 | 한스 크리스티안 안데르센 · 1835 | ГАНС ХРИСТИАН АНДЕРСЕН · 1835 | هانس كريستيان أندرسن · 1835
ALADDIN | ALADIM | ALADINO | ALADIN | ALADDIN | ALADDIN | 阿拉丁 | 알라딘 | АЛАДДИН | علاء الدين
THE THOUSAND AND ONE NIGHTS | AS MIL E UMA NOITES | LAS MIL Y UNA NOCHES | LES MILLE ET UNE NUITS | ANG ISANLIBO'T ISANG GABI | NGHÌN LẺ MỘT ĐÊM | 一千零一夜 | 천일야화 | ТЫСЯЧА И ОДНА НОЧЬ | ألف ليلة وليلة
“New lamps for old!” | “Lâmpadas novas por velhas!” | “¡Lámparas nuevas por viejas!” | “Lampes neuves contre vieilles lampes !” | “Bagong lampara kapalit ng luma!” | “Đổi đèn cũ lấy đèn mới!” | “旧灯换新灯！” | “헌 램프 주면 새 램프 줘요!” | “Новые лампы на старые!” | مصابيح جديدة بدل القديمة!
Persephone | Perséfone | Perséfone | Perséphone | Persephone | Persephone | 珀耳塞福涅 | 페르세포네 | Персефона | برسيفوني
A GREEK MYTH · THE HYMN TO DEMETER | UM MITO GREGO · O HINO A DEMÉTER | UN MITO GRIEGO · EL HIMNO A DEMÉTER | UN MYTHE GREC · L'HYMNE À DÉMÉTER | MITOLOHIYANG GRIYEGO · ANG HIMNO KAY DEMETER | THẦN THOẠI HY LẠP · THÁNH CA DEMETER | 希腊神话 · 德墨忒尔颂歌 | 그리스 신화 · 데메테르 찬가 | ГРЕЧЕСКИЙ МИФ · ГИМН ДЕМЕТРЕ | أسطورة إغريقية · ترنيمة ديميتر
Six seeds, six months of winter. | Seis sementes, seis meses de inverno. | Seis semillas, seis meses de invierno. | Six graines, six mois d'hiver. | Anim na buto, anim na buwan ng taglamig. | Sáu hạt lựu, sáu tháng mùa đông. | 六颗种子，六个月的冬天。 | 씨앗 여섯 알, 겨울 여섯 달. | Шесть зёрен — шесть месяцев зимы. | ست بذور، ستة أشهر من الشتاء.
ICARUS | ÍCARO | ÍCARO | ICARE | ICARUS | ICARUS | 伊卡洛斯 | 이카로스 | ИКАР | إيكاروس
Fly the middle course. | Voe pelo caminho do meio. | Vuela por el camino del medio. | Vole à mi-hauteur. | Lumipad sa gitnang landas. | Hãy bay ở lối giữa. | 飞在中间的航道上。 | 중간 길로 날아라. | Лети серединой пути. | طِر في المسار الأوسط.
DAEDALUS TO HIS SON · OVID | DÉDALO AO FILHO · OVÍDIO | DÉDALO A SU HIJO · OVIDIO | DÉDALE À SON FILS · OVIDE | SI DAEDALUS SA KANYANG ANAK · OVID | DAEDALUS DẶN CON · OVID | 代达罗斯致其子 · 奥维德 | 다이달로스가 아들에게 · 오비디우스 | ДЕДАЛ — СЫНУ · ОВИДИЙ | ديدالوس لابنه · أوفيد
PEGASUS | PÉGASO | PEGASO | PÉGASE | PEGASUS | PEGASUS | 珀伽索斯 | 페가수스 | ПЕГАС | بيغاسوس
Born of sea-foam, bound for the stars | Nascido da espuma do mar, rumo às estrelas | Nacido de la espuma del mar, rumbo a las estrellas | Né de l'écume, en route vers les étoiles | Isinilang sa bula ng dagat, patungo sa mga bituin | Sinh từ bọt biển, bay về các vì sao | 生于海沫，奔向群星 | 바다 거품에서 태어나 별을 향해 | Рождён из пены морской, летит к звёздам | وُلد من زبد البحر وانطلق نحو النجوم
Pandora's Box | A Caixa de Pandora | La caja de Pandora | La Boîte de Pandore | Ang Kahon ni Pandora | Chiếc hộp Pandora | 潘多拉的盒子 | 판도라의 상자 | Ящик Пандоры | صندوق باندورا
A GREEK MYTH · HESIOD | UM MITO GREGO · HESÍODO | UN MITO GRIEGO · HESÍODO | UN MYTHE GREC · HÉSIODE | MITOLOHIYANG GRIYEGO · HESIOD | THẦN THOẠI HY LẠP · HESIOD | 希腊神话 · 赫西俄德 | 그리스 신화 · 헤시오도스 | ГРЕЧЕСКИЙ МИФ · ГЕСИОД | أسطورة إغريقية · هسيود
…and at the bottom lay Hope. | …e no fundo restou a Esperança. | …y en el fondo quedó la Esperanza. | …et au fond restait l'Espérance. | …at sa ilalim ay naroon ang Pag-asa. | …và dưới đáy còn lại Hy Vọng. | ……而盒底留下了希望。 | …그리고 맨 밑에는 희망이 남았다. | …а на дне осталась Надежда. | وفي القاع بقي الأمل.
The Ugly Duckling | O Patinho Feio | El patito feo | Le Vilain Petit Canard | Ang Pangit na Bibe | Vịt con xấu xí | 丑小鸭 | 미운 오리 새끼 | Гадкий утёнок | البطة القبيحة
He was a swan all along. | Ele sempre foi um cisne. | Siempre fue un cisne. | Il était un cygne depuis toujours. | Isa pala siyang sisne mula pa noon. | Hóa ra chú vẫn luôn là thiên nga. | 他原来一直是只天鹅。 | 그는 처음부터 백조였다. | Он всегда был лебедем. | لقد كان بجعة منذ البداية.
Thumbelina | A Pequena Polegar | Pulgarcita | La Petite Poucette | Si Thumbelina | Cô bé Thumbelina | 拇指姑娘 | 엄지공주 | Дюймовочка | عقلة الإصبع
Scarcely half as long as a thumb | Nem metade do tamanho de um polegar | Apenas la mitad de un pulgar | À peine la moitié d'un pouce | Halos kalahati lang ng hinlalaki | Chưa bằng nửa ngón tay cái | 还没有半个拇指长 | 엄지손가락 반만 한 크기 | Ростом едва ли с дюйм | بالكاد نصف طول الإبهام
Slow and steady | Devagar e sempre | Lento pero seguro | Rien ne sert de courir, | Dahan-dahan pero tuloy-tuloy | Chậm mà chắc | 稳扎稳打， | 천천히 꾸준히 가면 | Тише едешь — | البطء والثبات
wins the race. | se vence a corrida. | se gana la carrera. | il faut partir à point. | ang nananalo. | sẽ thắng cuộc đua. | 终能取胜。 | 경주에서 이긴다. | дальше будешь. | يكسبان السباق.
THE TORTOISE AND THE HARE · AESOP | A LEBRE E A TARTARUGA · ESOPO | LA LIEBRE Y LA TORTUGA · ESOPO | LE LIÈVRE ET LA TORTUE · ÉSOPE | ANG PAGONG AT ANG KUNEHO · AESOP | RÙA VÀ THỎ · AESOP | 龟兔赛跑 · 伊索 | 토끼와 거북 · 이솝 | ЧЕРЕПАХА И ЗАЯЦ · ЭЗОП | السلحفاة والأرنب · إيسوب
Sour grapes! | Estão verdes! | ¡Están verdes! | Ils sont trop verts ! | Maasim naman ang ubas! | Nho còn xanh lắm! | 葡萄是酸的！ | 저 포도는 시어! | Зелен виноград! | العنب حامض!
THE FOX AND THE GRAPES · AESOP | A RAPOSA E AS UVAS · ESOPO | LA ZORRA Y LAS UVAS · ESOPO | LE RENARD ET LES RAISINS · ÉSOPE | ANG SORO AT ANG UBAS · AESOP | CÁO VÀ CHÙM NHO · AESOP | 狐狸与葡萄 · 伊索 | 여우와 포도 · 이솝 | ЛИСИЦА И ВИНОГРАД · ЭЗОП | الثعلب والعنب · إيسوب
Goldilocks | Cachinhos Dourados | Ricitos de Oro | Boucle d'or | Si Goldilocks | Cô bé tóc vàng | 金发姑娘 | 골디락스와 | Златовласка | ذات الشعر الذهبي
AND THE THREE BEARS | E OS TRÊS URSOS | Y LOS TRES OSOS | ET LES TROIS OURS | AT ANG TATLONG OSO | VÀ BA CHÚ GẤU | 和三只熊 | 곰 세 마리 | И ТРИ МЕДВЕДЯ | والدببة الثلاثة
“This porridge is just right!” | “Este mingau está no ponto!” | “¡Esta avena está perfecta!” | “Ce porridge est parfait !” | “Tamang-tama ang lugaw na ito!” | “Bát cháo này vừa ăn quá!” | “这碗粥刚刚好！” | “이 죽은 딱 좋아!” | “Эта каша — в самый раз!” | هذه العصيدة مناسبة تمامًا!
The Frog Prince | O Príncipe Sapo | El príncipe rana | Le Roi grenouille | Ang Prinsipeng Palaka | Hoàng tử ếch | 青蛙王子 | 개구리 왕자 | Король-лягушонок | الأمير الضفدع
A TALE FROM THE BROTHERS GRIMM | UM CONTO DOS IRMÃOS GRIMM | UN CUENTO DE LOS HERMANOS GRIMM | UN CONTE DES FRÈRES GRIMM | ISANG KUWENTO NG MAGKAPATID NA GRIMM | TRUYỆN CỔ GRIMM | 格林兄弟童话 | 그림 형제 동화 | СКАЗКА БРАТЬЕВ ГРИММ | حكاية من الأخوين غريم
“In olden times, when wishing still helped…” | “Antigamente, quando desejar ainda ajudava…” | “En los viejos tiempos, cuando desear aún servía…” | “Au temps jadis, quand les souhaits s'exauçaient encore…” | “Noong unang panahon, nang may bisa pa ang pagnanais…” | “Ngày xửa ngày xưa, khi ước mơ còn linh nghiệm…” | “从前，当许愿还灵验的时候……” | “옛날 옛적, 소원이 아직 이루어지던 시절…” | “В старые времена, когда желания ещё сбывались…” | في الزمن القديم، حين كانت الأمنيات تتحقق
Puss in Boots | O Gato de Botas | El gato con botas | Le Chat botté | Ang Pusang may Bota | Mèo đi hia | 穿靴子的猫 | 장화 신은 고양이 | Кот в сапогах | القط ذو الحذاء
CHARLES PERRAULT · 1697 | CHARLES PERRAULT · 1697 | CHARLES PERRAULT · 1697 | CHARLES PERRAULT · 1697 | CHARLES PERRAULT · 1697 | CHARLES PERRAULT · 1697 | 夏尔·佩罗 · 1697 | 샤를 페로 · 1697 | ШАРЛЬ ПЕРРО · 1697 | شارل بيرو · 1697
“The lands of my lord, the Marquis of Carabas!” | “As terras do meu senhor, o Marquês de Carabás!” | “¡Las tierras de mi señor, el Marqués de Carabás!” | “Les terres de mon maître, le marquis de Carabas !” | “Ang lupain ng aking panginoon, ang Marquis ng Carabas!” | “Đất đai của chủ tôi, Hầu tước Carabas!” | “这是我主人卡拉巴斯侯爵的领地！” | “우리 주인 카라바 후작님의 땅이에요!” | “Земли моего господина, маркиза Карабаса!” | أراضي سيدي، ماركيز كاراباس!
The Elves | Os Duendes | Los duendes | Les Lutins | Ang mga Duwende | Những chú yêu tinh | 小精灵 | 꼬마 요정과 | Эльфы | الأقزام
& the Shoemaker | e o Sapateiro | y el zapatero | et le Cordonnier | at ang Sapatero | và ông thợ giày | 和鞋匠 | 구두장이 | и сапожник | والإسكافي
King Arthur | Rei Artur | El rey Arturo | Le Roi Arthur | Haring Arthur | Vua Arthur | 亚瑟王 | 아서 왕 | Король Артур | الملك آرثر
THE SWORD IN THE STONE | A ESPADA NA PEDRA | LA ESPADA EN LA PIEDRA | L'ÉPÉE DANS LA PIERRE | ANG ESPADA SA BATO | THANH GƯƠM TRONG ĐÁ | 石中剑 | 바위 속의 검 | МЕЧ В КАМНЕ | السيف في الصخرة
“Whoso pulleth out this sword…” | “Quem arrancar esta espada…” | “Quien saque esta espada…” | “Quiconque retirera cette épée…” | “Sinumang makahugot ng espadang ito…” | “Ai rút được thanh gươm này…” | “谁能拔出此剑……” | “이 검을 뽑는 자는…” | “Кто вытащит этот меч…” | من يسحب هذا السيف
Robin Hood | Robin Hood | Robin Hood | Robin des Bois | Robin Hood | Robin Hood | 罗宾汉 | 로빈 후드 | Робин Гуд | روبن هود
SHERWOOD FOREST | FLORESTA DE SHERWOOD | BOSQUE DE SHERWOOD | FORÊT DE SHERWOOD | GUBAT NG SHERWOOD | RỪNG SHERWOOD | 舍伍德森林 | 셔우드 숲 | ШЕРВУДСКИЙ ЛЕС | غابة شيروود
Split the arrow in the gold. | Parta a flecha no alvo dourado. | Parte la flecha en el centro dorado. | Fends la flèche en plein cœur. | Hatiin ang palaso sa gitnang ginto. | Chẻ đôi mũi tên giữa hồng tâm. | 一箭劈开靶心之箭。 | 과녁 한가운데 화살을 쪼개라. | Расщепи стрелу в самом центре. | اشطر السهم في قلب الهدف.
“Open, Sesame!” | “Abre-te, Sésamo!” | “¡Ábrete, Sésamo!” | “Sésame, ouvre-toi !” | “Bumukas ka, Sesame!” | “Vừng ơi, mở ra!” | “芝麻开门！” | “열려라, 참깨!” | “Сезам, откройся!” | افتح يا سمسم!
ALI BABA AND THE FORTY THIEVES | ALI BABÁ E OS QUARENTA LADRÕES | ALÍ BABÁ Y LOS CUARENTA LADRONES | ALI BABA ET LES QUARANTE VOLEURS | SI ALI BABA AT ANG APATNAPUNG MAGNANAKAW | ALI BABA VÀ BỐN MƯƠI TÊN CƯỚP | 阿里巴巴与四十大盗 | 알리바바와 40인의 도적 | АЛИ-БАБА И СОРОК РАЗБОЙНИКОВ | علي بابا والأربعون لصًا
Sinbad the Sailor | Simbad, o Marujo | Simbad el marino | Sinbad le marin | Si Sinbad ang Mandaragat | Thủy thủ Sinbad | 水手辛巴达 | 뱃사람 신드바드 | Синдбад-мореход | السندباد البحري
The Trojan Horse | O Cavalo de Troia | El caballo de Troya | Le Cheval de Troie | Ang Kabayong Trojan | Con ngựa thành Troy | 特洛伊木马 | 트로이의 목마 | Троянский конь | حصان طروادة
THE FALL OF TROY · VIRGIL | A QUEDA DE TROIA · VIRGÍLIO | LA CAÍDA DE TROYA · VIRGILIO | LA CHUTE DE TROIE · VIRGILE | ANG PAGBAGSAK NG TROY · VIRGIL | THÀNH TROY THẤT THỦ · VIRGIL | 特洛伊的陷落 · 维吉尔 | 트로이의 함락 · 베르길리우스 | ПАДЕНИЕ ТРОИ · ВЕРГИЛИЙ | سقوط طروادة · فرجيل
“Beware of Greeks bearing gifts.” | “Cuidado com gregos trazendo presentes.” | “Desconfía de los griegos que traen regalos.” | “Méfie-toi des Grecs, même porteurs de cadeaux.” | “Mag-ingat sa mga Griyegong may dalang regalo.” | “Hãy coi chừng người Hy Lạp mang quà.” | “当心送礼的希腊人。” | “선물을 든 그리스인을 조심하라.” | “Бойтесь данайцев, дары приносящих.” | احذروا الإغريق ولو جاؤوا بالهدايا.
Yggdrasil | Yggdrasil | Yggdrasil | Yggdrasil | Yggdrasil | Yggdrasil | 尤克特拉希尔 | 이그드라실 | Иггдрасиль | يغدراسيل
THE WORLD TREE · NORSE MYTH | A ÁRVORE DO MUNDO · MITO NÓRDICO | EL ÁRBOL DEL MUNDO · MITO NÓRDICO | L'ARBRE-MONDE · MYTHE NORDIQUE | ANG PUNO NG MUNDO · MITOLOHIYANG NORSE | CÂY THẾ GIỚI · THẦN THOẠI BẮC ÂU | 世界之树 · 北欧神话 | 세계수 · 북유럽 신화 | МИРОВОЕ ДРЕВО · СКАНДИНАВСКИЙ МИФ | شجرة العالم · أسطورة إسكندنافية
MJÖLNIR | MJÖLNIR | MJÖLNIR | MJÖLNIR | MJÖLNIR | MJÖLNIR | 妙尔尼尔 | 묠니르 | МЬЁЛЬНИР | ميولنير
Thor's hammer · from the Norse myths | O martelo de Thor · dos mitos nórdicos | El martillo de Thor · de los mitos nórdicos | Le marteau de Thor · des mythes nordiques | Ang martilyo ni Thor · mula sa mitolohiyang Norse | Búa của Thor · từ thần thoại Bắc Âu | 索尔之锤 · 出自北欧神话 | 토르의 망치 · 북유럽 신화에서 | Молот Тора · из скандинавских мифов | مطرقة ثور · من الأساطير الإسكندنافية
""")


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
the-fox-and-the-grapes | A raposa e as uvas | La zorra y las uvas | Le renard et les raisins | Ang soro at ang ubas | Con cáo và chùm nho | 狐狸和葡萄 | 여우와 포도 | Лиса и виноград | الثعلب والعنب
""")
