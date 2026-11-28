"""Americana."""
from design_i18n import make

T = make([
    ("LandoftheFree", "Terra dos Livres", "Tierra de los Libres", "Terre des Libres", "Lupain ng Malaya", "Vùng đất tự do", "自由之地", "자유의 땅", "Земля свободных", "أرض الأحرار"),
    ("HOME OF THE BRAVE", "lar dos bravos", "hogar de los valientes", "patrie des braves", "tahanan ng matatapang", "quê hương người dũng cảm", "勇者之家",
     "용감한 이들의 고향", "дом храбрых", "موطن الشجعان"),
    ("CountyFair", "Feira do Condado", "Feria del Condado", "Foire du Comté", "County Fair", "Hội chợ quận", "乡村集市", "카운티 축제", "Окружная ярмарка", "معرض المقاطعة"),
    ("BLUE RIBBON PIE", "torta premiada", "pastel premiado", "tarte primée", "pinakamahusay na pie", "bánh đoạt giải", "冠军馅饼", "우승 파이", "пирог-победитель", "فطيرة الجائزة"),
    ("BEST PIE", "melhor torta", "mejor pastel", "meilleure tarte", "pinakamasarap na pie", "bánh ngon nhất", "最佳馅饼", "최고의 파이", "лучший пирог", "أفضل فطيرة"),
    ("SmallTown", "Cidade Pequena", "Pueblo Chico", "Petite Ville", "Maliit na Bayan", "Thị trấn nhỏ", "小镇", "작은 마을", "Маленький город", "بلدة صغيرة"),
    ("BIGHEART", "coração grande", "gran corazón", "grand cœur", "malaking puso", "trái tim lớn", "大爱", "큰 마음", "большое сердце", "قلب كبير"),
    ("BARBER", "barbearia", "barbería", "barbier", "barbero", "cắt tóc", "理发店", "이발소", "парикмахерская", "حلاق"),
    ("Hardware", "Ferragens", "Ferretería", "Quincaillerie", "Hardware", "Ngũ kim", "五金店", "철물점", "Хозтовары", "أدوات"),
    ("SODA FOUNTAIN", "sorveteria", "fuente de soda", "bar à soda", "soda fountain", "quầy soda", "汽水店", "소다 가게", "газировка", "مشروبات غازية"),
    ("Bakery", "Padaria", "Panadería", "Boulangerie", "Panaderya", "Tiệm bánh", "面包店", "빵집", "Пекарня", "مخبز"),
    ("Drive-In", "Drive-In", "Autocinema", "Ciné-parc", "Drive-In", "Rạp ô tô", "汽车影院", "자동차 극장", "Автокино", "سينما السيارات"),
    ("DOUBLE FEATURE TONIGHT", "sessão dupla hoje", "función doble esta noche", "double programme ce soir", "doble palabas ngayong gabi",
     "chiếu hai phim tối nay", "今晚双片连映", "오늘 밤 동시 상영", "сегодня два фильма", "عرض مزدوج الليلة"),
])
TITLE = {"land-of-the-free": ["LandoftheFree"], "county-fair": ["CountyFair"], "small-town-big-heart": ["SmallTown", "BIGHEART"], "drive-in-tonight": ["Drive-In"]}
