"""Horror Classics. Authors' names and years stay; titles as each language knows the book or film."""
from design_i18n import make, more

T = make([
    ("DRACULA", "drácula", "drácula", "dracula", "dracula", "dracula", "德古拉", "드라큘라", "дракула", "دراكولا"),
    ("“…hiscloakspreadingoutlikegreatwings.”", "“…sua capa se abrindo como grandes asas.”", "“…su capa extendida como grandes alas.”",
     "« …sa cape déployée comme de grandes ailes. »", "“…bumubuka ang kapa niya na parang malalaking pakpak.”", "“…áo choàng xòe ra như đôi cánh lớn.”",
     "“……他的斗篷展开，宛如巨大的翅膀。”", "“…그의 망토가 거대한 날개처럼 펼쳐졌다.”", "«…плащ его раскинулся, словно огромные крылья.»",
     "«…وعباءته تنفتح كجناحين عظيمين.»"),
    ("A SYMPHONY OF HORROR · 1922", "uma sinfonia do horror · 1922", "una sinfonía del horror · 1922", "une symphonie de l'horreur · 1922",
     "isang simponya ng lagim · 1922", "bản giao hưởng kinh hoàng · 1922", "恐怖交响曲 · 1922", "공포의 교향곡 · 1922", "симфония ужаса · 1922", "سيمفونية الرعب · 1922"),
    ("THE HEADLESS", "o cavaleiro", "el jinete", "le cavalier", "ang mangangabayo", "kỵ sĩ", "无头", "머리 없는", "всадник", "الفارس"),
    ("HORSEMAN", "sem cabeça", "sin cabeza", "sans tête", "na walang ulo", "không đầu", "骑士", "기사", "без головы", "مقطوع الرأس"),
    ("THE MASQUE OF THE", "a máscara da", "la máscara de la", "le masque de la", "ang maskara ng", "mặt nạ của", "红死病的", "붉은 죽음의", "маска", "قناع"),
    ("RED DEATH", "morte rubra", "muerte roja", "mort rouge", "pulang kamatayan", "tử thần đỏ", "假面舞会", "가면", "красной смерти", "الموت الأحمر"),
    ("DON'T SAY IT THREE TIMES", "não diga três vezes", "no lo digas tres veces", "ne le dis pas trois fois", "huwag banggitin nang tatlong beses",
     "đừng gọi ba lần", "千万别念三遍", "세 번 말하지 마", "не произноси трижды", "لا تقلها ثلاث مرات"),
    ("THE CALL OF", "o chamado de", "la llamada de", "l'appel de", "ang tawag ni", "tiếng gọi của", "克苏鲁的", "크툴루의", "зов", "نداء"),
    ("CTHULHU", "cthulhu", "cthulhu", "cthulhu", "cthulhu", "cthulhu", "呼唤", "부름", "ктулху", "كثولو"),
    ("THE FALL OF THE", "a queda da", "la caída de la", "la chute de la", "ang pagbagsak ng", "sự sụp đổ của", "厄舍府的", "어셔가의", "падение", "سقوط"),
    ("HOUSE OF USHER", "casa de usher", "casa usher", "maison usher", "bahay ng usher", "dòng họ usher", "倒塌", "몰락", "дома ашеров", "بيت آشر"),
    ("“…the full, setting, and blood-red moon”", "“…a lua cheia, poente e vermelho-sangue”", "“…la luna llena, poniente y roja como la sangre”",
     "« …la pleine lune, couchante et rouge sang »", "“…ang kabilugang buwan, palubog at pula na parang dugo”", "“…vầng trăng tròn đang lặn, đỏ như máu”",
     "“……那轮西沉的、血红的满月”", "“…지는 핏빛 보름달”", "«…полная, заходящая, кроваво-красная луна»", "«…القمر البدر الغارب بلون الدم»"),
    ("ALPINE FOLKLORE · THE NIGHT OF 5 DECEMBER", "folclore alpino · a noite de 5 de dezembro", "folclore alpino · la noche del 5 de diciembre",
     "folklore alpin · la nuit du 5 décembre", "alamat ng alps · gabi ng ika-5 ng disyembre", "truyền thuyết vùng alps · đêm 5 tháng 12",
     "阿尔卑斯民间传说 · 12月5日之夜", "알프스 민담 · 12월 5일 밤", "альпийский фольклор · ночь на 5 декабря", "فولكلور جبال الألب · ليلة 5 ديسمبر"),
    ("JANUARY 1909", "janeiro de 1909", "enero de 1909", "janvier 1909", "enero 1909", "tháng 1 năm 1909", "1909年1月", "1909년 1월", "январь 1909", "يناير 1909"),
    ("EXTRA!", "extra!", "¡extra!", "édition spéciale !", "ekstra!", "tin nóng!", "号外！", "호외!", "экстренный выпуск!", "عاجل!"),
    ("ONE CENT", "um centavo", "un centavo", "un cent", "isang sentimo", "một xu", "一美分", "1센트", "один цент", "سنت واحد"),
    ("JERSEY DEVIL", "diabo de jersey", "diablo de jersey", "diable du jersey", "demonyo ng jersey", "quỷ jersey", "泽西恶魔", "저지 데블", "дьявол из джерси", "شيطان جيرسي"),
    ("SIGHTED OVER THE PINES", "avistado sobre os pinheiros", "avistado sobre los pinos", "aperçu au-dessus des pins", "namataan sa ibabaw ng mga pino",
     "xuất hiện trên rừng thông", "现身松林上空", "소나무 숲 위에서 목격", "замечен над соснами", "شوهد فوق أشجار الصنوبر"),
    ("Witnesses swear to hoofed beast with wings", "Testemunhas juram ter visto fera de cascos e asas", "Testigos juran haber visto una bestia con pezuñas y alas",
     "Des témoins jurent avoir vu une bête à sabots et à ailes", "Sumusumpa ang mga saksi sa halimaw na may kuko at pakpak",
     "Nhân chứng thề đã thấy quái vật có móng guốc và cánh", "目击者发誓看到长着翅膀的有蹄怪兽", "목격자들, 날개 달린 발굽 괴수를 봤다고 맹세",
     "Очевидцы клянутся: зверь с копытами и крыльями", "شهود يقسمون إنهم رأوا وحشًا بحوافر وأجنحة"),
])
TITLE = {"dracula": ["DRACULA"], "the-headless-horseman": ["THE HEADLESS", "HORSEMAN"], "the-masque-of-the-red-death": ["THE MASQUE OF THE", "RED DEATH"],
         "the-call-of-cthulhu": ["THE CALL OF", "CTHULHU"], "the-fall-of-the-house-of-usher": ["THE FALL OF THE", "HOUSE OF USHER"],
         "the-jersey-devil": ["JERSEY DEVIL"]}

# ---- the designs behind "See more" (The Invisible Man stays English: its three words sit side by side at fixed places)
more(T, """
LOUDER! | MAIS ALTO! | ¡MÁS FUERTE! | PLUS FORT ! | MAS MALAKAS! | TO HƠN NỮA! | 更响了！ | 더 크게! | ГРОМЧЕ! | أعلى!
THE TELL-TALE HEART · POE · 1843 | O CORAÇÃO DELATOR · POE · 1843 | EL CORAZÓN DELATOR · POE · 1843 | LE CŒUR RÉVÉLATEUR · POE · 1843 | ANG PUSONG NAGSUMBONG · POE · 1843 | TRÁI TIM MÁCH TỘI · POE · 1843 | 泄密的心 · 爱伦·坡 · 1843 | 고자질하는 심장 · 포 · 1843 | СЕРДЦЕ-ОБЛИЧИТЕЛЬ · ПО · 1843 | القلب الواشي · بو · 1843
Dr Jekyll & Mr Hyde | O Médico e o Monstro | Dr. Jekyll y Mr. Hyde | Dr Jekyll et Mr Hyde | Dr Jekyll at Mr Hyde | Bác sĩ Jekyll và ông Hyde | 化身博士 | 지킬 박사와 하이드 | Доктор Джекил и мистер Хайд | الدكتور جيكل والسيد هايد
R. L. STEVENSON · LONDON · 1886 | R. L. STEVENSON · LONDRES · 1886 | R. L. STEVENSON · LONDRES · 1886 | R. L. STEVENSON · LONDRES · 1886 | R. L. STEVENSON · LONDON · 1886 | R. L. STEVENSON · LUÂN ĐÔN · 1886 | 史蒂文森 · 伦敦 · 1886 | R. L. 스티븐슨 · 런던 · 1886 | Р. Л. СТИВЕНСОН · ЛОНДОН · 1886 | ر. ل. ستيفنسون · لندن · 1886
ONE DOSE ONLY | APENAS UMA DOSE | SOLO UNA DOSIS | UNE SEULE DOSE | ISANG DOSE LAMANG | CHỈ MỘT LIỀU | 仅限一剂 | 단 1회 복용 | ТОЛЬКО ОДНА ДОЗА | جرعة واحدة فقط
THE BANSHEE | A BANSHEE | LA BANSHEE | LA BANSHEE | ANG BANSHEE | BANSHEE | 报丧女妖 | 밴시 | БАНШИ | البانشي
Bean Sí · Irish folklore | Bean Sí · folclore irlandês | Bean Sí · folclore irlandés | Bean Sí · folklore irlandais | Bean Sí · alamat ng Ireland | Bean Sí · dân gian Ireland | Bean Sí · 爱尔兰民间传说 | Bean Sí · 아일랜드 민담 | Bean Sí · ирландский фольклор | بين سي · فولكلور أيرلندي
IF YOU HEAR HER KEEN, GO HOME | SE OUVIR O LAMENTO DELA, VÁ PARA CASA | SI LA OYES LAMENTARSE, VETE A CASA | SI TU L'ENTENDS GÉMIR, RENTRE CHEZ TOI | KAPAG NARINIG MO ANG PANAGHOY NIYA, UMUWI KA | NẾU NGHE BÀ ẤY KHÓC, HÃY VỀ NHÀ | 若听见她哀号，快回家 | 그녀의 곡소리가 들리면 집으로 가라 | УСЛЫШИШЬ ЕЁ ПЛАЧ — ИДИ ДОМОЙ | إن سمعت نحيبها فعُد إلى البيت
Double, double | Dobra, dobra, | Dobla, dobla, | Double, double, | Doble, doble, | Gấp đôi, gấp đôi, | 加倍，加倍， | 두 배로, 두 배로, | Пламя, пляши, | ضاعِف، ضاعِف
toil and trouble | labuta e confusão | trabajo y pena | peine et trouble | pagod at gulo | nhọc nhằn tai ương | 辛劳和麻烦 | 수고와 고난을 | котёл, кипи | التعب والمتاعب
MACBETH · 1606 | MACBETH · 1606 | MACBETH · 1606 | MACBETH · 1606 | MACBETH · 1606 | MACBETH · 1606 | 麦克白 · 1606 | 맥베스 · 1606 | МАКБЕТ · 1606 | ماكبث · 1606
THE PHANTOM | O FANTASMA | EL FANTASMA | LE FANTÔME | ANG MULTO | BÓNG MA | 歌剧魅影 | 오페라의 유령 | ПРИЗРАК | شبح الأوبرا
of the Opera | da Ópera | de la Ópera | de l'Opéra | ng Opera | nhà hát | | | Оперы | 
GASTON LEROUX · 1910 | GASTON LEROUX · 1910 | GASTON LEROUX · 1910 | GASTON LEROUX · 1910 | GASTON LEROUX · 1910 | GASTON LEROUX · 1910 | 加斯东·勒鲁 · 1910 | 가스통 르루 · 1910 | ГАСТОН ЛЕРУ · 1910 | غاستون لورو · 1910
THE PICTURE OF | O RETRATO DE | EL RETRATO DE | LE PORTRAIT DE | ANG LARAWAN NI | BỨC CHÂN DUNG | 道林·格雷的 | 도리안 그레이의 | ПОРТРЕТ | صورة
DorianGray | Dorian Gray | Dorian Gray | Dorian Gray | Dorian Gray | Dorian Gray | 画像 | 초상 | Дориана Грея | دوريان غراي
OSCAR WILDE · 1890 | OSCAR WILDE · 1890 | OSCAR WILDE · 1890 | OSCAR WILDE · 1890 | OSCAR WILDE · 1890 | OSCAR WILDE · 1890 | 奥斯卡·王尔德 · 1890 | 오스카 와일드 · 1890 | ОСКАР УАЙЛЬД · 1890 | أوسكار وايلد · 1890
FOR SALE | À VENDA | SE VENDE | À VENDRE | IBINEBENTA | CẦN BÁN | 出售 | 매물 | ПРОДАЁТСЯ | للبيع
AGAIN | DE NOVO | OTRA VEZ | ENCORE | MULI | LẦN NỮA | 又一次 | 또다시 | СНОВА | مجددًا
THE HOUSE | A CASA | LA CASA | LA MAISON | ANG BAHAY | NGÔI NHÀ | 那栋房子 | 그 집 | ДОМ | البيت على التلّ
on the hill | na colina | en la colina | sur la colline | sa burol | trên đồi | 在山上 | 언덕 위 | на холме | 
VACANT SINCE 1888 | VAZIA DESDE 1888 | VACÍA DESDE 1888 | VIDE DEPUIS 1888 | BAKANTE MULA 1888 | BỎ TRỐNG TỪ 1888 | 自1888年空置 | 1888년부터 빈집 | ПУСТУЕТ С 1888 | خالٍ منذ 1888
The Monkey’s Paw | A Pata do Macaco | La pata de mono | La Patte de singe | Ang Paa ng Unggoy | Bàn tay khỉ | 猴爪 | 원숭이 손 | Обезьянья лапа | مخلب القرد
Three wishes. Choose carefully. | Três desejos. Escolha bem. | Tres deseos. Elige bien. | Trois vœux. Choisis bien. | Tatlong hiling. Pumili nang maingat. | Ba điều ước. Hãy chọn kỹ. | 三个愿望。慎重选择。 | 소원 세 가지. 신중히 고르세요. | Три желания. Выбирай осторожно. | ثلاث أمنيات. اختر بحذر.
W. W. JACOBS · 1902 | W. W. JACOBS · 1902 | W. W. JACOBS · 1902 | W. W. JACOBS · 1902 | W. W. JACOBS · 1902 | W. W. JACOBS · 1902 | W.W.雅各布斯 · 1902 | W. W. 제이콥스 · 1902 | У. У. ДЖЕЙКОБС · 1902 | و. و. جاكوبس · 1902
THE CURSED TOMB | A TUMBA AMALDIÇOADA | LA TUMBA MALDITA | LE TOMBEAU MAUDIT | ANG ISINUMPANG LIBINGAN | NGÔI MỘ BỊ NGUYỀN | 被诅咒的陵墓 | 저주받은 무덤 | ПРОКЛЯТАЯ ГРОБНИЦА | المقبرة الملعونة
WHO OPENS IT · WAKES HIM | QUEM A ABRE · O DESPERTA | QUIEN LA ABRE · LO DESPIERTA | QUI L'OUVRE · LE RÉVEILLE | ANG MAGBUKAS · GIGISING SA KANYA | AI MỞ RA · SẼ ĐÁNH THỨC NGÀI | 开启者 · 将唤醒他 | 여는 자 · 그를 깨우리라 | КТО ОТКРОЕТ · ТОТ РАЗБУДИТ | من يفتحها · يوقظه
Valley of the Kings · 1922 | Vale dos Reis · 1922 | Valle de los Reyes · 1922 | Vallée des Rois · 1922 | Lambak ng mga Hari · 1922 | Thung lũng các vị vua · 1922 | 帝王谷 · 1922 | 왕가의 계곡 · 1922 | Долина царей · 1922 | وادي الملوك · 1922
Will-o’-the-Wisp | Fogo-fátuo | Fuego fatuo | Feu follet | Santelmo | Ma trơi | 鬼火 | 도깨비불 | Блуждающий огонёк | النار الطائشة
ENGLISH FOLKLORE | FOLCLORE INGLÊS | FOLCLORE INGLÉS | FOLKLORE ANGLAIS | ALAMAT NG INGLATERA | DÂN GIAN NƯỚC ANH | 英国民间传说 | 영국 민담 | АНГЛИЙСКИЙ ФОЛЬКЛОР | فولكلور إنجليزي
Never follow the lights. | Nunca siga as luzes. | Nunca sigas las luces. | Ne suis jamais les lumières. | Huwag sundan ang mga ilaw. | Đừng bao giờ đi theo ánh sáng. | 千万别跟着光走。 | 절대 불빛을 따라가지 마. | Никогда не иди за огнями. | لا تتبع الأضواء أبدًا.
THE WEEPING WOMAN · MEXICAN FOLKLORE | A MULHER QUE CHORA · FOLCLORE MEXICANO | LA MUJER QUE LLORA · LEYENDA MEXICANA | LA FEMME QUI PLEURE · FOLKLORE MEXICAIN | ANG BABAENG LUMULUHA · ALAMAT NG MEXICO | NGƯỜI ĐÀN BÀ KHÓC · TRUYỀN THUYẾT MEXICO | 哭泣的女人 · 墨西哥传说 | 우는 여인 · 멕시코 전설 | ПЛАЧУЩАЯ ЖЕНЩИНА · МЕКСИКАНСКИЙ ФОЛЬКЛОР | المرأة الباكية · فولكلور مكسيكي
EDGAR ALLAN POE · 1842 | EDGAR ALLAN POE · 1842 | EDGAR ALLAN POE · 1842 | EDGAR ALLAN POE · 1842 | EDGAR ALLAN POE · 1842 | EDGAR ALLAN POE · 1842 | 埃德加·爱伦·坡 · 1842 | 에드거 앨런 포 · 1842 | ЭДГАР АЛЛАН ПО · 1842 | إدغار آلان بو · 1842
THE PIT AND THE PENDULUM | O POÇO E O PÊNDULO | EL POZO Y EL PÉNDULO | LE PUITS ET LE PENDULE | ANG HUKAY AT ANG PENDULO | HỐ SÂU VÀ CON LẮC | 陷坑与钟摆 | 함정과 진자 | КОЛОДЕЦ И МАЯТНИК | الحفرة والبندول
THE HOUND | O CÃO | EL SABUESO | LE CHIEN | ANG ASO | CON CHÓ SĂN | 巴斯克维尔的 | 바스커빌가의 | СОБАКА | كلب
of the Baskervilles | dos Baskerville | de los Baskerville | des Baskerville | ng mga Baskerville | nhà Baskerville | 猎犬 | 개 | Баскервилей | آل باسكرفيل
ARTHUR CONAN DOYLE · 1902 | ARTHUR CONAN DOYLE · 1902 | ARTHUR CONAN DOYLE · 1902 | ARTHUR CONAN DOYLE · 1902 | ARTHUR CONAN DOYLE · 1902 | ARTHUR CONAN DOYLE · 1902 | 阿瑟·柯南·道尔 · 1902 | 아서 코난 도일 · 1902 | АРТУР КОНАН ДОЙЛ · 1902 | آرثر كونان دويل · 1902
Frankenstein | Frankenstein | Frankenstein | Frankenstein | Frankenstein | Frankenstein | 弗兰肯斯坦 | 프랑켄슈타인 | Франкенштейн | فرانكنشتاين
or, The Modern Prometheus | ou o Prometeu Moderno | o el moderno Prometeo | ou le Prométhée moderne | o, ang Makabagong Prometheus | hay Prometheus hiện đại | 或现代普罗米修斯 | 또는 현대의 프로메테우스 | или Современный Прометей | أو بروميثيوس الحديث
MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | MARY SHELLEY · 1818 | 玛丽·雪莱 · 1818 | 메리 셸리 · 1818 | МЭРИ ШЕЛЛИ · 1818 | ماري شيلي · 1818
THE GRAVEYARD | O SINO | LA CAMPANA | LA CLOCHE | ANG KAMPANA | CHUÔNG | 墓地 | 묘지의 | КЛАДБИЩЕНСКИЙ | جرس
BELL | DO CEMITÉRIO | DEL CEMENTERIO | DU CIMETIÈRE | NG SEMENTERYO | NGHĨA ĐỊA | 之钟 | 종 | КОЛОКОЛ | المقبرة
It rang once, at midnight. | Tocou uma vez, à meia-noite. | Sonó una vez, a medianoche. | Elle a sonné une fois, à minuit. | Tumunog ito minsan, sa hatinggabi. | Nó ngân một lần, lúc nửa đêm. | 午夜时分，它响了一声。 | 자정에 한 번 울렸다. | Он прозвонил однажды, в полночь. | دقّ مرة واحدة عند منتصف الليل.
TheDemeter | O Deméter | El Deméter | Le Déméter | Ang Demeter | Tàu Demeter | 德墨忒尔号 | 데메테르호 | Деметра | الديميتر
LOG OF A RUSSIAN SCHOONER · WHITBY | DIÁRIO DE BORDO DE UMA ESCUNA RUSSA · WHITBY | BITÁCORA DE UNA GOLETA RUSA · WHITBY | JOURNAL DE BORD D'UNE GOÉLETTE RUSSE · WHITBY | TALAAN NG ISANG BARKONG RUSO · WHITBY | NHẬT KÝ TÀU BUỒM NGA · WHITBY | 俄国纵帆船航海日志 · 惠特比 | 러시아 스쿠너선 항해 일지 · 휘트비 | БОРТОВОЙ ЖУРНАЛ РУССКОЙ ШХУНЫ · УИТБИ | سجل سفينة روسية · ويتبي
DRACULA · BRAM STOKER · 1897 | DRÁCULA · BRAM STOKER · 1897 | DRÁCULA · BRAM STOKER · 1897 | DRACULA · BRAM STOKER · 1897 | DRACULA · BRAM STOKER · 1897 | DRACULA · BRAM STOKER · 1897 | 德古拉 · 布莱姆·斯托克 · 1897 | 드라큘라 · 브램 스토커 · 1897 | ДРАКУЛА · БРЭМ СТОКЕР · 1897 | دراكولا · برام ستوكر · 1897
THE WEREWOLF | O LOBISOMEM | EL HOMBRE LOBO | LE LOUP-GAROU | ANG TAONG-LOBO | NGƯỜI SÓI | 狼人 | 늑대인간 | ОБОРОТЕНЬ | المستذئب
Don’t follow the tracks. | Não siga as pegadas. | No sigas las huellas. | Ne suis pas les traces. | Huwag sundan ang mga bakas. | Đừng lần theo dấu chân. | 别跟着足迹走。 | 발자국을 따라가지 마. | Не иди по следам. | لا تتبع الآثار.
THE SIGNAL-MAN | O SINALEIRO | EL GUARDAVÍA | LE SIGNALEUR | ANG TAGAPAGSENYAS | NGƯỜI GÁC TÍN HIỆU | 信号员 | 신호원 | СИГНАЛЬЩИК | عامل الإشارة
CHARLES DICKENS · 1866 | CHARLES DICKENS · 1866 | CHARLES DICKENS · 1866 | CHARLES DICKENS · 1866 | CHARLES DICKENS · 1866 | CHARLES DICKENS · 1866 | 查尔斯·狄更斯 · 1866 | 찰스 디킨스 · 1866 | ЧАРЛЬЗ ДИККЕНС · 1866 | تشارلز ديكنز · 1866
“Halloa! Below there!” | “Olá! Aí embaixo!” | “¡Eh! ¡Ahí abajo!” | “Ohé ! Là en bas !” | “Hoy! Ikaw diyan sa ibaba!” | “Này! Dưới đó!” | “喂！下面的人！” | “어이! 거기 아래!” | “Эй! Там, внизу!” | مرحبًا! أنت هناك في الأسفل!
The Turn of the Screw | A Volta do Parafuso | Otra vuelta de tuerca | Le Tour d'écrou | Ang Pihit ng Turnilyo | Vòng xoáy ốc | 螺丝在拧紧 | 나사의 회전 | Поворот винта | دورة اللولب
HENRY JAMES · 1898 | HENRY JAMES · 1898 | HENRY JAMES · 1898 | HENRY JAMES · 1898 | HENRY JAMES · 1898 | HENRY JAMES · 1898 | 亨利·詹姆斯 · 1898 | 헨리 제임스 · 1898 | ГЕНРИ ДЖЕЙМС · 1898 | هنري جيمس · 1898
No. 1 | Nº 1 | N.º 1 | N° 1 | Blg. 1 | Số 1 | 第1期 | 제1호 | № 1 | العدد 1
ONE PENNY | UM PENNY | UN PENIQUE | UN PENNY | ISANG PENNY | MỘT XU | 一便士 | 1페니 | ОДИН ПЕННИ | بنس واحد
THE TERROR OF LONDON | O TERROR DE LONDRES | EL TERROR DE LONDRES | LA TERREUR DE LONDRES | ANG KILABOT NG LONDON | NỖI KINH HOÀNG LUÂN ĐÔN | 伦敦的恐怖 | 런던의 공포 | УЖАС ЛОНДОНА | رعب لندن
Spring-Heeled Jack | Jack Salta-Molas | Jack el Saltarín | Jack Talons-à-Ressort | Spring-Heeled Jack | Jack gót lò xo | 弹簧腿杰克 | 스프링힐 잭 | Джек-Прыгун | جاك ذو الكعب النابض
A PENNY DREADFUL · 1838 | UM FOLHETIM DE TERROR · 1838 | UN FOLLETÍN DE TERROR · 1838 | UN FEUILLETON D'ÉPOUVANTE · 1838 | ISANG PENNY DREADFUL · 1838 | TRUYỆN KINH DỊ MỘT XU · 1838 | 廉价恐怖小说 · 1838 | 싸구려 공포 소설 · 1838 | ГРОШОВЫЙ УЖАСТИК · 1838 | رواية رعب رخيصة · 1838
""")


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
the-tell-tale-heart | O coração delator | El corazón delator | Le cœur révélateur | Ang pusong nagsusumbong | Trái tim mách tội | 泄密的心 | 고자질하는 심장 | Сердце-обличитель | القلب الواشي
the-picture-of-dorian-gray | O retrato de Dorian Gray | El retrato de Dorian Gray | Le portrait de Dorian Gray | Ang larawan ni Dorian Gray | Bức chân dung của Dorian Gray | 道林·格雷的画像 | 도리언 그레이의 초상 | Портрет Дориана Грея | صورة دوريان غراي
the-house-on-the-hill | A casa na colina | La casa en la colina | La maison sur la colline | Ang bahay sa burol | Ngôi nhà trên đồi | 山丘上的房子 | 언덕 위의 집 | Дом на холме | المنزل على التل
the-hound-of-the-baskervilles | O cão dos Baskerville | El sabueso de los Baskerville | Le chien des Baskerville | Ang aso ng mga Baskerville | Con chó săn của dòng họ Baskerville | 巴斯克维尔的猎犬 | 바스커빌가의 개 | Собака Баскервилей | كلب آل باسكرفيل
""")
