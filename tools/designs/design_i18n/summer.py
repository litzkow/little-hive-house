"""Summer."""
from design_i18n import make, more, rows

T = make([
    ("salty air", "ar salgado", "aire salado", "air salé", "maalat na hangin", "gió mặn", "咸咸的风", "짠 바람", "солёный ветер", "هواء مالح"),
    ("SANDY HAIR", "cabelo de areia", "pelo con arena", "cheveux ensablés", "buhok na may buhangin", "tóc đầy cát", "沙沙的发", "모래 머리", "песок в волосах", "شعر رملي"),
    ("life's a", "a vida é uma", "la vida es una", "la vie est une", "ang buhay ay", "cuộc đời là", "人生就是", "인생은", "жизнь —", "الحياة"),
    ("BEACH", "praia", "playa", "plage", "dalampasigan", "biển xanh", "海滩", "해변", "пляж", "شاطئ"),
    ("VITAMIN", "vitamina", "vitamina", "vitamine", "bitamina", "vitamin", "维生素", "비타민", "витамин", "فيتامين"),
    ("SEA", "mar", "mar", "mer", "dagat", "biển", "海", "바다", "море", "البحر"),
    ("beach,", "praia,", "playa,", "la plage,", "dagat,", "biển,", "海滩，", "바다,", "пляж,", "الشاطئ"),
    ("PLEASE", "por favor", "por favor", "s'il vous plaît", "pakiusap", "làm ơn", "拜托了", "제발", "пожалуйста", "من فضلك"),
    ("seayou", "te vejo", "nos vemos", "à", "kita tayo", "hẹn gặp", "海边", "곧", "до", "أراك"),
    ("SOON", "em breve", "pronto", "bientôt", "muli", "sớm nhé", "再见", "만나요", "встречи", "قريبًا"),
    ("lake", "vida no", "vida en el", "la vie au", "buhay sa", "cuộc sống", "湖畔", "호숫가", "жизнь", "حياة"),
    ("LIFE", "lago", "lago", "lac", "lawa", "bên hồ", "生活", "라이프", "на озере", "البحيرة"),
    ("pinchme", "me belisca", "pellízcame", "pince-moi", "kurutin mo ako", "véo tôi đi", "掐我一下", "꼬집어 줘", "ущипни меня", "اقرصني"),
    ("I'M ON VACATION", "estou de férias", "estoy de vacaciones", "je suis en vacances", "naka-bakasyon ako", "tôi đang nghỉ mát", "我在度假",
     "나 휴가 중이야", "я в отпуске", "أنا في إجازة"),
])
D = {"beach-days": make([
    ("beach", "dias de", "días de", "jours de", "mga araw sa", "ngày", "海滩", "해변의", "пляжные", "أيام"),
    ("DAYS", "praia", "playa", "plage", "dalampasigan", "biển", "时光", "날들", "дни", "الشاطئ"),
])}
TITLE = {"salty-air-sandy-hair-classic": ["salty air", "SANDY HAIR"], "lifes-a-beach-classic": ["life's a", "BEACH"],
         "vitamin-sea-classic": ["VITAMIN", "SEA"], "vitamin-sea": ["VITAMIN", "SEA"], "beach-please": ["beach,", "PLEASE"],
         "sea-you-soon": ["seayou", "SOON"], "beach-days": ["beach", "DAYS"], "lake-life": ["lake", "LIFE"],
         "pinch-me-im-on-vacation": ["pinchme", "I'M ON VACATION"]}

# ---- the designs behind "See more"
more(T, """
oneina | você é | eres | tu es | isa ka sa | bạn là | 独一 | 세상에 | один | واحد
MELON | único | único | unique | milyon | có một | 无二 | 하나뿐인 | на миллион | في المليون
endless | eterno | eterno | éternel | walang katapusang | mùa hè | 无尽的 | 끝없는 | бесконечное | صيف
SUMMER | verão | verano | été | tag-init | bất tận | 夏天 | 여름 | лето | لا ينتهي
float | deixa | flota | flotte | lutang | cứ | 漂 | 둥둥 | плыви | اطفُ
ON | rolar | y ya | tranquille | lang | trôi | 起来 | 떠다녀 | дальше | بهدوء
surf's | hora do | a | les vagues | surf | sóng | 冲浪 | 서핑 | волна | هيا
UP | surf | surfear | sont là | na! | đến rồi | 啦 | 타자 | пошла | نركب الموج
golden | hora | hora | heure | gintong | giờ | 黄金 | 골든 | золотой | الساعة
HOUR | dourada | dorada | dorée | oras | vàng | 时刻 | 아워 | час | الذهبية
fresh | limonada | limonada | citronnade | sariwang | nước chanh | 新鲜 | 갓 짜낸 | свежий | ليموناضة
LEMONADE | fresquinha | fresca | fraîche | lemonada | tươi | 柠檬水 | 레모네이드 | лимонад | طازجة
stay | fique | mantente | reste | manatiling | luôn | 保持 | 늘 | оставайся | ابقَ
COOL | fresquinho | fresco | cool | presko | mát mẻ | 凉爽 | 시원하게 | на чилле | منتعشًا
SUNNY | ensolarado | soleado | solaire | masigla | rạng rỡ | 阳光 | 밝게 | солнечным | مشرقًا
happy | campista | campista | campeur | masayang | dân cắm trại | 快乐 | 행복한 | счастливый | مخيّم
CAMPER | feliz | feliz | heureux | camper | vui vẻ | 露营者 | 캠퍼 | турист | سعيد
whale | olá | hola | coucou | hello | chào | 嗨 | 안녕 | привет | مرحبًا
HELLOTHERE | você aí | ¿qué tal? | toi | diyan | bạn nhé | 你好呀 | 반가워 | тебе | يا هذا
coastal | vida | vida | vie | buhay | sống | 海岸 | 바닷가 | жизнь | حياة
LIVING | no litoral | costera | au bord de l'eau | sa baybayin | ven biển | 生活 | 라이프 | у моря | الساحل
sipsip | um gole, | sorbo, sorbo, | une gorgée, | sip sip, | nhấp một ngụm | 干一口 | 홀짝홀짝 | глоток-глоток | رشفة رشفة
HOORAY! | viva! | ¡hurra! | hourra ! | hooray! | hoan hô! | 万岁！ | 만세! | ура! | هييه!
dogdays | dias quentes | días de perros | la canicule | maiinit na araw | những ngày nóng | 三伏 | 무더운 | собачья жара | أيام القيظ
OF SUMMER | de verão | de verano | de l'été | ng tag-init | mùa hè | 夏日 | 여름날 | лета | في الصيف
gowiththe | deixa | déjate | suis le | sumabay sa | thuận theo | 顺其 | 흐름에 | плыви по | اترك نفسك
FLOW | fluir | llevar | courant | agos | dòng chảy | 自然 | 맡겨 | течению | للتيار
icecream | festa do | fiesta del | goûter | salu-salo sa | tiệc | 冰淇淋 | 아이스크림 | вечеринка | حفلة
SOCIAL | sorvete | helado | glacé | ice cream | kem | 派对 | 파티 | с мороженым | الآيس كريم
goodvibes | só | solo | que des | good vibes | chỉ có | 只要 | 좋은 기운 | только | طاقة إيجابية
ONLY | boas vibes | buena vibra | ondes positives | lang | năng lượng tích cực | 好心情 | 만 | позитив | فقط
life'sa | a vida é uma | la vida es una | la vie est une | ang buhay ay | cuộc đời là | 人生就是 | 인생은 | жизнь — | الحياة
shell | claro | ¡claro | carrément | oo | chuẩn | 当然 | 당근 | ещё бы | طبعًا
YEAH! | que sim! | que sí! | oui ! | naman! | luôn! | 好啊！ | 이지! | да! | نعم!
SUNSHINE | alma | alma | âme | maaraw na | tâm hồn | 阳光 | 햇살 같은 | солнечное | مزاج
stateofmind | ensolarada | soleada | ensoleillée | pag-iisip | đầy nắng | 心态 | 마음가짐 | настроение | مشمس
FLORIDA · GEORGIA · EVERYWHERE | flórida · geórgia · em todo lugar | florida · georgia · en todas partes | floride · géorgie · partout | florida · georgia · saanman | florida · georgia · mọi nơi | 佛罗里达 · 佐治亚 · 处处 | 플로리다 · 조지아 · 어디서나 | флорида · джорджия · везде | فلوريدا · جورجيا · في كل مكان
chill | relaxa | relájate | on se | chill | thư giãn | 冷静 | 진정해 | расслабься | اهدأ
OUT | aí | ya | détend | lang | đi | 一下 | 좀 | немного | قليلًا
saltyair | ar salgado | aire salado | air salé | maalat na hangin | gió mặn | 咸咸的风 | 짠 바람 | солёный ветер | هواء مالح
SANDYHAIR | cabelo de areia | pelo con arena | cheveux ensablés | buhok na may buhangin | tóc đầy cát | 沙沙的发 | 모래 머리 | песок в волосах | شعر رملي
sandytoes | pés na areia | pies con arena | orteils ensablés | paang may buhangin | chân đầy cát | 脚趾沾沙 | 모래 묻은 발 | песок на пальцах | أصابع رملية
SUN-KISSEDNOSE | nariz beijado pelo sol | nariz besada por el sol | nez doré au soleil | ilong na hinalikan ng araw | mũi ửng nắng | 鼻尖吻阳光 | 햇볕에 그을린 코 | загорелый нос | أنف قبّلته الشمس
""")
TITLE.update({"one-in-a-melon": ["oneina", "MELON"], "endless-summer": ["endless", "SUMMER"], "golden-hour": ["golden", "HOUR"],
              "summer-nights": ["summer", "NIGHTS"], "happy-camper": ["happy", "CAMPER"], "stay-cool": ["stay", "COOL"], "stay-sunny": ["stay", "SUNNY"],
              "go-with-the-flow": ["gowiththe", "FLOW"], "good-vibes-only": ["goodvibes", "ONLY"], "lifes-a-beach": ["life'sa", "BEACH"],
              "salty-air-sandy-hair": ["saltyair", "SANDYHAIR"], "sandy-toes-sun-kissed-nose": ["sandytoes", "SUN-KISSEDNOSE"]})
D["summer-nights"] = make(rows("""
summer | noites | noches | nuits | gabi ng | đêm | 夏日 | 여름 | летние | ليالي
NIGHTS | de verão | de verano | d'été | tag-init | mùa hè | 夜晚 | 밤 | ночи | الصيف
"""))


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
go-with-the-flow | Deixa fluir | Déjate llevar | Laisse-toi porter | Sabayan mo lang ang agos | Cứ thuận theo dòng chảy | 顺其自然 | 흐름에 맡겨 | Плыви по течению | دع الأمور تجري
sunshine-state-of-mind | Alma ensolarada | Alma soleada | Âme ensoleillée | Isip na maaraw | Tâm hồn đầy nắng | 阳光心态 | 햇살 같은 마음 | Солнечное настроение | روح مشمسة
""")
