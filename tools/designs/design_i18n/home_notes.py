"""Home Notes."""
from design_i18n import make, more

T = make([
    ("THERE'S NO PLACE", "não há lugar", "no hay lugar", "rien ne vaut", "walang lugar", "không đâu bằng", "金窝银窝", "세상 어디에도", "нет места", "لا مكان"),
    ("like home", "como o nosso lar", "como el hogar", "la maison", "na tulad ng tahanan", "nhà mình", "不如自己的家", "집만 한 곳은 없어", "лучше дома", "مثل البيت"),
    ("our", "nosso", "nuestro", "notre", "ang aming", "nơi", "我们的", "우리의", "наше", "مكاننا"),
    ("happy place", "lugar feliz", "lugar feliz", "coin de bonheur", "masayang lugar", "hạnh phúc của ta", "快乐天地", "행복한 곳", "счастливое место", "السعيد"),
    ("welcome", "bem-vindo", "bienvenidos", "bienvenue", "maligayang pagdating", "chào mừng", "欢迎", "어서 와요", "добро пожаловать", "أهلًا بك"),
    ("HOME", "ao lar", "a casa", "à la maison", "sa tahanan", "về nhà", "回家", "우리 집에", "домой", "في البيت"),
    ("YOU ARE MY", "você é o meu", "eres mi", "tu es mon", "ikaw ang aking", "bạn là", "你是我的", "넌 나의", "ты моё", "أنتِ"),
    ("sunshine", "raio de sol", "rayito de sol", "rayon de soleil", "sikat ng araw", "ánh nắng của tôi", "阳光", "햇살", "солнышко", "شمسي"),
    ("love", "o amor", "el amor", "l'amour", "ang pag-ibig", "tình yêu", "爱", "사랑이", "любовь", "الحب"),
    ("LIVES HERE", "mora aqui", "vive aquí", "vit ici", "nakatira dito", "ở đây", "住在这里", "사는 곳", "живёт здесь", "يسكن هنا"),
    ("MAKE YOURSELF", "sinta-se", "estás en", "faites comme", "parang nasa", "cứ tự nhiên", "就当", "내 집처럼", "чувствуйте себя", "البيت"),
    ("at home", "em casa", "tu casa", "chez vous", "sariling bahay", "như ở nhà", "自己家", "편하게", "как дома", "بيتك"),
    ("HOME IS WHERE", "o lar é onde", "el hogar es donde", "la maison est là", "ang tahanan ay", "nhà là nơi", "心在哪里", "마음이 있는 곳이",
     "дом там,", "البيت حيث"),
    ("the heart is", "está o coração", "está el corazón", "où est le cœur", "kung nasaan ang puso", "trái tim thuộc về", "家就在哪里", "바로 집", "где сердце", "يكون القلب"),
    ("ALL BECAUSE", "tudo porque", "todo porque", "tout ça parce que", "lahat dahil", "tất cả vì", "一切都因为", "모든 게", "всё потому, что", "كل هذا لأن"),
    ("two people", "duas pessoas", "dos personas", "deux personnes", "dalawang tao", "hai người", "两个人", "두 사람이", "двое", "شخصين"),
    ("fell in love", "se apaixonaram", "se enamoraron", "sont tombées amoureuses", "ay nagmahalan", "đã yêu nhau", "相爱了", "사랑에 빠져서",
     "полюбили друг друга", "وقعا في الحب"),
    ("family", "família", "la familia", "la famille", "ang pamilya", "gia đình", "家人", "가족이", "семья", "العائلة"),
    ("IS EVERYTHING", "é tudo", "lo es todo", "c'est tout", "ang lahat", "là tất cả", "就是一切", "전부야", "это всё", "هي كل شيء"),
])
TITLE = {"theres-no-place-like-home": ["THERE'S NO PLACE", "like home"], "our-happy-place": ["our", "happy place"], "welcome-home": ["welcome", "HOME"],
         "you-are-my-sunshine": ["YOU ARE MY", "sunshine"], "love-lives-here": ["love", "LIVES HERE"], "make-yourself-at-home": ["MAKE YOURSELF", "at home"],
         "home-is-where-the-heart-is": ["HOME IS WHERE", "the heart is"], "all-because-two-people-fell-in-love": ["ALL BECAUSE", "two people", "fell in love"],
         "family-is-everything": ["family", "IS EVERYTHING"]}

# ---- the designs behind "See more"
more(T, """
cookies | biscoitos | galletas | biscuits | cookies | bánh quy | 饼干 | 쿠키 | печенье | كعك
Grandma's | a cozinha | la cocina | la cuisine | ang kusina | căn bếp | 奶奶的 | 할머니의 | бабушкина | مطبخ
MADE WITH LOVE | feito com amor | hecho con amor | fait avec amour | gawa nang may pagmamahal | nấu bằng tình yêu | 用爱烹饪 | 사랑으로 만든 | с любовью | مصنوع بحب
the best things in life | as melhores coisas da vida | lo mejor de la vida | les plus belles choses de la vie | ang pinakamagagandang bagay sa buhay | điều tuyệt nhất trong đời | 生命中最美好的 | 인생에서 가장 좋은 건 | лучшее в жизни — | أجمل ما في الحياة
ARE THE | são as | son las | ce sont les | ay ang mga | là những | 是我们 | 우리가 | это | هم
PEOPLE | pessoas | personas | gens | tao | người | 所爱的 | 사랑하는 | люди, | الناس
we love | que amamos | que amamos | qu'on aime | na mahal natin | ta thương | 人 | 사람들 | которых мы любим | الذين نحبهم
mom | mãe | mamá | maman | si nanay | mẹ | 妈妈 | 엄마가 | мама | الأم
KNOWS BEST | sabe tudo | sabe más | a toujours raison | ang laging tama | biết rõ nhất | 最懂 | 제일 잘 알아 | знает лучше | أدرى
YOU ARE | você é | eres | tu es | ikaw ay | bạn được | 你被 | 넌 | тебя | أنت
loved | amado | amado | aimé | minamahal | yêu thương | 爱着 | 사랑받고 있어 | любят | محبوب
friends | amigos | amigos | amis | mga kaibigan | bạn bè | 朋友 | 친구는 | друзья | الأصدقاء
ALWAYS | sempre | siempre | toujours | palagi | luôn luôn | 永远 | 언제나 | всегда | دائمًا
Grandpa's | a oficina | el taller | l'atelier | ang talyer | xưởng | 爷爷的 | 할아버지의 | дедушкина | ورشة
WORKSHOP | do vovô | del abuelo | de papi | ni lolo | của ông | 工作坊 | 작업실 | мастерская | الجد
IF GRANDPA CAN'T FIX IT, NO ONE CAN | se o vovô não conserta, ninguém conserta | si el abuelo no lo arregla, nadie puede | si papi ne peut pas le réparer, personne ne peut | kung hindi kaya ni lolo, walang makakaya | ông không sửa được thì không ai sửa được | 爷爷修不好，就没人修得好 | 할아버지가 못 고치면 아무도 못 고쳐 | если дед не починит, никто не починит | إذا لم يصلحه الجد فلن يصلحه أحد
ONE DAY | um dia | un día | un jour | isang araw | từng ngày | 一天 | 하루 | один день | يومًا
at a time | de cada vez | a la vez | à la fois | sa bawat pagkakataon | một | 一天地过 | 하루씩 | за раз | بيوم
breathe | respire | respira | respire | huminga | hít thở | 呼吸 | 숨 쉬어 | дыши | تنفّس
INHALE · EXHALE | inspire · expire | inhala · exhala | inspire · expire | langhap · buga | hít vào · thở ra | 吸气 · 呼气 | 들이쉬고 · 내쉬고 | вдох · выдох | شهيق · زفير
be still | aquiete-se | calma | sois calme | manahimik ka | hãy bình tâm | 静下来 | 고요히 | успокойся | اهدأ
thank you | obrigado | gracias | merci | salamat | cảm ơn | 谢谢你 | 고마워 | спасибо | شكرًا
FOR BEING YOU | por ser você | por ser tú | d'être toi | sa pagiging ikaw | vì đã là chính bạn | 做你自己 | 너라서 | что ты есть | لأنك أنت
IS FREE | é de graça | es gratis | c'est gratuit | ay libre | miễn phí | 是免费的 | 공짜예요 | бесплатна | مجاني
take one | pegue um | toma uno | prends-en un | kumuha ng isa | lấy một cái | 拿一个 | 하나 가져가요 | возьми | خذ واحدًا
kindness | gentileza | amabilidad | gentillesse | kabaitan | lòng tốt | 善意 | 친절은 | доброта | اللطف
OUR LITTLE | nosso | nuestro | notre petit | aming munting | tổ ấm | 我们的 | 우리의 작은 | наше | عشّنا
nest | ninho | nidito | nid | pugad | nhỏ của mình | 小窝 | 둥지 | гнёздышко | الصغير
life is better | a vida é melhor | la vida es mejor | la vie est plus belle | mas masaya ang buhay | cuộc sống tuyệt hơn | 生活更美好 | 인생은 더 좋아 | жизнь лучше | الحياة أجمل
on the porch | na varanda | en el porche | sur la véranda | sa beranda | bên hiên nhà | 在门廊上 | 현관 앞에서 | на крыльце | في الشرفة
THE LAUNDRY | a roupa | la ropa | le linge | ang labada | đồ giặt | 衣服 | 빨래는 | стирка | الغسيل
can wait | pode esperar | puede esperar | peut attendre | makapaghihintay | để sau | 可以等等 | 나중에 | подождёт | يمكنه الانتظار
DAD JOKES | piadas de pai | chistes de papá | blagues de papa | biro ni tatay | chuyện cười của bố | 老爸冷笑话 | 아재 개그 | папины шутки | نكات بابا
loading | carregando | cargando | en cours | naglo-load | đang tải | 加载中 | 로딩 중 | загружаются | جارٍ التحميل
love you | te amo | te quiero | je t'aime | mahal kita | yêu bạn | 爱你 | 사랑해 | люблю тебя | أحبك
MORE | mais | más | plus | nang higit | nhiều hơn | 更多 | 더 많이 | сильнее | أكثر
our favorite people | nossas pessoas favoritas | nuestras personas favoritas | nos personnes préférées | ang mga paborito naming tao | những người ta thương nhất | 我们最爱的人 | 우리가 가장 좋아하는 사람들 | наши любимые люди | أحب الناس إلينا
hello | olá | hola | bonjour | hello | xin chào | 你好 | 안녕 | привет | مرحبًا
blessed | abençoado | bendecido | béni | pinagpala | được ban phước | 蒙福 | 축복받은 | благословенны | مباركون
choose | escolha a | elige la | choisis la | piliin ang | hãy chọn | 选择 | 기쁨을 | выбирай | اختر
JOY | alegria | alegría | joie | saya | niềm vui | 快乐 | 선택해 | радость | الفرح
you've | você | tú | tu | kaya | bạn | 你 | 넌 | ты | أنت
GOT THIS | consegue | puedes | gères | mo yan | làm được | 能行 | 할 수 있어 | справишься | تستطيع
""")
D = {"hello-sunshine": make([("sunshine", "raio de sol", "rayito de sol", "rayon de soleil", "sikat ng araw", "ánh nắng", "阳光", "햇살", "солнышко", "يا شمس")])}
TITLE.update({"grandmas-kitchen": ["Grandma's", "KITCHEN"], "mom-knows-best": ["mom", "KNOWS BEST"], "you-are-loved": ["YOU ARE", "loved"],
              "grandpas-workshop": ["Grandpa's", "WORKSHOP"], "one-day-at-a-time": ["ONE DAY", "at a time"], "breathe": ["breathe"], "be-still": ["be still"],
              "thank-you-for-being-you": ["thank you", "FOR BEING YOU"], "love-you-more": ["love you", "MORE"], "blessed": ["blessed"],
              "choose-joy": ["choose", "JOY"], "youve-got-this": ["you've", "GOT THIS"], "life-is-better-on-the-porch": ["life is better", "on the porch"]})
more(T, """
KITCHEN | da vovó | de la abuela | de mamie | ni lola | của bà | 厨房 | 부엌 | кухня | الجدة
""")


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
the-best-things-in-life-are-the-people-we-love | O melhor da vida são as pessoas que amamos | Lo mejor de la vida son las personas que amamos | Les plus belles choses de la vie sont les gens qu'on aime | Ang pinakamagagandang bagay sa buhay ay ang mga taong mahal natin | Điều tuyệt vời nhất trong đời là những người ta yêu thương | 生命中最美好的是我们爱的人 | 인생에서 가장 좋은 것은 우리가 사랑하는 사람들 | Самое лучшее в жизни — люди, которых мы любим | أجمل ما في الحياة هم من نحبهم
friends-welcome-family-always | Amigos são bem-vindos, família sempre | Amigos bienvenidos, la familia siempre | Amis bienvenus, famille toujours | Malugod ang kaibigan, pamilya palagi | Bạn bè luôn được chào đón, gia đình mãi mãi | 欢迎朋友，家人永远 | 친구는 환영, 가족은 언제나 | Друзьям рады, семье — всегда | الأصدقاء مرحب بهم والعائلة دائمًا
our-little-nest | Nosso ninho | Nuestro nidito | Notre petit nid | Ang aming munting pugad | Tổ ấm nhỏ của chúng mình | 我们的小窝 | 우리의 작은 둥지 | Наше гнёздышко | عشّنا الصغير
the-laundry-can-wait | A roupa pode esperar | La ropa puede esperar | Le linge peut attendre | Makapaghihintay ang labada | Đồ giặt có thể đợi | 衣服可以晚点洗 | 빨래는 나중에 | Стирка подождёт | الغسيل يمكنه الانتظار
""")
