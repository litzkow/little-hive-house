"""Kitchen: family menus, grocery lists, Mom's kitchen, pizza Friday."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
AT THE GARCIAS’ | Na casa dos Silva | En casa de los García | Chez les Martin | Sa bahay ng mga Santos | Ở nhà Phạm | 在王家 | 김씨네에서 | У Ивановых | عند آل أحمد
Pizza Friday | Sexta da Pizza | Viernes de Pizza | Vendredi Pizza | Biyernes ng Pizza | Thứ Sáu Pizza | 周五披萨夜 | 금요일은 피자 | Пятница — пицца | جمعة البيتزا
Every Friday since forever. | Toda sexta, desde sempre. | Cada viernes, desde siempre. | Chaque vendredi, depuis toujours. | Tuwing Biyernes, mula noon pa. | Mỗi thứ Sáu, từ trước tới nay. | 每个周五，一直如此。 | 매주 금요일, 언제나. | Каждую пятницу, испокон веков. | كل جمعة منذ الأزل.
AT THE REYES HOUSE | Na casa dos Pereira | En casa de los Torres | Chez les Laurent | Sa bahay ng mga Dela Cruz | Ở nhà họ Võ | 在赵家 | 윤씨네에서 | У Морозовых | في بيت آل يوسف
The Reyes | Os Pereira | Los Torres | Les Laurent | Ang mga Dela Cruz | Nhà Võ | 赵家 | 윤씨네 | Морозовы | آل يوسف
Taco Tuesday | Terça do Taco | Martes de Tacos | Mardi Tacos | Martes ng Taco | Thứ Ba Taco | 周二塔可日 | 화요일은 타코 | Вторник — тако | ثلاثاء التاكو
Bring your appetite. | Venha com fome. | Trae tu apetito. | Venez avec l'appétit. | Dalhin ang gana mo. | Mang theo cái bụng đói nhé. | 空着肚子来吧。 | 배고프게 오세요. | Приходите голодными. | تعال جائعًا.
FAMILY RECIPE | Receita de família | Receta familiar | Recette de famille | Resipe ng pamilya | Công thức gia đình | 家传食谱 | 집안 비법 | Семейный рецепт | وصفة العائلة
FAMILY RECIPES | Receitas de família | Recetas familiares | Recettes de famille | Mga resipe ng pamilya | Công thức gia đình | 家传食谱 | 집안 비법 | Семейные рецепты | وصفات العائلة
Mom’s Kitchen | Cozinha da Mamãe | La cocina de mamá | La cuisine de Maman | Kusina ni Nanay | Bếp của mẹ | 妈妈的厨房 | 엄마의 부엌 | Мамина кухня | مطبخ ماما
Best food in town, no reservations | A melhor comida da cidade, sem reserva | La mejor comida del pueblo, sin reservación | La meilleure table du coin, sans réservation | Pinakamasarap dito, walang reservation | Món ngon nhất phố, không cần đặt bàn | 全城最好吃，无需预约 | 동네 최고의 맛, 예약 필요 없음 | Лучшая еда в городе, без брони | أطيب طعام في المدينة، بلا حجز
OPEN | Aberto | Abierto | Ouvert | Bukas | Mở cửa | 营业中 | 영업 중 | Открыто | مفتوح
Kitchen | Cozinha | Cocina | Cuisine | Kusina | Nhà bếp | 厨房 | 부엌 | Кухня | المطبخ
Mom’s rules | Regras da mamãe | Las reglas de mamá | Les règles de Maman | Patakaran ni Nanay | Luật của mẹ | 妈妈的规矩 | 엄마의 규칙 | Мамины правила | قواعد ماما
EAT · LOVE · REPEAT | Comer · Amar · Repetir | Comer · Amar · Repetir | Manger · Aimer · Recommencer | Kumain · Magmahal · Ulitin | Ăn · Yêu · Lặp lại | 吃 · 爱 · 再来 | 먹고 · 사랑하고 · 또 | Есть · Любить · Повторять | كُل · أحِبّ · كرّر
Family menu | Cardápio da família | Menú familiar | Menu de la famille | Menu ng pamilya | Thực đơn gia đình | 家庭菜单 | 우리 집 메뉴 | Семейное меню | قائمة العائلة
This week | Esta semana | Esta semana | Cette semaine | Ngayong linggo | Tuần này | 本周 | 이번 주 | На этой неделе | هذا الأسبوع
Tacos | Tacos | Tacos | Tacos | Tacos | Tacos | 塔可 | 타코 | Тако | تاكو
Pasta | Macarrão | Pasta | Pâtes | Pasta | Mì Ý | 意面 | 파스타 | Паста | معكرونة
Leftovers | Sobras | Recalentado | Restes | Tira-tira | Đồ ăn thừa | 剩菜 | 남은 음식 | Остатки | بقايا الطعام
Soup | Sopa | Sopa | Soupe | Sabaw | Canh | 汤 | 국 | Суп | شوربة
Pizza! | Pizza! | ¡Pizza! | Pizza ! | Pizza! | Pizza! | 披萨！ | 피자! | Пицца! | بيتزا!
Dinner plan | Plano do jantar | Plan de cenas | Menu du soir | Plano sa hapunan | Kế hoạch bữa tối | 晚餐计划 | 저녁 계획 | План ужинов | خطة العشاء
THE GARCIA KITCHEN | Cozinha dos Silva | La cocina de los García | La cuisine des Martin | Kusina ng mga Santos | Bếp nhà Phạm | 王家厨房 | 김씨네 부엌 | Кухня Ивановых | مطبخ آل أحمد
Grocery day: Sunday | Dia de mercado: domingo | Día de súper: domingo | Courses : dimanche | Araw ng pamamalengke: Linggo | Ngày đi chợ: Chủ nhật | 购物日：周日 | 장 보는 날: 일요일 | Закупка: воскресенье | يوم التسوق: الأحد
Grocery list | Lista de compras | Lista del súper | Liste de courses | Listahan ng bibilhin | Danh sách đi chợ | 购物清单 | 장보기 목록 | Список покупок | قائمة المشتريات
DON’T FORGET | Não esqueça | No olvides | N'oublie pas | Huwag kalimutan | Đừng quên | 别忘了 | 잊지 마 | Не забудь | لا تنسَ
Milk | Leite | Leche | Lait | Gatas | Sữa | 牛奶 | 우유 | Молоко | حليب
Eggs | Ovos | Huevos | Œufs | Itlog | Trứng | 鸡蛋 | 달걀 | Яйца | بيض
Bread | Pão | Pan | Pain | Tinapay | Bánh mì | 面包 | 빵 | Хлеб | خبز
Coffee | Café | Café | Café | Kape | Cà phê | 咖啡 | 커피 | Кофе | قهوة
Thanks, love! | Valeu, amor! | ¡Gracias, amor! | Merci, mon cœur ! | Salamat, mahal! | Cảm ơn em yêu! | 谢谢亲爱的！ | 고마워, 자기야! | Спасибо, любимый! | شكرًا يا حبيبي!
Grandma’s Recipe | Receita da Vovó | Receta de la abuela | Recette de Mamie | Resipe ni Lola | Công thức của bà | 奶奶的食谱 | 할머니 레시피 | Бабушкин рецепт | وصفة الجدة
SECRET INGREDIENT | Ingrediente secreto | Ingrediente secreto | Ingrédient secret | Sikretong sangkap | Nguyên liệu bí mật | 秘密配料 | 비밀 재료 | Секретный ингредиент | المكوّن السري
Love | Amor | Amor | Amour | Pag-ibig | Tình yêu | 爱 | 사랑 | Любовь | الحب
And a little butter | E um pouquinho de manteiga | Y un poquito de mantequilla | Et un peu de beurre | At kaunting mantikilya | Và một chút bơ | 再加一点黄油 | 그리고 버터 조금 | И немного масла | وقليل من الزبدة
What’s for dinner? | O que tem pro jantar? | ¿Qué hay de cenar? | On mange quoi ce soir ? | Ano'ng ulam? | Tối nay ăn gì? | 晚饭吃什么？ | 저녁 뭐야? | Что на ужин? | ماذا على العشاء؟
Ask the cook. Nicely. | Pergunte pra cozinheira. Com jeitinho. | Pregúntale al cocinero. Con cariño. | Demande au chef. Gentiment. | Tanungin ang kusinero. Nang maayos. | Hỏi đầu bếp. Thật lễ phép. | 问厨师。客气点。 | 요리사에게 물어봐. 공손하게. | Спроси повара. Вежливо. | اسأل الطاهي. بلطف.
The Chef | A chef | El chef | Le chef | Ang chef | Đầu bếp | 大厨 | 셰프 | Шеф | الشيف
TODAY ONLY | Só hoje | Solo hoy | Aujourd'hui seulement | Ngayon lang | Chỉ hôm nay | 仅限今天 | 오늘만 | Только сегодня | اليوم فقط
hugs from the cook | abraços da cozinheira | abrazos del cocinero | câlins du chef | yakap mula sa kusinero | cái ôm từ đầu bếp | 厨师的拥抱 | 요리사의 포옹 | объятия от повара | عناق من الطاهي
Extra cheese, always | Queijo extra, sempre | Queso extra, siempre | Fromage en plus, toujours | Dagdag keso, palagi | Luôn thêm phô mai | 永远加芝士 | 치즈는 언제나 추가 | Всегда двойной сыр | جبن إضافي دائمًا
P | S | V | V | B | T | 披 | 피 | П | ب
M | M | M | M | N | M | 妈 | 엄 | М | م
T | T | M | M | M | T | 塔 | 타 | В | ث
S | A | C | D | H | B | 宴 | 일 | В | ع
No reservations needed | Não precisa reservar | No se necesita reservación | Pas besoin de réserver | Hindi kailangan ng reservation | Không cần đặt bàn | 无需预约 | 예약 필요 없음 | Бронь не нужна | لا حاجة للحجز
Salsa on the side | Molho à parte | Salsa aparte | Sauce à part | Salsa sa gilid | Sốt để riêng | 酱汁另放 | 살사는 따로 | Сальса отдельно | الصلصة جانبًا
Sunday Supper | Almoço de domingo | Comida del domingo | Dîner du dimanche | Hapunan ng Linggo | Bữa tối Chủ nhật | 周日家宴 | 일요일 저녁 | Воскресный ужин | عشاء الأحد
THE MILLER TABLE | A mesa dos Santos | La mesa de los Rodríguez | La table des Petit | Ang hapag ng mga Garcia | Bàn ăn nhà Hoàng | 刘家餐桌 | 정씨네 식탁 | Стол Кузнецовых | مائدة آل خالد
Everyone welcome, nobody leaves hungry | Todos são bem-vindos, ninguém sai com fome | Todos bienvenidos, nadie se va con hambre | Tout le monde est bienvenu, personne ne part le ventre vide | Lahat welcome, walang uuwing gutom | Ai cũng được chào đón, không ai về bụng đói | 人人欢迎，没人饿着走 | 누구나 환영, 아무도 배고프게 가지 않아 | Рады всем, никто не уходит голодным | الجميع مرحب بهم ولا أحد يغادر جائعًا
Every week since 1990 | Toda semana desde 1990 | Cada semana desde 1990 | Chaque semaine depuis 1990 | Linggo-linggo mula 1990 | Mỗi tuần từ năm 1990 | 自1990年起每周 | 1990년부터 매주 | Каждую неделю с 1990 года | كل أسبوع منذ 1990
""")))
