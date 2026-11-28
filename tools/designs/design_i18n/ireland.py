"""Ireland: the Irish (céad míle fáilte, sláinte, a stór mo chroí) and the Irish-English sayings stay; the lines that
explain them, and the old blessing, are in each language."""
from design_i18n import make, more

T = make([
    ("A HUNDRED THOUSAND WELCOMES", "cem mil boas-vindas", "cien mil bienvenidas", "cent mille bienvenues", "sandaang libong pagsalubong", "trăm nghìn lời chào đón",
     "十万个欢迎", "십만 번의 환영", "сто тысяч приветствий", "مئة ألف ترحيب"),
    ("TO YOUR HEALTH", "à sua saúde", "a tu salud", "à ta santé", "sa iyong kalusugan", "chúc sức khỏe", "祝你健康", "건강을 위하여", "за твоё здоровье", "في صحتك"),
    ("Maytheroad", "Que o caminho", "Que el camino", "Que la route", "Nawa'y ang daan", "Mong con đường", "愿道路", "길이 너를", "Пусть дорога", "ليتقدّم الطريق"),
    ("risetomeetyou", "venha ao seu encontro", "salga a tu encuentro", "vienne à ta rencontre", "ay sumalubong sa iyo", "đón bước chân bạn", "迎你而来",
     "맞이하러 오기를", "выйдет тебе навстречу", "للقائك"),
    ("MAY THE WIND BE ALWAYS AT YOUR BACK", "e o vento sempre sopre a seu favor", "y que el viento siempre sople a tu espalda",
     "et que le vent soit toujours dans ton dos", "at ang hangin ay laging nasa likod mo", "và gió luôn thổi sau lưng bạn", "愿风永远在你身后",
     "바람이 늘 네 등 뒤에서 불기를", "и ветер всегда дует в спину", "والريح دائمًا خلفك"),
    ("COME IN, SIT DOWN", "entra, senta aí", "pasa, siéntate", "entre, assieds-toi", "pasok, upo ka", "vào đây, ngồi đi", "进来坐吧", "들어와서 앉아", "заходи, садись",
     "تفضّل، اجلس"),
    ("LOVE · LOYALTY · FRIENDSHIP", "amor · lealdade · amizade", "amor · lealtad · amistad", "amour · loyauté · amitié", "pag-ibig · katapatan · pagkakaibigan",
     "tình yêu · lòng trung thành · tình bạn", "爱 · 忠诚 · 友谊", "사랑 · 충성 · 우정", "любовь · верность · дружба", "حب · وفاء · صداقة"),
    ("AND A POT OF TEA", "e um bule de chá", "y una tetera", "et une théière", "at isang tsarera ng tsaa", "và một ấm trà", "和一壶茶", "그리고 차 한 주전자",
     "и чайник чая", "وإبريق شاي"),
])
TITLE = {"may-the-road-rise": ["Maytheroad", "risetomeetyou"]}

# ---- the designs behind "See more" (the Irish and the Irish-English sayings stay)
more(T, """
NOBODY LEAVES HUNGRY | NINGUÉM SAI COM FOME | NADIE SE VA CON HAMBRE | PERSONNE NE REPART LE VENTRE VIDE | WALANG UUWING GUTOM | KHÔNG AI RA VỀ VỚI BỤNG ĐÓI | 没人饿着离开 | 아무도 배고프게 돌아가지 않아 | НИКТО НЕ УХОДИТ ГОЛОДНЫМ | لا أحد يغادر جائعًا
RUSH HOUR ON THE BOREEN | HORA DO RUSH NA ESTRADINHA | HORA PUNTA EN EL CAMINITO | HEURE DE POINTE SUR LE CHEMIN | RUSH HOUR SA MAKITID NA DAAN | GIỜ CAO ĐIỂM TRÊN ĐƯỜNG LÀNG | 乡间小路的高峰期 | 시골길 출근 시간 | ЧАС ПИК НА ПРОСЁЛКЕ | ساعة الذروة على الدرب الريفي
WRAP UP WARM, PET | AGASALHE-SE, QUERIDO | ABRÍGATE BIEN, CARIÑO | COUVRE-TOI BIEN, MON CŒUR | MAGBALOT KA NANG MAINIT, IROG | MẶC ẤM VÀO NHÉ, CƯNG | 穿暖和点，亲爱的 | 따뜻하게 입어, 얘야 | ОДЕВАЙСЯ ТЕПЛЕЕ, ДОРОГОЙ | تدفّأ جيدًا يا عزيزي
ISLAND OF SAINTS AND SCHOLARS | ILHA DE SANTOS E SÁBIOS | ISLA DE SANTOS Y SABIOS | ÎLE DES SAINTS ET DES SAVANTS | ISLA NG MGA SANTO AT PANTAS | HÒN ĐẢO CỦA THÁNH NHÂN VÀ HỌC GIẢ | 圣人与学者之岛 | 성인과 학자의 섬 | ОСТРОВ СВЯТЫХ И МУДРЕЦОВ | جزيرة القديسين والعلماء
Galway | Galway | Galway | Galway | Galway | Galway | 戈尔韦 | 골웨이 | Голуэй | غالواي
GAILLIMH · CITY OF THE TRIBES | GAILLIMH · CIDADE DAS TRIBOS | GAILLIMH · CIUDAD DE LAS TRIBUS | GAILLIMH · CITÉ DES TRIBUS | GAILLIMH · LUNGSOD NG MGA ANGKAN | GAILLIMH · THÀNH PHỐ CỦA CÁC BỘ TỘC | GAILLIMH · 部落之城 | GAILLIMH · 부족들의 도시 | GAILLIMH · ГОРОД ПЛЕМЁН | غيلم · مدينة القبائل
HAPPY ST. PATRICK'S DAY · 17 MARCH | FELIZ DIA DE SÃO PATRÍCIO · 17 DE MARÇO | FELIZ DÍA DE SAN PATRICIO · 17 DE MARZO | JOYEUSE SAINT-PATRICK · 17 MARS | MALIGAYANG ARAW NI SAN PATRICIO · 17 MARSO | MỪNG NGÀY THÁNH PATRICK · 17 THÁNG 3 | 圣帕特里克节快乐 · 3月17日 | 성 패트릭의 날 · 3월 17일 | С ДНЁМ СВЯТОГО ПАТРИКА · 17 МАРТА | عيد القديس باتريك سعيد · 17 مارس
WHEN ROBINS APPEAR, LOVED ONES ARE NEAR | QUANDO OS PISCOS APARECEM, QUEM AMAMOS ESTÁ PERTO | CUANDO APARECEN LOS PETIRROJOS, LOS SERES QUERIDOS ESTÁN CERCA | QUAND LES ROUGES-GORGES APPARAISSENT, NOS DISPARUS SONT TOUT PRÈS | KAPAG LUMITAW ANG ROBIN, MALAPIT ANG MGA MAHAL NATIN | KHI CHIM CỔ ĐỎ XUẤT HIỆN, NGƯỜI THƯƠNG Ở GẦN | 知更鸟出现时，挚爱就在身边 | 울새가 보이면 사랑하는 이가 곁에 있다 | КОГДА ПРИЛЕТАЮТ МАЛИНОВКИ, РОДНЫЕ РЯДОМ | حين يظهر أبو الحناء، يكون الأحبة قريبين
THE SHAMROCK | O TREVO | EL TRÉBOL | LE TRÈFLE | ANG SHAMROCK | CỎ BA LÁ | 三叶草 | 토끼풀 | ТРИЛИСТНИК | النفل
A PROPER SUNDAY FRY | UM CAFÉ DA MANHÃ DE DOMINGO DE VERDADE | UN DESAYUNO DE DOMINGO COMO DIOS MANDA | UN VRAI BRUNCH DU DIMANCHE | TOTOONG ALMUSAL NG LINGGO | BỮA SÁNG CHỦ NHẬT ĐÚNG ĐIỆU | 地道的周日早餐 | 제대로 된 일요일 아침 | НАСТОЯЩИЙ ВОСКРЕСНЫЙ ЗАВТРАК | فطور أحد حقيقي
TUNES, TEA & GOOD COMPANY | MÚSICA, CHÁ E BOA COMPANHIA | MÚSICA, TÉ Y BUENA COMPAÑÍA | MUSIQUE, THÉ ET BONNE COMPAGNIE | MUSIKA, TSAA AT MABUTING SAMAHAN | NHẠC, TRÀ & BẠN HIỀN | 音乐、茶与好友 | 음악, 차, 그리고 좋은 사람들 | МУЗЫКА, ЧАЙ И ХОРОШАЯ КОМПАНИЯ | موسيقى وشاي وصحبة طيبة
THE IRISH HARP | A HARPA IRLANDESA | EL ARPA IRLANDESA | LA HARPE IRLANDAISE | ANG IRISH NA ALPA | ĐÀN HẠC IRELAND | 爱尔兰竖琴 | 아일랜드 하프 | ИРЛАНДСКАЯ АРФА | القيثارة الأيرلندية
THANK YOU, FROM THE HEART | OBRIGADO, DE CORAÇÃO | GRACIAS, DE CORAZÓN | MERCI, DU FOND DU CŒUR | SALAMAT, MULA SA PUSO | CẢM ƠN TỪ TẬN ĐÁY LÒNG | 衷心感谢 | 진심으로 고마워요 | СПАСИБО ОТ ВСЕГО СЕРДЦА | شكرًا من القلب
A CANDLE TO LIGHT THE WAY HOME | UMA VELA PARA ILUMINAR O CAMINHO DE CASA | UNA VELA PARA ALUMBRAR EL CAMINO A CASA | UNE BOUGIE POUR ÉCLAIRER LE CHEMIN DU RETOUR | ISANG KANDILA PARA ILAWAN ANG DAAN PAUWI | NGỌN NẾN SOI ĐƯỜNG VỀ NHÀ | 一支蜡烛照亮回家路 | 집으로 오는 길을 밝히는 촛불 | СВЕЧА, ЧТОБЫ ОСВЕТИТЬ ДОРОГУ ДОМОЙ | شمعة تضيء طريق العودة
WHERE HALLOWEEN BEGAN | ONDE O HALLOWEEN COMEÇOU | DONDE NACIÓ HALLOWEEN | LÀ OÙ HALLOWEEN EST NÉ | KUNG SAAN NAGSIMULA ANG HALLOWEEN | NƠI HALLOWEEN BẮT ĐẦU | 万圣节的起源 | 핼러윈이 시작된 곳 | ГДЕ НАЧАЛСЯ ХЭЛЛОУИН | حيث بدأ الهالوين
PONY OF THE WILD WEST | PÔNEI DO OESTE SELVAGEM | PONI DEL OESTE SALVAJE | PONEY DE L'OUEST SAUVAGE | PONY NG MAILAP NA KANLURAN | NGỰA PONY MIỀN TÂY HOANG DÃ | 狂野西部的小马 | 거친 서부의 조랑말 | ПОНИ ДИКОГО ЗАПАДА | مهر الغرب البري
Giant'sCauseway | Calçada dos Gigantes | Calzada del Gigante | Chaussée des Géants | Giant's Causeway | Con đường Người khổng lồ | 巨人堤道 | 자이언츠 코즈웨이 | Дорога гигантов | جسر العملاق
FRATERCULA ARCTICA · THE PUFFIN | FRATERCULA ARCTICA · O PAPAGAIO-DO-MAR | FRATERCULA ARCTICA · EL FRAILECILLO | FRATERCULA ARCTICA · LE MACAREUX | FRATERCULA ARCTICA · ANG PUFFIN | FRATERCULA ARCTICA · HẢI ÂU CỔ RỤT | FRATERCULA ARCTICA · 北极海鹦 | FRATERCULA ARCTICA · 퍼핀 | FRATERCULA ARCTICA · ТУПИК | FRATERCULA ARCTICA · البفن
AranIslands | Ilhas Aran | Islas de Aran | Îles d'Aran | Mga Isla ng Aran | Quần đảo Aran | 阿伦群岛 | 애런 제도 | Аранские острова | جزر آران
GET THE WASHING OUT! | BOTA A ROUPA PRA SECAR! | ¡A TENDER LA ROPA! | SORS LE LINGE ! | ISAMPAY NA ANG LABADA! | PHƠI ĐỒ THÔI! | 快把衣服拿出去晒！ | 빨래 널자! | ВЫВЕШИВАЙ БЕЛЬЁ! | انشر الغسيل!
TURF, HEATHER & BOG COTTON | TURFA, URZE E ALGODÃO-DO-BREJO | TURBA, BREZO Y ALGODÓN DE PANTANO | TOURBE, BRUYÈRE ET LINAIGRETTE | TURF, HEATHER AT BOG COTTON | THAN BÙN, THẠCH NAM & CỎ BÔNG | 泥炭、石楠与羊胡子草 | 토탄, 히스, 그리고 황새풀 | ТОРФ, ВЕРЕСК И ПУШИЦА | الخث والخلنج وقطن المستنقع
""")
