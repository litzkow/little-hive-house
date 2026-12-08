"""Night Sky. Star names stay; the sign, its element (fire, earth, air, water) instead of "the Ram" (most languages'
sign names already mean the animal) and the dates in each language's way of writing them."""
from design_i18n import make, more, rows as _rows

L = ["pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar"]
SIGNS = {
    "ARIES": ("Áries", "Aries", "Bélier", "Aries", "Bạch Dương", "白羊座", "양자리", "Овен", "الحمل"),
    "TAURUS": ("Touro", "Tauro", "Taureau", "Taurus", "Kim Ngưu", "金牛座", "황소자리", "Телец", "الثور"),
    "GEMINI": ("Gêmeos", "Géminis", "Gémeaux", "Gemini", "Song Tử", "双子座", "쌍둥이자리", "Близнецы", "الجوزاء"),
    "CANCER": ("Câncer", "Cáncer", "Cancer", "Cancer", "Cự Giải", "巨蟹座", "게자리", "Рак", "السرطان"),
    "LEO": ("Leão", "Leo", "Lion", "Leo", "Sư Tử", "狮子座", "사자자리", "Лев", "الأسد"),
    "VIRGO": ("Virgem", "Virgo", "Vierge", "Virgo", "Xử Nữ", "处女座", "처녀자리", "Дева", "العذراء"),
    "LIBRA": ("Libra", "Libra", "Balance", "Libra", "Thiên Bình", "天秤座", "천칭자리", "Весы", "الميزان"),
    "SCORPIO": ("Escorpião", "Escorpio", "Scorpion", "Scorpio", "Bọ Cạp", "天蝎座", "전갈자리", "Скорпион", "العقرب"),
    "SAGITTARIUS": ("Sagitário", "Sagitario", "Sagittaire", "Sagittarius", "Nhân Mã", "射手座", "궁수자리", "Стрелец", "القوس"),
    "CAPRICORN": ("Capricórnio", "Capricornio", "Capricorne", "Capricorn", "Ma Kết", "摩羯座", "염소자리", "Козерог", "الجدي"),
    "AQUARIUS": ("Aquário", "Acuario", "Verseau", "Aquarius", "Bảo Bình", "水瓶座", "물병자리", "Водолей", "الدلو"),
    "PISCES": ("Peixes", "Piscis", "Poissons", "Pisces", "Song Ngư", "双鱼座", "물고기자리", "Рыбы", "الحوت"),
}
ELEM = {  # the English small line -> its element
    "the Ram": "fire", "the Bull": "earth", "the Twins": "air", "the Crab": "water", "the Lion": "fire", "the Maiden": "earth",
    "the Scales": "air", "the Scorpion": "water", "the Archer": "fire", "the Sea-Goat": "earth", "the Water-Bearer": "air", "the Fish": "water"}
EL = {
    "fire": ("signo de fogo", "signo de fuego", "signe de feu", "tanda ng apoy", "cung Lửa", "火象星座", "불의 별자리", "знак огня", "برج ناري"),
    "earth": ("signo de terra", "signo de tierra", "signe de terre", "tanda ng lupa", "cung Đất", "土象星座", "흙의 별자리", "знак земли", "برج ترابي"),
    "air": ("signo de ar", "signo de aire", "signe d'air", "tanda ng hangin", "cung Khí", "风象星座", "공기의 별자리", "знак воздуха", "برج هوائي"),
    "water": ("signo de água", "signo de agua", "signe d'eau", "tanda ng tubig", "cung Nước", "水象星座", "물의 별자리", "знак воды", "برج مائي"),
}
MON = {"pt": "JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ", "es": "ENE FEB MAR ABR MAY JUN JUL AGO SEP OCT NOV DIC",
       "fr": "JANV FÉVR MARS AVR MAI JUIN JUIL AOÛT SEPT OCT NOV DÉC", "fil": "ENE PEB MAR ABR MAY HUN HUL AGO SET OKT NOB DIS",
       "ru": "ЯНВ ФЕВ МАР АПР МАЯ ИЮН ИЮЛ АВГ СЕН ОКТ НОЯ ДЕК"}
AR_MON = "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split()
EN_MON = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()


def date(en, lang):
    a, b = [x.strip() for x in en.split("–")]
    (ma, da), (mb, db) = [(EN_MON.index(x.split()[0]), x.split()[1]) for x in (a, b)]
    if lang in MON:
        m = MON[lang].split()
        return f"{da} {m[ma]} – {db} {m[mb]}"
    if lang == "vi":
        return f"{da}/{ma + 1} – {db}/{mb + 1}"
    if lang == "zh":
        return f"{ma + 1}月{da}日 – {mb + 1}月{db}日"
    if lang == "ko":
        return f"{ma + 1}월 {da}일 – {mb + 1}월 {db}일"
    return f"{da} {AR_MON[ma]} – {db} {AR_MON[mb]}"


DATES = ["MAR 21 – APR 19", "APR 20 – MAY 20", "MAY 21 – JUN 20", "JUN 21 – JUL 22", "JUL 23 – AUG 22", "AUG 23 – SEP 22",
         "SEP 23 – OCT 22", "OCT 23 – NOV 21", "NOV 22 – DEC 21", "DEC 22 – JAN 19", "JAN 20 – FEB 18", "FEB 19 – MAR 20"]
rows = [
    ("love you", "te amo", "te quiero", "je t'aime", "mahal kita", "yêu bạn", "爱你", "사랑해", "люблю тебя", "أحبك"),
    ("TO THE MOON", "até a lua", "hasta la luna", "jusqu'à la lune", "hanggang buwan", "đến mặt trăng", "到月球", "달까지", "до луны", "إلى القمر"),
    ("AND BACK", "e de volta", "y de regreso", "et retour", "at pabalik", "rồi quay về", "再回来", "갔다 올 만큼", "и обратно", "والعودة"),
]
rows += [(k,) + v for k, v in SIGNS.items()]
rows += [(k,) + EL[e] for k, e in ELEM.items()]
rows += [(d,) + tuple(date(d, l) for l in L) for d in DATES]
T = make(rows)
TITLE = {"to-the-moon-and-back": ["love you", "TO THE MOON", "AND BACK"], **{k.lower(): [k] for k in SIGNS}}

# ---- the designs behind "See more"
more(T, """
make a | faça um | pide un | fais un | mag-wish | hãy ước | 许个 | 소원을 | загадай | تمنَّ
WISH | pedido | deseo | vœu | ka na | một điều | 愿 | 빌어 봐 | желание | أمنية
SUN | sol | sol | soleil | araw | trời | 日 | 해 | солнце | شمس
MOON | lua | luna | lune | buwan | trăng | 月 | 달 | луна | قمر
over the moon | nas nuvens | en las nubes | aux anges | sobrang saya | vui như lên mây | 欣喜若狂 | 날아갈 듯 기뻐 | на седьмом небе | في قمة السعادة
RADIANT · GENEROUS · CONFIDENT | radiante · generoso · confiante | radiante · generoso · seguro | rayonnant · généreux · confiant | maningning · mapagbigay · kumpiyansa | rạng rỡ · hào phóng · tự tin | 耀眼 · 慷慨 · 自信 | 빛나는 · 너그러운 · 당당한 | сияющий · щедрый · уверенный | مشرق · كريم · واثق
BOLD · BRAVE · DRIVEN | ousado · corajoso · determinado | audaz · valiente · decidido | audacieux · brave · ambitieux | matapang · magiting · masigasig | táo bạo · dũng cảm · quyết tâm | 大胆 · 勇敢 · 进取 | 대담한 · 용감한 · 열정적인 | смелый · отважный · целеустремлённый | جريء · شجاع · طموح
STEADY · LOYAL · GROUNDED | firme · leal · centrado | firme · leal · centrado | stable · loyal · ancré | matatag · tapat · mapagpakumbaba | vững vàng · trung thành · điềm tĩnh | 沉稳 · 忠诚 · 踏实 | 꾸준한 · 충실한 · 듬직한 | стойкий · верный · надёжный | ثابت · وفيّ · متّزن
CURIOUS · WITTY · BRIGHT | curioso · espirituoso · brilhante | curioso · ingenioso · brillante | curieux · spirituel · brillant | mausisa · palabiro · matalino | tò mò · dí dỏm · thông minh | 好奇 · 机智 · 聪慧 | 호기심 많은 · 재치 있는 · 영리한 | любопытный · остроумный · яркий | فضولي · ظريف · ذكي
CARING · INTUITIVE · TENDER | carinhoso · intuitivo · terno | cariñoso · intuitivo · tierno | attentionné · intuitif · tendre | maalaga · intuitibo · malambing | chu đáo · nhạy bén · dịu dàng | 体贴 · 直觉敏锐 · 温柔 | 다정한 · 직관적인 · 따뜻한 | заботливый · чуткий · нежный | حنون · حدسي · رقيق
KIND · THOUGHTFUL · PRECISE | gentil · atencioso · preciso | amable · atento · preciso | bienveillant · attentionné · précis | mabait · maalalahanin · tumpak | tử tế · chu đáo · tỉ mỉ | 善良 · 周到 · 严谨 | 친절한 · 사려 깊은 · 꼼꼼한 | добрый · вдумчивый · точный | لطيف · متفهّم · دقيق
FAIR · GRACEFUL · CHARMING | justo · gracioso · charmoso | justo · elegante · encantador | juste · gracieux · charmant | patas · kaaya-aya · kaakit-akit | công bằng · duyên dáng · quyến rũ | 公正 · 优雅 · 迷人 | 공정한 · 우아한 · 매력적인 | справедливый · изящный · обаятельный | عادل · رشيق · ساحر
PASSIONATE · FEARLESS · TRUE | apaixonado · destemido · verdadeiro | apasionado · intrépido · leal | passionné · intrépide · vrai | madamdamin · walang takot · tapat | đam mê · gan dạ · chân thành | 热情 · 无畏 · 真诚 | 열정적인 · 겁 없는 · 진실한 | страстный · бесстрашный · искренний | شغوف · جسور · صادق
FREE · JOYFUL · ADVENTUROUS | livre · alegre · aventureiro | libre · alegre · aventurero | libre · joyeux · aventureux | malaya · masayahin · mapangahas | tự do · vui tươi · ưa phiêu lưu | 自由 · 快乐 · 爱冒险 | 자유로운 · 즐거운 · 모험적인 | свободный · радостный · смелый | حرّ · مرح · مغامر
WISE · PATIENT · DETERMINED | sábio · paciente · determinado | sabio · paciente · decidido | sage · patient · déterminé | marunong · matiyaga · determinado | khôn ngoan · kiên nhẫn · quyết tâm | 睿智 · 耐心 · 坚定 | 지혜로운 · 참을성 있는 · 단호한 | мудрый · терпеливый · упорный | حكيم · صبور · عازم
ORIGINAL · CLEVER · VISIONARY | original · inteligente · visionário | original · listo · visionario | original · malin · visionnaire | orihinal · matalino · mapanaw | độc đáo · lanh lợi · có tầm nhìn | 独特 · 聪明 · 有远见 | 독창적인 · 영리한 · 선견지명 있는 | оригинальный · умный · дальновидный | أصيل · ذكي · صاحب رؤية
DREAMY · GENTLE · CREATIVE | sonhador · gentil · criativo | soñador · dulce · creativo | rêveur · doux · créatif | mapangarapin · mahinahon · malikhain | mơ mộng · hiền hòa · sáng tạo | 爱幻想 · 温和 · 有创意 | 몽상적인 · 온화한 · 창의적인 | мечтательный · мягкий · творческий | حالم · لطيف · مبدع
""")
D = dict(globals().get("D", {}))
D["phases-of-the-moon"] = make(_rows("""
phases | fases | fases | phases | mga yugto | các pha | 月之 | 달의 | фазы | أطوار
OF THE | da | de la | de la | ng | của |  |  |  | 
MOON | lua | luna | lune | buwan | mặt trăng | 盈亏 | 위상 | луны | القمر
"""))
D["shoot-for-the-moon"] = make(_rows("""
shoot | mire | apunta | vise | abutin | hãy vươn | 志在 |  달을 | целься | اطمح
FOR THE | na | a la | la | ang | tới |  | 향해 | в | إلى
MOON | lua | luna | lune | buwan | mặt trăng | 月球 | 쏘아라 | луну | القمر
"""))


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
make-a-wish | Faça um pedido | Pide un deseo | Fais un vœu | Humiling ka | Hãy ước đi | 许个愿吧 | 소원을 빌어요 | Загадай желание | تمنَّ أمنية
phases-of-the-moon | Fases da lua | Fases de la luna | Les phases de la lune | Mga yugto ng buwan | Các pha của mặt trăng | 月相 | 달의 위상 | Фазы луны | أطوار القمر
shoot-for-the-moon | Mire na lua | Apunta a la luna | Vise la lune | Abutin ang buwan | Hãy nhắm tới mặt trăng | 志在月亮 | 달을 향해 쏴라 | Целься в луну | صوّب نحو القمر
""")
