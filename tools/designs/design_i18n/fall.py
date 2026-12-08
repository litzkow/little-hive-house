"""Fall."""
from design_i18n import make, more, rows

T = make([
    ("pumpkin spice", "abóbora e canela", "calabaza y canela", "potiron épicé", "pumpkin spice", "bí ngô quế", "南瓜香料", "호박 스파이스", "тыква с пряностями", "قرفة ويقطين"),
    ("& EVERYTHING", "& tudo de", "& todo lo", "& tout ce qui est", "& lahat ng", "& mọi điều", "& 一切", "& 모든 게", "& всё самое", "وكل ما هو"),
    ("NICE", "bom", "bueno", "bon", "masarap", "ngọt ngào", "美好", "좋아", "лучшее", "جميل"),
    ("falling", "caidinho", "enamorándome", "je craque", "nahuhulog", "phải lòng", "爱上", "너에게", "влюбляюсь", "أقع"),
    ("FOR YOU", "por você", "de ti", "pour toi", "sa iyo", "cậu mất rồi", "你了", "빠졌어", "в тебя", "في حبك"),
    ("hello", "olá", "hola", "bonjour", "hello", "chào", "你好", "안녕", "привет,", "مرحبًا"),
    ("FALL", "outono", "otoño", "automne", "taglagas", "mùa thu", "秋天", "가을", "осень", "الخريف"),
    ("SEPT · OCT · NOV", "set · out · nov", "sept · oct · nov", "sept · oct · nov", "set · okt · nob", "th9 · th10 · th11", "九月 · 十月 · 十一月",
     "9월 · 10월 · 11월", "сен · окт · ноя", "سبتمبر · أكتوبر · نوفمبر"),
    ("pumpkin", "plantação", "huerto", "champ", "taniman", "vườn", "南瓜", "호박", "тыквенная", "حقل"),
    ("PATCH", "de abóboras", "de calabazas", "de citrouilles", "ng kalabasa", "bí ngô", "田", "밭", "грядка", "اليقطين"),
    ("SWEATER", "clima de", "clima de", "temps", "panahon", "trời", "毛衣", "스웨터", "погода", "طقس"),
    ("weather", "suéter", "suéter", "à pull", "ng sweater", "mặc áo len", "天气", "날씨", "для свитера", "الكنزات"),
    ("happyfall,", "feliz outono,", "feliz otoño,", "bel automne", "maligayang taglagas,", "thu vui vẻ", "秋天快乐", "행복한 가을", "счастливой осени,", "خريف سعيد"),
    ("Y'ALL", "pessoal", "a todos", "à tous", "sa lahat", "nhé", "各位", "보내요", "всем", "للجميع"),
    ("LEAFME", "me deixa", "déjame", "laisse-moi", "hayaan mo", "để tôi", "别", "날 좀", "оставь меня", "اتركني"),
    ("alone", "em paz", "en paz", "tranquille", "ako", "yên", "烦我", "내버려 둬", "в покое", "وشأني"),
    ("takethe", "pegue o", "toma la", "prends la", "dumaan sa", "đi đường", "走一条", "경치 좋은", "выбери", "خذ"),
    ("SCENICROUTE", "caminho bonito", "ruta panorámica", "route panoramique", "magandang ruta", "ngắm cảnh", "风景路", "길로 가요", "живописный путь", "الطريق الجميل"),
    ("give thanks", "dê graças", "da gracias", "rendons grâce", "magpasalamat", "tạ ơn", "感恩", "감사해요", "благодарим", "اشكروا"),
    ("HAPPY THANKSGIVING", "feliz dia de ação de graças", "feliz día de acción de gracias", "joyeux thanksgiving", "maligayang thanksgiving",
     "lễ tạ ơn vui vẻ", "感恩节快乐", "행복한 추수감사절", "с днём благодарения", "عيد شكر سعيد"),
])
TITLE = {"pumpkin-spice-classic": ["pumpkin spice", "& EVERYTHING", "NICE"], "falling-for-you-classic": ["falling", "FOR YOU"],
         "hello-fall": ["hello", "FALL"], "pumpkin-patch": ["pumpkin", "PATCH"], "sweater-weather": ["SWEATER", "weather"],
         "happy-fall-yall": ["happyfall,", "Y'ALL"], "leaf-me-alone": ["LEAFME", "alone"], "scenic-route": ["takethe", "SCENICROUTE"],
         "give-thanks": ["give thanks"]}

# ---- the designs behind "See more"
more(T, """
whooo | quem | ¿quién | qui | sino'ng | ai | 谁 | 누가 | кто | مَن
LOVESFALL? | ama o outono? | ama el otoño? | aime l'automne ? | mahilig sa taglagas? | yêu mùa thu? | 爱秋天？ | 가을을 사랑해? | любит осень? | يحب الخريف؟
gather | reunidos | reunidos | tous | sama-sama | quây quần | 相聚 | 함께 | вместе | معًا
TOGETHER | juntos | juntos | ensemble | tayo | bên nhau | 一起 | 모여요 | соберёмся | نجتمع
HARVEST | colheita | cosecha | récolte | ani | mùa gặt | 丰收 | 수확 | урожай | الحصاد
gather & give thanks | reúna e agradeça | reúnete y da gracias | rassemblez-vous et rendez grâce | magtipon at magpasalamat | quây quần và tạ ơn | 相聚感恩 | 모여서 감사해요 | соберитесь и благодарите | اجتمعوا واشكروا
saveroom | guarde espaço | guarda espacio | garde de la place | magtira ng puwang | chừa bụng | 留点肚子 | 배 남겨 둬 | оставь место | اترك مكانًا
FORPIE | para a torta | para el pastel | pour la tarte | para sa pie | ăn bánh | 吃派 | 파이 먹게 | для пирога | للفطيرة
autumn leaves | folhas de outono | hojas de otoño | feuilles d'automne | dahon ng taglagas | lá mùa thu | 秋叶 | 가을 낙엽 | осенние листья | أوراق الخريف
& PUMPKINS | & abóboras | & calabazas | & citrouilles | & kalabasa | & bí ngô | & 南瓜 | & 호박 | & тыквы | واليقطين
please | por favor | por favor | s'il vous plaît | pakiusap | nhé | 拜托啦 | 주세요 | пожалуйста | من فضلك
CIDERMILL | moinho de sidra | molino de sidra | cidrerie | gilingan ng cider | xưởng rượu táo | 苹果酒坊 | 사과주 방앗간 | сидровая мельница | معصرة التفاح
APPLE CIDER & DONUTS | sidra de maçã & donuts | sidra de manzana y donas | cidre de pomme & beignets | apple cider at donut | nước táo & bánh donut | 苹果汁和甜甜圈 | 사과주와 도넛 | сидр и пончики | عصير التفاح والدونات
freshpressed | prensada na hora | recién prensada | pressé du jour | bagong piga | ép tươi | 现榨 | 갓 짜낸 | свежевыжатый | معصور طازجًا
forage | colha | recolecta | cueille | mamitas | hái lượm | 采集 | 채집 | собирай | اقطف
WANDER · GATHER · SAVOR | passeie · colha · saboreie | pasea · recoge · saborea | flâne · cueille · savoure | gumala · mamitas · namnamin | dạo · hái · thưởng thức | 漫步 · 采集 · 品尝 | 걷고 · 모으고 · 맛보기 | гуляй · собирай · смакуй | تجوّل · اجمع · تذوّق
stick | fica | quédate | reste | dumikit | ở bên | 一直 | 내 곁에 | держись | ابقَ
WITH ME | comigo | conmigo | avec moi | sa akin | tớ nhé | 陪着我 | 있어 줘 | рядом | معي
FARMERSMARKET | feira | mercado | marché | palengke | chợ nông sản | 农夫市集 | 농산물 시장 | фермерский рынок | سوق المزارعين
FRESH · LOCAL · SEASONAL | fresco · local · da estação | fresco · local · de temporada | frais · local · de saison | sariwa · lokal · napapanahon | tươi · địa phương · theo mùa | 新鲜 · 本地 · 当季 | 신선 · 로컬 · 제철 | свежее · местное · сезонное | طازج · محلي · موسمي
oh my | ai meu | ¡ay, mi | oh mon | naku, | ôi | 我的 | 오 마이 | ой, мама | يا
GOURD! | deus! | dios! | dieu ! | diyos ko! | trời! | 天啊！ | 갓! | дорогая! | إلهي!
APPLE PICKING | colheita de maçãs | cosecha de manzanas | cueillette de pommes | pamimitas ng mansanas | hái táo | 摘苹果 | 사과 따기 | сбор яблок | قطف التفاح
FRESH FROM THE ORCHARD | fresquinhas do pomar | recién del huerto | tout droit du verger | sariwa mula sa taniman | tươi từ vườn | 果园直送 | 과수원에서 갓 딴 | прямо из сада | طازج من البستان
AUTUMN | o outono | el otoño | l'automne | ang taglagas | mùa thu | 秋天 | 가을이 | осень | الخريف
is calling | está chamando | está llamando | appelle | ay tumatawag | đang gọi | 在召唤 | 부른다 | зовёт | ينادي
pumpkinspice | abóbora e canela | calabaza y canela | potiron épicé | pumpkin spice | bí ngô quế | 南瓜香料 | 호박 스파이스 | тыква с пряностями | قرفة ويقطين
&EVERYTHINGNICE | & tudo de bom | & todo lo bueno | & tout ce qui est bon | & lahat ng masarap | & mọi điều ngọt ngào | & 一切美好 | & 모든 좋은 것 | & всё самое лучшее | وكل ما هو جميل
PICK YOUR OWN | colha você mesmo | recoge tú mismo | cueillette libre | pumitas ka mismo | tự tay hái | 自己采摘 | 직접 따세요 | собери сам | اقطف بنفسك
PUMPKINS | abóboras | calabazas | citrouilles | kalabasa | bí ngô | 南瓜 | 호박 | тыквы | يقطين
APPLES | maçãs | manzanas | pommes | mansanas | táo | 苹果 | 사과 | яблоки | تفاح
misty | manhãs | mañanas | matins | maulap na | buổi sáng | 雾蒙蒙的 | 안개 낀 | туманные | صباحات
MORNINGS | de névoa | de niebla | brumeux | umaga | sương mù | 早晨 | 아침 | утра | ضبابية
SUNFLOWER | campos de | campos de | champs de | bukid ng | cánh đồng | 向日葵 | 해바라기 | подсолнуховые | حقول
FIELDS | girassóis | girasoles | tournesols | mirasol | hướng dương | 花田 | 들판 | поля | عباد الشمس
GOLDEN HOUR · EARLY FALL | hora dourada · início do outono | hora dorada · inicio del otoño | heure dorée · début d'automne | golden hour · simula ng taglagas | giờ vàng · đầu thu | 黄金时刻 · 初秋 | 골든아워 · 초가을 | золотой час · ранняя осень | الساعة الذهبية · بداية الخريف
rainy days | dias de chuva | días de lluvia | jours de pluie | maulang araw | ngày mưa | 雨天 | 비 오는 날 | дождливые дни | أيام ممطرة
& GOOD BOOKS | & bons livros | & buenos libros | & bons livres | & magagandang libro | & sách hay | & 好书 | & 좋은 책 | & хорошие книги | وكتب جيدة
BOOTS | botas | botas | bottes | bota | bốt | 靴子 | 부츠 | сапоги | أحذية
& blankets | & cobertores | & mantas | & plaids | & kumot | & chăn ấm | & 毛毯 | & 담요 | & пледы | وبطانيات
""")
D = {
    "cozy-season": make(rows("""
cozy | temporada | temporada | saison | panahon ng | mùa | 温馨 | 포근한 | уютный | موسم
SEASON | aconchegante | acogedora | cocooning | ginhawa | ấm áp | 季节 | 계절 | сезон | الدفء
""")),
    "cat-nap-season": make(rows("""
catnap | temporada de | temporada de | saison de la | panahon ng | mùa | 猫咪 | 낮잠 | сезон | موسم
SEASON | soneca | siesta | sieste | idlip | ngủ trưa | 午睡季 | 계절 | дремоты | القيلولة
""")),
    "scarf-season": make(rows("""
SCARF | temporada | temporada | saison | panahon ng | mùa | 围巾 | 목도리 | сезон | موسم
season | de cachecol | de bufandas | des écharpes | bandana | khăn choàng | 季节 | 계절 | шарфов | الأوشحة
""")),
    "harvest-moon": make([("HARVEST", "lua da", "luna de", "lune des", "buwan ng", "trăng", "丰收", "추수", "урожайная", "قمر"),
                           ("moon", "colheita", "cosecha", "moissons", "ani", "mùa gặt", "之月", "달", "луна", "الحصاد")])}
TITLE.update({"cozy-season": ["cozy", "SEASON"], "harvest": ["HARVEST"], "harvest-moon": ["HARVEST", "moon"], "oh-my-gourd": ["oh my", "GOURD!"],
              "apple-picking": ["APPLE PICKING"], "autumn-is-calling": ["AUTUMN", "is calling"], "rainy-days-good-books": ["rainy days", "& GOOD BOOKS"],
              "gather-together": ["gather", "TOGETHER"]})


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
cat-nap-season | Temporada de soneca | Temporada de siesta | La saison des siestes | Panahon ng idlip | Mùa ngủ trưa | 午睡季节 | 낮잠 시즌 | Сезон дрёмы | موسم القيلولة
autumn-leaves-pumpkins-please | Folhas de outono e abóboras, por favor | Hojas de otoño y calabazas, por favor | Feuilles d'automne et citrouilles, s'il vous plaît | Mga dahon ng taglagas at kalabasa, pakiusap | Lá thu và bí ngô, làm ơn | 秋叶和南瓜，拜托 | 가을 낙엽과 호박 주세요 | Осенние листья и тыквы, пожалуйста | أوراق الخريف واليقطين من فضلك
farmers-market | Feira do produtor | Mercado de agricultores | Marché fermier | Palengke ng magsasaka | Chợ nông sản | 农夫市集 | 파머스 마켓 | Фермерский рынок | سوق المزارعين
falling-for-you | Caidinho por você | Enamorándome de ti | Je craque pour toi | Nahuhulog ako sa iyo | Đổ gục vì em | 为你倾心 | 너에게 빠졌어 | Влюбляюсь в тебя | أقع في حبك
misty-mornings | Manhãs de neblina | Mañanas de niebla | Matins brumeux | Maulap na umaga | Buổi sáng sương mù | 薄雾清晨 | 안개 낀 아침 | Туманные утра | صباحات ضبابية
sunflower-fields | Campos de girassóis | Campos de girasoles | Champs de tournesols | Bukid ng mirasol | Cánh đồng hướng dương | 向日葵花田 | 해바라기 들판 | Поля подсолнухов | حقول دوار الشمس
boots-and-blankets | Botas e cobertores | Botas y mantas | Bottes et plaids | Bota at kumot | Ủng và chăn ấm | 靴子和毛毯 | 부츠와 담요 | Сапоги и пледы | أحذية وبطانيات
""")
