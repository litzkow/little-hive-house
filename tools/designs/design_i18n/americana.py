"""Americana."""
from design_i18n import make, more, rows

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

# ---- the designs behind "See more" (the DINER sign and the lemonade stand's letter blocks stay as they are)
more(T, """
DownontheFarm | Lá na Fazenda | En la Granja | À la ferme | Sa Bukid | Ở nông trại | 农场时光 | 농장에서 | На ферме | في المزرعة
FRESH EGGS · HAY · SWEET CORN | OVOS FRESCOS · FENO · MILHO DOCE | HUEVOS FRESCOS · HENO · ELOTE | ŒUFS FRAIS · FOIN · MAÏS DOUX | SARIWANG ITLOG · DAYAMI · MAIS | TRỨNG TƯƠI · CỎ KHÔ · BẮP NGỌT | 新鲜鸡蛋 · 干草 · 甜玉米 | 신선한 달걀 · 건초 · 스위트콘 | СВЕЖИЕ ЯЙЦА · СЕНО · КУКУРУЗА | بيض طازج · قش · ذرة حلوة
Root | Root | Root | Root | Root | Root | 沙士 | 루트 | Рут | روت
Beer | Beer | Beer | Beer | Beer | Beer | 雪糕 | 비어 | бир | بير
FLOAT | FLOAT | FLOAT | FLOAT | FLOAT | FLOAT | 漂浮 | 플로트 | ФЛОУТ | فلوت
TWO STRAWS, PLEASE | DOIS CANUDOS, POR FAVOR | DOS POPOTES, POR FAVOR | DEUX PAILLES, S'IL VOUS PLAÎT | DALAWANG STRAW, PAKI | HAI ỐNG HÚT NHÉ | 请给两根吸管 | 빨대 두 개 주세요 | ДВЕ ТРУБОЧКИ, ПОЖАЛУЙСТА | قشّتان من فضلك
Pie&Coffee | Torta & Café | Pay & Café | Tarte & Café | Pie & Kape | Bánh & Cà phê | 派与咖啡 | 파이 & 커피 | Пирог и кофе | فطيرة وقهوة
OPEN ALL NIGHT | ABERTO A NOITE TODA | ABIERTO TODA LA NOCHE | OUVERT TOUTE LA NUIT | BUKAS BUONG GABI | MỞ CỬA SUỐT ĐÊM | 通宵营业 | 밤새 영업 | ОТКРЫТО ВСЮ НОЧЬ | مفتوح طوال الليل
AS AMERICAN AS | TÃO AMERICANO QUANTO | TAN AMERICANO COMO | AUSSI AMÉRICAIN QUE | KASING-AMERIKANO NG | MỸ NHƯ |  | 미국 그 자체 | АМЕРИКАНСКИЙ, КАК | أمريكي مثل
applepie | torta de maçã | el pay de manzana | la tarte aux pommes | apple pie | bánh táo | 苹果派 | 애플파이 | яблочный пирог | فطيرة التفاح
FRESH FROM THE OVEN | SAINDO DO FORNO | RECIÉN SALIDO DEL HORNO | TOUT JUSTE SORTI DU FOUR | BAGONG LUTO MULA SA OVEN | VỪA RA LÒ | 新鲜出炉 | 갓 구운 | ПРЯМО ИЗ ДУХОВКИ | طازجة من الفرن
Home | Lar | Hogar | Foyer | Tahanan | Nhà | 家 | 즐거운 | Дом, | البيت
Sweet Home | Doce Lar | Dulce Hogar | doux foyer | Matamis na Tahanan | Tổ ấm ngọt ngào | 甜蜜的家 | 나의 집 | милый дом | البيت الحلو
BLESS THIS HOUSE | ABENÇOE ESTE LAR | BENDICE ESTE HOGAR | BÉNIS CETTE MAISON | PAGPALAIN ANG TAHANANG ITO | XIN CHÚC LÀNH NGÔI NHÀ NÀY | 愿此家蒙福 | 이 집에 축복을 | БЛАГОСЛОВИ ЭТОТ ДОМ | بارك هذا البيت
SCHOOL BUS | ÔNIBUS ESCOLAR | AUTOBÚS ESCOLAR | BUS SCOLAIRE | SCHOOL BUS | XE BUÝT TRƯỜNG | 校车 | 스쿨버스 | ШКОЛЬНЫЙ АВТОБУС | حافلة مدرسية
STOP | PARE | ALTO | STOP | HINTO | DỪNG | 停 | 정지 | СТОП | قف
SchoolDays | Tempos de Escola | Días de Escuela | Jours d'école | Araw sa Paaralan | Ngày đến trường | 校园时光 | 학창 시절 | Школьные дни | أيام المدرسة
DON'T MISS THE BUS! | NÃO PERCA O ÔNIBUS! | ¡NO PIERDAS EL AUTOBÚS! | NE RATE PAS LE BUS ! | HUWAG MAIWAN NG BUS! | ĐỪNG LỠ XE BUÝT NHÉ! | 别错过校车！ | 버스 놓치지 마! | НЕ ОПОЗДАЙ НА АВТОБУС! | لا تفوّت الحافلة!
HOT | AMENDOIM | CACAHUATES | CACAHUÈTES | MAINIT NA | ĐẬU PHỘNG | 热 | 따끈한 | ГОРЯЧИЙ | فول سوداني
PEANUTS | QUENTINHO | CALIENTES | CHAUDES | MANI | NÓNG | 花生 | 땅콩 | АРАХИС | ساخن
ADMIT ONE | ENTRADA INDIVIDUAL | ADMITE UNO | ENTRÉE UNIQUE | ISANG TAO | VÉ MỘT NGƯỜI | 单人票 | 1인 입장 | ВХОД ДЛЯ ОДНОГО | تذكرة لشخص واحد
BLEACHERS · ROW 9 | ARQUIBANCADA · FILA 9 | GRADAS · FILA 9 | GRADINS · RANG 9 | BLEACHERS · HANAY 9 | KHÁN ĐÀI · HÀNG 9 | 露天看台 · 第9排 | 외야석 · 9열 | ТРИБУНА · РЯД 9 | المدرجات · الصف 9
Takemeouttothe | Me leve ao | Llévame al | Emmène-moi au | Isama mo ako sa | Đưa tôi đến | 带我去 | 나를 데려가 줘 | Своди меня на | خذني إلى
BALLGAME | JOGO | PARTIDO | MATCH | LARO | TRẬN BÓNG | 看球赛 | 야구장에 | БЕЙСБОЛ | المباراة
GAS · EATS | GASOLINA · COMIDA | GASOLINA · COMIDA | ESSENCE · REPAS | GASOLINA · KAINAN | XĂNG · ĐỒ ĂN | 加油 · 餐饮 | 주유 · 식당 | БЕНЗИН · ЕДА | وقود · طعام
NEXT EXIT | PRÓXIMA SAÍDA | PRÓXIMA SALIDA | PROCHAINE SORTIE | SUSUNOD NA LABASAN | LỐI RA TIẾP THEO | 下一出口 | 다음 출구 | СЛЕДУЮЩИЙ СЪЕЗД | المخرج التالي
theMotherRoad | a Estrada-Mãe | la Carretera Madre | la Route mère | ang Inang Daan | Con đường Mẹ | 母亲之路 | 마더 로드 | Мать дорог | الطريق الأم
CHICAGO TO THE PACIFIC | DE CHICAGO AO PACÍFICO | DE CHICAGO AL PACÍFICO | DE CHICAGO AU PACIFIQUE | MULA CHICAGO HANGGANG PASIPIKO | TỪ CHICAGO ĐẾN THÁI BÌNH DƯƠNG | 从芝加哥到太平洋 | 시카고에서 태평양까지 | ОТ ЧИКАГО ДО ТИХОГО ОКЕАНА | من شيكاغو إلى المحيط الهادئ
FourthofJuly | 4 de Julho | 4 de Julio | 4 Juillet | Ika-4 ng Hulyo | Ngày 4 tháng 7 | 七月四日 | 7월 4일 | 4 июля | الرابع من يوليو
HAPPY BIRTHDAY, AMERICA | FELIZ ANIVERSÁRIO, AMÉRICA | FELIZ CUMPLEAÑOS, AMÉRICA | JOYEUX ANNIVERSAIRE, L'AMÉRIQUE | MALIGAYANG KAARAWAN, AMERIKA | CHÚC MỪNG SINH NHẬT, NƯỚC MỸ | 美国，生日快乐 | 생일 축하해, 미국 | С ДНЁМ РОЖДЕНИЯ, АМЕРИКА | عيد ميلاد سعيد يا أمريكا
DeepDish | Pizza Funda | Pizza Gruesa | Pizza épaisse | Deep Dish | Pizza đế dày | 深盘披萨 | 딥디쉬 | Дип-диш | ديب ديش
CHICAGO STYLE | ESTILO CHICAGO | ESTILO CHICAGO | À LA CHICAGO | ESTILONG CHICAGO | KIỂU CHICAGO | 芝加哥风味 | 시카고 스타일 | ПО-ЧИКАГСКИ | على طريقة شيكاغو
ShortStack | Pilha de Panquecas | Torre de Hot Cakes | Pile de pancakes | Patong ng Pancake | Chồng bánh kếp | 一叠松饼 | 팬케이크 한 접시 | Стопка блинчиков | كومة فطائر
EXTRA SYRUP, HON | CALDA EXTRA, QUERIDA | MIEL EXTRA, CORAZÓN | SIROP EN PLUS, MON CHOU | DAGDAG NA SYRUP, MAHAL | THÊM SI-RÔ NHÉ, CƯNG | 多加糖浆，亲爱的 | 시럽 듬뿍요, 자기 | ПОБОЛЬШЕ СИРОПА, ДОРОГУША | شراب إضافي يا عزيزي
Homeforthe | Em casa para | En casa para | À la maison pour | Uuwi para sa | Về nhà | 回家 | 집에서 보내는 | Дома | في البيت
Holidays | as Festas | las Fiestas | les Fêtes | mga Pista | dịp lễ | 过节 | 연휴 | на праздники | للأعياد
Y'all | Gente, | Vengan | Revenez | Kayo, | Mọi người | 各位 | 여러분 | Ребята, | يا جماعة
COME BACK NOW | VOLTEM SEMPRE | VUELVAN PRONTO | VITE NOUS VOIR | BALIK KAYO | NHỚ QUAY LẠI NHÉ | 常回来哦 | 또 오세요 | ПРИЕЗЖАЙТЕ ЕЩЁ | عودوا مجددًا
YA HEAR? | OUVIRAM? | ¿OYERON? | HEIN ? | HA? | NGHE CHƯA? | 听见没？ | 알겠죠? | СЛЫШИТЕ? | سمعتم؟
S'mores | S'mores | S'mores | S'mores | S'mores | S'mores | 烤棉花糖夹心饼 | 스모어 | Смор | سمورز
BY THE CAMPFIRE | NA FOGUEIRA | JUNTO A LA FOGATA | AU COIN DU FEU | SA TABI NG SIGA | BÊN LỬA TRẠI | 篝火旁 | 모닥불 옆에서 | У КОСТРА | بجانب نار المخيم
Heartland | Coração da América | Corazón de América | Cœur de l'Amérique | Puso ng Amerika | Trái tim nước Mỹ | 美国腹地 | 하트랜드 | Сердце Америки | قلب أمريكا
KNEE-HIGH BY THE FOURTH OF JULY | NA ALTURA DO JOELHO EM 4 DE JULHO | A LA RODILLA PARA EL 4 DE JULIO | À HAUTEUR DE GENOU LE 4 JUILLET | HANGGANG TUHOD SA IKA-4 NG HULYO | CAO NGANG GỐI NGÀY 4 THÁNG 7 | 七月四日，玉米及膝 | 7월 4일엔 무릎 높이 | ПО КОЛЕНО К 4 ИЮЛЯ | بارتفاع الركبة في الرابع من يوليو
BIRDS OF AMERICA · No. 1 | AVES DA AMÉRICA · Nº 1 | AVES DE AMÉRICA · N.º 1 | OISEAUX D'AMÉRIQUE · N° 1 | MGA IBON NG AMERIKA · BLG. 1 | CHIM CHÓC NƯỚC MỸ · SỐ 1 | 美洲鸟类 · 第1号 | 아메리카의 새 · 제1호 | ПТИЦЫ АМЕРИКИ · № 1 | طيور أمريكا · رقم 1
BaldEagle | Águia-Americana | Águila Calva | Pygargue à tête blanche | Kalbong Agila | Đại bàng đầu trắng | 白头海雕 | 흰머리수리 | Белоголовый орлан | النسر الأصلع
GO! | VAI! | ¡VAMOS! | ALLEZ ! | SIGE! | TIẾN LÊN! | 加油！ | 가자! | ВПЕРЁД! | هيا!
FridayNight | Sexta à Noite | Viernes por la Noche | Vendredi soir | Biyernes ng Gabi | Tối thứ Sáu | 周五之夜 | 금요일 밤 | Пятничный вечер | ليلة الجمعة
UNDER THE LIGHTS | SOB OS REFLETORES | BAJO LAS LUCES | SOUS LES PROJECTEURS | SA ILALIM NG MGA ILAW | DƯỚI ÁNH ĐÈN | 灯光之下 | 조명 아래에서 | ПОД ПРОЖЕКТОРАМИ | تحت الأضواء
PasstheGravy | Passa o Molho | Pásame la Salsa | Passe la sauce | Paabot ng Gravy | Chuyền nước sốt nào | 递一下肉汁 | 그레이비 좀 줘 | Передай подливку | ناولني المرق
THANKSGIVING AT GRANDMA'S | AÇÃO DE GRAÇAS NA CASA DA VOVÓ | ACCIÓN DE GRACIAS CON LA ABUELA | THANKSGIVING CHEZ MAMIE | THANKSGIVING KINA LOLA | LỄ TẠ ƠN NHÀ BÀ | 在奶奶家过感恩节 | 할머니 댁 추수감사절 | ДЕНЬ БЛАГОДАРЕНИЯ У БАБУШКИ | عيد الشكر عند الجدة
WickedGood | Bom Demais | Buenísimo | Vachement bon | Sobrang Sarap | Ngon hết sẩy | 好吃到爆 | 끝내주게 맛있어 | Обалденно вкусно | لذيذ جدًا
MAINE LOBSTER ROLL | SANDUÍCHE DE LAGOSTA DO MAINE | ROLLO DE LANGOSTA DE MAINE | LOBSTER ROLL DU MAINE | LOBSTER ROLL NG MAINE | BÁNH MÌ TÔM HÙM MAINE | 缅因龙虾卷 | 메인 랍스터 롤 | РОЛЛ С ЛОБСТЕРОМ ИЗ МЭНА | لفافة لوبستر مين
SweetTea | Chá Doce | Té Dulce | Thé sucré | Matamis na Tsaa | Trà ngọt | 甜茶 | 스위트 티 | Сладкий чай | شاي حلو
ON THE FRONT PORCH | NA VARANDA | EN EL PORCHE | SUR LA VÉRANDA | SA BALKONAHE | TRÊN HIÊN NHÀ | 在前廊 | 현관 앞에서 | НА КРЫЛЬЦЕ | على الشرفة الأمامية
HOT DOGS | CACHORRO-QUENTE | HOT DOGS | HOT-DOGS | HOT DOG | XÚC XÍCH | 热狗 | 핫도그 | ХОТ-ДОГИ | هوت دوغ
PRETZELS · SODA | PRETZELS · REFRIGERANTE | PRETZELS · REFRESCO | BRETZELS · SODA | PRETZEL · SOFTDRINKS | BÁNH QUY XOẮN · NƯỚC NGỌT | 椒盐卷饼 · 汽水 | 프레첼 · 탄산음료 | ПРЕЦЕЛИ · ГАЗИРОВКА | بريتزل · مشروبات غازية
HotDog! | Cachorro-quente! | ¡Hot Dog! | Hot-dog ! | Hotdog! | Xúc xích! | 热狗来啦！ | 핫도그! | Хот-дог! | هوت دوغ!
ONE WITH EVERYTHING | UM COMPLETO | UNO CON TODO | UN AVEC TOUT | ISA, KUMPLETO | MỘT CÁI ĐỦ MÓN | 来一份全加的 | 다 넣어서 하나 | ОДИН СО ВСЕМ | واحد بكل الإضافات
No. 12 | Nº 12 | N.º 12 | N° 12 | Blg. 12 | Số 12 | 第12号 | 12호 | № 12 | رقم 12
LettersfromHome | Cartas de Casa | Cartas de Casa | Lettres de la maison | Liham mula sa Tahanan | Thư nhà | 家书 | 집에서 온 편지 | Письма из дома | رسائل من البيت
THE FLAG IS UP | A BANDEIRINHA ESTÁ LEVANTADA | LA BANDERITA ESTÁ ARRIBA | LE DRAPEAU EST LEVÉ | NAKATAAS ANG BANDILA | CỜ ĐÃ DỰNG | 旗子立起来了 | 깃발이 올라갔어요 | ФЛАЖОК ПОДНЯТ | العلم مرفوع
HONEY | QUERIDA | CARIÑO | MA CHÉRIE | IROG | CƯNG ƠI | 亲爱的 | 자기야 | ДОРОГУША | يا عزيزتي
BlessYourHeart | Coitadinha de Você | Bendito tu Corazón | Bénis ton cœur | Pagpalain ang Puso Mo | Tội nghiệp cưng | 愿上帝保佑你 | 아이고 착하기도 해라 | Храни тебя Бог | بارك الله في قلبك
AND PASS THE BISCUITS | E PASSA OS BISCOITOS | Y PÁSAME LOS BISCUITS | ET PASSE LES BISCUITS | AT PAABOT NG BISKWIT | VÀ CHUYỀN BÁNH QUY NÀO | 顺便递下饼干 | 그리고 비스킷 좀 줘 | И ПЕРЕДАЙ ПЕЧЕНЬЕ | وناولني البسكويت
Low&Slow | Fogo Baixo & Devagar | Bajo & Lento | Doux & Lent | Mahina & Mabagal | Lửa nhỏ & Chậm rãi | 低温慢烤 | 낮은 불에 천천히 | Медленно на углях | على نار هادئة
TEXAS BARBECUE | CHURRASCO DO TEXAS | BARBACOA DE TEXAS | BARBECUE DU TEXAS | BARBECUE NG TEXAS | THỊT NƯỚNG TEXAS | 得州烧烤 | 텍사스 바비큐 | ТЕХАССКОЕ БАРБЕКЮ | شواء تكساس
Howdy,Partner | E aí, Parceiro | Qué tal, Compadre | Salut, l'ami | Kumusta, Pare | Chào, anh bạn | 你好，伙计 | 안녕, 파트너 | Привет, партнёр | أهلًا يا شريك
FROM THE LONE STAR STATE | DO ESTADO DA ESTRELA SOLITÁRIA | DEL ESTADO DE LA ESTRELLA SOLITARIA | DE L'ÉTAT À L'ÉTOILE SOLITAIRE | MULA SA ESTADO NG NAG-IISANG BITUIN | TỪ BANG NGÔI SAO CÔ ĐƠN | 来自孤星之州 | 외로운 별의 주에서 | ИЗ ШТАТА ОДИНОКОЙ ЗВЕЗДЫ | من ولاية النجمة الوحيدة
""")
D = dict(globals().get("D", {}))
D["friday-night-football"] = make(rows("""
HOME | CASA | LOCAL | DOMICILE | HOME | CHỦ NHÀ | 主队 | 홈 | ХОЗЯЕВА | المضيف
GUEST | VISITANTE | VISITANTE | VISITEURS | GUEST | KHÁCH | 客队 | 원정 | ГОСТИ | الضيف
"""))


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
drive-in-tonight | Cinema drive-in hoje | Autocinema esta noche | Ciné-parc ce soir | Drive-in ngayong gabi | Rạp chiếu ngoài trời tối nay | 今晚汽车影院 | 오늘 밤 자동차 극장 | Автокино сегодня | سينما السيارات الليلة
take-me-out-to-the-ball-game | Me leva pro jogo de beisebol | Llévame al partido de béisbol | Emmène-moi au match de baseball | Isama mo ako sa laro ng baseball | Đưa tôi đi xem bóng chày | 带我去看棒球赛 | 야구장에 데려가 줘 | Своди меня на бейсбол | خذني إلى مباراة البيسبول
yall-come-back-now | Voltem sempre, ouviram? | Vuelvan pronto, ¿oyeron? | Revenez vite nous voir ! | Balik kayo, ha? | Nhớ quay lại nhé! | 常回来哦！ | 또 오세요! | Приезжайте ещё! | عودوا مجددًا!
""")
