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
