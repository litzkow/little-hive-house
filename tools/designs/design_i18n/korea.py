"""Korea: the Korean stays; the English lines are in each language."""
from design_i18n import make, more

T = make([
    ("SARANGHAE · I LOVE YOU", "saranghae · eu te amo", "saranghae · te quiero", "saranghae · je t'aime", "saranghae · mahal kita", "saranghae · anh yêu em",
     "saranghae · 我爱你", "사랑해 · 사랑해요", "саранхэ · я тебя люблю", "سارانغهي · أحبك"),
    ("MIX IT LIKE YOU MEAN IT", "misture com vontade", "mézclalo con ganas", "mélange-le pour de vrai", "haluin mo nang todo", "trộn thật đều tay",
     "用力拌匀", "제대로 비벼 먹어", "перемешай как следует", "اخلطه بحماس"),
    ("HALMEONI · EAT MORE, YOU LOOK THIN!", "halmeoni · come mais, tá magrinho!", "halmeoni · ¡come más, estás flaco!", "halmeoni · mange, tu es trop maigre !",
     "halmeoni · kumain ka pa, ang payat mo!", "halmeoni · ăn thêm đi, gầy quá!", "外婆 · 多吃点，你太瘦了！", "할머니 · 더 먹어, 너무 말랐어!",
     "хальмони · ешь ещё, ты такой худой!", "هالموني · كُل أكثر، أنت نحيف!"),
    ("PICNIC DAY, PACKED WITH LOVE", "dia de piquenique, feito com amor", "día de picnic, hecho con amor", "jour de pique-nique, préparé avec amour",
     "araw ng piknik, puno ng pagmamahal", "ngày dã ngoại, gói trọn yêu thương", "野餐日，满满的爱", "소풍날, 사랑을 담아", "день пикника, с любовью",
     "يوم النزهة، محضّر بحب"),
    ("JEONG", "jeong", "jeong", "jeong", "jeong", "jeong", "情", "정", "чон", "جونغ"),
    ("THE LOVE YOU CAN'T QUITE TRANSLATE", "o amor que não dá para traduzir", "el amor que no se puede traducir", "l'amour qu'on ne peut pas traduire",
     "ang pag-ibig na hindi maisalin", "thứ tình cảm không thể dịch", "无法翻译的爱", "번역할 수 없는 사랑", "любовь, которую не перевести", "الحب الذي لا يُترجم"),
    ("THE TASTE OF AFTER SCHOOL", "o gosto da saída da escola", "el sabor de la salida del colegio", "le goût de la sortie d'école", "ang lasa ng uwian",
     "hương vị giờ tan học", "放学后的味道", "방과 후의 맛", "вкус после уроков", "طعم ما بعد المدرسة"),
    ("TIGER & MAGPIE", "tigre e pega", "tigre y urraca", "tigre et pie", "tigre at magpie", "hổ và chim ác là", "虎与喜鹊", "호랑이와 까치", "тигр и сорока", "النمر والعقعق"),
    ("WORN WITH JOY", "vestido com alegria", "vestido con alegría", "porté avec joie", "suot nang may galak", "mặc trong niềm vui", "穿上满满的喜悦", "기쁨으로 입는 옷",
     "носят с радостью", "يُلبس بفرح"),
    ("SEOUL · THE PALACE IN AUTUMN", "seul · o palácio no outono", "seúl · el palacio en otoño", "séoul · le palais en automne", "seoul · ang palasyo sa taglagas",
     "seoul · cung điện mùa thu", "首尔 · 秋日宫殿", "서울 · 가을의 궁궐", "сеул · дворец осенью", "سيول · القصر في الخريف"),
])
TITLE = {"jeong": ["JEONG"]}

# ---- the designs behind "See more" (the Korean words stay; in the Korean magnet they are in hangul)
more(T, """
Chuseok | Chuseok | Chuseok | Chuseok | Chuseok | Chuseok | Chuseok | 추석 | Chuseok | Chuseok
haenyeo | haenyeo | haenyeo | haenyeo | haenyeo | haenyeo | haenyeo | 해녀 | haenyeo | haenyeo
kimchijjigae | kimchi jjigae | kimchi jjigae | kimchi jjigae | kimchi jjigae | kimchi jjigae | kimchi jjigae | 김치찌개 | kimchi jjigae | kimchi jjigae
HWAITING! | HWAITING! | HWAITING! | HWAITING! | HWAITING! | HWAITING! | HWAITING! | 화이팅! | HWAITING! | HWAITING!
hotteok | hotteok | hotteok | hotteok | hotteok | hotteok | hotteok | 호떡 | hotteok | hotteok
jangdokdae | jangdokdae | jangdokdae | jangdokdae | jangdokdae | jangdokdae | jangdokdae | 장독대 | jangdokdae | jangdokdae
Mugunghwa | Mugunghwa | Mugunghwa | Mugunghwa | Mugunghwa | Mugunghwa | Mugunghwa | 무궁화 | Mugunghwa | Mugunghwa
tteokguk | tteokguk | tteokguk | tteokguk | tteokguk | tteokguk | tteokguk | 떡국 | tteokguk | tteokguk
urijip | uri jip | uri jip | uri jip | uri jip | uri jip | uri jip | 우리 집 | uri jip | uri jip
Namsan | Namsan | Namsan | Namsan | Namsan | Namsan | 南山 | 남산 | Намсан | نامسان
bungeoppang | bungeoppang | bungeoppang | bungeoppang | bungeoppang | bungeoppang | bungeoppang | 붕어빵 | bungeoppang | bungeoppang
pojangmacha | pojangmacha | pojangmacha | pojangmacha | pojangmacha | pojangmacha | pojangmacha | 포장마차 | pojangmacha | pojangmacha
samgyeopsal | samgyeopsal | samgyeopsal | samgyeopsal | samgyeopsal | samgyeopsal | samgyeopsal | 삼겹살 | samgyeopsal | samgyeopsal
ramyeon | ramyeon | ramyeon | ramyeon | ramyeon | ramyeon | ramyeon | 라면 | ramyeon | ramyeon
kimchi | kimchi | kimchi | kimchi | kimchi | kimchi | kimchi | 김치 | kimchi | kimchi
gyul | gyul | gyul | gyul | gyul | gyul | gyul | 귤 | gyul | gyul
dolhareubang | dol hareubang | dol hareubang | dol hareubang | dol hareubang | dol hareubang | dol hareubang | 돌하르방 | dol hareubang | dol hareubang
Boseong | Boseong | Boseong | Boseong | Boseong | Boseong | 宝城 | 보성 | Посон | بوسونغ
jalmeokgesseumnida | jal meokgesseumnida | jal meokgesseumnida | jal meokgesseumnida | jal meokgesseumnida | jal meokgesseumnida | jal meokgesseumnida | 잘 먹겠습니다 | jal meokgesseumnida | jal meokgesseumnida
jjimjilbang | jjimjilbang | jjimjilbang | jjimjilbang | jjimjilbang | jjimjilbang | jjimjilbang | 찜질방 | jjimjilbang | jjimjilbang
yutnori | yut nori | yut nori | yut nori | yut nori | yut nori | yut nori | 윷놀이 | yut nori | yut nori
SONGPYEON UNDER THE FULL MOON | SONGPYEON SOB A LUA CHEIA | SONGPYEON BAJO LA LUNA LLENA | SONGPYEON SOUS LA PLEINE LUNE | SONGPYEON SA ILALIM NG KABILUGAN NG BUWAN | BÁNH SONGPYEON DƯỚI TRĂNG RẰM | 满月下的松饼 | 보름달 아래 송편 | СОНПХЁН ПОД ПОЛНОЙ ЛУНОЙ | سونغبيون تحت البدر
THE SEA WOMEN OF JEJU | AS MULHERES DO MAR DE JEJU | LAS MUJERES DEL MAR DE JEJU | LES FEMMES DE LA MER DE JEJU | ANG MGA BABAE NG DAGAT NG JEJU | NHỮNG NGƯỜI PHỤ NỮ BIỂN JEJU | 济州岛的海女 | 제주의 바다 여인들 | ЖЕНЩИНЫ МОРЯ С ЧЕДЖУ | نساء البحر في جيجو
THE CURE FOR EVERYTHING | O REMÉDIO PARA TUDO | LA CURA PARA TODO | LE REMÈDE À TOUT | ANG GAMOT SA LAHAT | PHƯƠNG THUỐC CHỮA MỌI THỨ | 包治百病 | 만병통치약 | ЛЕКАРСТВО ОТ ВСЕГО | علاج لكل شيء
YOU'VE GOT THIS | VOCÊ CONSEGUE | TÚ PUEDES | TU VAS Y ARRIVER | KAYA MO 'YAN | BẠN LÀM ĐƯỢC MÀ | 你能行 | 넌 할 수 있어 | У ТЕБЯ ВСЁ ПОЛУЧИТСЯ | أنت قادر على ذلك
CAREFUL, THE SYRUP IS HOT | CUIDADO, A CALDA ESTÁ QUENTE | CUIDADO, EL ALMÍBAR QUEMA | ATTENTION, LE SIROP EST CHAUD | INGAT, MAINIT ANG SYRUP | CẨN THẬN, SI-RÔ NÓNG LẮM | 小心，糖浆很烫 | 조심, 시럽 뜨거워 | ОСТОРОЖНО, СИРОП ГОРЯЧИЙ | انتبه، الشراب ساخن
THE JAR TERRACE IN WINTER | O TERRAÇO DOS POTES NO INVERNO | LA TERRAZA DE TINAJAS EN INVIERNO | LA TERRASSE DES JARRES EN HIVER | ANG TERASA NG MGA BANGA SA TAGLAMIG | SÂN VẠI MÙA ĐÔNG | 冬日酱缸台 | 겨울 장독대 풍경 | ТЕРРАСА С КУВШИНАМИ ЗИМОЙ | شرفة الجرار في الشتاء
FLOWERS OF KOREA · Nº 1 | FLORES DA COREIA · Nº 1 | FLORES DE COREA · N.º 1 | FLEURS DE CORÉE · N° 1 | MGA BULAKLAK NG KOREA · BLG. 1 | HOA XỨ HÀN · SỐ 1 | 韩国之花 · 第1号 | 한국의 꽃 · 제1호 | ЦВЕТЫ КОРЕИ · № 1 | زهور كوريا · رقم 1
ONE BOWL, ONE YEAR OLDER | UMA TIGELA, UM ANO MAIS VELHO | UN TAZÓN, UN AÑO MÁS | UN BOL, UN AN DE PLUS | ISANG MANGKOK, ISANG TAONG DAGDAG | MỘT BÁT CANH, THÊM MỘT TUỔI | 一碗年糕汤，长一岁 | 한 그릇에 한 살 더 | ОДНА ТАРЕЛКА — НА ГОД СТАРШЕ | وعاء واحد، عام إضافي
OUR HOME | NOSSO LAR | NUESTRO HOGAR | NOTRE MAISON | AMING TAHANAN | NHÀ CỦA CHÚNG TA | 我们的家 | 우리의 보금자리 | НАШ ДОМ | بيتنا
SEOUL · LOVE LOCKS AT DUSK | SEUL · CADEADOS DO AMOR AO ENTARDECER | SEÚL · CANDADOS DEL AMOR AL ATARDECER | SÉOUL · CADENAS D'AMOUR AU CRÉPUSCULE | SEOUL · MGA KANDADO NG PAG-IBIG SA DAPITHAPON | SEOUL · Ổ KHÓA TÌNH YÊU LÚC CHẠNG VẠNG | 首尔 · 黄昏的爱情锁 | 서울 · 해 질 녘 사랑의 자물쇠 | СЕУЛ · ЗАМКИ ЛЮБВИ В СУМЕРКАХ | سيول · أقفال الحب عند الغسق
HEAD OR TAIL FIRST? | PRIMEIRO A CABEÇA OU O RABO? | ¿PRIMERO LA CABEZA O LA COLA? | LA TÊTE OU LA QUEUE D'ABORD ? | ULO O BUNTOT MUNA? | ĂN ĐẦU HAY ĐUÔI TRƯỚC? | 先吃头还是尾？ | 머리부터? 꼬리부터? | С ГОЛОВЫ ИЛИ С ХВОСТА? | الرأس أولًا أم الذيل؟
ONE MORE ROUND IN THE RAIN | MAIS UMA RODADA NA CHUVA | UNA RONDA MÁS BAJO LA LLUVIA | UNE DERNIÈRE TOURNÉE SOUS LA PLUIE | ISA PANG ROUND SA ULAN | THÊM MỘT CHẦU DƯỚI MƯA | 雨中再来一轮 | 비 오는 날 한 잔 더 | ЕЩЁ ПО ОДНОЙ ПОД ДОЖДЁМ | جولة أخرى تحت المطر
SIZZLE, SNIP, WRAP, REPEAT | CHIA, CORTA, ENROLA, REPETE | CHISPORROTEA, CORTA, ENVUELVE, REPITE | GRÉSILLE, COUPE, ENROULE, RECOMMENCE | IHAW, GUPIT, BALOT, ULIT | NƯỚNG, CẮT, CUỐN, LẶP LẠI | 煎、剪、包，再来 | 굽고, 자르고, 싸고, 또 | ЖАРЬ, РЕЖЬ, ЗАВОРАЧИВАЙ, ПОВТОРЯЙ | اشوِ، قصّ، لُفّ، كرّر
BEST EATEN OFF THE LID | MELHOR COMIDO NA TAMPA | MEJOR COMIDO EN LA TAPA | MEILLEUR MANGÉ DANS LE COUVERCLE | MAS MASARAP SA TAKIP | ĂN TRÊN NẮP NỒI MỚI NGON | 用锅盖吃最香 | 냄비 뚜껑에 먹어야 제맛 | ВКУСНЕЕ ВСЕГО С КРЫШКИ | ألذّ حين يؤكل على الغطاء
KIMJANG DAY · ALL HANDS IN | DIA DE KIMJANG · TODO MUNDO AJUDA | DÍA DE KIMJANG · TODOS A AYUDAR | JOUR DE KIMJANG · TOUT LE MONDE S'Y MET | ARAW NG KIMJANG · TULONG-TULONG LAHAT | NGÀY KIMJANG · CẢ NHÀ CÙNG LÀM | 腌泡菜日 · 全家齐动手 | 김장하는 날 · 다 같이 | ДЕНЬ КИМЧЖАН · ВСЕ ЗА ДЕЛО | يوم الكيمجانغ · الجميع يساعد
JEJU TANGERINES · PEEL & SHARE | TANGERINAS DE JEJU · DESCASQUE E DIVIDA | MANDARINAS DE JEJU · PELA Y COMPARTE | MANDARINES DE JEJU · ÉPLUCHE ET PARTAGE | DALANDAN NG JEJU · BALATAN AT IBAHAGI | QUÝT JEJU · BÓC VÀ CHIA NHAU | 济州橘子 · 剥开分享 | 제주 귤 · 까서 나눠 먹기 | МАНДАРИНЫ С ЧЕДЖУ · ЧИСТИ И ДЕЛИСЬ | يوسفي جيجو · قشّر وشارك
JEJU'S STONE GRANDFATHER | O AVÔ DE PEDRA DE JEJU | EL ABUELO DE PIEDRA DE JEJU | LE GRAND-PÈRE DE PIERRE DE JEJU | ANG BATONG LOLO NG JEJU | ÔNG ĐÁ CỦA JEJU | 济州石头爷爷 | 제주의 돌 할아버지 | КАМЕННЫЙ ДЕДУШКА ЧЕДЖУ | الجد الحجري في جيجو
GREEN TEA HILLS IN MAY | COLINAS DE CHÁ VERDE EM MAIO | COLINAS DE TÉ VERDE EN MAYO | COLLINES DE THÉ VERT EN MAI | MGA BUROL NG GREEN TEA SA MAYO | ĐỒI TRÀ XANH THÁNG NĂM | 五月的绿茶山丘 | 5월의 녹차 언덕 | ХОЛМЫ ЗЕЛЁНОГО ЧАЯ В МАЕ | تلال الشاي الأخضر في مايو
THANK YOU FOR THE FOOD | OBRIGADO PELA COMIDA | GRACIAS POR LA COMIDA | MERCI POUR LE REPAS | SALAMAT SA PAGKAIN | CẢM ƠN VÌ BỮA ĂN | 我开动了 | 맛있게 먹을게요 | СПАСИБО ЗА ЕДУ | شكرًا على الطعام
EGGS, SIKHYE & A LAMB TOWEL | OVOS, SIKHYE E UMA TOALHA DE CARNEIRINHO | HUEVOS, SIKHYE Y UNA TOALLA DE CORDERITO | ŒUFS, SIKHYE ET SERVIETTE EN MOUTON | ITLOG, SIKHYE AT TUWALYANG TUPA | TRỨNG, SIKHYE & KHĂN CỪU | 鸡蛋、甜米露和羊角毛巾 | 계란, 식혜, 그리고 양머리 수건 | ЯЙЦА, СИКХЕ И ПОЛОТЕНЦЕ-БАРАШЕК | بيض وسيكهي ومنشفة الخروف
FOUR STICKS, ONE LOUD FAMILY | QUATRO VARETAS, UMA FAMÍLIA BARULHENTA | CUATRO PALITOS, UNA FAMILIA RUIDOSA | QUATRE BÂTONNETS, UNE FAMILLE BRUYANTE | APAT NA PATPAT, ISANG MAINGAY NA PAMILYA | BỐN QUE, MỘT GIA ĐÌNH ỒN ÀO | 四根木棍，一家热闹 | 윷가락 넷, 시끌벅적한 가족 | ЧЕТЫРЕ ПАЛОЧКИ, ОДНА ШУМНАЯ СЕМЬЯ | أربع عصي وعائلة صاخبة
""")
