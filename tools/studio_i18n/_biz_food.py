"""Restaurants & food. Business names stay as they are."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
CAKES | Bolos | Pasteles | Gâteaux | Cake | Bánh kem | 蛋糕 | 케이크 | Торты | كعكات
COOKIES | Biscoitos | Galletas | Biscuits | Cookies | Bánh quy | 饼干 | 쿠키 | Печенье | بسكويت
PIES | Tortas | Pays | Tartes | Pie | Bánh nướng | 派 | 파이 | Пироги | فطائر
Custom cakes for every celebration | Bolos personalizados para toda comemoração | Pasteles personalizados para cada celebración | Gâteaux sur mesure pour chaque fête | Custom cake para bawat okasyon | Bánh kem theo yêu cầu cho mọi dịp | 每个庆祝时刻的定制蛋糕 | 모든 축하를 위한 주문 케이크 | Торты на заказ для любого праздника | كعكات حسب الطلب لكل مناسبة
BAKERY | Padaria | Panadería | Boulangerie | Panaderya | Tiệm bánh | 烘焙坊 | 베이커리 | Пекарня | مخبز
SOURDOUGH | Fermentação natural | Masa madre | Levain | Sourdough | Bánh mì men tự nhiên | 酸面包 | 사워도우 | Хлеб на закваске | خبز العجين المخمّر
COFFEE | Café | Café | Café | Kape | Cà phê | 咖啡 | 커피 | Кофе | قهوة
Your 10th loaf is free | Seu 10º pão é grátis | Tu 10.º pan es gratis | Votre 10e pain est offert | Libre ang ika-10 tinapay mo | Ổ bánh thứ 10 miễn phí | 第10个面包免费 | 10번째 빵은 무료 | 10-й хлеб бесплатно | رغيفك العاشر مجاني
BAKED FRESH EVERY MORNING | Feito fresquinho toda manhã | Horneado fresco cada mañana | Cuit frais chaque matin | Bagong luto tuwing umaga | Nướng mới mỗi sáng | 每天早上新鲜出炉 | 매일 아침 갓 구운 | Свежая выпечка каждое утро | يُخبز طازجًا كل صباح
Open daily from 7 am | Aberto todo dia a partir das 7h | Abierto diario desde las 7 a. m. | Ouvert tous les jours dès 7 h | Bukas araw-araw mula 7 am | Mở cửa hằng ngày từ 7 giờ sáng | 每天早上7点开门 | 매일 오전 7시 오픈 | Открыто ежедневно с 7:00 | مفتوح يوميًا من 7 صباحًا
YOUR NEXT CAKE | Seu próximo bolo | Tu próximo pastel | Votre prochain gâteau | Ang susunod mong cake | Chiếc bánh tiếp theo | 您的下一个蛋糕 | 다음 케이크 | Ваш следующий торт | كعكتك القادمة
any custom cake | qualquer bolo personalizado | cualquier pastel personalizado | n'importe quel gâteau sur mesure | anumang custom cake | bất kỳ bánh theo yêu cầu | 任意定制蛋糕 | 모든 주문 케이크 | любой торт на заказ | أي كعكة حسب الطلب
Life is sweet. | A vida é doce. | La vida es dulce. | La vie est douce. | Matamis ang buhay. | Cuộc sống ngọt ngào. | 生活是甜的。 | 인생은 달콤해. | Жизнь сладка. | الحياة حلوة.
Custom cakes | Bolos personalizados | Pasteles personalizados | Gâteaux sur mesure | Custom cakes | Bánh kem theo yêu cầu | 定制蛋糕 | 주문 케이크 | Торты на заказ | كعكات حسب الطلب
Fresh bread | Pão fresquinho | Pan recién hecho | Pain frais | Bagong tinapay | Bánh mì tươi | 新鲜面包 | 갓 구운 빵 | Свежий хлеб | خبز طازج
BREAD | Pães | Pan | Pain | Tinapay | Bánh mì | 面包 | 빵 | Хлеб | خبز
Cookies & cupcakes | Biscoitos e cupcakes | Galletas y cupcakes | Biscuits et cupcakes | Cookies at cupcakes | Bánh quy & cupcake | 饼干和纸杯蛋糕 | 쿠키 & 컵케이크 | Печенье и капкейки | بسكويت وكب كيك
Baked fresh\\nat 6 am. | Fresquinho\\nàs 6h. | Recién horneado\\na las 6 a. m. | Tout frais\\nà 6 h. | Bagong luto\\nalas-6 ng umaga. | Nướng mới\\nlúc 6 giờ sáng. | 早上6点\\n新鲜出炉。 | 새벽 6시에\\n갓 구운. | Свежая выпечка\\nв 6 утра. | طازج\\nمن السادسة صباحًا.
Party orders | Encomendas para festas | Pedidos para fiestas | Commandes pour fêtes | Order para sa party | Đặt bánh tiệc | 派对订单 | 파티 주문 | Заказы для праздников | طلبات الحفلات
Sourdough loaf | Pão de fermentação natural | Pan de masa madre | Pain au levain | Sourdough loaf | Bánh mì men tự nhiên | 酸面包 | 사워도우 빵 | Хлеб на закваске | رغيف العجين المخمّر
Dozen cookies | Dúzia de biscoitos | Docena de galletas | Douzaine de biscuits | Isang dosenang cookies | Một tá bánh quy | 一打饼干 | 쿠키 12개 | Дюжина печенья | دزينة بسكويت
Cupcakes (6) | Cupcakes (6) | Cupcakes (6) | Cupcakes (6) | Cupcakes (6) | Cupcake (6) | 纸杯蛋糕（6个） | 컵케이크 (6개) | Капкейки (6) | كب كيك (6)
Custom cake | Bolo personalizado | Pastel personalizado | Gâteau sur mesure | Custom cake | Bánh theo yêu cầu | 定制蛋糕 | 주문 케이크 | Торт на заказ | كعكة حسب الطلب
from $45 | a partir de $45 | desde $45 | à partir de 45 $ | mula $45 | từ $45 | $45起 | $45부터 | от $45 | ابتداءً من 45$
Where are we parked this week? | Onde estamos estacionados esta semana? | ¿Dónde estamos esta semana? | Où sommes-nous garés cette semaine ? | Saan kami naka-park ngayong linggo? | Tuần này xe đậu ở đâu? | 这周我们停在哪儿？ | 이번 주엔 어디 있을까? | Где мы стоим на этой неделе? | أين نتوقف هذا الأسبوع؟
Scan to\\nfind us | Escaneie\\npara nos achar | Escanea\\npara encontrarnos | Scannez\\npour nous trouver | I-scan\\npara mahanap kami | Quét\\nđể tìm xe | 扫码\\n找到我们 | 스캔해서\\n찾아오세요 | Сканируйте,\\nчтобы найти нас | امسح\\nلتجدنا
BRING THIS MAGNET | Traga este ímã | Trae este imán | Apportez cet aimant | Dalhin ang magnet na ito | Mang theo nam châm này | 带上这个磁贴 | 이 자석을 가져오세요 | Принесите этот магнит | أحضر هذا المغناطيس
side with any plate | acompanhamento com qualquer prato | guarnición con cualquier plato | accompagnement avec chaque assiette | side sa anumang plato | món phụ với mọi phần ăn | 任意主餐送配菜 | 모든 플레이트에 사이드 | гарнир к любому блюду | طبق جانبي مع أي طبق
SMOKED LOW & SLOW | Defumado lento e no ponto | Ahumado lento y despacio | Fumé lentement | Smoked low & slow | Hun khói chậm rãi | 低温慢熏 | 저온에서 천천히 훈연 | Медленное копчение | مدخّن على نار هادئة
Smoke\\nshow. | Show de\\ndefumado. | Puro\\nhumo. | Spectacle\\nfumé. | Smoke\\nshow. | Màn trình diễn\\nkhói. | 烟熏\\n大秀。 | 스모크\\n쇼. | Дымное\\nшоу. | عرض\\nالدخان.
Brisket | Peito bovino defumado | Brisket | Poitrine de bœuf | Brisket | Ức bò | 牛胸肉 | 브리스킷 | Брискет | صدر بقري
Pulled pork | Porco desfiado | Cerdo deshebrado | Porc effiloché | Pulled pork | Thịt heo xé | 手撕猪肉 | 풀드 포크 | Рваная свинина | لحم خنزير مسحوب
Find the\\ntruck! | Ache o\\nfood truck! | ¡Encuentra\\nel camión! | Trouvez\\nle camion ! | Hanapin ang\\ntruck! | Tìm xe\\nđồ ăn! | 找到\\n餐车！ | 트럭을\\n찾아라! | Найди\\nфургон! | ابحث عن\\nالشاحنة!
Ribs | Costela | Costillas | Travers de porc | Ribs | Sườn | 排骨 | 립 | Рёбрышки | ضلوع
Brisket plate | Prato de peito defumado | Plato de brisket | Assiette de poitrine de bœuf | Brisket plate | Phần ức bò | 牛胸肉套餐 | 브리스킷 플레이트 | Тарелка брискета | طبق صدر بقري
Half rack | Meia costela | Media costilla | Demi-travers | Half rack | Nửa dẻ sườn | 半扇排骨 | 하프 랙 | Половина рёбер | نصف ضلوع
Mac & cheese | Macarrão com queijo | Macarrones con queso | Macaroni au fromage | Mac & cheese | Mì ống phô mai | 芝士通心粉 | 맥앤치즈 | Макароны с сыром | معكرونة بالجبن
FREE FRIES | Batata frita grátis | Papas gratis | Frites offertes | Libreng fries | Khoai tây chiên miễn phí | 免费薯条 | 감자튀김 무료 | Картошка фри бесплатно | بطاطس مقلية مجانًا
fries with any burger | batata frita com qualquer hambúrguer | papas con cualquier hamburguesa | frites avec chaque burger | fries sa anumang burger | khoai chiên với mọi burger | 任意汉堡送薯条 | 모든 버거에 감자튀김 | картошка фри к любому бургеру | بطاطس مع أي برغر
Burger\\ncraving? | Vontade de\\nhambúrguer? | ¿Antojo de\\nhamburguesa? | Envie d'un\\nburger ? | Gusto mo ng\\nburger? | Thèm\\nburger? | 想吃\\n汉堡吗？ | 버거가\\n당긴다면? | Хочется\\nбургер? | مشتاق\\nلبرغر؟
Smash burgers | Smash burgers | Hamburguesas smash | Smash burgers | Smash burgers | Burger ép | 现压汉堡 | 스매시 버거 | Смэш-бургеры | برغر سماش
Milkshakes | Milk-shakes | Malteadas | Milk-shakes | Milkshake | Sữa lắc | 奶昔 | 밀크셰이크 | Молочные коктейли | ميلك شيك
BURGERS | Hambúrgueres | Hamburguesas | Burgers | Burgers | Burger | 汉堡 | 버거 | Бургеры | برغر
SHAKES | Milk-shakes | Malteadas | Milk-shakes | Shakes | Sữa lắc | 奶昔 | 셰이크 | Коктейли | ميلك شيك
FRIES | Batata frita | Papas | Frites | Fries | Khoai chiên | 薯条 | 감자튀김 | Картошка фри | بطاطس مقلية
Open late. | Aberto até tarde. | Abierto hasta tarde. | Ouvert tard. | Bukas hanggang gabi. | Mở cửa khuya. | 营业到很晚。 | 늦게까지 영업. | Работаем допоздна. | مفتوح حتى وقت متأخر.
Breakfast all day | Café da manhã o dia todo | Desayunos todo el día | Petit-déj toute la journée | Almusal buong araw | Bữa sáng cả ngày | 全天早餐 | 하루 종일 아침 메뉴 | Завтраки весь день | فطور طوال اليوم
Classic smash | Smash clássico | Smash clásica | Smash classique | Classic smash | Burger cổ điển | 经典现压汉堡 | 클래식 스매시 | Классический смэш | سماش كلاسيكي
Double bacon | Duplo bacon | Doble tocino | Double bacon | Double bacon | Bacon đôi | 双层培根 | 더블 베이컨 | Двойной бекон | بيكون مزدوج
TEA | Chá | Té | Thé | Tsaa | Trà | 茶 | 차 | Чай | شاي
PASTRIES | Doces | Pan dulce | Viennoiseries | Pastries | Bánh ngọt | 糕点 | 페이스트리 | Выпечка | معجنات
Buy 9, the 10th is on us | Compre 9, o 10º é por nossa conta | Compra 9, el 10.º va por nuestra cuenta | 9 achetés, le 10e offert | Bumili ng 9, libre ang ika-10 | Mua 9, ly thứ 10 miễn phí | 买9杯，第10杯我们请 | 9잔 사면 10번째는 무료 | Купите 9 — 10-й за наш счёт | اشترِ 9 والعاشر علينا
COFFEE ROASTERS | Torrefação de café | Tostadores de café | Torréfacteurs | Coffee roasters | Rang xay cà phê | 咖啡烘焙 | 커피 로스터스 | Обжарка кофе | محمصة قهوة
Open every day at 6 am | Aberto todo dia às 6h | Abierto todos los días a las 6 a. m. | Ouvert tous les jours à 6 h | Bukas araw-araw alas-6 ng umaga | Mở cửa mỗi ngày lúc 6 giờ sáng | 每天早上6点开门 | 매일 오전 6시 오픈 | Открыто каждый день с 6:00 | مفتوح كل يوم من 6 صباحًا
BUY 9, GET 1 | Compre 9, leve 1 | Compra 9, llévate 1 | 9 achetés, 1 offert | Bumili ng 9, libre ang 1 | Mua 9 tặng 1 | 买9送1 | 9+1 | 9 + 1 в подарок | اشترِ 9 واحصل على 1
coffee on your 10th visit | café na sua 10ª visita | café en tu 10.ª visita | café à votre 10e visite | kape sa ika-10 mong bisita | cà phê ở lần thứ 10 | 第10次来访送咖啡 | 10번째 방문 시 커피 | кофе на 10-й визит | قهوة في زيارتك العاشرة
But first,\\ncoffee. | Mas primeiro,\\ncafé. | Pero primero,\\ncafé. | Mais d'abord,\\nun café. | Pero una,\\nkape. | Nhưng trước tiên,\\ncà phê. | 先来\\n一杯咖啡。 | 일단은\\n커피부터. | Но сначала —\\nкофе. | لكن أولًا،\\nالقهوة.
Espresso bar | Bar de espresso | Barra de espresso | Bar à espresso | Espresso bar | Quầy espresso | 意式咖啡吧 | 에스프레소 바 | Эспрессо-бар | بار إسبريسو
Fresh pastries | Doces fresquinhos | Pan dulce recién hecho | Viennoiseries fraîches | Bagong pastries | Bánh ngọt tươi | 新鲜糕点 | 갓 구운 페이스트리 | Свежая выпечка | معجنات طازجة
Your daily\\nhappy place. | Seu lugar\\nfeliz de todo dia. | Tu lugar feliz\\nde cada día. | Votre petit bonheur\\nquotidien. | Ang araw-araw mong\\nhappy place. | Nơi vui mỗi ngày\\ncủa bạn. | 你每天的\\n快乐角落。 | 매일의\\n행복한 곳. | Ваше ежедневное\\nместо счастья. | مكانك السعيد\\nكل يوم.
Latte | Latte | Latte | Latte | Latte | Latte | 拿铁 | 라떼 | Латте | لاتيه
Cold brew | Cold brew | Cold brew | Cold brew | Cold brew | Cà phê ủ lạnh | 冷萃咖啡 | 콜드브루 | Колд брю | قهوة باردة
Croissant | Croissant | Cuernito | Croissant | Croissant | Bánh sừng bò | 可颂 | 크루아상 | Круассан | كرواسون
Breakfast sandwich | Sanduíche de café da manhã | Sándwich de desayuno | Sandwich du matin | Breakfast sandwich | Bánh mì kẹp bữa sáng | 早餐三明治 | 아침 샌드위치 | Сэндвич на завтрак | شطيرة الفطور
Breakfast | Café da manhã | Desayuno | Petit-déjeuner | Almusal | Bữa sáng | 早餐 | 아침 | Завтрак | الفطور
BOOK BY MARCH | Reserve até março | Reserva antes de marzo | Réservez avant mars | Mag-book bago Marso | Đặt trước tháng 3 | 3月前预订 | 3월까지 예약 | Бронируйте до марта | احجز قبل مارس
any event over 50 guests | qualquer evento com mais de 50 convidados | cualquier evento de más de 50 invitados | tout événement de plus de 50 invités | anumang event na higit 50 bisita | sự kiện trên 50 khách | 50位以上宾客的活动 | 50명 이상 모든 행사 | любое мероприятие от 50 гостей | أي مناسبة فوق 50 ضيفًا
OFFICES | Empresas | Oficinas | Bureaux | Opisina | Văn phòng | 公司 | 오피스 | Офисы | المكاتب
PARTIES | Festas | Fiestas | Fêtes | Party | Tiệc | 派对 | 파티 | Праздники | الحفلات
We cater,\\nyou celebrate. | A gente serve,\\nvocê comemora. | Nosotros cocinamos,\\ntú celebras. | On cuisine,\\nvous faites la fête. | Kami ang bahala sa pagkain,\\nkayo ang magdiwang. | Chúng tôi lo tiệc,\\nbạn cứ vui. | 我们备餐，\\n你来庆祝。 | 음식은 저희가,\\n축하는 여러분이. | Мы готовим,\\nвы празднуете. | نحن نطبخ،\\nوأنتم تحتفلون.
Office lunches | Almoços corporativos | Comidas de oficina | Déjeuners d'entreprise | Office lunch | Cơm văn phòng | 办公室午餐 | 오피스 점심 | Обеды в офис | غداء المكاتب
Feed the\\nwhole crew. | Comida pra\\ngalera toda. | Para alimentar\\na todo el equipo. | De quoi nourrir\\ntoute l'équipe. | Pakainin ang\\nbuong crew. | Đủ no\\ncả nhóm. | 喂饱\\n整个团队。 | 모두의\\n배를 채워요. | Накормим\\nвсю команду. | أطعم\\nالفريق كله.
KIDS EAT | Criança come | Niños comen | Les enfants mangent | Kids eat | Trẻ em ăn | 儿童 | 어린이 | Детям | الأطفال يأكلون
kids’ cone with any sundae | casquinha infantil com qualquer sundae | cono infantil con cualquier sundae | cornet enfant avec chaque sundae | kids’ cone sa anumang sundae | cây kem trẻ em với mỗi sundae | 任意圣代送儿童甜筒 | 선데 주문 시 어린이 콘 | детский рожок к любому санде | مخروط للأطفال مع أي صنداي
ICE CREAM | Sorvete | Helado | Glaces | Ice cream | Kem | 冰淇淋 | 아이스크림 | Мороженое | آيس كريم
CONES | Casquinhas | Conos | Cornets | Cones | Ốc quế | 甜筒 | 콘 | Рожки | أقماع
32 flavors | 32 sabores | 32 sabores | 32 parfums | 32 flavors | 32 hương vị | 32种口味 | 32가지 맛 | 32 вкуса | 32 نكهة
Sundaes | Sundaes | Sundaes | Coupes glacées | Sundaes | Kem sundae | 圣代 | 선데 | Санде | صنداي
I scream,\\nyou scream! | Eu grito,\\nvocê grita: sorvete! | ¡Yo grito,\\ntú gritas: helado! | Je crie,\\ntu cries : glace ! | I scream,\\nyou scream! | Tôi hét,\\nbạn hét: kem! | 我喊，\\n你也喊：冰淇淋！ | 나도 외쳐,\\n너도 외쳐: 아이스크림! | Я кричу,\\nты кричишь: мороженое! | أنا أصرخ،\\nوأنت تصرخ: آيس كريم!
Single scoop | Uma bola | Una bola | Une boule | Single scoop | Một viên | 单球 | 싱글 스쿱 | Один шарик | كرة واحدة
Double | Duas bolas | Doble | Deux boules | Double | Hai viên | 双球 | 더블 | Два шарика | كرتان
Sundae | Sundae | Sundae | Coupe glacée | Sundae | Kem sundae | 圣代 | 선데 | Санде | صنداي
TAQUERÍA | Taqueria | Taquería | Taqueria | Taquería | Quán taco | 塔可店 | 타코 가게 | Такерия | تاكيريا
FAMILY RECIPES | Receitas de família | Recetas familiares | Recettes de famille | Mga resipe ng pamilya | Công thức gia đình | 家传食谱 | 집안 비법 | Семейные рецепты | وصفات العائلة
Taco\\nTuesday | Terça\\ndo Taco | Martes\\nde Tacos | Mardi\\nTacos | Martes\\nng Taco | Thứ Ba\\nTaco | 周二\\n塔可日 | 화요일은\\n타코 | Вторник —\\nтако | ثلاثاء\\nالتاكو
$2 street tacos all day. Catering for any party. | Tacos de rua a $2 o dia todo. Buffet para qualquer festa. | Tacos callejeros a $2 todo el día. Banquetes para cualquier fiesta. | Tacos de rue à 2 $ toute la journée. Traiteur pour toutes vos fêtes. | $2 street tacos buong araw. Catering para sa anumang party. | Taco đường phố $2 cả ngày. Nhận đặt tiệc mọi dịp. | 街头塔可全天$2。承接各类派对餐饮。 | 길거리 타코 하루 종일 $2. 모든 파티 케이터링. | Тако по $2 весь день. Кейтеринг для любого праздника. | تاكو الشارع بـ2$ طوال اليوم. ولائم لأي حفلة.
AUTHENTIC MEXICAN KITCHEN | Autêntica cozinha mexicana | Auténtica cocina mexicana | Authentique cuisine mexicaine | Tunay na kusinang Mehikano | Bếp Mexico chính gốc | 正宗墨西哥厨房 | 정통 멕시칸 키친 | Настоящая мексиканская кухня | مطبخ مكسيكي أصيل
We’re open | Estamos abertos | Estamos abiertos | Nous sommes ouverts | Bukas kami | Chúng tôi đang mở cửa | 营业中 | 영업 중 | Мы открыты | نحن مفتوحون
Brunch | Brunch | Brunch | Brunch | Brunch | Bữa nửa buổi | 早午餐 | 브런치 | Бранч | برانش
Street tacos, all day | tacos de rua, o dia todo | tacos callejeros, todo el día | tacos de rue, toute la journée | street tacos, buong araw | taco đường phố, cả ngày | 街头塔可，全天供应 | 길거리 타코, 하루 종일 | тако весь день | تاكو الشارع طوال اليوم
¡Buen\\nprovecho! | Bom\\napetite! | ¡Buen\\nprovecho! | Bon\\nappétit ! | Kain\\nna tayo! | Chúc\\nngon miệng! | 祝您\\n用餐愉快！ | 맛있게\\n드세요! | Приятного\\nаппетита! | بالهناء\\nوالشفاء!
Street tacos | Tacos de rua | Tacos callejeros | Tacos de rue | Street tacos | Taco đường phố | 街头塔可 | 길거리 타코 | Уличные тако | تاكو الشارع
Burritos & bowls | Burritos e bowls | Burritos y bowls | Burritos et bowls | Burritos at bowls | Burrito & bát cơm | 卷饼和碗饭 | 부리토 & 볼 | Буррито и боулы | بوريتو وأطباق
Taco\\nTuesday! | Terça\\ndo Taco! | ¡Martes\\nde Tacos! | Mardi\\nTacos ! | Martes\\nng Taco! | Thứ Ba\\nTaco! | 周二\\n塔可日！ | 화요일은\\n타코! | Вторник —\\nтако! | ثلاثاء\\nالتاكو!
Margaritas | Margaritas | Margaritas | Margaritas | Margaritas | Margarita | 玛格丽特 | 마르가리타 | Маргариты | مارغريتا
Burrito | Burrito | Burrito | Burrito | Burrito | Burrito | 卷饼 | 부리토 | Буррито | بوريتو
Quesadilla | Quesadilla | Quesadilla | Quesadilla | Quesadilla | Quesadilla | 墨西哥芝士饼 | 퀘사디아 | Кесадилья | كاساديا
Taco plate | Prato de tacos | Plato de tacos | Assiette de tacos | Taco plate | Phần taco | 塔可拼盘 | 타코 플레이트 | Тарелка тако | طبق تاكو
FRESH FROM THE OVEN | Saindo do forno | Recién salida del horno | Tout juste sortie du four | Bagong luto | Vừa ra lò | 新鲜出炉 | 오븐에서 갓 나온 | Прямо из печи | طازجة من الفرن
Pizza\\nnight? | Noite de\\npizza? | ¿Noche de\\npizza? | Soirée\\npizza ? | Pizza\\nnight? | Tối nay\\năn pizza? | 今晚\\n吃披萨？ | 피자\\n먹을까? | Вечер\\nпиццы? | ليلة\\nبيتزا؟
Two large pizzas and garlic knots for $29, every Tuesday. | Duas pizzas grandes e pãezinhos de alho por $29, toda terça. | Dos pizzas grandes y nudos de ajo por $29, cada martes. | Deux grandes pizzas et des nœuds à l'ail pour 29 $, chaque mardi. | Dalawang large pizza at garlic knots sa $29, tuwing Martes. | Hai pizza lớn và bánh tỏi chỉ $29, mỗi thứ Ba. | 每周二，两个大披萨加蒜香结只要$29。 | 매주 화요일, 라지 피자 2판과 갈릭 노트가 $29. | Две большие пиццы и чесночные узелки за $29 каждый вторник. | بيتزا كبيرتان وعقد الثوم مقابل 29$ كل ثلاثاء.
PIZZA | Pizza | Pizza | Pizza | Pizza | Pizza | 披萨 | 피자 | Пицца | بيتزا
WOOD FIRED | Forno a lenha | Horno de leña | Au feu de bois | Wood fired | Nướng lò củi | 柴火烤制 | 화덕 | Из дровяной печи | على الحطب
WOOD-FIRED | Forno a lenha | Horno de leña | Au feu de bois | Wood-fired | Nướng lò củi | 柴火烤制 | 화덕 | Дровяная печь | على الحطب
Delivery & pickup until midnight | Entrega e retirada até meia-noite | Entrega y para llevar hasta medianoche | Livraison et à emporter jusqu'à minuit | Delivery at pickup hanggang hatinggabi | Giao hàng & mang về đến nửa đêm | 外送和自取营业到午夜 | 자정까지 배달 & 포장 | Доставка и самовывоз до полуночи | توصيل واستلام حتى منتصف الليل
ON THE FRIDGE = ON THE TABLE | Na geladeira = na mesa | En el refri = en la mesa | Sur le frigo = sur la table | Nasa ref = nasa mesa | Trên tủ lạnh = trên bàn ăn | 冰箱上 = 餐桌上 | 냉장고에 = 식탁에 | На холодильнике = на столе | على الثلاجة = على المائدة
any large pizza, any day | qualquer pizza grande, qualquer dia | cualquier pizza grande, cualquier día | toute grande pizza, tous les jours | anumang large pizza, anumang araw | mọi pizza lớn, mọi ngày | 任意大披萨，任意一天 | 모든 라지 피자, 언제든지 | любая большая пицца, в любой день | أي بيتزا كبيرة، في أي يوم
Show this magnet or use code FRIDGE5 | Mostre este ímã ou use o código FRIDGE5 | Muestra este imán o usa el código FRIDGE5 | Montrez cet aimant ou utilisez le code FRIDGE5 | Ipakita ang magnet o gamitin ang code na FRIDGE5 | Xuất trình nam châm này hoặc dùng mã FRIDGE5 | 出示此磁贴或使用优惠码 FRIDGE5 | 이 자석을 보여 주거나 FRIDGE5 코드 사용 | Покажите магнит или используйте код FRIDGE5 | أظهر المغناطيس أو استخدم الرمز FRIDGE5
DELIVERY | Entrega | A domicilio | Livraison | Delivery | Giao hàng | 外送 | 배달 | Доставка | توصيل
Order online or call | Peça online ou ligue | Pide en línea o llama | Commandez en ligne ou appelez | Mag-order online o tumawag | Đặt online hoặc gọi | 在线下单或致电 | 온라인 주문 또는 전화 | Закажите онлайн или позвоните | اطلب عبر الإنترنت أو اتصل
any large pizza | qualquer pizza grande | cualquier pizza grande | toute grande pizza | anumang large pizza | mọi pizza lớn | 任意大披萨 | 모든 라지 피자 | любая большая пицца | أي بيتزا كبيرة
Pizza by the slice | Pizza em fatia | Pizza por rebanada | Pizza à la part | Pizza by the slice | Pizza theo lát | 披萨切片 | 조각 피자 | Пицца кусочками | بيتزا بالشريحة
Wings & salads | Asinhas e saladas | Alitas y ensaladas | Ailes et salades | Wings at salad | Cánh gà & salad | 鸡翅和沙拉 | 윙 & 샐러드 | Крылышки и салаты | أجنحة وسلطات
Hot & fresh\\nin 30 min. | Quentinha\\nem 30 min. | Caliente\\nen 30 min. | Chaude\\nen 30 min. | Mainit\\nsa loob ng 30 min. | Nóng hổi\\ntrong 30 phút. | 30分钟\\n热乎送达。 | 30분 안에\\n뜨끈하게. | Горячая\\nза 30 мин. | ساخنة\\nخلال 30 دقيقة.
Family deals | Combos família | Paquetes familiares | Menus famille | Family deals | Combo gia đình | 家庭套餐 | 패밀리 세트 | Семейные наборы | عروض العائلة
Large cheese | Mussarela grande | Grande de queso | Grande fromage | Large cheese | Pizza phô mai lớn | 大号芝士 | 라지 치즈 | Большая сырная | جبنة كبيرة
Pepperoni | Calabresa | Pepperoni | Pepperoni | Pepperoni | Pepperoni | 意式香肠 | 페퍼로니 | Пепперони | ببروني
Wings (10) | Asinhas (10) | Alitas (10) | Ailes (10) | Wings (10) | Cánh gà (10) | 鸡翅（10个） | 윙 (10조각) | Крылышки (10) | أجنحة (10)
Family deal | Combo família | Paquete familiar | Menu famille | Family deal | Combo gia đình | 家庭套餐 | 패밀리 세트 | Семейный набор | عرض العائلة
AMERICAN KITCHEN & BAR | Cozinha americana & bar | Cocina americana & bar | Cuisine américaine & bar | American kitchen & bar | Bếp Mỹ & quầy bar | 美式厨房和酒吧 | 아메리칸 키친 & 바 | Американская кухня и бар | مطبخ أمريكي وبار
This week’s specials | Especiais da semana | Especiales de la semana | Les spécialités de la semaine | Specials ngayong linggo | Món đặc biệt tuần này | 本周特选 | 이번 주 특선 | Блюда недели | أطباق هذا الأسبوع
Burger + fries $12 | Hambúrguer + fritas $12 | Hamburguesa + papas $12 | Burger + frites 12 $ | Burger + fries $12 | Burger + khoai $12 | 汉堡 + 薯条 $12 | 버거 + 감자튀김 $12 | Бургер + фри $12 | برغر + بطاطس 12$
Wing night 60¢ | Noite das asinhas 60¢ | Noche de alitas 60¢ | Soirée ailes 60¢ | Wing night 60¢ | Tối cánh gà 60¢ | 鸡翅之夜 60¢ | 윙 나이트 60¢ | Вечер крылышек 60¢ | ليلة الأجنحة 60¢
Fish fry | Peixe frito | Pescado frito | Poisson frit | Fish fry | Cá chiên | 炸鱼 | 피시 프라이 | Жареная рыба | سمك مقلي
Kids eat free | Criança não paga | Niños comen gratis | Repas offert aux enfants | Libre ang kain ng bata | Trẻ em ăn miễn phí | 儿童免费 | 어린이 무료 | Дети едят бесплатно | الأطفال يأكلون مجانًا
Reservations | Reservas | Reservaciones | Réservations | Reservation | Đặt bàn | 订位 | 예약 | Бронирование | الحجوزات
LUNCH | Almoço | Comida | Déjeuner | Tanghalian | Bữa trưa | 午餐 | 점심 | Обед | الغداء
DINNER | Jantar | Cena | Dîner | Hapunan | Bữa tối | 晚餐 | 저녁 | Ужин | العشاء
BIRTHDAY MONTH | Mês do aniversário | Mes de cumpleaños | Mois d'anniversaire | Birthday month | Tháng sinh nhật | 生日月 | 생일 달 | Месяц рождения | شهر الميلاد
dessert on your birthday | sobremesa no seu aniversário | postre en tu cumpleaños | dessert offert pour votre anniversaire | dessert sa kaarawan mo | món tráng miệng ngày sinh nhật | 生日送甜点 | 생일엔 디저트 | десерт в день рождения | حلوى في عيد ميلادك
Dinner\\nis served. | O jantar\\nestá servido. | La cena\\nestá servida. | Le dîner\\nest servi. | Handa na\\nang hapunan. | Bữa tối\\nđã sẵn sàng. | 晚餐\\n准备好了。 | 저녁\\n준비됐어요. | Ужин\\nподан. | العشاء\\nجاهز.
Lunch & dinner | Almoço e jantar | Comida y cena | Déjeuner et dîner | Tanghalian at hapunan | Trưa & tối | 午餐和晚餐 | 점심 & 저녁 | Обед и ужин | غداء وعشاء
Weekend brunch | Brunch de fim de semana | Brunch de fin de semana | Brunch du week-end | Weekend brunch | Brunch cuối tuần | 周末早午餐 | 주말 브런치 | Бранч по выходным | برانش نهاية الأسبوع
Your table\\nis ready. | Sua mesa\\nestá pronta. | Tu mesa\\nestá lista. | Votre table\\nest prête. | Handa na\\nang mesa mo. | Bàn của bạn\\nđã sẵn sàng. | 您的餐桌\\n已备好。 | 자리가\\n준비됐어요. | Ваш столик\\nготов. | طاولتك\\nجاهزة.
Private events | Eventos privados | Eventos privados | Événements privés | Private events | Sự kiện riêng | 私人活动 | 프라이빗 이벤트 | Частные мероприятия | المناسبات الخاصة
Wing night | Noite das asinhas | Noche de alitas | Soirée ailes | Wing night | Tối cánh gà | 鸡翅之夜 | 윙 나이트 | Вечер крылышек | ليلة الأجنحة
Takeout | Para viagem | Para llevar | À emporter | Takeout | Mang về | 外带 | 포장 | Навынос | طلبات خارجية
Omakase | Omakase | Omakase | Omakase | Omakase | Omakase | 厨师发办 | 오마카세 | Омакасе | أوماكاسي
Rolls | Rolinhos | Rollos | Makis | Rolls | Cuộn | 寿司卷 | 롤 | Роллы | لفائف
Ramen | Lámen | Ramen | Ramen | Ramen | Mì ramen | 拉面 | 라멘 | Рамен | رامن
Hungry tonight? | Com fome hoje? | ¿Hambre esta noche? | Faim ce soir ? | Gutom ngayong gabi? | Tối nay đói không? | 今晚饿了吗？ | 오늘 밤 배고파? | Проголодались? | جائع الليلة؟
Scan\\nfor our\\nmenu | Escaneie\\npara ver\\no cardápio | Escanea\\npara ver\\nel menú | Scannez\\npour voir\\nla carte | I-scan\\npara sa\\nmenu | Quét\\nđể xem\\nthực đơn | 扫码\\n看\\n菜单 | 스캔해서\\n메뉴\\n보기 | Меню —\\nпо\\nкоду | امسح\\nلرؤية\\nالقائمة
LUNCH SPECIAL | Almoço especial | Especial de comida | Formule midi | Lunch special | Cơm trưa đặc biệt | 午餐特价 | 런치 스페셜 | Бизнес-ланч | عرض الغداء
any 2 rolls + miso | quaisquer 2 rolinhos + missô | 2 rollos + sopa miso | 2 makis + soupe miso | anumang 2 rolls + miso | 2 cuộn bất kỳ + súp miso | 任选2卷 + 味噌汤 | 롤 2개 + 미소된장국 | 2 любых ролла + мисо | لفافتان + حساء ميسو
SUSHI | Sushi | Sushi | Sushi | Sushi | Sushi | 寿司 | 스시 | Суши | سوشي
Slurp\\nhappy. | Chupe\\nfeliz. | Sorbe\\nfeliz. | Aspirez\\nheureux. | Higop\\nnang masaya. | Húp sùm sụp\\nthật vui. | 吸溜\\n吸溜。 | 후루룩\\n행복하게. | Хлюпай\\nс радостью. | ارتشف\\nبسعادة.
Sushi rolls | Rolinhos de sushi | Rollos de sushi | Makis | Sushi rolls | Sushi cuộn | 寿司卷 | 스시 롤 | Суши-роллы | لفائف السوشي
Bento boxes | Bentôs | Cajas bento | Bentos | Bento boxes | Cơm hộp bento | 便当 | 도시락 | Бенто | علب بينتو
Roll with us. | Venha rolar com a gente. | Rueda con nosotros. | Roulez avec nous. | Roll with us. | Cuộn cùng chúng tôi. | 一起卷起来。 | 우리랑 롤 하자. | Катимся с нами. | انضم إلينا.
California roll | Califórnia | Rollo California | California maki | California roll | Cuộn California | 加州卷 | 캘리포니아 롤 | Калифорния | لفافة كاليفورنيا
Spicy tuna | Atum apimentado | Atún picante | Thon épicé | Spicy tuna | Cá ngừ cay | 香辣金枪鱼 | 스파이시 참치 | Острый тунец | تونة حارة
Tonkotsu ramen | Lámen tonkotsu | Ramen tonkotsu | Ramen tonkotsu | Tonkotsu ramen | Mì ramen tonkotsu | 豚骨拉面 | 돈코츠 라멘 | Рамен тонкоцу | رامن تونكوتسو
Fresh bread daily from 7 am | Pão fresquinho todo dia a partir das 7h | Pan fresco a diario desde las 7 a. m. | Pain frais tous les jours dès 7 h | Bagong tinapay araw-araw mula 7 am | Bánh mì tươi mỗi ngày từ 7 giờ sáng | 每天早上7点起供应新鲜面包 | 매일 오전 7시부터 갓 구운 빵 | Свежий хлеб каждый день с 7:00 | خبز طازج يوميًا من 7 صباحًا
Parti | Festas | Fiestas | Fêtes | Party | Tiệc | 派对 | 파티 | Праздники | الحفلات
Bento box | Bentô | Caja bento | Bento | Bento box | Cơm hộp bento | 便当 | 도시락 | Бенто | علبة بينتو
""")))
