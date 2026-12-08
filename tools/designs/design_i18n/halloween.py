"""Halloween."""
from design_i18n import make, more, rows

T = make([
    ("WITCH", "bruxa", "bruja", "sorcière", "mangkukulam", "phù thủy", "女巫", "마녀", "ведьма,", "ساحرة"),
    ("please", "faz favor", "por favor", "s'il te plaît", "pakiusap", "làm ơn", "拜托", "제발", "умоляю", "من فضلك"),
    ("STAY", "seja", "sigue", "reste", "manatiling", "cứ", "保持", "계속", "оставайся", "ابقَ"),
    ("spooky", "assombroso", "espeluznante", "effrayant", "nakakatakot", "rùng rợn nhé", "诡异", "으스스하게", "жутким", "مخيفًا"),
    ("whooo's", "quem", "¿quién", "qui", "sinong", "ai", "谁", "누구", "кто", "مَن"),
    ("THERE?", "tá aí?", "anda ahí?", "est là ?", "nandiyan?", "đó?", "在那儿？", "있어요?", "там?", "هناك؟"),
    ("too cute", "fofo demais", "muy tierno", "trop mignon", "sobrang cute", "dễ thương quá", "太可爱了", "너무 귀여워서", "слишком милый,", "لطيف جدًا"),
    ("TO SPOOK", "pra assustar", "para asustar", "pour faire peur", "para manakot", "sao dọa ai", "吓不到人", "무섭지 않아", "чтобы пугать", "ليُخيف"),
    ("WRAP IT UP", "embrulha aí", "envuélvelo", "emballez-le", "ibalot mo", "gói lại nào", "裹起来", "꽁꽁 싸매", "заворачивай", "لُفّها"),
    ("MUMMY'S LITTLE MONSTER", "o monstrinho da mamãe", "el monstruito de mamá", "le petit monstre de maman", "munting halimaw ni mama",
     "quái vật nhỏ của mẹ", "妈妈的小怪兽", "엄마의 꼬마 괴물", "мамин маленький монстр", "وحش ماما الصغير"),
])
TITLE = {"witch-please-classic": ["WITCH", "please"], "stay-spooky-classic": ["STAY", "spooky"], "happy-halloween": ["Happy", "HALLOWEEN"],
         "whooos-there": ["whooo's", "THERE?"], "too-cute-to-spook": ["too cute", "TO SPOOK"], "wrap-it-up": ["MUMMY'S LITTLE MONSTER"]}

D = {
    "happy-halloween": make([
    ("Happy", "Feliz", "Feliz", "Joyeux", "Maligayang", "Chúc mừng", "万圣节", "해피", "Счастливого", "هالوين"),
    ("HALLOWEEN", "halloween", "halloween", "halloween", "halloween", "halloween", "快乐", "핼러윈", "хэллоуина", "سعيد"),
    ]),
    "happy-haunting": make(rows("""
Happy | Feliz | Feliz | Joyeuse | Maligayang | Chúc mừng | 快乐 | 해피 | Весёлых | سعيد
HAUNTING | assombração | espanto | hantise | pananakot | mùa ma ám | 闹鬼 | 헌팅 | привидений | الرعب
""")),
    "spooky-season": make(rows("""
spooky | temporada | temporada | saison | panahon ng | mùa | 诡异 | 으스스한 | жуткий | موسم
SEASON | assombrada | espeluznante | frisson | katakutan | rùng rợn | 季节 | 계절 | сезон | الرعب
""")),
    "purrfectly-spooky": make(rows("""
spooky | assombroso | espeluznante | effrayant | nakakatakot | rùng rợn | 诡异 | 으스스하게 | жуткий | مخيف
""")),
}

# ---- the designs behind "See more"
more(T, """
PURRFECTLY | perfeitamente | perfectamente | parfaitement | perpektong | cực kỳ | 完美地 | 완벽하게 | идеально | تمامًا
OFFICIAL | oficial | oficial | officiel | opisyal na | chính thức | 官方 | 공식 | официальный | رسمي
CANDY INSPECTOR | inspetor de doces | inspector de dulces | inspecteur des bonbons | inspektor ng kendi | thanh tra kẹo | 糖果检查员 | 사탕 검사관 | инспектор конфет | مفتش الحلوى
EST. OCTOBER 31 | desde 31 de outubro | desde el 31 de octubre | depuis le 31 octobre | mula oktubre 31 | từ 31 tháng 10 | 始于10月31日 | 10월 31일 설립 | с 31 октября | منذ 31 أكتوبر
WITCH WAY? | qual caminho? | ¿por dónde? | par où ? | saang daan? | đi lối nào? | 走哪边？ | 어느 쪽? | куда? | أي طريق؟
CANDY | doces | dulces | bonbons | kendi | kẹo | 糖果 | 사탕 | конфеты | حلوى
SPELLS | feitiços | hechizos | sortilèges | mga sumpa | bùa phép | 咒语 | 주문 | заклинания | تعاويذ
THIS WAY TO THE MAGIC | por aqui para a magia | por aquí a la magia | par ici la magie | dito ang daan sa mahika | lối này đến phép thuật | 魔法往这边走 | 마법은 이쪽으로 | к волшебству — сюда | من هنا إلى السحر
ENTER | entre | entra | entrez | pumasok | hãy vào | 进来吧 | 들어와 | входи | ادخل
if you dare | se tiver coragem | si te atreves | si vous l'osez | kung kaya mo | nếu dám | 如果你敢 | 용기 있다면 | если осмелишься | إن تجرأت
just | só | solo | juste | chill | chỉ | 就是 | 그냥 | просто | فقط
chillin' | relaxando | relajándome | tranquille | lang | thư giãn thôi | 放松一下 | 쉬는 중 | отдыхаю | أسترخي
witches' | poção | pócima | potion | gayuma | thuốc | 女巫的 | 마녀의 | ведьмино | شراب
BREW | das bruxas | de brujas | de sorcière | ng mangkukulam | phù thủy | 魔药 | 물약 | зелье | الساحرات
CARVE OUT | esculpa | talla | sculpte | ukitin | khắc | 雕出 | 즐거움을 | вырежи | انحت
some fun! | um pouco de diversão! | ¡algo de diversión! | un peu de fun ! | ang saya! | niềm vui nào! | 一些乐趣！ | 조각해요! | немного веселья! | بعض المرح!
here for the | aqui pelos | aquí por los | là pour les | nandito para sa | đến vì | 来这儿是为了 | 깜짝 놀래키러 | я здесь ради | هنا من أجل
BOOS | sustos | sustos | frissons | takot | những cú hù | 吓一跳 | 왔어요 | страшилок | الرعب
QUOTH THE RAVEN | disse o corvo | dijo el cuervo | et le corbeau dit | sabi ng uwak | con quạ nói | 乌鸦说 | 갈까마귀가 말했다 | каркнул ворон | قال الغراب
NEVERMORE | nunca mais | nunca más | jamais plus | hindi na kailanman | không bao giờ nữa | 永不复焉 | 이제는 끝이다 | никогда | لن يكون أبدًا
BROOM | vassoura | escoba | balai | walis | chổi bay | 扫帚 | 전망 좋은 | метла | مكنسة
with a view | com vista | con vista | avec vue | na may tanawin | có view đẹp | 带景观 | 빗자루 | с видом | بإطلالة
Haunted | Hotel | Hotel | Hôtel | Haunted | Khách sạn | 闹鬼 | 유령 | Отель | فندق
HOTEL | assombrado | embrujado | hanté | hotel | ma ám | 旅馆 | 호텔 | с привидениями | مسكون
NO VACANCY | lotado | sin habitaciones | complet | puno na | hết phòng | 客满 | 만실 | мест нет | لا غرف شاغرة
sweet | doce | dulce | doux | matamis | ngọt ngào | 甜蜜 | 달콤하고 | сладко | حلو
& SPOOKY | & assustador | & espeluznante | & effrayant | & nakakatakot | & rùng rợn | & 诡异 | & 으스스하게 | & жутко | ومخيف
OCTOBER 31 | 31 de outubro | 31 de octubre | 31 octobre | oktubre 31 | 31 tháng 10 | 10月31日 | 10월 31일 | 31 октября | 31 أكتوبر
TRICK | gostosuras | dulce | un bonbon | trick | cho kẹo | 不给糖 | 과자 안 주면 | сладость | خدعة
or | ou | o | ou | o | hay | 就 | 그럼 | или | أم
TREAT | travessuras | truco | un sort | treat | bị ghẹo | 捣蛋 | 장난칠 거야 | гадость | حلوى
GLOW | brilhe | brilla | brille | magliwanag | tỏa sáng | 发光 | 빛나는 | сияй | تألّق
getter | sempre | siempre | toujours | palagi | mọi lúc | 达人 | 사람 | всегда | دائمًا
BOO! | bu! | ¡bu! | bou ! | bulaga! | hù! | 吓！ | 왁! | бу! | بو!
APOTHECARY · NO.13 | boticário · nº 13 | botica · nº 13 | apothicaire · nº 13 | botika · blg. 13 | tiệm thuốc · số 13 | 药剂铺 · 13号 | 약재상 · 13호 | аптека · № 13 | صيدلية · رقم 13
EYE | olho | ojo | œil | mata | mắt | 蝾螈 | 도롱뇽 | глаз | عين
of | de | de | de | ng | của | 之 | 의 | тритона | السمندل
NEWT | salamandra | tritón | triton | butiki | kỳ nhông | 眼 | 눈 |  | 
LOCALLY SOURCED | de origem local | de origen local | produit local | lokal na ani | nguồn địa phương | 本地采集 | 현지 조달 | местного сбора | مصدر محلي
hang in | aguenta | aguanta | tiens | kapit | cố lên | 坚持 | 조금만 | держись | اصمد
THERE | firme | ahí | bon | lang | nhé | 住 | 버텨 | там | هناك
home sweet | lar doce | hogar dulce | doux | tahanang | nhà ma | 甜蜜的 | 즐거운 나의 | милый дом | بيتي
HAUNT | assombrado | embrujado | manoir hanté | may multo | ngọt ngào | 鬼屋 | 유령의 집 | с привидениями | المسكون
the witch | a bruxa | la bruja | la sorcière | ang mangkukulam | phù thủy | 女巫 | 마녀 | ведьма | الساحرة
IS IN | está | está | est là | nandito | có nhà | 在家 | 있음 | на месте | موجودة
creep it | assuste | asusta | fais peur | manakot | cứ rùng rợn | 吓得 | 진짜로 | пугай | أرعب
REAL | de verdade | de verdad | pour de vrai | nang totoo | thật vào | 真实点 | 오싹하게 | по-настоящему | بصدق
FULL MOON CLUB | clube da lua cheia | club de la luna llena | club de la pleine lune | klub ng kabilugan ng buwan | câu lạc bộ trăng rằm | 满月俱乐部 | 보름달 클럽 | клуб полнолуния | نادي البدر
HOWL · SINCE · DUSK | uivando · desde · o anoitecer | aullando · desde · el anochecer | hurler · depuis · le crépuscule | aungol · mula · dapithapon | hú · từ · chạng vạng | 黄昏起 · 嚎叫 | 해질녘부터 · 하울링 | вой · с · сумерек | عواء · منذ · الغسق
ghouls' | noite | noche | soirée | gabi ng | đêm | 鬼怪 | 유령들의 | вечер | سهرة
NIGHT OUT | das monstrinhas | de monstruitas | entre goules | mga multo | đi chơi của ma | 夜游 | 밤 외출 | привидений | الأشباح
""")
TITLE.update({"official-candy-inspector": ["CANDY INSPECTOR"], "enter-if-you-dare": ["ENTER", "if you dare"], "witches-brew": ["witches'", "BREW"],
              "here-for-the-boos": ["here for the", "BOOS"], "nevermore": ["NEVERMORE"], "trick-or-treat": ["TRICK", "or", "TREAT"], "boo": ["BOO!"],
              "full-moon-club": ["FULL MOON CLUB"], "hang-in-there": ["hang in", "THERE"], "sweet-and-spooky": ["sweet", "& SPOOKY"]})


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
purrfectly-spooky | Perfeitamente assombroso | Perfectamente espeluznante | Parfaitement effrayant | Sakto sa katatakutan | Ma mị hết cỡ | 完美诡异 | 완벽하게 으스스 | Идеально жутко | مخيف تمامًا
just-chillin | Só relaxando | Solo relajándome | Tranquille | Chill lang | Chỉ đang thư giãn | 就是放松 | 그냥 쉬는 중 | Просто отдыхаю | فقط أسترخي
spooky-season | Temporada assombrada | Temporada espeluznante | Saison effrayante | Panahon ng katatakutan | Mùa ma quái | 恐怖季节 | 으스스한 계절 | Жуткий сезон | موسم الرعب
glow-getter | Brilhe sempre | Brilla siempre | Brille toujours | Laging kuminang | Luôn tỏa sáng | 一直闪耀 | 늘 빛나기 | Сияй всегда | تألّق دائمًا
witch-please | Bruxa, faz favor | Bruja, por favor | Sorcière, s'il te plaît | Bruha, please | Phù thủy, làm ơn | 女巫，拜托 | 마녀님, 제발 | Ведьма, умоляю | ساحرة، من فضلك
stay-spooky | Seja assombroso | Sigue espeluznante | Reste effrayant | Manatiling nakakatakot | Cứ ma quái nhé | 保持诡异 | 계속 으스스하게 | Оставайся жутким | ابقَ مخيفًا
""")
