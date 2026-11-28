"""USA Places: the place name and the line under it (state, "USA", "est. 1837") in each language. The neon sign of
Las Vegas is a real sign and stays as it is."""
from design_i18n import make, LANGS
from design_i18n._places import N

STATE = {  # pt, es, fr, fil, vi, zh, ko, ru, ar
    "ARIZONA": ("Arizona", "Arizona", "Arizona", "Arizona", "Arizona", "亚利桑那州", "애리조나", "Аризона", "أريزونا"),
    "GEORGIA": ("Geórgia", "Georgia", "Géorgie", "Georgia", "Georgia", "佐治亚州", "조지아", "Джорджия", "جورجيا"),
    "NEW YORK": ("Nova York", "Nueva York", "New York", "New York", "New York", "纽约州", "뉴욕", "Нью-Йорк", "نيويورك"),
    "CALIFORNIA": ("Califórnia", "California", "Californie", "California", "California", "加利福尼亚州", "캘리포니아", "Калифорния", "كاليفورنيا"),
    "FLORIDA": ("Flórida", "Florida", "Floride", "Florida", "Florida", "佛罗里达州", "플로리다", "Флорида", "فلوريدا"),
    "NEVADA": ("Nevada", "Nevada", "Nevada", "Nevada", "Nevada", "内华达州", "네바다", "Невада", "نيفادا"),
    "WYOMING": ("Wyoming", "Wyoming", "Wyoming", "Wyoming", "Wyoming", "怀俄明州", "와이오밍", "Вайоминг", "وايومنغ"),
    "ILLINOIS": ("Illinois", "Illinois", "Illinois", "Illinois", "Illinois", "伊利诺伊州", "일리노이", "Иллинойс", "إلينوي"),
    "HAWAII": ("Havaí", "Hawái", "Hawaï", "Hawaii", "Hawaii", "夏威夷州", "하와이", "Гавайи", "هاواي"),
    "MASSACHUSETTS": ("Massachusetts", "Massachusetts", "Massachusetts", "Massachusetts", "Massachusetts", "马萨诸塞州", "매사추세츠", "Массачусетс", "ماساتشوستس"),
    "PENNSYLVANIA": ("Pensilvânia", "Pensilvania", "Pennsylvanie", "Pennsylvania", "Pennsylvania", "宾夕法尼亚州", "펜실베이니아", "Пенсильвания", "بنسلفانيا"),
    "COLORADO": ("Colorado", "Colorado", "Colorado", "Colorado", "Colorado", "科罗拉多州", "콜로라도", "Колорадо", "كولورادو"),
    "TEXAS": ("Texas", "Texas", "Texas", "Texas", "Texas", "得克萨斯州", "텍사스", "Техас", "تكساس"),
    "UTAH": ("Utah", "Utah", "Utah", "Utah", "Utah", "犹他州", "유타", "Юта", "يوتا"),
}
WORD = {
    "USA": ("EUA", "EE. UU.", "États-Unis", "USA", "Hoa Kỳ", "美国", "미국", "США", "الولايات المتحدة"),
    "NATIONAL PARK": ("Parque Nacional", "Parque Nacional", "Parc national", "Pambansang Parke", "Vườn quốc gia", "国家公园", "국립공원", "Национальный парк", "حديقة وطنية"),
    "RIVER WALK": ("Calçadão do Rio", "Paseo del Río", "Promenade du fleuve", "River Walk", "Đường ven sông", "河滨步道", "리버 워크", "Набережная", "ممشى النهر"),
    "RED ROCKS": ("Rochas Vermelhas", "Rocas Rojas", "Roches rouges", "Pulang Bato", "Đá đỏ", "红岩", "붉은 바위", "Красные скалы", "الصخور الحمراء"),
    "SPACE COAST": ("Costa Espacial", "Costa Espacial", "Côte spatiale", "Space Coast", "Bờ biển vũ trụ", "太空海岸", "스페이스 코스트", "Космическое побережье", "ساحل الفضاء"),
}
EST = ("desde {}", "desde {}", "depuis {}", "mula {}", "từ năm {}", "始于{}年", "{}년 설립", "с {} года", "منذ {}")


def sub(line):
    """'ARIZONA · USA' -> its nine translations."""
    parts = [p.strip() for p in line.split("·")]
    out = []
    for i in range(len(LANGS)):
        tr = []
        for p in parts:
            if p in STATE:
                tr.append(STATE[p][i])
            elif p in WORD:
                tr.append(WORD[p][i])
            elif p.startswith("EST. "):
                tr.append(EST[i].format(p[5:]))
            else:
                raise KeyError(p)
        out.append(" · ".join(tr).upper() if LANGS[i] not in ("zh", "ko", "ar") else " · ".join(tr))
    return tuple(out)


NAMES = ["Grand Canyon", "Atlanta", "New York", "Statue of Liberty", "San Francisco", "Miami Beach", "Los Angeles", "Yellowstone", "Chicago",
         "Washington, DC", "Savannah", "Honolulu", "Boston", "St. Augustine", "Philadelphia", "Yosemite", "Napa Valley", "Big Sur", "Rocky Mountains",
         "Cape Cod", "San Antonio", "Sedona", "Monument Valley", "Cape Canaveral", "San Diego"]
SUBS = ["ARIZONA · USA", "GEORGIA · EST. 1837", "NEW YORK · USA", "CALIFORNIA · USA", "FLORIDA · USA", "WYOMING · NATIONAL PARK", "ILLINOIS · EST. 1837",
        "GEORGIA · EST. 1733", "HAWAII · USA", "MASSACHUSETTS · EST. 1630", "FLORIDA · EST. 1565", "PENNSYLVANIA · EST. 1682", "CALIFORNIA · NATIONAL PARK",
        "COLORADO · USA", "MASSACHUSETTS · USA", "TEXAS · RIVER WALK", "ARIZONA · RED ROCKS", "UTAH · ARIZONA", "FLORIDA · SPACE COAST", "NEVADA · USA"]
rows = [(n.upper(),) + N[n] for n in NAMES]
rows += [(s,) + sub(s) for s in SUBS]
rows += [("NEW YORK HARBOR · 1886", "porto de nova york · 1886", "puerto de nueva york · 1886", "port de new york · 1886", "daungan ng new york · 1886",
          "cảng new york · 1886", "纽约港 · 1886", "뉴욕항 · 1886", "гавань нью-йорка · 1886", "ميناء نيويورك · 1886"),
         ("DISTRICT OF COLUMBIA", "distrito de colúmbia", "distrito de columbia", "district de columbia", "distrito ng columbia", "đặc khu columbia",
          "哥伦比亚特区", "컬럼비아 특별구", "округ колумбия", "مقاطعة كولومبيا")]
T = make(rows)
D = {"las-vegas": {}}   # the "Welcome to Fabulous Las Vegas" sign is real: only the line under it changes
TITLE = {s: [n.upper()] for s, n in [("grand-canyon-classic", "Grand Canyon"), ("atlanta", "Atlanta"), ("new-york-classic", "New York"),
         ("statue-of-liberty", "Statue of Liberty"), ("san-francisco-classic", "San Francisco"), ("miami-beach-classic", "Miami Beach"),
         ("los-angeles", "Los Angeles"), ("new-york", "New York"), ("san-francisco", "San Francisco"), ("yellowstone", "Yellowstone"),
         ("grand-canyon", "Grand Canyon"), ("chicago", "Chicago"), ("washington-dc", "Washington, DC"), ("savannah", "Savannah"), ("honolulu", "Honolulu"),
         ("boston", "Boston"), ("st-augustine", "St. Augustine"), ("philadelphia", "Philadelphia"), ("yosemite", "Yosemite"), ("napa-valley", "Napa Valley"),
         ("big-sur", "Big Sur"), ("rocky-mountains", "Rocky Mountains"), ("cape-cod", "Cape Cod"), ("san-antonio", "San Antonio"), ("sedona", "Sedona"),
         ("monument-valley", "Monument Valley"), ("cape-canaveral", "Cape Canaveral"), ("san-diego", "San Diego")]}
