"""Health & dental. Business names stay as they are."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
2 minutes, twice a day | 2 minutos, duas vezes ao dia | 2 minutos, dos veces al día | 2 minutes, deux fois par jour | 2 minuto, dalawang beses sa isang araw | 2 phút, ngày 2 lần | 每次2分钟，每天两次 | 2분씩, 하루 두 번 | 2 минуты, дважды в день | دقيقتان، مرتين يوميًا
Check a box every time you brush! | Marque um quadradinho toda vez que escovar! | ¡Marca una casilla cada vez que te cepilles! | Cochez une case à chaque brossage ! | Mag-check ng box tuwing magsisipilyo! | Đánh dấu mỗi lần đánh răng! | 每次刷牙就打个勾！ | 양치할 때마다 체크하세요! | Отмечай каждый раз, когда чистишь зубы! | ضع علامة كلما نظّفت أسنانك!
NEW PATIENT SPECIAL | Especial para novos pacientes | Especial para pacientes nuevos | Offre nouveaux patients | Special sa bagong pasyente | Ưu đãi bệnh nhân mới | 新患者特惠 | 신규 환자 특가 | Новым пациентам | عرض المرضى الجدد
exam, X-rays and cleaning | consulta, raio-X e limpeza | examen, radiografías y limpieza | examen, radios et détartrage | exam, X-ray at cleaning | khám, chụp X-quang và cạo vôi | 检查、X光和洁牙 | 검진, 엑스레이, 스케일링 | осмотр, рентген и чистка | فحص وأشعة وتنظيف
Most insurance accepted | Aceitamos a maioria dos convênios | Aceptamos la mayoría de los seguros | La plupart des assurances acceptées | Tinatanggap ang karamihan ng insurance | Nhận hầu hết bảo hiểm | 接受大多数保险 | 대부분의 보험 적용 | Принимаем большинство страховок | نقبل معظم شركات التأمين
Bring a friend, get $50 credit | Traga um amigo e ganhe $50 de crédito | Trae a un amigo y recibe $50 de crédito | Amenez un ami, recevez 50 $ de crédit | Magsama ng kaibigan, may $50 credit ka | Dẫn bạn đến, nhận $50 | 带朋友来，获$50抵扣 | 친구를 데려오면 $50 적립 | Приведите друга — получите $50 | أحضر صديقًا واحصل على رصيد 50$
Time for your checkup? | Hora do seu check-up? | ¿Es hora de tu chequeo? | C'est l'heure de votre bilan ? | Oras na ba ng checkup mo? | Đến lúc khám định kỳ? | 该做检查了吗？ | 검진 받을 때인가요? | Пора на осмотр? | حان وقت فحصك؟
NEW PATIENTS WELCOME | Novos pacientes são bem-vindos | Bienvenidos pacientes nuevos | Nouveaux patients bienvenus | Welcome ang bagong pasyente | Chào đón bệnh nhân mới | 欢迎新患者 | 신규 환자 환영 | Ждём новых пациентов | نرحّب بالمرضى الجدد
Smile brighter. | Sorria mais bonito. | Sonríe más. | Souriez plus fort. | Ngumiti nang mas maliwanag. | Nụ cười rạng rỡ hơn. | 笑得更灿烂。 | 더 환하게 웃어요. | Улыбайтесь ярче. | ابتسم أكثر إشراقًا.
Cleanings | Limpeza | Limpiezas | Détartrages | Cleaning | Cạo vôi răng | 洁牙 | 스케일링 | Чистка | تنظيف الأسنان
Implants | Implantes | Implantes | Implants | Implant | Cấy ghép | 种植牙 | 임플란트 | Импланты | زراعة الأسنان
FAMILY & COSMETIC DENTISTRY | Odontologia familiar e estética | Odontología familiar y estética | Dentisterie familiale et esthétique | Family & cosmetic dentistry | Nha khoa gia đình & thẩm mỹ | 家庭和美容牙科 | 가족 & 미용 치과 | Семейная и эстетическая стоматология | طب الأسنان العائلي والتجميلي
Whitening | Clareamento | Blanqueamiento | Blanchiment | Whitening | Tẩy trắng | 美白 | 미백 | Отбеливание | التبييض
Your smile,\\nour passion. | Seu sorriso,\\nnossa paixão. | Tu sonrisa,\\nnuestra pasión. | Votre sourire,\\nnotre passion. | Ngiti mo,\\nhilig namin. | Nụ cười của bạn,\\nđam mê của chúng tôi. | 你的笑容，\\n我们的热情。 | 당신의 미소,\\n우리의 열정. | Ваша улыбка —\\nнаша страсть. | ابتسامتك،\\nشغفنا.
Family & Cosmetic | Familiar e estética | Familiar y estética | Familiale et esthétique | Family & cosmetic | Gia đình & thẩm mỹ | 家庭和美容 | 가족 & 미용 | Семейная и эстетическая | عائلي وتجميلي
ORTHODONTICS | Ortodontia | Ortodoncia | Orthodontie | Orthodontics | Chỉnh nha | 正畸 | 교정 | Ортодонтия | تقويم الأسنان
BRACES | Aparelho | Brackets | Appareils | Braces | Niềng răng | 牙套 | 교정기 | Брекеты | التقويم
ALIGNERS | Alinhadores | Alineadores | Gouttières | Aligners | Khay niềng | 隐形牙套 | 투명 교정 | Элайнеры | المقوّمات الشفافة
Smile\\nbigger. | Sorria\\nmais. | Sonríe\\nmás. | Souriez\\nplus grand. | Ngumiti\\nnang malaki. | Cười\\ntươi hơn. | 笑得\\n更开怀。 | 더 크게\\n웃어요. | Улыбайтесь\\nшире. | ابتسم\\nأكثر.
Free consultation and flexible payment plans. | Consulta grátis e parcelamento facilitado. | Consulta gratis y planes de pago flexibles. | Consultation gratuite et paiement flexible. | Libreng konsultasyon at flexible na hulugan. | Tư vấn miễn phí, trả góp linh hoạt. | 免费咨询，分期灵活。 | 무료 상담, 유연한 분할 납부. | Бесплатная консультация и гибкая рассрочка. | استشارة مجانية وخطط دفع مرنة.
consult + 3D scan | consulta + escaneamento 3D | consulta + escaneo 3D | consultation + scan 3D | konsulta + 3D scan | tư vấn + quét 3D | 咨询 + 3D扫描 | 상담 + 3D 스캔 | консультация + 3D-скан | استشارة + مسح ثلاثي الأبعاد
CLEAR ALIGNERS | Alinhadores invisíveis | Alineadores transparentes | Gouttières invisibles | Clear aligners | Khay niềng trong suốt | 隐形牙套 | 투명 교정기 | Прозрачные элайнеры | مقوّمات شفافة
Straight to\\nthe point. | Direto ao\\nponto. | Directo al\\ngrano. | Droit\\nau but. | Diretso\\nsa punto. | Thẳng\\nvào việc. | 直截\\n了当。 | 바로\\n핵심으로. | Прямо\\nв точку. | مباشرة\\nإلى الهدف.
Retainers | Contenções | Retenedores | Contentions | Retainer | Hàm duy trì | 保持器 | 유지 장치 | Ретейнеры | المثبّتات
FAMILY MEDICINE | Medicina de família | Medicina familiar | Médecine générale | Family medicine | Y khoa gia đình | 家庭医学 | 가정의학과 | Семейная медицина | طب الأسرة
FLU SHOTS | Vacina da gripe | Vacunas contra la gripe | Vaccins antigrippe | Flu shot | Tiêm phòng cúm | 流感疫苗 | 독감 예방주사 | Прививки от гриппа | لقاحات الإنفلونزا
NO WAIT | Sem espera | Sin espera | Sans attente | Walang paghihintay | Không phải chờ | 无需等候 | 대기 없음 | Без очереди | بلا انتظار
walk in for your flu shot | venha tomar sua vacina da gripe | ven por tu vacuna contra la gripe | venez vous faire vacciner contre la grippe | pumunta para sa flu shot mo | ghé tiêm phòng cúm | 随到随打流感疫苗 | 독감 주사, 예약 없이 오세요 | приходите на прививку от гриппа | تعال للقاح الإنفلونزا
We’re here\\nfor you. | Estamos aqui\\npor você. | Estamos aquí\\npara ti. | Nous sommes là\\npour vous. | Nandito kami\\npara sa iyo. | Chúng tôi luôn\\nở đây. | 我们一直\\n在这里。 | 언제나\\n곁에 있어요. | Мы рядом\\nс вами. | نحن هنا\\nمن أجلك.
Checkups | Check-ups | Chequeos | Bilans de santé | Checkup | Khám định kỳ | 体检 | 검진 | Осмотры | الفحوصات
Sick visits | Consultas por doença | Consultas por enfermedad | Consultations | Sick visit | Khám bệnh | 看病 | 진료 | Приём больных | زيارات المرض
Care that\\nfeels like home. | Cuidado que\\nparece de casa. | Atención que\\nse siente como en casa. | Des soins\\ncomme à la maison. | Alagang parang\\nnasa bahay. | Chăm sóc\\nnhư ở nhà. | 像家一样的\\n关怀。 | 집처럼 편안한\\n진료. | Забота,\\nкак дома. | رعاية\\nكأنك في البيت.
Vaccines | Vacinas | Vacunas | Vaccins | Bakuna | Tiêm chủng | 疫苗 | 예방접종 | Прививки | اللقاحات
Telehealth | Teleconsulta | Telemedicina | Téléconsultation | Telehealth | Khám từ xa | 远程问诊 | 원격 진료 | Телемедицина | الرعاية عن بُعد
PEDIATRICS | Pediatria | Pediatría | Pédiatrie | Pediatrics | Nhi khoa | 儿科 | 소아과 | Педиатрия | طب الأطفال
Next checkup | Próximo check-up | Próximo chequeo | Prochain bilan | Susunod na checkup | Lần khám tới | 下次体检 | 다음 검진 | Следующий осмотр | الفحص القادم
Nurse line, 24/7 | Linha de enfermagem 24h | Línea de enfermería 24/7 | Ligne infirmière 24 h/24 | Nurse line, 24/7 | Đường dây y tá 24/7 | 24小时护士热线 | 간호 상담 24시간 | Линия медсестры 24/7 | خط التمريض 24/7
Have an A+ year! | Tenha um ano nota 10! | ¡Que tengas un año de 10! | Passe une année au top ! | Magkaroon ng A+ na taon! | Chúc một năm điểm 10! | 祝你一年满分！ | A+ 같은 한 해 되세요! | Отличного учебного года! | أتمنى لك سنة ممتازة!
Back-to-school checkups are open now. | As consultas de volta às aulas estão abertas. | Ya hay citas para chequeos de regreso a clases. | Les bilans de rentrée sont ouverts. | Bukas na ang back-to-school checkups. | Đã nhận lịch khám đầu năm học. | 开学体检现已开放预约。 | 개학 전 검진 예약 받아요. | Открыта запись на осмотры перед школой. | فحوصات العودة إلى المدرسة متاحة الآن.
BACK TO SCHOOL | Volta às aulas | Regreso a clases | Rentrée | Back to school | Tựu trường | 开学季 | 개학 | Снова в школу | العودة إلى المدرسة
sports physical | exame para esportes | examen deportivo | certificat sportif | sports physical | khám thể thao | 运动体检 | 스포츠 신체검사 | медосмотр для спорта | فحص رياضي
NEWBORN TO 18 | Do nascimento aos 18 | De recién nacidos a 18 | De 0 à 18 ans | Newborn hanggang 18 | Sơ sinh đến 18 tuổi | 新生儿至18岁 | 신생아부터 18세까지 | От рождения до 18 | من الولادة حتى 18
Happy, healthy\\nkids. | Crianças felizes\\ne saudáveis. | Niños felices\\ny sanos. | Des enfants heureux\\net en bonne santé. | Masaya, malusog\\nna mga bata. | Trẻ vui khỏe. | 快乐健康的\\n孩子。 | 행복하고 건강한\\n아이들. | Счастливые\\nи здоровые дети. | أطفال سعداء\\nوأصحّاء.
Well-child visits | Puericultura | Consultas de niño sano | Suivi de l'enfant | Well-child visit | Khám sức khỏe trẻ em | 儿童保健 | 영유아 검진 | Плановые осмотры | زيارات متابعة الطفل
Little ones,\\nbig care. | Pequenos,\\ncuidado grande. | Pequeños,\\ngran cuidado. | Petits patients,\\ngrands soins. | Maliliit,\\nmalaking alaga. | Bé nhỏ,\\nchăm sóc lớn. | 小宝贝，\\n大关怀。 | 작은 아이,\\n큰 보살핌. | Маленьким —\\nбольшая забота. | صغار،\\nورعاية كبيرة.
FEEL BETTER, MOVE BETTER | Sinta-se melhor, mova-se melhor | Siéntete mejor, muévete mejor | Sentez-vous mieux, bougez mieux | Gumanda ang pakiramdam at galaw | Khỏe hơn, vận động tốt hơn | 感觉更好，活动更好 | 더 편하게, 더 자유롭게 | Чувствуйте себя лучше, двигайтесь легче | اشعر بتحسّن وتحرّك أفضل
Back & neck pain | Dor nas costas e no pescoço | Dolor de espalda y cuello | Mal de dos et de cou | Sakit sa likod at leeg | Đau lưng & cổ | 腰颈疼痛 | 허리 & 목 통증 | Боль в спине и шее | آلام الظهر والرقبة
Sports injuries | Lesões esportivas | Lesiones deportivas | Blessures sportives | Sports injuries | Chấn thương thể thao | 运动损伤 | 스포츠 부상 | Спортивные травмы | الإصابات الرياضية
Massage therapy | Massoterapia | Masoterapia | Massothérapie | Massage therapy | Trị liệu massage | 按摩治疗 | 마사지 치료 | Лечебный массаж | العلاج بالتدليك
Same-day visits | Atendimento no mesmo dia | Citas el mismo día | Rendez-vous le jour même | Same-day visit | Khám trong ngày | 当日就诊 | 당일 진료 | Приём в день обращения | زيارات في نفس اليوم
FIRST VISIT | Primeira consulta | Primera visita | Première visite | Unang bisita | Lần khám đầu | 首次就诊 | 첫 방문 | Первый визит | الزيارة الأولى
exam + adjustment | avaliação + ajuste | evaluación + ajuste | examen + ajustement | exam + adjustment | khám + nắn chỉnh | 检查 + 矫正 | 검진 + 교정 | осмотр + коррекция | فحص + تعديل
Back pain?\\nWe got you. | Dor nas costas?\\nA gente resolve. | ¿Dolor de espalda?\\nTe ayudamos. | Mal de dos ?\\nOn s'en occupe. | Masakit ang likod?\\nKami ang bahala. | Đau lưng?\\nCó chúng tôi. | 背痛？\\n交给我们。 | 허리 아파요?\\n저희가 있어요. | Болит спина?\\nПоможем. | ألم الظهر؟\\nنحن هنا.
Move\\nfreely. | Mexa-se\\nlivre. | Muévete\\nlibre. | Bougez\\nlibrement. | Gumalaw\\nnang malaya. | Vận động\\nthoải mái. | 自由\\n活动。 | 자유롭게\\n움직여요. | Двигайтесь\\nсвободно. | تحرّك\\nبحرية.
Massage | Massagem | Masaje | Massage | Masahe | Massage | 按摩 | 마사지 | Массаж | تدليك
FREE SCREEN | Avaliação grátis | Evaluación gratis | Bilan gratuit | Libreng screening | Đánh giá miễn phí | 免费评估 | 무료 검사 | Бесплатный осмотр | فحص مجاني
15-minute injury screen | avaliação de lesão de 15 minutos | evaluación de lesiones de 15 minutos | bilan de blessure de 15 minutes | 15-minutong injury screen | đánh giá chấn thương 15 phút | 15分钟伤情评估 | 15분 부상 검사 | 15-минутная оценка травмы | فحص إصابة 15 دقيقة
PHYSICAL THERAPY | Fisioterapia | Fisioterapia | Kinésithérapie | Physical therapy | Vật lý trị liệu | 物理治疗 | 물리치료 | Физиотерапия | العلاج الطبيعي
SPORTS REHAB | Reabilitação esportiva | Rehabilitación deportiva | Rééducation sportive | Sports rehab | Phục hồi thể thao | 运动康复 | 스포츠 재활 | Спортивная реабилитация | التأهيل الرياضي
Back in\\nthe game. | De volta\\nao jogo. | De vuelta\\nal juego. | De retour\\ndans le jeu. | Balik sa\\nlaro. | Trở lại\\nsân chơi. | 重返\\n赛场。 | 다시\\n경기장으로. | Снова\\nв игре. | عودة\\nإلى اللعب.
After surgery | Pós-cirurgia | Después de cirugía | Après chirurgie | Pagkatapos ng operasyon | Sau phẫu thuật | 术后 | 수술 후 | После операции | بعد الجراحة
Back pain | Dor nas costas | Dolor de espalda | Mal de dos | Sakit sa likod | Đau lưng | 背痛 | 허리 통증 | Боль в спине | ألم الظهر
Balance | Equilíbrio | Equilibrio | Équilibre | Balanse | Thăng bằng | 平衡 | 균형 | Равновесие | التوازن
Eye care & eyewear | Saúde ocular e óculos | Salud visual y lentes | Soins des yeux et lunettes | Eye care at salamin | Chăm sóc mắt & kính | 眼部护理与眼镜 | 눈 건강 & 안경 | Зрение и очки | العناية بالعيون والنظارات
SECOND PAIR | Segundo par | Segundo par | Deuxième paire | Pangalawang pares | Cặp thứ hai | 第二副 | 두 번째 안경 | Вторая пара | الزوج الثاني
your second pair of glasses | seu segundo par de óculos | tu segundo par de lentes | votre deuxième paire de lunettes | ang pangalawang pares mo ng salamin | cặp kính thứ hai | 第二副眼镜 | 두 번째 안경 | ваша вторая пара очков | زوج نظاراتك الثاني
See clearly. | Enxergue bem. | Ve con claridad. | Voyez clair. | Makita nang malinaw. | Nhìn rõ ràng. | 看得清清楚楚。 | 선명하게 보세요. | Видьте ясно. | انظر بوضوح.
Eye exams | Exames de vista | Exámenes de la vista | Examens de la vue | Eye exam | Khám mắt | 视力检查 | 시력 검사 | Проверка зрения | فحص النظر
Contacts | Lentes de contato | Lentes de contacto | Lentilles | Contact lens | Kính áp tròng | 隐形眼镜 | 콘택트렌즈 | Контактные линзы | العدسات اللاصقة
GLASSES | Óculos | Lentes | Lunettes | Salamin | Kính | 眼镜 | 안경 | Очки | النظارات
Look good,\\nsee better. | Fique bem,\\nenxergue melhor. | Luce bien,\\nve mejor. | Soyez beau,\\nvoyez mieux. | Gumanda,\\nmakakita nang mas malinaw. | Đẹp hơn,\\nnhìn rõ hơn. | 好看，\\n看得更清。 | 멋지게,\\n더 선명하게. | Выглядите лучше,\\nвидьте лучше. | أناقة\\nورؤية أوضح.
prescription delivery in town | entrega de receitas na cidade | entrega de recetas en la ciudad | livraison d'ordonnances en ville | delivery ng reseta sa bayan | giao thuốc theo toa nội thành | 市内处方药配送 | 시내 처방약 배달 | доставка лекарств по городу | توصيل الوصفات داخل المدينة
PRESCRIPTIONS | Receitas | Recetas | Ordonnances | Reseta | Thuốc theo toa | 处方药 | 처방약 | Рецепты | الوصفات
Refills made\\neasy. | Renovar receita\\nficou fácil. | Resurtir es\\nfácil. | Renouvellements\\nsimplifiés. | Madaling\\nmag-refill. | Mua lại thuốc\\nthật dễ. | 续药\\n很简单。 | 리필은\\n간편하게. | Продление рецептов —\\nлегко. | تجديد الوصفات\\nبسهولة.
We know your name. | Sabemos seu nome. | Sabemos tu nombre. | On connaît votre nom. | Kilala ka namin. | Chúng tôi nhớ tên bạn. | 我们记得你的名字。 | 이름을 기억하는 약국. | Мы знаем вас по имени. | نعرف اسمك.
Compounding | Manipulação | Fórmulas magistrales | Préparations magistrales | Compounding | Pha chế thuốc | 配药 | 조제 | Изготовление лекарств | تركيب الأدوية
Delivery | Entrega | Entrega a domicilio | Livraison | Delivery | Giao hàng | 送货 | 배달 | Доставка | التوصيل
Vaccinations | Vacinação | Vacunación | Vaccinations | Bakuna | Tiêm chủng | 疫苗接种 | 예방접종 | Вакцинация | التطعيمات
""")))
