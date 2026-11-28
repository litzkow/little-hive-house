"""Beauty & fitness. Business names stay as they are."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
HAIR | Cabelo | Cabello | Coiffure | Buhok | Tóc | 美发 | 헤어 | Волосы | الشعر
CUT | Corte | Corte | Coupe | Gupit | Cắt | 剪发 | 커트 | Стрижка | قص
COLOR | Coloração | Color | Couleur | Kulay | Nhuộm | 染发 | 염색 | Окрашивание | الصبغة
NAILS | Unhas | Uñas | Ongles | Kuko | Móng | 美甲 | 네일 | Ногти | الأظافر
LASHES | Cílios | Pestañas | Cils | Pilikmata | Mi | 睫毛 | 속눈썹 | Ресницы | الرموش
BROWS | Sobrancelhas | Cejas | Sourcils | Kilay | Lông mày | 眉毛 | 눈썹 | Брови | الحواجب
We love\\nour clients | Amamos\\nnossos clientes | Amamos a\\nnuestros clientes | Nous aimons\\nnos clients | Mahal namin\\nang aming kliyente | Chúng tôi yêu\\nkhách hàng | 我们爱\\n我们的顾客 | 고객님을\\n사랑해요 | Мы любим\\nнаших клиентов | نحب\\nعملاءنا
Happy Valentine’s Day from your favorite salon. | Feliz Dia dos Namorados do seu salão favorito. | Feliz San Valentín de parte de tu salón favorito. | Joyeuse Saint-Valentin de la part de votre salon préféré. | Happy Valentine’s mula sa paborito mong salon. | Chúc mừng Valentine từ tiệm tóc bạn yêu thích. | 你最爱的沙龙祝你情人节快乐。 | 단골 살롱이 전하는 해피 발렌타인. | С Днём святого Валентина от вашего любимого салона. | عيد حب سعيد من صالونك المفضّل.
BLOWOUT | Escova | Brushing | Brushing | Blowout | Sấy tạo kiểu | 吹造型 | 드라이 | Укладка | تسريحة بالسشوار
BLOWOUTS | Escovas | Brushing | Brushings | Blowout | Sấy tạo kiểu | 吹造型 | 드라이 | Укладки | تسريحات بالسشوار
your first color | sua primeira coloração | tu primer color | votre première couleur | ang unang kulay mo | lần nhuộm đầu tiên | 首次染发 | 첫 염색 | ваше первое окрашивание | صبغتك الأولى
Good hair\\nday, every day. | Cabelo lindo\\ntodo dia. | Buen día de pelo,\\ntodos los días. | Belle coiffure,\\ntous les jours. | Magandang buhok,\\naraw-araw. | Tóc đẹp\\nmỗi ngày. | 每天都是\\n好发型日。 | 매일매일\\n굿 헤어 데이. | Отличная причёска\\nкаждый день. | شعر جميل\\nكل يوم.
Cuts | Cortes | Cortes | Coupes | Gupit | Cắt tóc | 剪发 | 커트 | Стрижки | قص الشعر
Fresh look,\\nnew you. | Visual novo,\\nnova você. | Nuevo look,\\nnueva tú. | Nouveau look,\\nnouvelle vous. | Bagong look,\\nbagong ikaw. | Diện mạo mới,\\ncon người mới. | 新造型，\\n新的你。 | 새로운 스타일,\\n새로운 나. | Новый образ —\\nновая вы. | إطلالة جديدة،\\nأنتِ الجديدة.
Bridal | Noivas | Novias | Mariées | Bridal | Cô dâu | 新娘造型 | 웨딩 | Свадебные образы | العرائس
SHAVES | Barba feita | Afeitado | Rasage | Ahit | Cạo râu | 剃须 | 면도 | Бритьё | الحلاقة
BEARDS | Barbas | Barbas | Barbes | Balbas | Râu | 胡须 | 수염 | Бороды | اللحى
BARBERSHOP | Barbearia | Barbería | Barbier | Barberya | Tiệm cắt tóc nam | 理发店 | 바버숍 | Барбершоп | صالون حلاقة
Fresh\\ncut? | Corte\\nnovo? | ¿Corte\\nnuevo? | Nouvelle\\ncoupe ? | Bagong\\ngupit? | Cắt tóc\\nmới? | 来个\\n新发型？ | 새로\\n자를까? | Свежая\\nстрижка? | قصة\\nجديدة؟
Book your chair in 30 seconds. | Reserve sua cadeira em 30 segundos. | Reserva tu silla en 30 segundos. | Réservez votre fauteuil en 30 secondes. | I-book ang upuan mo sa 30 segundo. | Đặt ghế trong 30 giây. | 30秒预约你的座位。 | 30초 만에 예약하세요. | Запишитесь за 30 секунд. | احجز كرسيك في 30 ثانية.
FADES | Degradês | Degradados | Dégradés | Fade | Kiểu fade | 渐变发型 | 페이드 | Фейды | التدرج
HOT TOWEL | Toalha quente | Toalla caliente | Serviette chaude | Hot towel | Khăn nóng | 热毛巾 | 핫 타월 | Горячее полотенце | منشفة ساخنة
YOUR 10TH CUT | Seu 10º corte | Tu 10.º corte | Votre 10e coupe | Ang ika-10 mong gupit | Lần cắt thứ 10 | 第10次理发 | 10번째 커트 | Ваша 10-я стрижка | قصتك العاشرة
Look sharp. | Fique na estica. | Luce impecable. | Soyez impeccable. | Look sharp. | Luôn bảnh bao. | 帅气出众。 | 멋지게. | Выгляди круто. | كن أنيقًا.
Beard trims | Aparo de barba | Arreglo de barba | Taille de barbe | Beard trim | Tỉa râu | 修胡须 | 수염 다듬기 | Стрижка бороды | تهذيب اللحية
Hot towel shaves | Barba com toalha quente | Afeitado con toalla caliente | Rasage à la serviette chaude | Hot towel shave | Cạo râu khăn nóng | 热毛巾剃须 | 핫 타월 면도 | Бритьё с горячим полотенцем | حلاقة بالمنشفة الساخنة
Kids cuts | Corte infantil | Cortes para niños | Coupes enfant | Gupit pambata | Cắt tóc trẻ em | 儿童理发 | 아동 커트 | Детские стрижки | قصات الأطفال
Manicure | Manicure | Manicura | Manucure | Manicure | Làm móng tay | 美甲 | 매니큐어 | Маникюр | مانيكير
Pedicure | Pedicure | Pedicura | Pédicure | Pedicure | Làm móng chân | 足部护理 | 페디큐어 | Педикюр | باديكير
Spa | Spa | Spa | Spa | Spa | Spa | 水疗 | 스파 | Спа | سبا
MANI + PEDI | Mão + pé | Mani + pedi | Manucure + pédicure | Mani + pedi | Tay + chân | 手足护理 | 매니 + 페디 | Маникюр + педикюр | مانيكير + باديكير
Nailed\\nit. | Arrasou\\nnas unhas. | Uñas\\nperfectas. | Ongles\\nparfaits. | Nailed\\nit. | Móng\\nhoàn hảo. | 美甲\\n满分。 | 네일\\n완벽. | Ногти —\\nидеал. | أظافر\\nمثالية.
Gel manicure | Esmaltação em gel | Manicura en gel | Manucure gel | Gel manicure | Sơn gel | 凝胶美甲 | 젤 네일 | Гель-маникюр | مانيكير جل
Acrylics | Unhas de acrílico | Uñas acrílicas | Ongles en acrylique | Acrylic | Móng bột | 水晶甲 | 아크릴 네일 | Акриловые ногти | أظافر أكريليك
Nail art | Nail art | Arte en uñas | Nail art | Nail art | Vẽ móng | 美甲彩绘 | 네일 아트 | Дизайн ногтей | رسم على الأظافر
Botox | Botox | Bótox | Botox | Botox | Botox | 肉毒素 | 보톡스 | Ботокс | بوتوكس
Facials | Limpeza de pele | Faciales | Soins du visage | Facial | Chăm sóc da mặt | 面部护理 | 페이셜 | Уход за лицом | تنظيف البشرة
Laser | Laser | Láser | Laser | Laser | Laser | 激光 | 레이저 | Лазер | ليزر
FIRST FACIAL | Primeira limpeza de pele | Primer facial | Premier soin du visage | Unang facial | Lần chăm sóc da đầu tiên | 首次面部护理 | 첫 페이셜 | Первый уход за лицом | أول تنظيف للبشرة
any facial | qualquer limpeza de pele | cualquier facial | tout soin du visage | anumang facial | mọi liệu trình da mặt | 任意面部护理 | 모든 페이셜 | любой уход за лицом | أي تنظيف للبشرة
Glow\\nup. | Brilhe\\nmais. | Brilla\\nmás. | Rayonnez. | Glow\\nup. | Rạng rỡ\\nhơn. | 焕发\\n光彩。 | 빛나게. | Сияй. | تألّقي.
Your best\\nskin. | Sua melhor\\npele. | Tu mejor\\npiel. | Votre plus\\nbelle peau. | Ang pinakamagandang\\nbalat mo. | Làn da\\nđẹp nhất. | 你最好的\\n肌肤。 | 최고의\\n피부. | Ваша лучшая\\nкожа. | أجمل\\nبشرة.
FIRST MASSAGE | Primeira massagem | Primer masaje | Premier massage | Unang masahe | Lần massage đầu | 首次按摩 | 첫 마사지 | Первый массаж | أول تدليك
60-minute massage | massagem de 60 minutos | masaje de 60 minutos | massage de 60 minutes | 60-minutong masahe | massage 60 phút | 60分钟按摩 | 60분 마사지 | 60-минутный массаж | تدليك 60 دقيقة
Relax. Repeat. | Relaxe. Repita. | Relájate. Repite. | Détendez-vous. Recommencez. | Relax. Ulitin. | Thư giãn. Lặp lại. | 放松，再放松。 | 쉬고, 또 쉬고. | Расслабьтесь. Повторите. | استرخِ. كرّر.
Swedish | Sueca | Sueco | Suédois | Swedish | Kiểu Thụy Điển | 瑞典式 | 스웨디시 | Шведский | سويدي
Prenatal | Gestante | Prenatal | Prénatal | Prenatal | Cho bà bầu | 孕期 | 산전 | Для беременных | للحوامل
MASSAGE | Massagem | Masaje | Massage | Masahe | Massage | 按摩 | 마사지 | Массаж | تدليك
BODYWORK | Terapias corporais | Terapia corporal | Soins du corps | Bodywork | Trị liệu cơ thể | 身体理疗 | 바디워크 | Телесные практики | علاج الجسم
Deep tissue | Massagem profunda | Tejido profundo | Massage profond | Deep tissue | Massage mô sâu | 深层组织 | 딥티슈 | Глубокий массаж | الأنسجة العميقة
You deserve\\nthis. | Você\\nmerece. | Te lo\\nmereces. | Vous le\\nméritez. | Deserve\\nmo ito. | Bạn xứng đáng\\nđược thế. | 这是你\\n应得的。 | 당신은\\n누릴 자격이 있어요. | Вы этого\\nзаслуживаете. | أنت\\nتستحق هذا.
24/7 GYM | Academia 24h | Gimnasio 24/7 | Salle 24 h/24 | 24/7 gym | Phòng gym 24/7 | 24小时健身房 | 24시간 헬스장 | Зал 24/7 | نادٍ رياضي 24/7
CLASSES | Aulas | Clases | Cours | Klase | Lớp học | 课程 | 수업 | Занятия | الحصص
TRAINERS | Personal trainers | Entrenadores | Coachs | Trainer | Huấn luyện viên | 教练 | 트레이너 | Тренеры | المدربون
No\\nexcuses. | Sem\\ndesculpas. | Sin\\nexcusas. | Pas\\nd'excuses. | Walang\\ndahilan. | Không\\nlý do. | 没有\\n借口。 | 핑계는\\n없다. | Никаких\\nотговорок. | لا\\nأعذار.
First week free. No contract. | Primeira semana grátis. Sem contrato. | Primera semana gratis. Sin contrato. | Première semaine offerte. Sans engagement. | Libre ang unang linggo. Walang kontrata. | Tuần đầu miễn phí. Không hợp đồng. | 首周免费，无需合约。 | 첫 주 무료. 약정 없음. | Первая неделя бесплатно. Без договора. | الأسبوع الأول مجانًا. بلا عقد.
GROUP CLASSES | Aulas em grupo | Clases grupales | Cours collectifs | Group classes | Lớp nhóm | 团体课 | 그룹 수업 | Групповые занятия | حصص جماعية
HIIT | HIIT | HIIT | HIIT | HIIT | HIIT | HIIT | HIIT | ВИИТ | HIIT
Spin | Bike | Spinning | Vélo | Spin | Đạp xe | 动感单车 | 스피닝 | Сайкл | سبين
Bootcamp | Bootcamp | Bootcamp | Bootcamp | Bootcamp | Bootcamp | 训练营 | 부트캠프 | Буткемп | معسكر تدريبي
Stretch | Alongamento | Estiramiento | Étirements | Stretch | Giãn cơ | 拉伸 | 스트레칭 | Растяжка | تمدد
First class free | Primeira aula grátis | Primera clase gratis | Premier cours offert | Libre ang unang klase | Buổi đầu miễn phí | 首节课免费 | 첫 수업 무료 | Первое занятие бесплатно | الحصة الأولى مجانًا
FIRST WEEK FREE | Primeira semana grátis | Primera semana gratis | Première semaine offerte | Libre ang unang linggo | Tuần đầu miễn phí | 首周免费 | 첫 주 무료 | Первая неделя бесплатно | الأسبوع الأول مجانًا
Open 24/7 | Aberto 24h | Abierto 24/7 | Ouvert 24 h/24 | Bukas 24/7 | Mở cửa 24/7 | 24小时营业 | 24시간 영업 | Открыто 24/7 | مفتوح 24/7
FIRST WEEK | Primeira semana | Primera semana | Première semaine | Unang linggo | Tuần đầu | 首周 | 첫 주 | Первая неделя | الأسبوع الأول
no contract | sem contrato | sin contrato | sans engagement | walang kontrata | không hợp đồng | 无需合约 | 약정 없음 | без договора | بلا عقد
24/7 access | Acesso 24h | Acceso 24/7 | Accès 24 h/24 | 24/7 access | Ra vào 24/7 | 24小时开放 | 24시간 이용 | Доступ 24/7 | دخول 24/7
Personal training | Personal trainer | Entrenamiento personal | Coaching personnel | Personal training | Huấn luyện cá nhân | 私人训练 | 퍼스널 트레이닝 | Персональные тренировки | تدريب شخصي
TRAINER | Personal | Entrenador | Coach | Trainer | Huấn luyện viên | 教练 | 트레이너 | Тренер | المدرب
YOGA | Yoga | Yoga | Yoga | Yoga | Yoga | 瑜伽 | 요가 | Йога | يوغا
PILATES | Pilates | Pilates | Pilates | Pilates | Pilates | 普拉提 | 필라테스 | Пилатес | بيلاتس
MEDITATION | Meditação | Meditación | Méditation | Meditasyon | Thiền | 冥想 | 명상 | Медитация | تأمل
Your first class is on us | Sua primeira aula é por nossa conta | Tu primera clase va por nuestra cuenta | Votre premier cours est offert | Libre namin ang unang klase mo | Buổi đầu tiên chúng tôi mời | 首节课我们请客 | 첫 수업은 저희가 쏩니다 | Первое занятие за наш счёт | حصتك الأولى علينا
BREATHE | Respire | Respira | Respirez | Huminga | Hít thở | 呼吸 | 호흡 | Дыши | تنفّس
Your first class is free | Sua primeira aula é grátis | Tu primera clase es gratis | Votre premier cours est gratuit | Libre ang unang klase mo | Buổi học đầu miễn phí | 首节课免费 | 첫 수업은 무료 | Первое занятие бесплатно | حصتك الأولى مجانية
Breathe\\nin. | Inspire. | Inhala. | Inspirez. | Huminga\\nnang malalim. | Hít\\nvào. | 深\\n呼吸。 | 숨을\\n들이쉬고. | Вдох. | شهيق.
Find your\\nflow. | Encontre\\nseu fluxo. | Encuentra\\ntu flow. | Trouvez\\nvotre flow. | Hanapin ang\\nflow mo. | Tìm dòng chảy\\ncủa bạn. | 找到你的\\n节奏。 | 나만의\\n흐름을. | Найди\\nсвой поток. | جد\\nإيقاعك.
Private sessions | Aulas particulares | Sesiones privadas | Séances privées | Private sessions | Buổi tập riêng | 私教课 | 개인 레슨 | Индивидуальные занятия | جلسات خاصة
Vinyasa 6 pm | Vinyasa 18h | Vinyasa 6 p. m. | Vinyasa 18 h | Vinyasa 6 pm | Vinyasa 6 giờ chiều | 流瑜伽 下午6点 | 빈야사 오후 6시 | Виньяса 18:00 | فينياسا 6 مساءً
Pilates 7 am | Pilates 7h | Pilates 7 a. m. | Pilates 7 h | Pilates 7 am | Pilates 7 giờ sáng | 普拉提 上午7点 | 필라테스 오전 7시 | Пилатес 7:00 | بيلاتس 7 صباحًا
Flow 9 am | Flow 9h | Flow 9 a. m. | Flow 9 h | Flow 9 am | Flow 9 giờ sáng | 流动瑜伽 上午9点 | 플로우 오전 9시 | Флоу 9:00 | فلو 9 صباحًا
Restore 10 am | Restaurativa 10h | Restaurativo 10 a. m. | Restauratif 10 h | Restore 10 am | Phục hồi 10 giờ sáng | 修复瑜伽 上午10点 | 회복 요가 오전 10시 | Восстановление 10:00 | استشفاء 10 صباحًا
Ready to start? | Pronto para começar? | ¿Listo para empezar? | Prêt à commencer ? | Handa ka na? | Sẵn sàng bắt đầu? | 准备好开始了吗？ | 시작할 준비 됐나요? | Готовы начать? | مستعد للبدء؟
Scan for\\na free\\nweek | Escaneie e\\nganhe uma\\nsemana | Escanea y\\ngana una\\nsemana | Scannez pour\\nune semaine\\nofferte | I-scan para\\nsa libreng\\nlinggo | Quét để\\nnhận tuần\\nmiễn phí | 扫码\\n免费体验\\n一周 | 스캔하고\\n무료\\n1주 | Неделя\\nбесплатно —\\nпо коду | امسح\\nلأسبوع\\nمجاني
FREE WEEK | Semana grátis | Semana gratis | Semaine offerte | Libreng linggo | Tuần miễn phí | 免费一周 | 무료 1주 | Бесплатная неделя | أسبوع مجاني
first week of training | primeira semana de treino | primera semana de entrenamiento | première semaine d'entraînement | unang linggo ng training | tuần tập đầu tiên | 首周训练 | 첫 주 트레이닝 | первая неделя тренировок | الأسبوع الأول من التدريب
1-ON-1 TRAINING | Treino individual | Entrenamiento 1 a 1 | Coaching individuel | 1-on-1 training | Tập 1 kèm 1 | 一对一训练 | 1:1 트레이닝 | Индивидуальные тренировки | تدريب فردي
NUTRITION | Nutrição | Nutrición | Nutrition | Nutrisyon | Dinh dưỡng | 营养 | 영양 | Питание | التغذية
Your goals,\\nmy plan. | Seus objetivos,\\nmeu plano. | Tus metas,\\nmi plan. | Vos objectifs,\\nmon plan. | Goals mo,\\nplano ko. | Mục tiêu của bạn,\\nkế hoạch của tôi. | 你的目标，\\n我的计划。 | 당신의 목표,\\n나의 플랜. | Ваши цели —\\nмой план. | أهدافك،\\nخطتي.
Online coaching | Consultoria online | Coaching en línea | Coaching en ligne | Online coaching | Huấn luyện online | 在线指导 | 온라인 코칭 | Онлайн-тренировки | تدريب عبر الإنترنت
FLASH FRIDAY | Sexta do flash | Viernes de flash | Vendredi flash | Flash Friday | Thứ Sáu flash | 周五闪图日 | 플래시 프라이데이 | Флеш-пятница | جمعة الفلاش
flash tattoos | tatuagens flash | tatuajes flash | tatouages flash | flash tattoos | hình xăm flash | 闪图纹身 | 플래시 타투 | флеш-тату | وشوم فلاش
Ink your\\nstory. | Tatue sua\\nhistória. | Tatúa tu\\nhistoria. | Encrez votre\\nhistoire. | I-tattoo ang\\nkuwento mo. | Xăm câu chuyện\\ncủa bạn. | 纹下你的\\n故事。 | 당신의 이야기를\\n새기세요. | Набей свою\\nисторию. | اوشم\\nقصتك.
Custom art | Arte personalizada | Arte personalizado | Créations sur mesure | Custom art | Hình theo yêu cầu | 定制图案 | 맞춤 도안 | Индивидуальные эскизы | تصاميم حسب الطلب
Cover-ups | Coberturas | Cover-ups | Recouvrements | Cover-up | Xăm che | 遮盖纹身 | 커버업 | Перекрытия | تغطية الوشوم
CUSTOM TATTOOS | Tatuagens personalizadas | Tatuajes personalizados | Tatouages sur mesure | Custom tattoos | Hình xăm theo yêu cầu | 定制纹身 | 맞춤 타투 | Тату на заказ | وشوم حسب الطلب
PIERCING | Piercing | Piercing | Piercing | Piercing | Xỏ khuyên | 穿孔 | 피어싱 | Пирсинг | ثقب الجسم
Art that\\nlasts. | Arte que\\ndura. | Arte que\\nperdura. | L'art qui\\ndure. | Sining na\\nnananatili. | Nghệ thuật\\nbền lâu. | 持久的\\n艺术。 | 오래가는\\n예술. | Искусство\\nнавсегда. | فن\\nيدوم.
Fine line | Traço fino | Línea fina | Trait fin | Fine line | Nét mảnh | 细线 | 파인 라인 | Тонкие линии | خطوط رفيعة
""")))
