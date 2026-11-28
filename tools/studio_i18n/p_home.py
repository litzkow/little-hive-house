"""Home: first homes, house rules, Wi-Fi, important numbers."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
Our first home | Nossa primeira casa | Nuestro primer hogar | Notre première maison | Ang una naming tahanan | Ngôi nhà đầu tiên | 我们的第一个家 | 우리의 첫 집 | Наш первый дом | بيتنا الأول
1412 MAGNOLIA LANE · 2026 | Rua das Magnólias, 1412 · 2026 | Calle Magnolia 1412 · 2026 | 1412 allée des Magnolias · 2026 | 1412 Magnolia St. · 2026 | 1412 đường Mộc Lan · 2026 | 木兰路1412号 · 2026 | 목련길 1412 · 2026 | ул. Магнолий, 1412 · 2026 | 1412 شارع الماغنوليا · 2026
1412 MAGNOLIA LANE | Rua das Magnólias, 1412 | Calle Magnolia 1412 | 1412 allée des Magnolias | 1412 Magnolia St. | 1412 đường Mộc Lan | 木兰路1412号 | 목련길 1412 | ул. Магнолий, 1412 | 1412 شارع الماغنوليا
1412 MAGNOLIA LN | Rua das Magnólias, 1412 | Calle Magnolia 1412 | 1412 allée des Magnolias | 1412 Magnolia St. | 1412 đường Mộc Lan | 木兰路1412号 | 목련길 1412 | ул. Магнолий, 1412 | 1412 شارع الماغنوليا
MAGNOLIA LANE | Rua das Magnólias | Calle Magnolia | Allée des Magnolias | Magnolia St. | Đường Mộc Lan | 木兰路 | 목련길 | ул. Магнолий | شارع الماغنوليا
OAK STREET · 2026 | Rua dos Carvalhos · 2026 | Calle Roble · 2026 | Rue des Chênes · 2026 | Oak St. · 2026 | Đường Sồi · 2026 | 橡树街 · 2026 | 참나무길 · 2026 | ул. Дубовая · 2026 | شارع البلوط · 2026
12 MAPLE AVENUE | Avenida dos Bordos, 12 | Avenida Arce 12 | 12 avenue des Érables | 12 Maple Ave. | 12 đại lộ Phong | 枫树大道12号 | 단풍나무길 12 | ул. Кленовая, 12 | 12 شارع القيقب
LAKE COTTAGE | Casa do lago | Cabaña del lago | Chalet du lac | Bahay sa lawa | Nhà bên hồ | 湖畔小屋 | 호숫가 오두막 | Домик у озера | كوخ البحيرة
P | O | L | B | R | T | 李 | 이 | П | ح
S | S | M | D | C | L | 张 | 박 | С | ع
K | S | R | P | G | H | 刘 | 정 | К | خ
New home | Casa nova | Nuevo hogar | Nouvelle maison | Bagong tahanan | Nhà mới | 新家 | 새 집 | Новый дом | بيت جديد
NEW HOME · 2026 | Casa nova · 2026 | Nuevo hogar · 2026 | Nouvelle maison · 2026 | Bagong tahanan · 2026 | Nhà mới · 2026 | 新家 · 2026 | 새 집 · 2026 | Новый дом · 2026 | بيت جديد · 2026
We bought a house! | Compramos uma casa! | ¡Compramos una casa! | On a acheté une maison ! | Bumili kami ng bahay! | Chúng tôi mua nhà rồi! | 我们买房啦！ | 우리 집 샀어요! | Мы купили дом! | اشترينا بيتًا!
THE PARKERS · 2026 | Os Oliveira · 2026 | Los López · 2026 | Les Bernard · 2026 | Ang mga Reyes · 2026 | Nhà Trần · 2026 | 李家 · 2026 | 이씨네 · 2026 | Петровы · 2026 | آل حسن · 2026
Guest Wi-Fi | Wi-Fi das visitas | Wi-Fi para invitados | Wi-Fi des invités | Wi-Fi para sa bisita | Wi-Fi cho khách | 访客 Wi-Fi | 손님용 와이파이 | Wi-Fi для гостей | واي فاي للضيوف
Scan to join our Wi-Fi. | Aponte a câmera para entrar no nosso Wi-Fi. | Escanea para conectarte a nuestro Wi-Fi. | Scannez pour rejoindre notre Wi-Fi. | I-scan para makakonekta sa aming Wi-Fi. | Quét để vào Wi-Fi nhà mình. | 扫码连接我们的 Wi-Fi。 | 스캔하면 와이파이 연결 | Наведите камеру, чтобы подключиться к Wi-Fi. | امسح للاتصال بشبكة الواي فاي.
Free Wi-Fi | Wi-Fi grátis | Wi-Fi gratis | Wi-Fi gratuit | Libreng Wi-Fi | Wi-Fi miễn phí | 免费 Wi-Fi | 무료 와이파이 | Бесплатный Wi-Fi | واي فاي مجاني
Parker Home | Casa dos Oliveira | Casa López | Maison Bernard | Tahanan ng mga Reyes | Nhà họ Trần | 李家 | 이씨네 집 | Дом Петровых | بيت آل حسن
Password inside | Senha aqui dentro | Contraseña adentro | Mot de passe à l'intérieur | Nasa loob ang password | Mật khẩu ở bên trong | 密码在里面 | 비밀번호는 안에 | Пароль внутри | كلمة السر بالداخل
House rules | Regras da casa | Reglas de la casa | Règles de la maison | Patakaran sa bahay | Nội quy nhà mình | 家规 | 우리 집 규칙 | Правила дома | قواعد البيت
The Parker home | A casa dos Oliveira | La casa de los López | La maison des Bernard | Ang tahanan ng mga Reyes | Nhà họ Trần | 李家 | 이씨네 집 | Дом Петровых | بيت آل حسن
Be kind | Seja gentil | Sé amable | Sois gentil | Maging mabait | Hãy tử tế | 善待他人 | 친절하기 | Будь добрым | كن لطيفًا
Say please | Peça por favor | Di por favor | Dis s'il te plaît | Magsabi ng paki | Nói làm ơn | 说"请" | "부탁해요" 말하기 | Говори «пожалуйста» | قل من فضلك
Clean up after you | Arrume a sua bagunça | Recoge lo que usas | Range après toi | Magligpit pagkatapos | Dọn dẹp sau khi dùng | 自己收拾干净 | 쓴 건 치우기 | Убирай за собой | نظّف بعدك
Hug often | Abrace sempre | Abraza seguido | Fais des câlins souvent | Madalas na yumakap | Ôm nhau thật nhiều | 常常拥抱 | 자주 안아 주기 | Обнимайтесь чаще | عانق كثيرًا
Laugh a lot | Ria muito | Ríe mucho | Ris beaucoup | Tumawa nang madalas | Cười thật nhiều | 多多欢笑 | 많이 웃기 | Смейся побольше | اضحك كثيرًا
Important numbers | Telefones importantes | Números importantes | Numéros importants | Mahahalagang numero | Số điện thoại quan trọng | 重要电话 | 중요한 번호 | Важные номера | أرقام مهمة
Emergency | Emergência | Emergencias | Urgences | Emergency | Cấp cứu | 紧急电话 | 응급 | Экстренная служба | الطوارئ
Poison control | Centro de intoxicações | Control de envenenamiento | Centre antipoison | Poison control | Trung tâm chống độc | 中毒急救 | 중독 상담 | Токсикологический центр | مركز السموم
Neighbor | Vizinho | Vecino | Voisin | Kapitbahay | Hàng xóm | 邻居 | 이웃 | Сосед | الجار
Welcome home! | Bem-vindos à casa nova! | ¡Bienvenidos a casa! | Bienvenue chez vous ! | Maligayang pagdating sa bahay! | Chào mừng về nhà mới! | 欢迎回家！ | 새 집 축하해요! | С новосельем! | أهلًا بكم في بيتكم!
So happy for you. Love, the Reyes family | Muito felizes por vocês. Com carinho, família Pereira | Muy felices por ustedes. Con cariño, la familia Torres | Tellement heureux pour vous. Bisous, la famille Laurent | Masayang-masaya kami para sa inyo. Nagmamahal, pamilya Dela Cruz | Mừng cho cả nhà. Thương, gia đình Võ | 真为你们高兴。赵家敬上 | 정말 축하해요. 사랑을 담아, 윤씨네 | Так рады за вас. С любовью, семья Морозовых | سعداء جدًا لأجلكم. مع الحب، عائلة يوسف
Where our story begins | Onde nossa história começa | Donde empieza nuestra historia | Là où commence notre histoire | Kung saan nagsisimula ang aming kuwento | Nơi câu chuyện bắt đầu | 我们故事开始的地方 | 우리 이야기가 시작되는 곳 | Здесь начинается наша история | حيث تبدأ قصتنا
Keys, boxes and a whole lot of love | Chaves, caixas e muito amor | Llaves, cajas y mucho amor | Des clés, des cartons et beaucoup d'amour | Susi, kahon at maraming pagmamahal | Chìa khóa, thùng đồ và thật nhiều yêu thương | 钥匙、纸箱和满满的爱 | 열쇠, 상자, 그리고 가득한 사랑 | Ключи, коробки и море любви | مفاتيح وصناديق وحب كثير
Josh & Emily | Lucas & Bruna | Diego & Lucía | Thomas & Camille | Paolo & Bea | Huy & Ngọc | 浩 & 静 | 현우 & 수빈 | Дима и Катя | عمر وهند
Welcome, friends | Bem-vindos, amigos | Bienvenidos, amigos | Bienvenue, les amis | Maligayang pagdating, mga kaibigan | Chào mừng các bạn | 欢迎朋友们 | 어서 와요, 친구들 | Добро пожаловать, друзья | أهلًا يا أصدقاء
Kick off your shoes and stay a while | Tire os sapatos e fique à vontade | Quítate los zapatos y quédate un rato | Enlève tes chaussures et reste un peu | Hubarin ang sapatos at magtagal ka | Cởi giày ra và ở lại chơi | 脱下鞋子，多待一会儿 | 신발 벗고 편히 쉬어 가요 | Разувайся и оставайся подольше | اخلع حذاءك وابقَ قليلًا
""")))
