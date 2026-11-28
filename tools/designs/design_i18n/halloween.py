"""Halloween."""
from design_i18n import make

T = make([
    ("WITCH", "bruxa", "bruja", "sorcière", "mangkukulam", "phù thủy", "女巫", "마녀", "ведьма,", "ساحرة"),
    ("please", "faz favor", "por favor", "s'il te plaît", "pakiusap", "làm ơn", "拜托", "제발", "умоляю", "من فضلك"),
    ("STAY", "seja", "sigue", "reste", "manatiling", "cứ", "保持", "계속", "оставайся", "ابقَ"),
    ("spooky", "assombroso", "espeluznante", "effrayant", "nakakatakot", "rùng rợn nhé", "诡异", "으스스하게", "жутким", "مخيفًا"),
    ("Happy", "Feliz", "Feliz", "Joyeux", "Maligayang", "Chúc mừng", "万圣节", "해피", "Счастливого", "هالوين"),
    ("HALLOWEEN", "halloween", "halloween", "halloween", "halloween", "halloween", "快乐", "핼러윈", "хэллоуина", "سعيد"),
    ("whooo's", "quem", "¿quién", "qui", "sinong", "ai", "谁", "누구", "кто", "مَن"),
    ("THERE?", "tá aí?", "anda ahí?", "est là ?", "nandiyan?", "đó?", "在那儿？", "있어요?", "там?", "هناك؟"),
    ("too cute", "fofo demais", "muy tierno", "trop mignon", "sobrang cute", "dễ thương quá", "太可爱了", "너무 귀여워서", "слишком милый,", "لطيف جدًا"),
    ("TO SPOOK", "pra assustar", "para asustar", "pour faire peur", "para manakot", "sao dọa ai", "吓不到人", "무섭지 않아", "чтобы пугать", "ليُخيف"),
    ("WRAP IT UP", "embrulha aí", "envuélvelo", "emballez-le", "ibalot mo", "gói lại nào", "裹起来", "꽁꽁 싸매", "заворачивай", "لُفّها"),
    ("MUMMY'S LITTLE MONSTER", "o monstrinho da mamãe", "el monstruito de mamá", "le petit monstre de maman", "munting halimaw ni mama",
     "quái vật nhỏ của mẹ", "妈妈的小怪兽", "엄마의 꼬마 괴물", "мамин маленький монстр", "وحش ماما الصغير"),
])
TITLE = {"witch-please-classic": ["WITCH", "please"], "stay-spooky-classic": ["STAY", "spooky"], "happy-halloween": ["Happy", "HALLOWEEN"],
         "whooos-there": ["whooo's", "THERE?"], "too-cute-to-spook": ["too cute", "TO SPOOK"], "wrap-it-up": ["MUMMY'S LITTLE MONSTER"]}
