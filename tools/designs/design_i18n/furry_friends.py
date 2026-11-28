"""Furry Friends."""
from design_i18n import make

T = make([
    ("DOG MOM", "mãe de cachorro", "mamá perruna", "maman de chien", "nanay ng aso", "mẹ của cún", "狗妈妈", "댕댕이 엄마", "собачья мама", "أم الكلب"),
    ("EST. WITH LOVE", "com amor desde sempre", "con amor desde siempre", "avec amour depuis toujours", "may pagmamahal", "từ tình yêu", "用爱守护",
     "사랑으로", "с любовью", "بكل حب"),
    ("CAT MOM", "mãe de gato", "mamá gatuna", "maman de chat", "nanay ng pusa", "mẹ của mèo", "猫妈妈", "냥이 엄마", "кошачья мама", "أم القطة"),
    ("crazy", "louca dos", "loca de los", "folle des", "baliw sa", "cuồng", "疯狂", "고양이", "безумная", "مجنونة"),
    ("CAT LADY", "gatos", "gatos", "chats", "pusa", "mèo", "猫奴", "덕후", "кошатница", "بالقطط"),
    ("who rescued", "quem resgatou", "¿quién rescató", "qui a sauvé", "sino ang sumagip", "ai cứu", "是谁拯救了", "누가 누구를", "кто кого", "مَن أنقذ"),
    ("WHO?", "quem?", "a quién?", "qui ?", "kanino?", "ai?", "谁？", "구한 걸까?", "спас?", "مَن؟"),
    ("ADOPT", "adote", "adopta", "adoptez", "ampunin", "nhận nuôi", "领养", "입양하세요", "приюти", "تبنَّ"),
    ("don't shop", "não compre", "no compres", "n'achetez pas", "huwag bumili", "đừng mua", "不要购买", "사지 말고", "не покупай", "لا تشترِ"),
    ("home is where", "o lar é onde", "el hogar es donde", "la maison, c'est", "ang tahanan ay", "nhà là nơi", "有狗的地方", "강아지가 있는 곳이", "дом там,", "البيت حيث"),
    ("THE DOG IS", "está o cão", "está el perro", "là où est le chien", "kung nasaan ang aso", "có cún", "就是家", "집이야", "где собака", "يكون الكلب"),
    ("if i fits,", "se eu caibo,", "si quepo,", "si je rentre,", "kung kasya ako,", "vừa chỗ là", "只要装得下", "들어가면", "если влезаю,", "إن وسعني"),
    ("I SITS", "eu sento", "me siento", "je m'assois", "uupo ako", "ngồi liền", "我就坐", "앉는다", "то сижу", "جلستُ"),
    ("life is", "a vida é", "la vida es", "la vie est", "ang buhay ay", "đời", "狗生", "견생", "жизнь", "الحياة"),
    ("RUFF", "dura", "dura", "dure", "mahirap", "khổ quá", "好难", "힘들다", "собачья", "صعبة"),
    ("sigh...", "ai, ai...", "ay...", "soupir...", "hay...", "haizz...", "唉……", "휴...", "эх...", "آه..."),
    ("PROFESSIONAL", "profissional", "profesional", "professionnel", "propesyonal na", "chuyên gia", "专业", "프로", "профессиональный", "محترف"),
    ("bird watcher", "observador de pássaros", "observador de aves", "observateur d'oiseaux", "tagamasid ng ibon", "ngắm chim", "观鸟员", "새 구경꾼",
     "наблюдатель за птицами", "مراقبة الطيور"),
])
TITLE = {"dog-mom-classic": ["DOG MOM"], "cat-mom-classic": ["CAT MOM"], "crazy-cat-lady-classic": ["crazy", "CAT LADY"],
         "who-rescued-who-classic": ["who rescued", "WHO?"], "adopt-dont-shop-classic": ["ADOPT", "don't shop"],
         "home-is-where-the-dog-is": ["home is where", "THE DOG IS"], "if-i-fits-i-sits": ["if i fits,", "I SITS"],
         "life-is-ruff": ["life is", "RUFF"], "bird-watcher": ["PROFESSIONAL", "bird watcher"]}
