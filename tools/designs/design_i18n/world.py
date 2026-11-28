"""World Places: the place and the line under it. Lines already in the place's own language (BRASIL · CIDADE MARAVILHOSA)
stay as they are in that language."""
from design_i18n import make
from design_i18n._places import N

NAMES = ["Paris", "Japan", "Rio de Janeiro", "Santorini", "Kyoto", "Venice", "Machu Picchu", "Florence", "Amsterdam", "Lisbon", "Barcelona", "Petra",
         "Budapest", "Marrakech", "Sydney", "Berlin", "Chichén Itzá", "Cairo", "Norway", "Cape Town", "Great Wall"]
rows = [(n.upper(),) + N[n] for n in NAMES]
rows += [
    ("FRANCE · CITY OF LIGHT", "frança · cidade luz", "francia · ciudad de la luz", "france · ville lumière", "pransiya · lungsod ng liwanag",
     "pháp · kinh đô ánh sáng", "法国 · 光之城", "프랑스 · 빛의 도시", "франция · город света", "فرنسا · مدينة النور"),
    ("MOUNT FUJI · HONSHU", "monte fuji · honshu", "monte fuji · honshu", "mont fuji · honshu", "bundok fuji · honshu", "núi phú sĩ · honshu",
     "富士山 · 本州", "후지산 · 혼슈", "гора фудзи · хонсю", "جبل فوجي · هونشو"),
    ("BRASIL · CIDADE MARAVILHOSA", "brasil · cidade maravilhosa", "brasil · ciudad maravillosa", "brésil · cité merveilleuse", "brazil · kahanga-hangang lungsod",
     "brazil · thành phố tuyệt vời", "巴西 · 奇迹之城", "브라질 · 경이로운 도시", "бразилия · чудесный город", "البرازيل · المدينة الرائعة"),
    ("GREECE · CYCLADES", "grécia · cíclades", "grecia · cícladas", "grèce · cyclades", "gresya · cyclades", "hy lạp · cyclades", "希腊 · 基克拉泽斯",
     "그리스 · 키클라데스", "греция · киклады", "اليونان · سيكلاديز"),
    ("JAPAN · KYOTO", "japão · quioto", "japón · kioto", "japon · kyoto", "hapon · kyoto", "nhật bản · kyoto", "日本 · 京都", "일본 · 교토", "япония · киото", "اليابان · كيوتو"),
    ("ITALIA · LA SERENISSIMA", "itália · la serenissima", "italia · la serenísima", "italie · la sérénissime", "italya · la serenissima",
     "ý · la serenissima", "意大利 · 最尊贵之城", "이탈리아 · 라 세레니시마", "италия · светлейшая", "إيطاليا · لا سيرينيسيما"),
    ("PERU · SOUTH AMERICA", "peru · américa do sul", "perú · sudamérica", "pérou · amérique du sud", "peru · timog amerika", "peru · nam mỹ",
     "秘鲁 · 南美洲", "페루 · 남아메리카", "перу · южная америка", "بيرو · أمريكا الجنوبية"),
    ("ITALY · TOSCANA", "itália · toscana", "italia · toscana", "italie · toscane", "italya · toscana", "ý · toscana", "意大利 · 托斯卡纳", "이탈리아 · 토스카나",
     "италия · тоскана", "إيطاليا · توسكانا"),
    ("BRASIL · DESDE 1565", "brasil · desde 1565", "brasil · desde 1565", "brésil · depuis 1565", "brazil · mula 1565", "brazil · từ năm 1565",
     "巴西 · 始于1565年", "브라질 · 1565년부터", "бразилия · с 1565 года", "البرازيل · منذ 1565"),
    ("NETHERLANDS · EUROPE", "países baixos · europa", "países bajos · europa", "pays-bas · europe", "netherlands · europa", "hà lan · châu âu", "荷兰 · 欧洲",
     "네덜란드 · 유럽", "нидерланды · европа", "هولندا · أوروبا"),
    ("PORTUGAL · LISBOA", "portugal · lisboa", "portugal · lisboa", "portugal · lisbonne", "portugal · lisboa", "bồ đào nha · lisboa", "葡萄牙 · 里斯本",
     "포르투갈 · 리스본", "португалия · лиссабон", "البرتغال · لشبونة"),
    ("SPAIN · CATALONIA", "espanha · catalunha", "españa · cataluña", "espagne · catalogne", "espanya · catalonia", "tây ban nha · catalonia", "西班牙 · 加泰罗尼亚",
     "스페인 · 카탈루냐", "испания · каталония", "إسبانيا · كتالونيا"),
    ("JORDAN · MIDDLE EAST", "jordânia · oriente médio", "jordania · oriente medio", "jordanie · moyen-orient", "jordan · gitnang silangan",
     "jordan · trung đông", "约旦 · 中东", "요르단 · 중동", "иордания · ближний восток", "الأردن · الشرق الأوسط"),
    ("HUNGARY · EUROPE", "hungria · europa", "hungría · europa", "hongrie · europe", "hungary · europa", "hungary · châu âu", "匈牙利 · 欧洲", "헝가리 · 유럽",
     "венгрия · европа", "المجر · أوروبا"),
    ("MOROCCO · AFRICA", "marrocos · áfrica", "marruecos · áfrica", "maroc · afrique", "morocco · aprika", "ma-rốc · châu phi", "摩洛哥 · 非洲", "모로코 · 아프리카",
     "марокко · африка", "المغرب · أفريقيا"),
    ("AUSTRALIA · HARBOUR CITY", "austrália · cidade do porto", "australia · ciudad del puerto", "australie · ville portuaire", "australia · lungsod ng daungan",
     "úc · thành phố cảng", "澳大利亚 · 港湾之城", "호주 · 항구 도시", "австралия · город-гавань", "أستراليا · مدينة الميناء"),
    ("GERMANY · EUROPE", "alemanha · europa", "alemania · europa", "allemagne · europe", "alemanya · europa", "đức · châu âu", "德国 · 欧洲", "독일 · 유럽",
     "германия · европа", "ألمانيا · أوروبا"),
    ("MEXICO · YUCATÁN", "méxico · iucatã", "méxico · yucatán", "mexique · yucatán", "mexico · yucatán", "mexico · yucatán", "墨西哥 · 尤卡坦", "멕시코 · 유카탄",
     "мексика · юкатан", "المكسيك · يوكاتان"),
    ("EGYPT · PYRAMIDS OF GIZA", "egito · pirâmides de gizé", "egipto · pirámides de guiza", "égypte · pyramides de gizeh", "ehipto · mga piramide ng giza",
     "ai cập · kim tự tháp giza", "埃及 · 吉萨金字塔", "이집트 · 기자 피라미드", "египет · пирамиды гизы", "مصر · أهرامات الجيزة"),
    ("GEIRANGER · WESTERN FJORDS", "geiranger · fiordes do oeste", "geiranger · fiordos del oeste", "geiranger · fjords de l'ouest",
     "geiranger · mga fjord sa kanluran", "geiranger · vịnh hẹp phía tây", "盖朗厄尔 · 西峡湾", "게이랑에르 · 서부 피오르", "гейрангер · западные фьорды",
     "غيرانغر · المضايق الغربية"),
    ("SOUTH AFRICA · AFRICA", "áfrica do sul · áfrica", "sudáfrica · áfrica", "afrique du sud · afrique", "south africa · aprika", "nam phi · châu phi",
     "南非 · 非洲", "남아프리카공화국 · 아프리카", "юар · африка", "جنوب أفريقيا · أفريقيا"),
    ("CHINA · ASIA", "china · ásia", "china · asia", "chine · asie", "tsina · asya", "trung quốc · châu á", "中国 · 亚洲", "중국 · 아시아", "китай · азия", "الصين · آسيا"),
]
T = make(rows)
_S = {"paris": "Paris", "japan": "Japan", "rio-de-janeiro": "Rio de Janeiro", "santorini": "Santorini", "kyoto": "Kyoto", "venice": "Venice",
      "machu-picchu": "Machu Picchu", "florence": "Florence", "rio-classic": "Rio de Janeiro", "amsterdam": "Amsterdam", "lisbon": "Lisbon",
      "barcelona": "Barcelona", "petra": "Petra", "budapest": "Budapest", "marrakech": "Marrakech", "sydney": "Sydney", "berlin": "Berlin",
      "chichen-itza": "Chichén Itzá", "cairo": "Cairo", "norway": "Norway", "cape-town": "Cape Town", "great-wall": "Great Wall"}
TITLE = {k: [v.upper()] for k, v in _S.items()}

# ---- the designs behind "See more": the place and the line under it, put together from its parts
P = {  # pt, es, fr, fil, vi, zh, ko, ru, ar
    "LAND OF FIRE & ICE": ("terra de fogo e gelo", "tierra de fuego y hielo", "terre de feu et de glace", "lupain ng apoy at yelo", "xứ sở lửa và băng", "冰与火之地", "불과 얼음의 땅", "земля огня и льда", "أرض النار والجليد"),
    "ENGLAND": ("inglaterra", "inglaterra", "angleterre", "inglatera", "anh", "英格兰", "잉글랜드", "англия", "إنجلترا"),
    "UNITED KINGDOM": ("reino unido", "reino unido", "royaume-uni", "united kingdom", "vương quốc anh", "英国", "영국", "великобритания", "المملكة المتحدة"),
    "SCOTLAND": ("escócia", "escocia", "écosse", "scotland", "scotland", "苏格兰", "스코틀랜드", "шотландия", "اسكتلندا"),
    "CANADA": ("canadá", "canadá", "canada", "canada", "canada", "加拿大", "캐나다", "канада", "كندا"),
    "QUÉBEC": ("quebec", "quebec", "québec", "québec", "québec", "魁北克", "퀘벡", "квебек", "كيبيك"),
    "ALBERTA": ("alberta", "alberta", "alberta", "alberta", "alberta", "艾伯塔", "앨버타", "альберта", "ألبرتا"),
    "VIETNAM": ("vietnã", "vietnam", "viêt nam", "vietnam", "việt nam", "越南", "베트남", "вьетнам", "فيتنام"),
    "ASIA": ("ásia", "asia", "asie", "asya", "châu á", "亚洲", "아시아", "азия", "آسيا"),
    "EUROPE": ("europa", "europa", "europe", "europa", "châu âu", "欧洲", "유럽", "европа", "أوروبا"),
    "ITALIA": ("itália", "italia", "italie", "italya", "ý", "意大利", "이탈리아", "италия", "إيطاليا"),
    "ITALY": ("itália", "italia", "italie", "italya", "ý", "意大利", "이탈리아", "италия", "إيطاليا"),
    "EST. 753 BC": ("desde 753 a.c.", "desde 753 a. c.", "depuis 753 av. j.-c.", "mula 753 bc", "từ năm 753 tcn", "始于公元前753年", "기원전 753년부터", "с 753 г. до н. э.", "منذ 753 ق.م"),
    "SWITZERLAND": ("suíça", "suiza", "suisse", "switzerland", "thụy sĩ", "瑞士", "스위스", "швейцария", "سويسرا"),
    "FRENCH POLYNESIA": ("polinésia francesa", "polinesia francesa", "polynésie française", "french polynesia", "polynésie thuộc pháp", "法属波利尼西亚", "프랑스령 폴리네시아", "французская полинезия", "بولينيزيا الفرنسية"),
    "COLOMBIA": ("colômbia", "colombia", "colombie", "colombia", "colombia", "哥伦比亚", "콜롬비아", "колумбия", "كولومبيا"),
    "CARIBBEAN": ("caribe", "caribe", "caraïbes", "caribbean", "caribe", "加勒比", "카리브해", "карибы", "الكاريبي"),
    "LIGURIA": ("ligúria", "liguria", "ligurie", "liguria", "liguria", "利古里亚", "리구리아", "лигурия", "ليغوريا"),
    "CAMPANIA": ("campânia", "campania", "campanie", "campania", "campania", "坎帕尼亚", "캄파니아", "кампания", "كامبانيا"),
    "TÜRKİYE": ("turquia", "turquía", "turquie", "türkiye", "thổ nhĩ kỳ", "土耳其", "튀르키예", "турция", "تركيا"),
    "BOSPHORUS": ("bósforo", "bósforo", "bosphore", "bosporus", "eo biển bosphorus", "博斯普鲁斯海峡", "보스포루스", "босфор", "البوسفور"),
    "ARGENTINA": ("argentina", "argentina", "argentine", "argentina", "argentina", "阿根廷", "아르헨티나", "аргентина", "الأرجنتين"),
    "CHILE": ("chile", "chile", "chili", "chile", "chile", "智利", "칠레", "чили", "تشيلي"),
    "SOUTH AMERICA": ("américa do sul", "sudamérica", "amérique du sud", "timog amerika", "nam mỹ", "南美洲", "남아메리카", "южная америка", "أمريكا الجنوبية"),
    "CZECHIA": ("tchéquia", "chequia", "tchéquie", "czechia", "séc", "捷克", "체코", "чехия", "التشيك"),
    "THAILAND": ("tailândia", "tailandia", "thaïlande", "thailand", "thái lan", "泰国", "태국", "таиланд", "تايلاند"),
    "CUBA": ("cuba", "cuba", "cuba", "cuba", "cuba", "古巴", "쿠바", "куба", "كوبا"),
    "FRANCE": ("frança", "francia", "france", "pransiya", "pháp", "法国", "프랑스", "франция", "فرنسا"),
    "LAVENDER FIELDS": ("campos de lavanda", "campos de lavanda", "champs de lavande", "bukid ng lavender", "cánh đồng oải hương", "薰衣草田", "라벤더 밭", "лавандовые поля", "حقول الخزامى"),
    "SOUTH KOREA": ("coreia do sul", "corea del sur", "corée du sud", "south korea", "hàn quốc", "韩国", "대한민국", "южная корея", "كوريا الجنوبية"),
    "NEW ZEALAND": ("nova zelândia", "nueva zelanda", "nouvelle-zélande", "new zealand", "new zealand", "新西兰", "뉴질랜드", "новая зеландия", "نيوزيلندا"),
    "FIORDLAND": ("fiordland", "fiordland", "fiordland", "fiordland", "fiordland", "峡湾国家公园", "피오르드랜드", "фьордленд", "فيوردلاند"),
    "IRELAND": ("irlanda", "irlanda", "irlande", "ireland", "ireland", "爱尔兰", "아일랜드", "ирландия", "أيرلندا"),
    "INDIA": ("índia", "india", "inde", "india", "ấn độ", "印度", "인도", "индия", "الهند"),
    "AGRA": ("agra", "agra", "agra", "agra", "agra", "阿格拉", "아그라", "агра", "آغرا"),
    "GREECE": ("grécia", "grecia", "grèce", "gresya", "hy lạp", "希腊", "그리스", "греция", "اليونان"),
    "PORTUGAL": ("portugal", "portugal", "portugal", "portugal", "bồ đào nha", "葡萄牙", "포르투갈", "португалия", "البرتغال"),
    "DOURO RIVER": ("rio douro", "río duero", "fleuve douro", "ilog douro", "sông douro", "杜罗河", "도루강", "река дору", "نهر دورو"),
    "JAPAN": ("japão", "japón", "japon", "hapon", "nhật bản", "日本", "일본", "япония", "اليابان"),
    "TOKYO": ("tóquio", "tokio", "tokyo", "tokyo", "tokyo", "东京", "도쿄", "токио", "طوكيو"),
    "CROATIA": ("croácia", "croacia", "croatie", "croatia", "croatia", "克罗地亚", "크로아티아", "хорватия", "كرواتيا"),
    "ADRIATIC": ("adriático", "adriático", "adriatique", "adriatic", "biển adriatic", "亚得里亚海", "아드리아해", "адриатика", "الأدرياتيكي"),
    "MEXICO": ("méxico", "méxico", "mexique", "mexico", "mexico", "墨西哥", "멕시코", "мексика", "المكسيك"),
    "AUSTRIA": ("áustria", "austria", "autriche", "austria", "áo", "奥地利", "오스트리아", "австрия", "النمسا"),
    "INDONESIA": ("indonésia", "indonesia", "indonésie", "indonesia", "indonesia", "印度尼西亚", "인도네시아", "индонезия", "إندونيسيا"),
    "UNITED ARAB EMIRATES": ("emirados árabes unidos", "emiratos árabes unidos", "émirats arabes unis", "united arab emirates", "các tiểu vương quốc ả rập thống nhất", "阿拉伯联合酋长国", "아랍에미리트", "оаэ", "الإمارات العربية المتحدة"),
}
MORE = ["Iceland", "London", "Québec City", "Edinburgh", "Ha Long Bay", "Rome", "Swiss Alps", "Bora Bora", "Cartagena", "Cinque Terre", "Hong Kong",
        "Istanbul", "Patagonia", "Prague", "Bangkok", "Amalfi Coast", "Havana", "Provence", "Seoul", "Milford Sound", "Dublin", "Taj Mahal", "Athens",
        "Buenos Aires", "Porto", "Banff", "Mykonos", "Pisa", "Tokyo", "Dubrovnik", "Cancún", "Vienna", "Bali", "Dubai"]
SUBS = ["LAND OF FIRE & ICE", "ENGLAND · UNITED KINGDOM", "CANADA · QUÉBEC", "SCOTLAND · UNITED KINGDOM", "VIETNAM · ASIA", "ITALIA · EST. 753 BC",
        "SWITZERLAND · EUROPE", "FRENCH POLYNESIA", "COLOMBIA · CARIBBEAN", "ITALY · LIGURIA", "TÜRKİYE · BOSPHORUS", "ARGENTINA · CHILE",
        "CZECHIA · EUROPE", "THAILAND · ASIA", "ITALY · CAMPANIA", "CUBA · CARIBBEAN", "FRANCE · LAVENDER FIELDS", "SOUTH KOREA · ASIA",
        "NEW ZEALAND · FIORDLAND", "IRELAND · EUROPE", "INDIA · AGRA", "GREECE · EUROPE", "ARGENTINA · SOUTH AMERICA", "PORTUGAL · DOURO RIVER",
        "CANADA · ALBERTA", "JAPAN · TOKYO", "CROATIA · ADRIATIC", "MEXICO · CARIBBEAN", "AUSTRIA · EUROPE", "INDONESIA · ASIA", "UNITED ARAB EMIRATES"]


def _sub(line):
    parts = [p.strip() for p in line.split("·")]
    return tuple(" · ".join(P[p][i] for p in parts) for i in range(9))


_new = [(n.upper(),) + N[n] for n in MORE]
_new += [(s,) + _sub(s) for s in SUBS if s.casefold() not in T]
T.update(make(_new))
TITLE.update({n.lower().replace("é", "e").replace("ú", "u").replace(" ", "-"): [n.upper()] for n in MORE})
TITLE["ha-long-bay"] = ["HA LONG BAY"]
