"""Baby & kids: birth stats, chore charts, art gallery, babysitter info."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
Welcome, Olivia | Bem-vinda, Alice | Bienvenida, Valentina | Bienvenue, Louise | Maligayang pagdating, Althea | Chào con, An | 欢迎你，小雨 | 환영해, 서아야 | Добро пожаловать, Алиса | أهلًا يا ليان
4:12 am | 4h12 | 4:12 a. m. | 4 h 12 | 4:12 am | 4:12 sáng | 凌晨4:12 | 오전 4:12 | 4:12 утра | 4:12 صباحًا
Hello, world! | Olá, mundo! | ¡Hola, mundo! | Bonjour, le monde ! | Hello, mundo! | Xin chào thế giới! | 你好，世界！ | 안녕, 세상아! | Привет, мир! | مرحبًا أيها العالم!
LEO · 03.14.26 | Leo · 14.03.26 | Mateo · 14.03.26 | Gabriel · 14.03.26 | Gabriel · 03.14.26 | Bảo · 14.03.26 | 乐乐 · 26.03.14 | 도윤 · 26.03.14 | Лёва · 14.03.26 | يوسف · 14.03.26
Our little one | Nosso pequeno | Nuestro pequeño | Notre petit | Ang aming munting anak | Bé cưng của chúng ta | 我们的小宝贝 | 우리 아기 | Наш малыш | صغيرنا
First birthday | Primeiro aniversário | Primer cumpleaños | Premier anniversaire | Unang kaarawan | Sinh nhật đầu tiên | 一周岁生日 | 첫 돌 | Первый день рождения | عيد الميلاد الأول
OLIVIA · 2027 | Alice · 2027 | Valentina · 2027 | Louise · 2027 | Althea · 2027 | An · 2027 | 小雨 · 2027 | 서아 · 2027 | Алиса · 2027 | ليان · 2027
Chore chart | Quadro de tarefas | Tabla de tareas | Tableau des tâches | Listahan ng gawain | Bảng việc nhà | 家务表 | 집안일 표 | Список дел | جدول المهام
Emma’s jobs this week | Tarefas da Helena nesta semana | Tareas de Sofía esta semana | Les tâches de Jade cette semaine | Mga gawain ni Bea ngayong linggo | Việc của Mai tuần này | 朵朵本周的任务 | 하윤이의 이번 주 할 일 | Дела Маши на неделю | مهام مريم هذا الأسبوع
Make your bed | Arrumar a cama | Tender la cama | Faire son lit | Ayusin ang kama | Dọn giường | 整理床铺 | 침대 정리 | Заправить кровать | ترتيب السرير
Feed the dog | Dar comida ao cachorro | Darle de comer al perro | Nourrir le chien | Pakainin ang aso | Cho chó ăn | 喂狗 | 강아지 밥 주기 | Покормить собаку | إطعام الكلب
Brush teeth | Escovar os dentes | Lavarse los dientes | Se brosser les dents | Magsipilyo | Đánh răng | 刷牙 | 양치하기 | Почистить зубы | تنظيف الأسنان
Homework | Lição de casa | Tarea | Devoirs | Takdang-aralin | Bài tập về nhà | 作业 | 숙제 | Домашка | الواجب
Help with dinner | Ajudar no jantar | Ayudar con la cena | Aider pour le dîner | Tumulong sa hapunan | Phụ nấu cơm tối | 帮忙做晚饭 | 저녁 준비 돕기 | Помочь с ужином | المساعدة في العشاء
2 minutes, twice a day | 2 minutos, duas vezes ao dia | 2 minutos, dos veces al día | 2 minutes, deux fois par jour | 2 minuto, dalawang beses sa isang araw | 2 phút, ngày hai lần | 每次2分钟，每天两次 | 2분씩, 하루 두 번 | 2 минуты, два раза в день | دقيقتان، مرتين يوميًا
Check a box every time you brush! | Marque um quadrinho cada vez que escovar! | ¡Marca una casilla cada vez que te laves! | Coche une case à chaque brossage ! | Mag-tsek tuwing magsisipilyo! | Đánh dấu mỗi lần đánh răng nhé! | 每刷一次就打个勾！ | 양치할 때마다 체크! | Отмечай каждый раз, когда чистишь! | ضع علامة كلما نظّفت أسنانك!
Babysitter info | Informações para a babá | Datos para la niñera | Infos pour la baby-sitter | Impormasyon para sa yaya | Thông tin cho người trông trẻ | 保姆须知 | 베이비시터 안내 | Для няни | معلومات للجليسة
Thank you for watching our kids! | Obrigado por cuidar dos nossos filhos! | ¡Gracias por cuidar a nuestros hijos! | Merci de garder nos enfants ! | Salamat sa pag-aalaga sa mga anak namin! | Cảm ơn đã trông các con! | 谢谢你照顾我们的孩子！ | 아이들 돌봐 줘서 고마워요! | Спасибо, что присматриваете за детьми! | شكرًا لرعاية أطفالنا!
Doctor | Médico | Médico | Médecin | Doktor | Bác sĩ | 医生 | 의사 | Врач | الطبيب
Bedtime | Hora de dormir | Hora de dormir | Coucher | Oras ng tulog | Giờ đi ngủ | 睡觉时间 | 잘 시간 | Отбой | وقت النوم
8 pm | 20h | 8 p. m. | 20 h | 8 pm | 8 giờ tối | 晚上8点 | 오후 8시 | 20:00 | 8 مساءً
Allergies | Alergias | Alergias | Allergies | Allergy | Dị ứng | 过敏 | 알레르기 | Аллергии | الحساسية
Emma’s art gallery | Galeria de arte da Helena | Galería de arte de Sofía | Galerie d'art de Jade | Art gallery ni Bea | Phòng tranh của Mai | 朵朵的画廊 | 하윤이의 미술관 | Галерея Маши | معرض مريم الفني
Masterpieces on display | Obras-primas em exposição | Obras maestras en exhibición | Chefs-d'œuvre exposés | Mga obra maestra | Kiệt tác đang trưng bày | 杰作展出中 | 걸작 전시 중 | Шедевры на выставке | روائع معروضة
Artist: Emma, age 6 | Artista: Helena, 6 anos | Artista: Sofía, 6 años | Artiste : Jade, 6 ans | Artist: Bea, 6 taong gulang | Họa sĩ: Mai, 6 tuổi | 画家：朵朵，6岁 | 화가: 하윤, 6살 | Художник: Маша, 6 лет | الفنانة: مريم، 6 سنوات
Emma, age 6 | Helena, 6 anos | Sofía, 6 años | Jade, 6 ans | Bea, 6 taong gulang | Mai, 6 tuổi | 朵朵，6岁 | 하윤, 6살 | Маша, 6 лет | مريم، 6 سنوات
RIVERSIDE TIGERS | Tigres do Rio | Tigres del Río | Tigres de la Rivière | Riverside Tigers | Hổ Ven Sông | 河畔猛虎队 | 리버사이드 타이거즈 | Тигры | نمور النهر
#1 fan: Mom | Fã nº 1: mamãe | Fan nº 1: mamá | Fan nº 1 : Maman | #1 fan: Nanay | Fan số 1: Mẹ | 头号粉丝：妈妈 | 1호 팬: 엄마 | Фанат №1: мама | المعجبة رقم 1: ماما
OUR LITTLE BLESSING | Nossa pequena bênção | Nuestra pequeña bendición | Notre petite bénédiction | Ang aming munting biyaya | Món quà nhỏ của chúng ta | 我们的小天使 | 우리의 작은 축복 | Наше маленькое чудо | نعمتنا الصغيرة
7 lb 2 oz · 20 inches of love | 3,2 kg · 51 cm de amor | 3,2 kg · 51 cm de amor | 3,2 kg · 51 cm d'amour | 3.2 kg · 51 cm ng pagmamahal | 3,2 kg · 51 cm yêu thương | 3.2公斤 · 51厘米的爱 | 3.2kg · 51cm의 사랑 | 3,2 кг · 51 см любви | 3.2 كغ · 51 سم من الحب
Welcome to the world | Bem-vinda ao mundo | Bienvenida al mundo | Bienvenue au monde | Maligayang pagdating sa mundo | Chào mừng con đến với thế giới | 欢迎来到这个世界 | 세상에 온 걸 환영해 | Добро пожаловать в мир | أهلًا بك في العالم
OR | AM | VR | LR | AR | AN | 雨 | 서 | А | ل
The newest Garcia has arrived | O mais novo Silva chegou | Llegó el nuevo García | Le petit dernier des Martin est arrivé | Dumating na ang bagong Santos | Thành viên mới nhà Phạm đã đến | 王家的新成员来了 | 김씨네 막내가 태어났어요 | Новый Иванов уже здесь | وصل أحدث فرد في آل أحمد
L | L | M | G | G | B | 乐 | 도 | Л | ي
ARTIST AT WORK | Artista trabalhando | Artista trabajando | Artiste au travail | Artist sa trabaho | Họa sĩ đang làm việc | 画家创作中 | 작업 중인 화가 | Художник за работой | فنانة تعمل
Emma’s Room | Quarto da Helena | Cuarto de Sofía | Chambre de Jade | Kuwarto ni Bea | Phòng của Mai | 朵朵的房间 | 하윤이 방 | Комната Маши | غرفة مريم
E | H | S | J | B | M | 朵 | 하 | М | م
Hello, Noah | Olá, Gael | Hola, Santiago | Bonjour, Noah | Hello, Noah | Chào con, Khang | 你好，安安 | 안녕, 시우야 | Привет, Миша | مرحبًا يا نوح
Tiny hands, big love | Mãos pequeninas, amor gigante | Manitas pequeñas, amor gigante | Petites mains, grand amour | Maliit na kamay, malaking pagmamahal | Bàn tay nhỏ, tình yêu lớn | 小小的手，大大的爱 | 작은 손, 큰 사랑 | Маленькие ручки, большая любовь | أيادٍ صغيرة وحب كبير
N | G | S | N | N | K | 安 | 시 | М | ن
""")))
