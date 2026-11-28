"""Night Sky. Star names stay; the sign, its element (fire, earth, air, water) instead of "the Ram" (most languages'
sign names already mean the animal) and the dates in each language's way of writing them."""
from design_i18n import make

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
