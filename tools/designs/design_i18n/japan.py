"""Japan: the Japanese stays; the English lines are in each language."""
from design_i18n import make, more

T = make([
    ("LANTERNS AT DUSK", "lanternas ao entardecer", "farolillos al atardecer", "lanternes au crépuscule", "mga parol sa takipsilim", "đèn lồng lúc hoàng hôn",
     "黄昏的灯笼", "해 질 녘의 등불", "фонарики в сумерках", "فوانيس عند الغسق"),
    ("THE GATE IN THE SEA", "o portal no mar", "la puerta en el mar", "le portail dans la mer", "ang tarangkahan sa dagat", "cổng torii giữa biển",
     "海上的鸟居", "바다 위의 도리이", "ворота в море", "البوابة في البحر"),
    ("GOOD EVENING", "boa noite", "buenas noches", "bonsoir", "magandang gabi", "chào buổi tối", "晚上好", "안녕하세요 (저녁)", "добрый вечер", "مساء الخير"),
    ("SLURPING IS POLITE HERE", "aqui é educado fazer barulho", "aquí sorber es de buena educación", "ici, aspirer bruyamment est poli",
     "dito, magalang ang humigop nang malakas", "ở đây húp sùm sụp là lịch sự", "在这里吸面出声是礼貌", "여기선 후루룩이 예의", "здесь хлюпать вежливо",
     "هنا الشفط بصوت من الأدب"),
    ("BECKONING GOOD LUCK", "chamando a boa sorte", "llamando a la buena suerte", "qui appelle la chance", "tumatawag ng suwerte", "vẫy gọi may mắn",
     "招来好运", "행운을 부르는", "зовёт удачу", "يجلب الحظ"),
    ("SNOW OUTSIDE, WARM INSIDE", "neve lá fora, calor aqui dentro", "nieve afuera, calor adentro", "neige dehors, chaleur dedans", "niyebe sa labas, init sa loob",
     "ngoài tuyết, trong ấm", "外面下雪，里面温暖", "밖엔 눈, 안은 따뜻하게", "снаружи снег, внутри тепло", "ثلج في الخارج ودفء في الداخل"),
    ("WOOF, IN JAPANESE", "au au, em japonês", "guau, en japonés", "ouaf, en japonais", "aw aw, sa Hapon", "gâu gâu, tiếng Nhật", "日语里的汪汪", "일본어로 멍멍",
     "гав по-японски", "هاو باليابانية"),
    ("FAMILY, ALWAYS", "família, sempre", "familia, siempre", "la famille, toujours", "pamilya, palagi", "gia đình, mãi mãi", "家人，永远", "가족, 언제나",
     "семья — всегда", "العائلة دائمًا"),
    ("3,776 M · FIRST LIGHT", "3.776 m · primeira luz", "3.776 m · primera luz", "3 776 m · aube", "3,776 m · unang liwanag", "3.776 m · ánh bình minh",
     "3776米 · 第一缕晨光", "3,776m · 첫 햇살", "3776 м · первый свет", "3776 م · أول ضوء"),
])

# ---- the designs behind "See more" (the Japanese stays)
more(T, """
A THOUSAND CRANES FOR LUCK | MIL TSURUS PARA DAR SORTE | MIL GRULLAS PARA LA SUERTE | MILLE GRUES POUR LA CHANCE | ISANLIBONG CRANE PARA SA SUWERTE | NGÀN CON HẠC CẦU MAY | 千纸鹤带来好运 | 행운의 천 마리 학 | ТЫСЯЧА ЖУРАВЛИКОВ НА УДАЧУ | ألف كركي للحظ
LET'S EAT! | VAMOS COMER! | ¡A COMER! | À TABLE ! | KAINAN NA! | ĂN THÔI! | 开吃吧！ | 잘 먹겠습니다! | ПРИЯТНОГО АППЕТИТА! | هيا نأكل!
A NEW YEAR, LAYER BY LAYER | UM ANO NOVO, CAMADA POR CAMADA | UN AÑO NUEVO, CAPA POR CAPA | UNE NOUVELLE ANNÉE, ÉTAGE PAR ÉTAGE | BAGONG TAON, PATONG-PATONG | NĂM MỚI, TỪNG TẦNG TỪNG LỚP | 新年，一层又一层 | 새해, 한 층 한 층 | НОВЫЙ ГОД, СЛОЙ ЗА СЛОЕМ | عام جديد، طبقة تلو طبقة
SWIM UPSTREAM | NADE CONTRA A CORRENTE | NADA CONTRA LA CORRIENTE | NAGE À CONTRE-COURANT | LUMANGOY PASALUNGAT SA AGOS | BƠI NGƯỢC DÒNG | 逆流而上 | 물살을 거슬러 헤엄쳐 | ПЛЫВИ ПРОТИВ ТЕЧЕНИЯ | اسبح عكس التيار
YOU'VE GOT THIS | VOCÊ CONSEGUE | TÚ PUEDES | TU VAS Y ARRIVER | KAYA MO 'YAN | BẠN LÀM ĐƯỢC MÀ | 你能行 | 넌 할 수 있어 | У ТЕБЯ ВСЁ ПОЛУЧИТСЯ | أنت قادر على ذلك
SCRUB FIRST, THEN SOAK | PRIMEIRO ESFREGUE, DEPOIS RELAXE | PRIMERO TÁLLATE, LUEGO REMÓJATE | D'ABORD ON SE FROTTE, PUIS ON TREMPE | MAGKUSKOS MUNA, SAKA MAGBABAD | KỲ CỌ TRƯỚC, NGÂM MÌNH SAU | 先搓洗，再泡澡 | 먼저 씻고, 그다음 담그기 | СНАЧАЛА ПОМОЙСЯ, ПОТОМ В ВАННУ | افرك أولًا ثم انقع
BIRDS OF JAPAN · Nº 3 | AVES DO JAPÃO · Nº 3 | AVES DE JAPÓN · N.º 3 | OISEAUX DU JAPON · N° 3 | MGA IBON NG HAPON · BLG. 3 | CHIM NHẬT BẢN · SỐ 3 | 日本鸟类 · 第3号 | 일본의 새 · 제3호 | ПТИЦЫ ЯПОНИИ · № 3 | طيور اليابان · رقم 3
MIKAN SEASON | ÉPOCA DE MIKAN | TEMPORADA DE MIKAN | SAISON DES MIKANS | PANAHON NG MIKAN | MÙA QUÝT MIKAN | 橘子季节 | 귤 철 | СЕЗОН МАНДАРИНОВ | موسم اليوسفي
I'M HOME! | CHEGUEI! | ¡YA LLEGUÉ! | JE SUIS RENTRÉ ! | NARITO NA AKO! | CON VỀ RỒI! | 我回来了！ | 다녀왔습니다! | Я ДОМА! | وصلت إلى البيت!
HANAMI SEASON | ÉPOCA DE HANAMI | TEMPORADA DE HANAMI | SAISON DU HANAMI | PANAHON NG HANAMI | MÙA NGẮM HOA | 赏樱季 | 꽃놀이 철 | СЕЗОН ХАНАМИ | موسم الهانامي
PACKED WITH LOVE | FEITO COM AMOR | HECHO CON AMOR | PRÉPARÉ AVEC AMOUR | GINAWA NANG MAY PAGMAMAHAL | GÓI TRỌN YÊU THƯƠNG | 满满的爱 | 사랑을 가득 담아 | С ЛЮБОВЬЮ | محضّر بحب
ONE CUP, ONE MOMENT | UMA XÍCARA, UM MOMENTO | UNA TAZA, UN MOMENTO | UNE TASSE, UN INSTANT | ISANG TASA, ISANG SANDALI | MỘT CHÉN TRÀ, MỘT KHOẢNH KHẮC | 一杯茶，一瞬间 | 한 잔, 한 순간 | ОДНА ЧАШКА, ОДИН МИГ | كوب واحد، لحظة واحدة
FALL SEVEN TIMES, STAND UP EIGHT | CAIA SETE VEZES, LEVANTE-SE OITO | CAE SIETE VECES, LEVÁNTATE OCHO | TOMBE SEPT FOIS, RELÈVE-TOI HUIT | MADAPA NANG PITO, BUMANGON NANG WALO | NGÃ BẢY LẦN, ĐỨNG DẬY TÁM LẦN | 七次跌倒，八次站起 | 칠전팔기 | УПАДИ СЕМЬ РАЗ, ВСТАНЬ ВОСЕМЬ | اسقط سبع مرات وانهض ثماني
BEAUTIFULLY IMPERFECT | LINDAMENTE IMPERFEITO | BELLAMENTE IMPERFECTO | MAGNIFIQUEMENT IMPARFAIT | MAGANDANG HINDI PERPEKTO | ĐẸP TRONG SỰ KHÔNG HOÀN HẢO | 不完美之美 | 아름답게 불완전한 | ПРЕКРАСНО НЕСОВЕРШЕННЫЙ | ناقص بجمال
WELCOME IN | SEJA BEM-VINDO | BIENVENIDO | BIENVENUE | TULOY PO KAYO | XIN MỜI VÀO | 欢迎光临 | 어서 오세요 | ДОБРО ПОЖАЛОВАТЬ | أهلًا وسهلًا
TOO CUTE TO EAT | FOFO DEMAIS PARA COMER | DEMASIADO LINDO PARA COMERLO | TROP MIGNON POUR ÊTRE MANGÉ | SOBRANG CUTE PARA KAININ | DỄ THƯƠNG QUÁ KHÔNG NỠ ĂN | 可爱到舍不得吃 | 너무 귀여워서 못 먹겠어 | СЛИШКОМ МИЛО, ЧТОБЫ СЪЕСТЬ | ألطف من أن يُؤكل
THE SOUND OF SUMMER | O SOM DO VERÃO | EL SONIDO DEL VERANO | LE SON DE L'ÉTÉ | ANG TUNOG NG TAG-INIT | ÂM THANH MÙA HÈ | 夏天的声音 | 여름의 소리 | ЗВУК ЛЕТА | صوت الصيف
THANK YOU, TRULY | MUITO OBRIGADO, DE VERDADE | GRACIAS, DE VERDAD | MERCI, SINCÈREMENT | SALAMAT, TALAGA | CẢM ƠN, THẬT LÒNG | 真心感谢 | 진심으로 고마워요 | СПАСИБО, ПРАВДА | شكرًا من القلب
RIDE THE WAVE | SURFE A ONDA | SURFEA LA OLA | SURFE SUR LA VAGUE | SAKYAN ANG ALON | CƯỠI SÓNG | 乘风破浪 | 파도를 타 | ЛОВИ ВОЛНУ | اركب الموجة
SOFT, SWEET & SQUISHY | MACIO, DOCE E FOFINHO | SUAVE, DULCE Y BLANDITO | MOELLEUX, SUCRÉ ET TOUT MOU | MALAMBOT, MATAMIS AT MAKUNAT | MỀM, NGỌT & DẺO | 软软甜甜糯糯的 | 말랑하고 달콤하고 쫀득 | МЯГКИЙ, СЛАДКИЙ И ТЯГУЧИЙ | طري وحلو ولزج
A LITTLE SOMETHING FROM JAPAN | UMA LEMBRANCINHA DO JAPÃO | UN DETALLITO DE JAPÓN | UN PETIT QUELQUE CHOSE DU JAPON | MUNTING PASALUBONG MULA HAPON | CHÚT QUÀ TỪ NHẬT BẢN | 来自日本的小礼物 | 일본에서 온 작은 선물 | НЕБОЛЬШОЙ ПОДАРОК ИЗ ЯПОНИИ | هدية صغيرة من اليابان
""")
