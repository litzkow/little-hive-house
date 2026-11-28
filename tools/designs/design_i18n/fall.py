"""Fall."""
from design_i18n import make

T = make([
    ("pumpkin spice", "abóbora e canela", "calabaza y canela", "potiron épicé", "pumpkin spice", "bí ngô quế", "南瓜香料", "호박 스파이스", "тыква с пряностями", "قرفة ويقطين"),
    ("& EVERYTHING", "& tudo de", "& todo lo", "& tout ce qui est", "& lahat ng", "& mọi điều", "& 一切", "& 모든 게", "& всё самое", "وكل ما هو"),
    ("NICE", "bom", "bueno", "bon", "masarap", "ngọt ngào", "美好", "좋아", "лучшее", "جميل"),
    ("falling", "caidinho", "enamorándome", "je craque", "nahuhulog", "phải lòng", "爱上", "너에게", "влюбляюсь", "أقع"),
    ("FOR YOU", "por você", "de ti", "pour toi", "sa iyo", "cậu mất rồi", "你了", "빠졌어", "в тебя", "في حبك"),
    ("hello", "olá", "hola", "bonjour", "hello", "chào", "你好", "안녕", "привет,", "مرحبًا"),
    ("FALL", "outono", "otoño", "automne", "taglagas", "mùa thu", "秋天", "가을", "осень", "الخريف"),
    ("SEPT · OCT · NOV", "set · out · nov", "sept · oct · nov", "sept · oct · nov", "set · okt · nob", "th9 · th10 · th11", "九月 · 十月 · 十一月",
     "9월 · 10월 · 11월", "сен · окт · ноя", "سبتمبر · أكتوبر · نوفمبر"),
    ("pumpkin", "plantação", "huerto", "champ", "taniman", "vườn", "南瓜", "호박", "тыквенная", "حقل"),
    ("PATCH", "de abóboras", "de calabazas", "de citrouilles", "ng kalabasa", "bí ngô", "田", "밭", "грядка", "اليقطين"),
    ("SWEATER", "clima de", "clima de", "temps", "panahon", "trời", "毛衣", "스웨터", "погода", "طقس"),
    ("weather", "suéter", "suéter", "à pull", "ng sweater", "mặc áo len", "天气", "날씨", "для свитера", "الكنزات"),
    ("happyfall,", "feliz outono,", "feliz otoño,", "bel automne", "maligayang taglagas,", "thu vui vẻ", "秋天快乐", "행복한 가을", "счастливой осени,", "خريف سعيد"),
    ("Y'ALL", "pessoal", "a todos", "à tous", "sa lahat", "nhé", "各位", "보내요", "всем", "للجميع"),
    ("LEAFME", "me deixa", "déjame", "laisse-moi", "hayaan mo", "để tôi", "别", "날 좀", "оставь меня", "اتركني"),
    ("alone", "em paz", "en paz", "tranquille", "ako", "yên", "烦我", "내버려 둬", "в покое", "وشأني"),
    ("takethe", "pegue o", "toma la", "prends la", "dumaan sa", "đi đường", "走一条", "경치 좋은", "выбери", "خذ"),
    ("SCENICROUTE", "caminho bonito", "ruta panorámica", "route panoramique", "magandang ruta", "ngắm cảnh", "风景路", "길로 가요", "живописный путь", "الطريق الجميل"),
    ("give thanks", "dê graças", "da gracias", "rendons grâce", "magpasalamat", "tạ ơn", "感恩", "감사해요", "благодарим", "اشكروا"),
    ("HAPPY THANKSGIVING", "feliz dia de ação de graças", "feliz día de acción de gracias", "joyeux thanksgiving", "maligayang thanksgiving",
     "lễ tạ ơn vui vẻ", "感恩节快乐", "행복한 추수감사절", "с днём благодарения", "عيد شكر سعيد"),
])
TITLE = {"pumpkin-spice-classic": ["pumpkin spice", "& EVERYTHING", "NICE"], "falling-for-you-classic": ["falling", "FOR YOU"],
         "hello-fall": ["hello", "FALL"], "pumpkin-patch": ["pumpkin", "PATCH"], "sweater-weather": ["SWEATER", "weather"],
         "happy-fall-yall": ["happyfall,", "Y'ALL"], "leaf-me-alone": ["LEAFME", "alone"], "scenic-route": ["takethe", "SCENICROUTE"],
         "give-thanks": ["give thanks"]}
