"""Words the business designs share (offers, hours, QR codes, reminders). Business names, phone numbers and web
addresses stay as they are: they are the business's own."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON
from studio_i18n import LANGS, norm
import design_kits

# the sample businesses' names (and teams, people): the same in every language, so "SUDS & PUPS · (555) 450-3366" keeps its name
_names = {n for k in design_kits.K for n in k["names"]} | {"Tigers", "Wildcats", "Tigers 2027", "Wildcats 2027", "Coach Dee", "Maria Santos",
                                                         "Laura Hayes", "Grace Community", "Oakwood", "ClearView", "Sunny Paws", "El Sol", "Nonna Lucia",
                                                         "Brooklyn Bros", "Rise & Shine", "Little Sprouts", "Gloss Boss", "Shine Home Co.", "Oak & Acre",
                                                         "Magnolia & Main Realty", "Jenna Park Homes", "Iron Republic Gym", "GreenLeaf Lawns", "Happy Tails Vet"}
NAMES = {norm(n): {lang: n for lang in LANGS} for n in _names}

BIZ = merge(COMMON, NAMES, make(rows("""
10:30 am | 10h30 | 10:30 a. m. | 10 h 30 | 10:30 am | 10:30 sáng | 上午10:30 | 오전 10:30 | 10:30 | 10:30 صباحًا
123 Main Street | Rua Principal, 123 | Calle Principal 123 | 123 rue Principale | 123 Main Street | 123 đường Chính | 主街123号 | 메인 스트리트 123 | ул. Главная, 123 | 123 الشارع الرئيسي
Book, order or say hi. | Agende, peça ou diga oi. | Reserva, pide o salúdanos. | Réservez, commandez ou dites bonjour. | Mag-book, mag-order o mag-hi. | Đặt lịch, đặt hàng hay chào một tiếng. | 预约、下单或打个招呼。 | 예약, 주문, 인사 모두 여기서. | Записаться, заказать или просто привет. | احجز أو اطلب أو قل مرحبًا.
Catering | Buffet para eventos | Banquetes | Traiteur | Catering | Đặt tiệc | 餐饮外送 | 케이터링 | Кейтеринг | خدمة الولائم
Checklist | Lista | Lista | Liste | Checklist | Danh sách | 清单 | 체크리스트 | Чек-лист | قائمة المهام
Cheers to 2027 | Um brinde a 2027 | Brindemos por 2027 | Santé pour 2027 | Cheers sa 2027 | Nâng ly chào 2027 | 为2027干杯 | 2027년을 위해 건배 | За 2027 год! | نخب 2027
Date | Data | Fecha | Date | Petsa | Ngày | 日期 | 날짜 | Дата | التاريخ
Time | Hora | Hora | Heure | Oras | Giờ | 时间 | 시간 | Время | الوقت
Day or night, we pick up. | Dia ou noite, a gente atende. | Día o noche, contestamos. | Jour et nuit, on répond. | Araw o gabi, sasagot kami. | Ngày hay đêm, chúng tôi đều nghe máy. | 无论白天黑夜，我们都接电话。 | 밤낮없이 전화 받아요. | Днём и ночью — на связи. | ليلًا أو نهارًا، نرد عليك.
Don’t forget! | Não esqueça! | ¡No lo olvides! | N'oubliez pas ! | Huwag kalimutan! | Đừng quên nhé! | 别忘了！ | 잊지 마세요! | Не забудьте! | لا تنسَ!
FIRST CLASS | Primeira aula | Primera clase | Premier cours | Unang klase | Buổi học đầu tiên | 首节课 | 첫 수업 | Первое занятие | الحصة الأولى
FREE CONSULTATION | Consulta grátis | Consulta gratis | Consultation gratuite | Libreng konsultasyon | Tư vấn miễn phí | 免费咨询 | 무료 상담 | Бесплатная консультация | استشارة مجانية
FREE DELIVERY | Entrega grátis | Envío gratis | Livraison gratuite | Libreng delivery | Giao hàng miễn phí | 免费送货 | 무료 배달 | Бесплатная доставка | توصيل مجاني
Fall | Outono | Otoño | Automne | Taglagas | Mùa thu | 秋季 | 가을 | Осень | الخريف
Spring | Primavera | Primavera | Printemps | Tagsibol | Mùa xuân | 春季 | 봄 | Весна | الربيع
Summer | Verão | Verano | Été | Tag-init | Mùa hè | 夏季 | 여름 | Лето | الصيف
Fast, friendly, licensed & insured | Rápido, simpático, licenciado e com seguro | Rápido, amable, con licencia y seguro | Rapide, sympa, agréé et assuré | Mabilis, magiliw, lisensyado at insured | Nhanh, thân thiện, có giấy phép & bảo hiểm | 快速友好，持证投保 | 빠르고 친절하게, 면허·보험 완비 | Быстро, вежливо, с лицензией и страховкой | سريع وودود ومرخّص ومؤمَّن
First-time buyers | Primeira compra | Compradores primerizos | Primo-accédants | First-time buyers | Người mua nhà lần đầu | 首次购房者 | 첫 주택 구매자 | Первая покупка | المشترون لأول مرة
Food | Comida | Comida | Nourriture | Pagkain | Thức ăn | 食物 | 사료 | Корм | الطعام
For the sitter, the walker and you | Para quem cuida, quem passeia e você | Para quien lo cuida, lo pasea y para ti | Pour le gardien, le promeneur et vous | Para sa tagapag-alaga, tagapasyal at sa iyo | Cho người trông, người dắt và bạn | 给照顾的人、遛狗的人和你 | 돌보미, 산책 도우미, 그리고 당신을 위해 | Для няни, выгульщика и для вас | للمربّي ولمن يمشّيه ولك
Free estimates | Orçamento grátis | Presupuestos gratis | Devis gratuits | Libreng estimate | Báo giá miễn phí | 免费估价 | 무료 견적 | Бесплатная оценка | تقديرات مجانية
Good to know | Bom saber | Bueno saber | Bon à savoir | Mabuting malaman | Nên biết | 小贴士 | 알아 두면 좋아요 | Полезно знать | من المفيد معرفته
Happy holidays from all of us. | Boas festas de todos nós. | Felices fiestas de parte de todos nosotros. | Joyeuses fêtes de la part de toute l'équipe. | Maligayang pista mula sa aming lahat. | Chúc mừng ngày lễ từ tất cả chúng tôi. | 全体同仁祝您节日快乐。 | 저희 모두가 즐거운 연휴를 기원합니다. | С праздниками от всех нас. | أعياد سعيدة من جميعنا.
In case of emergency | Em caso de emergência | En caso de emergencia | En cas d'urgence | Kung may emergency | Khi khẩn cấp | 紧急情况 | 비상시 | В экстренном случае | في حالة الطوارئ
Interior | Interior | Interior | Intérieur | Interior | Nội thất | 内饰 | 실내 | Салон | الداخلية
Keep it on the fridge | Deixe na geladeira | Déjalo en el refri | Gardez-le sur le frigo | Idikit sa ref | Dán lên tủ lạnh nhé | 贴在冰箱上 | 냉장고에 붙여 두세요 | Держите на холодильнике | احتفظ به على الثلاجة
Keep it where everyone can see | Deixe onde todos possam ver | Déjalo donde todos lo vean | Gardez-le bien en vue | Ilagay kung saan makikita ng lahat | Để ở nơi ai cũng thấy | 放在大家都看得到的地方 | 모두가 보는 곳에 붙여 두세요 | Держите на виду | ضعه حيث يراه الجميع
Keep this number | Guarde este número | Guarda este número | Gardez ce numéro | Itago ang numerong ito | Giữ số này nhé | 保存这个号码 | 이 번호를 간직하세요 | Сохраните этот номер | احتفظ بهذا الرقم
LICENSED · INSURED | Licenciado · Com seguro | Con licencia · Asegurado | Agréé · Assuré | Lisensyado · Insured | Có giấy phép · Có bảo hiểm | 持证 · 投保 | 면허 · 보험 | Лицензия · Страховка | مرخّص · مؤمَّن
LOCALLY OWNED | Negócio local | Negocio local | Entreprise locale | Locally owned | Doanh nghiệp địa phương | 本地经营 | 지역 업체 | Местный бизнес | مملوك محليًا
Love us? | Gostou da gente? | ¿Te encantamos? | Vous nous aimez ? | Gusto mo kami? | Bạn thích chúng tôi chứ? | 喜欢我们吗？ | 마음에 드셨나요? | Нравимся? | هل أحببتنا؟
Merry & bright | Feliz e iluminado | Feliz y brillante | Joyeux et lumineux | Masaya at maliwanag | Vui tươi & rực rỡ | 快乐闪耀 | 즐겁고 환하게 | Радости и света | بهجة وأنوار
Microchip | Microchip | Microchip | Puce | Microchip | Vi mạch | 芯片 | 마이크로칩 | Микрочип | الشريحة
Mileage | Quilometragem | Kilometraje | Kilométrage | Mileage | Số km | 里程 | 주행 거리 | Пробег | المسافة المقطوعة
My pet’s info | Dados do meu pet | Datos de mi mascota | Infos sur mon animal | Info ng aking alaga | Thông tin thú cưng | 我的宠物信息 | 반려동물 정보 | О моём питомце | معلومات حيواني الأليف
NEW CLIENTS | Novos clientes | Clientes nuevos | Nouveaux clients | Bagong kliyente | Khách hàng mới | 新客户 | 신규 고객 | Новым клиентам | العملاء الجدد
Name | Nome | Nombre | Nom | Pangalan | Tên | 名字 | 이름 | Имя | الاسم
Need to change it? Call | Precisa mudar? Ligue | ¿Necesitas cambiarla? Llama | Besoin de changer ? Appelez | Kailangang palitan? Tumawag | Cần đổi lịch? Gọi | 需要更改？请致电 | 변경하시려면 전화 주세요 | Нужно перенести? Звоните | تريد التغيير؟ اتصل
Need to reschedule? Call | Precisa remarcar? Ligue | ¿Necesitas reprogramar? Llama | Besoin de reporter ? Appelez | Kailangang i-reschedule? Tumawag | Cần dời lịch? Gọi | 需要改约？请致电 | 일정 변경은 전화 주세요 | Нужно перенести? Звоните | تريد تغيير الموعد؟ اتصل
Next due | Próxima | Próximo | Prochain | Susunod | Lần tới | 下次 | 다음 예정 | Следующая | الموعد القادم
Next one is due at the mileage below | A próxima é na quilometragem abaixo | La próxima toca en el kilometraje de abajo | La prochaine est au kilométrage ci-dessous | Ang susunod ay sa mileage sa ibaba | Lần tiếp theo ở số km bên dưới | 下次请在下方里程时进行 | 다음은 아래 주행 거리에서 | Следующая — на пробеге ниже | الموعد القادم عند المسافة أدناه
Oil change log | Registro de troca de óleo | Registro de cambio de aceite | Suivi des vidanges | Talaan ng oil change | Sổ thay nhớt | 换机油记录 | 엔진오일 교체 기록 | Журнал замены масла | سجل تغيير الزيت
One per visit · Mention this magnet | Um por visita · Mencione este ímã | Uno por visita · Menciona este imán | Un par visite · Mentionnez cet aimant | Isa bawat bisita · Banggitin ang magnet na ito | Mỗi lần một phiếu · Nhắc đến nam châm này | 每次限用一次 · 请提及此磁贴 | 방문당 1회 · 이 자석을 말씀해 주세요 | Одно на визит · Назовите этот магнит | واحد لكل زيارة · اذكر هذا المغناطيس
Order online | Peça online | Pide en línea | Commandez en ligne | Mag-order online | Đặt hàng online | 在线订购 | 온라인 주문 | Заказ онлайн | اطلب عبر الإنترنت
Our favorites | Nossos favoritos | Nuestros favoritos | Nos préférés | Ang aming mga paborito | Món được yêu thích | 招牌推荐 | 인기 메뉴 | Наши любимые | المفضّلة لدينا
Our hours | Nosso horário | Nuestro horario | Nos horaires | Aming oras | Giờ mở cửa | 营业时间 | 영업시간 | Часы работы | ساعات العمل
Our menu, booking and hours. | Nosso cardápio, reservas e horário. | Nuestro menú, reservas y horario. | Notre carte, les réservations et les horaires. | Ang aming menu, booking at oras. | Thực đơn, đặt chỗ và giờ mở cửa. | 菜单、预约和营业时间。 | 메뉴, 예약, 영업시간까지. | Меню, бронь и часы работы. | قائمتنا والحجز وساعات العمل.
Our vet | Nosso veterinário | Nuestro veterinario | Notre vétérinaire | Ang aming beterinaryo | Bác sĩ thú y | 我们的兽医 | 우리 동물병원 | Наш ветеринар | طبيبنا البيطري
Questions? Call | Dúvidas? Ligue | ¿Preguntas? Llama | Des questions ? Appelez | May tanong? Tumawag | Có câu hỏi? Gọi | 有疑问？请致电 | 문의는 전화로 | Вопросы? Звоните | أسئلة؟ اتصل
REFER A FRIEND | Indique um amigo | Recomienda a un amigo | Parrainez un ami | Mag-refer ng kaibigan | Giới thiệu bạn bè | 推荐朋友 | 친구 추천 | Приведите друга | رشّح صديقًا
Scan\\nme | Aponte\\naqui | Escanéame | Scannez-\\nmoi | I-scan\\nako | Quét\\ntôi | 扫一扫 | 스캔\\n하세요 | Сканируй\\nменя | امسحني
Scan and leave us a review. | Escaneie e deixe sua avaliação. | Escanea y déjanos una reseña. | Scannez et laissez-nous un avis. | I-scan at mag-iwan ng review. | Quét và để lại đánh giá nhé. | 扫码给我们留个评价。 | 스캔해서 리뷰를 남겨 주세요. | Отсканируйте и оставьте отзыв. | امسح واترك لنا تقييمًا.
Scan me! | Aponte aqui! | ¡Escanéame! | Scannez-moi ! | I-scan ako! | Quét tôi nhé! | 扫一扫！ | 스캔하세요! | Сканируй меня! | امسحني!
Scan to\\nbook | Escaneie\\npara agendar | Escanea\\npara reservar | Scannez\\npour réserver | I-scan\\npara mag-book | Quét\\nđể đặt lịch | 扫码\\n预约 | 스캔해서\\n예약 | Сканируйте,\\nчтобы записаться | امسح\\nللحجز
See you soon | Até logo | Hasta pronto | À bientôt | Kita-kits | Hẹn gặp lại | 期待再见 | 곧 만나요 | До скорой встречи | نراك قريبًا
Send a friend our way and you both save. | Indique um amigo e os dois economizam. | Recomiéndanos a un amigo y ambos ahorran. | Envoyez-nous un ami et vous économisez tous les deux. | Mag-refer ng kaibigan at pareho kayong makakatipid. | Giới thiệu bạn bè, cả hai cùng tiết kiệm. | 推荐朋友，双方都省钱。 | 친구를 소개하면 둘 다 할인! | Приведите друга — и оба сэкономите. | أرسل لنا صديقًا ووفّرا معًا.
Shake | Milk-shake | Malteada | Milk-shake | Shake | Sinh tố | 奶昔 | 셰이크 | Коктейль | ميلك شيك
Show this magnet · Expires 12/31/2027 | Mostre este ímã · Válido até 31/12/2027 | Muestra este imán · Vence el 31/12/2027 | Montrez cet aimant · Valable jusqu'au 31/12/2027 | Ipakita ang magnet na ito · Valid hanggang 12/31/2027 | Xuất trình nam châm này · Hạn đến 31/12/2027 | 出示此磁贴 · 有效期至2027年12月31日 | 이 자석을 보여 주세요 · 2027.12.31까지 | Покажите этот магнит · До 31.12.2027 | أظهر هذا المغناطيس · صالح حتى 31/12/2027
Stronger\\nevery day. | Mais forte\\na cada dia. | Más fuerte\\ncada día. | Plus fort\\nchaque jour. | Mas malakas\\naraw-araw. | Mạnh mẽ hơn\\nmỗi ngày. | 每天\\n更强大。 | 매일\\n더 강하게. | Сильнее\\nс каждым днём. | أقوى\\nكل يوم.
Thank you for a wonderful year together. | Obrigado por um ano maravilhoso juntos. | Gracias por un año maravilloso juntos. | Merci pour cette belle année ensemble. | Salamat sa napakagandang taon na magkasama. | Cảm ơn vì một năm tuyệt vời bên nhau. | 感谢这美好的一年。 | 함께한 멋진 한 해에 감사드립니다. | Спасибо за чудесный год вместе. | شكرًا على عام رائع معًا.
Thank you! | Obrigado! | ¡Gracias! | Merci ! | Salamat! | Cảm ơn! | 谢谢！ | 감사합니다! | Спасибо! | شكرًا!
Thank you, come again! | Obrigado, volte sempre! | ¡Gracias, vuelve pronto! | Merci, à bientôt ! | Salamat, balik po kayo! | Cảm ơn, hẹn gặp lại! | 谢谢惠顾，欢迎再来！ | 감사합니다, 또 오세요! | Спасибо, приходите ещё! | شكرًا، عُد مجددًا!
This week | Esta semana | Esta semana | Cette semaine | Ngayong linggo | Tuần này | 本周 | 이번 주 | На этой неделе | هذا الأسبوع
Tires rotated | Rodízio de pneus | Rotación de llantas | Permutation des pneus | Tires rotated | Đảo lốp | 轮胎换位 | 타이어 위치 교환 | Перестановка шин | تدوير الإطارات
Today’s specials | Especiais do dia | Especiales del día | Plats du jour | Specials ngayon | Món đặc biệt hôm nay | 今日特选 | 오늘의 특선 | Блюда дня | أطباق اليوم
Treat\\nyourself. | Mime-se. | Consiéntete. | Faites-vous\\nplaisir. | I-treat\\nang sarili. | Hãy tự\\nthưởng mình. | 犒劳\\n自己。 | 나에게\\n선물을. | Побалуйте\\nсебя. | دلّل\\nنفسك.
Tue, March 9 | Ter, 9 de março | Mar, 9 de marzo | Mar. 9 mars | Mar, Marso 9 | T3, 9 tháng 3 | 3月9日（周二） | 3월 9일 (화) | Вт, 9 марта | الثلاثاء، 9 مارس
We answer 24/7, holidays too. | Atendemos 24h, inclusive feriados. | Atendemos 24/7, también en días festivos. | On répond 24 h/24, même les jours fériés. | Sumasagot kami 24/7, pati holiday. | Chúng tôi trực 24/7, kể cả ngày lễ. | 全天候接听，节假日也不例外。 | 연중무휴 24시간 응대합니다. | Отвечаем 24/7, и в праздники тоже. | نرد على مدار الساعة، حتى في العطلات.
Weddings | Casamentos | Bodas | Mariages | Kasal | Đám cưới | 婚礼 | 웨딩 | Свадьбы | الأعراس
Weddings and more, one tap away. | Casamentos e mais, a um toque. | Bodas y más, a un toque. | Mariages et plus, en un clic. | Kasal at iba pa, isang tap lang. | Đám cưới và hơn thế, chỉ một chạm. | 婚礼及更多，一触即达。 | 웨딩과 그 이상, 한 번의 터치로. | Свадьбы и не только — в одно касание. | الأعراس وأكثر، بلمسة واحدة.
We’re grateful for neighbors like you. | Somos gratos por vizinhos como você. | Agradecemos tener vecinos como tú. | Merci d'être un si bon voisin. | Nagpapasalamat kami sa mga kapitbahay na tulad mo. | Biết ơn vì có những người hàng xóm như bạn. | 感谢有您这样的好邻居。 | 당신 같은 이웃이 있어 감사해요. | Спасибо, что вы — наши соседи. | نحن ممتنّون لجيران مثلك.
Write the date here | Escreva a data aqui | Escribe la fecha aquí | Notez la date ici | Isulat ang petsa dito | Ghi ngày vào đây | 在此写下日期 | 여기에 날짜를 적으세요 | Впишите дату | اكتب التاريخ هنا
Your 10th visit is free | Sua 10ª visita é grátis | Tu 10.ª visita es gratis | Votre 10e visite est offerte | Libre ang ika-10 mong bisita | Lần thứ 10 miễn phí | 第10次免费 | 10번째 방문은 무료 | 10-й визит бесплатно | زيارتك العاشرة مجانية
Your next visit | Sua próxima visita | Tu próxima visita | Votre prochaine visite | Ang susunod mong bisita | Lần hẹn tới | 下次预约 | 다음 방문 | Ваш следующий визит | زيارتك القادمة
any class | qualquer aula | cualquier clase | n'importe quel cours | anumang klase | bất kỳ lớp nào | 任何课程 | 모든 수업 | любое занятие | أي حصة
show this magnet each visit | mostre este ímã em cada visita | muestra este imán en cada visita | montrez cet aimant à chaque visite | ipakita ang magnet na ito bawat bisita | xuất trình nam châm này mỗi lần đến | 每次来访请出示此磁贴 | 방문할 때마다 이 자석을 보여 주세요 | показывайте этот магнит при каждом визите | أظهر هذا المغناطيس في كل زيارة
Expires 12/31/2027 | Válido até 31/12/2027 | Vence el 31/12/2027 | Valable jusqu'au 31/12/2027 | Valid hanggang 12/31/2027 | Hạn đến 31/12/2027 | 有效期至2027年12月31日 | 2027.12.31까지 | Действует до 31.12.2027 | صالح حتى 31/12/2027
Show this magnet at the counter | Mostre este ímã no balcão | Muestra este imán en el mostrador | Montrez cet aimant au comptoir | Ipakita ang magnet na ito sa counter | Xuất trình nam châm này tại quầy | 请在柜台出示此磁贴 | 카운터에서 이 자석을 보여 주세요 | Покажите этот магнит на кассе | أظهر هذا المغناطيس عند الكاونتر
Free Wi-Fi | Wi-Fi grátis | Wi-Fi gratis | Wi-Fi gratuit | Libreng Wi-Fi | Wi-Fi miễn phí | 免费Wi-Fi | 무료 와이파이 | Бесплатный Wi-Fi | واي فاي مجاني
Your next appointment is on ______ | Seu próximo horário: ______ | Tu próxima cita: ______ | Votre prochain rendez-vous : ______ | Ang susunod mong appointment ay sa ______ | Lịch hẹn tiếp theo: ______ | 下次预约：______ | 다음 예약일: ______ | Следующая запись: ______ | موعدك القادم: ______
Show this magnet | Mostre este ímã | Muestra este imán | Montrez cet aimant | Ipakita ang magnet na ito | Xuất trình nam châm này | 出示此磁贴 | 이 자석을 보여 주세요 | Покажите этот магнит | أظهر هذا المغناطيس
Show this magnet at checkout | Mostre este ímã no caixa | Muestra este imán al pagar | Montrez cet aimant en caisse | Ipakita ang magnet na ito sa pagbabayad | Xuất trình nam châm này khi thanh toán | 结账时出示此磁贴 | 결제 시 이 자석을 보여 주세요 | Покажите этот магнит на кассе | أظهر هذا المغناطيس عند الدفع
Book online or call | Agende online ou ligue | Reserva en línea o llama | Réservez en ligne ou appelez | Mag-book online o tumawag | Đặt lịch online hoặc gọi | 在线预约或致电 | 온라인 예약 또는 전화 | Запишитесь онлайн или позвоните | احجز عبر الإنترنت أو اتصل
Book online anytime | Agende online quando quiser | Reserva en línea cuando quieras | Réservez en ligne à tout moment | Mag-book online anumang oras | Đặt lịch online bất cứ lúc nào | 随时在线预约 | 언제든 온라인 예약 | Запись онлайн в любое время | احجز عبر الإنترنت في أي وقت
Walk-ins welcome | Sem hora marcada | Sin cita previa | Sans rendez-vous | Walk-in welcome | Không cần hẹn trước | 无需预约 | 예약 없이 방문 환영 | Без записи | نستقبل بدون موعد
No appointment needed. | Sem precisar agendar. | Sin necesidad de cita. | Sans rendez-vous. | Hindi kailangan ng appointment. | Không cần hẹn trước. | 无需预约。 | 예약 필요 없어요. | Без записи. | لا حاجة إلى موعد.
every Tuesday | toda terça | cada martes | chaque mardi | tuwing Martes | mỗi thứ Ba | 每周二 | 매주 화요일 | каждый вторник | كل ثلاثاء
Members | Sócios | Socios | Membres | Members | Hội viên | 会员 | 회원 | Участники | الأعضاء
Poison control | Centro de intoxicações | Control de envenenamientos | Centre antipoison | Poison control | Trung tâm chống độc | 中毒急救 | 중독 상담 | Токсикологический центр | مركز السموم
GO! | Vai! | ¡Vamos! | Allez ! | Go! | Cố lên! | 加油！ | 파이팅! | Вперёд! | هيا!
A/C | Ar-condicionado | Aire acondicionado | Clim | A/C | Điều hòa | 空调 | 에어컨 | Кондиционер | التكييف
Happy holidays | Boas festas | Felices fiestas | Joyeuses fêtes | Maligayang pista | Chúc mừng ngày lễ | 节日快乐 | 즐거운 연휴 | С праздниками | أعياد سعيدة
""")))
