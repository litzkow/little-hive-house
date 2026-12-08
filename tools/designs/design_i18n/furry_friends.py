"""Furry Friends."""
from design_i18n import make, more

T = make([
    ("DOG MOM", "mãe de cachorro", "mamá perruna", "maman de chien", "nanay ng aso", "mẹ của cún", "狗妈妈", "댕댕이 엄마", "собачья мама", "أم الكلب"),
    ("EST. WITH LOVE", "com amor desde sempre", "con amor desde siempre", "avec amour depuis toujours", "may pagmamahal", "từ tình yêu", "用爱守护",
     "사랑으로", "с любовью", "بكل حب"),
    ("CAT MOM", "mãe de gato", "mamá gatuna", "maman de chat", "nanay ng pusa", "mẹ của mèo", "猫妈妈", "냥이 엄마", "кошачья мама", "أم القطة"),
    ("crazy", "louca dos", "loca de los", "folle des", "baliw sa", "cuồng", "疯狂", "고양이", "безумная", "مجنونة"),
    ("CAT LADY", "gatos", "gatos", "chats", "pusa", "mèo", "猫奴", "덕후", "кошатница", "بالقطط"),
    ("who rescued", "quem resgatou", "¿quién rescató", "qui a sauvé", "sino ang sumagip", "ai cứu", "是谁拯救了", "누가 누구를", "кто кого", "مَن أنقذ"),
    ("WHO?", "quem?", "a quién?", "qui ?", "kanino?", "ai?", "谁？", "구한 걸까?", "спас?", "مَن؟"),
    ("ADOPT", "adote", "adopta", "adoptez", "ampunin", "nhận nuôi", "领养", "입양하세요", "приюти", "تبنَّ"),
    ("don't shop", "não compre", "no compres", "n'achetez pas", "huwag bumili", "đừng mua", "不要购买", "사지 말고", "не покупай", "لا تشترِ"),
    ("home is where", "o lar é onde", "el hogar es donde", "la maison, c'est", "ang tahanan ay", "nhà là nơi", "有狗的地方", "강아지가 있는 곳이", "дом там,", "البيت حيث"),
    ("THE DOG IS", "está o cão", "está el perro", "là où est le chien", "kung nasaan ang aso", "có cún", "就是家", "집이야", "где собака", "يكون الكلب"),
    ("if i fits,", "se eu caibo,", "si quepo,", "si je rentre,", "kung kasya ako,", "vừa chỗ là", "只要装得下", "들어가면", "если влезаю,", "إن وسعني"),
    ("I SITS", "eu sento", "me siento", "je m'assois", "uupo ako", "ngồi liền", "我就坐", "앉는다", "то сижу", "جلستُ"),
    ("life is", "a vida é", "la vida es", "la vie est", "ang buhay ay", "đời", "狗生", "견생", "жизнь", "الحياة"),
    ("RUFF", "dura", "dura", "dure", "mahirap", "khổ quá", "好难", "힘들다", "собачья", "صعبة"),
    ("sigh...", "ai, ai...", "ay...", "soupir...", "hay...", "haizz...", "唉……", "휴...", "эх...", "آه..."),
    ("PROFESSIONAL", "profissional", "profesional", "professionnel", "propesyonal na", "chuyên gia", "专业", "프로", "профессиональный", "محترف"),
    ("bird watcher", "observador de pássaros", "observador de aves", "observateur d'oiseaux", "tagamasid ng ibon", "ngắm chim", "观鸟员", "새 구경꾼",
     "наблюдатель за птицами", "مراقبة الطيور"),
])
TITLE = {"dog-mom-classic": ["DOG MOM"], "cat-mom-classic": ["CAT MOM"], "crazy-cat-lady-classic": ["crazy", "CAT LADY"],
         "who-rescued-who-classic": ["who rescued", "WHO?"], "adopt-dont-shop-classic": ["ADOPT", "don't shop"],
         "home-is-where-the-dog-is": ["home is where", "THE DOG IS"], "if-i-fits-i-sits": ["if i fits,", "I SITS"],
         "life-is-ruff": ["life is", "RUFF"], "bird-watcher": ["PROFESSIONAL", "bird watcher"]}

# ---- the designs behind "See more"
more(T, """
TREATS | petiscos | premios | friandises | treats | đồ thưởng | 零食 | 간식 | вкусняшки | مكافآت
treat | se mime | consiéntete | fais-toi | ituring mo | tự thưởng | 犒劳 | 너 자신에게 | побалуй | دلّل
YO SELF | você mesmo | a ti mismo | plaisir | ang sarili mo | cho mình | 自己 | 간식을 | себя | نفسك
CAT DAD | pai de gato | papá gatuno | papa de chat | tatay ng pusa | bố của mèo | 猫爸爸 | 냥이 아빠 | кошачий папа | أبو القطة
WORLD'S BEST | o melhor do mundo | el mejor del mundo | le meilleur du monde | pinakamagaling sa mundo | tuyệt nhất thế giới | 世界最棒 | 세계 최고 | лучший в мире | الأفضل في العالم
ARE YOU | você tá | ¿lo dices | tu es | seryoso | thật | 你是 | 진심이야 | ты | هل أنت
fur real? | falando sério? | en serio? | sérieux ? | ka ba? | không đó? | 认真的？ | 진짜로? | серьёзно? | جاد؟
the cat's | o máximo | lo máximo | le top | ang pinakamagaling | đỉnh của | 最棒的 | 고양이의 | кошачья | قمة
PAJAMAS | dos gatos | de los gatos | des chats | na pusa | chóp | 猫咪 | 잠옷 | пижама | الروعة
1st | 1º | 1.º | 1er | una | hạng 1 | 第一 | 1등 | 1-е | الأول
good | bom | buen | bon | mabait na | cún | 好 | 착한 | хороший | ولد
BOY | garoto | chico | toutou | aso | ngoan | 狗狗 | 강아지 | мальчик | مطيع
fluent in | fluente em | hablo | je parle | marunong ng | thông thạo | 精通 | 유창한 | говорю | أتقن
HUSKY | husky | husky | husky | husky | tiếng husky | 哈士奇语 | 허스키어 | по-хаски | لغة الهاسكي
awoo! | auuu! | ¡auuu! | aouuu ! | awoo! | ú ù! | 嗷呜！ | 아우~! | ауу! | عووو!
nap | rainha da | reina de la | reine de | reyna ng | nữ hoàng | 午睡 | 낮잠 | королева | ملكة
QUEEN | soneca | siesta | la sieste | idlip | ngủ trưa | 女王 | 여왕 | сна | القيلولة
paws & | pause & | pausa y | pause & | pahinga at | dừng lại & | 停下来 | 잠시 멈추고 | лапки | توقّف
RELAX | relaxe | relájate | détends-toi | magpahinga | thư giãn | 放轻松 | 쉬어요 | и отдых | واسترخِ
best friends | melhores amigos | mejores amigos | meilleurs amis | matalik na magkaibigan | bạn thân | 最好的朋友 | 단짝 친구 | лучшие друзья | أفضل أصدقاء
FUR-EVER | para sempre | para siempre | pour toujours | magpakailanman | mãi mãi | 永远 | 영원히 | навсегда | إلى الأبد
DOG DAD | pai de cachorro | papá perruno | papa de chien | tatay ng aso | bố của cún | 狗爸爸 | 댕댕이 아빠 | собачий папа | أبو الكلب
WALKS · TREATS · BELLY RUBS | passeios · petiscos · carinho na barriga | paseos · premios · rascar la panza | promenades · friandises · gratouilles | lakad · treats · himas sa tiyan | dạo bộ · đồ thưởng · gãi bụng | 散步 · 零食 · 揉肚子 | 산책 · 간식 · 배 쓰다듬기 | прогулки · вкусняшки · почесушки | تمشية · مكافآت · تدليك البطن
orange cat | energia de | energía de | énergie de | enerhiya ng | năng lượng | 橘猫 | 주황 고양이 | энергия | طاقة
ENERGY | gato laranja | gato naranja | chat roux | orange na pusa | mèo cam | 能量 | 에너지 | рыжего кота | القط البرتقالي
good luck | amuleto da | amuleto de la | porte- | anting-anting ng | bùa | 幸运 | 행운의 | талисман | تميمة
CHARM | sorte | suerte | bonheur | suwerte | may mắn | 符 | 부적 | удачи | الحظ
windows down | janelas abertas | ventanas abajo | vitres baissées | bukas ang bintana | hạ cửa kính | 车窗摇下 | 창문 내리고 | окна вниз | النوافذ مفتوحة
EARS UP | orelhas ao vento | orejas al viento | oreilles au vent | tenga sa hangin | tai đón gió | 耳朵飞扬 | 귀는 바람에 | уши по ветру | الآذان للأعلى
Dachshund | Dachshund | Dachshund | Teckel | Dachshund | Chó lạp xưởng | 腊肠犬 | 닥스훈트 | Такса | داشهند
LONG STORY SHORT | resumindo a longa história | en pocas palabras | pour faire court | sa madaling salita | nói ngắn gọn | 长话短说 | 짧게 말하자면 | короче говоря | باختصار
spoiled | mimado | consentido | gâté | spoiled | được cưng | 被宠坏 | 완전 | избалованный | مدلل
ROTTEN | demais | del todo | pourri | na spoiled | chiều hư | 了 | 응석받이 | донельзя | جدًا
just kitten | só de | solo estoy | je fais | nagbibiro | chỉ đùa | 开个 | 그냥 | просто | أمزح
around | brincadeira | jugando | le chat | lang | thôi mà | 玩笑 | 장난이야 | играю | فقط
small | pequeno | pequeño | petit | maliit | nhỏ | 小 | 작지만 | маленький, | صغير
BUT MIGHTY | mas poderoso | pero poderoso | mais costaud | pero malakas | nhưng có võ | 但强大 | 강하다 | но грозный | لكنه قوي
bark less | late menos | ladra menos | aboie moins | bawasan ang tahol | sủa ít | 少叫 | 덜 짖고 | меньше лай | انبح أقل
WAG MORE | abane mais | mueve más la cola | remue plus | dagdagan ang kawag | vẫy đuôi nhiều | 多摇尾巴 | 꼬리는 더 흔들자 | больше виляй | هزّ ذيلك أكثر
WIPE YOUR | limpe as | límpiate las | essuie tes | punasan ang | lau | 请擦干净 | 발을 | вытри | امسح
PAWS | patas | patas | pattes | paa | chân nhé | 爪子 | 닦아 주세요 | лапы | كفوفك
THANK YOU KINDLY | muito obrigado | muchas gracias | merci bien | maraming salamat | cảm ơn nhiều | 非常感谢 | 고맙습니다 | большое спасибо | شكرًا جزيلًا
LOYAL TO THE BONE | leal até o osso | leal hasta el hueso | fidèle jusqu'à l'os | tapat hanggang buto | trung thành tuyệt đối | 忠心耿耿 | 뼛속까지 충성 | верный до косточки | وفيّ حتى العظم
LABRADOR | labrador | labrador | labrador | labrador | labrador | 拉布拉多 | 래브라도 | лабрадор | لابرادور
Tabby | Gato malhado | Gato atigrado | Chat tigré | Tabby | Mèo mướp | 虎斑猫 | 태비 고양이 | Полосатик | القط المخطط
M IS FOR MEOW | m de miau | m de miau | m comme miaou | m para sa meow | m là meo | m代表喵 | m은 야옹의 m | м — значит мяу | م تعني مياو
""")
TITLE.update({"cat-dad": ["CAT DAD"], "dog-dad": ["DOG DAD"], "labrador": ["LABRADOR"], "tabby-cat": ["Tabby"], "dachshund": ["Dachshund"],
              "nap-queen": ["nap", "QUEEN"], "best-friends-fur-ever": ["best friends", "FUR-EVER"], "bark-less-wag-more": ["bark less", "WAG MORE"],
              "good-boy": ["good", "BOY"], "small-but-mighty": ["small", "BUT MIGHTY"]})


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
fur-real | Você tá falando sério? | ¿Lo dices en serio? | Sérieusement ? | Seryoso ka ba? | Thật không đó? | 你是认真的吗？ | 진심이야? | Ты серьёзно? | هل أنت جاد؟
fluent-in-husky | Fluente em husky | Hablo husky | Je parle husky couramment | Bihasa sa husky | Thạo tiếng husky | 精通哈士奇语 | 허스키어 능통 | Свободно говорю на хаски | أتحدث لغة الهاسكي بطلاقة
adopt-dont-shop | Adote, não compre | Adopta, no compres | Adoptez, n'achetez pas | Mag-ampon, huwag bumili | Nhận nuôi, đừng mua | 领养代替购买 | 사지 말고 입양하세요 | Не покупай — возьми из приюта | تبنَّ ولا تشترِ
good-luck-charm | Amuleto da sorte | Amuleto de la suerte | Porte-bonheur | Pampaswerte | Bùa may mắn | 幸运符 | 행운의 부적 | Талисман на удачу | تميمة الحظ
dachshund | Resumindo a longa história | En pocas palabras | Pour faire court | Sa madaling salita | Nói ngắn gọn | 长话短说 | 간단히 말해서 | Короче говоря | باختصار
wipe-your-paws | Limpe as patas | Límpiate las patas | Essuie tes pattes | Punasan ang paa | Lau chân nhé | 请擦擦爪子 | 발 닦고 들어와요 | Вытри лапы | امسح كفوفك
""")
