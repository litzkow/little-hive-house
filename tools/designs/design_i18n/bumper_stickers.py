"""Bumper Stickers."""
from design_i18n import make, more

T = make([
    ("groceries", "mercado", "compras", "courses", "grocery", "đi chợ", "购物清单", "장보기", "покупки", "مشتريات"),
    ("milk", "leite", "leche", "lait", "gatas", "sữa", "牛奶", "우유", "молоко", "حليب"),
    ("eggs", "ovos", "huevos", "œufs", "itlog", "trứng", "鸡蛋", "달걀", "яйца", "بيض"),
    ("snacks!!!", "petiscos!!!", "¡¡¡botanas!!!", "goûters !!!", "merienda!!!", "đồ ăn vặt!!!", "零食！！！", "간식!!!", "вкусняшки!!!", "سناكات!!!"),
    ("IFYOUCANREADTHIS", "se você pode ler isto", "si puedes leer esto", "si tu peux lire ceci", "kung nababasa mo ito", "nếu bạn đọc được dòng này",
     "如果你看得到这行字", "이 글이 보인다면", "если ты это читаешь", "إذا كنت تقرأ هذا"),
    ("CLOSETHEFRIDGE!", "feche a geladeira!", "¡cierra el refri!", "ferme le frigo !", "isara ang ref!", "đóng tủ lạnh lại!", "请关好冰箱！",
     "냉장고 문 닫아!", "закрой холодильник!", "أغلق الثلاجة!"),
    ("WE'RE NOT COOLING THE KITCHEN", "não estamos gelando a cozinha", "no estamos enfriando la cocina", "on ne refroidit pas la cuisine",
     "hindi natin pinapalamig ang kusina", "chúng ta không làm mát cả bếp", "我们可不是在给厨房降温", "부엌 냉방하는 거 아니야", "мы не охлаждаем кухню", "لسنا نبرّد المطبخ"),
    ("IBRAKE", "eu freio", "freno", "je freine", "prepreno ako", "tôi dừng xe", "看到咖啡", "커피 보면", "торможу", "أتوقف"),
    ("FORCOFFEE", "por café", "por café", "pour un café", "para sa kape", "vì cà phê", "我就刹车", "멈춰요", "ради кофе", "من أجل القهوة"),
    ("RUNNINGON", "movido a", "funciona con", "carbure aux", "tumatakbo sa", "chạy bằng", "燃料：", "아재개그로", "работает на", "يعمل بـ"),
    ("DADJOKES", "piadas de pai", "chistes de papá", "blagues de papa", "biro ni tatay", "chuyện cười của bố", "老爸冷笑话", "달리는 중", "папиных шутках", "نكات بابا"),
    ("ALWAYS FULL", "sempre cheio", "siempre lleno", "toujours plein", "laging puno", "luôn đầy", "永远满格", "항상 가득", "всегда полный", "ممتلئ دائمًا"),
    ("no refills needed", "não precisa reabastecer", "no necesita recarga", "pas besoin de refaire le plein", "hindi kailangang magpakarga",
     "không cần đổ thêm", "无需加油", "충전 필요 없음", "заправка не нужна", "لا يحتاج إلى تعبئة"),
    ("DOG", "cão", "perro", "chien", "aso", "cún", "狗狗", "강아지", "собака", "كلب"),
    ("ONBOARD", "a bordo", "a bordo", "à bord", "sakay", "trên xe", "在车上", "탑승 중", "на борту", "على متن السيارة"),
    ("woof!", "au au!", "¡guau!", "ouaf !", "aw aw!", "gâu gâu!", "汪！", "멍!", "гав!", "هاو!"),
    ("GONEFISHING", "fui pescar", "me fui a pescar", "parti pêcher", "nangisda", "đi câu cá", "钓鱼去了", "낚시 갔음", "ушёл на рыбалку", "ذهبت للصيد"),
    ("ESTABLISHED: TODAY", "desde: hoje", "desde: hoy", "depuis : aujourd'hui", "mula: ngayon", "từ: hôm nay", "始于：今天", "설립: 오늘",
     "с сегодняшнего дня", "منذ: اليوم"),
    ("back whenever", "volto quando der", "vuelvo cuando sea", "de retour quand je veux", "babalik kung kailan", "về lúc nào không biết", "随时回来",
     "언젠가 돌아옴", "вернусь когда-нибудь", "سأعود متى شئت"),
    ("DON'T FOLLOW ME", "não me siga", "no me sigas", "ne me suivez pas", "huwag mo akong sundan", "đừng theo tôi", "别跟着我", "따라오지 마세요",
     "не следуй за мной", "لا تتبعني"),
    ("I'M LOST TOO", "também tô perdido", "yo también estoy perdido", "je suis perdu aussi", "naliligaw rin ako", "tôi cũng lạc đường", "我也迷路了",
     "저도 길을 잃었어요", "я тоже заблудился", "أنا تائه أيضًا"),
    ("ROADTRIP", "pé na estrada", "viaje por carretera", "road trip", "road trip", "phượt", "公路旅行", "로드 트립", "в дорогу", "رحلة برية"),
    ("ready!", "pronto!", "¡listos!", "prêts !", "handa na!", "sẵn sàng!", "出发！", "준비 완료!", "готовы!", "جاهزون!"),
    ("Sunday", "Motorista", "Conductor", "Conducteur", "Drayber", "Tài xế", "周日", "일요일", "Воскресный", "سائق"),
    ("Driver", "de Domingo", "de Domingo", "du Dimanche", "ng Linggo", "Chủ Nhật", "司机", "드라이버", "водитель", "يوم الأحد"),
    ("IN NO HURRY", "sem pressa", "sin prisa", "pas pressé", "hindi nagmamadali", "không vội", "不急不急", "서두르지 않음", "не спешу", "لست مستعجلًا"),
    ("THISCARSTOPS", "este carro para", "este auto se detiene", "cette voiture s'arrête", "humihinto ang kotseng ito", "xe này dừng", "这辆车",
     "이 차는", "эта машина", "هذه السيارة تتوقف"),
    ("ATALLYARDSALES", "em todo bazar de garagem", "en todas las ventas de garaje", "à tous les vide-greniers", "sa lahat ng garage sale",
     "ở mọi chợ đồ cũ", "见二手摊就停", "모든 벼룩시장에 멈춤", "у каждой распродажи", "عند كل بيع في الساحة"),
    ("YARD", "bazar", "venta", "vide-", "garage", "chợ", "旧货", "벼룩", "распро", "بيع"),
    ("SALE", "de garagem", "de garaje", "grenier", "sale", "đồ cũ", "甩卖", "시장", "дажа", "مستعمل"),
])
TITLE = {"dont-follow-me-im-lost-too": ["DON'T FOLLOW ME", "I'M LOST TOO"], "if-you-can-read-this": ["IFYOUCANREADTHIS", "CLOSETHEFRIDGE!"], "i-brake-for-coffee": ["IBRAKE", "FORCOFFEE"],
         "running-on-dad-jokes": ["RUNNINGON", "DADJOKES"], "dog-on-board": ["DOG", "ONBOARD"], "gone-fishing": ["GONEFISHING"],
         "road-trip-ready": ["ROADTRIP", "ready!"], "sunday-driver": ["Sunday", "Driver"], "this-car-stops-at-all-yard-sales": ["THISCARSTOPS", "ATALLYARDSALES"]}

# ---- the designs behind "See more"
more(T, """
Arewe | já | ¿ya | on est | nandiyan | sắp | 到了 | 아직 | мы уже | هل
THERE YET? | chegamos? | llegamos? | bientôt arrivés ? | na ba tayo? | tới chưa? | 没？ | 멀었어? | приехали? | وصلنا؟
BACKSEAT COUNTY | condado do banco de trás | condado del asiento trasero | comté de la banquette arrière | probinsya ng likurang upuan | xứ ghế sau | 后座县 | 뒷좌석 마을 | округ заднего сиденья | مقاطعة المقعد الخلفي
NOPE | não | no | non | hindi pa | chưa | 还没 | 아니 | нет | لا
Mom's | táxi | taxi | taxi | taxi | taxi | 妈妈 | 엄마 | мамино | تاكسي
TAXI | da mamãe | de mamá | de maman | ni nanay | của mẹ | 出租车 | 택시 | такси | ماما
NO REFUNDS · NO TIPS NEEDED | sem reembolso · sem gorjeta | sin reembolsos · sin propinas | ni remboursement · ni pourboire | walang refund · walang tip | không hoàn tiền · không cần tip | 不退款 · 不收小费 | 환불 없음 · 팁 사절 | без возврата · без чаевых | لا استرداد · لا بقشيش
RESERVED | reservado | reservado | réservé | reserbado | dành riêng | 专用 | 전용 | только для | محجوز
GRANDMA | vovó | abuela | mamie | lola | bà | 奶奶 | 할머니 | бабушки | للجدة
PARKINGONLY | estacionamento | estacionamiento | parking | paradahan | chỗ đỗ xe | 停车位 | 주차 | парковка | موقف
all others will be | os outros serão | los demás serán | les autres seront | ang iba ay | người khác sẽ bị | 其他人会被 | 다른 사람은 | остальных | الباقون
SPOILED | mimados | consentidos | gâtés | ii-spoil | chiều hư | 宠坏 | 쿠키로 | избалуем | سندلّلهم
WITH COOKIES | com biscoitos | con galletas | de biscuits | ng cookies | bằng bánh quy | 用饼干 | 버릇 나빠져요 | печеньем | بالكعك
HONKIF | buzine se | toca el claxon | klaxonne si | bumusina kung | bóp còi nếu | 开心 | 행복하면 | сигналь, | زمّر
YOU'REHAPPY | está feliz | si eres feliz | tu es heureux | masaya ka | bạn vui | 就按喇叭 | 빵빵 | если счастлив | إن كنت سعيدًا
beep beep! | bi-bi! | ¡pip pip! | tut tut ! | beep beep! | bíp bíp! | 嘀嘀！ | 빵빵! | би-бип! | بيب بيب!
AIR MAIL | correio aéreo | correo aéreo | par avion | air mail | thư máy bay | 航空邮件 | 항공 우편 | авиапочта | بريد جوي
EXIT 1 | saída 1 | salida 1 | sortie 1 | labasan 1 | lối ra 1 | 出口 1 | 출구 1 | съезд 1 | مخرج 1
NEXTEXIT | próxima saída | próxima salida | prochaine sortie | susunod na labasan | lối ra tiếp theo | 下一出口 | 다음 출구 | следующий съезд | المخرج التالي
ADVENTURE | aventura | aventura | aventure | pakikipagsapalaran | phiêu lưu | 冒险 | 모험 | приключение | مغامرة
½ MILE | 800 m | 800 m | 800 m | ½ milya | 800 m | 800 米 | 800m | 800 м | 800 م
and proud of it | e com orgulho | y orgulloso | et fier de l'être | at proud ako | và tự hào | 并以此为荣 | 그래도 당당해 | и горжусь этим | وأفتخر بذلك
MILES | km | km | km | milya | km | 公里 | km | км | كم
POWEREDBY | movido a | funciona con | carbure au | pinapagana ng | chạy bằng | 动力来源 | 연료는 | работает на | يعمل بـ
COFFEE | café | café | café | kape | cà phê | 咖啡 | 커피 | кофе | القهوة
&chaos | & caos | & caos | & au chaos | & gulo | & hỗn loạn | & 混乱 | & 혼돈 | & хаосе | والفوضى
AWAITS | te espera | te espera | t'attend | naghihintay | đang chờ | 在等你 | 기다리고 있어 | ждёт | بانتظارك
CERTIFIED | certificado | certificado | certifié | sertipikado | có chứng nhận | 认证 | 공인 | дипломированный | معتمد
FREE | abraços | abrazos | câlins | libreng | ôm | 免费 | 무료 | бесплатные | عناق
HUGS | grátis | gratis | gratuits | yakap | miễn phí | 拥抱 | 포옹 | обнимашки | مجاني
FULL SERVICE | serviço completo | servicio completo | service complet | buong serbisyo | phục vụ tận tình | 全套服务 | 풀 서비스 | полный сервис | خدمة كاملة
OPEN 24 HOURS | aberto 24 horas | abierto 24 horas | ouvert 24 h/24 | bukas 24 oras | mở cửa 24 giờ | 24 小时营业 | 24시간 영업 | круглосуточно | مفتوح 24 ساعة
GOODTHINGS | coisas boas | lo bueno | les bonnes choses | ang magagandang bagay | điều tốt đẹp | 好事 | 좋은 일엔 | хорошее | الأشياء الجميلة
TAKETIME | levam tempo | toma tiempo | prennent du temps | ay may panahon | cần thời gian | 多磨 | 시간이 걸려요 | требует времени | تحتاج وقتًا
— slow down, friend — | — vai devagar, amigo — | — despacio, amigo — | — doucement, l'ami — | — dahan-dahan, kaibigan — | — chậm lại nào, bạn ơi — | — 慢点，朋友 — | — 천천히 가요, 친구 — | — не спеши, друг — | تمهّل يا صديقي
HONKIFYOU | buzine se | toca el claxon si | klaxonne si tu | bumusina kung | bóp còi nếu | 爱吃 | 타코를 | гуди, если | زمّر إن كنت
love | ama | amas | aimes | mahal mo | mê | 塔可 | 사랑하면 | любишь | تحب
TACOS! | tacos! | ¡los tacos! | les tacos ! | ang tacos! | tacos! | 就按喇叭！ | 빵빵! | тако! | التاكو!
extra salsa | salsa extra | salsa extra | sauce en plus | dagdag salsa | thêm sốt | 多加酱 | 살사 듬뿍 | побольше сальсы | صلصة إضافية
CAUTION | cuidado | cuidado | attention | ingat | chú ý | 注意 | 주의 | осторожно | تنبيه
KIDSSINGING | crianças cantando | niños cantando | enfants qui chantent | kumakantang bata | trẻ em đang hát | 孩子在唱歌 | 아이들 노래 중 | дети поют | أطفال يغنّون
at full volume | no volume máximo | a todo volumen | à plein volume | nang malakas | hết cỡ | 全音量 | 최대 볼륨으로 | на всю громкость | بأعلى صوت
WORKHARD | trabalhe duro | trabaja duro | travaille dur | magsipag | làm việc chăm | 努力工作 | 열심히 일하고 | работай усердно | اعمل بجد
NAPHARDER | cochile mais duro | duerme la siesta más | fais la sieste encore plus | mas matulog nang husto | ngủ trưa chăm hơn | 更努力睡午觉 | 더 열심히 낮잠 | спи ещё усерднее | ونَم بجدّ أكثر
MYOTHERCAR | meu outro carro | mi otro coche | mon autre voiture | ang isa ko pang sasakyan | xe kia của tôi | 我的另一辆车 | 내 다른 차는 | моя вторая машина | سيارتي الأخرى
ISABROOM | é uma vassoura | es una escoba | est un balai | ay walis | là cây chổi | 是扫帚 | 빗자루 | — метла | مكنسة
witchy & proud | bruxa com orgulho | bruja y orgullosa | sorcière et fière | witchy at proud | phù thủy và tự hào | 女巫也骄傲 | 마녀라서 당당해 | ведьма и горжусь | ساحرة وأفتخر
SNACKS | lanches | botanas | goûters | meryenda | ăn vặt | 零食 | 간식 | еде | التسالي
NORMAL | normal | lo normal | la normalité | ang normal | bình thường | 正常 | 평범한 건 | нормальность | العادي
ISBORING | é chato | es aburrido | c'est ennuyeux | ay boring | thì chán lắm | 很无聊 | 지루해 | — это скучно | مملّ
stay weird | continue esquisito | sigue siendo raro | reste bizarre | manatiling kakaiba | cứ lập dị đi | 保持怪异 | 계속 특별하게 | оставайся странным | ابقَ غريبًا
BETHE | seja o | sé lo | sois le | maging ang | hãy là | 做那份 | 선함이 | будь | كن
GOOD | bem | bueno | bien | mabuti | điều tốt | 美好 | 되어 줘 | добром | الخير
pass it on | passe adiante | pásalo | fais passer | ipasa mo | lan tỏa đi | 传递下去 | 나눠 줘 | передай дальше | انشره
domoreofwhat | faça mais do que | haz más de lo que | fais plus de ce qui | gawin pa ang mga bagay na | làm nhiều hơn điều | 多做 | 더 많이 해 | делай больше того, | افعل أكثر ما
MAKESYOU | te faz | te hace | te rend | nagpapasaya | khiến bạn | 让你 | 너를 행복하게 | что делает | يجعلك
HAPPY | feliz | feliz | heureux | sa iyo | hạnh phúc | 快乐的事 | 하는 일 | тебя счастливым | سعيدًا
I'DRATHERBE | eu preferia estar | preferiría estar | je préférerais être | mas gusto kong | tôi thà đang | 我宁愿 | 차라리 | лучше бы я | أفضّل أن أكون
ATTHE | na | en la | à la | nasa | ở | 在 | 해변에 | был на | على
BEACH | praia | playa | plage | beach | biển | 海边 | 있고 싶어 | море | الشاطئ
ISAMINIVAN | é uma minivan | es una minivan | est un monospace | ay minivan | là xe gia đình | 是小面包车 | 미니밴 | — минивэн | ميني فان
""")
SKIP = {"certified-backseat-driver"}   # "Backseat Driver" is drawn on the pennant: only "certified" would change
