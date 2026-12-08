"""Christmas."""
from design_i18n import make, more, rows

T = make([
    ("merry", "feliz", "feliz", "joyeux", "maligayang", "giáng sinh", "圣诞", "메리", "счастливого", "عيد ميلاد"),
    ("& BRIGHT", "& brilhante", "& brillante", "& lumineux", "& maliwanag", "& rực rỡ", "& 明亮", "& 반짝이게", "& светло", "ومشرق"),
    ("DEAR SANTA,", "querido papai noel,", "querido santa,", "cher père noël,", "mahal na santa,", "ông già noel ơi,", "亲爱的圣诞老人，",
     "산타 할아버지께,", "дорогой санта,", "عزيزي بابا نويل،"),
    ("NAUGHTY", "travesso", "travieso", "vilain", "pasaway", "hư", "淘气", "말썽꾸러기", "шалун", "مشاغب"),
    ("NICE", "bonzinho", "bueno", "sage", "mabait", "ngoan", "乖巧", "착한 아이", "паинька", "مهذب"),
    ("(mostly)", "(quase sempre)", "(casi siempre)", "(presque)", "(madalas)", "(thường thôi)", "（大部分时候）", "(거의)", "(почти)", "(غالبًا)"),
    ("CHRISTMAS", "natal", "navidad", "noël", "pasko", "đón noel", "过圣诞", "크리스마스", "рождества", "مجيد"),
    ("home for", "em casa no", "en casa por", "à la maison pour", "uuwi sa", "về nhà", "回家", "집에서 보내는", "дома на", "في البيت"),
    ("THE STOCKINGS WERE", "as meias foram", "las medias fueron", "les chaussettes", "ang mga medyas ay", "những chiếc tất", "圣诞袜", "양말을", "чулки", "عُلّقت الجوارب"),
    ("hung with care", "penduradas com carinho", "colgadas con cariño", "sont suspendues avec soin", "isinabit nang maingat", "được treo cẩn thận",
     "已用心挂好", "정성껏 걸었어요", "развешаны с любовью", "بعناية"),
    ("for Santa", "para o Papai Noel", "para Santa", "pour le Père Noël", "para kay Santa", "cho ông già Noel", "给圣诞老人", "산타를 위한", "для Санты", "لبابا نويل"),
    ("season's", "boas", "felices", "joyeuses", "maligayang", "chúc mừng", "节日", "즐거운", "с", "أعياد"),
    ("GREETINGS", "festas", "fiestas", "fêtes", "pasko", "mùa lễ hội", "快乐", "연휴 되세요", "праздниками", "سعيدة"),
    ("NORTH POLE", "polo norte", "polo norte", "pôle nord", "hilagang polo", "bắc cực", "北极", "북극", "северный полюс", "القطب الشمالي"),
    ("POST OFFICE", "correios", "oficina de correos", "bureau de poste", "post office", "bưu điện", "邮局", "우체국", "почта", "مكتب البريد"),
    ("COOKIES FOR SANTA", "biscoitos para o papai noel", "galletas para santa", "biscuits pour le père noël", "cookies para kay santa",
     "bánh quy cho ông già noel", "给圣诞老人的饼干", "산타를 위한 쿠키", "печенье для санты", "كعك لبابا نويل"),
    ("★ CHRISTMAS EVE ★", "véspera de natal", "nochebuena", "réveillon de noël", "bisperas ng pasko", "đêm giáng sinh",
     "★ 平安夜 ★", "★ 크리스마스 이브 ★", "сочельник", "ليلة الميلاد"),
    ("DEC", "dez", "dic", "déc", "dis", "th12", "十二月", "12월", "дек", "ديسمبر"),
])
D = {
    "merry-and-bright-classic": make([("merry", "alegre", "alegre", "joyeux", "masaya", "vui tươi", "欢乐", "즐겁고", "радостно", "مبهج")]),
    "home-for-christmas": make([("CHRISTMAS", "natal", "navidad", "noël", "pasko", "đón noel", "过圣诞", "크리스마스", "рождество", "للميلاد")]),
    "merry-christmas": make([("CHRISTMAS", "natal", "navidad", "noël", "pasko", "vui vẻ", "快乐", "크리스마스", "рождества", "مجيد")]),
}
TITLE = {"merry-and-bright-classic": ["merry", "& BRIGHT"], "naughty-or-nice-classic": ["NAUGHTY", "NICE"], "merry-christmas": ["merry", "CHRISTMAS"],
         "home-for-christmas": ["home for", "CHRISTMAS"], "hung-with-care": ["hung with care"], "cookies-for-santa": ["for Santa"],
         "seasons-greetings": ["season's", "GREETINGS"], "north-pole-post-office": ["NORTH POLE", "POST OFFICE"]}

D.update({
    "let-it-snow": make(rows("""
let it | deixa | que | laisse | hayaang | tuyết | 让雪 | 눈아 | пусть идёт | دعِ
SNOW | nevar | nieve | neiger | umulan ng niyebe | rơi đi | 下吧 | 내려라 | снег | الثلج يتساقط
""")),
    "hot-cocoa-season": make(rows("""
hot cocoa | temporada de | temporada de | saison du | panahon ng | mùa | 热可可 | 핫초코 | сезон | موسم
SEASON | chocolate quente | chocolate caliente | chocolat chaud | mainit na tsokolate | ca cao nóng | 季节 | 시즌 | какао | الكاكاو الساخن
""")),
    "tis-the-season": make(rows("""
'tis the | chegou a | es la | c'est la | panahon na ng | mùa lễ hội | 佳节 | 축제의 | пришла | إنه
SEASON | época mais linda | temporada | saison des fêtes | pasko | đã đến | 已至 | 계절 | пора праздников | موسم الأعياد
""")),
})

# ---- the designs behind "See more"
more(T, """
Peace on Earth | Paz na Terra | Paz en la Tierra | Paix sur la Terre | Kapayapaan sa Lupa | Bình an dưới thế | 地上平安 | 땅에는 평화 | Мир на Земле | السلام على الأرض
CHRISTMAS EVE · MAIN STREET | véspera de natal · rua principal | nochebuena · calle mayor | réveillon · grand-rue | bisperas ng pasko · pangunahing kalye | đêm giáng sinh · phố chính | 平安夜 · 主街 | 크리스마스 이브 · 메인 스트리트 | сочельник · главная улица | ليلة الميلاد · الشارع الرئيسي
silent night | noite feliz | noche de paz | douce nuit | tahimik na gabi | đêm thánh vô cùng | 平安夜 | 고요한 밤 | тихая ночь | ليلة صامتة
CHRISTMAS EVE | véspera de natal | nochebuena | réveillon de noël | bisperas ng pasko | đêm giáng sinh | 圣诞前夜 | 크리스마스 이브 | сочельник | ليلة الميلاد
chill | relaxa | relájate | on se | chill | thư giãn | 冷静 | 진정해 | расслабься | اهدأ
OUT | aí | ya | détend | lang | đi | 一下 | 좀 | немного | قليلًا
sleigh | trenó | trineo | traîneau | sleigh | xe trượt | 雪橇 | 썰매 타고 | сани | زلاجة
ALL DAY | o dia todo | todo el día | toute la journée | buong araw | cả ngày | 一整天 | 하루 종일 | весь день | طوال اليوم
warmest | votos | los mejores | meilleurs | mainit na | lời chúc | 最温暖的 | 따뜻한 | самые тёплые | أحرّ
WISHES | calorosos | deseos | vœux | pagbati | ấm áp nhất | 祝福 | 인사 | пожелания | التمنيات
winter | maravilha | maravilla | merveille | himala ng | kỳ diệu | 冬日 | 겨울 | зимнее | سحر
WONDER | de inverno | invernal | d'hiver | taglamig | mùa đông | 奇迹 | 원더 | чудо | الشتاء
believe | acredite | cree | crois | maniwala | hãy tin | 相信 | 믿어요 | верь | آمن
he's been | ele já | ¡ya | il est | dumaan na | ông ấy | 他来 | 산타가 | он уже | لقد
HERE! | passou aqui! | vino! | passé ! | siya dito! | đã đến! | 过了！ | 다녀갔어! | был здесь! | جاء!
warm & cozy | quentinho & aconchegante | calentito y acogedor | au chaud & douillet | mainit at maginhawa | ấm áp & dễ chịu | 温暖舒适 | 따뜻하고 포근하게 | тепло и уютно | دفء وراحة
MULLED CIDER | sidra quente | sidra caliente | cidre chaud | mainit na cider | nước táo nóng | 热苹果酒 | 따뜻한 사과주 | горячий сидр | عصير تفاح ساخن
gingerbread | rua do | calle del | allée du | kalye ng | phố | 姜饼 | 진저브레드 | пряничный | زقاق
LANE | pão de mel | jengibre | pain d'épices | gingerbread | bánh gừng | 小巷 | 골목 | переулок | خبز الزنجبيل
Noël | Natal | Navidad | Noël | Pasko | Giáng Sinh | 圣诞 | 성탄 | Рождество | الميلاد
HANDLE WITH CARE | frágil | frágil | fragile | ingatan | hàng dễ vỡ | 小心轻放 | 취급 주의 | осторожно | تعامل بحذر
Trim the Tree | Enfeite a Árvore | Adorna el Árbol | Décore le sapin | Palamutian ang Puno | Trang trí cây thông | 装饰圣诞树 | 트리를 꾸며요 | Наряди ёлку | زيّن الشجرة
HAPPY HOLIDAYS | boas festas | felices fiestas | joyeuses fêtes | maligayang pasko | mừng mùa lễ hội | 节日快乐 | 즐거운 연휴 | с праздниками | أعياد سعيدة
snow | neve | nieve | neige | niyebe | tuyết | 下雪 | 눈 | снег | ثلج
much | muita | mucha | tellement | sobrang | vui | 真 | 너무 | так | كثير من
FUN! | diversão! | ¡diversión! | amusante ! | saya! | quá đi! | 好玩！ | 재밌어! | весело! | المرح!
oh | ai | ay | oh | naku | ôi | 哎呀 | 오 | ой, | يا
DEER | que fofo | qué lindo | là là | ang cute | dễ thương quá | 小鹿 | 사슴아 | оленёнок | غزالي
SANTA'S LIST | a lista do papai noel | la lista de santa | la liste du père noël | listahan ni santa | danh sách của ông già noel | 圣诞老人的名单 | 산타의 명단 | список санты | قائمة بابا نويل
FRESH CUT | pinheiros | árboles | sapins | bagong putol | cây thông | 新鲜砍伐 | 갓 벤 | свежие | أشجار
TREES | recém-cortados | recién cortados | fraîchement coupés | na puno | mới chặt | 圣诞树 | 트리 | ёлки | مقطوعة طازجة
U-CUT · FAMILY FARM | corte você mesmo · sítio da família | córtalo tú · granja familiar | coupez vous-même · ferme familiale | ikaw ang pumutol · family farm | tự chặt · trang trại gia đình | 自己砍 · 家庭农场 | 직접 베기 · 가족 농장 | руби сам · семейная ферма | اقطع بنفسك · مزرعة عائلية
SOLD | vendido | vendido | vendu | nabenta na | đã bán | 已售 | 판매 완료 | продано | مُباع
wrapped with | embrulhado com | envuelto con | emballé avec | binalot nang may | gói trọn | 用爱 | 사랑으로 | завёрнуто с | مغلّف
LOVE | amor | amor | amour | pagmamahal | yêu thương | 包装 | 포장했어요 | любовью | بالحب
""")
TITLE.update({"let-it-snow": ["let it", "SNOW"], "peace-on-earth": ["Peace on Earth"], "silent-night": ["silent night"], "believe": ["believe"],
              "noel": ["Noël"], "trim-the-tree": ["Trim the Tree"], "warmest-wishes": ["warmest", "WISHES"], "winter-wonder": ["winter", "WONDER"],
              "tis-the-season": ["'tis the", "SEASON"], "hot-cocoa-season": ["hot cocoa", "SEASON"], "wrapped-with-love": ["wrapped with", "LOVE"]})


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
snow-much-fun | Neve, muita diversão! | ¡Nieve, mucha diversión! | Que de plaisir dans la neige ! | Ang saya sa niyebe! | Tuyết vui quá! | 雪中好玩极了！ | 눈 오니까 너무 신나! | Снежное веселье! | ثلج ومرح كثير!
fresh-cut-trees | Pinheiros recém-cortados | Árboles recién cortados | Sapins fraîchement coupés | Bagong putol na puno | Cây thông mới đốn | 新砍的圣诞树 | 갓 벤 트리 | Свежесрубленные ёлки | أشجار مقطوعة حديثًا
""")
