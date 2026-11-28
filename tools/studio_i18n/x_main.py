"""Parties: birthdays, baby showers, retirements, reunions, company events."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON
from studio_i18n import p_baby, p_pets, p_travel

T = merge(COMMON, p_baby.T, p_pets.T, p_travel.T, make(rows("""
Happy birthday, Mia! | Feliz aniversário, Mia! | ¡Feliz cumpleaños, Mía! | Joyeux anniversaire, Mia ! | Maligayang kaarawan, Mia! | Chúc mừng sinh nhật My! | 米米，生日快乐！ | 미아야, 생일 축하해! | С днём рождения, Мия! | عيد ميلاد سعيد يا ميا!
SWEET SIXTEEN | 16 anos | Dulces 16 | Sweet sixteen | Sweet sixteen | Tuổi 16 ngọt ngào | 甜蜜十六岁 | 스위트 식스틴 | Сладкие шестнадцать | السادسة عشرة الحلوة
SWEET SIXTEEN · 06.19.27 | 16 anos · 19.06.27 | Dulces 16 · 19.06.27 | Sweet sixteen · 19.06.27 | Sweet sixteen · 06.19.27 | Tuổi 16 ngọt ngào · 19.06.27 | 甜蜜十六岁 · 27.06.19 | 스위트 식스틴 · 27.06.19 | Сладкие шестнадцать · 19.06.27 | السادسة عشرة الحلوة · 19.06.27
ADOPTED 2026 | Adotado em 2026 | Adoptado en 2026 | Adopté en 2026 | Inampon noong 2026 | Nhận nuôi năm 2026 | 2026年领养 | 2026년 입양 | Взят из приюта в 2026 | تبنّيناه في 2026
LET’S CELEBRATE | Vamos celebrar | Celebremos | Faisons la fête | Magdiwang tayo | Cùng ăn mừng nào | 一起庆祝吧 | 함께 축하해요 | Давайте праздновать | لنحتفل
Emma turns 30 | A Helena faz 30 | Sofía cumple 30 | Jade a 30 ans | 30 na si Bea | Mai tròn 30 | 朵朵30岁啦 | 하윤이의 서른 살 | Маше 30 | مريم تبلغ 30
Thanks for partying with us! | Obrigado por festejar com a gente! | ¡Gracias por festejar con nosotros! | Merci d'avoir fait la fête avec nous ! | Salamat sa pakikiparty sa amin! | Cảm ơn đã quẩy cùng chúng tôi! | 谢谢和我们一起狂欢！ | 함께 파티해 줘서 고마워요! | Спасибо, что праздновали с нами! | شكرًا للاحتفال معنا!
Leo is 5! | O Leo fez 5! | ¡Mateo cumple 5! | Gabriel a 5 ans ! | 5 na si Gabriel! | Bảo tròn 5 tuổi! | 乐乐5岁啦！ | 도윤이 5살! | Лёве 5 лет! | يوسف عمره 5!
Leo’s Dino Party | Festa Dino do Leo | Fiesta de dinosaurios de Mateo | La fête dino de Gabriel | Dino Party ni Gabriel | Tiệc khủng long của Bảo | 乐乐的恐龙派对 | 도윤이의 공룡 파티 | Динозавровая вечеринка Лёвы | حفلة الديناصورات ليوسف
Chloe | Clara | Ximena | Chloé | Chloe | Chi | 可可 | 채원 | Ксюша | شذى
Thank you for celebrating | Obrigada por comemorar | Gracias por celebrar | Merci d'avoir fêté ça | Salamat sa pakikipagdiwang | Cảm ơn đã chung vui | 谢谢你来庆祝 | 축하해 줘서 고마워 | Спасибо, что праздновали | شكرًا للاحتفال
with me! | comigo! | conmigo! | avec moi ! | kasama ko! | cùng mình! | 和我一起！ | 함께! | со мной! | معي!
CHEERS TO | Um brinde ao | Brindemos por | Santé à | Cheers kay | Nâng ly chúc | 敬 | 건배, | За | نخب
Robert | Roberto | Roberto | Robert | Roberto | Tuấn | 建国 | 영수 | Роберта | رامي
FIFTY AND FABULOUS | 50 e fabuloso | 50 y fabuloso | 50 ans et fabuleux | 50 at fabulous | 50 và tuyệt vời | 五十岁，依然精彩 | 50, 여전히 멋져 | 50 и великолепен | خمسون ورائع
Oh, baby! | Oba, um bebê! | ¡Ay, bebé! | Oh, bébé ! | Oh, baby! | Ôi, em bé! | 哇，宝宝！ | 오, 아기! | Ах, малыш! | يا للطفل!
Thank you for showering us with love. | Obrigado por nos encher de amor. | Gracias por llenarnos de amor. | Merci de nous avoir couverts d'amour. | Salamat sa pagbuhos ng pagmamahal. | Cảm ơn đã dành cho chúng tôi thật nhiều yêu thương. | 谢谢你们给予我们满满的爱。 | 사랑을 가득 보내 줘서 고마워요. | Спасибо, что окружили нас любовью. | شكرًا لإغراقنا بالحب.
Baby Johnson | Bebê Oliveira | Bebé López | Bébé Bernard | Baby Reyes | Bé nhà Trần | 李家宝宝 | 이씨네 아기 | Малыш Петровых | طفل آل حسن
Coming May 2027 | Chega em maio de 2027 | Llega en mayo de 2027 | Arrive en mai 2027 | Darating sa Mayo 2027 | Chào đời tháng 5, 2027 | 2027年5月见 | 2027년 5월에 만나요 | Ждём в мае 2027 | قادم في مايو 2027
BABY SHOWER | Chá de bebê | Baby shower | Baby shower | Baby shower | Tiệc mừng em bé | 迎婴派对 | 베이비 샤워 | Бэби-шауэр | حفلة استقبال المولود
Little one on the way | Um pequenino a caminho | Un pequeñito en camino | Un petit bout en route | May munting darating | Bé yêu sắp chào đời | 小宝贝在路上 | 아기가 오고 있어요 | Малыш уже в пути | صغير في الطريق
Celebrating Ana & Felipe | Celebrando Ana & Felipe | Celebrando a Ana y Felipe | On fête Claire et Félix | Ipinagdiriwang sina Ana at Felipe | Chúc mừng Lan & Phúc | 为小丽和飞飞庆祝 | 지은 & 현우를 축하하며 | Празднуем с Анной и Филиппом | نحتفل بسارة وفيصل
HAPPY RETIREMENT | Feliz aposentadoria | Feliz jubilación | Bonne retraite | Maligayang pagreretiro | Chúc mừng nghỉ hưu | 退休快乐 | 행복한 은퇴 | Счастливой пенсии | تقاعد سعيد
Officially off the clock | Oficialmente de folga | Oficialmente libre | Officiellement en congé | Opisyal nang off-duty | Chính thức hết giờ làm | 正式下班啦 | 공식 퇴근 | Официально свободен | رسميًا خارج الدوام
Thank you, Linda, for 32 amazing years | Obrigado, Linda, por 32 anos incríveis | Gracias, Linda, por 32 años increíbles | Merci, Linda, pour 32 années formidables | Salamat, Linda, sa 32 kamangha-manghang taon | Cảm ơn chị Linh vì 32 năm tuyệt vời | 感谢琳达32年的付出 | 린다, 멋진 32년 고마워요 | Спасибо, Линда, за 32 чудесных года | شكرًا يا ليندا على 32 عامًا رائعة
Happy retirement, Linda! | Feliz aposentadoria, Linda! | ¡Feliz jubilación, Linda! | Bonne retraite, Linda ! | Maligayang pagreretiro, Linda! | Chúc chị Linh nghỉ hưu vui vẻ! | 琳达，退休快乐！ | 린다, 행복한 은퇴! | Счастливой пенсии, Линда! | تقاعد سعيد يا ليندا!
Thanks for an amazing year, team! | Obrigado pelo ano incrível, equipe! | ¡Gracias por un año increíble, equipo! | Merci pour cette année incroyable, l'équipe ! | Salamat sa kamangha-manghang taon, team! | Cảm ơn cả đội vì một năm tuyệt vời! | 感谢团队精彩的一年！ | 멋진 한 해 고마워요, 팀! | Спасибо за потрясающий год, команда! | شكرًا يا فريق على عام رائع!
Brightline Holiday Party | Festa de fim de ano Brightline | Posada Brightline | Fête de fin d'année Brightline | Brightline Holiday Party | Tiệc cuối năm Brightline | Brightline 节日派对 | Brightline 연말 파티 | Новогодний корпоратив Brightline | حفلة Brightline للأعياد
Summit 2027 | Summit 2027 | Summit 2027 | Summit 2027 | Summit 2027 | Hội nghị 2027 | 2027峰会 | 2027 서밋 | Саммит 2027 | قمة 2027
AGENDA · SPEAKERS · WI-FI | Agenda · Palestrantes · Wi-Fi | Agenda · Ponentes · Wi-Fi | Programme · Intervenants · Wi-Fi | Agenda · Speakers · Wi-Fi | Lịch trình · Diễn giả · Wi-Fi | 议程 · 演讲嘉宾 · Wi-Fi | 일정 · 연사 · 와이파이 | Программа · Спикеры · Wi-Fi | البرنامج · المتحدثون · الواي فاي
Scan for the agenda | Escaneie para ver a agenda | Escanea para ver la agenda | Scannez pour le programme | I-scan para sa agenda | Quét để xem lịch trình | 扫码查看议程 | 스캔해서 일정 보기 | Сканируйте, чтобы открыть программу | امسح لرؤية البرنامج
ISABELLA | Isabela | Isabella | Isabelle | Isabella | Yến | 依依 | 이서 | Белла | إسراء
Mis quince años | Meus quinze anos | Mis quince años | Mes quinze ans | Aking ika-15 kaarawan | Sinh nhật 15 tuổi | 我的十五岁 | 나의 열다섯 살 | Мои пятнадцать | عامي الخامس عشر
Houston, Texas | Houston, Texas | Houston, Texas | Houston, Texas | Houston, Texas | Houston, Texas | 休斯敦，得克萨斯州 | 휴스턴, 텍사스 | Хьюстон, Техас | هيوستن، تكساس
LAKE LANIER, GA | Lago Lanier, Geórgia | Lago Lanier, Georgia | Lac Lanier, Géorgie | Lake Lanier, GA | Hồ Lanier, Georgia | 拉尼尔湖，佐治亚州 | 레이니어 호수, 조지아 | Озеро Ланье, Джорджия | بحيرة لانيير، جورجيا
LAKE LANIER | Lago Lanier | Lago Lanier | Lac Lanier | Lake Lanier | Hồ Lanier | 拉尼尔湖 | 레이니어 호수 | Озеро Ланье | بحيرة لانيير
¡VAMOS A CELEBRAR! | Vamos celebrar! | ¡Vamos a celebrar! | On fait la fête ! | Magdiwang tayo! | Cùng ăn mừng nào! | 一起庆祝吧！ | 함께 축하해요! | Давайте праздновать! | هيا نحتفل!
Fiesta! | Festa! | ¡Fiesta! | Fiesta ! | Fiesta! | Tiệc thôi! | 派对！ | 피에스타! | Фиеста! | فييستا!
Thank you for coming | Obrigado por vir | Gracias por venir | Merci d'être venus | Salamat sa pagdalo | Cảm ơn đã đến | 谢谢光临 | 와 주셔서 감사해요 | Спасибо, что пришли | شكرًا لحضوركم
Thanks for coming | Obrigado por vir | Gracias por venir | Merci d'être venus | Salamat sa pagdalo | Cảm ơn đã đến | 谢谢光临 | 와 주셔서 감사해요 | Спасибо, что пришли | شكرًا لحضوركم
CINCO DE MAYO | Cinco de Mayo | Cinco de Mayo | Cinco de Mayo | Cinco de Mayo | Cinco de Mayo | 五月五日节 | 싱코 데 마요 | Синко де Майо | سينكو دي مايو
VACATION BIBLE SCHOOL | Escola Bíblica de Férias | Escuela Bíblica de Vacaciones | École biblique de vacances | Vacation Bible School | Trại Kinh Thánh hè | 暑期圣经学校 | 여름 성경학교 | Летняя библейская школа | مدرسة الكتاب المقدس الصيفية
Shine bright! | Brilhe! | ¡Brilla! | Brille ! | Magningning! | Tỏa sáng nhé! | 闪闪发光！ | 환하게 빛나라! | Сияй ярко! | تألّق!
June 14 – 18, 2027 · Ages 4 to 12 · Free | 14 a 18 de junho de 2027 · 4 a 12 anos · Grátis | 14 al 18 de junio de 2027 · De 4 a 12 años · Gratis | 14 – 18 juin 2027 · De 4 à 12 ans · Gratuit | Hunyo 14 – 18, 2027 · Edad 4 hanggang 12 · Libre | 14 – 18 tháng 6, 2027 · 4 đến 12 tuổi · Miễn phí | 2027年6月14–18日 · 4至12岁 · 免费 | 2027년 6월 14–18일 · 4~12세 · 무료 | 14–18 июня 2027 · 4–12 лет · Бесплатно | 14 – 18 يونيو 2027 · من 4 إلى 12 سنة · مجانًا
Grace Community | Comunidade Graça | Comunidad Gracia | Communauté Grâce | Grace Community | Cộng đoàn Ân Điển | 恩典社区 | 은혜 공동체 | Община «Благодать» | مجتمع النعمة
LET’S PARTY | Bora festejar | A festejar | C'est la fête | Party na | Quẩy thôi | 开派对啦 | 파티하자 | Время тусить | هيا نحتفل
Dirty thirty | Trintou | Treintona y feliz | La trentaine | Dirty thirty | Tuổi 30 rực rỡ | 三十而立 | 서른 살 파티 | Тридцатник | الثلاثين
Chloe turns 16! | A Clara faz 16! | ¡Ximena cumple 16! | Chloé a 16 ans ! | 16 na si Chloe! | Chi tròn 16! | 可可16岁啦！ | 채원이 16살! | Ксюше 16! | شذى تبلغ 16!
Robert’s birthday bash | A festança do Roberto | La gran fiesta de Roberto | La grande fête de Robert | Birthday bash ni Roberto | Tiệc sinh nhật của chú Tuấn | 建国的生日大派对 | 영수의 생일 파티 | День рождения Роберта | حفلة عيد ميلاد رامي
CELEBRATING | Celebrando | Celebrando a | On fête | Ipinagdiriwang si | Mừng | 庆祝 | 축하합니다 | Празднуем | نحتفل بـ
Grandma Rosa | Vovó Rosa | Abuela Rosa | Mamie Rose | Lola Rosa | Bà Hồng | 秀英奶奶 | 순자 할머니 | Бабушка Роза | الجدة روز
90 years young | 90 anos de juventude | 90 años de juventud | 90 ans de jeunesse | 90 taong bata pa rin | 90 năm vẫn trẻ | 90岁，依然年轻 | 90세, 여전히 청춘 | 90 лет молодости | 90 عامًا من الشباب
Welcome, baby Mia | Bem-vinda, bebê Mia | Bienvenida, bebé Mía | Bienvenue, bébé Mia | Maligayang pagdating, baby Mia | Chào bé My | 欢迎米米宝宝 | 어서 와, 아기 미아 | Добро пожаловать, малышка Мия | أهلًا بالطفلة ميا
Garcia Reunion | Reencontro dos Silva | Reunión de los García | Réunion des Martin | Reunion ng mga Santos | Họp mặt nhà Phạm | 王家团聚 | 김씨네 가족 모임 | Встреча Ивановых | لمّ شمل آل أحمد
FAMILY REUNION | Reencontro de família | Reunión familiar | Réunion de famille | Family reunion | Họp mặt gia đình | 家庭聚会 | 가족 모임 | Семейная встреча | لمّ شمل العائلة
The Garcias\\n2027 | Os Silva\\n2027 | Los García\\n2027 | Les Martin\\n2027 | Ang mga Santos\\n2027 | Nhà Phạm\\n2027 | 王家\\n2027 | 김씨네\\n2027 | Ивановы\\n2027 | آل أحمد\\n2027
With love | Com carinho | Con cariño | Avec amour | Nagmamahal | Thương mến | 满怀爱意 | 사랑을 담아 | С любовью | مع الحب
Scan and add your pictures to the party album. | Escaneie e coloque suas fotos no álbum da festa. | Escanea y agrega tus fotos al álbum de la fiesta. | Scannez et ajoutez vos photos à l'album de la fête. | I-scan at idagdag ang litrato mo sa album ng party. | Quét và thêm ảnh vào album bữa tiệc. | 扫码把照片加入派对相册。 | 스캔해서 파티 앨범에 사진을 올려 주세요. | Сканируйте и добавьте фото в альбом праздника. | امسح وأضف صورك إلى ألبوم الحفلة.
The agenda | A agenda | La agenda | Le programme | Ang agenda | Lịch trình | 议程 | 일정 | Программа | البرنامج
Speakers, Wi-Fi and the map. | Palestrantes, Wi-Fi e mapa. | Ponentes, Wi-Fi y mapa. | Intervenants, Wi-Fi et plan. | Speakers, Wi-Fi at mapa. | Diễn giả, Wi-Fi và bản đồ. | 演讲嘉宾、Wi-Fi 和地图。 | 연사, 와이파이, 지도. | Спикеры, Wi-Fi и карта. | المتحدثون والواي فاي والخريطة.
""")))
