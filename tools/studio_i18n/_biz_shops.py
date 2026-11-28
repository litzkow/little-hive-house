"""Shops & studios. Business names stay as they are."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
FLOWERS FOR EVERY DAY | Flores para todo dia | Flores para cada día | Des fleurs pour chaque jour | Bulaklak para sa araw-araw | Hoa cho mỗi ngày | 每天都有花 | 매일의 꽃 | Цветы на каждый день | زهور لكل يوم
Same-day delivery in town | Entrega no mesmo dia na cidade | Entrega el mismo día en la ciudad | Livraison le jour même en ville | Same-day delivery sa bayan | Giao trong ngày nội thành | 市内当日送达 | 시내 당일 배송 | Доставка по городу в тот же день | توصيل في نفس اليوم داخل المدينة
SAME-DAY DELIVERY | Entrega no mesmo dia | Entrega el mismo día | Livraison le jour même | Same-day delivery | Giao trong ngày | 当日送达 | 당일 배송 | Доставка в тот же день | توصيل في نفس اليوم
in town, any bouquet | na cidade, qualquer buquê | en la ciudad, cualquier ramo | en ville, tout bouquet | sa bayan, anumang bouquet | nội thành, mọi bó hoa | 市内，任意花束 | 시내, 모든 꽃다발 | по городу, любой букет | داخل المدينة، أي باقة
Bloom\\nwhere you are. | Floresça\\nonde estiver. | Florece\\ndonde estés. | Fleurissez\\nlà où vous êtes. | Mamukadkad\\nkahit saan. | Nở hoa\\nnơi bạn đứng. | 在你所在之处\\n绽放。 | 있는 곳에서\\n피어나요. | Цвети\\nтам, где ты есть. | ازدهر\\nحيث أنت.
Bouquets | Buquês | Ramos | Bouquets | Bouquet | Bó hoa | 花束 | 꽃다발 | Букеты | باقات
Sympathy | Condolências | Condolencias | Condoléances | Pakikiramay | Chia buồn | 慰问花 | 근조 | Траурные | التعازي
Say it with flowers. | Diga com flores. | Dilo con flores. | Dites-le avec des fleurs. | Sabihin sa bulaklak. | Nói bằng hoa. | 用花来表达。 | 꽃으로 말해요. | Скажите это цветами. | قلها بالزهور.
NEWBORN | Recém-nascido | Recién nacido | Nouveau-né | Newborn | Sơ sinh | 新生儿 | 신생아 | Новорождённые | حديثو الولادة
Book your fall mini session | Agende seu ensaio curto de outono | Reserva tu mini sesión de otoño | Réservez votre mini-séance d'automne | I-book ang fall mini session mo | Đặt buổi chụp mini mùa thu | 预约秋季迷你拍摄 | 가을 미니 촬영 예약하세요 | Запишитесь на осеннюю мини-съёмку | احجز جلسة التصوير الخريفية القصيرة
MINI SESSION | Ensaio curto | Mini sesión | Mini-séance | Mini session | Buổi chụp mini | 迷你拍摄 | 미니 촬영 | Мини-съёмка | جلسة قصيرة
fall mini sessions | ensaios curtos de outono | mini sesiones de otoño | mini-séances d'automne | fall mini sessions | buổi chụp mini mùa thu | 秋季迷你拍摄 | 가을 미니 촬영 | осенние мини-съёмки | جلسات خريفية قصيرة
Moments\\nthat last. | Momentos\\nque ficam. | Momentos\\nque perduran. | Des moments\\nqui restent. | Mga sandaling\\nnananatili. | Khoảnh khắc\\nmãi mãi. | 留住\\n美好时刻。 | 오래 남는\\n순간. | Моменты,\\nкоторые остаются. | لحظات\\nتدوم.
Say\\ncheese! | Diga\\nX! | ¡Di\\nwhisky! | Ouistiti ! | Say\\ncheese! | Cười\\nlên nào! | 茄子！ | 김치~! | Скажи\\n«сыр»! | ابتسم!
Headshots | Retratos profissionais | Retratos profesionales | Portraits pro | Headshots | Ảnh chân dung | 职业照 | 프로필 사진 | Портреты | صور شخصية
CLOTHES | Roupas | Ropa | Vêtements | Damit | Quần áo | 服饰 | 의류 | Одежда | ملابس
GIFTS | Presentes | Regalos | Cadeaux | Regalo | Quà tặng | 礼品 | 선물 | Подарки | هدايا
HOME | Casa | Hogar | Maison | Bahay | Nhà cửa | 家居 | 홈 | Дом | المنزل
Something\\nfor everyone. | Algo para\\ntodo mundo. | Algo para\\ntodos. | Un petit quelque chose\\npour chacun. | May para\\nsa lahat. | Có món\\ncho mọi người. | 人人都有\\n心仪之选。 | 모두를 위한\\n무언가. | Найдётся\\nдля каждого. | شيء\\nلكل شخص.
New arrivals | Novidades | Novedades | Nouveautés | Bagong dating | Hàng mới về | 新品上市 | 신상품 | Новинки | وصل حديثًا
Shop\\nlocal. | Compre\\nlocal. | Compra\\nlocal. | Achetez\\nlocal. | Mamili\\nsa lokal. | Mua sắm\\nđịa phương. | 支持\\n本地商家。 | 동네에서\\n쇼핑해요. | Покупай\\nу своих. | تسوّق\\nمحليًا.
Home decor | Decoração | Decoración | Déco | Home decor | Trang trí nhà | 家居装饰 | 홈 데코 | Декор для дома | ديكور المنزل
Accessories | Acessórios | Accesorios | Accessoires | Accessories | Phụ kiện | 配饰 | 액세서리 | Аксессуары | إكسسوارات
BOOK A TOUR | Agende uma visita | Agenda un recorrido | Réservez une visite | Mag-book ng tour | Đặt lịch tham quan | 预约参观 | 투어 예약 | Запишитесь на экскурсию | احجز جولة
2027 dates booked this month | datas de 2027 reservadas este mês | fechas de 2027 reservadas este mes | dates 2027 réservées ce mois-ci | 2027 dates na-book ngayong buwan | ngày năm 2027 đặt trong tháng này | 本月预订2027年档期 | 이번 달 2027년 날짜 예약 | даты на 2027 год, забронированные в этом месяце | مواعيد 2027 المحجوزة هذا الشهر
Celebrate\\nhere. | Comemore\\naqui. | Celebra\\naquí. | Célébrez\\nici. | Magdiwang\\ndito. | Ăn mừng\\ntại đây. | 在这里\\n庆祝。 | 여기서\\n축하해요. | Праздник —\\nздесь. | احتفل\\nهنا.
Showers | Chás | Baby showers | Baby showers | Showers | Tiệc mừng | 派对 | 샤워 파티 | Девичники | حفلات الاستقبال
PARTIES | Festas | Fiestas | Fêtes | Party | Tiệc | 派对 | 파티 | Праздники | الحفلات
CORPORATE | Corporativo | Corporativo | Entreprise | Corporate | Doanh nghiệp | 企业活动 | 기업 행사 | Корпоративы | الشركات
Your day,\\nperfectly planned. | Seu dia,\\nperfeitamente planejado. | Tu día,\\nperfectamente planeado. | Votre jour,\\nparfaitement organisé. | Ang araw mo,\\nperpektong plano. | Ngày của bạn,\\nchuẩn bị hoàn hảo. | 你的大日子，\\n完美规划。 | 당신의 날,\\n완벽하게 준비. | Ваш день —\\nбез хлопот. | يومك،\\nمخطط بإتقان.
PHOTO BOOTH | Cabine de fotos | Cabina de fotos | Photobooth | Photo booth | Buồng chụp ảnh | 拍照亭 | 포토 부스 | Фотобудка | كشك التصوير
with any wedding package | com qualquer pacote de casamento | con cualquier paquete de boda | avec toute formule mariage | sa anumang wedding package | với mọi gói đám cưới | 任意婚礼套餐赠送 | 모든 웨딩 패키지에 | к любому свадебному пакету | مع أي باقة زفاف
EVENTS | Eventos | Eventos | Événements | Events | Sự kiện | 活动 | 이벤트 | Мероприятия | المناسبات
Let’s get\\nthis party\\nstarted! | Que comece\\na festa! | ¡Que empiece\\nla fiesta! | Que la fête\\ncommence ! | Simulan na\\nang party! | Bắt đầu\\nbữa tiệc\\nthôi! | 派对\\n开始啦！ | 파티를\\n시작해요! | Начинаем\\nвечеринку! | لنبدأ\\nالحفلة!
Quinceañeras | Festas de 15 anos | Quinceañeras | Quinceañeras | Debut | Tiệc tuổi 15 | 十五岁成人礼 | 15세 파티 | Праздники 15-летия | حفلات الخامسة عشرة
Press play. | Aperte o play. | Dale play. | Appuyez sur play. | Press play. | Bấm phát. | 按下播放。 | 재생 버튼을. | Жми play. | اضغط تشغيل.
""")))
