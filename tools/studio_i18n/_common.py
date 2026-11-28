"""Words many sets share: the sample people (local names, not translations), family words, days and short labels."""
from studio_i18n import make, rows

COMMON = make(rows("""
SCAN ME | Escaneie | Escanéame | Scannez-moi | I-scan ako | Quét tôi | 扫一扫 | 스캔하세요 | Сканируй | امسحني
FOR YOU | Para você | Para ti | Pour vous | Para sa iyo | Cho bạn | 给你 | 당신에게 | Вам | لك
FOR THEM | Para o amigo | Para tu amigo | Pour votre ami | Para sa kaibigan | Cho bạn bè | 给朋友 | 친구에게 | Другу | لصديقك
ADMIT ONE | Ingresso | Entrada | Entrée | Tiket | Vé vào cửa | 入场券 | 입장권 | Вход | تذكرة دخول
NEXT | Próxima | Próxima | Prochain | Susunod | Lần tới | 下次 | 다음 | Далее | القادم
MARCH | Março | Marzo | Mars | Marso | Tháng 3 | 三月 | 3월 | Март | مارس
FILTER | Filtro | Filtro | Filtre | Filter | Lọc | 滤网 | 필터 | Фильтр | الفلتر
TAX | Impostos | Impuestos | Impôts | Buwis | Thuế | 报税 | 세금 | Налоги | الضرائب
# ---- the sample people: a name that family would have in each country
Olivia | Alice | Valentina | Louise | Althea | An | 小雨 | 서아 | Алиса | ليان
Olivia Rose | Alice Maria | Valentina Rosa | Louise Rose | Althea Rose | An Nhiên | 小雨 | 서아 | Алиса | ليان
Emma | Helena | Sofía | Jade | Bea | Mai | 朵朵 | 하윤 | Маша | مريم
Leo | Leo | Mateo | Gabriel | Gabriel | Bảo | 乐乐 | 도윤 | Лёва | يوسف
Baby Leo | Bebê Leo | Bebé Mateo | Bébé Gabriel | Baby Gabriel | Bé Bảo | 乐乐宝宝 | 아기 도윤 | Малыш Лёва | الطفل يوسف
Noah | Gael | Santiago | Noah | Noah | Khang | 安安 | 시우 | Миша | نوح
Ana | Ana | Ana | Claire | Ana | Lan | 小丽 | 지은 | Анна | سارة
Ana & Leo | Ana & Leo | Ana & Mateo | Claire & Gabriel | Ana & Gabriel | Lan & Bảo | 小丽 & 乐乐 | 지은 & 도윤 | Анна и Лёва | سارة ويوسف
Mom | Mãe | Mamá | Maman | Nanay | Mẹ | 妈妈 | 엄마 | Мама | ماما
Dad | Pai | Papá | Papa | Tatay | Bố | 爸爸 | 아빠 | Папа | بابا
Love, Mom & Dad | Com amor, mamãe e papai | Con amor, mamá y papá | Avec amour, Maman et Papa | Nagmamahal, Nanay at Tatay | Thương con, bố mẹ | 爱你的爸爸妈妈 | 사랑해, 엄마 아빠가 | С любовью, мама и папа | مع الحب، ماما وبابا
The Garcias | Os Silva | Los García | Les Martin | Ang mga Santos | Nhà Phạm | 王家 | 김씨네 | Ивановы | آل أحمد
The Garcia Family | Família Silva | Familia García | Famille Martin | Pamilya Santos | Gia đình Phạm | 王家 | 김씨네 가족 | Семья Ивановых | عائلة أحمد
The Parkers | Os Oliveira | Los López | Les Bernard | Ang mga Reyes | Nhà Trần | 李家 | 이씨네 | Петровы | آل حسن
The Parker Family | Família Oliveira | Familia López | Famille Bernard | Pamilya Reyes | Gia đình Trần | 李家 | 이씨네 가족 | Семья Петровых | عائلة حسن
The Smiths | Os Souza | Los Martínez | Les Dubois | Ang mga Cruz | Nhà Lê | 张家 | 박씨네 | Смирновы | آل علي
The Kims | Os Santos | Los Rodríguez | Les Petit | Ang mga Garcia | Nhà Hoàng | 刘家 | 정씨네 | Кузнецовы | آل خالد
The Johnsons | Os Oliveira | Los López | Les Bernard | Ang mga Reyes | Nhà Trần | 李家 | 이씨네 | Петровы | آل حسن
The Millers | Os Santos | Los Rodríguez | Les Petit | Ang mga Garcia | Nhà Hoàng | 刘家 | 정씨네 | Кузнецовы | آل خالد
G | S | G | M | S | P | 王 | 김 | И | أ
J | O | L | B | R | T | 李 | 이 | П | ح
M | S | R | P | G | H | 刘 | 정 | К | خ
Love, the Garcias | Com carinho, os Silva | Con cariño, los García | Bisous, les Martin | Nagmamahal, ang mga Santos | Thương mến, nhà Phạm | 王家敬上 | 사랑을 담아, 김씨네 | С любовью, Ивановы | مع الحب، آل أحمد
Love, the Garcia family | Com carinho, família Silva | Con cariño, la familia García | Bisous, la famille Martin | Nagmamahal, pamilya Santos | Thương mến, gia đình Phạm | 王家敬上 | 사랑을 담아, 김씨네 가족 | С любовью, семья Ивановых | مع الحب، عائلة أحمد
THE GARCIAS · 2026 | Os Silva · 2026 | Los García · 2026 | Les Martin · 2026 | Ang mga Santos · 2026 | Nhà Phạm · 2026 | 王家 · 2026 | 김씨네 · 2026 | Ивановы · 2026 | آل أحمد · 2026
THE GARCIA FAMILY · 2026 | Família Silva · 2026 | Familia García · 2026 | Famille Martin · 2026 | Pamilya Santos · 2026 | Gia đình Phạm · 2026 | 王家 · 2026 | 김씨네 가족 · 2026 | Семья Ивановых · 2026 | عائلة أحمد · 2026
Ana · Carlos · Sofia · Leo | Ana · Pedro · Sofia · Lucas | Ana · Carlos · Sofía · Leo | Claire · Julien · Léa · Hugo | Ana · Jose · Maria · Miguel | Lan · Minh · An · Bảo | 小丽 · 大伟 · 欣欣 · 浩浩 | 지은 · 민준 · 서연 · 도윤 | Анна · Сергей · Маша · Лёва | سارة · أحمد · ليلى · يوسف
Important numbers | Telefones importantes | Números importantes | Numéros importants | Mahahalagang numero | Số điện thoại quan trọng | 重要电话 | 중요한 번호 | Важные номера | أرقام مهمة
Emergency | Emergência | Emergencias | Urgences | Emergency | Cấp cứu | 紧急电话 | 응급 | Экстренная служба | الطوارئ
Neighbor | Vizinho | Vecino | Voisin | Kapitbahay | Hàng xóm | 邻居 | 이웃 | Сосед | الجار
Family | Família | Familia | Famille | Pamilya | Gia đình | 家人 | 가족 | Семья | العائلة
Grateful | Gratidão | Agradecidos | Reconnaissants | Nagpapasalamat | Biết ơn | 感恩 | 감사 | Благодарны | ممتنّون
GRATEFUL · 2026 | Gratidão · 2026 | Agradecidos · 2026 | Reconnaissants · 2026 | Nagpapasalamat · 2026 | Biết ơn · 2026 | 感恩 · 2026 | 감사 · 2026 | Благодарны · 2026 | ممتنّون · 2026
Merry Christmas | Feliz Natal | Feliz Navidad | Joyeux Noël | Maligayang Pasko | Giáng sinh vui vẻ | 圣诞快乐 | 메리 크리스마스 | С Рождеством | عيد ميلاد مجيد
# ---- the week
Thank you | Obrigado | Gracias | Merci | Salamat | Cảm ơn | 谢谢 | 감사합니다 | Спасибо | شكرًا
Party time! | Hora da festa! | ¡Hora de la fiesta! | C'est la fête ! | Party na! | Tiệc thôi! | 派对时间！ | 파티 시간! | Время праздника! | وقت الحفلة!
Congrats, Grad! | Parabéns, formando! | ¡Felicidades, graduado! | Bravo, diplômé ! | Congrats, Grad! | Chúc mừng tốt nghiệp! | 毕业快乐！ | 졸업 축하해! | Поздравляем, выпускник! | مبروك التخرّج!
So proud of you | Muito orgulho de você | Muy orgullosos de ti | Tellement fiers de toi | Ipinagmamalaki ka namin | Tự hào về con | 真为你骄傲 | 정말 자랑스러워 | Мы так гордимся тобой | فخورون بك جدًا
Just Married | Recém-casados | Recién casados | Jeunes mariés | Bagong kasal | Vừa cưới | 新婚快乐 | 갓 결혼했어요 | Молодожёны | عروسان جديدان
Happy holidays | Boas festas | Felices fiestas | Joyeuses fêtes | Maligayang pista | Chúc mừng ngày lễ | 节日快乐 | 즐거운 연휴 | С праздниками | أعياد سعيدة
Thanks for coming to my party | Obrigada por vir na minha festa | Gracias por venir a mi fiesta | Merci d'être venu à ma fête | Salamat sa pagpunta sa party ko | Cảm ơn đã đến dự tiệc của mình | 谢谢你来参加我的派对 | 내 파티에 와 줘서 고마워 | Спасибо, что пришёл на мой праздник | شكرًا لحضورك حفلتي
Share your photos! | Compartilhe suas fotos! | ¡Comparte tus fotos! | Partagez vos photos ! | I-share ang inyong mga litrato! | Chia sẻ ảnh của bạn! | 分享你的照片！ | 사진을 공유해 주세요! | Поделитесь фото! | شاركوا صوركم!
Asheville | Asheville | Asheville | Asheville | Asheville | Asheville | 阿什维尔 | 애슈빌 | Ашвилл | آشفيل
Chicago | Chicago | Chicago | Chicago | Chicago | Chicago | 芝加哥 | 시카고 | Чикаго | شيكاغو
Nashville | Nashville | Nashville | Nashville | Nashville | Nashville | 纳什维尔 | 내슈빌 | Нэшвилл | ناشفيل
Jordan | Gabriel | Diego | Lucas | Paolo | Huy | 子轩 | 지훈 | Артём | آدم
Sofia | Sofia | Lucía | Léa | Maria | An | 欣欣 | 서연 | Соня | ليلى
RIVERSIDE TIGERS | Tigres do Rio | Tigres del Río | Tigres de la Rivière | Riverside Tigers | Hổ Ven Sông | 河畔猛虎队 | 리버사이드 타이거즈 | Тигры | نمور النهر
Riverside | Riverside | Riverside | Riverside | Riverside | Riverside | 河畔 | 리버사이드 | Риверсайд | ريفرسايد
Be kind | Seja gentil | Sé amable | Sois gentil | Maging mabait | Hãy tử tế | 善待他人 | 친절하기 | Будь добрым | كن لطيفًا
SUMMER 2027 | Verão 2027 | Verano 2027 | Été 2027 | Tag-init 2027 | Mùa hè 2027 | 2027夏 | 2027 여름 | Лето 2027 | صيف 2027
Sun, sand and us | Sol, areia e nós | Sol, arena y nosotros | Soleil, sable et nous | Araw, buhangin at tayo | Nắng, cát và chúng ta | 阳光、沙滩和我们 | 햇살, 모래, 그리고 우리 | Солнце, песок и мы | شمس ورمال ونحن
Sun, sand & us | Sol, areia & nós | Sol, arena & nosotros | Soleil, sable & nous | Araw, buhangin & tayo | Nắng, cát & chúng ta | 阳光、沙滩和我们 | 햇살, 모래, 그리고 우리 | Солнце, песок и мы | شمس ورمال ونحن
OUTER BANKS | Outer Banks | Outer Banks | Outer Banks | Outer Banks | Outer Banks | 外滩群岛 | 아우터 뱅크스 | Аутер-Бэнкс | أوتر بانكس
Best trip ever | A melhor viagem de todas | El mejor viaje de todos | Le meilleur voyage | Pinakamagandang biyahe | Chuyến đi tuyệt nhất | 最棒的旅行 | 최고의 여행 | Лучшая поездка | أفضل رحلة على الإطلاق
Monday | Segunda | Lunes | Lundi | Lunes | Thứ Hai | 周一 | 월요일 | Понедельник | الإثنين
Tuesday | Terça | Martes | Mardi | Martes | Thứ Ba | 周二 | 화요일 | Вторник | الثلاثاء
Wednesday | Quarta | Miércoles | Mercredi | Miyerkules | Thứ Tư | 周三 | 수요일 | Среда | الأربعاء
Thursday | Quinta | Jueves | Jeudi | Huwebes | Thứ Năm | 周四 | 목요일 | Четверг | الخميس
Friday | Sexta | Viernes | Vendredi | Biyernes | Thứ Sáu | 周五 | 금요일 | Пятница | الجمعة
Saturday | Sábado | Sábado | Samedi | Sabado | Thứ Bảy | 周六 | 토요일 | Суббота | السبت
Sunday | Domingo | Domingo | Dimanche | Linggo | Chủ nhật | 周日 | 일요일 | Воскресенье | الأحد
FREE | Grátis | Gratis | Gratuit | Libre | Miễn phí | 免费 | 무료 | Бесплатно | مجانًا
always | sempre | siempre | toujours | palagi | luôn luôn | 永远 | 언제나 | всегда | دائمًا
Mon | Seg | Lun | Lun | Lun | T2 | 周一 | 월 | Пн | الإثنين
Tue | Ter | Mar | Mar | Mar | T3 | 周二 | 화 | Вт | الثلاثاء
Wed | Qua | Mié | Mer | Miy | T4 | 周三 | 수 | Ср | الأربعاء
Thu | Qui | Jue | Jeu | Huw | T5 | 周四 | 목 | Чт | الخميس
Fri | Sex | Vie | Ven | Biy | T6 | 周五 | 금 | Пт | الجمعة
Sat | Sáb | Sáb | Sam | Sab | T7 | 周六 | 토 | Сб | السبت
Sun | Dom | Dom | Dim | Lin | CN | 周日 | 일 | Вс | الأحد
# ---- home words
Home sweet home | Lar doce lar | Hogar dulce hogar | Foyer, doux foyer | Tahanan kong mahal | Nhà là nơi ấm áp nhất | 家，甜蜜的家 | 즐거운 나의 집 | Дом, милый дом | بيتي الحلو
Welcome home | Bem-vindos ao lar | Bienvenidos a casa | Bienvenue à la maison | Maligayang pag-uwi | Chào mừng về nhà | 欢迎回家 | 어서 와, 집이야 | Добро пожаловать домой | أهلًا بك في البيت
Love lives here | Aqui mora o amor | Aquí vive el amor | Ici habite l'amour | Dito nakatira ang pag-ibig | Nơi đây có tình yêu | 爱住在这里 | 사랑이 사는 곳 | Здесь живёт любовь | هنا يسكن الحب
"""))
