"""Teachers & coaches: thank-yous, classroom rules, homework passes."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
Thank you, Ms. Rivera! | Obrigada, profª Cláudia! | ¡Gracias, maestra Rivera! | Merci, maîtresse Durand ! | Salamat, Teacher Rivera! | Cảm ơn cô Thảo! | 谢谢李老师！ | 김 선생님, 감사합니다! | Спасибо, Ирина Петровна! | شكرًا يا أستاذة منى!
Ms. Rivera | Profª Cláudia | Maestra Rivera | Maîtresse Durand | Teacher Rivera | Cô Thảo | 李老师 | 김 선생님 | Ирина Петровна | الأستاذة منى
For a wonderful year. Love, Emma | Por um ano maravilhoso. Com carinho, Helena | Por un año maravilloso. Con cariño, Sofía | Pour cette belle année. Bisous, Jade | Para sa napakagandang taon. Nagmamahal, Bea | Vì một năm tuyệt vời. Thương cô, Mai | 感谢美好的一年。朵朵 | 멋진 한 해 고마워요. 하윤 올림 | За чудесный год. С любовью, Маша | على عام رائع. مع الحب، مريم
2nd grade | 2º ano | 2º grado | CE1 | Grade 2 | Lớp 2 | 二年级 | 2학년 | 2 класс | الصف الثاني
Best teacher ever! | Melhor professora do mundo! | ¡La mejor maestra del mundo! | La meilleure maîtresse du monde ! | Pinakamagaling na teacher! | Cô giáo tuyệt nhất! | 最棒的老师！ | 최고의 선생님! | Лучший учитель на свете! | أفضل معلمة على الإطلاق!
Thank you for everything | Obrigado por tudo | Gracias por todo | Merci pour tout | Salamat sa lahat | Cảm ơn vì tất cả | 谢谢您的一切 | 모든 것에 감사해요 | Спасибо за всё | شكرًا على كل شيء
Love, Room 12 | Com carinho, turma 12 | Con cariño, el salón 12 | Bisous, la classe 12 | Nagmamahal, Room 12 | Thương cô, phòng 12 | 12班敬上 | 12반 올림 | С любовью, класс 12 | مع الحب، الفصل 12
Room 12 | Turma 12 | Salón 12 | Classe 12 | Room 12 | Phòng 12 | 12班 | 12반 | Класс 12 | الفصل 12
Coach Mike | Treinador Marcos | Entrenador Miguel | Coach Marc | Coach Mike | HLV Minh | 明教练 | 민수 코치님 | Тренер Михаил | المدرب محمد
THANKS, COACH! | Valeu, treinador! | ¡Gracias, entrenador! | Merci, coach ! | Salamat, Coach! | Cảm ơn HLV! | 谢谢教练！ | 감사해요, 코치님! | Спасибо, тренер! | شكرًا أيها المدرب!
TEACHER OF THE YEAR | Professora do ano | Maestra del año | Maîtresse de l'année | Teacher of the Year | Giáo viên của năm | 年度最佳老师 | 올해의 선생님 | Учитель года | معلمة العام
Classroom rules | Regras da sala | Reglas del salón | Règles de la classe | Mga patakaran sa klase | Nội quy lớp học | 班规 | 교실 규칙 | Правила класса | قواعد الصف
Raise your hand | Levante a mão | Levanta la mano | Lève la main | Itaas ang kamay | Giơ tay phát biểu | 举手发言 | 손 들기 | Поднимай руку | ارفع يدك
Try your best | Dê o seu melhor | Da lo mejor de ti | Fais de ton mieux | Gawin ang makakaya | Cố gắng hết sức | 尽力而为 | 최선을 다하기 | Старайся | ابذل قصارى جهدك
Clean up | Arrume tudo | Recoge | Range | Magligpit | Dọn dẹp | 收拾整洁 | 정리하기 | Убирай за собой | رتّب المكان
Have fun | Divirta-se | Diviértete | Amuse-toi | Magsaya | Vui vẻ nhé | 玩得开心 | 즐겁게 | Веселись | استمتع
COUPON | Cupom | Cupón | Coupon | Kupon | Phiếu | 优惠券 | 쿠폰 | Купон | قسيمة
1 FREE | 1 grátis | 1 gratis | 1 gratuit | 1 libre | 1 miễn phí | 免费1次 | 1회 무료 | 1 бесплатно | 1 مجانًا
homework pass | dia sem lição de casa | pase sin tarea | dispense de devoirs | pass sa takdang-aralin | phiếu miễn bài tập | 免作业券 | 숙제 면제권 | день без домашки | إعفاء من الواجب
Valid any day | Vale qualquer dia | Válido cualquier día | Valable n'importe quel jour | Valid kahit anong araw | Dùng ngày nào cũng được | 任何一天有效 | 아무 날이나 사용 가능 | Действует в любой день | صالح في أي يوم
Thank you for a wonderful year | Obrigada por um ano maravilhoso | Gracias por un año maravilloso | Merci pour cette belle année | Salamat sa napakagandang taon | Cảm ơn vì một năm tuyệt vời | 谢谢这美好的一年 | 멋진 한 해 고마워요 | Спасибо за чудесный год | شكرًا على عام رائع
Love, Emma | Com carinho, Helena | Con cariño, Sofía | Bisous, Jade | Nagmamahal, Bea | Thương cô, Mai | 朵朵敬上 | 하윤 올림 | С любовью, Маша | مع الحب، مريم
R | C | R | D | R | T | 李 | 김 | И | م
Thanks for believing in us | Obrigado por acreditar em nós | Gracias por creer en nosotros | Merci d'avoir cru en nous | Salamat sa paniniwala sa amin | Cảm ơn thầy đã tin chúng con | 谢谢您相信我们 | 믿어 주셔서 감사해요 | Спасибо, что верили в нас | شكرًا لإيمانك بنا
Team 2027 | Time 2027 | Equipo 2027 | Équipe 2027 | Team 2027 | Đội 2027 | 2027队 | 2027 팀 | Команда 2027 | فريق 2027
M | M | M | M | M | M | 明 | 민 | М | م
Love, Room 4 | Com carinho, turma 4 | Con cariño, el salón 4 | Bisous, la classe 4 | Nagmamahal, Room 4 | Thương cô, phòng 4 | 4班敬上 | 4반 올림 | С любовью, класс 4 | مع الحب، الفصل 4
Mrs. Lee | Profª Lúcia | Maestra López | Madame Lefèvre | Mrs. Lee | Cô Liên | 黎老师 | 이 선생님 | Людмила Ивановна | الأستاذة ليلى
You make learning fun | Você deixa o aprender divertido | Haces que aprender sea divertido | Vous rendez l'école amusante | Pinasaya mo ang pag-aaral | Cô làm việc học thật vui | 您让学习变得有趣 | 선생님 덕분에 공부가 재밌어요 | С вами учиться весело | تجعلين التعلم ممتعًا
L | L | L | L | L | L | 黎 | 이 | Л | ل
""")))
