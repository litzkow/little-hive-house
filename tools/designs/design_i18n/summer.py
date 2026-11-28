"""Summer."""
from design_i18n import make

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
