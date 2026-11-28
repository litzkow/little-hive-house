"""Christmas."""
from design_i18n import make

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
