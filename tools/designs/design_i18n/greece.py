"""Greece: the Greek stays; the English lines are in each language."""
from design_i18n import make, more

T = make([
    ("KEEP THE EVIL EYE AWAY", "afasta o mau-olhado", "aleja el mal de ojo", "éloigne le mauvais œil", "ilayo ang usog", "xua đuổi mắt quỷ", "驱走邪眼",
     "악마의 눈을 쫓아내", "прочь сглаз", "أبعد العين الحاسدة"),
    ("HER KITCHEN, HER RULES", "a cozinha dela, as regras dela", "su cocina, sus reglas", "sa cuisine, ses règles", "kusina niya, patakaran niya",
     "bếp của bà, luật của bà", "她的厨房她做主", "할머니 부엌, 할머니 규칙", "её кухня — её правила", "مطبخها، قواعدها"),
    ("OIA · AT SUNSET", "oia · ao pôr do sol", "oia · al atardecer", "oia · au coucher du soleil", "oia · sa paglubog ng araw", "oia · lúc hoàng hôn", "伊亚 · 日落时分",
     "이아 · 해 질 녘", "ия · на закате", "أويا · عند الغروب"),
    ("the Greek word with no translation", "a palavra grega sem tradução", "la palabra griega sin traducción", "le mot grec intraduisible",
     "ang salitang Griyego na walang salin", "từ Hy Lạp không thể dịch", "无法翻译的希腊词", "번역할 수 없는 그리스어", "греческое слово без перевода",
     "الكلمة اليونانية التي لا تُترجم"),
    ("STRAIGHT FROM YIAYIA'S OVEN", "direto do forno da yiayia", "recién salida del horno de la yiayia", "tout droit du four de yiayia",
     "diretso mula sa oven ni yiayia", "nóng hổi từ lò của bà", "奶奶烤箱刚出炉", "할머니 오븐에서 막 나온", "прямо из бабушкиной печи", "طازجة من فرن الجدة"),
    ("a spoon sweet and a glass of cold water", "um doce de colher e um copo de água fresca", "un dulce de cuchara y un vaso de agua fría",
     "une confiture à la cuillère et un verre d'eau fraîche", "isang kutsarang matamis at isang basong malamig na tubig", "một thìa mứt và một ly nước mát",
     "一勺甜果酱和一杯凉水", "숟가락 디저트와 시원한 물 한 잔", "ложка варенья и стакан холодной воды", "ملعقة حلوى وكوب ماء بارد"),
    ("TO OUR HEALTH", "à nossa saúde", "a nuestra salud", "à notre santé", "para sa ating kalusugan", "vì sức khỏe chúng ta", "为我们的健康干杯",
     "우리의 건강을 위해", "за наше здоровье", "في صحتنا"),
    ("one Greek coffee, medium sweet, please", "um café grego, meio doce, por favor", "un café griego, medio dulce, por favor",
     "un café grec, moyennement sucré, s'il vous plaît", "isang Greek coffee, katamtamang tamis, pakiusap", "một cà phê Hy Lạp, ngọt vừa, làm ơn",
     "一杯希腊咖啡，半糖，谢谢", "그리스 커피 한 잔, 적당히 달게요", "один греческий кофе, средней сладости, пожалуйста", "قهوة يونانية واحدة، وسط، من فضلك"),
    ("my love", "meu amor", "mi amor", "mon amour", "mahal ko", "tình yêu của tôi", "我的爱", "내 사랑", "любовь моя", "حبي"),
])

# ---- the designs behind "See more" (the Greek stays)
more(T, """
Christ is risen! | Cristo ressuscitou! | ¡Cristo ha resucitado! | Christ est ressuscité ! | Si Kristo ay nabuhay! | Chúa đã sống lại! | 基督复活了！ | 그리스도께서 부활하셨다! | Христос воскресе! | المسيح قام!
SLOWLY, SLOWLY | DEVAGAR, DEVAGAR | DESPACIO, DESPACIO | DOUCEMENT, DOUCEMENT | DAHAN-DAHAN | TỪ TỪ THÔI | 慢慢来 | 천천히, 천천히 | ПОТИХОНЬКУ | رويدًا رويدًا
ATHENS · THE PARTHENON AT DAWN | ATENAS · O PARTENON AO AMANHECER | ATENAS · EL PARTENÓN AL AMANECER | ATHÈNES · LE PARTHÉNON À L'AUBE | ATHENS · ANG PARTHENON SA BUKANG-LIWAYWAY | ATHENS · ĐỀN PARTHENON LÚC BÌNH MINH | 雅典 · 黎明时的帕特农神庙 | 아테네 · 새벽의 파르테논 | АФИНЫ · ПАРФЕНОН НА РАССВЕТЕ | أثينا · البارثينون عند الفجر
TAVLI, KOMBOLOI AND STORIES | GAMÃO, KOMBOLOI E HISTÓRIAS | TAVLI, KOMBOLOI E HISTORIAS | TAVLI, KOMBOLOÏ ET HISTOIRES | TAVLI, KOMBOLOI AT MGA KUWENTO | CỜ TAVLI, CHUỖI HẠT & CHUYỆN KỂ | 双陆棋、念珠和故事 | 타블리, 콤볼로이, 그리고 이야기 | НАРДЫ, ЧЁТКИ И ИСТОРИИ | الطاولة والمسبحة والحكايات
THE JOY THAT | A ALEGRIA QUE | LA ALEGRÍA QUE | LA JOIE QUI | ANG SAYANG | NIỀM VUI | 让你想跳舞的 | 춤추게 만드는 | РАДОСТЬ, | الفرح الذي
MAKES YOU DANCE | FAZ VOCÊ DANÇAR | TE HACE BAILAR | FAIT DANSER | NAGPAPASAYAW SA IYO | KHIẾN BẠN NHẢY MÚA | 那份快乐 | 기쁨 | ЗОВУЩАЯ В ПЛЯС | يجعلك ترقص
HONEY · CINNAMON · WALNUTS | MEL · CANELA · NOZES | MIEL · CANELA · NUECES | MIEL · CANNELLE · NOIX | PULOT · KANELA · WALNUT | MẬT ONG · QUẾ · ÓC CHÓ | 蜂蜜 · 肉桂 · 核桃 | 꿀 · 계피 · 호두 | МЁД · КОРИЦА · ОРЕХИ | عسل · قرفة · جوز
THE FETA GOES ON TOP | O FETA VAI POR CIMA | EL FETA VA ENCIMA | LA FETA SE MET DESSUS | SA IBABAW ANG FETA | PHÔ MAI FETA ĐỂ TRÊN CÙNG | 菲达奶酪放在最上面 | 페타 치즈는 맨 위에 | ФЕТА СВЕРХУ | جبن الفيتا في الأعلى
GOOD MORNING | BOM DIA | BUENOS DÍAS | BONJOUR | MAGANDANG UMAGA | CHÀO BUỔI SÁNG | 早上好 | 좋은 아침 | ДОБРОЕ УТРО | صباح الخير
OLIVE OIL FROM THE VILLAGE | AZEITE DA ALDEIA | ACEITE DE OLIVA DEL PUEBLO | HUILE D'OLIVE DU VILLAGE | LANGIS NG OLIBA MULA SA NAYON | DẦU Ô LIU TỪ LÀNG QUÊ | 村里的橄榄油 | 시골 마을의 올리브유 | ОЛИВКОВОЕ МАСЛО ИЗ ДЕРЕВНИ | زيت زيتون من القرية
LET THE PLATES FLY | QUE OS PRATOS VOEM | QUE VUELEN LOS PLATOS | QUE LES ASSIETTES VOLENT | PALIPARIN ANG MGA PINGGAN | HÃY ĐỂ NHỮNG CHIẾC ĐĨA BAY | 让盘子飞起来 | 접시를 날려라 | ПУСТЬ ЛЕТЯТ ТАРЕЛКИ | لتطر الصحون
MERRY CHRISTMAS | FELIZ NATAL | FELIZ NAVIDAD | JOYEUX NOËL | MALIGAYANG PASKO | GIÁNG SINH VUI VẺ | 圣诞快乐 | 메리 크리스마스 | С РОЖДЕСТВОМ | عيد ميلاد مجيد
THE WINDMILLS OF KATO MILI | OS MOINHOS DE KATO MILI | LOS MOLINOS DE KATO MILI | LES MOULINS DE KATO MILI | ANG MGA WINDMILL NG KATO MILI | NHỮNG CỐI XAY GIÓ KATO MILI | 卡托米利的风车 | 카토 밀리의 풍차 | ВЕТРЯНЫЕ МЕЛЬНИЦЫ КАТО-МИЛИ | طواحين كاتو ميلي
my Greece | minha Grécia | mi Grecia | ma Grèce | aking Gresya | Hy Lạp của tôi | 我的希腊 | 나의 그리스 | моя Греция | يونانيتي
my home, my little home | minha casa, minha casinha | mi casa, mi casita | ma maison, ma petite maison | aking bahay, aking munting bahay | nhà tôi, ngôi nhà nhỏ của tôi | 我的家，我的小家 | 나의 집, 나의 작은 집 | мой дом, мой домик | بيتي، بيتي الصغير
happy name day, many happy returns | feliz dia do santo, muitos anos de vida | feliz santo, y que cumplas muchos más | bonne fête, et encore beaucoup d'autres | maligayang araw ng pangalan, marami pang taon | chúc mừng ngày tên thánh, sống lâu trăm tuổi | 命名日快乐，长命百岁 | 축일 축하해, 오래오래 행복하길 | с именинами, многая лета | عيد اسم سعيد، وعقبال مئة عام
sweet, with milk | doce, com leite | dulce, con leche | sucré, avec du lait | matamis, may gatas | ngọt, có sữa | 加糖加奶 | 달게, 우유 넣어서 | сладкий, с молоком | حلو، مع الحليب
SUMMER IN THE HARBOR | VERÃO NO PORTO | VERANO EN EL PUERTO | L'ÉTÉ AU PORT | TAG-INIT SA DAUNGAN | MÙA HÈ BÊN BẾN CẢNG | 港湾的夏天 | 항구의 여름 | ЛЕТО В ГАВАНИ | الصيف في الميناء
SUSPENDED IN THE AIR | SUSPENSOS NO AR | SUSPENDIDOS EN EL AIRE | SUSPENDUS DANS LES AIRS | NAKABITIN SA HIMPAPAWID | LƠ LỬNG GIỮA KHÔNG TRUNG | 悬浮于空中 | 공중에 떠 있는 | ПАРЯЩИЕ В ВОЗДУХЕ | معلّقة في الهواء
THE CURE FOR EVERYTHING | O REMÉDIO PARA TUDO | LA CURA PARA TODO | LE REMÈDE À TOUT | ANG GAMOT SA LAHAT | PHƯƠNG THUỐC CHỮA MỌI THỨ | 包治百病 | 만병통치약 | ЛЕКАРСТВО ОТ ВСЕГО | علاج لكل شيء
ENJOY YOUR MEAL | BOM APETITE | BUEN PROVECHO | BON APPÉTIT | MASARAP NA KAINAN | CHÚC NGON MIỆNG | 祝你用餐愉快 | 맛있게 드세요 | ПРИЯТНОГО АППЕТИТА | بالهناء والشفاء
one with everything, please | um completo, por favor | uno con todo, por favor | un avec tout, s'il vous plaît | isa, kumpleto, paki | một phần đủ món nhé | 来一份全加的 | 다 넣어서 하나 주세요 | один со всем, пожалуйста | واحد بكل شيء من فضلك
""")
