"""Churches, schools & teams. Business, church and team names stay as they are."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
CHURCH | Igreja | Iglesia | Église | Simbahan | Nhà thờ | 教会 | 교회 | Церковь | الكنيسة
ALL ARE WELCOME | Todos são bem-vindos | Todos son bienvenidos | Tout le monde est bienvenu | Welcome ang lahat | Chào đón mọi người | 欢迎所有人 | 누구나 환영합니다 | Ждём всех | الجميع مرحَّب بهم
Sundays at 9:00 and 11:00 am | Domingos às 9h e 11h | Domingos a las 9:00 y 11:00 a. m. | Le dimanche à 9 h et 11 h | Linggo, 9:00 at 11:00 am | Chủ nhật lúc 9:00 và 11:00 sáng | 每周日上午9点和11点 | 주일 오전 9시, 11시 | По воскресеньям в 9:00 и 11:00 | الأحد الساعة 9:00 و11:00 صباحًا
Youth group | Grupo de jovens | Grupo de jóvenes | Groupe de jeunes | Youth group | Nhóm thanh niên | 青年团契 | 청년부 | Молодёжная группа | مجموعة الشباب
Events | Eventos | Eventos | Événements | Events | Sự kiện | 活动 | 행사 | События | الفعاليات
Scan to\\njoin us | Escaneie e\\nvenha com a gente | Escanea y\\núnete | Scannez pour\\nnous rejoindre | I-scan para\\nsumama sa amin | Quét để\\ntham gia | 扫码\\n加入我们 | 스캔하고\\n함께해요 | Сканируйте —\\nприсоединяйтесь | امسح\\nوانضم إلينا
Sundays 9 & 11 am | Domingos 9h e 11h | Domingos 9 y 11 a. m. | Dimanche 9 h et 11 h | Linggo 9 at 11 am | Chủ nhật 9 & 11 giờ sáng | 周日上午9点和11点 | 주일 오전 9시 & 11시 | Воскресенье 9:00 и 11:00 | الأحد 9 و11 صباحًا
BRING A FRIEND | Traga um amigo | Trae a un amigo | Amenez un ami | Magsama ng kaibigan | Dẫn theo bạn bè | 带上朋友 | 친구와 함께 | Приведите друга | أحضر صديقًا
coffee & donuts Sunday | café e rosquinhas no domingo | café y donas el domingo | café et beignets le dimanche | kape at donut sa Linggo | cà phê & bánh donut Chủ nhật | 周日咖啡和甜甜圈 | 주일 커피 & 도넛 | кофе и пончики в воскресенье | قهوة ودونات يوم الأحد
Come as\\nyou are. | Venha como\\nvocê é. | Ven como\\neres. | Venez comme\\nvous êtes. | Halika kahit\\nano ka. | Hãy đến\\nnhư chính bạn. | 以本相\\n来就好。 | 있는 모습\\n그대로 오세요. | Приходите\\nтакими, как есть. | تعالَ\\nكما أنت.
Sunday services | Cultos de domingo | Servicios dominicales | Offices du dimanche | Sunday service | Lễ Chủ nhật | 主日崇拜 | 주일 예배 | Воскресные службы | قداسات الأحد
Kids ministry | Ministério infantil | Ministerio infantil | Éveil à la foi | Kids ministry | Mục vụ thiếu nhi | 儿童事工 | 어린이부 | Детское служение | خدمة الأطفال
You belong here. | Aqui é seu lugar. | Este es tu lugar. | Vous êtes chez vous ici. | Dito ka nababagay. | Đây là nơi của bạn. | 这里有你的位置。 | 여기가 당신의 자리예요. | Здесь ваше место. | مكانك هنا.
Bible study 7 pm | Estudo bíblico 19h | Estudio bíblico 7 p. m. | Étude biblique 19 h | Bible study 7 pm | Học Kinh Thánh 7 giờ tối | 查经 晚上7点 | 성경 공부 오후 7시 | Изучение Библии 19:00 | دراسة الكتاب المقدس 7 مساءً
Youth 6:30 pm | Jovens 18h30 | Jóvenes 6:30 p. m. | Jeunes 18 h 30 | Youth 6:30 pm | Thanh niên 6:30 chiều | 青年 晚上6:30 | 청년부 오후 6:30 | Молодёжь 18:30 | الشباب 6:30 مساءً
Kids | Crianças | Niños | Enfants | Mga bata | Thiếu nhi | 儿童 | 어린이 | Дети | الأطفال
During services | Durante os cultos | Durante los servicios | Pendant les offices | Habang may service | Trong giờ lễ | 崇拜期间 | 예배 시간 중 | Во время служб | أثناء القداسات
Because of you, 1,200 families had dinner this year. | Graças a você, 1.200 famílias jantaram este ano. | Gracias a ti, 1,200 familias cenaron este año. | Grâce à vous, 1 200 familles ont dîné cette année. | Dahil sa iyo, 1,200 pamilya ang nakapaghapunan ngayong taon. | Nhờ bạn, 1.200 gia đình có bữa tối năm nay. | 因为你，今年有1200个家庭吃上了晚餐。 | 덕분에 올해 1,200 가정이 저녁을 먹었어요. | Благодаря вам 1200 семей поужинали в этом году. | بفضلك، تناولت 1200 عائلة العشاء هذا العام.
GIVE TODAY | Doe hoje | Dona hoy | Donnez aujourd'hui | Magbigay ngayon | Quyên góp hôm nay | 今天就捐 | 오늘 기부하세요 | Помогите сегодня | تبرّع اليوم
feeds a family for a week | alimenta uma família por uma semana | alimenta a una familia por una semana | nourrit une famille pendant une semaine | pakain sa isang pamilya nang isang linggo | nuôi một gia đình trong một tuần | 让一个家庭吃饱一周 | 한 가정의 일주일 식사 | накормит семью на неделю | يُطعم عائلة لمدة أسبوع
TOGETHER WE GIVE | Juntos a gente doa | Juntos damos | Ensemble, on donne | Sama-sama tayong magbigay | Cùng nhau sẻ chia | 齐心捐助 | 함께 나눠요 | Вместе помогаем | معًا نعطي
Volunteer | Seja voluntário | Sé voluntario | Devenez bénévole | Mag-volunteer | Tình nguyện | 志愿服务 | 자원봉사 | Волонтёрство | تطوّع
Donate | Doe | Dona | Faites un don | Mag-donate | Quyên góp | 捐款 | 기부 | Пожертвовать | تبرّع
Every gift\\nmatters. | Toda doação\\nimporta. | Cada donación\\ncuenta. | Chaque don\\ncompte. | Mahalaga ang\\nbawat bigay. | Mỗi món quà\\nđều quý. | 每份心意\\n都重要。 | 모든 기부가\\n소중해요. | Важен\\nкаждый дар. | كل عطاء\\nمهم.
Food drives | Arrecadação de alimentos | Colectas de alimentos | Collectes alimentaires | Food drive | Quyên góp thực phẩm | 食物募捐 | 음식 나눔 | Сбор продуктов | حملات جمع الطعام
DAYCARE | Creche | Guardería | Crèche | Daycare | Nhà trẻ | 托儿所 | 어린이집 | Ясли | حضانة
PRE-K | Pré-escola | Preescolar | Maternelle | Pre-K | Mẫu giáo | 学前班 | 유치원 | Подготовка к школе | ما قبل المدرسة
AFTER SCHOOL | Contraturno | Después de clases | Périscolaire | After school | Sau giờ học | 课后托管 | 방과 후 | Продлёнка | ما بعد المدرسة
Little minds,\\nbig days. | Mentes pequenas,\\ndias grandes. | Mentes pequeñas,\\ngrandes días. | Petites têtes,\\ngrandes journées. | Maliit na isip,\\nmalaking araw. | Trí óc nhỏ,\\nngày tuyệt vời. | 小小头脑，\\n精彩每天。 | 작은 머리,\\n큰 하루. | Маленькие умы —\\nбольшие дни. | عقول صغيرة،\\nأيام كبيرة.
Now enrolling for fall. Ages 6 weeks to 12. | Matrículas abertas para o segundo semestre. De 6 semanas a 12 anos. | Inscripciones abiertas para otoño. De 6 semanas a 12 años. | Inscriptions ouvertes pour la rentrée. De 6 semaines à 12 ans. | Bukas na ang enrollment para sa fall. Edad 6 na linggo hanggang 12. | Đang nhận ghi danh mùa thu. Từ 6 tuần đến 12 tuổi. | 秋季招生中。6周至12岁。 | 가을 학기 모집 중. 생후 6주~12세. | Идёт набор на осень. От 6 недель до 12 лет. | التسجيل مفتوح للخريف. من 6 أسابيع إلى 12 سنة.
ENROLL BY MAY | Matricule-se até maio | Inscríbete antes de mayo | Inscrivez-vous avant mai | Mag-enroll bago Mayo | Ghi danh trước tháng 5 | 5月前报名 | 5월까지 등록 | Запишитесь до мая | سجّل قبل مايو
Registration | Matrícula | Inscripción | Inscription | Registration | Ghi danh | 报名费 | 등록비 | Запись | التسجيل
Now\\nenrolling! | Matrículas\\nabertas! | ¡Inscripciones\\nabiertas! | Inscriptions\\nouvertes ! | Bukas na ang\\nenrollment! | Đang\\nghi danh! | 招生\\n进行中！ | 지금\\n모집 중! | Идёт\\nнабор! | التسجيل\\nمفتوح!
Infants | Bebês | Bebés | Bébés | Sanggol | Trẻ sơ sinh | 婴儿 | 영아 | Младенцы | الرضّع
Drop-off | Entrada | Entrada | Arrivée | Drop-off | Đưa đến | 送园 | 등원 | Приход | التوصيل
Pick-up | Saída | Salida | Départ | Pick-up | Đón về | 接园 | 하원 | Уход | الاستلام
Lunch | Almoço | Comida | Déjeuner | Tanghalian | Bữa trưa | 午餐 | 점심 | Обед | الغداء
Nap | Soneca | Siesta | Sieste | Idlip | Ngủ trưa | 午睡 | 낮잠 | Тихий час | القيلولة
Summer camp | Colônia de férias | Campamento de verano | Centre de loisirs d'été | Summer camp | Trại hè | 夏令营 | 여름 캠프 | Летний лагерь | المخيم الصيفي
Math | Matemática | Matemáticas | Maths | Math | Toán | 数学 | 수학 | Математика | الرياضيات
Reading | Leitura | Lectura | Lecture | Pagbasa | Đọc | 阅读 | 독서 | Чтение | القراءة
Test prep | Preparação para provas | Preparación de exámenes | Préparation aux examens | Test prep | Luyện thi | 备考 | 시험 대비 | Подготовка к экзаменам | التحضير للاختبارات
FIRST SESSION | Primeira aula | Primera sesión | Première séance | Unang session | Buổi đầu | 首次课程 | 첫 수업 | Первое занятие | الجلسة الأولى
assessment + session | avaliação + aula | evaluación + sesión | évaluation + séance | assessment + session | đánh giá + buổi học | 评估 + 课程 | 진단 + 수업 | диагностика + занятие | تقييم + جلسة
Grades\\nup! | Notas\\nlá em cima! | ¡Calificaciones\\narriba! | Les notes\\nmontent ! | Taas ang\\ngrado! | Điểm số\\ntăng vọt! | 成绩\\n提升！ | 성적\\n쑥쑥! | Оценки\\nвверх! | الدرجات\\nإلى الأعلى!
Learning\\nmade fun. | Aprender\\nficou divertido. | Aprender\\nes divertido. | Apprendre\\nen s'amusant. | Masayang\\nmatuto. | Học mà\\nvui. | 让学习\\n变有趣。 | 즐겁게\\n배워요. | Учиться\\nвесело. | التعلّم\\nبمتعة.
SAT & ACT | SAT e ACT | SAT y ACT | SAT et ACT | SAT at ACT | SAT & ACT | SAT和ACT | SAT & ACT | SAT и ACT | SAT وACT
Home | Casa | Local | Domicile | Home | Sân nhà | 主场 | 홈 | Дома | على أرضنا
Homecoming! | Jogo da volta às aulas! | ¡Homecoming! | Homecoming ! | Homecoming! | Ngày hội trở về! | 返校节！ | 홈커밍! | Встреча выпускников! | حفل العودة!
PROUD SPONSOR | Patrocinador orgulhoso | Orgulloso patrocinador | Fier partenaire | Proud sponsor | Nhà tài trợ tự hào | 荣誉赞助商 | 자랑스러운 후원사 | Гордый спонсор | الراعي الفخور
THANKS TO OUR SPONSOR | Obrigado ao nosso patrocinador | Gracias a nuestro patrocinador | Merci à notre partenaire | Salamat sa aming sponsor | Cảm ơn nhà tài trợ | 感谢赞助商 | 후원사에 감사드립니다 | Спасибо нашему спонсору | شكرًا لراعينا
SPRING 2027 SEASON | Temporada de primavera 2027 | Temporada de primavera 2027 | Saison printemps 2027 | Spring 2027 season | Mùa giải xuân 2027 | 2027春季赛季 | 2027 봄 시즌 | Весенний сезон 2027 | موسم ربيع 2027
Games | Jogos | Partidos | Matchs | Laro | Trận đấu | 比赛 | 경기 | Игры | المباريات
Practices | Treinos | Entrenamientos | Entraînements | Practice | Buổi tập | 训练 | 연습 | Тренировки | التمارين
Game\\nday! | Dia de\\njogo! | ¡Día de\\npartido! | Jour de\\nmatch ! | Game\\nday! | Ngày\\nthi đấu! | 比赛\\n日！ | 경기\\n날! | День\\nигры! | يوم\\nالمباراة!
Tournaments | Torneios | Torneos | Tournois | Torneo | Giải đấu | 锦标赛 | 토너먼트 | Турниры | البطولات
Fundraisers | Arrecadações | Recaudaciones | Collectes de fonds | Fundraiser | Gây quỹ | 筹款活动 | 모금 행사 | Сбор средств | جمع التبرعات
Dance like everyone’s watching. | Dance como se todos estivessem olhando. | Baila como si todos te vieran. | Dansez comme si tout le monde regardait. | Sumayaw na parang nanonood ang lahat. | Hãy nhảy như cả thế giới đang xem. | 尽情跳吧，就像大家都在看。 | 모두가 보는 것처럼 춤춰요. | Танцуй так, будто все смотрят. | ارقص كأن الجميع يشاهد.
Ballet | Balé | Ballet | Danse classique | Ballet | Ba lê | 芭蕾 | 발레 | Балет | باليه
Piano | Piano | Piano | Piano | Piano | Piano | 钢琴 | 피아노 | Фортепиано | بيانو
DANCE | Dança | Danza | Danse | Sayaw | Múa | 舞蹈 | 댄스 | Танцы | الرقص
GUITAR | Violão | Guitarra | Guitare | Gitara | Guitar | 吉他 | 기타 | Гитара | الغيتار
VOICE | Canto | Canto | Chant | Pagkanta | Thanh nhạc | 声乐 | 보컬 | Вокал | الغناء
Hip hop | Hip-hop | Hip hop | Hip-hop | Hip hop | Hip hop | 嘻哈 | 힙합 | Хип-хоп | هيب هوب
Find your\\nrhythm. | Encontre\\nseu ritmo. | Encuentra\\ntu ritmo. | Trouvez\\nvotre rythme. | Hanapin ang\\nritmo mo. | Tìm nhịp điệu\\ncủa bạn. | 找到你的\\n节奏。 | 나만의\\n리듬을. | Найди\\nсвой ритм. | جد\\nإيقاعك.
Ballet 4 pm | Balé 16h | Ballet 4 p. m. | Danse classique 16 h | Ballet 4 pm | Ba lê 4 giờ chiều | 芭蕾 下午4点 | 발레 오후 4시 | Балет 16:00 | باليه 4 مساءً
Hip hop 5 pm | Hip-hop 17h | Hip hop 5 p. m. | Hip-hop 17 h | Hip hop 5 pm | Hip hop 5 giờ chiều | 嘻哈 下午5点 | 힙합 오후 5시 | Хип-хоп 17:00 | هيب هوب 5 مساءً
Piano 4 pm | Piano 16h | Piano 4 p. m. | Piano 16 h | Piano 4 pm | Piano 4 giờ chiều | 钢琴 下午4点 | 피아노 오후 4시 | Фортепиано 16:00 | بيانو 4 مساءً
Tiny tots 10 am | Baby class 10h | Pequeñitos 10 a. m. | Tout-petits 10 h | Tiny tots 10 am | Bé nhỏ 10 giờ sáng | 幼儿班 上午10点 | 꼬마반 오전 10시 | Малыши 10:00 | الصغار 10 صباحًا
""")))
