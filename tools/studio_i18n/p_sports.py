"""Sports: game schedules, team fans, soccer moms."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
Garcia | Silva | García | Martin | Santos | Phạm | 王 | 김 | Иванов | أحمد
#1 fan | Fã nº 1 | Fan nº 1 | Fan nº 1 | #1 fan | Fan số 1 | 头号粉丝 | 1호 팬 | Фанат №1 | المشجع رقم 1
Tigers 2027 | Tigres 2027 | Tigres 2027 | Tigres 2027 | Tigers 2027 | Hổ 2027 | 猛虎队 2027 | 타이거즈 2027 | Тигры 2027 | النمور 2027
Game days, all season | Dias de jogo, a temporada toda | Días de partido, toda la temporada | Jours de match, toute la saison | Mga araw ng laro, buong season | Lịch thi đấu cả mùa | 全季比赛日 | 시즌 경기 일정 | Игры на весь сезон | أيام المباريات طوال الموسم
Sep 6 | 6 set | 6 sep | 6 sept. | Set 6 | 6/9 | 9月6日 | 9월 6일 | 6 сен | 6 سبتمبر
Sep 13 | 13 set | 13 sep | 13 sept. | Set 13 | 13/9 | 9月13日 | 9월 13일 | 13 сен | 13 سبتمبر
Sep 20 | 20 set | 20 sep | 20 sept. | Set 20 | 20/9 | 9月20日 | 9월 20일 | 20 сен | 20 سبتمبر
Sep 27 | 27 set | 27 sep | 27 sept. | Set 27 | 27/9 | 9月27日 | 9월 27일 | 27 сен | 27 سبتمبر
vs Eagles | x Águias | vs Águilas | contre les Aigles | vs Eagles | gặp Đại Bàng | 对阵雄鹰队 | vs 이글스 | против «Орлов» | ضد النسور
at Falcons | fora, Falcões | en casa de Halcones | chez les Faucons | sa Falcons | sân Chim Ưng | 客场对阵猎鹰队 | 원정 팰컨스 | в гостях у «Соколов» | عند الصقور
vs Comets | x Cometas | vs Cometas | contre les Comètes | vs Comets | gặp Sao Chổi | 对阵彗星队 | vs 코메츠 | против «Комет» | ضد المذنّبات
at Rangers | fora, Rangers | en casa de Rangers | chez les Rangers | sa Rangers | sân Kiểm Lâm | 客场对阵游骑兵队 | 원정 레인저스 | в гостях у «Рейнджеров» | عند الرينجرز
Go Tigers! | Vai, Tigres! | ¡Vamos, Tigres! | Allez les Tigres ! | Go Tigers! | Cố lên Hổ! | 猛虎队加油！ | 타이거즈 파이팅! | Вперёд, Тигры! | هيا يا نمور!
Leo #10 | Leo #10 | Mateo #10 | Gabriel #10 | Gabriel #10 | Bảo #10 | 乐乐 10号 | 도윤 #10 | Лёва №10 | يوسف #10
GAME DAY | Dia de jogo | Día de partido | Jour de match | Araw ng laro | Ngày thi đấu | 比赛日 | 경기 날 | День игры | يوم المباراة
Fall 2027 | Temporada 2027 | Temporada 2027 | Saison 2027 | Season 2027 | Mùa giải 2027 | 2027赛季 | 2027 시즌 | Сезон 2027 | موسم 2027
Season 2027 | Temporada 2027 | Temporada 2027 | Saison 2027 | Season 2027 | Mùa giải 2027 | 2027赛季 | 2027 시즌 | Сезон 2027 | موسم 2027
ALL-STAR | Craque | Estrella | Star | All-Star | Ngôi sao | 全明星 | 올스타 | Звезда | النجم
Player of the week | Craque da semana | Jugador de la semana | Joueur de la semaine | Manlalaro ng linggo | Cầu thủ của tuần | 本周最佳球员 | 이주의 선수 | Игрок недели | لاعب الأسبوع
SOCCER STAR | Craque do futebol | Estrella del fútbol | Star du foot | Soccer star | Ngôi sao bóng đá | 足球之星 | 축구 스타 | Звезда футбола | نجمة كرة القدم
Loud and proud in the stands | Gritando com orgulho na arquibancada | Fuertes y orgullosos en las gradas | Fiers et bruyants dans les tribunes | Maingay at proud sa bleachers | Cổ vũ hết mình trên khán đài | 看台上大声为你骄傲 | 관중석에서 목청껏 응원 | Громко и с гордостью на трибунах | بصوت عالٍ وفخر في المدرجات
#10 Leo Garcia | #10 Leo Silva | #10 Mateo García | #10 Gabriel Martin | #10 Gabriel Santos | #10 Phạm Bảo | 10号 王乐乐 | #10 김도윤 | №10 Лёва Иванов | #10 يوسف أحمد
T | T | T | T | T | H | 虎 | 타 | Т | ن
Soccer Mom | Mãe de jogador | Mamá futbolera | Maman supportrice | Soccer Mom | Mẹ cầu thủ | 足球妈妈 | 축구맘 | Футбольная мама | أم اللاعب
WESTVIEW WILDCATS | Gatos Selvagens | Gatos Monteses | Chats Sauvages | Westview Wildcats | Mèo Rừng | 野猫队 | 와일드캣츠 | Дикие кошки | القطط البرية
Snacks, cheers and a cold coffee | Lanchinhos, gritos e um café frio | Botanas, porras y un café frío | Goûters, encouragements et un café froid | Meryenda, hiyawan at malamig na kape | Đồ ăn vặt, cổ vũ và ly cà phê nguội | 零食、加油声和一杯凉咖啡 | 간식, 응원, 그리고 식은 커피 | Перекусы, кричалки и остывший кофе | وجبات خفيفة وهتافات وقهوة باردة
#7 Sofia | #7 Sofia | #7 Lucía | #7 Léa | #7 Maria | #7 An | 7号 欣欣 | #7 서연 | №7 Соня | #7 ليلى
W | G | G | C | W | M | 猫 | 와 | Д | ق
CENTRAL EAGLES | Águias do Centro | Águilas del Centro | Aigles du Centre | Central Eagles | Đại Bàng Trung Tâm | 中央雄鹰队 | 센트럴 이글스 | Орлы | نسور الوسط
Let’s go, Eagles! | Vai, Águias! | ¡Vamos, Águilas! | Allez les Aigles ! | Go Eagles! | Cố lên Đại Bàng! | 雄鹰队加油！ | 이글스 파이팅! | Вперёд, Орлы! | هيا يا نسور!
E | A | A | A | E | Đ | 鹰 | 이 | О | ن
""")))
