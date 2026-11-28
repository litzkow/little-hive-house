"""Your photo with words: the words of the other sets, and a few of its own."""
from studio_i18n import make, rows, merge
from studio_i18n import p_family, p_pets, p_baby, p_love, p_grandparents, p_holidays

T = merge(p_family.T, p_pets.T, p_baby.T, p_love.T, p_grandparents.T, p_holidays.T, make(rows("""
Our family | Nossa família | Nuestra familia | Notre famille | Ang aming pamilya | Gia đình mình | 我们的家 | 우리 가족 | Наша семья | عائلتنا
Family is everything | Família é tudo | La familia lo es todo | La famille, c'est tout | Pamilya ang lahat | Gia đình là tất cả | 家人就是一切 | 가족이 전부야 | Семья — это всё | العائلة هي كل شيء
Best boy ever | O melhor garoto do mundo | El mejor chico del mundo | Le meilleur des chiens | Pinakamabait na aso | Bé ngoan nhất quả đất | 最乖的狗狗 | 세상 최고의 착한 아이 | Самый лучший мальчик | أفضل ولد على الإطلاق
Best trip ever | A melhor viagem de todas | El mejor viaje de todos | Le meilleur voyage | Pinakamagandang biyahe | Chuyến đi tuyệt nhất | 最棒的旅行 | 최고의 여행 | Лучшая поездка | أفضل رحلة على الإطلاق
SUMMER 2027 | Verão 2027 | Verano 2027 | Été 2027 | Tag-init 2027 | Mùa hè 2027 | 2027夏 | 2027 여름 | Лето 2027 | صيف 2027
Sun, sand and us | Sol, areia e nós | Sol, arena y nosotros | Soleil, sable et nous | Araw, buhangin at tayo | Nắng, cát và chúng ta | 阳光、沙滩和我们 | 햇살, 모래, 그리고 우리 | Солнце, песок и мы | شمس ورمال ونحن
Best grandparents | Melhores avós | Los mejores abuelos | Les meilleurs grands-parents | Pinakamahusay na lolo't lola | Ông bà tuyệt nhất | 最好的爷爷奶奶 | 최고의 할머니 할아버지 | Лучшие бабушка и дедушка | أفضل جدّين
Jordan | Gabriel | Diego | Lucas | Paolo | Huy | 子轩 | 지훈 | Артём | آدم
CLASS OF 2027 | Formatura 2027 | Generación 2027 | Promo 2027 | Batch 2027 | Khóa 2027 | 2027届 | 2027년 졸업 | Выпуск 2027 | دفعة 2027
Lincoln High | Colégio Estadual | Preparatoria Lincoln | Lycée Victor-Hugo | Lincoln High School | Trường THPT Lê Lợi | 林肯高中 | 링컨 고등학교 | Школа № 5 | ثانوية لينكولن
Congrats, Grad! | Parabéns, formando! | ¡Felicidades, graduado! | Bravo, diplômé ! | Congrats, Grad! | Chúc mừng tốt nghiệp! | 毕业快乐！ | 졸업 축하해! | Поздравляем, выпускник! | مبروك التخرّج!
So proud of you | Muito orgulho de você | Muy orgullosos de ti | Tellement fiers de toi | Ipinagmamalaki ka namin | Tự hào về con | 真为你骄傲 | 정말 자랑스러워 | Мы так гордимся тобой | فخورون بك جدًا
Cat mom life | Vida de mãe de gato | Vida de mamá gatuna | Vie de maman de chat | Cat mom life | Đời mẹ mèo | 猫妈妈的日常 | 집사 라이프 | Жизнь кошачьей мамы | حياة أم القطط
Emma & Leo | Helena & Leo | Sofía & Mateo | Jade & Gabriel | Bea & Gabriel | Mai & Bảo | 朵朵 & 乐乐 | 하윤 & 도윤 | Маша и Лёва | مريم ويوسف
BEST SIBLINGS | Melhores irmãos | Los mejores hermanos | Meilleurs frère et sœur | Pinakamagaling na magkapatid | Anh em tuyệt nhất | 最好的兄妹 | 최고의 남매 | Лучшие брат и сестра | أفضل أخوين
Little rascals | Pestinhas | Pequeños traviesos | Petits chenapans | Mga makulit | Hai đứa nghịch ngợm | 小淘气们 | 꼬마 말썽꾸러기들 | Маленькие озорники | المشاغبون الصغار
Partners in crime | Parceiros no crime | Cómplices | Partenaires de crime | Magkasabwat | Đồng bọn | 最佳拍档 | 환상의 짝꿍 | Сообщники | شريكا الجريمة
We said I do | Dissemos sim | Dijimos sí | On s'est dit oui | Nag-I do kami | Chúng ta đã nói "Đồng ý" | 我们说了"我愿意" | 우리 결혼했어요 | Мы сказали «да» | قلنا نعم
HAPPY BIRTHDAY | Feliz aniversário | Feliz cumpleaños | Joyeux anniversaire | Maligayang kaarawan | Chúc mừng sinh nhật | 生日快乐 | 생일 축하해 | С днём рождения | عيد ميلاد سعيد
Sofia is 7! | A Sofia fez 7! | ¡Sofía cumple 7! | Léa a 7 ans ! | 7 na si Maria! | An tròn 7 tuổi! | 欣欣7岁啦！ | 서연이 7살! | Маше 7 лет! | ليلى عمرها 7!
Thanks for coming to my party | Obrigada por vir na minha festa | Gracias por venir a mi fiesta | Merci d'être venu à ma fête | Salamat sa pagpunta sa party ko | Cảm ơn đã đến dự tiệc của con | 谢谢你来参加我的派对 | 내 파티에 와 줘서 고마워 | Спасибо, что пришёл на мой праздник | شكرًا لحضورك حفلتي
April 2027 | Abril de 2027 | Abril de 2027 | Avril 2027 | Abril 2027 | Tháng 4, 2027 | 2027年4月 | 2027년 4월 | Апрель 2027 | أبريل 2027
Party time! | Hora da festa! | ¡Hora de la fiesta! | C'est la fête ! | Party na! | Tiệc thôi! | 派对时间！ | 파티 시간! | Время праздника! | وقت الحفلة!
OUTER BANKS | Outer Banks | Outer Banks | Outer Banks | Outer Banks | Outer Banks | 外滩群岛 | 아우터 뱅크스 | Аутер-Бэнкс | أوتر بانكس
""")))
