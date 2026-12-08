"""Birth Flowers."""
from design_i18n import make, more

T = make([
    ("January", "Janeiro", "Enero", "Janvier", "Enero", "Tháng Một", "一月", "1월", "Январь", "يناير"),
    ("February", "Fevereiro", "Febrero", "Février", "Pebrero", "Tháng Hai", "二月", "2월", "Февраль", "فبراير"),
    ("March", "Março", "Marzo", "Mars", "Marso", "Tháng Ba", "三月", "3월", "Март", "مارس"),
    ("April", "Abril", "Abril", "Avril", "Abril", "Tháng Tư", "四月", "4월", "Апрель", "أبريل"),
    ("May", "Maio", "Mayo", "Mai", "Mayo", "Tháng Năm", "五月", "5월", "Май", "مايو"),
    ("June", "Junho", "Junio", "Juin", "Hunyo", "Tháng Sáu", "六月", "6월", "Июнь", "يونيو"),
    ("July", "Julho", "Julio", "Juillet", "Hulyo", "Tháng Bảy", "七月", "7월", "Июль", "يوليو"),
    ("August", "Agosto", "Agosto", "Août", "Agosto", "Tháng Tám", "八月", "8월", "Август", "أغسطس"),
    ("September", "Setembro", "Septiembre", "Septembre", "Setyembre", "Tháng Chín", "九月", "9월", "Сентябрь", "سبتمبر"),
    ("CARNATION", "cravo", "clavel", "œillet", "carnation", "cẩm chướng", "康乃馨", "카네이션", "гвоздика", "القرنفل"),
    ("VIOLET", "violeta", "violeta", "violette", "violeta", "hoa violet", "紫罗兰", "제비꽃", "фиалка", "البنفسج"),
    ("DAFFODIL", "narciso", "narciso", "jonquille", "daffodil", "thủy tiên", "水仙", "수선화", "нарцисс", "النرجس"),
    ("DAISY", "margarida", "margarita", "marguerite", "daisy", "cúc dại", "雏菊", "데이지", "ромашка", "الأقحوان"),
    ("LILY OF THE VALLEY", "lírio-do-vale", "lirio de los valles", "muguet", "lily of the valley", "linh lan", "铃兰", "은방울꽃", "ландыш", "زنبق الوادي"),
    ("ROSE", "rosa", "rosa", "rose", "rosas", "hoa hồng", "玫瑰", "장미", "роза", "الورد"),
    ("LARKSPUR", "esporinha", "espuela de caballero", "pied-d'alouette", "larkspur", "phi yến", "飞燕草", "참제비고깔", "дельфиниум", "العائق"),
    ("POPPY", "papoula", "amapola", "coquelicot", "poppy", "anh túc", "罂粟花", "양귀비", "мак", "شقائق النعمان"),
    ("ASTER", "áster", "áster", "aster", "aster", "cúc tây", "紫菀", "과꽃", "астра", "النجمية"),
])
TITLE = {s: [s.split("-")[0].title(), s.split("-", 1)[1].replace("-", " ").upper()] for s in
         ["january-carnation", "february-violet", "march-daffodil", "april-daisy", "may-lily-of-the-valley", "june-rose", "july-larkspur",
          "august-poppy", "september-aster"]}

more(T, """
October | Outubro | Octubre | Octobre | Oktubre | Tháng Mười | 十月 | 10월 | Октябрь | أكتوبر
COSMOS | cosmos | cosmos | cosmos | cosmos | cúc vạn thọ tây | 秋英 | 코스모스 | космея | كوزموس
November | Novembro | Noviembre | Novembre | Nobyembre | Tháng Mười Một | 十一月 | 11월 | Ноябрь | نوفمبر
CHRYSANTHEMUM | crisântemo | crisantemo | chrysanthème | krisantemo | hoa cúc | 菊花 | 국화 | хризантема | أقحوان
December | Dezembro | Diciembre | Décembre | Disyembre | Tháng Mười Hai | 十二月 | 12월 | Декабрь | ديسمبر
HOLLY | azevinho | acebo | houx | holly | nhựa ruồi | 冬青 | 호랑가시나무 | падуб | البهشية
""")


# the designs' names in each language (Dec 2026): the name made from the drawn lines came out cut or word for word
from design_i18n import names as _names  # noqa: E402
NAMES = _names("""
may-lily-of-the-valley | Maio, lírio-do-vale | Mayo, lirio de los valles | Mai, muguet | Mayo, liryo ng lambak | Tháng Năm, hoa linh lan | 五月·铃兰 | 5월, 은방울꽃 | Май, ландыш | مايو، زنبق الوادي
october-cosmos | Outubro, cosmos | Octubre, cosmos | Octobre, cosmos | Oktubre, cosmos | Tháng Mười, hoa cánh bướm | 十月·波斯菊 | 10월, 코스모스 | Октябрь, космея | أكتوبر، الكوزموس
november-chrysanthemum | Novembro, crisântemo | Noviembre, crisantemo | Novembre, chrysanthème | Nobyembre, krisantemo | Tháng Mười Một, hoa cúc | 十一月·菊花 | 11월, 국화 | Ноябрь, хризантема | نوفمبر، الأقحوان
december-holly | Dezembro, azevinho | Diciembre, acebo | Décembre, houx | Disyembre, holly | Tháng Mười Hai, cây nhựa ruồi | 十二月·冬青 | 12월, 호랑가시나무 | Декабрь, остролист | ديسمبر، البهشية
""")
