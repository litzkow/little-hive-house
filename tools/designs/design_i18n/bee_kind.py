"""Bee Kind. The puns on "bee" don't survive translation, so each line says what the English means."""
from design_i18n import make, more

T = make([
    # english,                pt,                       es,                         fr,                          fil,                         vi,                     zh,        ko,          ru,                       ar
    ("bee kind", "seja gentil", "sé amable", "sois gentil", "maging mabait", "hãy tử tế", "善良一点", "다정하게", "будь добрым", "كن لطيفًا"),
    ("QUEEN BEE", "abelha rainha", "abeja reina", "reine des abeilles", "reynang bubuyog", "ong chúa", "蜂后", "여왕벌", "королева пчёл", "ملكة النحل"),
    ("OF THE HIVE", "da colmeia", "de la colmena", "de la ruche", "ng pukyutan", "của tổ ong", "一巢之主", "벌집의 주인", "всего улья", "سيدة الخلية"),
    ("bee happy", "seja feliz", "sé feliz", "sois heureux", "maging masaya", "hãy vui lên", "快乐一点", "행복하게", "будь счастлив", "كن سعيدًا"),
    ("hive sweet hive", "lar doce colmeia", "colmena dulce colmena", "ruche douce ruche", "tahanang matamis", "tổ ấm ngọt ngào", "甜蜜蜂巢", "달콤한 벌집", "милый улей", "خليتي الحلوة"),
    ("HOME IS WHERE THE HONEY IS", "o lar é onde está o mel", "el hogar es donde está la miel", "la maison est là où est le miel",
     "ang tahanan ay kung nasaan ang pulot", "nhà là nơi có mật ngọt", "有蜜的地方就是家", "꿀이 있는 곳이 집", "дом там, где мёд", "البيت حيث يكون العسل"),
    ("bee mine", "seja meu amor", "sé mi amor", "sois à moi", "maging akin ka", "làm người yêu nhé", "做我的蜜糖", "내 사랑이 되어줘", "будь моим", "كن لي"),
    ("busy bee", "abelha ocupada", "abeja ocupada", "abeille affairée", "masipag na bubuyog", "ong chăm chỉ", "忙碌的小蜜蜂", "바쁜 꿀벌", "трудолюбивая пчёлка", "نحلة نشيطة"),
    ("bee brave", "tenha coragem", "sé valiente", "sois courageux", "maging matapang", "hãy dũng cảm", "勇敢一点", "용감하게", "будь смелым", "كن شجاعًا"),
    ("HONEY", "mel", "miel", "miel", "pulot", "mật ong", "蜂蜜", "꿀", "мёд", "عسل"),
    ("sweet as honey", "doce como mel", "dulce como la miel", "doux comme le miel", "kasingtamis ng pulot", "ngọt như mật", "甜如蜜", "꿀처럼 달콤해", "сладкий как мёд", "حلو كالعسل"),
    ("HANDMADE WITH LOVE", "feito à mão com amor", "hecho a mano con amor", "fait main avec amour", "gawang-kamay nang may pagmamahal",
     "làm bằng tay với tình yêu", "用爱手工制作", "사랑을 담아 손으로", "сделано с любовью", "صُنع يدويًا بحب"),
    ("you're the", "você é", "eres", "tu es", "ikaw ang", "bạn là", "你是", "넌", "ты", "أنت"),
    ("BEE'S KNEES", "o máximo", "lo máximo", "au top", "pinakamagaling", "nhất", "最棒的", "최고야", "лучше всех", "الأفضل"),
])

TITLE = {"bee-kind-classic": ["bee kind"], "queen-bee-classic": ["QUEEN BEE"], "bee-happy-classic": ["bee happy"],
         "hive-sweet-hive-classic": ["hive sweet hive"], "bee-mine-classic": ["bee mine"], "busy-bee-classic": ["busy bee"],
         "bee-brave-classic": ["bee brave"], "sweet-as-honey-classic": ["sweet as honey"], "bees-knees-classic": ["you're the", "BEE'S KNEES"]}

# ---- the designs behind "See more"
more(T, """
bee | seja | sé | sois | maging | hãy | 要 | 늘 | будь | كن
KIND | gentil | amable | gentil | mabait | tử tế | 善良 | 다정하게 | добрым | لطيفًا
BRAVE | corajoso | valiente | courageux | matapang | dũng cảm | 勇敢 | 용감하게 | смелым | شجاعًا
YOU ARE MY | você é o meu | eres mi | tu es mon | ikaw ang aking | em là | 你是我的 | 넌 나의 | ты мой | أنت
sweet dreams | bons sonhos | dulces sueños | fais de beaux rêves | matamis na panaginip | ngủ ngon nhé | 好梦 | 좋은 꿈 꿔 | сладких снов | أحلام سعيدة
hello, | olá, | hola, | bonjour, | hello, | chào, | 你好， | 안녕, | привет, | مرحبًا
SUNSHINE | raio de sol | rayito de sol | rayon de soleil | sikat ng araw | ánh nắng | 阳光 | 햇살 | солнышко | يا شمس
bee in my | com a pulga | con la mosca | une idée | may ideya | ý tưởng | 心里 | 머릿속에 | муха | فكرة
BONNET | atrás da orelha | detrás de la oreja | fixe | na ayaw umalis | cứ lởn vởn | 有个念头 | 맴도는 생각 | в голове | لا تفارقني
mind your own | cuide da sua | ocúpate de tus | occupe-toi de tes | asikasuhin mo ang | lo việc | 管好 | 네 일이나 | не лезь | اهتم
BEESWAX | vida | asuntos | affaires | buhay mo | của mình đi | 你自己 | 신경 써 | не в своё дело | بشؤونك
WILDFLOWER | flores silvestres | flores silvestres | fleurs sauvages | ligaw na bulaklak | hoa dại | 野花 | 야생화 | полевые цветы | زهور برية
SMALL BATCH · NO. 27 | pequeno lote · nº 27 | lote pequeño · nº 27 | petit lot · nº 27 | maliit na batch · blg. 27 | mẻ nhỏ · số 27 | 小批量 · 第27号 | 소량 생산 · 27호 | малая партия · № 27 | دفعة صغيرة · رقم 27
PURE · RAW · GOLDEN | puro · cru · dourado | puro · crudo · dorado | pur · cru · doré | dalisay · hilaw · ginintuan | nguyên chất · thô · vàng óng | 纯正 · 天然 · 金黄 | 순수 · 생꿀 · 황금빛 | чистый · сырой · золотой | نقي · خام · ذهبي
oh, honey | ai, meu bem | ay, cariño | oh, mon chou | naku, mahal | ôi, cưng ơi | 哦，亲爱的 | 오, 자기야 | ох, милая | آه يا عسل
SWEET SUMMER DAYS | doces dias de verão | dulces días de verano | doux jours d'été | matatamis na araw ng tag-init | những ngày hè ngọt ngào | 甜蜜的夏日 | 달콤한 여름날 | сладкие летние дни | أيام صيف حلوة
let it bee | deixa estar | déjalo ser | laisse faire | hayaan mo na | cứ để vậy | 顺其自然 | 그냥 둬 | пусть будет | دعها تكون
SLOW DOWN · BREATHE | devagar · respire | despacio · respira | ralentis · respire | dahan-dahan · huminga | chậm lại · hít thở | 慢下来 · 深呼吸 | 천천히 · 숨 쉬어 | не спеши · дыши | تمهّل · تنفّس
no place like | nada como | no hay como | rien ne vaut | walang tatalo sa | không đâu bằng | 金窝银窝 | 내 벌집 같은 | нет места | لا مكان
COMB | a nossa colmeia | nuestra colmena | notre ruche | aming pukyutan | tổ ong nhà mình | 不如蜂巢 | 곳은 없어 | лучше улья | مثل الخلية
SUNNY DAYS · SWEET FLOWERS | dias de sol · flores doces | días de sol · flores dulces | jours de soleil · fleurs douces | maaraw na araw · matatamis na bulaklak | ngày nắng · hoa ngọt | 晴天 · 甜花 | 맑은 날 · 달콤한 꽃 | солнечные дни · сладкие цветы | أيام مشمسة · زهور حلوة
sweet as | doce como | dulce como | doux comme | kasingtamis ng | ngọt như | 甜如 | 달콤하기가 | сладкий как | حلو مثل
life is | a vida é | la vida es | la vie est | ang buhay ay | cuộc sống thật | 生活 | 인생은 | жизнь | الحياة
SWEET | doce | dulce | douce | matamis | ngọt ngào | 真甜 | 달콤해 | сладка | حلوة
mama bee | mamãe abelha | mamá abeja | maman abeille | inang bubuyog | ong mẹ | 蜂妈妈 | 엄마 벌 | мама-пчела | ماما النحلة
HEART OF THE HIVE | o coração da colmeia | el corazón de la colmena | le cœur de la ruche | puso ng pukyutan | trái tim của tổ ong | 蜂巢的心 | 벌집의 심장 | сердце улья | قلب الخلية
honey, | amor, | cariño, | chéri, | mahal, | anh ơi, | 亲爱的， | 여보, | милый, | حبيبي،
I'M HOME | cheguei | ya llegué | je suis rentré | nandito na ako | em về rồi | 我回来了 | 나 왔어 | я дома | وصلت البيت
FROM SUNUP TO SUNDOWN | do nascer ao pôr do sol | de sol a sol | du lever au coucher du soleil | mula bukang-liwayway hanggang takipsilim | từ sáng đến tối | 从日出到日落 | 해 뜰 때부터 해 질 때까지 | от рассвета до заката | من الشروق إلى الغروب
what's the | qual é a | ¿qué hay de | quoi de | anong | có gì | 有什么 | 무슨 | что | ما
BUZZ? | novidade? | nuevo? | neuf ? | balita? | mới? | 新鲜事？ | 일이야? | нового? | الأخبار؟
best | melhores | mejores | meilleures | matalik na | bạn | 最好的 | 단짝 | лучшие | أفضل
BUDS | amigas | amigas | copines | magkaibigan | thân nhất | 朋友 | 친구 | подружки | صديقات
bee-lieve | acredite | cree | crois | maniwala | hãy tin | 相信 | 믿어 | верь | آمن
IN YOURSELF | em você | en ti | en toi | sa sarili | vào chính mình | 你自己 | 너 자신을 | в себя | بنفسك
pure honey | mel puro | miel pura | miel pur | dalisay na pulot | mật ong nguyên chất | 纯蜂蜜 | 순수한 꿀 | чистый мёд | عسل نقي
HONEY POT | pote de mel | tarro de miel | pot de miel | garapon ng pulot | hũ mật ong | 蜜罐 | 꿀단지 | горшочек мёда | جرة العسل
RAW · LOCAL · SWEET | cru · local · doce | crudo · local · dulce | cru · local · doux | hilaw · lokal · matamis | thô · địa phương · ngọt | 天然 · 本地 · 甜蜜 | 생꿀 · 로컬 · 달콤 | сырой · местный · сладкий | خام · محلي · حلو
bee yourself | seja você | sé tú mismo | sois toi-même | maging ikaw | là chính mình | 做自己 | 너답게 | будь собой | كن نفسك
you are | você é | eres | tu es | ikaw ay | bạn thật | 你真 | 넌 | ты | أنت
bee-utiful | lindo | bello | beau | maganda | xinh đẹp | 美 | 아름다워 | прекрасна | جميل
SAVE THE | salve as | salva a las | sauvez les | iligtas ang | hãy cứu | 拯救 | 꿀벌을 | спасите | أنقذوا
BEES | abelhas | abejas | abeilles | mga bubuyog | loài ong | 蜜蜂 | 지켜 주세요 | пчёл | النحل
""")
TITLE.update({"bee-kind": ["bee", "KIND"], "sweet-dreams": ["sweet dreams"], "hello-sunshine": ["hello,", "SUNSHINE"], "let-it-bee": ["let it bee"],
              "mama-bee": ["mama bee"], "honey-im-home": ["honey,", "I'M HOME"], "bee-yourself": ["bee yourself"], "save-the-bees": ["SAVE THE", "BEES"],
              "mind-your-own-beeswax": ["mind your own", "BEESWAX"], "life-is-sweet": ["life is", "SWEET"], "bee-brave": ["bee", "BRAVE"]})


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
you-are-my-honey | Você é o meu mel | Eres mi miel | Tu es mon miel | Ikaw ang aking pulot | Em là mật ngọt của anh | 你是我的甜心 | 넌 나의 꿀 | Ты моя сладость | أنت عسلي
wildflower-honey | Mel de flores silvestres | Miel de flores silvestres | Miel de fleurs sauvages | Pulot ng ligaw na bulaklak | Mật ong hoa dại | 野花蜂蜜 | 야생화 꿀 | Мёд с полевых цветов | عسل الزهور البرية
whats-the-buzz | Qual é a novidade? | ¿Qué hay de nuevo? | Quoi de neuf ? | Anong balita? | Có gì mới không? | 有什么新鲜事？ | 무슨 소식 있어? | Что новенького? | ما الأخبار؟
bee-lieve-in-yourself | Acredite em você | Cree en ti | Crois en toi | Maniwala ka sa sarili mo | Hãy tin vào bản thân | 相信自己 | 너 자신을 믿어 | Верь в себя | آمن بنفسك
""")
