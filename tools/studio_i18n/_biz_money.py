"""Real estate & finance. Business and people's names stay as they are."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
YOUR NEIGHBORHOOD REALTOR | Seu corretor do bairro | Tu agente inmobiliario del barrio | Votre agent immobilier de quartier | Ang realtor ng inyong lugar | Môi giới nhà đất khu bạn | 您的社区房产经纪 | 우리 동네 부동산 | Ваш риелтор по соседству | وكيلك العقاري في الحي
What is your home worth today? | Quanto vale sua casa hoje? | ¿Cuánto vale tu casa hoy? | Combien vaut votre maison aujourd'hui ? | Magkano na ang bahay mo ngayon? | Nhà bạn hôm nay đáng giá bao nhiêu? | 您的房子今天值多少？ | 지금 우리 집 시세는? | Сколько сегодня стоит ваш дом? | كم يساوي بيتك اليوم؟
Scan for\\na free\\nestimate | Escaneie e\\nreceba uma\\navaliação grátis | Escanea para\\nuna valuación\\ngratis | Scannez pour\\nune estimation\\ngratuite | I-scan para\\nsa libreng\\nestimate | Quét để\\nđịnh giá\\nmiễn phí | 扫码\\n免费\\n估价 | 스캔하고\\n무료\\n시세 확인 | Бесплатная\\nоценка —\\nпо коду | امسح\\nلتقدير\\nمجاني
Home checklist | Checklist da casa | Lista de la casa | Liste d'entretien | Checklist ng bahay | Danh sách bảo trì nhà | 房屋保养清单 | 집 관리 체크리스트 | Чек-лист для дома | قائمة البيت
A gift from your realtor | Um presente do seu corretor | Un regalo de tu agente | Un cadeau de votre agent | Regalo mula sa realtor mo | Quà từ môi giới của bạn | 来自您的经纪人的礼物 | 담당 중개인의 선물 | Подарок от вашего риелтора | هدية من وكيلك العقاري
Monthly | Mensal | Mensual | Chaque mois | Buwanan | Hằng tháng | 每月 | 매월 | Ежемесячно | شهريًا
HVAC filter | Filtro do ar-condicionado | Filtro del aire | Filtre de clim | HVAC filter | Lọc điều hòa | 空调滤网 | 냉난방 필터 | Фильтр вентиляции | فلتر التكييف
Gutters & roof | Calhas e telhado | Canaletas y techo | Gouttières et toit | Alulod at bubong | Máng xối & mái | 排水槽和屋顶 | 홈통 & 지붕 | Водостоки и крыша | المزاريب والسقف
Deck & AC | Deck e ar-condicionado | Terraza y aire | Terrasse et clim | Deck at AC | Sàn gỗ & máy lạnh | 露台和空调 | 데크 & 에어컨 | Терраса и кондиционер | السطح الخشبي والمكيّف
Furnace check | Revisão do aquecedor | Revisión de calefacción | Contrôle de la chaudière | Furnace check | Kiểm tra lò sưởi | 暖炉检查 | 난방기 점검 | Проверка котла | فحص المدفأة
Yearly | Anual | Anual | Chaque année | Taunan | Hằng năm | 每年 | 매년 | Ежегодно | سنويًا
Smoke detectors | Detectores de fumaça | Detectores de humo | Détecteurs de fumée | Smoke detector | Báo khói | 烟雾报警器 | 화재 감지기 | Датчики дыма | كواشف الدخان
Luxury homes & estates | Imóveis de alto padrão | Casas y residencias de lujo | Maisons et propriétés de luxe | Luxury homes at estates | Nhà & biệt thự cao cấp | 豪宅与庄园 | 고급 주택 & 저택 | Элитная недвижимость | منازل وعقارات فاخرة
Just sold! | Acabou de vender! | ¡Vendida! | Vendue ! | Kabebenta lang! | Vừa bán xong! | 刚刚售出！ | 방금 팔렸어요! | Только что продан! | بيع للتو!
WHAT’S YOUR HOME WORTH? | Quanto vale sua casa? | ¿Cuánto vale tu casa? | Combien vaut votre maison ? | Magkano ang bahay mo? | Nhà bạn giá bao nhiêu? | 您的房子值多少？ | 우리 집 시세는? | Сколько стоит ваш дом? | كم يساوي بيتك؟
home value report | relatório de valor do imóvel | reporte del valor de tu casa | rapport d'estimation | home value report | báo cáo giá trị nhà | 房屋估值报告 | 집 시세 보고서 | отчёт о стоимости дома | تقرير قيمة البيت
Thinking of\\nmoving? | Pensando em\\nse mudar? | ¿Piensas\\nmudarte? | Vous pensez\\nà déménager ? | Balak\\nlumipat? | Định\\nchuyển nhà? | 想\\n搬家吗？ | 이사를\\n생각 중이세요? | Думаете\\nо переезде? | تفكّر\\nفي الانتقال؟
Buying | Compra | Compra | Achat | Pagbili | Mua | 买房 | 매수 | Покупка | الشراء
Selling | Venda | Venta | Vente | Pagbenta | Bán | 卖房 | 매도 | Продажа | البيع
Home is\\nwhere we start. | O lar é\\nonde a gente começa. | El hogar es\\ndonde empezamos. | Tout commence\\nà la maison. | Sa tahanan\\ntayo nagsisimula. | Nhà là\\nnơi khởi đầu. | 家是\\n我们的起点。 | 집에서\\n시작해요. | Дом —\\nэто начало. | البيت\\nحيث نبدأ.
Buying your first home? | Comprando sua primeira casa? | ¿Compras tu primera casa? | Votre premier achat immobilier ? | Bibili ng unang bahay? | Mua nhà lần đầu? | 首次购房？ | 첫 집을 사시나요? | Покупаете первый дом? | تشتري بيتك الأول؟
Scan to\\nget pre-\\napproved | Escaneie e\\nfaça sua\\npré-aprovação | Escanea y\\nprecalifica | Scannez pour\\nune pré-\\napprobation | I-scan para\\nma-pre-\\napprove | Quét để\\nđược\\nduyệt trước | 扫码\\n获取\\n预批 | 스캔하고\\n사전\\n승인 받기 | Предодобрение —\\nпо\\nкоду | امسح\\nللموافقة\\nالمسبقة
PRE-APPROVAL | Pré-aprovação | Precalificación | Pré-approbation | Pre-approval | Duyệt trước | 预批 | 사전 승인 | Предодобрение | الموافقة المسبقة
24 HRS | 24 horas | 24 horas | 24 h | 24 oras | 24 giờ | 24小时 | 24시간 | 24 часа | 24 ساعة
get pre-approved fast | pré-aprovação rápida | precalifica rápido | pré-approbation rapide | mabilis na pre-approval | duyệt trước nhanh | 快速预批 | 빠른 사전 승인 | быстрое предодобрение | موافقة مسبقة سريعة
MORTGAGES | Financiamento imobiliário | Hipotecas | Prêts immobiliers | Mortgage | Vay mua nhà | 房贷 | 주택 담보 대출 | Ипотека | الرهن العقاري
REFINANCE | Refinanciamento | Refinanciamiento | Renégociation | Refinance | Tái cấp vốn | 再融资 | 대환 대출 | Рефинансирование | إعادة التمويل
Rates on\\nyour side. | Taxas a\\nseu favor. | Tasas a\\ntu favor. | Des taux\\nà vos côtés. | Rates na\\npara sa iyo. | Lãi suất\\nđứng về phía bạn. | 利率\\n站在你这边。 | 당신 편인\\n금리. | Ставки —\\nна вашей стороне. | أسعار فائدة\\nفي صالحك.
Keys to your\\nfirst home. | As chaves da\\nsua primeira casa. | Las llaves de\\ntu primera casa. | Les clés de votre\\npremière maison. | Susi sa\\nunang bahay mo. | Chìa khóa\\nngôi nhà đầu tiên. | 你第一个家的\\n钥匙。 | 첫 집의\\n열쇠. | Ключи от\\nпервого дома. | مفاتيح\\nبيتك الأول.
FHA & VA | FHA e VA | FHA y VA | FHA et VA | FHA at VA | FHA & VA | FHA和VA | FHA & VA | FHA и VA | FHA وVA
Keep them where everyone can see | Deixe onde todos possam ver | Déjalos donde todos los vean | Gardez-les bien en vue | Ilagay kung saan makikita ng lahat | Để ở nơi ai cũng thấy | 放在大家都看得到的地方 | 모두가 보는 곳에 붙여 두세요 | Держите на виду | ضعها حيث يراها الجميع
Your agent | Seu corretor | Tu agente | Votre agent | Ang agent mo | Đại lý của bạn | 您的代理人 | 담당 설계사 | Ваш агент | وكيلك
Claims, 24/7 | Sinistros, 24h | Reclamos, 24/7 | Sinistres, 24 h/24 | Claims, 24/7 | Bồi thường, 24/7 | 理赔，全天候 | 보험금 청구 24시간 | Страховые случаи 24/7 | المطالبات على مدار الساعة
LOCAL AGENT, REAL PEOPLE | Corretor local, gente de verdade | Agente local, gente real | Agent local, vraies personnes | Lokal na agent, totoong tao | Đại lý địa phương, người thật | 本地代理，真人服务 | 동네 설계사, 진짜 사람 | Местный агент, живые люди | وكيل محلي، أشخاص حقيقيون
Home & auto | Casa e carro | Casa y auto | Habitation et auto | Bahay at kotse | Nhà & xe | 房屋和汽车 | 주택 & 자동차 | Дом и авто | المنزل والسيارة
Life insurance | Seguro de vida | Seguro de vida | Assurance vie | Life insurance | Bảo hiểm nhân thọ | 人寿保险 | 생명 보험 | Страхование жизни | التأمين على الحياة
Small business | Pequenas empresas | Pequeños negocios | Petites entreprises | Small business | Doanh nghiệp nhỏ | 小企业 | 소상공인 | Малый бизнес | المشاريع الصغيرة
Free reviews | Revisões grátis | Revisiones gratis | Bilans gratuits | Libreng review | Rà soát miễn phí | 免费评估 | 무료 점검 | Бесплатный анализ | مراجعات مجانية
Wishing you a cozy season, from all of us. | Uma estação aconchegante para você, de todos nós. | Te deseamos una temporada acogedora, de parte de todos. | Une saison douillette à vous, de la part de toute l'équipe. | Isang maginhawang season mula sa aming lahat. | Chúc bạn một mùa ấm áp, từ tất cả chúng tôi. | 全体同仁祝您温馨过节。 | 모두가 따뜻한 계절을 기원해요. | Уютного сезона от всех нас. | نتمنى لك موسمًا دافئًا، من جميعنا.
FREE QUOTE | Cotação grátis | Cotización gratis | Devis gratuit | Libreng quote | Báo giá miễn phí | 免费报价 | 무료 견적 | Бесплатный расчёт | عرض سعر مجاني
SAVE 15% | Economize 15% | Ahorra 15% | Économisez 15 % | Makatipid ng 15% | Tiết kiệm 15% | 立省15% | 15% 절약 | Экономия 15% | وفّر 15%
bundle home + auto | juntando casa + carro | combinando casa + auto | en regroupant habitation + auto | i-bundle ang bahay + kotse | gộp nhà + xe | 房屋和汽车组合投保 | 주택 + 자동차 묶음 | при пакете дом + авто | عند الجمع بين المنزل والسيارة
HOME | Casa | Casa | Habitation | Bahay | Nhà | 房屋 | 주택 | Дом | المنزل
AUTO | Carro | Auto | Auto | Kotse | Xe | 汽车 | 자동차 | Авто | السيارة
LIFE | Vida | Vida | Vie | Buhay | Nhân thọ | 人寿 | 생명 | Жизнь | الحياة
Covered,\\nlike family. | Protegido,\\ncomo família. | Protegido,\\ncomo familia. | Couvert,\\ncomme en famille. | Protektado,\\nparang pamilya. | Được bảo vệ\\nnhư gia đình. | 像家人一样\\n守护你。 | 가족처럼\\n든든하게. | Под защитой,\\nкак в семье. | محميّ\\nكالعائلة.
Peace of\\nmind. | Tranquilidade. | Tranquilidad. | L'esprit\\ntranquille. | Kapanatagan\\nng isip. | An tâm. | 安心。 | 마음의\\n평화. | Спокойствие. | راحة\\nالبال.
Insurance | Seguros | Seguros | Assurance | Insurance | Bảo hiểm | 保险 | 보험 | Страхование | التأمين
TAX PREP | Declaração de impostos | Declaración de impuestos | Déclarations fiscales | Tax prep | Khai thuế | 报税 | 세금 신고 | Налоговые декларации | إعداد الضرائب
BOOKKEEPING | Contabilidade | Contabilidad | Tenue de comptes | Bookkeeping | Kế toán | 记账 | 장부 관리 | Бухгалтерия | مسك الدفاتر
PAYROLL | Folha de pagamento | Nómina | Paie | Payroll | Bảng lương | 薪资 | 급여 | Зарплата | الرواتب
Tax season?\\nRelax. | Época de imposto?\\nRelaxe. | ¿Temporada de impuestos?\\nRelájate. | Saison des impôts ?\\nDétendez-vous. | Tax season?\\nRelax lang. | Mùa thuế?\\nCứ thư giãn. | 报税季？\\n放轻松。 | 세금 시즌?\\n걱정 마세요. | Сезон налогов?\\nРасслабьтесь. | موسم الضرائب؟\\nاسترخِ.
Personal and small business returns. Done right, on time. | Declarações de pessoa física e pequenas empresas. Bem-feitas, no prazo. | Declaraciones personales y de pequeños negocios. Bien hechas y a tiempo. | Déclarations des particuliers et petites entreprises. Bien faites, à temps. | Personal at small business returns. Tama at nasa oras. | Khai thuế cá nhân và doanh nghiệp nhỏ. Chuẩn xác, đúng hạn. | 个人及小企业报税，准确准时。 | 개인 및 소상공인 신고. 정확하게, 제때. | Декларации для частных лиц и малого бизнеса. Точно и вовремя. | إقرارات الأفراد والمشاريع الصغيرة. بإتقان وفي الموعد.
for you and for them | para você e para eles | para ti y para ellos | pour vous et pour eux | para sa iyo at sa kanila | cho bạn và cho họ | 为你，也为他们 | 당신과 그들을 위해 | для вас и для них | لك ولهم
Personal taxes | Imposto de pessoa física | Impuestos personales | Impôts des particuliers | Personal taxes | Thuế cá nhân | 个人税务 | 개인 세금 | Личные налоги | الضرائب الشخصية
Numbers,\\nhandled. | Números\\nem dia. | Números,\\nresueltos. | Les chiffres,\\non s'en charge. | Numbers,\\nayos na. | Con số,\\ncó chúng tôi lo. | 数字，\\n交给我们。 | 숫자는\\n맡겨 주세요. | Цифры —\\nпод контролем. | الأرقام،\\nبين أيدٍ أمينة.
April 15 is coming | O 15 de abril está chegando | Se acerca el 15 de abril | Le 15 avril approche | Malapit na ang April 15 | Sắp đến 15 tháng 4 | 4月15日快到了 | 4월 15일이 다가와요 | Скоро 15 апреля | 15 أبريل يقترب
Attorneys at law | Advogados | Abogados | Avocats | Mga abogado | Luật sư | 律师事务所 | 법률 사무소 | Адвокаты | محامون
WE FIGHT FOR YOU | Lutamos por você | Luchamos por ti | Nous nous battons pour vous | Ipinaglalaban ka namin | Chúng tôi đấu tranh vì bạn | 我们为你而战 | 당신을 위해 싸웁니다 | Мы боремся за вас | نحن نقاتل من أجلك
Car accidents | Acidentes de carro | Accidentes de auto | Accidents de voiture | Aksidente sa kotse | Tai nạn xe | 车祸 | 교통사고 | ДТП | حوادث السيارات
Injury at work | Acidente de trabalho | Lesiones en el trabajo | Accidents du travail | Pinsala sa trabaho | Tai nạn lao động | 工伤 | 산업 재해 | Травмы на работе | إصابات العمل
Immigration | Imigração | Inmigración | Immigration | Imigrasyon | Di trú | 移民 | 이민 | Иммиграция | الهجرة
Family law | Direito de família | Derecho familiar | Droit de la famille | Family law | Luật gia đình | 家庭法 | 가족법 | Семейное право | قانون الأسرة
Case review | Análise do caso | Revisión del caso | Étude du dossier | Case review | Xem xét hồ sơ | 案件评估 | 사건 검토 | Анализ дела | مراجعة القضية
We fight for you. | Lutamos por você. | Luchamos por ti. | Nous nous battons pour vous. | Ipinaglalaban ka namin. | Chúng tôi đấu tranh vì bạn. | 我们为你而战。 | 당신을 위해 싸웁니다. | Мы боремся за вас. | نحن نقاتل من أجلك.
Justice\\nfirst. | Justiça\\nem primeiro. | Justicia\\nante todo. | La justice\\nd'abord. | Hustisya\\nmuna. | Công lý\\nlà trên hết. | 正义\\n第一。 | 정의가\\n먼저. | Справедливость\\nпрежде всего. | العدالة\\nأولًا.
Wills & estates | Testamentos e inventários | Testamentos y sucesiones | Testaments et successions | Will at estate | Di chúc & thừa kế | 遗嘱和遗产 | 유언 & 상속 | Завещания и наследство | الوصايا والتركات
FREE REVIEW | Análise grátis | Revisión gratis | Bilan gratuit | Libreng review | Rà soát miễn phí | 免费评估 | 무료 점검 | Бесплатный анализ | مراجعة مجانية
retirement check-up | check-up da aposentadoria | revisión de jubilación | bilan retraite | retirement check-up | kiểm tra kế hoạch hưu trí | 退休规划检查 | 은퇴 점검 | проверка пенсионного плана | مراجعة التقاعد
RETIREMENT | Aposentadoria | Jubilación | Retraite | Pagreretiro | Hưu trí | 退休 | 은퇴 | Пенсия | التقاعد
INVESTING | Investimentos | Inversiones | Investissement | Pamumuhunan | Đầu tư | 投资 | 투자 | Инвестиции | الاستثمار
PLANNING | Planejamento | Planeación | Planification | Pagpaplano | Lập kế hoạch | 规划 | 설계 | Планирование | التخطيط
Your future,\\nfocused. | Seu futuro,\\nem foco. | Tu futuro,\\nenfocado. | Votre avenir,\\nen ligne de mire. | Ang kinabukasan mo,\\nnakatutok. | Tương lai\\nrõ nét. | 聚焦\\n你的未来。 | 당신의 미래에\\n집중. | Ваше будущее —\\nв фокусе. | مستقبلك،\\nفي التركيز.
College savings | Poupança para a faculdade | Ahorro para la universidad | Épargne études | College savings | Tiết kiệm học đại học | 教育储蓄 | 대학 자금 | Накопления на учёбу | مدخرات الجامعة
Plan today, relax later. | Planeje hoje, relaxe depois. | Planea hoy, relájate después. | Planifiez aujourd'hui, détendez-vous demain. | Magplano ngayon, mag-relax mamaya. | Lên kế hoạch hôm nay, thảnh thơi mai sau. | 今天规划，明天安心。 | 오늘 계획하고, 나중에 편히. | Планируйте сегодня — отдыхайте завтра. | خطّط اليوم واسترخِ لاحقًا.
""")))
