"""Kitchen Words."""
from design_i18n import make, more

T = make([
    ("but first,", "mas antes,", "pero primero,", "mais d'abord,", "pero una,", "nhưng trước hết,", "但首先，", "일단", "но сначала", "لكن أولًا"),
    ("COFFEE", "café", "café", "café", "kape", "cà phê", "咖啡", "커피부터", "кофе", "القهوة"),
    ("bless", "abençoe", "bendice", "bénis", "pagpalain", "xin ban phước", "保佑", "축복해", "благослови", "بارك"),
    ("THIS", "esta", "este", "ce", "ang kalat", "cho", "这个", "이", "этот", "هذه"),
    ("MESS", "bagunça", "desorden", "bazar", "na ito", "bừa bộn", "乱糟糟", "난장판", "бардак", "الفوضى"),
    ("HOME", "lar", "hogar", "maison", "tahanan", "mái ấm", "甜蜜", "즐거운", "дом,", "يا"),
    ("sweet", "doce", "dulce", "douce", "kong", "thân yêu", "的", "나의", "милый", "بيتي"),
    ("HOME@2", "lar", "hogar", "maison", "mahal", "nhà ta", "家", "집", "дом", "الحلو"),
    ("STAY", "fique", "quédate", "reste", "manatiling", "ở nhà", "保持", "포근하게", "пусть будет", "ابقَ"),
    ("cozy", "aconchegado", "calentito", "au chaud", "maginhawa", "thật ấm áp", "温暖舒适", "지내요", "уютно", "دافئًا"),
    ("KISS", "beije", "besa", "embrassez", "halikan", "hôn", "亲一下", "뽀뽀해", "поцелуй", "قبّل"),
    ("the cook", "o cozinheiro", "al cocinero", "le chef", "ang kusinero", "đầu bếp đi", "大厨", "요리사에게", "повара", "الطاهي"),
    ("LETTUCE", "vamos", "vamos a", "passons", "tara,", "cùng", "开饭", "자, 이제", "давайте", "هيا"),
    ("eat", "comer", "comer", "à table", "kain", "ăn nào", "啦", "먹자", "есть", "نأكل"),
    ("life happens,", "a vida acontece,", "la vida pasa,", "la vie est dure,", "nangyayari ang buhay,", "đời là thế,", "生活难免意外，",
     "인생은 그런 거지,", "в жизни бывает всякое,", "الحياة صعبة،"),
    ("helps", "ajuda", "ayuda", "aide", "nakakatulong", "giúp ích", "来帮忙", "도와줘", "помогает", "تساعد"),
    ("wine", "hora do", "hora del", "l'heure du", "oras ng", "giờ", "红酒", "와인", "время", "وقت"),
    ("O'CLOCK", "vinho", "vino", "vin", "alak", "uống rượu", "时间", "타임", "вина", "النبيذ"),
    ("EAT WELL", "coma bem", "come bien", "mange bien", "kumain nang mabuti", "ăn ngon", "好好吃饭", "잘 먹고", "ешь вкусно", "كُل جيدًا"),
    ("laugh often", "ria sempre", "ríe seguido", "ris souvent", "tumawa nang madalas", "cười nhiều", "常常欢笑", "자주 웃고", "смейся чаще", "اضحك كثيرًا"),
    ("LOVE MUCH", "ame muito", "ama mucho", "aime beaucoup", "magmahal nang lubos", "yêu thương nhiều", "用心去爱", "많이 사랑하기", "люби сильно", "أحب بعمق"),
])
D = {"life-happens-coffee-helps": make([("COFFEE", "café", "café", "le café", "kape", "cà phê", "咖啡", "커피가", "кофе", "القهوة")]),
     # "farmhouse" + "kitchen" came out "cozinha da cozinha": here the first line is the kitchen, the second the farm
     "farmhouse-kitchen": make([("FARMHOUSE", "cozinha", "cocina", "cuisine", "kusina", "bếp", "农舍", "농가", "деревенская", "مطبخ"),
                                ("KITCHEN", "da fazenda", "de campo", "de ferme", "sa bukid", "nông trại", "厨房", "주방", "кухня", "المزرعة")])}
TITLE = {"but-first-coffee-classic": ["but first,", "COFFEE"], "bless-this-mess-classic": ["bless", "THIS", "MESS"],
         "home-sweet-home-classic": ["HOME", "sweet", "HOME@2"], "stay-cozy-classic": ["STAY", "cozy"], "kiss-the-cook": ["KISS", "the cook"],
         "lettuce-eat": ["LETTUCE", "eat"], "life-happens-coffee-helps": ["life happens,", "COFFEE", "helps"], "wine-oclock": ["wine", "O'CLOCK"],
         "eat-well-laugh-often-love-much": ["EAT WELL", "laugh often", "LOVE MUCH"]}

# ---- the designs behind "See more"
more(T, """
KITCHEN | cozinha | cocina | cuisine | kusina | bếp | 厨房 | 주방 | кухня | المطبخ
CLOSED | fechada | cerrada | fermée | sarado | đóng cửa | 打烊 | 마감 | закрыта | مغلق
this chick | esta mulher | esta chica | cette nana | ang babaeng ito | bà đây | 本姑娘 | 나 오늘 | эта дама | هذه السيدة
HAS HAD IT | já deu | ya se cansó | en a marre | suko na | mệt rồi | 受够了 | 끝났어 | устала | اكتفت
but | mas | pero | mais | pero | nhưng | 但 | 일단 | но | لكن
first, | antes, | primero, | d'abord, | una, | trước hết, | 首先， | 먼저, | сначала | أولًا
rise & | levanta & | arriba & | debout & | gising & | dậy đi & | 起床 | 일어나 | вставай | انهض
SHINE | brilha | a brillar | brille | ngiti | tỏa sáng | 闪耀 | 빛나자 | и сияй | وتألّق
BRUNCH | turma do | equipo de | la team | barkada | hội | 早午餐 | 브런치 | бранч- | فريق
squad | brunch | brunch | brunch | sa brunch | brunch | 小分队 | 멤버 | команда | البرانش
the kitchen is the | a cozinha é o | la cocina es el | la cuisine est le | ang kusina ang | bếp là | 厨房是 | 부엌은 | кухня — | المطبخ هو
HEART | coração | corazón | cœur | puso | trái tim | 家的 | 집의 | сердце | قلب
of the home | da casa | del hogar | de la maison | ng tahanan | của ngôi nhà | 心脏 | 심장 | дома | البيت
a true | um verdadeiro | un auténtico | un vrai | isang tunay na | một | 真正的 | 진정한 | настоящий | مغامر
WHISK | mestre | maestro | as | eksperto | cao thủ | 烘焙 | 베이킹 | мастер | حقيقي
TAKER | do batedor | del batidor | du fouet | sa batidor | đánh trứng | 冒险家 | 모험가 | венчика | بالمخفقة
BAKE BOLDLY | asse com coragem | hornea sin miedo | ose la pâtisserie | magbake nang matapang | cứ nướng mạnh dạn | 大胆烘焙 | 과감하게 굽자 | пеки смело | اخبز بجرأة
OLIVE | eu te | te | je t' | mahal | yêu | 我爱 | 사랑해 | люблю | أحبك
you | amo | quiero | aime | kita | bạn | 你 | 너를 | тебя | كثيرًا
HOME COOKING | comida caseira | comida casera | cuisine maison | lutong-bahay | cơm nhà | 家常菜 | 집밥 | домашняя еда | طبخ البيت
MADE FROM SCRATCH | feita do zero | hecha desde cero | fait maison | ginawa mula sa simula | tự tay làm từ đầu | 从头做起 | 처음부터 직접 | с нуля | من الصفر
DINNER | o jantar | la cena | le dîner | ang hapunan | bữa tối | 晚餐 | 저녁 | ужин | العشاء
is served | está servido | está servida | est servi | ay handa na | đã sẵn sàng | 上桌啦 | 준비됐어요 | подан | جاهز
sorry for what I said | desculpa o que eu disse | perdón por lo que dije | pardon pour ce que j'ai dit | sorry sa nasabi ko | xin lỗi vì những gì tôi nói | 对不起我说的话 | 미안해, 그 말은 | прости за то, что сказал | آسف على ما قلت
WHEN I WAS | quando estava | cuando tenía | quand j'avais | noong ako'y | lúc tôi | 我那时 | 내가 | когда был | عندما كنت
HUNGRY | com fome | hambre | faim | gutom | đói | 太饿了 | 배고파서 | голоден | جائعًا
coffee & | café & | café & | café & | kape & | cà phê & | 咖啡 & | 커피 & | кофе & | قهوة و
KINDNESS | gentileza | amabilidad | gentillesse | kabaitan | lòng tốt | 善意 | 친절 | доброта | لطف
POUR GENEROUSLY | sirva à vontade | sirve con generosidad | à verser sans compter | magbuhos nang sagana | rót thật đầy | 尽情倒满 | 넉넉히 따르세요 | наливай щедро | اسكب بسخاء
GOOD | comida | buena | bonne | masarap na | đồ ăn | 好 | 좋은 | хорошая | طعام
FOOD | boa | comida | bouffe | pagkain | ngon | 食物 | 음식 | еда | جيد
good mood | bom humor | buen humor | bonne humeur | magandang mood | tâm trạng vui | 好心情 | 좋은 기분 | хорошее настроение | مزاج جيد
FRESH EGGS · WARM BREAD | ovos frescos · pão quentinho | huevos frescos · pan calentito | œufs frais · pain chaud | sariwang itlog · mainit na tinapay | trứng tươi · bánh mì nóng | 新鲜鸡蛋 · 热面包 | 신선한 달걀 · 따뜻한 빵 | свежие яйца · тёплый хлеб | بيض طازج · خبز دافئ
FARMHOUSE | cozinha da | cocina de | cuisine de | kusina sa | căn bếp | 农舍 | 농가 | деревенская | مطبخ
MILK | leite | leche | lait | gatas | sữa | 牛奶 | 우유 | молоко | حليب
MADE WITH | feito com | hecho con | fait avec | ginawa nang may | làm bằng | 用爱 | 사랑으로 | сделано с | صُنع
love | amor | amor | amour | pagmamahal | tình yêu | 制作 | 만들었어요 | любовью | بحب
TACO | terça | martes | mardi | taco | thứ ba | 塔可 | 타코 | тако- | ثلاثاء
TUESDAY | de taco | de tacos | tacos | tuesday | taco | 星期二 | 화요일 | вторник | التاكو
best thing since | a melhor coisa desde | lo mejor desde | le meilleur depuis | pinakamagandang bagay mula nang | điều tuyệt nhất từ khi có | 自切片面包以来 | 식빵 이후 | лучшее со времён | أفضل شيء منذ
SLICED | o pão | el pan | le pain | hiwang | bánh mì | 最棒的 | 최고의 | нарезанного | الخبز
BREAD | fatiado | de molde | tranché | tinapay | cắt lát | 发明 | 발명 | хлеба | المقطّع
you're my | você é minha | eres mi | tu es ma | ikaw ang aking | anh là | 你是我的 | 넌 나의 | ты моя | أنت
BUTTER | cara | media | moitié | kabiyak | nửa | 另一 | 반쪽 | вторая | نصفي
half | metade | naranja | beurrée | ng puso | kia | 半 | 이야 | половинка | الآخر
PIZZA | pizza | la pizza | la pizza | pizza | pizza | 披萨 | 피자는 | пицца — | البيتزا
is my love language | é minha linguagem do amor | es mi lenguaje del amor | est mon langage d'amour | ang aking love language | là ngôn ngữ yêu thương của tôi | 是我的爱之语 | 나의 사랑의 언어 | мой язык любви | لغة حبي
DONUT | não se | no te | ne t' | huwag kang | đừng | 别 | 걱정 | не | لا
worry | preocupe | preocupes | inquiète pas | mag-alala | lo lắng | 担心 | 마 | волнуйся | تقلق
CAKE | bolo | pastel | gâteau | cake | bánh | 蛋糕 | 케이크 | торт | كعكة
eat, drink | coma, beba | come, bebe | mange, bois | kain, inom | ăn, uống | 吃喝 | 먹고 마시고 | ешь, пей | كُل واشرب
& BE COZY | & fique à vontade | & ponte cómodo | & sois bien | & maginhawa | & thật ấm cúng | & 舒舒服服 | & 포근하게 | & грейся | واستمتع بالدفء
GATHER | reúnam-se | reúnanse | rassemblez-vous | magtipon | quây quần | 围坐 | 모두 모여 | соберёмся | تجمّعوا
AROUND | em volta | alrededor | autour | sa paligid | quanh | 在 | 둘러앉아요 | вокруг | حول
the table | da mesa | de la mesa | de la table | ng mesa | bàn ăn | 餐桌旁 | 식탁에 | стола | المائدة
""")
TITLE.update({"kitchen-closed": ["KITCHEN", "CLOSED"], "rise-and-shine": ["rise &", "SHINE"], "home-cooking": ["HOME COOKING"],
              "dinner-is-served": ["DINNER", "is served"], "made-with-love": ["MADE WITH", "love"], "gather": ["GATHER", "AROUND", "the table"],
              "pizza-love-language": ["PIZZA", "is my love language"], "taco-tuesday": ["TACO", "TUESDAY"]})


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
kitchen-closed | Cozinha fechada: esta mulher já deu | Cocina cerrada: esta chica ya se cansó | Cuisine fermée, la cheffe a rendu son tablier | Sarado ang kusina, pagod na ako | Bếp đóng cửa, chị đây mệt rồi | 厨房关门，本姑娘不干了 | 주방 마감, 오늘은 끝 | Кухня закрыта, хозяйка устала | المطبخ مغلق، لقد تعبت
but-first-coffee | Mas antes, café | Pero primero, café | Mais d'abord, un café | Pero kape muna | Nhưng trước tiên, cà phê | 先来杯咖啡 | 일단 커피부터 | Но сначала кофе | لكن القهوة أولًا
brunch-squad | Turma do brunch | Equipo de brunch | La team brunch | Brunch squad | Hội brunch | 早午餐小队 | 브런치 크루 | Бранч-команда | فريق البرانش
heart-of-the-home | A cozinha é o coração da casa | La cocina es el corazón del hogar | La cuisine est le cœur de la maison | Ang kusina ang puso ng tahanan | Bếp là trái tim của ngôi nhà | 厨房是家的心脏 | 부엌은 집의 심장 | Кухня — сердце дома | المطبخ قلب البيت
sorry-for-what-i-said-when-i-was-hungry | Desculpa o que eu disse quando estava com fome | Perdón por lo que dije cuando tenía hambre | Désolé pour ce que j'ai dit quand j'avais faim | Pasensya sa nasabi ko noong gutom ako | Xin lỗi vì những gì tôi nói lúc đói | 抱歉我饿的时候说了那些话 | 배고플 때 한 말은 미안해 | Прости за то, что я сказал голодным | آسف على ما قلته وأنا جائع
coffee-and-kindness | Café e gentileza | Café y amabilidad | Café et gentillesse | Kape at kabaitan | Cà phê và lòng tốt | 咖啡与善意 | 커피와 친절 | Кофе и доброта | القهوة واللطف
good-food-good-mood | Comida boa, bom humor | Buena comida, buen humor | Bonne cuisine, bonne humeur | Masarap na pagkain, masayang loob | Đồ ăn ngon, tâm trạng vui | 好食物，好心情 | 좋은 음식, 좋은 기분 | Вкусная еда — хорошее настроение | طعام طيب، مزاج طيب
farmhouse-kitchen | Cozinha da fazenda | Cocina de campo | Cuisine de ferme | Kusina sa bukid | Bếp nông trại | 农舍厨房 | 농가 주방 | Деревенская кухня | مطبخ المزرعة
best-thing-since-sliced-bread | A melhor coisa desde o pão fatiado | Lo mejor desde el pan de molde | La meilleure invention depuis le pain tranché | Pinakamagandang bagay mula nang hiniwang tinapay | Điều tuyệt nhất từ khi có bánh mì cắt lát | 自切片面包以来最棒的东西 | 식빵 이후 최고의 발명 | Лучшее со времён нарезного хлеба | أفضل شيء منذ الخبز المقطّع
youre-my-butter-half | Você é minha cara-metade | Eres mi media naranja | Tu es ma moitié | Ikaw ang aking kalahati | Em là một nửa của anh | 你是我的另一半 | 너는 나의 반쪽 | Ты моя половинка | أنت نصفي الآخر
eat-drink-and-be-cozy | Coma, beba e fique à vontade | Come, bebe y ponte cómodo | Mange, bois et sois bien | Kumain, uminom at magpaginhawa | Ăn, uống và thật ấm áp | 吃吧，喝吧，舒舒服服 | 먹고 마시고 편히 쉬어요 | Ешь, пей и отдыхай | كُل واشرب واستمتع بالدفء
home-sweet-home | Lar, doce lar | Hogar, dulce hogar | Foyer, doux foyer | Tahanan, matamis na tahanan | Tổ ấm thân yêu | 甜蜜的家 | 즐거운 나의 집 | Дом, милый дом | بيتي الحبيب
""")
