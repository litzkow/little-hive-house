"""India: the Hindi and the dish names stay; the English lines are in each language."""
from design_i18n import make, more

T = make([
    ("MAY YOUR HOME BE FULL OF LIGHT", "que seu lar se encha de luz", "que tu hogar se llene de luz", "que ta maison soit pleine de lumière",
     "nawa'y mapuno ng liwanag ang tahanan mo", "chúc nhà bạn tràn ngập ánh sáng", "愿你家充满光明", "당신의 집에 빛이 가득하기를",
     "пусть твой дом будет полон света", "ليمتلئ بيتك بالنور"),
    ("NO RECIPE, JUST ANDAAZ", "sem receita, só andaaz", "sin receta, solo andaaz", "pas de recette, juste l'andaaz", "walang resipe, andaaz lang",
     "không công thức, chỉ andaaz", "没有食谱，全凭感觉", "레시피 없이, 감으로", "без рецепта, на глазок", "بلا وصفة، بالعين فقط"),
    ("It'snoticecream", "Não é sorvete", "No es helado", "Ce n'est pas de la glace", "Hindi ito ice cream", "Không phải kem đâu", "这不是冰淇淋",
     "아이스크림 아니야", "Это не мороженое", "ليس آيس كريم"),
    ("Vanilla", "Baunilha", "Vainilla", "Vanille", "Banilya", "Vani", "香草", "바닐라", "Ваниль", "فانيليا"),
    ("IT'S DAL. IT'S ALWAYS DAL.", "é dal. é sempre dal.", "es dal. siempre es dal.", "c'est du dal. c'est toujours du dal.", "dal ito. laging dal.",
     "là dal. lúc nào cũng là dal.", "是豆糊。永远是豆糊。", "달이야. 언제나 달이야.", "это дал. всегда дал.", "إنه دال. دائمًا دال."),
    ("THE ANSWER IS ALWAYS YES", "a resposta é sempre sim", "la respuesta siempre es sí", "la réponse est toujours oui", "laging oo ang sagot",
     "câu trả lời luôn là có", "答案永远是要", "대답은 언제나 예스", "ответ всегда «да»", "الجواب دائمًا نعم"),
    ("MAA · MOM'S HOME COOKING", "maa · a comida da mamãe", "maa · la comida de mamá", "maa · la cuisine de maman", "maa · luto ni nanay",
     "maa · cơm mẹ nấu", "maa · 妈妈的家常菜", "maa · 엄마의 집밥", "маа · мамина еда", "ماء · طبخ أمي"),
    ("3 HOURS · WITH INTERVAL", "3 horas · com intervalo", "3 horas · con intermedio", "3 heures · avec entracte", "3 oras · may intermisyon",
     "3 giờ · có giải lao", "3小时 · 含中场休息", "3시간 · 인터미션 포함", "3 часа · с антрактом", "3 ساعات · مع استراحة"),
    ("BALCONY", "balcão", "balcón", "balcon", "balkonahe", "ban công", "楼座", "발코니석", "балкон", "شرفة"),
    ("ROW F · 14", "fila f · 14", "fila f · 14", "rang f · 14", "hanay f · 14", "hàng f · 14", "F排 · 14", "F열 · 14", "ряд f · 14", "الصف F · 14"),
    ("NOW SHOWING · HOUSE FULL", "em cartaz · lotado", "en cartelera · lleno", "à l'affiche · complet", "palabas na · puno na", "đang chiếu · hết vé",
     "正在上映 · 满座", "상영 중 · 매진", "сейчас в кино · аншлаг", "يُعرض الآن · كامل العدد"),
    ("TAJ MAHAL", "taj mahal", "taj mahal", "taj mahal", "taj mahal", "taj mahal", "泰姬陵", "타지마할", "тадж-махал", "تاج محل"),
    ("AGRA · AT FIRST LIGHT", "agra · ao amanhecer", "agra · al amanecer", "agra · au petit jour", "agra · sa bukang-liwayway", "agra · lúc bình minh",
     "阿格拉 · 晨曦初现", "아그라 · 새벽빛", "агра · на рассвете", "أغرا · مع أول ضوء"),
    ("BACKWATERS · SLOW, GOLDEN DAYS", "remansos · dias lentos e dourados", "remansos · días lentos y dorados", "backwaters · jours lents et dorés",
     "backwaters · mabagal at gintong mga araw", "vùng nước tĩnh · những ngày chậm và vàng", "回水 · 慢悠悠的金色时光", "백워터 · 느리고 황금빛 날들",
     "заводи · медленные золотые дни", "المياه الراكدة · أيام بطيئة ذهبية"),
    ("THREE WHISTLES & THE DAL IS DONE", "três apitos e o dal está pronto", "tres silbidos y el dal está listo", "trois sifflets et le dal est prêt",
     "tatlong sipol at luto na ang dal", "ba tiếng còi là dal chín", "响三声，豆糊就好了", "휘슬 세 번이면 달 완성", "три свистка, и дал готов",
     "ثلاث صفارات والدال جاهز"),
])
TITLE = {"taj-mahal": ["TAJ MAHAL"], "its-not-ice-cream": ["It'snoticecream"]}

# ---- the designs behind "See more" (the Hindi stays)
more(T, """
WHEN THE RAINS COME, HE DANCES | QUANDO AS CHUVAS CHEGAM, ELE DANÇA | CUANDO LLEGAN LAS LLUVIAS, ÉL BAILA | QUAND LES PLUIES ARRIVENT, IL DANSE | KAPAG DUMATING ANG ULAN, SUMASAYAW SIYA | KHI MƯA ĐẾN, CHÀNG MÚA | 雨季来临时，他翩翩起舞 | 비가 오면 그는 춤춘다 | КОГДА ПРИХОДЯТ ДОЖДИ, ОН ТАНЦУЕТ | حين تأتي الأمطار، يرقص
23 KILOS, NOT ONE GRAM MORE | 23 QUILOS, NEM UM GRAMA A MAIS | 23 KILOS, NI UN GRAMO MÁS | 23 KILOS, PAS UN GRAMME DE PLUS | 23 KILO, WALANG LABIS KAHIT ISANG GRAMO | 23 KÝ, KHÔNG HƠN MỘT GRAM | 23公斤，一克都不能多 | 23킬로, 1그램도 더는 안 돼 | 23 КИЛО, НИ ГРАММА БОЛЬШЕ | 23 كيلو، ولا غرام زيادة
EXTRA GHEE, EXTRA LOVE | MAIS GHEE, MAIS AMOR | MÁS GHEE, MÁS AMOR | PLUS DE GHEE, PLUS D'AMOUR | DAGDAG NA GHEE, DAGDAG NA PAG-IBIG | THÊM BƠ GHEE, THÊM YÊU THƯƠNG | 多放酥油，多份爱 | 기 듬뿍, 사랑 듬뿍 | БОЛЬШЕ ГХИ, БОЛЬШЕ ЛЮБВИ | سمن أكثر، حب أكثر
GARAM GARAM, FROM THE KADAI | GARAM GARAM, DIRETO DA KADAI | GARAM GARAM, RECIÉN SALIDO DE LA KADAI | GARAM GARAM, TOUT JUSTE SORTI DE LA KADAI | GARAM GARAM, MULA SA KADAI | GARAM GARAM, NÓNG HỔI TỪ CHẢO | 热乎乎，刚出锅 | 가람 가람, 냄비에서 막 꺼낸 | ГАРАМ-ГАРАМ, ПРЯМО ИЗ КАДАИ | غرم غرم، من المقلاة مباشرة
DECOCTION FIRST, THEN THE WORLD | PRIMEIRO O CAFÉ, DEPOIS O MUNDO | PRIMERO EL CAFÉ, LUEGO EL MUNDO | D'ABORD LE CAFÉ, ENSUITE LE MONDE | KAPE MUNA, SAKA ANG MUNDO | CÀ PHÊ TRƯỚC, THẾ GIỚI SAU | 先煮咖啡，再管世界 | 커피 먼저, 세상은 그다음 | СНАЧАЛА КОФЕ, ПОТОМ ВЕСЬ МИР | القهوة أولًا، ثم العالم
EXTRA SAMBAR, AMMA! | MAIS SAMBAR, AMMA! | ¡MÁS SAMBAR, AMMA! | PLUS DE SAMBAR, AMMA ! | DAGDAG NA SAMBAR, AMMA! | THÊM SAMBAR NHÉ, MẸ! | 多加点桑巴汤，妈妈！ | 삼바르 더 주세요, 엄마! | ЕЩЁ САМБАРА, МАМА! | سامبار إضافي يا أمي!
NO EVIL EYE ON THIS HOME | NENHUM MAU-OLHADO NESTE LAR | NINGÚN MAL DE OJO EN ESTE HOGAR | PAS DE MAUVAIS ŒIL SUR CETTE MAISON | WALANG USOG SA TAHANANG ITO | KHÔNG MẮT ÁC NÀO CHẠM ĐẾN NHÀ NÀY | 邪眼远离此家 | 이 집에 나쁜 눈길은 없기를 | НИКАКОГО СГЛАЗА В ЭТОМ ДОМЕ | لا عين حاسدة على هذا البيت
UTTARAYAN · KITES ON EVERY ROOF | UTTARAYAN · PIPAS EM TODOS OS TELHADOS | UTTARAYAN · COMETAS EN CADA TEJADO | UTTARAYAN · DES CERFS-VOLANTS SUR CHAQUE TOIT | UTTARAYAN · SARANGGOLA SA BAWAT BUBONG | UTTARAYAN · DIỀU TRÊN MỌI MÁI NHÀ | 风筝节 · 每个屋顶都有风筝 | 우타라얀 · 지붕마다 연 | УТТАРАЯН · ЗМЕИ НА КАЖДОЙ КРЫШЕ | أوتارايان · طائرات ورقية على كل سطح
onemoreroti | mais um roti | un roti más | encore un roti | isa pang roti | thêm một cái roti | 再来一张饼 | 로티 하나만 더 | ещё одну лепёшку | رغيف روتي آخر
MUMMY, EVERY SINGLE MEAL | MAMÃE, EM TODA REFEIÇÃO | MAMÁ, EN CADA COMIDA | MAMAN, À CHAQUE REPAS | SI MAMA, SA BAWAT KAINAN | MẸ ƠI, BỮA NÀO CŨNG VẬY | 妈妈每顿饭都这么说 | 엄마는 매 끼니마다 | МАМА, НА КАЖДОМ ОБЕДЕ | ماما، في كل وجبة
ONE RUBBER BAND FROM FIXED | A UM ELÁSTICO DE FICAR CONSERTADO | A UNA LIGA DE QUEDAR ARREGLADO | À UN ÉLASTIQUE D'ÊTRE RÉPARÉ | ISANG GOMANG LANG, AYOS NA | CHỈ THIẾU MỘT SỢI THUN LÀ XONG | 一根橡皮筋就能修好 | 고무줄 하나면 고쳐져 | ОДНА РЕЗИНКА — И ПОЧИНЕНО | رباط مطاطي واحد ويُصلَح
WITH BOTH CHUTNEYS, PLEASE | COM OS DOIS CHUTNEYS, POR FAVOR | CON LOS DOS CHUTNEYS, POR FAVOR | AVEC LES DEUX CHUTNEYS, S'IL VOUS PLAÎT | MAY DALAWANG CHUTNEY, PAKI | CẢ HAI LOẠI SỐT NHÉ | 两种酸辣酱都要 | 처트니 둘 다 주세요 | С ОБОИМИ ЧАТНИ, ПОЖАЛУЙСТА | مع الصلصتين من فضلك
WORTH EVERY MINUTE OF DUM | VALE CADA MINUTO DE DUM | VALE CADA MINUTO DE DUM | VAUT CHAQUE MINUTE DE DUM | SULIT ANG BAWAT MINUTO NG DUM | XỨNG ĐÁNG TỪNG PHÚT HẦM | 每一分钟的焖煮都值得 | 뜸 들인 시간이 아깝지 않아 | СТОИТ КАЖДОЙ МИНУТЫ ТОМЛЕНИЯ | تستحق كل دقيقة من الطهي البطيء
A THREAD AND A PROMISE | UM FIO E UMA PROMESSA | UN HILO Y UNA PROMESA | UN FIL ET UNE PROMESSE | ISANG SINULID AT ISANG PANGAKO | MỘT SỢI CHỈ VÀ MỘT LỜI HỨA | 一根线，一个承诺 | 실 한 가닥과 약속 하나 | НИТЬ И ОБЕЩАНИЕ | خيط ووعد
RATNAGIRI · GRADE A | RATNAGIRI · TIPO A | RATNAGIRI · CALIDAD A | RATNAGIRI · CATÉGORIE A | RATNAGIRI · GRADE A | RATNAGIRI · LOẠI A | 拉特纳吉里 · A级 | 라트나기리 · A등급 | РАТНАГИРИ · СОРТ А | راتناجيري · درجة أولى
mangoseason | época de manga | temporada de mango | saison des mangues | panahon ng mangga | mùa xoài | 芒果季 | 망고 철 | сезон манго | موسم المانجو
AAM KA MAUSAM · BY THE DOZEN | AAM KA MAUSAM · NA DÚZIA | AAM KA MAUSAM · POR DOCENA | AAM KA MAUSAM · À LA DOUZAINE | AAM KA MAUSAM · TIG-DOSENA | AAM KA MAUSAM · THEO TÁ | AAM KA MAUSAM · 按打卖 | AAM KA MAUSAM · 한 다스씩 | AAM KA MAUSAM · ДЮЖИНАМИ | AAM KA MAUSAM · بالدزينة
CHAI, PAKORE & THE FIRST RAIN | CHAI, PAKORA E A PRIMEIRA CHUVA | CHAI, PAKORAS Y LA PRIMERA LLUVIA | CHAÏ, PAKORAS ET LA PREMIÈRE PLUIE | CHAI, PAKORA AT ANG UNANG ULAN | TRÀ CHAI, PAKORA & CƠN MƯA ĐẦU MÙA | 奶茶、炸菜与第一场雨 | 차이, 파코라, 그리고 첫 비 | ЧАЙ, ПАКОРЫ И ПЕРВЫЙ ДОЖДЬ | شاي وباكورا وأول مطر
SHOES OFF, COME ON IN | TIRE OS SAPATOS E ENTRE | QUÍTATE LOS ZAPATOS Y PASA | ENLÈVE TES CHAUSSURES ET ENTRE | HUBARIN ANG SAPATOS, TULOY KA | CỞI GIÀY RỒI VÀO NHÀ NHÉ | 脱鞋，请进 | 신발 벗고 들어와 | РАЗУВАЙСЯ, ЗАХОДИ | اخلع حذاءك وتفضّل
GULLY CRICKET · ONE TIP, ONE HAND | CRÍQUETE DE RUA · UM QUIQUE, UMA MÃO | CRÍQUET CALLEJERO · UN BOTE, UNA MANO | CRICKET DE RUE · UN REBOND, UNE MAIN | CRICKET SA KALYE · ISANG TALBOG, ISANG KAMAY | CRICKET ĐƯỜNG PHỐ · MỘT NẢY, MỘT TAY | 街头板球 · 一弹一手 | 골목 크리켓 · 원 바운드, 한 손 | УЛИЧНЫЙ КРИКЕТ · ОДИН ОТСКОК, ОДНА РУКА | كريكيت الأزقة · ارتداد واحد، يد واحدة
Jaipur | Jaipur | Jaipur | Jaipur | Jaipur | Jaipur | 斋浦尔 | 자이푸르 | Джайпур | جايبور
THE PINK CITY | A CIDADE ROSA | LA CIUDAD ROSA | LA VILLE ROSE | ANG KULAY-ROSAS NA LUNGSOD | THÀNH PHỐ HỒNG | 粉红之城 | 핑크 시티 | РОЗОВЫЙ ГОРОД | المدينة الوردية
Nani'skitchen | Cozinha da Nani | La cocina de Nani | La cuisine de Nani | Kusina ni Nani | Bếp của bà Nani | 外婆的厨房 | 외할머니의 부엌 | Кухня бабушки | مطبخ ناني
BEST FOOD IN THE WHOLE WORLD | A MELHOR COMIDA DO MUNDO INTEIRO | LA MEJOR COMIDA DEL MUNDO ENTERO | LA MEILLEURE CUISINE DU MONDE ENTIER | PINAKAMASARAP NA PAGKAIN SA BUONG MUNDO | MÓN NGON NHẤT THẾ GIỚI | 全世界最好吃的饭 | 세상에서 제일 맛있는 밥 | САМАЯ ВКУСНАЯ ЕДА НА СВЕТЕ | أطيب طعام في العالم كله
""")
