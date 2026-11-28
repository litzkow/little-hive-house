"""Mythology."""
from design_i18n import make, more

T = make([
    ("MEDUSA", "medusa", "medusa", "méduse", "medusa", "medusa", "美杜莎", "메두사", "медуза", "ميدوسا"),
    ("GREEK · SEEN ONLY IN THE SHIELD", "grega · vista só no escudo", "griega · vista solo en el escudo", "grecque · vue seulement dans le bouclier",
     "griyego · nakikita lang sa kalasag", "hy lạp · chỉ nhìn qua tấm khiên", "希腊 · 只在盾中现身", "그리스 · 방패로만 볼 수 있는",
     "греция · видна лишь в щите", "إغريقية · لا تُرى إلا في الدرع"),
    ("Never meet her eyes.", "Nunca olhe nos olhos dela.", "Nunca la mires a los ojos.", "Ne croise jamais son regard.", "Huwag tumingin sa kanyang mga mata.",
     "Đừng bao giờ nhìn vào mắt nàng.", "千万别与她对视。", "절대 눈을 마주치지 마.", "Не смотри ей в глаза.", "لا تنظر في عينيها أبدًا."),
    ("AZTEC · THE FEATHERED SERPENT", "asteca · a serpente emplumada", "azteca · la serpiente emplumada", "aztèque · le serpent à plumes",
     "aztec · ang ahas na may balahibo", "aztec · rắn có lông vũ", "阿兹特克 · 羽蛇神", "아즈텍 · 깃털 달린 뱀", "ацтеки · пернатый змей", "أزتيكي · الثعبان المريّش"),
    ("He brought maize, books and the calendar", "Trouxe o milho, os livros e o calendário", "Trajo el maíz, los libros y el calendario",
     "Il apporta le maïs, les livres et le calendrier", "Dinala niya ang mais, mga aklat at kalendaryo", "Ngài mang đến ngô, sách và lịch",
     "他带来了玉米、书籍和历法", "옥수수와 책과 달력을 가져다준 신", "Он принёс кукурузу, книги и календарь", "جلب الذرة والكتب والتقويم"),
    ("The Simurgh", "O Simurgh", "El Simurgh", "Le Simurgh", "Ang Simurgh", "Simurgh", "西摩格", "시무르그", "Симург", "السيمرغ"),
    ("PERSIAN · QUEEN OF THE BIRDS", "persa · rainha dos pássaros", "persa · reina de las aves", "perse · reine des oiseaux", "persiano · reyna ng mga ibon",
     "ba tư · nữ hoàng loài chim", "波斯 · 百鸟之王", "페르시아 · 새들의 여왕", "персия · царица птиц", "فارسي · ملكة الطيور"),
    ("MAUI'S FISHHOOK", "o anzol de maui", "el anzuelo de maui", "l'hameçon de maui", "kawit ni maui", "lưỡi câu của maui", "毛伊的鱼钩", "마우이의 낚싯바늘",
     "крючок мауи", "صنارة ماوي"),
    ("POLYNESIAN · FISHER OF ISLANDS", "polinésio · pescador de ilhas", "polinesio · pescador de islas", "polynésien · pêcheur d'îles",
     "polynesian · mangingisda ng mga isla", "polynesia · người câu các hòn đảo", "波利尼西亚 · 钓起岛屿的人", "폴리네시아 · 섬을 낚은 자",
     "полинезия · ловец островов", "بولينيزي · صياد الجزر"),
    ("Its hook still hangs among the stars", "Seu anzol ainda pende entre as estrelas", "Su anzuelo aún cuelga entre las estrellas",
     "Son hameçon brille encore parmi les étoiles", "Nakasabit pa rin ang kawit sa mga bituin", "Lưỡi câu vẫn treo giữa các vì sao", "鱼钩至今仍挂在星空",
     "그 바늘은 아직도 별들 사이에 걸려 있다", "Его крючок до сих пор висит среди звёзд", "ما زالت صنارته معلقة بين النجوم"),
    ("ORPHEUS", "orfeu", "orfeo", "orphée", "orpheus", "orpheus", "俄耳甫斯", "오르페우스", "орфей", "أورفيوس"),
    ("GREEK · AT THE GATES OF HADES", "grego · às portas do hades", "griego · a las puertas del hades", "grec · aux portes des enfers",
     "griyego · sa pinto ng hades", "hy lạp · trước cổng âm phủ", "希腊 · 冥府之门", "그리스 · 하데스의 문 앞에서", "греция · у врат аида", "إغريقي · عند أبواب هاديس"),
    ("Don't look back.", "Não olhe para trás.", "No mires atrás.", "Ne te retourne pas.", "Huwag lumingon.", "Đừng ngoảnh lại.", "不要回头。", "뒤돌아보지 마.",
     "Не оглядывайся.", "لا تنظر خلفك."),
    ("The Labyrinth", "O Labirinto", "El Laberinto", "Le Labyrinthe", "Ang Labirinto", "Mê cung", "迷宫", "미궁", "Лабиринт", "المتاهة"),
    ("GREEK · FOLLOW ARIADNE'S THREAD", "grego · siga o fio de ariadne", "griego · sigue el hilo de ariadna", "grec · suis le fil d'ariane",
     "griyego · sundan ang sinulid ni ariadne", "hy lạp · hãy theo sợi chỉ của ariadne", "希腊 · 循着阿里阿德涅之线", "그리스 · 아리아드네의 실을 따라",
     "греция · иди за нитью ариадны", "إغريقي · اتبع خيط أريادني"),
    ("GILGAMESH", "gilgamesh", "gilgamesh", "gilgamesh", "gilgamesh", "gilgamesh", "吉尔伽美什", "길가메시", "гильгамеш", "جلجامش"),
    ("MESOPOTAMIAN · INTO THE CEDARS", "mesopotâmia · rumo aos cedros", "mesopotamia · hacia los cedros", "mésopotamie · vers les cèdres",
     "mesopotamia · patungo sa mga sedro", "lưỡng hà · vào rừng tuyết tùng", "美索不达米亚 · 走进雪松林", "메소포타미아 · 삼나무 숲으로",
     "месопотамия · в кедровый лес", "بلاد الرافدين · إلى غابة الأرز"),
    ("The oldest story ever written", "A história mais antiga já escrita", "La historia más antigua jamás escrita", "La plus vieille histoire jamais écrite",
     "Ang pinakamatandang kuwentong naisulat", "Câu chuyện cổ xưa nhất từng được viết", "人类最古老的成文故事", "인류가 쓴 가장 오래된 이야기",
     "Древнейшая записанная история", "أقدم قصة كُتبت"),
    ("FENRIR", "fenrir", "fenrir", "fenrir", "fenrir", "fenrir", "芬里尔", "펜리르", "фенрир", "فنرير"),
    ("NORSE · BOUND BY A SILKEN RIBBON", "nórdico · preso por uma fita de seda", "nórdico · atado con una cinta de seda", "nordique · lié par un ruban de soie",
     "norse · nakatali sa lasong seda", "bắc âu · bị trói bằng dải lụa", "北欧 · 被丝带束缚", "북유럽 · 비단 끈에 묶인", "скандинавия · скован шёлковой лентой",
     "إسكندنافي · مقيّد بشريط من حرير"),
    ("Woven of a cat's footfall and a mountain's roots", "Tecida com o passo de um gato e as raízes de uma montanha",
     "Tejida con el paso de un gato y las raíces de una montaña", "Tissé du pas d'un chat et des racines d'une montagne",
     "Hinabi mula sa yapak ng pusa at ugat ng bundok", "Dệt từ bước chân mèo và rễ núi", "以猫的脚步声和山的根编织而成", "고양이 발소리와 산의 뿌리로 엮은",
     "Сплетена из шагов кошки и корней гор", "منسوج من وقع خطى قطة وجذور جبل"),
    ("THE PHOENIX", "a fênix", "el fénix", "le phénix", "ang phoenix", "phượng hoàng", "凤凰", "불사조", "феникс", "العنقاء"),
    ("GREEK & EGYPTIAN · REBORN IN FIRE", "grega e egípcia · renasce no fogo", "griega y egipcia · renace en el fuego",
     "grecque et égyptienne · renaît dans le feu", "griyego at ehipsiyo · muling isinilang sa apoy", "hy lạp và ai cập · tái sinh trong lửa",
     "希腊与埃及 · 浴火重生", "그리스와 이집트 · 불 속에서 다시 태어나다", "греция и египет · возрождённый в огне", "إغريقية ومصرية · تولد من جديد في النار"),
])
TITLE = {"medusa": ["MEDUSA"], "the-simurgh": ["The Simurgh"], "mauis-fishhook": ["MAUI'S FISHHOOK"], "orpheus": ["ORPHEUS"],
         "the-labyrinth": ["The Labyrinth"], "gilgamesh": ["GILGAMESH"], "fenrir": ["FENRIR"], "the-phoenix": ["THE PHOENIX"]}

# ---- the designs behind "See more"
more(T, """
Baba Yaga’s Hut | A Cabana de Baba Yaga | La cabaña de Baba Yaga | La Cabane de Baba Yaga | Ang Kubo ni Baba Yaga | Túp lều của Baba Yaga | 芭芭雅嘎的小屋 | 바바 야가의 오두막 | Избушка Бабы-яги | كوخ بابا ياغا
SLAVIC · THE HUT ON HEN’S LEGS | ESLAVO · A CABANA SOBRE PÉS DE GALINHA | ESLAVO · LA CABAÑA CON PATAS DE GALLINA | SLAVE · LA CABANE SUR PATTES DE POULE | SLAVIC · ANG KUBO SA PAA NG MANOK | SLAV · TÚP LỀU CHÂN GÀ | 斯拉夫 · 鸡腿上的小屋 | 슬라브 · 닭다리 위의 오두막 | СЛАВЯНЕ · ИЗБУШКА НА КУРЬИХ НОЖКАХ | سلافية · الكوخ على أرجل الدجاج
“Turn your back to the woods, your face to me.” | “Vire as costas para a floresta e a frente para mim.” | “Da la espalda al bosque y la cara a mí.” | “Tourne le dos à la forêt et la face vers moi.” | “Italikod mo sa gubat, iharap mo sa akin.” | “Quay lưng vào rừng, quay mặt về ta.” | “背朝森林，面朝我。” | “숲에는 등을, 나에게는 얼굴을 돌려라.” | “Стань к лесу задом, ко мне передом.” | أدِر ظهرك للغابة ووجهك إليّ.
THE BOAT OF RA | O BARCO DE RÁ | LA BARCA DE RA | LA BARQUE DE RÊ | ANG BANGKA NI RA | THUYỀN CỦA THẦN RA | 拉神之舟 | 라의 배 | ЛАДЬЯ РА | مركب رع
EGYPTIAN · SAILING THE NIGHT | EGÍPCIO · NAVEGANDO A NOITE | EGIPCIO · NAVEGANDO LA NOCHE | ÉGYPTIEN · LA TRAVERSÉE DE LA NUIT | EHIPSIYO · PAGLALAYAG SA GABI | AI CẬP · VƯỢT QUA ĐÊM TỐI | 埃及 · 夜间航行 | 이집트 · 밤을 항해하다 | ЕГИПЕТ · ПЛАВАНИЕ СКВОЗЬ НОЧЬ | مصري · الإبحار في الليل
Kitsune | Kitsune | Kitsune | Kitsune | Kitsune | Kitsune | 狐狸 | 키쓰네 | Кицунэ | كيتسوني
JAPANESE · THE NINE-TAILED FOX | JAPONÊS · A RAPOSA DE NOVE CAUDAS | JAPONÉS · EL ZORRO DE NUEVE COLAS | JAPONAIS · LE RENARD À NEUF QUEUES | HAPON · ANG SORONG MAY SIYAM NA BUNTOT | NHẬT BẢN · HỒ LY CHÍN ĐUÔI | 日本 · 九尾狐 | 일본 · 구미호 | ЯПОНИЯ · ДЕВЯТИХВОСТАЯ ЛИСА | ياباني · الثعلب ذو الذيول التسعة
A tail for every hundred years of wisdom | Uma cauda a cada cem anos de sabedoria | Una cola por cada cien años de sabiduría | Une queue pour chaque siècle de sagesse | Isang buntot sa bawat sandaang taon ng karunungan | Mỗi trăm năm khôn ngoan thêm một đuôi | 每百年智慧长一尾 | 지혜의 백 년마다 꼬리 하나 | Хвост за каждые сто лет мудрости | ذيل لكل مئة عام من الحكمة
The Golden Fleece | O Velocino de Ouro | El vellocino de oro | La Toison d'or | Ang Gintong Balahibo | Bộ lông cừu vàng | 金羊毛 | 황금 양털 | Золотое руно | الصوف الذهبي
GREEK · GUARDED BY A SLEEPLESS DRAGON | GREGO · GUARDADO POR UM DRAGÃO QUE NÃO DORME | GRIEGO · CUSTODIADO POR UN DRAGÓN INSOMNE | GREC · GARDÉE PAR UN DRAGON QUI NE DORT JAMAIS | GRIYEGO · BANTAY NG DRAGONG HINDI NATUTULOG | HY LẠP · RỒNG KHÔNG NGỦ CANH GIỮ | 希腊 · 由不眠之龙守护 | 그리스 · 잠들지 않는 용이 지키다 | ГРЕЦИЯ · ЕГО СТЕРЕЖЁТ НЕСПЯЩИЙ ДРАКОН | إغريقي · يحرسه تنين لا ينام
POSEIDON | POSEIDON | POSEIDÓN | POSÉIDON | POSEIDON | POSEIDON | 波塞冬 | 포세이돈 | ПОСЕЙДОН | بوسيدون
GREEK · LORD OF THE SEA | GREGO · SENHOR DOS MARES | GRIEGO · SEÑOR DEL MAR | GREC · SEIGNEUR DES MERS | GRIYEGO · PANGINOON NG DAGAT | HY LẠP · CHÚA TỂ BIỂN CẢ | 希腊 · 海洋之王 | 그리스 · 바다의 왕 | ГРЕЦИЯ · ВЛАДЫКА МОРЕЙ | إغريقي · سيد البحار
The Selkie | A Selkie | La selkie | La Selkie | Ang Selkie | Selkie | 海豹精灵 | 셀키 | Селки | السيلكي
SCOTTISH & IRISH · THE SEAL WIFE | ESCOCÊS E IRLANDÊS · A ESPOSA FOCA | ESCOCÉS E IRLANDÉS · LA ESPOSA FOCA | ÉCOSSAIS ET IRLANDAIS · L'ÉPOUSE PHOQUE | SCOTTISH AT IRISH · ANG ASAWANG SEAL | SCOTLAND & IRELAND · NGƯỜI VỢ HẢI CẨU | 苏格兰与爱尔兰 · 海豹妻子 | 스코틀랜드와 아일랜드 · 바다표범 아내 | ШОТЛАНДИЯ И ИРЛАНДИЯ · ЖЕНА-ТЮЛЕНЬ | اسكتلندي وأيرلندي · الزوجة الفقمة
The sea will always call her home. | O mar sempre a chamará de volta. | El mar siempre la llamará a casa. | La mer la rappellera toujours. | Laging tatawagin siya ng dagat pauwi. | Biển cả sẽ luôn gọi nàng về. | 大海永远会召唤她回家。 | 바다는 언제나 그녀를 부를 것이다. | Море всегда позовёт её домой. | سيناديها البحر دائمًا إلى بيتها.
Bifröst | Bifröst | Bifröst | Bifröst | Bifröst | Bifröst | 彩虹桥 | 비프로스트 | Биврёст | بيفروست
NORSE · THE BRIDGE TO ASGARD | NÓRDICO · A PONTE PARA ASGARD | NÓRDICO · EL PUENTE A ASGARD | NORDIQUE · LE PONT VERS ASGARD | NORSE · ANG TULAY PATUNGONG ASGARD | BẮC ÂU · CÂY CẦU ĐẾN ASGARD | 北欧 · 通往阿斯加德之桥 | 북유럽 · 아스가르드로 가는 다리 | СКАНДИНАВИЯ · МОСТ В АСГАРД | إسكندنافي · الجسر إلى أسغارد
Athena’s Owl | A Coruja de Atena | La lechuza de Atenea | La Chouette d'Athéna | Ang Kuwago ni Athena | Cú mèo của Athena | 雅典娜的猫头鹰 | 아테나의 부엉이 | Сова Афины | بومة أثينا
GREEK · WISDOM SEES IN THE DARK | GREGO · A SABEDORIA ENXERGA NO ESCURO | GRIEGO · LA SABIDURÍA VE EN LA OSCURIDAD | GREC · LA SAGESSE VOIT DANS LE NOIR | GRIYEGO · NAKAKAKITA ANG KARUNUNGAN SA DILIM | HY LẠP · TRÍ TUỆ NHÌN THẤU BÓNG TỐI | 希腊 · 智慧在黑暗中看见 | 그리스 · 지혜는 어둠 속에서도 본다 | ГРЕЦИЯ · МУДРОСТЬ ВИДИТ ВО ТЬМЕ | إغريقي · الحكمة ترى في الظلام
Huginn & Muninn | Huginn e Muninn | Huginn y Muninn | Huginn et Muninn | Huginn at Muninn | Huginn & Muninn | 胡金与穆宁 | 후긴과 무닌 | Хугин и Мунин | هوغين ومونين
NORSE · THOUGHT AND MEMORY | NÓRDICO · PENSAMENTO E MEMÓRIA | NÓRDICO · PENSAMIENTO Y MEMORIA | NORDIQUE · PENSÉE ET MÉMOIRE | NORSE · ISIP AT ALAALA | BẮC ÂU · TƯ DUY VÀ KÝ ỨC | 北欧 · 思想与记忆 | 북유럽 · 생각과 기억 | СКАНДИНАВИЯ · МЫСЛЬ И ПАМЯТЬ | إسكندنافي · الفكر والذاكرة
“Every day they fly over the wide world.” | “Todo dia eles voam sobre o vasto mundo.” | “Cada día vuelan sobre el ancho mundo.” | “Chaque jour ils survolent le vaste monde.” | “Araw-araw silang lumilipad sa malawak na mundo.” | “Mỗi ngày chúng bay khắp thế gian rộng lớn.” | “它们每天飞越广阔的世界。” | “날마다 그들은 넓은 세상 위를 날아간다.” | “Каждый день они летают над миром.” | كل يوم يطيران فوق العالم الواسع.
The Dragon’s Pearl | A Pérola do Dragão | La perla del dragón | La Perle du dragon | Ang Perlas ng Dragon | Viên ngọc của rồng | 龙珠 | 용의 여의주 | Жемчужина дракона | لؤلؤة التنين
CHINESE · THE PEARL OF WISDOM | CHINÊS · A PÉROLA DA SABEDORIA | CHINO · LA PERLA DE LA SABIDURÍA | CHINOIS · LA PERLE DE SAGESSE | TSINO · ANG PERLAS NG KARUNUNGAN | TRUNG HOA · VIÊN NGỌC TRÍ TUỆ | 中国 · 智慧之珠 | 중국 · 지혜의 구슬 | КИТАЙ · ЖЕМЧУЖИНА МУДРОСТИ | صيني · لؤلؤة الحكمة
Chase wisdom like the dragon chases the pearl | Busque a sabedoria como o dragão busca a pérola | Persigue la sabiduría como el dragón la perla | Poursuis la sagesse comme le dragon sa perle | Habulin ang karunungan gaya ng dragon sa perlas | Hãy theo đuổi trí tuệ như rồng đuổi ngọc | 追求智慧，如龙逐珠 | 용이 여의주를 쫓듯 지혜를 쫓아라 | Стремись к мудрости, как дракон к жемчужине | اطلب الحكمة كما يطارد التنين اللؤلؤة
PROMETHEUS | PROMETEU | PROMETEO | PROMÉTHÉE | PROMETHEUS | PROMETHEUS | 普罗米修斯 | 프로메테우스 | ПРОМЕТЕЙ | بروميثيوس
GREEK · HE STOLE FIRE FOR US | GREGO · ELE ROUBOU O FOGO POR NÓS | GRIEGO · ROBÓ EL FUEGO POR NOSOTROS | GREC · IL A VOLÉ LE FEU POUR NOUS | GRIYEGO · NAGNAKAW SIYA NG APOY PARA SA ATIN | HY LẠP · NGÀI LẤY TRỘM LỬA CHO TA | 希腊 · 他为我们盗来火种 | 그리스 · 우리를 위해 불을 훔치다 | ГРЕЦИЯ · ОН УКРАЛ ДЛЯ НАС ОГОНЬ | إغريقي · سرق النار من أجلنا
Every hearth | Todo lar | Todo hogar | Chaque foyer | Bawat apuyan | Mọi bếp lửa | 每一处炉火 | 모든 화덕은 | Каждый очаг | كل موقد
began with him. | começou com ele. | empezó con él. | commence avec lui. | ay nagsimula sa kanya. | đều bắt đầu từ ngài. | 都始于他。 | 그에게서 시작되었다. | начался с него. | بدأ معه.
Sleipnir | Sleipnir | Sleipnir | Sleipnir | Sleipnir | Sleipnir | 斯莱普尼尔 | 슬레이프니르 | Слейпнир | سليبنير
NORSE · ODIN’S EIGHT-LEGGED STEED | NÓRDICO · O CAVALO DE OITO PATAS DE ODIN | NÓRDICO · EL CORCEL DE OCHO PATAS DE ODÍN | NORDIQUE · LE COURSIER À HUIT JAMBES D'ODIN | NORSE · ANG WALONG-PAANG KABAYO NI ODIN | BẮC ÂU · CHIẾN MÃ TÁM CHÂN CỦA ODIN | 北欧 · 奥丁的八足神驹 | 북유럽 · 오딘의 여덟 다리 말 | СКАНДИНАВИЯ · ВОСЬМИНОГИЙ КОНЬ ОДИНА | إسكندنافي · جواد أودين ذو الأرجل الثماني
The Sirens | As Sereias | Las sirenas | Les Sirènes | Ang mga Sirena | Những nàng Siren | 塞壬 | 세이렌 | Сирены | الحوريات
GREEK · HOMER, THE ODYSSEY | GREGO · HOMERO, A ODISSEIA | GRIEGO · HOMERO, LA ODISEA | GREC · HOMÈRE, L'ODYSSÉE | GRIYEGO · HOMER, ANG ODISEA | HY LẠP · HOMER, ODYSSEY | 希腊 · 荷马，奥德赛 | 그리스 · 호메로스, 오디세이아 | ГРЕЦИЯ · ГОМЕР, ОДИССЕЯ | إغريقي · هوميروس، الأوديسة
“Bind me fast to the mast.” | “Amarrem-me firme ao mastro.” | “Atadme fuerte al mástil.” | “Attachez-moi solidement au mât.” | “Itali ninyo ako nang mahigpit sa palo.” | “Hãy trói chặt ta vào cột buồm.” | “把我牢牢绑在桅杆上。” | “나를 돛대에 단단히 묶어라.” | “Привяжите меня крепко к мачте.” | اربطوني بإحكام إلى الصاري.
Amaterasu | Amaterasu | Amaterasu | Amaterasu | Amaterasu | Amaterasu | 天照大神 | 아마테라스 | Аматэрасу | أماتيراسو
JAPANESE · THE SUN COMES BACK | JAPONÊS · O SOL VOLTA | JAPONÉS · EL SOL REGRESA | JAPONAIS · LE SOLEIL REVIENT | HAPON · BUMABALIK ANG ARAW | NHẬT BẢN · MẶT TRỜI TRỞ LẠI | 日本 · 太阳归来 | 일본 · 해가 돌아오다 | ЯПОНИЯ · СОЛНЦЕ ВОЗВРАЩАЕТСЯ | ياباني · الشمس تعود
Light always finds its way out. | A luz sempre encontra uma saída. | La luz siempre encuentra la salida. | La lumière trouve toujours son chemin. | Laging nakakahanap ng labasan ang liwanag. | Ánh sáng luôn tìm được lối ra. | 光总会找到出路。 | 빛은 언제나 길을 찾아 나온다. | Свет всегда найдёт выход. | النور يجد طريقه دائمًا.
BASTET | BASTET | BASTET | BASTET | BASTET | BASTET | 巴斯特 | 바스테트 | БАСТЕТ | باستت
EGYPTIAN · GUARDIAN OF THE HOME | EGÍPCIO · GUARDIÃ DO LAR | EGIPCIO · GUARDIANA DEL HOGAR | ÉGYPTIEN · GARDIENNE DU FOYER | EHIPSIYO · TAGAPAG-INGAT NG TAHANAN | AI CẬP · THẦN BẢO HỘ GIA ĐÌNH | 埃及 · 家园守护神 | 이집트 · 집의 수호신 | ЕГИПЕТ · ХРАНИТЕЛЬНИЦА ДОМА | مصري · حارسة البيت
The Sphinx | A Esfinge | La esfinge | Le Sphinx | Ang Sphinx | Tượng Nhân sư | 狮身人面像 | 스핑크스 | Сфинкс | أبو الهول
EGYPTIAN · GUARDIAN OF THE HORIZON | EGÍPCIO · GUARDIÃO DO HORIZONTE | EGIPCIO · GUARDIÁN DEL HORIZONTE | ÉGYPTIEN · GARDIEN DE L'HORIZON | EHIPSIYO · TAGABANTAY NG ABOT-TANAW | AI CẬP · NGƯỜI GÁC CHÂN TRỜI | 埃及 · 地平线的守护者 | 이집트 · 지평선의 수호자 | ЕГИПЕТ · СТРАЖ ГОРИЗОНТА | مصري · حارس الأفق
He has watched the sun rise for 4,500 years. | Ele vê o sol nascer há 4.500 anos. | Lleva 4.500 años viendo salir el sol. | Il regarde le soleil se lever depuis 4 500 ans. | 4,500 taon na niyang pinanonood ang pagsikat ng araw. | Ngài đã ngắm mặt trời mọc suốt 4.500 năm. | 他已看了4500年的日出。 | 그는 4,500년 동안 해돋이를 지켜보았다. | Он встречает рассвет уже 4500 лет. | يراقب شروق الشمس منذ 4500 عام.
The Weighing of the Heart | A Pesagem do Coração | El pesaje del corazón | La Pesée du cœur | Ang Pagtimbang ng Puso | Lễ cân trái tim | 心脏称量 | 심장의 무게 달기 | Взвешивание сердца | وزن القلب
EGYPTIAN · AS LIGHT AS A FEATHER | EGÍPCIO · LEVE COMO UMA PENA | EGIPCIO · LIGERO COMO UNA PLUMA | ÉGYPTIEN · LÉGER COMME UNE PLUME | EHIPSIYO · KASINGGAAN NG BALAHIBO | AI CẬP · NHẸ NHƯ LÔNG VŨ | 埃及 · 轻如羽毛 | 이집트 · 깃털처럼 가볍게 | ЕГИПЕТ · ЛЕГЧЕ ПЕРА | مصري · خفيف كالريشة
The Moon Rabbit | O Coelho da Lua | El conejo de la luna | Le Lapin de la lune | Ang Kuneho sa Buwan | Thỏ Ngọc | 玉兔 | 달토끼 | Лунный заяц | أرنب القمر
CHINESE · POUNDING THE ELIXIR OF LIFE | CHINÊS · PREPARANDO O ELIXIR DA VIDA | CHINO · MOLIENDO EL ELIXIR DE LA VIDA | CHINOIS · IL PILE L'ÉLIXIR DE VIE | TSINO · DINUDURUG ANG ELIKSIR NG BUHAY | TRUNG HOA · GIÃ THUỐC TRƯỜNG SINH | 中国 · 捣制长生药 | 중국 · 불로장생 약을 찧다 | КИТАЙ · ТОЛЧЁТ ЭЛИКСИР ЖИЗНИ | صيني · يدقّ إكسير الحياة
Romulus & Remus | Rômulo e Remo | Rómulo y Remo | Romulus et Rémus | Romulus at Remus | Romulus và Remus | 罗慕路斯与雷穆斯 | 로물루스와 레무스 | Ромул и Рем | رومولوس وريموس
ROMAN · THE SHE-WOLF OF THE TIBER | ROMANO · A LOBA DO TIBRE | ROMANO · LA LOBA DEL TÍBER | ROMAIN · LA LOUVE DU TIBRE | ROMANO · ANG BABAENG LOBO NG TIBER | LA MÃ · CON SÓI CÁI SÔNG TIBER | 罗马 · 台伯河的母狼 | 로마 · 테베레강의 암늑대 | РИМ · ВОЛЧИЦА С ТИБРА | روماني · ذئبة نهر التيبر
Rome began with a mother’s kindness. | Roma começou com a bondade de uma mãe. | Roma empezó con la bondad de una madre. | Rome est née de la bonté d'une mère. | Nagsimula ang Roma sa kabutihan ng isang ina. | Rome khởi đầu từ lòng tốt của một người mẹ. | 罗马始于一位母亲的善意。 | 로마는 한 어머니의 친절에서 시작되었다. | Рим начался с доброты матери. | بدأت روما بحنان أم.
Thor’s Goats | As Cabras de Thor | Las cabras de Thor | Les Chèvres de Thor | Ang mga Kambing ni Thor | Đàn dê của Thor | 索尔的山羊 | 토르의 염소 | Козлы Тора | ماعز ثور
NORSE · TANNGRISNIR & TANNGNJÓSTR | NÓRDICO · TANNGRISNIR E TANNGNJÓSTR | NÓRDICO · TANNGRISNIR Y TANNGNJÓSTR | NORDIQUE · TANNGRISNIR ET TANNGNJÓSTR | NORSE · TANNGRISNIR AT TANNGNJÓSTR | BẮC ÂU · TANNGRISNIR & TANNGNJÓSTR | 北欧 · 坦格里斯尼尔与坦格乔斯特 | 북유럽 · 탕그리스니르와 탕그뇨스트 | СКАНДИНАВИЯ · ТАНГРИСНИР И ТАНГНЬОСТ | إسكندنافي · تانغريسنير وتانغنيوستر
When it thunders, Thor is riding. | Quando troveja, é Thor passando. | Cuando truena, Thor va cabalgando. | Quand il tonne, Thor est en route. | Kapag kumukulog, nakasakay si Thor. | Khi sấm rền, là Thor đang cưỡi xe. | 雷声响起，是索尔在驾车。 | 천둥이 치면 토르가 달리는 것이다. | Когда гремит гром — это едет Тор. | حين يرعد، يكون ثور في رحلته.
The Churning of the Ocean | A Agitação do Oceano | El batido del océano | Le Barattage de l'océan | Ang Paghalo ng Karagatan | Khuấy biển sữa | 搅拌乳海 | 우유 바다 휘젓기 | Пахтанье океана | خضّ المحيط
HINDU · SAMUDRA MANTHAN | HINDU · SAMUDRA MANTHAN | HINDÚ · SAMUDRA MANTHAN | HINDOU · SAMUDRA MANTHAN | HINDU · SAMUDRA MANTHAN | ẤN ĐỘ GIÁO · SAMUDRA MANTHAN | 印度教 · 萨穆德拉·曼坦 | 힌두 · 사무드라 만탄 | ИНДУИЗМ · САМУДРА-МАНТХАНА | هندوسي · سامودرا مانثان
From the churning came the nectar of life | Da agitação veio o néctar da vida | Del batido nació el néctar de la vida | Du barattage naquit le nectar de vie | Mula sa paghalo nagmula ang nektar ng buhay | Từ biển khuấy sinh ra cam lồ trường sinh | 搅海得来生命甘露 | 휘저은 바다에서 생명의 감로가 나왔다 | Из пахтанья родился нектар жизни | ومن الخضّ خرج رحيق الحياة
""")
