"""Holidays & Dates."""
from design_i18n import make, more, rows

T = make([
    ("cheers", "saúde", "salud", "santé", "tagay", "cạn ly", "干杯", "건배", "за", "في صحتكم"),
    ("TO THE NEW YEAR", "ao ano novo", "por el año nuevo", "à la nouvelle année", "sa bagong taon", "mừng năm mới", "敬新的一年", "새해를 위하여",
     "новый год!", "بالعام الجديد"),
    ("xo, me", "bjs, eu", "besos, yo", "bisous, moi", "xo, ako", "thương, tớ", "爱你的我", "xo, 나", "целую, я", "مع حبي"),
    ("be my", "seja o meu", "sé mi", "sois mon", "maging", "làm", "做我的", "내", "будь моим", "كن"),
    ("VALENTINE", "amor", "amor", "valentin", "valentine ko", "người yêu tớ nhé", "情人", "발렌타인이 되어줘", "валентином", "حبيبي"),
    ("with love", "com amor", "con amor", "avec amour", "nang may pagmamahal", "với tình yêu", "满满的爱", "사랑을 담아", "с любовью", "مع الحب"),
    ("best", "melhor", "la mejor", "meilleure", "pinakamahusay na", "người mẹ", "最棒的", "최고의", "лучшая", "أفضل"),
    ("MOM EVER", "mãe do mundo", "mamá del mundo", "maman du monde", "nanay", "tuyệt nhất", "妈妈", "엄마", "мама на свете", "أم في العالم"),
    ("HAPPY MOTHER'S DAY", "feliz dia das mães", "feliz día de las madres", "bonne fête des mères", "maligayang araw ng mga ina",
     "chúc mừng ngày của mẹ", "母亲节快乐", "행복한 어머니의 날", "с днём матери", "عيد أم سعيد"),
    ("reel cool", "o melhor", "el mejor", "le meilleur", "pinakaastig na", "ông bố", "超酷的", "최고 멋진", "самый клёвый", "أروع"),
    ("DAD", "pai", "papá", "papa", "tatay", "tuyệt vời", "老爸", "아빠", "папа", "أب"),
    ("thank you", "obrigado", "gracias", "merci", "salamat", "cảm ơn", "谢谢", "감사합니다", "спасибо,", "شكرًا"),
    ("TEACHER", "professor", "profe", "prof", "guro", "thầy cô", "老师", "선생님", "учитель", "معلّمي"),
    ("just married", "recém-casados", "recién casados", "jeunes mariés", "bagong kasal", "mới cưới", "新婚", "결혼했어요", "молодожёны", "عروسان"),
    ("just", "recém", "recién", "jeunes", "bagong", "mới", "新", "우리", "только что", "تزوّجنا"),
    ("MARRIED", "casados", "casados", "mariés", "kasal", "cưới", "婚", "결혼했어요", "поженились", "للتو"),
])
D = {"happy-new-year": make([
    ("happy", "feliz", "feliz", "bonne", "manigong", "chúc mừng", "新年", "새해", "с", "سنة"),
    ("NEW YEAR", "ano novo", "año nuevo", "année", "bagong taon", "năm mới", "快乐", "복 많이 받으세요", "новым годом", "سعيدة"),
    ]),
    "happy-easter": make([
    ("HAPPY", "feliz", "felices", "joyeuses", "maligayang", "chúc mừng", "复活节", "해피", "светлой", "عيد فصح"),
    ("Easter", "Páscoa", "Pascuas", "Pâques", "Pasko ng Pagkabuhay", "Lễ Phục Sinh", "快乐", "부활절", "Пасхи", "سعيد"),
    ]),
    "happy-galentines": make([
    ("happy", "feliz", "feliz", "joyeuse", "maligayang", "chúc mừng", "姐妹", "행복한", "счастливого", "يوم"),
    ("GALENTINE'S", "dia das", "día de las", "fête des", "araw ng", "ngày của", "节", "갤런타인", "дня", "الصديقات"),
    ("DAY", "amigas", "amigas", "copines", "magkakaibigan", "hội chị em", "快乐", "데이", "подруг", "سعيد")])}
TITLE = {"happy-new-year": ["happy", "NEW YEAR"], "cheers": ["cheers", "TO THE NEW YEAR"], "be-my-valentine": ["be my", "VALENTINE"],
         "xoxo": ["with love"], "happy-galentines": ["happy", "GALENTINE'S", "DAY"], "happy-easter": ["HAPPY", "Easter"],
         "best-mom-ever": ["best", "MOM EVER"], "reel-cool-dad": ["reel cool", "DAD"], "thank-you-teacher": ["thank you", "TEACHER"],
         "just-married": ["just married"]}

D.update({
    "best-dad-ever": make(rows("""
best | melhor | el mejor | meilleur | pinakamahusay na | người bố | 最棒的 | 최고의 | лучший | أفضل
DAD EVER | pai do mundo | papá del mundo | papa du monde | tatay | tuyệt nhất | 老爸 | 아빠 | папа на свете | أب في العالم
HAPPY FATHER'S DAY | feliz dia dos pais | feliz día del padre | bonne fête des pères | maligayang araw ng mga ama | chúc mừng ngày của cha | 父亲节快乐 | 행복한 아버지의 날 | с днём отца | عيد أب سعيد
""")),
    "happy-4th": make(rows("""
happy | feliz | feliz | joyeux | maligayang | mừng | 快乐 | 해피 | с днём | سعيد
TH |  |  |  |  |  |  |  |  | 
OF JULY | de julho | de julio | juillet | ng hulyo | tháng 7 | 7月 | 7월 | июля | يوليو
""")),
    "happy-hanukkah": make(rows("""
happy | feliz | feliz | joyeux | maligayang | chúc mừng | 光明节 | 해피 | счастливой | حانوكا
HANUKKAH | chanucá | janucá | hanoucca | hanukkah | hanukkah | 快乐 | 하누카 | хануки | سعيد
""")),
    "happy-holidays": make(rows("""
happy | boas | felices | joyeuses | maligayang | chúc mừng | 节日 | 즐거운 | с | أعياد
HOLIDAYS | festas | fiestas | fêtes | pista | ngày lễ | 快乐 | 연휴 | праздниками | سعيدة
""")),
    "happy-birthday": make(rows("""
happy | feliz | feliz | joyeux | maligayang | chúc mừng | 生日 | 생일 | с днём | عيد ميلاد
BIRTHDAY | aniversário | cumpleaños | anniversaire | kaarawan | sinh nhật | 快乐 | 축하해 | рождения | سعيد
""")),
    "happy-anniversary": make(rows("""
happy | feliz | feliz | joyeux | maligayang | chúc mừng | 周年 | 기념일 | с | ذكرى
ANNIVERSARY | bodas | aniversario | anniversaire | anibersaryo | ngày kỷ niệm | 快乐 | 축하해 | годовщиной | سعيدة
""")),
})

# ---- the designs behind "See more"
more(T, """
for you | para você | para ti | pour toi | para sa iyo | tặng bạn | 送给你 | 너에게 | для тебя | لك
sweet on you | caidinho por você | loco por ti | fou de toi | patay na patay sa iyo | phải lòng bạn | 迷上你 | 너한테 반했어 | без ума от тебя | مغرم بك
BE MINE | seja meu | sé mío | sois à moi | akin ka na | làm người yêu nhé | 做我的人 | 내 거 해 | будь моим | كن لي
HAPPY ST. PATRICK'S DAY | feliz dia de são patrício | feliz día de san patricio | joyeuse saint-patrick | maligayang araw ni san patricio | chúc mừng ngày thánh patrick | 圣帕特里克节快乐 | 행복한 성 패트릭의 날 | с днём святого патрика | عيد القديس باتريك سعيد
LUCKY | sortudo | suerte | chanceux | suwerte | may mắn | 幸运 | 럭키 | на удачу | محظوظ
pot of | pote de | olla de | chaudron d' | palayok ng | hũ | 一罐 | 황금 | горшок | جرة
GOLD | ouro | oro | or | ginto | vàng | 金子 | 항아리 | золота | ذهب
hoppy | feliz | felices | joyeuses | maligayang | chúc mừng | 复活节 | 해피 | светлой | عيد فصح
EASTER | páscoa | pascuas | pâques | pasko ng pagkabuhay | lễ phục sinh | 快乐 | 부활절 | пасхи | سعيد
earth day | dia da terra | día de la tierra | jour de la terre | araw ng mundo | ngày trái đất | 地球日 | 지구의 날 | день земли | يوم الأرض
EVERY DAY | todo dia | todos los días | tous les jours | araw-araw | mỗi ngày | 每一天 | 매일매일 | каждый день | كل يوم
xo | bjs | besos | bisous | xo | thương | 爱你 | xo | целую | قبلات
mom, | mãe, | mamá, | maman, | nanay, | mẹ ơi, | 妈妈， | 엄마, | мама, | أمي،
YOU'RE THE BEST | você é a melhor | eres la mejor | tu es la meilleure | ikaw ang pinakamagaling | mẹ là nhất | 你最棒 | 최고야 | ты лучшая | أنتِ الأفضل
congrats | parabéns, | felicidades, | bravo, | congrats, | chúc mừng | 恭喜 | 졸업 | поздравляем | مبروك
GRAD! | formando! | ¡graduado! | diplômé ! | grad! | tốt nghiệp! | 毕业！ | 축하해! | выпускника! | التخرج!
the | o | la | le | ang | tấm | 这份 | 이 졸업은 | эта | هذه
TASSEL | canudo | borla | diplôme | tassel | bằng | 荣耀 | 술 장식 | кисточка | الشرابة
was worth the | valeu todo o | valió todo el | valait bien tout cet | ay sulit sa lahat ng | xứng đáng mọi | 值得所有 | 모든 | стоила всех | تستحق كل
HASSLE | esforço | esfuerzo | effort | hirap | cố gắng | 辛苦 | 고생의 보람 | усилий | التعب
red, white | vermelho, branco | rojo, blanco | rouge, blanc | pula, puti | đỏ, trắng | 红、白 | 빨강, 하양 | красный, белый | أحمر، أبيض
& BLUE | & azul | & azul | & bleu | & asul | & xanh | & 蓝 | & 파랑 | & синий | وأزرق
so long, | adeus, | adiós, | au revoir, | paalam, | tạm biệt | 再见， | 안녕, | прощай, | وداعًا
SUMMER | verão | verano | l'été | tag-init | mùa hè | 夏天 | 여름아 | лето | أيها الصيف
back to | de volta à | regreso a | c'est la | balik | trở lại | 返校 | 개학 | снова в | العودة
SCHOOL | escola | clases | rentrée | eskwela | trường | 季 | 했어요 | школу | إلى المدرسة
thankful | grato | agradecido | reconnaissant | nagpapasalamat | biết ơn | 感恩 | 감사해요 | благодарны | شاكرون
GIVE THANKS | dê graças | da gracias | rendons grâce | magpasalamat | tạ ơn | 心存感激 | 감사하는 마음 | благодарим | اشكروا
grateful | grato | agradecido | reconnaissant | nagpapasalamat | biết ơn | 感恩 | 감사하고 | благодарный | ممتن
& FULL OF PIE | & cheio de torta | & lleno de pastel | & plein de tarte | & busog sa pie | & no bánh | & 吃饱了派 | & 파이로 배불러 | & сытый пирогом | ومليء بالفطيرة
welcome | bem-vindo, | bienvenido, | bienvenue, | maligayang pagdating, | chào mừng | 欢迎 | 환영해 | добро пожаловать, | أهلًا
BABY | bebê | bebé | bébé | baby | em bé | 宝宝 | 아가야 | малыш | بالمولود
new home | casa nova | nuevo hogar | nouvelle maison | bagong tahanan | nhà mới | 新家 | 새 집 | новый дом | بيت جديد
HERE'S TO NEW BEGINNINGS | um brinde aos novos começos | por los nuevos comienzos | à de nouveaux départs | para sa mga bagong simula | mừng khởi đầu mới | 敬新的开始 | 새로운 시작을 위해 | за новое начало | نخب البدايات الجديدة
""")
TITLE.update({"sweet-on-you": ["sweet on you"], "lucky": ["LUCKY"], "pot-of-gold": ["pot of", "GOLD"], "hoppy-easter": ["hoppy", "EASTER"],
              "earth-day-every-day": ["earth day", "EVERY DAY"], "congrats-grad": ["congrats", "GRAD!"], "best-dad-ever": ["best", "DAD EVER"],
              "red-white-and-blue": ["red, white", "& BLUE"], "so-long-summer": ["so long,", "SUMMER"], "back-to-school": ["back to", "SCHOOL"],
              "thankful": ["thankful"], "grateful": ["grateful"], "happy-hanukkah": ["happy", "HANUKKAH"], "happy-holidays": ["happy", "HOLIDAYS"],
              "happy-birthday": ["happy", "BIRTHDAY"], "happy-anniversary": ["happy", "ANNIVERSARY"], "welcome-baby": ["welcome", "BABY"],
              "new-home": ["new home"]})


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
mom-youre-the-best | Mãe, você é a melhor | Mamá, eres la mejor | Maman, tu es la meilleure | Nanay, ikaw ang pinakamagaling | Mẹ ơi, mẹ là tuyệt nhất | 妈妈，你最棒 | 엄마, 최고야 | Мама, ты лучшая | أمي، أنتِ الأفضل
worth-the-hassle | O canudo valeu todo o esforço | La borla valió todo el esfuerzo | Le diplôme valait bien tous ces efforts | Sulit ang lahat ng hirap | Tấm bằng xứng đáng mọi vất vả | 毕业流苏值得所有辛苦 | 고생한 보람이 있었어 | Кисточка стоила всех хлопот | الشرّابة تستحق كل هذا العناء
happy-4th | Feliz 4 de julho | Feliz 4 de julio | Joyeux 4 juillet | Maligayang ika-4 ng Hulyo | Chúc mừng ngày 4 tháng 7 | 七月四日快乐 | 즐거운 7월 4일 | Счастливого 4 июля | 4 يوليو سعيد
""")
