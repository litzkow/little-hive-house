"""Love: couples, weddings at home, anniversaries."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
MR & MRS | Sr. & Sra. | Sr. & Sra. | M. & Mme | G. & Gng. | Ông & Bà | 先生 & 太太 | 미스터 & 미세스 | Мистер и миссис | السيد والسيدة
Our forever starts here | Nosso para sempre começa aqui | Nuestro para siempre empieza aquí | Notre pour toujours commence ici | Dito nagsisimula ang aming habambuhay | Mãi mãi của chúng ta bắt đầu từ đây | 我们的永远从这里开始 | 우리의 영원은 여기서 시작돼 | Наше «навсегда» начинается здесь | من هنا يبدأ الأبد
A&L | A&L | A&M | C&G | A&G | L&B | 丽&乐 | 지&도 | А&Л | س&ي
ANA & LEO | Ana & Leo | Ana & Mateo | Claire & Gabriel | Ana & Gabriel | Lan & Bảo | 小丽 & 乐乐 | 지은 & 도윤 | Анна и Лёва | سارة ويوسف
HAPPY ANNIVERSARY | Feliz aniversário de casamento | Feliz aniversario | Joyeux anniversaire de mariage | Maligayang anibersaryo | Chúc mừng kỷ niệm ngày cưới | 结婚纪念日快乐 | 결혼기념일 축하해 | С годовщиной | ذكرى زواج سعيدة
Still my favorite | Ainda o meu favorito | Sigues siendo mi favorito | Toujours mon préféré | Ikaw pa rin ang paborito ko | Vẫn là người anh yêu nhất | 依然是我的最爱 | 여전히 내 최고 | Всё ещё самый любимый | لا تزال المفضّل لديّ
Us. Always. | Nós. Sempre. | Nosotros. Siempre. | Nous. Toujours. | Tayo. Palagi. | Chúng ta. Mãi mãi. | 我们。永远。 | 우리. 언제나. | Мы. Всегда. | نحن. دائمًا.
Our story | Nossa história | Nuestra historia | Notre histoire | Ang aming kuwento | Câu chuyện của chúng ta | 我们的故事 | 우리의 이야기 | Наша история | قصتنا
2019 · 2025 · FOREVER | 2019 · 2025 · Para sempre | 2019 · 2025 · Para siempre | 2019 · 2025 · Pour toujours | 2019 · 2025 · Magpakailanman | 2019 · 2025 · Mãi mãi | 2019 · 2025 · 永远 | 2019 · 2025 · 영원히 | 2019 · 2025 · Навсегда | 2019 · 2025 · إلى الأبد
Us | Nós | Nosotros | Nous | Tayo | Chúng ta | 我们 | 우리 | Мы | نحن
ANNIVERSARY ISSUE | Edição de aniversário | Edición aniversario | Numéro anniversaire | Anniversary issue | Số đặc biệt kỷ niệm | 纪念日特刊 | 기념일 특집호 | Юбилейный выпуск | عدد الذكرى
10 years of love | 10 anos de amor | 10 años de amor | 10 ans d'amour | 10 taon ng pag-ibig | 10 năm yêu thương | 爱的10年 | 사랑의 10년 | 10 лет любви | 10 سنوات من الحب
And counting | E contando | Y contando | Et ça continue | At patuloy pa | Và còn tiếp | 还在继续 | 그리고 계속 | И это только начало | والعدّ مستمر
You & me | Eu & você | Tú & yo | Toi & moi | Ikaw & ako | Anh & em | 你和我 | 너와 나 | Ты и я | أنا وأنت
Always | Sempre | Siempre | Toujours | Palagi | Mãi mãi | 永远 | 언제나 | Всегда | دائمًا
I love you | Eu te amo | Te amo | Je t'aime | Mahal kita | Anh yêu em | 我爱你 | 사랑해 | Я тебя люблю | أحبك
More than coffee. And that’s a lot. | Mais que café. E isso é muito. | Más que el café. Y eso es mucho. | Plus que le café. Et c'est beaucoup. | Higit pa sa kape. At marami 'yon. | Hơn cả cà phê. Mà thế là nhiều lắm. | 比咖啡还爱。这可不少。 | 커피보다 더. 그건 정말 많은 거야. | Больше, чем кофе. А это очень много. | أكثر من القهوة. وهذا كثير.
Your favorite person | Sua pessoa favorita | Tu persona favorita | Ta personne préférée | Ang paborito mong tao | Người bạn thương nhất | 你最爱的人 | 네가 제일 좋아하는 사람 | Твой любимый человек | شخصك المفضل
Mr & Mrs Park | Sr. & Sra. Souza | Sr. & Sra. Martínez | M. & Mme Dubois | G. & Gng. Cruz | Ông bà Lê | 张先生和张太太 | 박씨 부부 | Мистер и миссис Смирновы | السيد والسيدة علي
JUST MARRIED | Recém-casados | Recién casados | Jeunes mariés | Bagong kasal | Vừa cưới | 新婚快乐 | 갓 결혼했어요 | Молодожёны | عروسان جديدان
P | S | M | D | C | L | 张 | 박 | С | ع
Kate & Sam | Bia & Rafa | Lucía & Pablo | Julie & Marc | Kate & Sam | Hà & Tuấn | 娟 & 明 | 지영 & 민수 | Катя и Саша | هند وعمر
K&S | B&R | L&P | J&M | K&S | H&T | 娟&明 | 지&민 | К&С | ه&ع
Always and forever | Para todo o sempre | Por siempre jamás | Pour toujours et à jamais | Ngayon at magpakailanman | Mãi mãi bên nhau | 永永远远 | 언제까지나 영원히 | Навсегда и навечно | دائمًا وإلى الأبد
And I’d choose you again | E eu escolheria você de novo | Y te volvería a elegir | Et je te choisirais encore | At pipiliin pa rin kita | Và anh vẫn sẽ chọn em | 我还会再选择你 | 그리고 다시 너를 선택할 거야 | И я бы снова выбрал тебя | وسأختارك مجددًا
Love, Mark | Com amor, Marcos | Con amor, Marcos | Je t'aime, Marc | Nagmamahal, Mark | Thương em, Minh | 爱你的明 | 사랑해, 민수가 | Люблю, Марк | مع حبي، مارك
""")))
