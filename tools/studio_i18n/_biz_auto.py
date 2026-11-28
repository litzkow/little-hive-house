"""Auto. Business names stay as they are."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
OIL CHANGE SPECIAL | Troca de óleo em promoção | Cambio de aceite en oferta | Vidange en promo | Oil change special | Ưu đãi thay nhớt | 换机油特惠 | 엔진오일 교체 특가 | Акция на замену масла | عرض تغيير الزيت
oil change and free inspection | troca de óleo e revisão grátis | cambio de aceite e inspección gratis | vidange et contrôle offert | oil change at libreng inspection | thay nhớt và kiểm tra miễn phí | 换机油并免费检查 | 엔진오일 교체 + 무료 점검 | замена масла и бесплатный осмотр | تغيير الزيت وفحص مجاني
Most cars | Maioria dos carros | La mayoría de los autos | La plupart des voitures | Karamihan ng kotse | Hầu hết các xe | 大多数车型 | 대부분 차종 | Большинство авто | معظم السيارات
ENGINES | Motor | Motores | Moteurs | Makina | Động cơ | 发动机 | 엔진 | Двигатели | المحركات
BRAKES | Freios | Frenos | Freins | Preno | Phanh | 刹车 | 브레이크 | Тормоза | الفرامل
Honest work since 2004 | Trabalho honesto desde 2004 | Trabajo honesto desde 2004 | Du travail honnête depuis 2004 | Tapat na serbisyo mula 2004 | Làm ăn uy tín từ 2004 | 2004年起诚信经营 | 2004년부터 정직하게 | Честная работа с 2004 года | عمل نزيه منذ 2004
OIL CHANGE | Troca de óleo | Cambio de aceite | Vidange | Oil change | Thay nhớt | 换机油 | 엔진오일 교체 | Замена масла | تغيير الزيت
oil change + inspection | troca de óleo + revisão | cambio de aceite + inspección | vidange + contrôle | oil change + inspection | thay nhớt + kiểm tra | 换机油 + 检查 | 오일 교체 + 점검 | замена масла + осмотр | تغيير الزيت + فحص
Honest work,\\nfair price. | Trabalho honesto,\\npreço justo. | Trabajo honesto,\\nprecio justo. | Travail honnête,\\nprix juste. | Tapat na trabaho,\\npatas na presyo. | Làm thật,\\ngiá phải chăng. | 诚信工作，\\n公道价格。 | 정직한 정비,\\n합리적인 가격. | Честная работа,\\nчестная цена. | عمل نزيه،\\nسعر عادل.
Oil changes | Troca de óleo | Cambios de aceite | Vidanges | Oil change | Thay nhớt | 换机油 | 엔진오일 교체 | Замена масла | تغيير الزيت
Check engine\\nlight? | Luz do motor\\nacesa? | ¿Luz de motor\\nencendida? | Voyant moteur\\nallumé ? | Naka-on ang\\ncheck engine? | Đèn báo\\nđộng cơ sáng? | 发动机\\n故障灯亮了？ | 엔진 경고등\\n켜졌나요? | Горит\\nCheck Engine? | ضوء المحرك\\nمضاء؟
Check engine | Luz do motor | Luz de motor | Voyant moteur | Check engine | Đèn động cơ | 发动机故障灯 | 엔진 경고등 | Check Engine | ضوء المحرك
Diagnostics | Diagnóstico | Diagnóstico | Diagnostic | Diagnostics | Chẩn đoán | 故障诊断 | 진단 | Диагностика | التشخيص
TIRES | Pneus | Llantas | Pneus | Gulong | Lốp xe | 轮胎 | 타이어 | Шины | الإطارات
ALIGNMENT | Alinhamento | Alineación | Parallélisme | Alignment | Cân chỉnh | 四轮定位 | 휠 얼라인먼트 | Развал-схождение | ضبط الزوايا
Flat tire?\\nCome on in. | Pneu furado?\\nPode vir. | ¿Llanta ponchada?\\nVen. | Pneu crevé ?\\nPassez nous voir. | Flat ang gulong?\\nPumunta ka. | Xẹp lốp?\\nGhé ngay. | 轮胎没气？\\n快来吧。 | 펑크 났나요?\\n바로 오세요. | Пробили шину?\\nЗаезжайте. | إطار مثقوب؟\\nتعال إلينا.
BUY 3 | Compre 3 | Compra 3 | 3 achetés | Bumili ng 3 | Mua 3 | 买3个 | 3개 구매 | Купи 3 | اشترِ 3
GET 1 | Leve 1 | Llévate 1 | 1 offert | Libre ang 1 | Tặng 1 | 送1个 | 1개 증정 | 4-я в подарок | واحصل على 1
on select tires | em pneus selecionados | en llantas seleccionadas | sur une sélection de pneus | sa piling gulong | với lốp chọn lọc | 指定轮胎 | 지정 타이어 | на выбранные шины | على إطارات مختارة
New tires | Pneus novos | Llantas nuevas | Pneus neufs | Bagong gulong | Lốp mới | 新轮胎 | 새 타이어 | Новые шины | إطارات جديدة
Flat repair | Conserto de furo | Reparación de ponchaduras | Réparation de crevaison | Vulcanizing | Vá lốp | 补胎 | 펑크 수리 | Ремонт проколов | إصلاح الثقوب
Roll with\\nconfidence. | Rode com\\nconfiança. | Rueda con\\nconfianza. | Roulez en\\ntoute confiance. | Bumiyahe nang\\nmay kumpiyansa. | Lăn bánh\\ntự tin. | 安心\\n上路。 | 자신 있게\\n달리세요. | Катите\\nуверенно. | انطلق\\nبثقة.
MOBILE | Móvel | A domicilio | Mobile | Mobile | Lưu động | 上门 | 출장 | Выездной | متنقل
WE COME TO YOU | Vamos até você | Vamos a ti | On se déplace | Pupuntahan ka namin | Chúng tôi đến tận nơi | 上门服务 | 찾아갑니다 | Приедем к вам | نأتي إليك
Ceramic coating | Vitrificação | Recubrimiento cerámico | Revêtement céramique | Ceramic coating | Phủ ceramic | 陶瓷镀膜 | 세라믹 코팅 | Керамика | طلاء سيراميك
Wash | Lavagem | Lavado | Lavage | Hugas | Rửa xe | 洗车 | 세차 | Мойка | غسيل
MOBILE DETAILING | Estética automotiva a domicílio | Detallado a domicilio | Esthétique auto mobile | Mobile detailing | Chăm sóc xe tận nơi | 上门汽车美容 | 출장 디테일링 | Выездной детейлинг | تنظيف متنقل للسيارات
WASH CLUB | Clube da lavagem | Club de lavado | Club lavage | Wash club | Câu lạc bộ rửa xe | 洗车会员 | 세차 클럽 | Клуб мойки | نادي الغسيل
$19/MO | $19/mês | $19/mes | 19 $/mois | $19/buwan | $19/tháng | 每月$19 | 월 $19 | $19/мес. | 19$ شهريًا
unlimited washes | lavagens ilimitadas | lavados ilimitados | lavages illimités | unlimited na hugas | rửa không giới hạn | 无限次洗车 | 무제한 세차 | безлимитная мойка | غسيل غير محدود
Showroom\\nshine. | Brilho de\\nconcessionária. | Brillo de\\nagencia. | Brillant\\nde showroom. | Kintab na\\nparang bago. | Bóng như\\nxe mới. | 展厅级\\n光泽。 | 쇼룸급\\n광택. | Блеск как\\nв салоне. | لمعان\\nكالجديدة.
Full detail | Estética completa | Detallado completo | Nettoyage complet | Full detail | Chăm sóc toàn diện | 全车美容 | 풀 디테일링 | Полный детейлинг | تنظيف شامل
Interior detail | Limpeza interna | Detallado interior | Nettoyage intérieur | Interior detail | Vệ sinh nội thất | 内饰清洁 | 실내 디테일링 | Химчистка салона | تنظيف الداخلية
Clean car,\\nhappy life. | Carro limpo,\\nvida feliz. | Auto limpio,\\nvida feliz. | Voiture propre,\\nvie heureuse. | Malinis na kotse,\\nmasayang buhay. | Xe sạch,\\nđời vui. | 车子干净，\\n生活开心。 | 깨끗한 차,\\n행복한 삶. | Чистая машина —\\nсчастливая жизнь. | سيارة نظيفة،\\nحياة سعيدة.
TOWING | Guincho | Grúa | Remorquage | Towing | Cứu hộ | 拖车 | 견인 | Эвакуатор | سحب السيارات
JUMP STARTS | Chupeta na bateria | Paso de corriente | Démarrage batterie | Jump start | Kích bình | 搭电 | 배터리 점프 | Прикурить | تشغيل البطارية
LOCKOUTS | Chave trancada | Apertura de autos | Ouverture de portes | Lockout | Mở khóa xe | 开锁 | 잠금 해제 | Вскрытие авто | فتح الأقفال
Stuck on the road? | Parado na estrada? | ¿Varado en el camino? | En panne sur la route ? | Na-stranded sa daan? | Kẹt giữa đường? | 路上抛锚了？ | 도로에서 멈췄나요? | Застряли в пути? | عالق على الطريق؟
Fast, fair and friendly | Rápido, justo e simpático | Rápido, justo y amable | Rapide, honnête et sympa | Mabilis, patas at magiliw | Nhanh, công bằng & thân thiện | 快速、公道、友好 | 빠르고 공정하고 친절하게 | Быстро, честно и вежливо | سريع وعادل وودود
fast, fair, friendly | rápido, justo, simpático | rápido, justo, amable | rapide, honnête, sympa | mabilis, patas, magiliw | nhanh, công bằng, thân thiện | 快速、公道、友好 | 빠르고, 공정하고, 친절하게 | быстро, честно, вежливо | سريع، عادل، ودود
We’ll get\\nyou home. | A gente leva\\nvocê pra casa. | Te llevamos\\na casa. | On vous ramène\\nà la maison. | Iuuwi ka\\nnamin. | Chúng tôi đưa\\nbạn về nhà. | 我们送你\\n回家。 | 집까지\\n모셔다 드려요. | Довезём\\nдо дома. | سنوصلك\\nإلى بيتك.
Roadside help | Assistência na estrada | Asistencia vial | Assistance routière | Roadside help | Cứu hộ dọc đường | 道路救援 | 긴급 출동 | Помощь на дороге | المساعدة على الطريق
""")))
