"""Bee Kind. The puns on "bee" don't survive translation, so each line says what the English means."""
from design_i18n import make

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
