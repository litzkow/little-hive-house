"""Korea: the Korean stays; the English lines are in each language."""
from design_i18n import make

T = make([
    ("SARANGHAE · I LOVE YOU", "saranghae · eu te amo", "saranghae · te quiero", "saranghae · je t'aime", "saranghae · mahal kita", "saranghae · anh yêu em",
     "saranghae · 我爱你", "사랑해 · 사랑해요", "саранхэ · я тебя люблю", "سارانغهي · أحبك"),
    ("MIX IT LIKE YOU MEAN IT", "misture com vontade", "mézclalo con ganas", "mélange-le pour de vrai", "haluin mo nang todo", "trộn thật đều tay",
     "用力拌匀", "제대로 비벼 먹어", "перемешай как следует", "اخلطه بحماس"),
    ("HALMEONI · EAT MORE, YOU LOOK THIN!", "halmeoni · come mais, tá magrinho!", "halmeoni · ¡come más, estás flaco!", "halmeoni · mange, tu es trop maigre !",
     "halmeoni · kumain ka pa, ang payat mo!", "halmeoni · ăn thêm đi, gầy quá!", "外婆 · 多吃点，你太瘦了！", "할머니 · 더 먹어, 너무 말랐어!",
     "хальмони · ешь ещё, ты такой худой!", "هالموني · كُل أكثر، أنت نحيف!"),
    ("PICNIC DAY, PACKED WITH LOVE", "dia de piquenique, feito com amor", "día de picnic, hecho con amor", "jour de pique-nique, préparé avec amour",
     "araw ng piknik, puno ng pagmamahal", "ngày dã ngoại, gói trọn yêu thương", "野餐日，满满的爱", "소풍날, 사랑을 담아", "день пикника, с любовью",
     "يوم النزهة، محضّر بحب"),
    ("JEONG", "jeong", "jeong", "jeong", "jeong", "jeong", "情", "정", "чон", "جونغ"),
    ("THE LOVE YOU CAN'T QUITE TRANSLATE", "o amor que não dá para traduzir", "el amor que no se puede traducir", "l'amour qu'on ne peut pas traduire",
     "ang pag-ibig na hindi maisalin", "thứ tình cảm không thể dịch", "无法翻译的爱", "번역할 수 없는 사랑", "любовь, которую не перевести", "الحب الذي لا يُترجم"),
    ("THE TASTE OF AFTER SCHOOL", "o gosto da saída da escola", "el sabor de la salida del colegio", "le goût de la sortie d'école", "ang lasa ng uwian",
     "hương vị giờ tan học", "放学后的味道", "방과 후의 맛", "вкус после уроков", "طعم ما بعد المدرسة"),
    ("TIGER & MAGPIE", "tigre e pega", "tigre y urraca", "tigre et pie", "tigre at magpie", "hổ và chim ác là", "虎与喜鹊", "호랑이와 까치", "тигр и сорока", "النمر والعقعق"),
    ("WORN WITH JOY", "vestido com alegria", "vestido con alegría", "porté avec joie", "suot nang may galak", "mặc trong niềm vui", "穿上满满的喜悦", "기쁨으로 입는 옷",
     "носят с радостью", "يُلبس بفرح"),
    ("SEOUL · THE PALACE IN AUTUMN", "seul · o palácio no outono", "seúl · el palacio en otoño", "séoul · le palais en automne", "seoul · ang palasyo sa taglagas",
     "seoul · cung điện mùa thu", "首尔 · 秋日宫殿", "서울 · 가을의 궁궐", "сеул · дворец осенью", "سيول · القصر في الخريف"),
])
TITLE = {"jeong": ["JEONG"]}
