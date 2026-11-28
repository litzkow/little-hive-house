"""Grandparents: Grandma's kitchen, Grandpa's garage, numbers for them."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
Grandma’s Kitchen | Cozinha da Vovó | La cocina de la abuela | La cuisine de Mamie | Kusina ni Lola | Bếp của bà | 奶奶的厨房 | 할머니의 부엌 | Бабушкина кухня | مطبخ الجدة
LOVE IS THE SECRET INGREDIENT | O amor é o ingrediente secreto | El amor es el ingrediente secreto | L'amour est l'ingrédient secret | Pag-ibig ang sikretong sangkap | Tình yêu là gia vị bí mật | 爱是秘密配方 | 사랑이 비밀 재료 | Любовь — секретный ингредиент | الحب هو المكوّن السري
Open all day, every day | Aberto o dia todo, todo dia | Abierto todo el día, todos los días | Ouvert toute la journée, tous les jours | Bukas buong araw, araw-araw | Mở cửa cả ngày, mỗi ngày | 全天营业，天天开放 | 매일, 하루 종일 영업 | Открыто весь день, каждый день | مفتوح طوال اليوم، كل يوم
Nana & Papa | Vovó & Vovô | Abuela & Abuelo | Mamie & Papi | Lola & Lolo | Bà & Ông | 奶奶 & 爷爷 | 할머니 & 할아버지 | Бабушка и дедушка | جدتي وجدي
NP | VV | AA | MP | LL | BÔ | 奶爷 | 할할 | БД | جج
Spoiling grandkids since 2010. | Mimando os netos desde 2010. | Consintiendo a los nietos desde 2010. | Gâte ses petits-enfants depuis 2010. | Nagpapalayaw ng apo mula 2010. | Chiều cháu từ năm 2010. | 从2010年起宠孙子。 | 2010년부터 손주 바보. | Балуем внуков с 2010 года. | ندلّل الأحفاد منذ 2010.
Grandpa’s Rules | Regras do Vovô | Las reglas del abuelo | Les règles de Papi | Mga Patakaran ni Lolo | Luật của ông | 爷爷的规矩 | 할아버지의 규칙 | Дедушкины правила | قواعد الجد
NO RULES HERE | Aqui não tem regras | Aquí no hay reglas | Ici, pas de règles | Walang patakaran dito | Ở đây không có luật | 这里没有规矩 | 여기엔 규칙 없음 | Здесь нет правил | لا قواعد هنا
Ask Grandma for everything | Peça tudo para a vovó | Pídele todo a la abuela | Demande tout à Mamie | Kay Lola humingi ng lahat | Cần gì cứ hỏi bà | 什么都去问奶奶 | 뭐든 할머니한테 물어봐 | Всё спрашивай у бабушки | اطلب كل شيء من الجدة
WELCOME TO | Bem-vindos à | Bienvenidos a | Bienvenue chez | Tuloy po kayo | Chào mừng đến | 欢迎来到 | 어서 오세요 | Добро пожаловать | أهلًا بكم في
Abuela’s House | Casa da Vovó | La casa de la abuela | Mamie | sa bahay ni Lola | Nhà bà | 奶奶家 | 할머니 집 | к бабушке | بيت الجدة
Where cookies are always ready | Onde sempre tem biscoito pronto | Donde siempre hay galletas | Où les biscuits sont toujours prêts | Laging may cookies dito | Nơi lúc nào cũng có bánh quy | 饼干随时都有的地方 | 쿠키가 늘 준비된 곳 | Где всегда есть печенье | حيث الكعك جاهز دائمًا
OPEN 24/7 | Aberto 24h | Abierto 24/7 | Ouvert 24 h/24 | Bukas 24/7 | Mở cửa 24/7 | 全天候营业 | 24시간 영업 | Открыто 24/7 | مفتوح 24/7
Grandma’s Diner | Lanchonete da Vovó | La fonda de la abuela | Le petit resto de Mamie | Kainan ni Lola | Quán ăn của bà | 奶奶小餐馆 | 할머니 식당 | Бабушкина закусочная | مطعم الجدة
Hugs free · Cookies free · Love free | Abraços grátis · Biscoitos grátis · Amor grátis | Abrazos gratis · Galletas gratis · Amor gratis | Câlins gratuits · Biscuits gratuits · Amour gratuit | Libreng yakap · Libreng cookies · Libreng pagmamahal | Ôm miễn phí · Bánh miễn phí · Yêu thương miễn phí | 拥抱免费 · 饼干免费 · 爱免费 | 포옹 무료 · 쿠키 무료 · 사랑 무료 | Объятия, печенье и любовь — бесплатно | عناق مجاني · كعك مجاني · حب مجاني
Grandma & Grandpa | Vovó & Vovô | Abuela & Abuelo | Mamie & Papi | Lola & Lolo | Bà & Ông | 奶奶 & 爷爷 | 할머니 & 할아버지 | Бабушка и дедушка | الجدة والجد
OUR FAVORITE PEOPLE | Nossas pessoas favoritas | Nuestras personas favoritas | Nos personnes préférées | Ang mga paborito naming tao | Những người chúng con yêu nhất | 我们最爱的人 | 우리가 제일 좋아하는 사람들 | Наши самые любимые | أحب الناس إلينا
LOVE YOU BIG | Amamos muito vocês | Los queremos mucho | On vous aime fort | Mahal na mahal namin kayo | Yêu ông bà nhiều | 超级爱你们 | 많이 사랑해요 | Очень вас любим | نحبكم كثيرًا
Best grandparents ever | Melhores avós do mundo | Los mejores abuelos del mundo | Les meilleurs grands-parents du monde | Pinakamahusay na lolo at lola | Ông bà tuyệt nhất | 世界上最好的爷爷奶奶 | 세상 최고의 할머니 할아버지 | Лучшие бабушка и дедушка | أفضل جدّين في العالم
LOVE, THE GRANDKIDS | Com amor, os netos | Con amor, los nietos | Bisous, les petits-enfants | Nagmamahal, ang mga apo | Thương, các cháu | 孙子孙女们敬上 | 사랑을 담아, 손주들이 | С любовью, внуки | مع الحب، الأحفاد
We love you, Grandma! | Te amamos, vovó! | ¡Te queremos, abuela! | On t'aime, Mamie ! | Mahal ka namin, Lola! | Tụi cháu yêu bà! | 我们爱你，奶奶！ | 할머니 사랑해요! | Бабушка, мы тебя любим! | نحبك يا جدتي!
Happy Grandparents Day | Feliz Dia dos Avós | Feliz Día de los Abuelos | Bonne fête des grands-parents | Maligayang Araw ng mga Lolo at Lola | Chúc mừng Ngày Ông Bà | 祖父母节快乐 | 행복한 조부모의 날 | С Днём бабушек и дедушек | يوم أجداد سعيد
Emma, Leo & Sofia | Helena, Leo & Sofia | Sofía, Mateo & Lucía | Jade, Gabriel & Léa | Bea, Gabriel & Maria | Mai, Bảo & An | 朵朵、乐乐和欣欣 | 하윤, 도윤, 서연 | Маша, Лёва и Соня | مريم ويوسف وليلى
Emma · Leo · Sofia | Helena · Leo · Sofia | Sofía · Mateo · Lucía | Jade · Gabriel · Léa | Bea · Gabriel · Maria | Mai · Bảo · An | 朵朵 · 乐乐 · 欣欣 | 하윤 · 도윤 · 서연 | Маша · Лёва · Соня | مريم · يوسف · ليلى
For Grandma & Grandpa | Para o vovô e a vovó | Para la abuela y el abuelo | Pour Mamie et Papi | Para kay Lola at Lolo | Gửi ông bà | 给爷爷奶奶 | 할머니 할아버지께 | Для бабушки и дедушки | للجدة والجد
Maria (daughter) | Maria (filha) | María (hija) | Marie (fille) | Maria (anak) | Hoa (con gái) | 小红（女儿） | 수진 (딸) | Мария (дочь) | مريم (الابنة)
Dr. Patel | Dr. Costa | Dr. Ruiz | Dr Lefebvre | Dr. Santos | BS. Lâm | 林医生 | 김 원장님 | Доктор Белов | د. سمير
Pharmacy | Farmácia | Farmacia | Pharmacie | Botika | Nhà thuốc | 药房 | 약국 | Аптека | الصيدلية
Cookies always in the oven | Sempre tem biscoito no forno | Siempre hay galletas en el horno | Toujours des biscuits au four | Laging may cookies sa oven | Lúc nào cũng có bánh trong lò | 烤箱里总有饼干 | 오븐엔 늘 쿠키가 | В духовке всегда печенье | الكعك دائمًا في الفرن
Familia Garcia | Família Silva | Familia García | Famille Martin | Pamilya Santos | Gia đình Phạm | 王家 | 김씨네 가족 | Семья Ивановых | عائلة أحمد
CON MUCHO AMOR | Com muito amor | Con mucho amor | Avec beaucoup d'amour | Nang may pagmamahal | Với thật nhiều yêu thương | 满满的爱 | 사랑을 가득 담아 | С большой любовью | بكل الحب
A | V | A | M | L | B | 奶 | 할 | Б | ج
Where the coffee is always on | Onde sempre tem café passado | Donde siempre hay café | Où le café est toujours prêt | Laging may kape dito | Nơi cà phê luôn sẵn sàng | 咖啡永远热着的地方 | 커피가 늘 준비된 곳 | Где всегда горячий кофе | حيث القهوة جاهزة دائمًا
Grandpa’s Garage | Oficina do Vovô | El taller del abuelo | L'atelier de Papi | Garahe ni Lolo | Xưởng của ông | 爷爷的车库 | 할아버지의 차고 | Дедушкин гараж | ورشة الجد
FIXING THINGS SINCE 1965 | Consertando tudo desde 1965 | Arreglando cosas desde 1965 | Répare tout depuis 1965 | Nag-aayos mula 1965 | Sửa đồ từ năm 1965 | 自1965年起修东西 | 1965년부터 뭐든 고침 | Чинит всё с 1965 года | يصلح الأشياء منذ 1965
Ask him, he knows | Pergunta pra ele, ele sabe | Pregúntale, él sabe | Demande-lui, il sait | Tanungin mo siya, alam niya | Hỏi ông đi, ông biết | 问他，他都懂 | 할아버지께 물어봐, 다 아셔 | Спроси его — он знает | اسأله، إنه يعرف
""")))
