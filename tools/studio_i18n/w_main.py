"""Weddings: save the dates, thank-yous, showers. The couples have the names couples have in each country."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
SAVE THE DATE | Reserve a data | Reserva la fecha | Réservez la date | Save the date | Hãy nhớ ngày này | 敬请预留日期 | 날짜를 비워 두세요 | Сохраните дату | احفظوا التاريخ
Mateo | Miguel | Mateo | Gabriel | Mateo | Minh | 明明 | 민호 | Матвей | عمر
Olivia & Mateo | Alice & Miguel | Valentina & Mateo | Louise & Gabriel | Althea & Mateo | An & Minh | 小雨 & 明明 | 서아 & 민호 | Алиса и Матвей | ليان وعمر
Hannah | Laura | Camila | Chloé | Hannah | Hương | 婷婷 | 수아 | Даша | نور
Luke | Rafael | Lucas | Louis | Luke | Long | 浩然 | 준서 | Лука | خالد
Daniel | Daniel | Daniel | Daniel | Daniel | Dũng | 子豪 | 준혁 | Данила | دانيال
Sofia & Daniel | Sofia & Daniel | Lucía & Daniel | Léa & Daniel | Maria & Daniel | An & Dũng | 欣欣 & 子豪 | 서연 & 준혁 | Соня и Данила | ليلى ودانيال
Ava | Beatriz | Emma | Inès | Ava | Vy | 雅雅 | 예린 | Ева | آية
Ava & Noah | Beatriz & Gael | Emma & Santiago | Inès & Noah | Ava & Noah | Vy & Khang | 雅雅 & 安安 | 예린 & 시우 | Ева и Миша | آية ونوح
Camila | Camila | Camila | Camille | Camila | Cẩm | 佳佳 | 지민 | Камила | كاميليا
Lucas | Lucas | Lucas | Lucas | Lucas | Lực | 宇轩 | 우진 | Леонид | لؤي
C&L | C&L | C&L | C&L | C&L | C&L | 佳&宇 | 지&우 | К&Л | ك&ل
CAMILA & LUCAS | Camila & Lucas | Camila & Lucas | Camille & Lucas | Camila & Lucas | Cẩm & Lực | 佳佳 & 宇轩 | 지민 & 우진 | Камила и Леонид | كاميليا ولؤي
Charleston, South Carolina | Charleston, Carolina do Sul | Charleston, Carolina del Sur | Charleston, Caroline du Sud | Charleston, South Carolina | Charleston, Nam Carolina | 查尔斯顿，南卡罗来纳州 | 찰스턴, 사우스캐롤라이나 | Чарлстон, Южная Каролина | تشارلستون، كارولاينا الجنوبية
Napa Valley, California | Vale de Napa, Califórnia | Valle de Napa, California | Vallée de Napa, Californie | Napa Valley, California | Thung lũng Napa, California | 纳帕谷，加利福尼亚州 | 나파 밸리, 캘리포니아 | Долина Напа, Калифорния | وادي نابا، كاليفورنيا
Asheville, North Carolina | Asheville, Carolina do Norte | Asheville, Carolina del Norte | Asheville, Caroline du Nord | Asheville, North Carolina | Asheville, Bắc Carolina | 阿什维尔，北卡罗来纳州 | 애슈빌, 노스캐롤라이나 | Ашвилл, Северная Каролина | آشفيل، كارولاينا الشمالية
The Grand Hotel | Grand Hotel | Gran Hotel | Grand Hôtel | The Grand Hotel | Khách sạn Grand | 大酒店 | 그랜드 호텔 | Гранд-отель | الفندق الكبير
Miami Beach, Florida | Miami Beach, Flórida | Miami Beach, Florida | Miami Beach, Floride | Miami Beach, Florida | Miami Beach, Florida | 迈阿密海滩，佛罗里达州 | 마이애미 비치, 플로리다 | Майами-Бич, Флорида | ميامي بيتش، فلوريدا
SAVANNAH, GA | Savannah, Geórgia | Savannah, Georgia | Savannah, Géorgie | Savannah, GA | Savannah, Georgia | 萨凡纳，佐治亚州 | 서배너, 조지아 | Саванна, Джорджия | سافانا، جورجيا
Lake Tahoe | Lago Tahoe | Lago Tahoe | Lac Tahoe | Lake Tahoe | Hồ Tahoe | 太浩湖 | 타호 호수 | Озеро Тахо | بحيرة تاهو
10 · 30 · 2027 · Nashville | 30 · 10 · 2027 · Nashville | 30 · 10 · 2027 · Nashville | 30 · 10 · 2027 · Nashville | 10 · 30 · 2027 · Nashville | 30 · 10 · 2027 · Nashville | 2027 · 10 · 30 · 纳什维尔 | 2027 · 10 · 30 · 내슈빌 | 30 · 10 · 2027 · Нэшвилл | 30 · 10 · 2027 · ناشفيل
09 · 09 · 2027 · Austin, TX | 09 · 09 · 2027 · Austin, Texas | 09 · 09 · 2027 · Austin, Texas | 09 · 09 · 2027 · Austin, Texas | 09 · 09 · 2027 · Austin, TX | 09 · 09 · 2027 · Austin, Texas | 2027 · 09 · 09 · 奥斯汀 | 2027 · 09 · 09 · 오스틴 | 09 · 09 · 2027 · Остин | 09 · 09 · 2027 · أوستن
EMILY & JAMES · 10.09.27 | Júlia & Pedro · 09.10.27 | Emilia & Diego · 09.10.27 | Emma & Jules · 09.10.27 | Emily & James · 10.09.27 | Mai & Hùng · 09.10.27 | 美美 & 杰杰 · 27.10.09 | 은지 & 재민 · 27.10.09 | Эмилия и Яков · 09.10.27 | إيمان وجمال · 09.10.27
NINA & MARCO · 08.14.27 | Nina & Marcos · 14.08.27 | Nina & Marco · 14.08.27 | Nina & Marc · 14.08.27 | Nina & Marco · 08.14.27 | Ngân & Mạnh · 14.08.27 | 妮妮 & 明轩 · 27.08.14 | 나은 & 민규 · 27.08.14 | Нина и Марк · 14.08.27 | نينا ومروان · 14.08.27
LUCY & SAM · 05.29.27 | Lúcia & Samuel · 29.05.27 | Lucía & Samuel · 29.05.27 | Lucie & Samuel · 29.05.27 | Lucy & Sam · 05.29.27 | Lụa & Sơn · 29.05.27 | 露露 & 山山 · 27.05.29 | 유진 & 성민 · 27.05.29 | Люся и Сеня · 29.05.27 | لمى وسامي · 29.05.27
ELLA & JAMES · 09.25.27 | Ela & Tiago · 25.09.27 | Elena & Diego · 25.09.27 | Ella & Jules · 25.09.27 | Ella & James · 09.25.27 | Linh & Hùng · 25.09.27 | 丽丽 & 杰杰 · 27.09.25 | 은솔 & 재민 · 27.09.25 | Элла и Яков · 25.09.27 | إلهام وجمال · 25.09.27
Ella & James | Ela & Tiago | Elena & Diego | Ella & Jules | Ella & James | Linh & Hùng | 丽丽 & 杰杰 | 은솔 & 재민 | Элла и Яков | إلهام وجمال
Kate & Ben | Carol & Bruno | Karla & Beto | Clara & Benoît | Kate & Ben | Kiều & Bình | 可可 & 斌斌 | 가은 & 범수 | Катя и Борис | كوثر وباسم
A&J | A&J | A&J | A&J | A&J | A&G | 安&杰 | 아&재 | А&Ж | أ&ج
ALEX & JORDAN | Alex & João | Alex & Jorge | Alex & Jordan | Alex & Jordan | An & Giang | 安安 & 杰杰 | 아린 & 재윤 | Алекс и Женя | أمل وجاد
Mia & Carlos | Mia & Carlos | Mía & Carlos | Mia & Charles | Mia & Carlos | My & Khoa | 米米 & 凯凯 | 미아 & 민재 | Мия и Карлос | ميا وكارلوس
Grace & Owen | Graça & Otávio | Gracia & Óscar | Grâce & Olivier | Grace & Owen | Giang & Uy | 恩恩 & 文文 | 은혜 & 우진 | Галя и Олег | نعمة وعمر
Rosa |  |  | Rose |  | Hồng | 秀英 | 순자 | Роза | روز
Antonio | Antônio | Antonio | Antoine | Antonio | An | 建国 | 영철 | Антон | أنطون
THE MARTINEZ FAMILY | Família Martins | Familia Martínez | Famille Moreau | Pamilya Martinez | Gia đình Ngô | 马家 | 한씨네 가족 | Семья Максимовых | عائلة مصطفى
Isabella | Isabela | Isabella | Isabelle | Isabella | Yến | 依依 | 이서 | Белла | إسراء
#AnaAndLeo2027 | #AnaELeo2027 | #AnaYMateo2027 | #ClaireEtGabriel2027 | #AnaAtGabriel2027 | #LanVaBao2027 | #小丽乐乐2027 | #지은도윤2027 | #АннаИЛёва2027 | #سارة_ويوسف2027
WE’RE GETTING MARRIED | Vamos nos casar | Nos casamos | Nous nous marions | Ikakasal na kami | Chúng tôi sắp cưới | 我们要结婚了 | 우리 결혼해요 | Мы женимся | سنتزوّج
INVITATION TO FOLLOW | Convite em breve | Invitación próximamente | Faire-part à suivre | Susunod ang imbitasyon | Thiệp mời sẽ gửi sau | 请柬随后寄出 | 청첩장은 곧 보내드려요 | Приглашение будет позже | الدعوة لاحقًا
FORMAL INVITATION TO FOLLOW | Convite oficial em breve | Invitación formal próximamente | Faire-part officiel à suivre | Susunod ang pormal na imbitasyon | Thiệp mời chính thức sẽ gửi sau | 正式请柬随后寄出 | 정식 청첩장은 곧 보내드려요 | Официальное приглашение позже | الدعوة الرسمية لاحقًا
We said yes! | Dissemos sim! | ¡Dijimos que sí! | On a dit oui ! | Um-oo kami! | Chúng tôi đã đồng ý! | 我们答应了彼此！ | 우리 예스 했어요! | Мы сказали «да»! | قلنا نعم!
RSVP · REGISTRY · DETAILS | Confirmação · Lista de presentes · Detalhes | Confirmación · Mesa de regalos · Detalles | RSVP · Liste de mariage · Infos | RSVP · Registry · Detalye | Xác nhận · Quà cưới · Chi tiết | 回复 · 礼物清单 · 详情 | 참석 회신 · 선물 목록 · 안내 | Ответ · Подарки · Детали | تأكيد الحضور · قائمة الهدايا · التفاصيل
Scan to RSVP | Escaneie para confirmar presença | Escanea para confirmar | Scannez pour répondre | I-scan para mag-RSVP | Quét để xác nhận | 扫码回复 | 스캔해서 참석 회신 | Сканируйте, чтобы ответить | امسح لتأكيد الحضور
Thank you for celebrating with us | Obrigado por celebrar conosco | Gracias por celebrar con nosotros | Merci d'avoir fêté ça avec nous | Salamat sa pakikipagdiwang sa amin | Cảm ơn đã chung vui cùng chúng tôi | 谢谢你和我们一起庆祝 | 함께 축하해 주셔서 감사해요 | Спасибо, что праздновали с нами | شكرًا لاحتفالكم معنا
Love is sweet | O amor é doce | El amor es dulce | L'amour est doux | Matamis ang pag-ibig | Tình yêu ngọt ngào | 爱是甜的 | 사랑은 달콤해 | Любовь сладка | الحب حلو
Thank you for sharing our day! | Obrigado por compartilhar nosso dia! | ¡Gracias por compartir nuestro día! | Merci d'avoir partagé notre journée ! | Salamat sa pakikisalo sa aming araw! | Cảm ơn đã chung vui ngày của chúng tôi! | 谢谢你和我们共度这一天！ | 우리의 날을 함께해 줘서 고마워요! | Спасибо, что разделили с нами этот день! | شكرًا لمشاركتنا يومنا!
Cheers! | Saúde! | ¡Salud! | Santé ! | Cheers! | Nâng ly! | 干杯！ | 건배! | За нас! | في صحتكم!
To love, laughter and happily ever after. | Ao amor, às risadas e ao felizes para sempre. | Por el amor, la risa y el felices para siempre. | À l'amour, aux rires et au bonheur pour toujours. | Para sa pag-ibig, tawanan at habambuhay na saya. | Vì tình yêu, tiếng cười và hạnh phúc mãi mãi. | 为爱、欢笑和永远的幸福干杯。 | 사랑과 웃음, 그리고 영원한 행복을 위하여. | За любовь, смех и долгую счастливую жизнь. | نخب الحب والضحك والسعادة الأبدية.
Fifty golden years | Cinquenta anos de ouro | Cincuenta años de oro | Cinquante ans d'or | Limampung gintong taon | Năm mươi năm vàng son | 金婚五十年 | 금혼 50년 | Золотые пятьдесят лет | خمسون عامًا ذهبية
BRIDAL SHOWER | Chá de panela | Despedida de soltera | Shower de la mariée | Bridal shower | Tiệc chúc mừng cô dâu | 新娘送礼会 | 브라이덜 샤워 | Девичник | حفلة العروس
Bride to be | Futura noiva | Futura novia | Future mariée | Bride to be | Cô dâu tương lai | 准新娘 | 예비 신부 | Будущая невеста | العروس المستقبلية
Celebrating Isabella | Celebrando a Isabela | Celebrando a Isabella | On fête Isabelle | Ipinagdiriwang si Isabella | Chúc mừng Yến | 为依依庆祝 | 이서를 축하하며 | Празднуем с Беллой | نحتفل بإسراء
She said yes! | Ela disse sim! | ¡Dijo que sí! | Elle a dit oui ! | Um-oo siya! | Cô ấy đã đồng ý! | 她答应了！ | 그녀가 예스 했어요! | Она сказала «да»! | قالت نعم!
We’re tying the knot! | Vamos subir ao altar! | ¡Nos casamos! | On se dit oui ! | Ikakasal na kami! | Chúng tôi về chung một nhà! | 我们要喜结连理！ | 우리 결혼해요! | Мы женимся! | سنعقد القران!
THE WEDDING ISSUE | Edição do casamento | Edición de boda | Numéro spécial mariage | The Wedding Issue | Số đặc biệt đám cưới | 婚礼特刊 | 웨딩 특집호 | Свадебный выпуск | عدد الزفاف
For celebrating our day with us. | Por celebrar nosso dia conosco. | Por celebrar nuestro día con nosotros. | D'avoir fêté notre journée avec nous. | Sa pakikipagdiwang sa aming araw. | Vì đã chung vui ngày của chúng tôi. | 感谢与我们共度这一天。 | 우리의 날을 함께 축하해 줘서. | За то, что разделили с нами этот день. | لاحتفالكم بيومنا معنا.
Love is sweet, take a treat | O amor é doce, pegue um docinho | El amor es dulce, toma un dulce | L'amour est doux, servez-vous | Matamis ang pag-ibig, kumuha ka | Tình yêu ngọt ngào, lấy kẹo nhé | 爱是甜的，来颗糖吧 | 사랑은 달콤해, 하나 가져가세요 | Любовь сладка — угощайтесь | الحب حلو، خذ حلوى
RSVP here | Confirme aqui | Confirma aquí | Répondez ici | Mag-RSVP dito | Xác nhận tại đây | 在此回复 | 여기서 회신 | Ответьте здесь | أكّد حضورك هنا
Scan for details, registry and RSVP. | Escaneie para detalhes, lista de presentes e confirmação. | Escanea para detalles, mesa de regalos y confirmación. | Scannez pour les infos, la liste et la réponse. | I-scan para sa detalye, registry at RSVP. | Quét để xem chi tiết, quà cưới và xác nhận. | 扫码查看详情、礼物清单和回复。 | 스캔해서 안내, 선물 목록, 회신까지. | Сканируйте: детали, подарки и ответ. | امسح للتفاصيل وقائمة الهدايا وتأكيد الحضور.
Scan to add your pictures to our album. | Escaneie para colocar suas fotos no nosso álbum. | Escanea para agregar tus fotos a nuestro álbum. | Scannez pour ajouter vos photos à notre album. | I-scan para idagdag ang litrato mo sa album. | Quét để thêm ảnh vào album của chúng tôi. | 扫码把照片加入我们的相册。 | 스캔해서 앨범에 사진을 올려 주세요. | Сканируйте, чтобы добавить фото в альбом. | امسح لإضافة صورك إلى ألبومنا.
Bachelorette weekend! | Fim de semana de despedida! | ¡Fin de semana de despedida! | Week-end d'EVJF ! | Bachelorette weekend! | Cuối tuần chia tay đời độc thân! | 单身派对周末！ | 브라이덜 주말! | Девичник на выходных! | عطلة توديع العزوبية!
Team Bride | Time da Noiva | Equipo Novia | Team Mariée | Team Bride | Đội cô dâu | 新娘团 | 신부 팀 | Команда невесты | فريق العروس
""")))
