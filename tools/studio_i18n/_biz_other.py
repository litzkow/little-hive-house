"""Any business. The sample names are placeholders ("Your Business Name"), so they change with the language."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
Your Business Name | Nome da sua empresa | Nombre de tu negocio | Nom de votre entreprise | Pangalan ng negosyo mo | Tên doanh nghiệp | 您的公司名称 | 업체 이름 | Название вашей компании | اسم نشاطك التجاري
Your Brand | Sua marca | Tu marca | Votre marque | Ang brand mo | Thương hiệu của bạn | 您的品牌 | 브랜드 이름 | Ваш бренд | علامتك التجارية
YOUR SERVICES | Seus serviços | Tus servicios | Vos services | Ang mga serbisyo mo | Dịch vụ của bạn | 您的服务 | 서비스 | Ваши услуги | خدماتك
YOUR CITY | Sua cidade | Tu ciudad | Votre ville | Ang lungsod mo | Thành phố của bạn | 您的城市 | 지역 | Ваш город | مدينتك
Here to\\nhelp. | Aqui para\\najudar. | Aquí para\\nayudar. | Là pour\\nvous aider. | Narito para\\ntumulong. | Luôn sẵn sàng\\ngiúp đỡ. | 随时\\n为您服务。 | 도와드릴게요. | Всегда\\nпоможем. | هنا\\nلمساعدتك.
Quality service | Serviço de qualidade | Servicio de calidad | Service de qualité | De-kalidad na serbisyo | Dịch vụ chất lượng | 优质服务 | 좋은 서비스 | Качественный сервис | خدمة عالية الجودة
Fair prices | Preço justo | Precios justos | Prix justes | Patas na presyo | Giá hợp lý | 价格公道 | 합리적인 가격 | Честные цены | أسعار عادلة
Proudly\\nlocal. | Orgulhosamente\\nlocal. | Orgullosamente\\nlocal. | Fièrement\\nlocal. | Proudly\\nlocal. | Tự hào\\nđịa phương. | 本地经营，\\n引以为傲。 | 자랑스러운\\n동네 가게. | С гордостью —\\nместные. | محليّون\\nبفخر.
Closed | Fechado | Cerrado | Fermé | Sarado | Đóng cửa | 休息 | 휴무 | Выходной | مغلق
Holidays | Feriados | Días festivos | Jours fériés | Holiday | Ngày lễ | 节假日 | 공휴일 | Праздники | العطلات
Call us | Ligue para nós | Llámanos | Appelez-nous | Tawagan kami | Gọi cho chúng tôi | 致电我们 | 전화 주세요 | Позвоните нам | اتصل بنا
A little help from your friends at Your Business Name | Uma ajudinha dos seus amigos da Nome da sua empresa | Una ayudita de tus amigos de Nombre de tu negocio | Un petit coup de main de vos amis de Nom de votre entreprise | Kaunting tulong mula sa mga kaibigan mo sa Pangalan ng negosyo mo | Chút giúp đỡ từ những người bạn ở Tên doanh nghiệp | 来自您的公司名称的朋友们的小帮手 | 업체 이름이 드리는 작은 도움 | Небольшая помощь от друзей из «Название вашей компании» | مساعدة صغيرة من أصدقائك في اسم نشاطك التجاري
Visit us | Visite-nos | Visítanos | Rendez-nous visite | Bisitahin kami | Ghé thăm chúng tôi | 欢迎光临 | 방문해 주세요 | Приходите к нам | زورونا
Follow us | Siga-nos | Síguenos | Suivez-nous | I-follow kami | Theo dõi chúng tôi | 关注我们 | 팔로우해 주세요 | Подписывайтесь | تابعونا
Tell a friend | Indique para um amigo | Cuéntale a un amigo | Parlez-en à un ami | Sabihin sa kaibigan | Giới thiệu bạn bè | 告诉朋友 | 친구에게 알려 주세요 | Расскажите другу | أخبر صديقًا
Leave a review | Deixe sua avaliação | Deja una reseña | Laissez un avis | Mag-iwan ng review | Để lại đánh giá | 留下评价 | 리뷰를 남겨 주세요 | Оставьте отзыв | اترك تقييمًا
Any business | Qualquer negócio | Cualquier negocio | Toute entreprise | Anumang negosyo | Mọi doanh nghiệp | 任何商家 | 모든 업종 | Любой бизнес | أي نشاط تجاري
FIRST ORDER | Primeiro pedido | Primer pedido | Première commande | Unang order | Đơn hàng đầu tiên | 首单 | 첫 주문 | Первый заказ | الطلب الأول
use code FRIDGE15 | use o código FRIDGE15 | usa el código FRIDGE15 | code FRIDGE15 | gamitin ang code na FRIDGE15 | dùng mã FRIDGE15 | 使用优惠码 FRIDGE15 | FRIDGE15 코드 사용 | код FRIDGE15 | استخدم الرمز FRIDGE15
SMALL BUSINESS | Pequeno negócio | Pequeño negocio | Petite entreprise | Maliit na negosyo | Doanh nghiệp nhỏ | 小本经营 | 작은 가게 | Малый бизнес | مشروع صغير
BIG HEART | Coração grande | Gran corazón | Grand cœur | Malaking puso | Trái tim lớn | 大爱心 | 큰 마음 | Большое сердце | قلب كبير
Shop\\nsmall. | Compre de\\nquem é pequeno. | Compra a\\nlos pequeños. | Soutenez les\\npetits commerces. | Suportahan ang\\nmaliliit. | Ủng hộ\\ncửa hàng nhỏ. | 支持\\n小店。 | 작은 가게를\\n응원해요. | Поддержи\\nмалый бизнес. | ادعم\\nالمشاريع الصغيرة.
Handmade | Feito à mão | Hecho a mano | Fait main | Handmade | Làm thủ công | 手工制作 | 핸드메이드 | Ручная работа | صناعة يدوية
Custom orders | Encomendas personalizadas | Pedidos personalizados | Commandes sur mesure | Custom order | Đặt hàng theo yêu cầu | 定制订单 | 맞춤 주문 | Заказы на заказ | طلبات حسب الطلب
Thanks for\\nsupporting us! | Obrigado pelo\\napoio! | ¡Gracias por\\napoyarnos! | Merci de\\nnous soutenir ! | Salamat sa\\npagsuporta! | Cảm ơn đã\\nủng hộ! | 感谢\\n您的支持！ | 응원해 주셔서\\n감사해요! | Спасибо\\nза поддержку! | شكرًا\\nلدعمكم!
Local delivery | Entrega local | Entrega local | Livraison locale | Local delivery | Giao hàng tại địa phương | 本地配送 | 지역 배달 | Местная доставка | توصيل محلي
Gift sets | Kits de presente | Sets de regalo | Coffrets cadeaux | Gift set | Bộ quà tặng | 礼品套装 | 선물 세트 | Подарочные наборы | مجموعات هدايا
""")))
