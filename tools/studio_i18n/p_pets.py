"""Pets. Pet names stay in the Latin-letter languages (Max is Max in Brazil too) and are written in each script."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
Max |  |  |  |  |  | 豆豆 | 초코 | Макс | ماكس
Luna |  |  |  |  |  | 露娜 | 루나 | Луна | لونا
Bella |  |  |  |  |  | 贝拉 | 벨라 | Белла | بيلا
Charlie |  |  |  |  |  | 查理 | 찰리 | Чарли | تشارلي
Cooper |  |  |  |  |  | 库珀 | 쿠퍼 | Купер | كوبر
Milo |  |  |  |  |  | 米洛 | 밀로 | Майло | ميلو
Daisy |  |  |  |  |  | 黛西 | 데이지 | Дейзи | ديزي
Oliver |  |  |  |  |  | 奥利 | 올리 | Оливер | أوليفر
M |  |  |  |  |  | 豆 | 초 | М | م
L |  |  |  |  |  | 露 | 루 | Л | ل
B |  |  |  |  |  | 贝 | 벨 | Б | ب
O |  |  |  |  |  | 奥 | 올 | О | أ
CD |  |  |  |  |  | 库黛 | 쿠데 | КД | كد
MILO · 2025 |  |  |  |  |  | 米洛 · 2025 | 밀로 · 2025 | Майло · 2025 | ميلو · 2025
Cooper & Daisy | Cooper & Daisy | Cooper y Daisy | Cooper et Daisy | Cooper at Daisy | Cooper & Daisy | 库珀 & 黛西 | 쿠퍼 & 데이지 | Купер и Дейзи | كوبر وديزي
GOOD BOY | Bom garoto | Buen chico | Bon chien | Mabait na aso | Bé ngoan | 乖狗狗 | 착한 아이 | Хороший мальчик | ولد مطيع
GOOD GIRL | Boa garota | Buena chica | Bonne fille | Mabait na aso | Bé ngoan | 乖宝贝 | 착한 아이 | Хорошая девочка | بنت مطيعة
Adopted 2024 | Adotado em 2024 | Adoptado en 2024 | Adopté en 2024 | Inampon noong 2024 | Nhận nuôi năm 2024 | 2024年领养 | 2024년 입양 | Взят из приюта в 2024 | تبنّيناه في 2024
QUEEN OF THE HOUSE | Rainha da casa | Reina de la casa | Reine de la maison | Reyna ng bahay | Nữ hoàng của nhà | 一家之主 | 우리 집 여왕님 | Королева дома | ملكة البيت
♥ since 2022 | ♥ desde 2022 | ♥ desde 2022 | ♥ depuis 2022 | ♥ mula 2022 | ♥ từ năm 2022 | ♥ 始于2022 | ♥ 2022년부터 | ♥ с 2022 года | ♥ منذ 2022
Best boy, Max | O melhor garoto, Max | El mejor chico, Max | Le meilleur des chiens, Max | Pinakamabait, si Max | Bé ngoan nhất, Max | 最乖的豆豆 | 최고의 착한 아이, 초코 | Лучший мальчик, Макс | أفضل ولد، ماكس
Gotcha day | Dia da adoção | Día de adopción | Jour d'adoption | Araw ng pag-ampon | Ngày nhận nuôi | 领养纪念日 | 입양 기념일 | День, когда ты стал нашим | يوم التبنّي
BEST FRIEND | Melhor amigo | Mejor amigo | Meilleur ami | Matalik na kaibigan | Bạn thân nhất | 最好的朋友 | 단짝 친구 | Лучший друг | أفضل صديق
2019 – forever | 2019 – para sempre | 2019 – para siempre | 2019 – pour toujours | 2019 – magpakailanman | 2019 – mãi mãi | 2019 – 永远 | 2019 – 영원히 | 2019 – навсегда | 2019 – إلى الأبد
PET OF THE YEAR | Pet do ano | Mascota del año | Animal de l'année | Pet of the year | Thú cưng của năm | 年度最佳宠物 | 올해의 반려동물 | Питомец года | حيوان العام
Good boy alert! | Alerta de bom garoto! | ¡Alerta de buen chico! | Alerte bon chien ! | Mabait na aso, alert! | Báo động bé ngoan! | 乖狗狗警报！ | 착한 아이 경보! | Внимание: хороший мальчик! | تنبيه: ولد مطيع!
Treats accepted | Aceitamos petiscos | Se aceptan premios | Friandises acceptées | Tumatanggap ng treats | Nhận bánh thưởng | 接受零食 | 간식 환영 | Вкусняшки принимаются | نقبل المكافآت
Our little furball | Nossa bolinha de pelo | Nuestra bolita de pelo | Notre petite boule de poils | Ang aming munting balahibo | Cục bông nhỏ của nhà | 我们的小毛球 | 우리 집 털뭉치 | Наш пушистый комочек | كرة الفرو الصغيرة
BEST DOG EVER | O melhor cachorro do mundo | El mejor perro del mundo | Le meilleur chien du monde | Pinakamagaling na aso | Chú chó tuyệt nhất | 世界上最好的狗狗 | 세상 최고의 강아지 | Лучший пёс на свете | أفضل كلب في العالم
My pet’s info | Dados do meu pet | Datos de mi mascota | Infos sur mon animal | Info ng aking alaga | Thông tin thú cưng | 我的宠物信息 | 반려동물 정보 | О моём питомце | معلومات حيواني الأليف
For the sitter, the walker and you | Para quem cuida, quem passeia e você | Para quien lo cuida, lo pasea y para ti | Pour le gardien, le promeneur et vous | Para sa tagapag-alaga, tagapasyal at sa iyo | Cho người trông, người dắt và bạn | 给照顾的人、遛狗的人和你 | 돌보미, 산책 도우미, 그리고 당신을 위해 | Для няни, выгульщика и для вас | للمربّي ولمن يمشّيه ولك
Name | Nome | Nombre | Nom | Pangalan | Tên | 名字 | 이름 | Кличка | الاسم
Microchip | Microchip | Microchip | Puce | Microchip | Vi mạch | 芯片 | 마이크로칩 | Микрочип | الشريحة
Food | Ração | Comida | Nourriture | Pagkain | Thức ăn | 食物 | 사료 | Корм | الطعام
1 cup, twice a day | 1 xícara, duas vezes ao dia | 1 taza, dos veces al día | 1 tasse, deux fois par jour | 1 tasa, dalawang beses sa isang araw | 1 cốc, ngày hai lần | 每次1杯，每天两次 | 1컵씩, 하루 두 번 | 1 стакан, дважды в день | كوب واحد، مرتين يوميًا
Our vet | Nosso veterinário | Nuestro veterinario | Notre vétérinaire | Ang aming beterinaryo | Bác sĩ thú y | 我们的兽医 | 우리 동물병원 | Наш ветеринар | طبيبنا البيطري
Who fed the dog? | Quem deu comida pro cachorro? | ¿Quién le dio de comer al perro? | Qui a nourri le chien ? | Sino ang nagpakain sa aso? | Ai cho chó ăn rồi? | 谁喂过狗了？ | 강아지 밥 누가 줬어? | Кто покормил собаку? | من أطعم الكلب؟
Check it off! | Marque aqui! | ¡Márcalo! | Cochez ! | I-check mo! | Đánh dấu nhé! | 打个勾！ | 체크하세요! | Отметь! | ضع علامة!
Breakfast | Café da manhã | Desayuno | Petit-déj | Almusal | Bữa sáng | 早餐 | 아침 | Завтрак | الفطور
Dinner | Jantar | Cena | Dîner | Hapunan | Bữa tối | 晚餐 | 저녁 | Ужин | العشاء
Walk | Passeio | Paseo | Promenade | Lakad | Đi dạo | 遛狗 | 산책 | Прогулка | المشي
Fresh water | Água fresca | Agua fresca | Eau fraîche | Sariwang tubig | Nước sạch | 换水 | 신선한 물 | Свежая вода | ماء نظيف
Belly rubs | Carinho na barriga | Rascar la panza | Grattouilles | Hagod sa tiyan | Gãi bụng | 揉肚子 | 배 쓰다듬기 | Почесать пузико | تدليك البطن
Treats are always welcome | Petiscos são sempre bem-vindos | Los premios siempre son bienvenidos | Les friandises sont toujours bienvenues | Laging welcome ang treats | Bánh thưởng luôn được chào đón | 零食永远受欢迎 | 간식은 언제나 환영 | Вкусняшкам всегда рады | المكافآت مرحب بها دائمًا
Spoiled | Mimado | Consentido | Gâté | Spoiled | Được cưng chiều | 被宠坏了 | 응석받이 | Избалован | مدلّل
AND PROUD OF IT | E com orgulho | Y orgulloso | Et fier de l'être | At proud pa | Và tự hào về điều đó | 而且很骄傲 | 그리고 자랑스러워 | И горжусь этим | وأفتخر بذلك
Spoiled and proud of it | Mimado e com orgulho | Consentido y orgulloso | Gâté et fier de l'être | Spoiled at proud | Được cưng và tự hào | 被宠坏且骄傲 | 응석받이라 자랑스러워 | Избалован и горжусь | مدلّل وأفتخر
Did someone say treat? | Alguém falou petisco? | ¿Alguien dijo premio? | Quelqu'un a dit friandise ? | May nagsabi bang treat? | Ai vừa nói bánh thưởng? | 有人说零食吗？ | 누가 간식이라고 했어? | Кто-то сказал «вкусняшка»? | هل قال أحدهم مكافأة؟
Signed, Max | Assinado, Max | Firmado, Max | Signé, Max | Pirmado, Max | Ký tên, Max | 豆豆签名 | 초코가 | Подпись: Макс | التوقيع: ماكس
HOUSE RULES | Regras da casa | Reglas de la casa | Règles de la maison | Patakaran sa bahay | Nội quy nhà mình | 家规 | 우리 집 규칙 | Правила дома | قواعد البيت
The dog is in charge. | Quem manda é o cachorro. | El perro manda. | C'est le chien qui commande. | Ang aso ang boss. | Chú chó làm chủ. | 狗狗说了算。 | 강아지가 대장이야. | Главный тут пёс. | الكلب هو المسؤول.
Sorry, we tried. | Desculpa, nós tentamos. | Perdón, lo intentamos. | Désolés, on a essayé. | Sorry, sinubukan namin. | Xin lỗi, đã cố rồi. | 抱歉，我们尽力了。 | 미안, 노력은 했어. | Простите, мы пытались. | آسفون، حاولنا.
Treats accepted at all times | Aceitamos petiscos a qualquer hora | Se aceptan premios a toda hora | Friandises acceptées à toute heure | Tumatanggap ng treats anumang oras | Nhận bánh thưởng mọi lúc | 随时接受零食 | 간식은 언제든 환영 | Вкусняшки принимаются круглосуточно | نقبل المكافآت في أي وقت
Gotcha day · 05.12.23 | Dia da adoção · 12.05.23 | Día de adopción · 12.05.23 | Jour d'adoption · 12.05.23 | Araw ng pag-ampon · 05.12.23 | Ngày nhận nuôi · 12.05.23 | 领养纪念日 · 23.05.12 | 입양 기념일 · 23.05.12 | Взят домой · 12.05.23 | يوم التبنّي · 12.05.23
Home is where my dog is | Lar é onde meu cachorro está | El hogar es donde está mi perro | Ma maison, c'est là où est mon chien | Tahanan ay kung nasaan ang aso ko | Nhà là nơi có chú chó của tôi | 有狗狗的地方就是家 | 강아지가 있는 곳이 집 | Дом там, где мой пёс | البيت حيث يكون كلبي
THE CAT IN CHARGE | O gato que manda | El gato manda | Le chat qui commande | Ang pusang boss | Mèo làm chủ | 猫主子 | 대장 고양이 | Кот-начальник | القط المسؤول
We just live here | Nós só moramos aqui | Nosotros solo vivimos aquí | Nous, on habite juste ici | Nakatira lang kami dito | Chúng tôi chỉ ở nhờ thôi | 我们只是住在这里 | 우리는 그냥 얹혀살아 | Мы тут просто живём | نحن نعيش هنا فقط
PARTNERS IN CRIME | Parceiros no crime | Cómplices | Partenaires de crime | Magkasabwat | Đồng bọn | 最佳拍档 | 환상의 짝꿍 | Сообщники | شريكا الجريمة
Two tails, one couch | Dois rabos, um sofá | Dos colas, un sofá | Deux queues, un canapé | Dalawang buntot, isang sofa | Hai cái đuôi, một chiếc sofa | 两条尾巴，一张沙发 | 꼬리 둘, 소파 하나 | Два хвоста, один диван | ذيلان وأريكة واحدة
The Garcia pups | Os cãezinhos dos Silva | Los perritos García | Les toutous des Martin | Ang mga tuta ng mga Santos | Mấy bé cún nhà Phạm | 王家的狗狗们 | 김씨네 강아지들 | Псы Ивановых | جراء آل أحمد
""")))
