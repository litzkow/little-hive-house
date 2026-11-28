"""Home services. Business names stay as they are."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
HOUSE CLEANING | Faxina residencial | Limpieza de casas | Ménage à domicile | Paglilinis ng bahay | Dọn nhà | 家居清洁 | 집 청소 | Уборка домов | تنظيف المنازل
MOVE-OUT | Mudança | Mudanzas | Fin de bail | Move-out | Dọn khi chuyển đi | 搬出清洁 | 이사 청소 | После переезда | عند الانتقال
OFFICES | Escritórios | Oficinas | Bureaux | Opisina | Văn phòng | 办公室 | 사무실 | Офисы | المكاتب
Come home\\nto clean. | Chegue em casa\\ne encontre tudo limpo. | Vuelve a casa\\ny todo limpio. | Rentrez dans\\nune maison propre. | Umuwi sa\\nmalinis na bahay. | Về nhà\\nthấy sạch tinh. | 回家就是\\n一尘不染。 | 깨끗한 집으로\\n퇴근하세요. | Возвращайтесь\\nв чистоту. | عُد إلى\\nبيت نظيف.
Weekly | Semanal | Semanal | Hebdomadaire | Lingguhan | Hằng tuần | 每周 | 매주 | Еженедельно | أسبوعيًا
Weekly, every two weeks or once. Insured and background checked. | Semanal, quinzenal ou avulsa. Com seguro e antecedentes verificados. | Semanal, quincenal o una vez. Asegurados y con antecedentes verificados. | Chaque semaine, toutes les deux semaines ou une fois. Assurés et vérifiés. | Lingguhan, kada dalawang linggo o isang beses. Insured at background checked. | Hằng tuần, 2 tuần một lần hoặc một lần. Có bảo hiểm và lý lịch rõ ràng. | 每周、每两周或单次。投保且背景审查。 | 매주, 격주 또는 1회. 보험 가입, 신원 확인 완료. | Раз в неделю, раз в две недели или разово. Со страховкой и проверкой. | أسبوعيًا أو كل أسبوعين أو مرة واحدة. مؤمَّنون وتم التحقق منا.
background checked | antecedentes verificados | antecedentes verificados | vérifiés | background checked | lý lịch rõ ràng | 背景审查 | 신원 확인 | с проверкой | تم التحقق
your first deep clean | sua primeira faxina pesada | tu primera limpieza profunda | votre premier grand ménage | ang unang deep clean mo | lần tổng vệ sinh đầu tiên | 首次深度清洁 | 첫 대청소 | ваша первая генеральная уборка | أول تنظيف عميق
Mention this magnet when you book | Mencione este ímã ao agendar | Menciona este imán al reservar | Mentionnez cet aimant à la réservation | Banggitin ang magnet na ito sa pag-book | Nhắc đến nam châm này khi đặt lịch | 预约时请提及此磁贴 | 예약 시 이 자석을 말씀해 주세요 | Назовите этот магнит при записи | اذكر هذا المغناطيس عند الحجز
WE CLEAN, YOU RELAX | A gente limpa, você relaxa | Nosotros limpiamos, tú descansas | On nettoie, vous vous détendez | Kami ang maglilinis, ikaw ang magre-relax | Chúng tôi dọn, bạn thư giãn | 我们打扫，你放松 | 청소는 저희가, 휴식은 당신이 | Мы убираем — вы отдыхаете | نحن ننظّف وأنت تسترخي
Weekly & biweekly | Semanal e quinzenal | Semanal y quincenal | Hebdo et bimensuel | Lingguhan at kada 2 linggo | Hằng tuần & 2 tuần | 每周和每两周 | 매주 & 격주 | Еженедельно и раз в 2 недели | أسبوعيًا وكل أسبوعين
Deep cleaning | Faxina pesada | Limpieza profunda | Grand ménage | Deep cleaning | Tổng vệ sinh | 深度清洁 | 대청소 | Генеральная уборка | تنظيف عميق
Move-in, move-out | Entrada e saída de imóvel | Entrada y salida | Emménagement, déménagement | Move-in, move-out | Chuyển đến, chuyển đi | 搬入搬出 | 입주·이사 청소 | Въезд и выезд | عند الدخول والخروج
Airbnb turnovers | Limpeza de Airbnb | Limpieza de Airbnb | Ménage Airbnb | Airbnb turnover | Dọn phòng Airbnb | 民宿换房清洁 | 에어비앤비 청소 | Уборка Airbnb | تنظيف Airbnb
Weekly reset | Arrumação semanal | Repaso semanal | Remise à zéro hebdo | Lingguhang ayos | Dọn dẹp hằng tuần | 每周整理 | 주간 정리 | Уборка на неделю | ترتيب أسبوعي
Our 10-minute-a-day list | Nossa lista de 10 minutos por dia | Nuestra lista de 10 minutos al día | Notre liste de 10 minutes par jour | Ang aming 10-minutong listahan bawat araw | Danh sách 10 phút mỗi ngày | 每天10分钟清单 | 하루 10분 청소 목록 | Наш список на 10 минут в день | قائمتنا لعشر دقائق يوميًا
Kitchen counters | Bancada da cozinha | Barras de la cocina | Plans de travail | Counter sa kusina | Mặt bếp | 厨房台面 | 주방 조리대 | Кухонные столешницы | أسطح المطبخ
Bathrooms | Banheiros | Baños | Salles de bain | Banyo | Phòng tắm | 卫生间 | 욕실 | Ванные | الحمّامات
Dust & vacuum | Tirar o pó e aspirar | Sacudir y aspirar | Poussière et aspirateur | Alikabok at vacuum | Lau bụi & hút bụi | 除尘和吸尘 | 먼지 & 청소기 | Пыль и пылесос | الغبار والمكنسة
Laundry | Roupa | Ropa | Lessive | Labahan | Giặt đồ | 洗衣 | 빨래 | Стирка | الغسيل
Floors | Chão | Pisos | Sols | Sahig | Sàn nhà | 地板 | 바닥 | Полы | الأرضيات
DEEP | Pesada | Profunda | Grand | Deep | Tổng | 深度 | 대청소 | Генеральная | عميق
Insured and bonded | Com seguro e garantia | Asegurados y afianzados | Assurés et cautionnés | Insured at bonded | Có bảo hiểm & bảo lãnh | 投保并有担保 | 보험·보증 완비 | Застрахованы и гарантированы | مؤمَّنون ومكفولون
We clean,\\nyou relax. | A gente limpa,\\nvocê relaxa. | Nosotros limpiamos,\\ntú descansas. | On nettoie,\\nvous soufflez. | Kami ang maglilinis,\\nikaw ang magre-relax. | Chúng tôi dọn,\\nbạn thư giãn. | 我们打扫，\\n你放松。 | 청소는 저희가,\\n휴식은 당신이. | Мы убираем —\\nвы отдыхаете. | نحن ننظّف،\\nوأنت تسترخي.
HEATING | Aquecimento | Calefacción | Chauffage | Heating | Sưởi | 供暖 | 난방 | Отопление | التدفئة
COOLING | Ar-condicionado | Aire acondicionado | Climatisation | Cooling | Làm mát | 制冷 | 냉방 | Кондиционирование | التبريد
No heat?\\nNo AC? | Sem aquecimento?\\nSem ar? | ¿Sin calefacción?\\n¿Sin aire? | Pas de chauffage ?\\nPas de clim ? | Walang heater?\\nWalang AC? | Không có sưởi?\\nHỏng máy lạnh? | 没暖气？\\n没空调？ | 난방 고장?\\n에어컨 고장? | Нет тепла?\\nНет холода? | لا تدفئة؟\\nلا تكييف؟
Filter changes | Troca de filtros | Cambios de filtro | Changements de filtre | Pagpalit ng filter | Thay lọc | 更换滤网 | 필터 교체 | Замена фильтров | تغيير الفلاتر
Every 90 days. Write the date here. | A cada 90 dias. Escreva a data aqui. | Cada 90 días. Escribe la fecha aquí. | Tous les 90 jours. Notez la date ici. | Kada 90 araw. Isulat ang petsa dito. | Mỗi 90 ngày. Ghi ngày vào đây. | 每90天一次。在此写下日期。 | 90일마다. 여기에 날짜를 적으세요. | Каждые 90 дней. Впишите дату. | كل 90 يومًا. اكتب التاريخ هنا.
Size | Tamanho | Tamaño | Taille | Sukat | Kích cỡ | 尺寸 | 사이즈 | Размер | المقاس
Changed | Trocado | Cambiado | Changé | Pinalitan | Đã thay | 更换日期 | 교체일 | Заменён | تم التغيير
Tune-up | Revisão | Mantenimiento | Révision | Tune-up | Bảo dưỡng | 保养 | 점검 | Обслуживание | الصيانة
Every spring | Toda primavera | Cada primavera | Chaque printemps | Tuwing tagsibol | Mỗi mùa xuân | 每年春季 | 매년 봄 | Каждую весну | كل ربيع
Thankful for you | Gratos por você | Agradecidos contigo | Merci pour vous | Nagpapasalamat sa iyo | Biết ơn bạn | 感谢有你 | 감사합니다 | Благодарим вас | ممتنّون لك
Thank you for choosing a small, local business. | Obrigado por escolher um pequeno negócio local. | Gracias por elegir un pequeño negocio local. | Merci d'avoir choisi une petite entreprise locale. | Salamat sa pagpili ng maliit at lokal na negosyo. | Cảm ơn vì đã chọn một doanh nghiệp nhỏ địa phương. | 感谢您选择本地小店。 | 작은 동네 업체를 선택해 주셔서 감사해요. | Спасибо, что выбрали местный малый бизнес. | شكرًا لاختيارك مشروعًا محليًا صغيرًا.
TUNE-UP SPECIAL | Revisão em promoção | Mantenimiento en oferta | Révision en promo | Tune-up special | Ưu đãi bảo dưỡng | 保养特惠 | 점검 특가 | Акция на обслуживание | عرض الصيانة
AC or furnace tune-up | revisão do ar ou do aquecedor | mantenimiento de aire o calefacción | révision clim ou chaudière | tune-up ng AC o furnace | bảo dưỡng máy lạnh hoặc lò sưởi | 空调或暖炉保养 | 에어컨 또는 난방기 점검 | обслуживание кондиционера или котла | صيانة المكيّف أو المدفأة
AC repair | Conserto de ar-condicionado | Reparación de aire | Réparation de clim | AC repair | Sửa máy lạnh | 空调维修 | 에어컨 수리 | Ремонт кондиционеров | إصلاح المكيّفات
Furnaces | Aquecedores | Calefactores | Chaudières | Furnace | Lò sưởi | 暖炉 | 난방기 | Котлы | المدافئ
Heating & air | Aquecimento e ar | Calefacción y aire | Chauffage et clim | Heating at AC | Sưởi & máy lạnh | 暖气和空调 | 냉난방 | Отопление и кондиционеры | التدفئة والتكييف
Change your filter today | Troque seu filtro hoje | Cambia tu filtro hoy | Changez votre filtre aujourd'hui | Palitan ang filter mo ngayon | Hãy thay lọc hôm nay | 今天就换滤网 | 오늘 필터를 교체하세요 | Замените фильтр сегодня | غيّر الفلتر اليوم
PLUMBING | Encanamento | Plomería | Plomberie | Tubero | Sửa ống nước | 水管 | 배관 | Сантехника | السباكة
DRAINS | Ralos | Drenajes | Canalisations | Drain | Cống | 下水道 | 배수구 | Канализация | المصارف
WATER HEATERS | Aquecedores de água | Calentadores | Chauffe-eau | Water heater | Bình nóng lạnh | 热水器 | 온수기 | Водонагреватели | سخانات المياه
Leak? Clog? Flood? | Vazamento? Entupimento? Alagamento? | ¿Fuga? ¿Tapón? ¿Inundación? | Fuite ? Bouchon ? Inondation ? | Tagas? Bara? Baha? | Rò rỉ? Tắc? Ngập? | 漏水？堵塞？进水？ | 누수? 막힘? 침수? | Течь? Засор? Потоп? | تسرّب؟ انسداد؟ فيضان؟
24/7 emergency service | Emergência 24h | Emergencias 24/7 | Urgences 24 h/24 | 24/7 emergency service | Cấp cứu 24/7 | 24小时紧急服务 | 24시간 긴급 출동 | Аварийная служба 24/7 | خدمة طوارئ 24/7
Licensed & insured | Licenciado e com seguro | Con licencia y seguro | Agréé et assuré | Lisensyado at insured | Có giấy phép & bảo hiểm | 持证投保 | 면허·보험 완비 | С лицензией и страховкой | مرخّص ومؤمَّن
SAVE ON YOUR NEXT CALL | Economize no próximo chamado | Ahorra en tu próxima visita | Économisez sur votre prochain appel | Makatipid sa susunod mong tawag | Tiết kiệm lần gọi tới | 下次服务立省 | 다음 출장 할인 | Скидка на следующий вызов | وفّر في طلبك القادم
any repair over $250 | qualquer conserto acima de $250 | cualquier reparación de más de $250 | toute réparation de plus de 250 $ | anumang repair na higit $250 | sửa chữa trên $250 | 任意$250以上维修 | $250 이상 수리 | любой ремонт от $250 | أي إصلاح يتجاوز 250$
Show this magnet to your technician | Mostre este ímã ao técnico | Muestra este imán a tu técnico | Montrez cet aimant au technicien | Ipakita ang magnet na ito sa technician | Xuất trình nam châm này cho thợ | 请向技师出示此磁贴 | 기사님께 이 자석을 보여 주세요 | Покажите магнит мастеру | أظهر هذا المغناطيس للفني
One per visit | Um por visita | Uno por visita | Un par visite | Isa bawat bisita | Mỗi lần một phiếu | 每次限用一次 | 방문당 1회 | Одно на визит | واحد لكل زيارة
Leak? Clog? | Vazamento? Entupimento? | ¿Fuga? ¿Tapón? | Fuite ? Bouchon ? | Tagas? Bara? | Rò rỉ? Tắc? | 漏水？堵塞？ | 누수? 막힘? | Течь? Засор? | تسرّب؟ انسداد؟
Leaks & clogs | Vazamentos e entupimentos | Fugas y tapones | Fuites et bouchons | Tagas at bara | Rò rỉ & tắc nghẽn | 漏水和堵塞 | 누수 & 막힘 | Течи и засоры | التسرّبات والانسدادات
Drain cleaning | Desentupimento | Destape de drenajes | Débouchage | Paglinis ng drain | Thông cống | 疏通下水道 | 배수구 청소 | Прочистка канализации | تنظيف المصارف
Plumber | Encanador | Plomero | Plombier | Tubero | Thợ ống nước | 水管工 | 배관공 | Сантехник | سبّاك
Remodels | Reformas | Remodelaciones | Rénovations | Remodel | Cải tạo | 翻新 | 리모델링 | Ремонт | التجديدات
We fix\\nit fast. | Consertamos\\nrapidinho. | Lo arreglamos\\nrápido. | On répare\\nvite. | Mabilis\\nnamin itong aayusin. | Sửa\\nthật nhanh. | 快速\\n修好。 | 빠르게\\n고쳐 드려요. | Починим\\nбыстро. | نصلحه\\nبسرعة.
RESIDENTIAL | Residencial | Residencial | Résidentiel | Residential | Nhà ở | 住宅 | 주거용 | Жилые | سكني
COMMERCIAL | Comercial | Comercial | Commercial | Commercial | Thương mại | 商业 | 상업용 | Коммерческие | تجاري
Lights out?\\nWe’re on. | Faltou luz?\\nA gente liga. | ¿Sin luz?\\nNosotros la prendemos. | Plus de courant ?\\nOn s'en charge. | Nawalan ng ilaw?\\nKami ang bahala. | Mất điện?\\nCó chúng tôi. | 停电了？\\n我们来。 | 전기 나갔나요?\\n저희가 켜요. | Нет света?\\nВключим. | انقطعت الكهرباء؟\\nنحن هنا.
Panels, outlets, EV chargers, generators. | Quadros, tomadas, carregadores de carro elétrico, geradores. | Tableros, contactos, cargadores para autos eléctricos, generadores. | Tableaux, prises, bornes de recharge, groupes électrogènes. | Panel, outlet, EV charger, generator. | Tủ điện, ổ cắm, sạc xe điện, máy phát. | 配电箱、插座、电动车充电桩、发电机。 | 분전반, 콘센트, 전기차 충전기, 발전기. | Щитки, розетки, зарядки для электромобилей, генераторы. | لوحات ومقابس وشواحن سيارات كهربائية ومولدات.
EV CHARGER | Carregador de carro elétrico | Cargador de auto eléctrico | Borne de recharge | EV charger | Sạc xe điện | 电动车充电桩 | 전기차 충전기 | Зарядка для электромобиля | شاحن سيارة كهربائية
EV charger installation | instalação de carregador de carro elétrico | instalación de cargador eléctrico | installation de borne de recharge | pag-install ng EV charger | lắp sạc xe điện | 安装电动车充电桩 | 전기차 충전기 설치 | установка зарядки | تركيب شاحن السيارة الكهربائية
Panels | Quadros de luz | Tableros | Tableaux | Panel | Tủ điện | 配电箱 | 분전반 | Щитки | اللوحات
Lighting | Iluminação | Iluminación | Éclairage | Ilaw | Chiếu sáng | 照明 | 조명 | Освещение | الإضاءة
Powered\\nby pros. | Energia de\\nprofissional. | Energía de\\nprofesionales. | Branché\\npar des pros. | Pinapagana\\nng mga pro. | Điện từ\\nchuyên gia. | 专业人士\\n为您供电。 | 전문가가\\n책임져요. | Энергия\\nпрофи. | طاقة\\nمن المحترفين.
EV chargers | Carregadores de carro elétrico | Cargadores eléctricos | Bornes de recharge | EV charger | Sạc xe điện | 电动车充电桩 | 전기차 충전기 | Зарядки для электромобилей | شواحن السيارات الكهربائية
Electrician | Eletricista | Electricista | Électricien | Elektrisyan | Thợ điện | 电工 | 전기 기사 | Электрик | كهربائي
FREE INSPECTIONS | Vistorias grátis | Inspecciones gratis | Inspections gratuites | Libreng inspection | Kiểm tra miễn phí | 免费检查 | 무료 점검 | Бесплатный осмотр | فحوصات مجانية
Storm damage | Danos de tempestade | Daños por tormenta | Dégâts de tempête | Pinsala ng bagyo | Hư hại do bão | 风暴损坏 | 폭풍 피해 | Ущерб от бури | أضرار العواصف
Insurance claims | Acionamento de seguro | Reclamos al seguro | Déclarations d'assurance | Insurance claim | Hồ sơ bảo hiểm | 保险理赔 | 보험 청구 | Страховые случаи | مطالبات التأمين
Repairs & leaks | Consertos e goteiras | Reparaciones y goteras | Réparations et fuites | Repair at tagas | Sửa chữa & dột | 维修和漏水 | 수리 & 누수 | Ремонт и протечки | الإصلاحات والتسرّبات
New roofs | Telhados novos | Techos nuevos | Toitures neuves | Bagong bubong | Mái mới | 新屋顶 | 새 지붕 | Новые крыши | أسقف جديدة
Happy 4th! | Feliz 4 de Julho! | ¡Feliz 4 de julio! | Joyeux 4 juillet ! | Happy 4th! | Chúc mừng ngày 4/7! | 独立日快乐！ | 독립기념일 축하해요! | С Днём независимости! | عيد استقلال سعيد!
Proudly serving our neighbors since 1998. | Atendendo nossos vizinhos com orgulho desde 1998. | Sirviendo con orgullo a nuestros vecinos desde 1998. | Fiers de servir nos voisins depuis 1998. | Buong pagmamalaking naglilingkod mula 1998. | Tự hào phục vụ hàng xóm từ năm 1998. | 自1998年起自豪地服务邻里。 | 1998년부터 이웃과 함께해요. | С гордостью служим соседям с 1998 года. | نخدم جيراننا بفخر منذ 1998.
FREE INSPECTION | Vistoria grátis | Inspección gratis | Inspection gratuite | Libreng inspection | Kiểm tra miễn phí | 免费检查 | 무료 점검 | Бесплатный осмотр | فحص مجاني
roof inspection + photos | vistoria do telhado + fotos | inspección del techo + fotos | inspection de toiture + photos | roof inspection + photos | kiểm tra mái + ảnh chụp | 屋顶检查 + 照片 | 지붕 점검 + 사진 | осмотр крыши + фото | فحص السقف + صور
Storm\\ndamage? | Danos da\\ntempestade? | ¿Daños por\\ntormenta? | Dégâts de\\ntempête ? | Napinsala\\nng bagyo? | Hư hại\\ndo bão? | 风暴\\n损坏？ | 폭풍\\n피해? | Ущерб\\nот бури? | أضرار\\nالعاصفة؟
Solid roof,\\nsound sleep. | Telhado firme,\\nsono tranquilo. | Techo firme,\\nsueño tranquilo. | Toit solide,\\nsommeil paisible. | Matibay na bubong,\\nmahimbing na tulog. | Mái vững,\\nngủ ngon. | 屋顶牢固，\\n睡得安稳。 | 튼튼한 지붕,\\n편안한 잠. | Крепкая крыша —\\nкрепкий сон. | سقف متين،\\nنوم هادئ.
Roofing | Telhados | Techos | Toitures | Bubong | Lợp mái | 屋顶 | 지붕 공사 | Кровля | الأسقف
Lawn calendar | Calendário do gramado | Calendario del césped | Calendrier de la pelouse | Kalendaryo ng damuhan | Lịch chăm cỏ | 草坪日历 | 잔디 달력 | Календарь газона | تقويم العشب
Your yard, season by season | Seu quintal, estação por estação | Tu jardín, temporada a temporada | Votre jardin, saison après saison | Ang bakuran mo, bawat season | Sân vườn qua từng mùa | 四季庭院养护 | 계절별 마당 관리 | Ваш двор по сезонам | حديقتك موسمًا بعد موسم
Aerate & seed | Arejar e semear | Airear y sembrar | Aérer et semer | Aerate at magtanim | Xới & gieo hạt | 通气和播种 | 통기 & 파종 | Аэрация и посев | التهوية والبذر
Mow high, water deep | Corte alto, regue fundo | Corta alto, riega profundo | Tondez haut, arrosez en profondeur | Mataas na gupit, malalim na dilig | Cắt cao, tưới sâu | 高修剪，深浇水 | 높게 깎고, 깊게 물 주기 | Косите высоко, поливайте глубоко | قصّ عاليًا واسقِ بعمق
Leaves & fertilize | Folhas e adubo | Hojas y abono | Feuilles et engrais | Dahon at pataba | Lá & bón phân | 清叶和施肥 | 낙엽 & 비료 | Листья и удобрение | الأوراق والتسميد
Winter | Inverno | Invierno | Hiver | Taglamig | Mùa đông | 冬季 | 겨울 | Зима | الشتاء
Rest & plan | Descanso e planejamento | Descanso y planeación | Repos et préparation | Pahinga at plano | Nghỉ & lên kế hoạch | 休养和规划 | 휴식 & 계획 | Отдых и планы | الراحة والتخطيط
LAWN CARE | Cuidado do gramado | Cuidado del césped | Entretien de pelouse | Lawn care | Chăm sóc cỏ | 草坪养护 | 잔디 관리 | Уход за газоном | العناية بالعشب
LANDSCAPING | Paisagismo | Paisajismo | Aménagement paysager | Landscaping | Cảnh quan | 园林景观 | 조경 | Ландшафт | تنسيق الحدائق
MULCH | Cobertura de solo | Mantillo | Paillis | Mulch | Phủ gốc | 覆盖物 | 멀칭 | Мульча | النشارة
Best lawn\\non the block. | O gramado mais\\nbonito da rua. | El mejor césped\\nde la cuadra. | La plus belle\\npelouse du quartier. | Pinakamagandang damuhan\\nsa kalye. | Bãi cỏ đẹp nhất\\nkhu phố. | 街区\\n最美草坪。 | 동네 최고의\\n잔디. | Лучший газон\\nна улице. | أجمل عشب\\nفي الحي.
Weekly mowing from $35. Free estimates. | Corte semanal a partir de $35. Orçamento grátis. | Corte semanal desde $35. Presupuestos gratis. | Tonte hebdo dès 35 $. Devis gratuits. | Lingguhang gupit mula $35. Libreng estimate. | Cắt cỏ hằng tuần từ $35. Báo giá miễn phí. | 每周修剪$35起。免费估价。 | 주간 잔디 깎기 $35부터. 무료 견적. | Еженедельный покос от $35. Оценка бесплатно. | قصّ أسبوعي من 35$. تقديرات مجانية.
MOWING | Corte de grama | Corte de césped | Tonte | Paggupit ng damo | Cắt cỏ | 修剪草坪 | 잔디 깎기 | Покос | قصّ العشب
CLEANUPS | Limpezas | Limpiezas | Nettoyages | Cleanup | Dọn dẹp | 清理 | 정리 | Уборка | التنظيف
FIRST MOW | Primeiro corte | Primer corte | Première tonte | Unang gupit | Lần cắt đầu | 首次修剪 | 첫 잔디 깎기 | Первый покос | القصّ الأول
with a season plan | com plano da estação | con plan de temporada | avec un forfait saison | may season plan | với gói theo mùa | 购买季度计划 | 시즌 플랜 가입 시 | с планом на сезон | مع خطة الموسم
Green\\nmade easy. | Verde sem\\ncomplicação. | Verde sin\\ncomplicaciones. | Le vert\\nen toute simplicité. | Luntian nang\\nmadali. | Xanh mướt\\nthật dễ. | 轻松\\n满园绿。 | 손쉽게\\n푸르게. | Зелень —\\nэто просто. | خضرة\\nبسهولة.
Weekly mowing | Corte semanal | Corte semanal | Tonte hebdomadaire | Lingguhang gupit | Cắt cỏ hằng tuần | 每周修剪 | 주간 잔디 깎기 | Еженедельный покос | قصّ أسبوعي
Mulch & beds | Canteiros e cobertura | Mantillo y jardineras | Paillis et massifs | Mulch at taniman | Phủ gốc & luống | 覆盖和花坛 | 멀칭 & 화단 | Мульча и клумбы | النشارة والأحواض
Leaf cleanup | Limpeza de folhas | Limpieza de hojas | Ramassage des feuilles | Paglinis ng dahon | Dọn lá | 清理落叶 | 낙엽 청소 | Уборка листьев | تنظيف الأوراق
Irrigation | Irrigação | Riego | Arrosage | Patubig | Tưới tiêu | 灌溉 | 관개 | Полив | الري
PEST CONTROL | Dedetização | Control de plagas | Lutte antiparasitaire | Pest control | Diệt côn trùng | 害虫防治 | 해충 방제 | Борьба с вредителями | مكافحة الحشرات
TERMITES | Cupins | Termitas | Termites | Anay | Mối | 白蚁 | 흰개미 | Термиты | النمل الأبيض
MOSQUITOES | Mosquitos | Mosquitos | Moustiques | Lamok | Muỗi | 蚊子 | 모기 | Комары | البعوض
Uninvited guests? | Visitas indesejadas? | ¿Invitados no deseados? | Des invités indésirables ? | May hindi imbitadong bisita? | Khách không mời? | 不速之客？ | 불청객이 있나요? | Незваные гости? | ضيوف غير مدعوين؟
Kid and pet friendly treatments | Tratamentos seguros para crianças e pets | Tratamientos seguros para niños y mascotas | Traitements sans danger pour enfants et animaux | Ligtas sa bata at alaga | An toàn cho trẻ em & thú cưng | 对儿童和宠物安全 | 아이와 반려동물에게 안전한 방제 | Безопасно для детей и питомцев | علاجات آمنة للأطفال والحيوانات
FIRST SERVICE | Primeiro serviço | Primer servicio | Premier passage | Unang serbisyo | Lần dịch vụ đầu | 首次服务 | 첫 서비스 | Первая обработка | الخدمة الأولى
quarterly pest plan | plano trimestral de dedetização | plan trimestral contra plagas | forfait trimestriel | quarterly pest plan | gói diệt côn trùng theo quý | 季度防虫计划 | 분기별 방제 플랜 | ежеквартальный план | خطة فصلية لمكافحة الحشرات
Bug off! | Xô, bicharada! | ¡Fuera, bichos! | Ouste, les insectes ! | Alis, mga insekto! | Biến đi, côn trùng! | 虫虫走开！ | 벌레야 물러가라! | Прочь, жуки! | ابتعدي أيتها الحشرات!
Ants & roaches | Formigas e baratas | Hormigas y cucarachas | Fourmis et cafards | Langgam at ipis | Kiến & gián | 蚂蚁和蟑螂 | 개미 & 바퀴벌레 | Муравьи и тараканы | النمل والصراصير
CLEANING | Limpeza | Limpieza | Nettoyage | Paglilinis | Vệ sinh | 清洁 | 청소 | Чистка | التنظيف
REPAIRS | Consertos | Reparaciones | Réparations | Repair | Sửa chữa | 维修 | 수리 | Ремонт | الإصلاحات
Pool ready\\nall summer. | Piscina pronta\\no verão todo. | Alberca lista\\ntodo el verano. | Piscine prête\\ntout l'été. | Handa ang pool\\nbuong tag-init. | Hồ bơi sẵn sàng\\ncả mùa hè. | 整个夏天\\n泳池都就绪。 | 여름 내내\\n수영장 준비 완료. | Бассейн готов\\nвсё лето. | المسبح جاهز\\nطوال الصيف.
Weekly service plans and openings. | Planos semanais e abertura de temporada. | Planes semanales y apertura de temporada. | Entretien hebdo et mises en service. | Lingguhang service plan at openings. | Gói dịch vụ hằng tuần và mở hồ. | 每周维护计划及开池服务。 | 주간 관리 플랜과 시즌 오픈. | Еженедельное обслуживание и запуск сезона. | خطط خدمة أسبوعية وافتتاح الموسم.
POOL OPENING | Abertura da piscina | Apertura de alberca | Mise en service | Pool opening | Mở hồ bơi | 开池服务 | 수영장 오픈 | Запуск бассейна | افتتاح المسبح
spring opening | abertura de primavera | apertura de primavera | mise en service de printemps | spring opening | mở hồ mùa xuân | 春季开池 | 봄 시즌 오픈 | весенний запуск | افتتاح الربيع
OPENINGS | Aberturas | Aperturas | Mises en service | Opening | Mở hồ | 开池 | 오픈 | Запуск | الافتتاح
Dive in. | Mergulhe. | Échate un clavado. | Plongez. | Lumusong ka. | Nhảy xuống nào. | 跳进来吧。 | 뛰어들어요. | Ныряй. | اقفز.
Weekly cleaning | Limpeza semanal | Limpieza semanal | Nettoyage hebdomadaire | Lingguhang paglilinis | Vệ sinh hằng tuần | 每周清洁 | 주간 청소 | Еженедельная чистка | تنظيف أسبوعي
Openings & closings | Abertura e fechamento | Aperturas y cierres | Ouvertures et fermetures | Opening at closing | Mở & đóng hồ | 开池和封池 | 오픈 & 마감 | Запуск и консервация | الافتتاح والإغلاق
Green-to-clean | Da água verde à limpa | De verde a limpia | Du vert au propre | Green-to-clean | Từ xanh rêu đến sạch | 绿水变清 | 녹조 제거 | Из зелёного в чистый | من الأخضر إلى النظيف
LOCAL | Local | Local | Local | Local | Nội thành | 本地 | 지역 | По городу | محلي
LONG DISTANCE | Longa distância | Larga distancia | Longue distance | Long distance | Đường dài | 长途 | 장거리 | Междугородние | لمسافات طويلة
We lift.\\nYou relax. | A gente carrega.\\nVocê relaxa. | Nosotros cargamos.\\nTú descansas. | On porte.\\nVous soufflez. | Kami ang magbubuhat.\\nIkaw ang magre-relax. | Chúng tôi khuân.\\nBạn thư giãn. | 我们搬，\\n你放松。 | 짐은 저희가.\\n휴식은 당신이. | Мы носим.\\nВы отдыхаете. | نحن نحمل.\\nوأنت تسترخي.
Free quotes. Boxes and packing too. | Orçamento grátis. Caixas e embalagem também. | Presupuestos gratis. También cajas y empaque. | Devis gratuits. Cartons et emballage aussi. | Libreng quote. May kahon at packing din. | Báo giá miễn phí. Có cả thùng và đóng gói. | 免费报价，也提供纸箱和打包。 | 무료 견적. 박스와 포장도 해요. | Бесплатная оценка. Коробки и упаковка тоже. | عروض أسعار مجانية. وصناديق وتغليف أيضًا.
FREE BOXES | Caixas grátis | Cajas gratis | Cartons offerts | Libreng kahon | Thùng miễn phí | 免费纸箱 | 박스 무료 | Коробки бесплатно | صناديق مجانية
boxes with any move | caixas em qualquer mudança | cajas con cualquier mudanza | cartons pour tout déménagement | kahon sa anumang lipat | thùng cho mọi lần chuyển nhà | 任意搬家送纸箱 | 모든 이사에 박스 제공 | коробки при любом переезде | صناديق مع أي نقل
Local moves | Mudanças locais | Mudanzas locales | Déménagements locaux | Local na lipat | Chuyển nhà nội thành | 本地搬家 | 시내 이사 | Переезды по городу | النقل المحلي
Moving made\\neasy. | Mudança\\nsem stress. | Mudarse\\nes fácil. | Le déménagement\\nsimplifié. | Madaling\\nlumipat. | Chuyển nhà\\nthật dễ. | 搬家\\n变轻松。 | 이사를\\n쉽게. | Переезд —\\nэто просто. | الانتقال\\nبسهولة.
Packing | Embalagem | Empaque | Emballage | Packing | Đóng gói | 打包 | 포장 | Упаковка | التغليف
Storage | Guarda-móveis | Almacenaje | Garde-meubles | Storage | Lưu kho | 仓储 | 보관 | Хранение | التخزين
HANDYMAN SERVICES | Marido de aluguel | Servicios de mantenimiento | Petits travaux | Handyman services | Thợ sửa vặt | 家居维修 | 집수리 서비스 | Мастер на час | خدمات الصيانة المنزلية
Drywall & paint | Drywall e pintura | Tablaroca y pintura | Placo et peinture | Drywall at pintura | Vách thạch cao & sơn | 石膏板和油漆 | 석고보드 & 페인트 | Гипсокартон и покраска | الجبس والطلاء
Doors & shelves | Portas e prateleiras | Puertas y repisas | Portes et étagères | Pinto at estante | Cửa & kệ | 门和置物架 | 문 & 선반 | Двери и полки | الأبواب والرفوف
TV mounting | Instalação de TV | Instalación de TV | Fixation de TV | Pag-mount ng TV | Treo TV | 电视安装 | TV 설치 | Монтаж ТВ | تركيب التلفاز
Honey-do lists | Lista de consertos | Lista de pendientes | Petites réparations | Honey-do list | Danh sách việc nhà | 家务清单 | 집안일 목록 | Список дел по дому | قائمة المهام المنزلية
NO JOB TOO SMALL | Nenhum serviço é pequeno demais | Ningún trabajo es pequeño | Aucun travail trop petit | Walang trabahong masyadong maliit | Việc nhỏ cũng làm | 小活也接 | 작은 일도 환영 | Беремся за любую мелочь | لا عمل صغير جدًا
FIRST HOUR | Primeira hora | Primera hora | Première heure | Unang oras | Giờ đầu tiên | 首小时 | 첫 1시간 | Первый час | الساعة الأولى
any job | qualquer serviço | cualquier trabajo | tout travail | anumang trabaho | mọi công việc | 任何工作 | 모든 작업 | любая работа | أي عمل
Honey-do\\nlist? Done. | Lista de\\nconsertos? Feito. | ¿Lista de\\npendientes? Hecho. | Liste des\\npetits travaux ? Fait. | Honey-do\\nlist? Tapos. | Việc nhà?\\nXong hết. | 家务清单？\\n搞定。 | 집안일 목록?\\n끝. | Список дел?\\nГотово. | قائمة المهام؟\\nتمّت.
We fix\\nthe little things. | Consertamos\\nas coisinhas. | Arreglamos\\nlas cosas pequeñas. | On répare\\nles petites choses. | Inaayos namin\\nang maliliit na bagay. | Sửa những\\nthứ nhỏ nhặt. | 小问题\\n我们来修。 | 작은 것도\\n고쳐 드려요. | Чиним\\nмелочи. | نصلح\\nالأشياء الصغيرة.
Smoke detector batteries | Pilhas do detector de fumaça | Pilas del detector de humo | Piles du détecteur de fumée | Baterya ng smoke detector | Pin báo khói | 烟雾报警器电池 | 화재 감지기 배터리 | Батарейки датчика дыма | بطاريات كاشف الدخان
Leaky faucet | Torneira pingando | Llave que gotea | Robinet qui fuit | Tumutulong gripo | Vòi rò rỉ | 漏水的水龙头 | 새는 수도꼭지 | Капающий кран | صنبور يقطر
Squeaky door | Porta rangendo | Puerta que rechina | Porte qui grince | Lumalangitngit na pinto | Cửa kêu cót két | 吱吱响的门 | 삐걱거리는 문 | Скрипучая дверь | باب يصرّ
Hang the shelves | Pendurar as prateleiras | Colgar las repisas | Poser les étagères | Isabit ang estante | Treo kệ | 安装置物架 | 선반 달기 | Повесить полки | تعليق الرفوف
Touch-up paint | Retoque de pintura | Retoque de pintura | Retouches de peinture | Touch-up paint | Sơn dặm | 补漆 | 페인트 터치업 | Подкрасить | ترميم الطلاء
ONE ROOM | Um cômodo | Un cuarto | Une pièce | Isang kuwarto | Một phòng | 一个房间 | 방 하나 | Одна комната | غرفة واحدة
when you paint 3 rooms | ao pintar 3 cômodos | al pintar 3 cuartos | pour 3 pièces peintes | kapag nagpinta ng 3 kuwarto | khi sơn 3 phòng | 粉刷3个房间时 | 방 3개 도색 시 | при покраске 3 комнат | عند طلاء 3 غرف
Fresh coat, fresh start. | Pintura nova, começo novo. | Pintura nueva, nuevo comienzo. | Nouvelle couche, nouveau départ. | Bagong pintura, bagong simula. | Lớp sơn mới, khởi đầu mới. | 新漆新开始。 | 새 페인트, 새 출발. | Свежая краска — новый старт. | طلاء جديد، بداية جديدة.
Cabinets | Armários | Gabinetes | Placards | Cabinet | Tủ | 橱柜 | 수납장 | Шкафы | الخزائن
EXTERIOR | Exterior | Exterior | Extérieur | Exterior | Ngoại thất | 外墙 | 외부 | Фасады | الخارجية
Color your\\nworld. | Pinte seu\\nmundo. | Pinta tu\\nmundo. | Colorez votre\\nmonde. | Kulayan ang\\nmundo mo. | Tô màu\\nthế giới. | 为你的世界\\n上色。 | 당신의 세상을\\n칠해요. | Раскрась\\nсвой мир. | لوّن\\nعالمك.
LOCKSMITH | Chaveiro | Cerrajero | Serrurier | Locksmith | Thợ khóa | 锁匠 | 열쇠 | Слесарь по замкам | الأقفال
HOME | Casa | Casa | Maison | Bahay | Nhà | 住宅 | 주택 | Дом | المنزل
AUTO | Carro | Auto | Auto | Kotse | Ô tô | 汽车 | 자동차 | Авто | السيارات
Locked out? | Ficou trancado do lado de fora? | ¿Te quedaste afuera? | Enfermé dehors ? | Na-lock out? | Bị khóa ngoài? | 被锁门外了？ | 문이 잠겼나요? | Захлопнулась дверь? | أُغلق الباب عليك؟
At your door in 30 minutes, 24/7 | Na sua porta em 30 minutos, 24h | En tu puerta en 30 minutos, 24/7 | À votre porte en 30 minutes, 24 h/24 | Nasa pinto mo sa 30 minuto, 24/7 | Có mặt trong 30 phút, 24/7 | 30分钟上门，全天候 | 30분 내 도착, 24시간 | У вашей двери за 30 минут, 24/7 | عند بابك خلال 30 دقيقة، 24/7
REKEY SPECIAL | Troca de segredo em promoção | Cambio de combinación en oferta | Changement de serrure en promo | Rekey special | Ưu đãi đổi khóa | 换锁芯特惠 | 열쇠 교체 특가 | Акция на перекодировку | عرض تغيير الأقفال
rekey your new home | troque o segredo da casa nova | cambia la combinación de tu casa nueva | changez les serrures de votre nouveau logement | i-rekey ang bago mong bahay | đổi khóa nhà mới | 为新家换锁芯 | 새집 열쇠 교체 | перекодируйте замки в новом доме | غيّر أقفال بيتك الجديد
Lockouts | Abertura de portas | Aperturas | Ouvertures de portes | Lockout | Mở khóa | 开锁 | 잠금 해제 | Вскрытие замков | فتح الأقفال
Rekeying | Troca de segredo | Cambio de combinación | Changement de serrure | Rekey | Đổi khóa | 换锁芯 | 열쇠 교체 | Перекодировка замков | تغيير الأقفال
We open\\ndoors. | Abrimos\\nportas. | Abrimos\\npuertas. | On ouvre\\nles portes. | Nagbubukas kami\\nng pinto. | Chúng tôi\\nmở cửa. | 为你\\n开门。 | 문을\\n열어 드려요. | Открываем\\nдвери. | نفتح\\nالأبواب.
Smart locks | Fechaduras inteligentes | Cerraduras inteligentes | Serrures connectées | Smart lock | Khóa thông minh | 智能锁 | 스마트 도어락 | Умные замки | أقفال ذكية
Car keys | Chaves de carro | Llaves de auto | Clés de voiture | Susi ng kotse | Chìa khóa ô tô | 汽车钥匙 | 자동차 키 | Автоключи | مفاتيح السيارات
""")))
