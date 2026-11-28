"""Storybook Classics: titles and quotes as each language's editions have them."""
from design_i18n import make, more

T = make([
    ("THE RAVEN", "o corvo", "el cuervo", "le corbeau", "ang uwak", "con quạ", "乌鸦", "갈까마귀", "ворон", "الغراب"),
    ("Quoth the Raven,", "Disse o corvo:", "Dijo el cuervo:", "Et le corbeau dit :", "Sabi ng uwak,", "Con quạ nói:", "乌鸦说：", "갈까마귀가 말했다,", "Каркнул ворон:", "قال الغراب:"),
    ("“Nevermore.”", "“Nunca mais.”", "“Nunca más.”", "« Jamais plus. »", "“Hindi na kailanman.”", "“Không bao giờ nữa.”", "“永不复焉。”", "“이제는 끝이다.”",
     "«Никогда.»", "«لن يكون أبدًا»"),
    ("PETER PAN", "peter pan", "peter pan", "peter pan", "peter pan", "peter pan", "彼得·潘", "피터 팬", "питер пэн", "بيتر بان"),
    ("Second to the right,", "A segunda à direita,", "La segunda a la derecha,", "Deuxième à droite,", "Ikalawa sa kanan,", "Ngôi sao thứ hai bên phải,",
     "右边第二颗星，", "오른쪽 두 번째 별에서", "Вторая звезда направо", "النجمة الثانية إلى اليمين،"),
    ("and straight on till morning.", "e depois direto até de manhã.", "y todo recto hasta el amanecer.", "et tout droit jusqu'au matin.",
     "at diretso hanggang umaga.", "rồi thẳng tới sáng.", "一直走到天亮。", "아침까지 곧장.", "и прямо до утра.", "ثم إلى الأمام حتى الصباح."),
    ("TheSecretGarden", "O Jardim Secreto", "El jardín secreto", "Le Jardin secret", "Ang Lihim na Hardin", "Khu vườn bí mật", "秘密花园", "비밀의 정원",
     "Таинственный сад", "الحديقة السرية"),
    ("“MightIhaveabitofearth?”", "“Posso ter um pedacinho de terra?”", "“¿Podría tener un poco de tierra?”", "« Pourrais-je avoir un bout de terre ? »",
     "“Puwede ba akong magkaroon ng kaunting lupa?”", "“Cho cháu một mảnh đất được không?”", "“我能要一小块地吗？”", "“땅을 조금 가져도 될까요?”",
     "«Можно мне кусочек земли?»", "«هل لي بقطعة من الأرض؟»"),
    ("Thegameisafoot.", "O jogo começou.", "Comienza la partida.", "La partie commence.", "Nagsimula na ang laro.", "Trò chơi bắt đầu rồi.", "好戏开场了。",
     "게임이 시작됐어.", "Игра началась.", "بدأت اللعبة."),
    ("“COME, WATSON, COME!”", "“venha, watson, venha!”", "“¡vamos, watson, vamos!”", "« venez, watson, venez ! »", "“tara, watson, tara!”",
     "“đi nào, watson, đi nào!”", "“快来，华生，快来！”", "“가세, 왓슨, 어서!”", "«идём, уотсон, идём!»", "«تعال يا واطسون، تعال!»"),
    ("MYSTERY AT", "mistério na", "misterio en", "mystère au", "misteryo sa", "bí ẩn tại", "庄园", "그레인지", "тайна", "لغز"),
    ("THE GRANGE", "granja", "la granja", "manoir", "grange", "trang trại", "谜案", "미스터리", "усадьбы", "المزرعة"),
    ("SHERLOCK HOLMES", "sherlock holmes", "sherlock holmes", "sherlock holmes", "sherlock holmes", "sherlock holmes", "夏洛克·福尔摩斯", "셜록 홈즈",
     "шерлок холмс", "شيرلوك هولمز"),
    ("The Velveteen Rabbit", "O Coelho de Veludo", "El conejo de terciopelo", "Le Lapin de velours", "Ang Kunehong Pelus", "Chú thỏ nhung", "绒布小兔子",
     "벨벳 토끼", "Плюшевый заяц", "الأرنب المخملي"),
    ("“Real isn't how you are made,”", "“Ser real não é como você é feito,”", "“Ser real no es cómo estás hecho,”",
     "« Être vrai, ce n'est pas comment on est fait »", "“Ang pagiging totoo ay hindi kung paano ka ginawa,”", "“Thật không phải do ta được làm ra thế nào,”",
     "“真实不在于你是怎么做出来的，”", "“진짜가 된다는 건 어떻게 만들어졌느냐가 아니야,”", "«Настоящим делает не то, как ты сделан»,",
     "«أن تكون حقيقيًا ليس بالطريقة التي صُنعت بها»"),
    ("SAID THE SKIN HORSE", "disse o cavalo de pele", "dijo el caballo de piel", "dit le cheval de cuir", "sabi ng kabayong balat", "chú ngựa da nói", "皮马说",
     "가죽 말이 말했다", "сказала кожаная лошадка", "قال الحصان الجلدي"),
    ("DRACULA", "drácula", "drácula", "dracula", "dracula", "dracula", "德古拉", "드라큘라", "дракула", "دراكولا"),
    ("“…the children of the night.", "“…as crianças da noite.", "“…los hijos de la noche.", "« …les enfants de la nuit.", "“…ang mga anak ng gabi.",
     "“…những đứa con của bóng đêm.", "“……那些暗夜之子。", "“…밤의 아이들.", "«…дети ночи.", "«…أبناء الليل."),
    ("What music they make!”", "Que música elas fazem!”", "¡Qué música hacen!”", "Quelle musique ils font ! »", "Anong musika ang likha nila!”",
     "Chúng tấu nhạc hay biết bao!”", "它们奏出的音乐多美啊！”", "얼마나 아름다운 음악인가!”", "Какую музыку они творят!»", "يا لها من موسيقى!»"),
    ("HAMLET", "hamlet", "hamlet", "hamlet", "hamlet", "hamlet", "哈姆雷特", "햄릿", "гамлет", "هاملت"),
    ("PRINCE OF DENMARK", "príncipe da dinamarca", "príncipe de dinamarca", "prince de danemark", "prinsipe ng denmark", "hoàng tử đan mạch", "丹麦王子",
     "덴마크의 왕자", "принц датский", "أمير الدنمارك"),
    ("Tobe,ornottobe,", "Ser ou não ser,", "Ser o no ser,", "Être ou ne pas être,", "Maging o hindi maging,", "Tồn tại hay không tồn tại,", "生存还是毁灭，",
     "사느냐 죽느냐,", "Быть или не быть,", "أكون أو لا أكون،"),
    ("that is the question", "eis a questão", "esa es la cuestión", "telle est la question", "iyan ang tanong", "đó là câu hỏi", "这是一个问题", "그것이 문제로다",
     "вот в чём вопрос", "تلك هي المسألة"),
    ("ALICE'S ADVENTURES", "as aventuras de alice", "las aventuras de alicia", "les aventures d'alice", "ang mga pakikipagsapalaran ni alice", "alice ở xứ sở",
     "爱丽丝", "이상한 나라의", "приключения алисы", "مغامرات أليس"),
    ("in Wonderland", "no País das Maravilhas", "en el País de las Maravillas", "au pays des merveilles", "sa Wonderland", "thần tiên", "梦游仙境", "앨리스",
     "в Стране чудес", "في بلاد العجائب"),
    ("“We're all mad here.”", "“Somos todos loucos aqui.”", "“Aquí todos estamos locos.”", "« Ici, tout le monde est fou. »", "“Baliw tayong lahat dito.”",
     "“Ở đây ai cũng điên cả.”", "“我们这里都是疯子。”", "“여기선 모두 미쳤어.”", "«Здесь все не в своём уме.»", "«كلنا مجانين هنا.»"),
    ("DonQuixote", "Dom Quixote", "Don Quijote", "Don Quichotte", "Don Quixote", "Đôn Ki-hô-tê", "堂吉诃德", "돈키호테", "Дон Кихот", "دون كيخوتي"),
])
TITLE = {"the-raven": ["THE RAVEN"], "peter-pan": ["PETER PAN"], "the-secret-garden": ["TheSecretGarden"], "sherlock-holmes": ["SHERLOCK HOLMES"],
         "the-velveteen-rabbit": ["The Velveteen Rabbit"], "dracula": ["DRACULA"], "hamlet": ["HAMLET"], "alice-in-wonderland": ["ALICE'S ADVENTURES", "in Wonderland"],
         "don-quixote": ["DonQuixote"]}

# ---- the designs behind "See more" (each book by the title it has in each language)
more(T, """
THE GREAT GATSBY | O GRANDE GATSBY | EL GRAN GATSBY | GATSBY LE MAGNIFIQUE | ANG DAKILANG GATSBY | GATSBY VĨ ĐẠI | 了不起的盖茨比 | 위대한 개츠비 | ВЕЛИКИЙ ГЭТСБИ | غاتسبي العظيم
So we beat on, boats against the current, | E assim prosseguimos, barcos contra a corrente, | Y así seguimos, botes contra la corriente, | Ainsi nous avançons, barques à contre-courant, | Kaya patuloy tayo, mga bangka laban sa agos, | Thế là ta cứ chèo, những con thuyền ngược dòng, | 于是我们奋力向前，逆水行舟， | 그렇게 우리는 물결을 거슬러 배를 저어 간다, | Так мы и плывём, борясь с течением, | وهكذا نمضي، قواربَ تعاند التيار،
borne back ceaselessly into the past. | arrastados sem cessar de volta ao passado. | arrastrados sin cesar hacia el pasado. | sans cesse ramenés vers le passé. | walang tigil na ibinabalik sa nakaraan. | không ngừng bị cuốn ngược về quá khứ. | 被不断地推回到过去。 | 끊임없이 과거로 떠밀려 가면서. | а оно всё сносит нас в прошлое. | تعيدنا بلا انقطاع إلى الماضي.
The Wind in the Willows | O Vento nos Salgueiros | El viento en los sauces | Le Vent dans les saules | Ang Hangin sa mga Willow | Gió qua rặng liễu | 柳林风声 | 버드나무에 부는 바람 | Ветер в ивах | الريح في الصفصاف
KENNETH GRAHAME · 1908 | KENNETH GRAHAME · 1908 | KENNETH GRAHAME · 1908 | KENNETH GRAHAME · 1908 | KENNETH GRAHAME · 1908 | KENNETH GRAHAME · 1908 | 肯尼斯·格雷厄姆 · 1908 | 케네스 그레이엄 · 1908 | КЕННЕТ ГРЭМ · 1908 | كينيث غراهام · 1908
“...simply messing about in boats.” | “...simplesmente brincar de barco.” | “...simplemente pasear en barca.” | “...simplement flâner en bateau.” | “...basta lang maglibang sa bangka.” | “...chỉ là lênh đênh trên thuyền.” | “……就是在船上随便玩玩。” | “...그저 배를 타고 노닥거리는 것.” | “...просто возиться с лодками.” | مجرد اللهو بالقوارب
THE WATER RAT | O RATO D'ÁGUA | LA RATA DE AGUA | LE RAT D'EAU | ANG DAGANG-TUBIG | CHUỘT NƯỚC | 河鼠 | 물쥐 | ВОДЯНАЯ КРЫСА | فأر الماء
THE ODYSSEY | A ODISSEIA | LA ODISEA | L'ODYSSÉE | ANG ODISEA | ODYSSEY | 奥德赛 | 오디세이아 | ОДИССЕЯ | الأوديسة
HOMER · THE WINE-DARK SEA | HOMERO · O MAR COR DE VINHO | HOMERO · EL MAR COLOR VINO | HOMÈRE · LA MER VINEUSE | HOMER · ANG DAGAT NA KULAY-ALAK | HOMER · BIỂN SẪM MÀU RƯỢU | 荷马 · 酒色的大海 | 호메로스 · 포도주빛 바다 | ГОМЕР · ВИННО-ЧЁРНОЕ МОРЕ | هوميروس · البحر الخمري
JANE EYRE | JANE EYRE | JANE EYRE | JANE EYRE | JANE EYRE | JANE EYRE | 简·爱 | 제인 에어 | ДЖЕЙН ЭЙР | جين إير
Iamnobird;and | Não sou um pássaro; | No soy un pájaro; | Je ne suis pas un oiseau ; | Hindi ako ibon; | Tôi không phải chim; | 我不是鸟； | 나는 새가 아니에요; | Я не птица, | لستُ طائرًا،
nonetensnaresme | e nenhuma rede me prende | ni red alguna me atrapa | aucun filet ne me prend | walang lambat na huhuli sa akin | chẳng lưới nào bẫy được tôi | 没有罗网能困住我 | 어떤 그물도 날 가두지 못해요 | и меня не поймать в сети | ولا شَرَك يوقعني
WILLIAM SHAKESPEARE | WILLIAM SHAKESPEARE | WILLIAM SHAKESPEARE | WILLIAM SHAKESPEARE | WILLIAM SHAKESPEARE | WILLIAM SHAKESPEARE | 威廉·莎士比亚 | 윌리엄 셰익스피어 | УИЛЬЯМ ШЕКСПИР | وليام شكسبير
RomeoandJuliet | Romeu e Julieta | Romeo y Julieta | Roméo et Juliette | Romeo at Julieta | Romeo và Juliet | 罗密欧与朱丽叶 | 로미오와 줄리엣 | Ромео и Джульетта | روميو وجولييت
“But soft, what light through | “Mas, silêncio! Que luz | “Pero, ¡silencio! ¿Qué luz | “Mais doucement ! Quelle lumière | “Ngunit teka, anong liwanag | “Mà khẽ chứ, ánh sáng nào | “轻声！那边窗子里 | “가만, 저 창문을 뚫고 | “Но что за свет | ولكن مهلًا، أيّ نور
yonder window breaks?” | brilha naquela janela?” | brota de aquella ventana?” | jaillit de cette fenêtre ?” | ang sumisilip sa bintana?” | ló qua khung cửa kia?” | 亮起来的是什么光？” | 나오는 빛은 무엇인가?” | в окне забрезжил?” | ينبثق من تلك النافذة؟
THE WONDERFUL | O MARAVILHOSO | EL MARAVILLOSO | LE MERVEILLEUX | ANG KAHANGA-HANGANG | PHÙ THỦY | 绿野 | 오즈의 | УДИВИТЕЛЬНЫЙ | العجيب
WizardofOz | Mágico de Oz | Mago de Oz | Magicien d'Oz | Mago ng Oz | xứ Oz | 仙踪 | 마법사 | волшебник страны Оз | ساحر أوز
There is no place like home. | Não há lugar como o nosso lar. | No hay lugar como el hogar. | Rien ne vaut son chez-soi. | Walang lugar na tulad ng tahanan. | Không đâu bằng nhà mình. | 没有地方比得上家。 | 집만 한 곳은 없어. | Нет места лучше дома. | لا مكان مثل البيت.
AROUND THE WORLD IN EIGHTY DAYS | A VOLTA AO MUNDO EM OITENTA DIAS | LA VUELTA AL MUNDO EN OCHENTA DÍAS | LE TOUR DU MONDE EN QUATRE-VINGTS JOURS | SA PALIBOT NG MUNDO SA WALUMPUNG ARAW | VÒNG QUANH THẾ GIỚI TRONG TÁM MƯƠI NGÀY | 八十天环游地球 | 80일간의 세계 일주 | ВОКРУГ СВЕТА ЗА ВОСЕМЬДЕСЯТ ДНЕЙ | حول العالم في ثمانين يومًا
LONDON · SUEZ · BOMBAY · HONG KONG | LONDRES · SUEZ · BOMBAIM · HONG KONG | LONDRES · SUEZ · BOMBAY · HONG KONG | LONDRES · SUEZ · BOMBAY · HONG KONG | LONDON · SUEZ · BOMBAY · HONG KONG | LONDON · SUEZ · BOMBAY · HỒNG KÔNG | 伦敦 · 苏伊士 · 孟买 · 香港 | 런던 · 수에즈 · 봄베이 · 홍콩 | ЛОНДОН · СУЭЦ · БОМБЕЙ · ГОНКОНГ | لندن · السويس · بومباي · هونغ كونغ
Bulk of | Grosso do | Grueso del | Le gros du | Karamihan ng | Phần lớn | 宝藏 | 보물은 | Основной | معظم
treasure here | tesouro aqui | tesoro aquí | trésor ici | kayamanan dito | kho báu ở đây | 在此 | 여기에 | клад здесь | الكنز هنا
Treasure Island | A Ilha do Tesouro | La isla del tesoro | L'Île au trésor | Ang Isla ng Kayamanan | Đảo giấu vàng | 金银岛 | 보물섬 | Остров сокровищ | جزيرة الكنز
R. L. STEVENSON · 1883 | R. L. STEVENSON · 1883 | R. L. STEVENSON · 1883 | R. L. STEVENSON · 1883 | R. L. STEVENSON · 1883 | R. L. STEVENSON · 1883 | 史蒂文森 · 1883 | R. L. 스티븐슨 · 1883 | Р. Л. СТИВЕНСОН · 1883 | ر. ل. ستيفنسون · 1883
Alcott, Louisa May | Alcott, Louisa May | Alcott, Louisa May | Alcott, Louisa May | Alcott, Louisa May | Alcott, Louisa May | 奥尔科特，路易莎·梅 | 올컷, 루이자 메이 | Олкотт, Луиза Мэй | ألكوت، لويزا ماي
Little Women | Mulherzinhas | Mujercitas | Les Quatre Filles du docteur March | Munting Kababaihan | Những người phụ nữ nhỏ bé | 小妇人 | 작은 아씨들 | Маленькие женщины | نساء صغيرات
DATE DUE | DEVOLUÇÃO | VENCIMIENTO | À RENDRE LE | PETSA NG BALIK | NGÀY TRẢ | 归还日期 | 반납일 | ВЕРНУТЬ ДО | تاريخ الإرجاع
BORROWER’S NAME | NOME DO LEITOR | NOMBRE DEL LECTOR | NOM DE L'EMPRUNTEUR | PANGALAN NG HUMIRAM | TÊN NGƯỜI MƯỢN | 借阅人 | 대출자 이름 | ИМЯ ЧИТАТЕЛЯ | اسم المستعير
DEC 25 | 25 DEZ | 25 DIC | 25 DÉC | DIS 25 | 25/12 | 12月25日 | 12월 25일 | 25 ДЕК | 25 ديسمبر
DEC 26 | 26 DEZ | 26 DIC | 26 DÉC | DIS 26 | 26/12 | 12月26日 | 12월 26일 | 26 ДЕК | 26 ديسمبر
DEC 28 | 28 DEZ | 28 DIC | 28 DÉC | DIS 28 | 28/12 | 12月28日 | 12월 28일 | 28 ДЕК | 28 ديسمبر
JAN 2 | 2 JAN | 2 ENE | 2 JANV | ENE 2 | 2/1 | 1月2日 | 1월 2일 | 2 ЯНВ | 2 يناير
Meg March | Meg March | Meg March | Meg March | Meg March | Meg March | 梅格·马奇 | 메그 마치 | Мег Марч | ميغ مارش
Jo March | Jo March | Jo March | Jo March | Jo March | Jo March | 乔·马奇 | 조 마치 | Джо Марч | جو مارش
Beth March | Beth March | Beth March | Beth March | Beth March | Beth March | 贝丝·马奇 | 베스 마치 | Бет Марч | بيث مارش
Amy March | Amy March | Amy March | Amy March | Amy March | Amy March | 艾米·马奇 | 에이미 마치 | Эми Марч | إيمي مارش
LENDING LIBRARY | BIBLIOTECA CIRCULANTE | BIBLIOTECA DE PRÉSTAMO | BIBLIOTHÈQUE DE PRÊT | AKLATANG PANGHIRAM | THƯ VIỆN CHO MƯỢN | 借阅图书馆 | 대출 도서관 | АБОНЕМЕНТ | مكتبة الإعارة
Please return by the date last stamped | Devolva até a última data carimbada | Devuélvase antes de la última fecha sellada | À rendre avant la dernière date tamponnée | Ibalik bago ang huling petsang nakatatak | Vui lòng trả trước ngày đóng dấu cuối | 请在最后盖章日期前归还 | 마지막 도장 날짜까지 반납해 주세요 | Верните до последней отмеченной даты | يُرجى الإرجاع قبل آخر تاريخ مختوم
Twenty Thousand Leagues | Vinte Mil Léguas | Veinte mil leguas | Vingt mille lieues | Dalawampung Libong Liga | Hai vạn dặm | 海底两万里 | 해저 2만 리 | Двадцать тысяч льё | عشرون ألف فرسخ
UNDER THE SEA · JULES VERNE | SUBMARINAS · JÚLIO VERNE | DE VIAJE SUBMARINO · JULIO VERNE | SOUS LES MERS · JULES VERNE | SA ILALIM NG DAGAT · JULES VERNE | DƯỚI ĐÁY BIỂN · JULES VERNE | 儒勒·凡尔纳 | 쥘 베른 | ПОД ВОДОЙ · ЖЮЛЬ ВЕРН | تحت الماء · جول فيرن
FRANKENSTEIN | FRANKENSTEIN | FRANKENSTEIN | FRANKENSTEIN | FRANKENSTEIN | FRANKENSTEIN | 弗兰肯斯坦 | 프랑켄슈타인 | ФРАНКЕНШТЕЙН | فرانكنشتاين
MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | 玛丽·雪莱 · 1818 | 메리 셸리 · 1818 | МЭРИ ШЕЛЛИ · 1818 | ماري شيلي · 1818
“Beware;forIamfearless, | “Cuidado, pois sou destemido, | “Cuidado, porque no temo nada, | “Prends garde, car je suis sans peur, | “Mag-ingat ka; wala akong takot, | “Hãy coi chừng; ta không sợ hãi, | “当心，我无所畏惧， | “조심하라, 나는 두려움이 없으니, | “Берегись: я бесстрашен, | احذر، فأنا لا أخاف،
andthereforepowerful.” | e portanto poderoso.” | y por tanto soy poderoso.” | et donc puissant.” | kaya ako'y makapangyarihan.” | nên ta hùng mạnh.” | 因而强大无比。” | 그러므로 강하다.” | а потому могуществен.” | ولذلك أنا قوي.
CallmeIshmael. | Chamai-me Ismael. | Llamadme Ismael. | Appelez-moi Ismaël. | Tawagin ninyo akong Ishmael. | Hãy gọi tôi là Ishmael. | 叫我以实玛利。 | 나를 이스마엘이라 불러 다오. | Зовите меня Измаил. | نادوني إسماعيل.
HERMAN MELVILLE · 1851 | HERMAN MELVILLE · 1851 | HERMAN MELVILLE · 1851 | HERMAN MELVILLE · 1851 | HERMAN MELVILLE · 1851 | HERMAN MELVILLE · 1851 | 赫尔曼·梅尔维尔 · 1851 | 허먼 멜빌 · 1851 | ГЕРМАН МЕЛВИЛЛ · 1851 | هرمان ملفيل · 1851
MOBY-DICK | MOBY DICK | MOBY DICK | MOBY DICK | MOBY-DICK | MOBY DICK | 白鲸 | 모비 딕 | МОБИ ДИК | موبي ديك
HENRY DAVID THOREAU · 1854 | HENRY DAVID THOREAU · 1854 | HENRY DAVID THOREAU · 1854 | HENRY DAVID THOREAU · 1854 | HENRY DAVID THOREAU · 1854 | HENRY DAVID THOREAU · 1854 | 亨利·戴维·梭罗 · 1854 | 헨리 데이비드 소로 · 1854 | ГЕНРИ ДЭВИД ТОРО · 1854 | هنري ديفيد ثورو · 1854
Iwenttothewoods | Fui para os bosques | Me fui a los bosques | Je suis allé dans les bois | Nagpunta ako sa gubat | Tôi vào rừng | 我到林中去， | 내가 숲으로 간 것은 | Я ушёл в лес, | ذهبتُ إلى الغابة
becauseIwishedto | porque queria | porque quería | parce que je voulais | dahil nais kong | vì tôi muốn | 因为我希望 | 신중하게 | потому что хотел | لأنني أردتُ
livedeliberately… | viver deliberadamente… | vivir deliberadamente… | vivre délibérément… | mamuhay nang may layunin… | sống có chủ đích… | 从容地生活…… | 살고 싶었기 때문이다… | жить осмысленно… | أن أعيش بتأنٍّ
L. M. MONTGOMERY · 1908 | L. M. MONTGOMERY · 1908 | L. M. MONTGOMERY · 1908 | L. M. MONTGOMERY · 1908 | L. M. MONTGOMERY · 1908 | L. M. MONTGOMERY · 1908 | 露西·莫德·蒙哥马利 · 1908 | L. M. 몽고메리 · 1908 | Л. М. МОНТГОМЕРИ · 1908 | ل. م. مونتغمري · 1908
Anne of Green Gables | Anne de Green Gables | Ana de las Tejas Verdes | Anne… la maison aux pignons verts | Si Anne ng Green Gables | Anne tóc đỏ dưới chái nhà xanh | 绿山墙的安妮 | 빨간 머리 앤 | Энн из Зелёных Мезонинов | آن في المرتفعات الخضراء
“...tomorrow is a new day | “...amanhã é um novo dia | “...mañana es un nuevo día | “...demain est un jour nouveau | “...bagong araw ang bukas | “...ngày mai là một ngày mới | “……明天是新的一天， | “...내일은 아직 실수가 하나도 없는 | “...завтра — новый день, | غدًا يوم جديد
with no mistakes in it yet.” | ainda sem nenhum erro.” | todavía sin errores.” | encore sans aucune erreur.” | na wala pang pagkakamali.” | chưa có lỗi lầm nào.” | 还没有任何错误。” | 새로운 날이에요.” | в котором ещё нет ошибок.” | لم تقع فيه أخطاء بعد.
THROUGH THE | ATRAVÉS DO | A TRAVÉS DEL | DE L'AUTRE CÔTÉ DU | SA KABILA NG | ALICE Ở | 爱丽丝镜中 | 거울 나라의 | СКВОЗЬ | عبر
Looking-Glass | Espelho | Espejo | Miroir | Salamin | Xứ Sở Trong Gương | 奇遇 | 앨리스 | Зазеркалье | المرآة
“…siximpossiblethings | “…seis coisas impossíveis | “…seis cosas imposibles | “…six choses impossibles | “…anim na imposibleng bagay | “…sáu điều không thể | “……早餐前 | “…아침 먹기 전에 | “…шесть невозможных вещей | ستة أشياء مستحيلة
beforebreakfast.” | antes do café da manhã.” | antes del desayuno.” | avant le petit-déjeuner.” | bago mag-almusal.” | trước bữa sáng.” | 六件不可能的事。” | 불가능한 일 여섯 가지.” | до завтрака.” | قبل الفطور.
JANE AUSTEN · 1813 | JANE AUSTEN · 1813 | JANE AUSTEN · 1813 | JANE AUSTEN · 1813 | JANE AUSTEN · 1813 | JANE AUSTEN · 1813 | 简·奥斯汀 · 1813 | 제인 오스틴 · 1813 | ДЖЕЙН ОСТИН · 1813 | جين أوستن · 1813
PrideandPrejudice | Orgulho e Preconceito | Orgullo y prejuicio | Orgueil et Préjugés | Pagmamataas at Pagtatangi | Kiêu hãnh và Định kiến | 傲慢与偏见 | 오만과 편견 | Гордость и предубеждение | كبرياء وتحامل
Longbourn | Longbourn | Longbourn | Longbourn | Longbourn | Longbourn | 浪博恩 | 롱본 | Лонгборн | لونغبورن
It is a truth universally | É uma verdade universalmente | Es una verdad universalmente | C'est une vérité universellement | Isang katotohanang kinikilala | Đó là một sự thật | 这是一条 | 누구나 인정하는 | Это общепризнанная | إنها حقيقة
acknowledged… | reconhecida… | reconocida… | reconnue… | ng lahat… | ai cũng công nhận… | 举世公认的真理…… | 진리가 있다… | истина… | معترف بها عالميًا
Winnie-the-Pooh | Ursinho Pooh | Winnie the Pooh | Winnie l'ourson | Winnie-the-Pooh | Gấu Pooh | 小熊维尼 | 곰돌이 푸 | Винни-Пух | ويني الدبدوب
THE HUNDRED ACRE WOOD | O BOSQUE DOS CEM ACRES | EL BOSQUE DE LOS CIEN ACRES | LA FORÊT DES RÊVES BLEUS | ANG GUBAT NG SANDAANG EKTARYA | KHU RỪNG TRĂM MẪU | 百亩森林 | 헌드레드 에이커 숲 | ЧУДЕСНЫЙ ЛЕС | غابة المئة فدان
A. A. MILNE · 1926 | A. A. MILNE · 1926 | A. A. MILNE · 1926 | A. A. MILNE · 1926 | A. A. MILNE · 1926 | A. A. MILNE · 1926 | A.A.米尔恩 · 1926 | A. A. 밀른 · 1926 | А. А. МИЛН · 1926 | أ. أ. ميلن · 1926
RUDYARD KIPLING · 1894 | RUDYARD KIPLING · 1894 | RUDYARD KIPLING · 1894 | RUDYARD KIPLING · 1894 | RUDYARD KIPLING · 1894 | RUDYARD KIPLING · 1894 | 鲁德亚德·吉卜林 · 1894 | 러디어드 키플링 · 1894 | РЕДЬЯРД КИПЛИНГ · 1894 | روديارد كبلنغ · 1894
TheJungleBook | O Livro da Selva | El libro de la selva | Le Livre de la jungle | Ang Aklat ng Gubat | Cậu bé rừng xanh | 丛林之书 | 정글북 | Книга джунглей | كتاب الأدغال
“Webeofoneblood,yeandI” | “Somos do mesmo sangue, tu e eu” | “Tú y yo somos de la misma sangre” | “Nous sommes du même sang, toi et moi” | “Iisa ang ating dugo, ikaw at ako” | “Ta với ngươi cùng một dòng máu” | “你我同属一血” | “너와 나는 한 핏줄” | “Мы с тобой одной крови, ты и я” | نحن من دم واحد، أنت وأنا
DANIEL DEFOE · 1719 | DANIEL DEFOE · 1719 | DANIEL DEFOE · 1719 | DANIEL DEFOE · 1719 | DANIEL DEFOE · 1719 | DANIEL DEFOE · 1719 | 丹尼尔·笛福 · 1719 | 대니얼 디포 · 1719 | ДАНИЭЛЬ ДЕФО · 1719 | دانيال ديفو · 1719
RobinsonCrusoe | Robinson Crusoé | Robinson Crusoe | Robinson Crusoé | Robinson Crusoe | Robinson Crusoe | 鲁滨逊漂流记 | 로빈슨 크루소 | Робинзон Крузо | روبنسون كروزو
“…the print of a man’s naked foot | “…a marca de um pé humano descalço | “…la huella de un pie desnudo | “…l'empreinte d'un pied nu | “…bakas ng hubad na paa ng tao | “…dấu chân trần của một người | “……岸上有一个 | “…해변에 찍힌 | “…след голой человеческой ноги | أثر قدم إنسان حافية
on the shore…” | na praia…” | en la orilla…” | sur le rivage…” | sa dalampasigan…” | trên bờ cát…” | 人的赤脚脚印……” | 사람의 맨발 자국…” | на берегу…” | على الشاطئ
“Hope”isthething | A “Esperança” é a coisa | La “Esperanza” es esa cosa | L'« Espoir » est la chose | Ang “Pag-asa” ay bagay | “Hy vọng” là thứ | “希望”是 | “희망”은 | «Надежда» — это | الأمل هو الشيء
withfeathers– | com penas – | con plumas – | à plumes – | na may balahibo – | có lông vũ – | 长着羽毛的东西 – | 날개 달린 것 – | пернатое создание – | ذو الريش
EMILY DICKINSON | EMILY DICKINSON | EMILY DICKINSON | EMILY DICKINSON | EMILY DICKINSON | EMILY DICKINSON | 艾米莉·狄金森 | 에밀리 디킨슨 | ЭМИЛИ ДИКИНСОН | إميلي ديكنسون
Heidi | Heidi | Heidi | Heidi | Heidi | Heidi | 海蒂 | 하이디 | Хайди | هايدي
JOHANNA SPYRI · 1881 | JOHANNA SPYRI · 1881 | JOHANNA SPYRI · 1881 | JOHANNA SPYRI · 1881 | JOHANNA SPYRI · 1881 | JOHANNA SPYRI · 1881 | 约翰娜·斯比丽 · 1881 | 요한나 슈피리 · 1881 | ЙОХАННА СПИРИ · 1881 | يوهانا شبيري · 1881
""")
