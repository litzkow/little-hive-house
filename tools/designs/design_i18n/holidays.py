"""Holidays & Dates."""
from design_i18n import make

T = make([
    ("happy", "feliz", "feliz", "bonne", "manigong", "chúc mừng", "新年", "새해", "с", "سنة"),
    ("NEW YEAR", "ano novo", "año nuevo", "année", "bagong taon", "năm mới", "快乐", "복 많이 받으세요", "новым годом", "سعيدة"),
    ("cheers", "saúde", "salud", "santé", "tagay", "cạn ly", "干杯", "건배", "за", "في صحتكم"),
    ("TO THE NEW YEAR", "ao ano novo", "por el año nuevo", "à la nouvelle année", "sa bagong taon", "mừng năm mới", "敬新的一年", "새해를 위하여",
     "новый год!", "بالعام الجديد"),
    ("xo, me", "bjs, eu", "besos, yo", "bisous, moi", "xo, ako", "thương, tớ", "爱你的我", "xo, 나", "целую, я", "مع حبي"),
    ("be my", "seja o meu", "sé mi", "sois mon", "maging", "làm", "做我的", "내", "будь моим", "كن"),
    ("VALENTINE", "amor", "amor", "valentin", "valentine ko", "người yêu tớ nhé", "情人", "발렌타인이 되어줘", "валентином", "حبيبي"),
    ("with love", "com amor", "con amor", "avec amour", "nang may pagmamahal", "với tình yêu", "满满的爱", "사랑을 담아", "с любовью", "مع الحب"),
    ("best", "melhor", "la mejor", "meilleure", "pinakamahusay na", "người mẹ", "最棒的", "최고의", "лучшая", "أفضل"),
    ("MOM EVER", "mãe do mundo", "mamá del mundo", "maman du monde", "nanay", "tuyệt nhất", "妈妈", "엄마", "мама на свете", "أم في العالم"),
    ("HAPPY MOTHER'S DAY", "feliz dia das mães", "feliz día de las madres", "bonne fête des mères", "maligayang araw ng mga ina",
     "chúc mừng ngày của mẹ", "母亲节快乐", "행복한 어머니의 날", "с днём матери", "عيد أم سعيد"),
    ("reel cool", "o melhor", "el mejor", "le meilleur", "pinakaastig na", "ông bố", "超酷的", "최고 멋진", "самый клёвый", "أروع"),
    ("DAD", "pai", "papá", "papa", "tatay", "tuyệt vời", "老爸", "아빠", "папа", "أب"),
    ("thank you", "obrigado", "gracias", "merci", "salamat", "cảm ơn", "谢谢", "감사합니다", "спасибо,", "شكرًا"),
    ("TEACHER", "professor", "profe", "prof", "guro", "thầy cô", "老师", "선생님", "учитель", "معلّمي"),
    ("just married", "recém-casados", "recién casados", "jeunes mariés", "bagong kasal", "mới cưới", "新婚", "결혼했어요", "молодожёны", "عروسان"),
    ("just", "recém", "recién", "jeunes", "bagong", "mới", "新", "우리", "только что", "تزوّجنا"),
    ("MARRIED", "casados", "casados", "mariés", "kasal", "cưới", "婚", "결혼했어요", "поженились", "للتو"),
])
D = {"happy-easter": make([
    ("HAPPY", "feliz", "felices", "joyeuses", "maligayang", "chúc mừng", "复活节", "해피", "светлой", "عيد فصح"),
    ("Easter", "Páscoa", "Pascuas", "Pâques", "Pasko ng Pagkabuhay", "Lễ Phục Sinh", "快乐", "부활절", "Пасхи", "سعيد"),
    ]),
    "happy-galentines": make([
    ("happy", "feliz", "feliz", "joyeuse", "maligayang", "chúc mừng", "姐妹", "행복한", "счастливого", "يوم"),
    ("GALENTINE'S", "dia das", "día de las", "fête des", "araw ng", "ngày của", "节", "갤런타인", "дня", "الصديقات"),
    ("DAY", "amigas", "amigas", "copines", "magkakaibigan", "hội chị em", "快乐", "데이", "подруг", "سعيد")])}
TITLE = {"happy-new-year": ["happy", "NEW YEAR"], "cheers": ["cheers", "TO THE NEW YEAR"], "be-my-valentine": ["be my", "VALENTINE"],
         "xoxo": ["with love"], "happy-galentines": ["happy", "GALENTINE'S", "DAY"], "happy-easter": ["HAPPY", "Easter"],
         "best-mom-ever": ["best", "MOM EVER"], "reel-cool-dad": ["reel cool", "DAD"], "thank-you-teacher": ["thank you", "TEACHER"],
         "just-married": ["just married"]}
