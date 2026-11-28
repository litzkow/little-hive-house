"""Kitchen Words."""
from design_i18n import make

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
D = {"life-happens-coffee-helps": make([("COFFEE", "café", "café", "le café", "kape", "cà phê", "咖啡", "커피가", "кофе", "القهوة")])}
TITLE = {"but-first-coffee-classic": ["but first,", "COFFEE"], "bless-this-mess-classic": ["bless", "THIS", "MESS"],
         "home-sweet-home-classic": ["HOME", "sweet", "HOME@2"], "stay-cozy-classic": ["STAY", "cozy"], "kiss-the-cook": ["KISS", "the cook"],
         "lettuce-eat": ["LETTUCE", "eat"], "life-happens-coffee-helps": ["life happens,", "COFFEE", "helps"], "wine-oclock": ["wine", "O'CLOCK"],
         "eat-well-laugh-often-love-much": ["EAT WELL", "laugh often", "LOVE MUCH"]}
