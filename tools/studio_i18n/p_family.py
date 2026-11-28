"""Family name. Each English family is a family of that country: the Garcias are os Silva for a Brazilian."""
from studio_i18n import make, rows

T = make(rows("""
# english | pt | es | fr | fil | vi | zh | ko | ru | ar
The Garcia Family | Família Silva | Familia García | Famille Martin | Pamilya Santos | Gia đình Phạm | 王家 | 김씨네 가족 | Семья Ивановых | عائلة أحمد
The Garcias | Os Silva | Los García | Les Martin | Ang mga Santos | Nhà Phạm | 王家 | 김씨네 | Ивановы | آل أحمد
The Garcias’ | Casa dos Silva | Los García | Les Martin | sa mga Santos | Nhà Phạm | 王家 | 김씨네 집 | Ивановым | بيت آل أحمد
G | S | G | M | S | P | 王 | 김 | И | أ
The Johnson Family | Família Oliveira | Familia López | Famille Bernard | Pamilya Reyes | Gia đình Trần | 李家 | 이씨네 가족 | Семья Петровых | عائلة حسن
J | O | L | B | R | T | 李 | 이 | П | ح
Familia Silva | Família Silva | Familia Fernández | Famille Moreau | Pamilya Bautista | Gia đình Lê | 张家 | 박씨네 가족 | Семья Соколовых | عائلة محمود
S | S | F | M | B | L | 张 | 박 | С | م
The Nguyens | Os Souza | Los Martínez | Les Dubois | Ang mga Cruz | Nhà Nguyễn | 陈家 | 최씨네 | Смирновы | آل علي
N | S | M | D | C | N | 陈 | 최 | С | ع
The Millers | Os Santos | Los Rodríguez | Les Petit | Ang mga Garcia | Nhà Hoàng | 刘家 | 정씨네 | Кузнецовы | آل خالد
M | S | R | P | G | H | 刘 | 정 | К | خ
Ana | Ana | Ana | Claire | Ana | Lan | 小丽 | 지은 | Анна | سارة
Carlos | Pedro | Carlos | Julien | Jose | Minh | 大伟 | 민준 | Сергей | أحمد
Ana · Carlos · Sofia · Leo | Ana · Pedro · Sofia · Lucas | Ana · Carlos · Sofía · Leo | Claire · Julien · Léa · Hugo | Ana · Jose · Maria · Miguel | Lan · Minh · An · Bảo | 小丽 · 大伟 · 欣欣 · 浩浩 | 지은 · 민준 · 서연 · 도윤 | Анна · Сергей · Маша · Лёва | سارة · أحمد · ليلى · يوسف
Mike & Jen | Marcos & Júlia | Miguel & Sara | Marc & Julie | Jun & Joy | Minh & Hương | 明 & 娟 | 민수 & 지영 | Миша и Лена | محمد وسارة
Paulo & Rita | Paulo & Rita | Pablo & Rita | Paul & Rita | Paolo & Rita | Tuấn & Hà | 建 & 华 | 준호 & 미영 | Павел и Рита | خالد ومنى
Ben · Mai · Lily | Rafa · Bia · Lili | Beto · Maite · Lili | Ben · Maï · Lily | Ben · Mai · Lily | Bảo · Mai · Linh | 斌 · 梅 · 莉 | 준 · 미 · 리리 | Боря · Майя · Лиля | بلال · مي · ليلى
1412 Magnolia Lane | Rua das Magnólias, 1412 | Calle Magnolia 1412 | 1412 allée des Magnolias | 1412 Magnolia St. | 1412 đường Mộc Lan | 木兰路1412号 | 목련길 1412 | ул. Магнолий, 1412 | 1412 شارع الماغنوليا
06 · 14 · 2015 | 14 · 06 · 2015 | 14 · 06 · 2015 | 14 · 06 · 2015 | 06 · 14 · 2015 | 14 · 06 · 2015 | 2015 · 06 · 14 | 2015 · 06 · 14 | 14 · 06 · 2015 | 14 · 06 · 2015
EST. 2015 | Desde 2015 | Desde 2015 | Depuis 2015 | Mula 2015 | Từ năm 2015 | 始于2015 | 2015년부터 | С 2015 года | منذ 2015
Established 2015 | Desde 2015 | Desde 2015 | Depuis 2015 | Mula 2015 | Từ năm 2015 | 始于2015 | 2015년부터 | С 2015 года | منذ 2015
EST. 2015 · HOME | Desde 2015 · Lar | Desde 2015 · Hogar | Depuis 2015 · Foyer | Mula 2015 · Tahanan | Từ 2015 · Tổ ấm | 始于2015 · 家 | 2015년부터 · 우리 집 | С 2015 · Дом | منذ 2015 · البيت
EST. 2009 | Desde 2009 | Desde 2009 | Depuis 2009 | Mula 2009 | Từ năm 2009 | 始于2009 | 2009년부터 | С 2009 года | منذ 2009
EST. 2018 | Desde 2018 | Desde 2018 | Depuis 2018 | Mula 2018 | Từ năm 2018 | 始于2018 | 2018년부터 | С 2018 года | منذ 2018
Since 2004 | Desde 2004 | Desde 2004 | Depuis 2004 | Mula 2004 | Từ năm 2004 | 始于2004 | 2004년부터 | С 2004 года | منذ 2004
DESDE 2012 | Desde 2012 | Desde 2012 | Depuis 2012 | Mula 2012 | Từ năm 2012 | 始于2012 | 2012년부터 | С 2012 года | منذ 2012
EST. | Desde | Desde | Depuis | Mula | Từ năm | 始于 | 설립 | С | منذ
Love lives here | Aqui mora o amor | Aquí vive el amor | Ici habite l'amour | Dito nakatira ang pag-ibig | Nơi đây có tình yêu | 爱住在这里 | 사랑이 사는 곳 | Здесь живёт любовь | هنا يسكن الحب
Aqui mora o amor | Aqui mora o amor | Aquí vive el amor | Ici habite l'amour | Dito nakatira ang pag-ibig | Nơi đây có tình yêu | 爱住在这里 | 사랑이 사는 곳 | Здесь живёт любовь | هنا يسكن الحب
Love · Laughter · Home | Amor · Risadas · Lar | Amor · Risas · Hogar | Amour · Rires · Foyer | Pag-ibig · Tawanan · Tahanan | Yêu thương · Tiếng cười · Tổ ấm | 爱 · 欢笑 · 家 | 사랑 · 웃음 · 집 | Любовь · Смех · Дом | حب · ضحك · بيت
Home sweet home | Lar doce lar | Hogar dulce hogar | Foyer, doux foyer | Tahanan kong mahal | Nhà là nơi ấm áp nhất | 家，甜蜜的家 | 즐거운 나의 집 | Дом, милый дом | بيتي الحلو
Home is wherever we are together | Lar é onde estamos juntos | El hogar es donde estamos juntos | Notre foyer, c'est là où nous sommes ensemble | Tahanan ay kung saan tayo magkasama | Nhà là nơi ta ở bên nhau | 我们在一起的地方就是家 | 함께 있는 곳이 우리 집 | Дом там, где мы вместе | البيت حيث نكون معًا
Together is our favorite place to be | Juntos é o nosso lugar favorito | Juntos es nuestro lugar favorito | Ensemble, c'est notre endroit préféré | Ang magkasama ang paborito naming lugar | Bên nhau là nơi ta yêu nhất | 在一起是我们最爱的地方 | 함께하는 곳이 가장 좋아 | Вместе — наше любимое место | أن نكون معًا هو مكاننا المفضل
Together is our favorite place | Juntos é o nosso lugar favorito | Juntos es nuestro lugar favorito | Ensemble, notre endroit préféré | Magkasama, paborito naming lugar | Bên nhau là nơi ta yêu nhất | 在一起是最好的地方 | 함께가 제일 좋아 | Вместе — наше любимое место | معًا مكاننا المفضل
WELCOME TO | Bem-vindos à | Bienvenidos a casa de | Bienvenue chez | Tuloy po kayo | Chào mừng đến | 欢迎来到 | 어서 오세요 | Добро пожаловать к | أهلًا بكم في
HOME | Lar | Hogar | Foyer | Tahanan | Nhà | 家 | 우리 집 | Дом | البيت
Good vibes only | Só energia boa | Solo buena vibra | Que des ondes positives | Good vibes lang | Chỉ năng lượng tích cực | 只要好心情 | 좋은 기운만 | Только позитив | طاقة إيجابية فقط
Home is where our story begins | Nossa história começa em casa | En casa empieza nuestra historia | Notre histoire commence à la maison | Sa tahanan nagsisimula ang aming kuwento | Câu chuyện của ta bắt đầu từ nhà | 家是我们故事开始的地方 | 우리 이야기가 시작되는 곳 | Дом — начало нашей истории | البيت حيث تبدأ قصتنا
Kind words, warm hugs, full plates | Palavras gentis, abraços quentinhos, pratos cheios | Palabras amables, abrazos cálidos, platos llenos | Mots doux, câlins chaleureux, assiettes pleines | Mabubuting salita, mainit na yakap, busog na plato | Lời ngọt ngào, vòng tay ấm, bữa cơm no | 暖心话语，温暖拥抱，满满饭菜 | 다정한 말, 따뜻한 포옹, 가득한 밥상 | Добрые слова, тёплые объятия, полные тарелки | كلمات طيبة، أحضان دافئة، أطباق ممتلئة
"""))
