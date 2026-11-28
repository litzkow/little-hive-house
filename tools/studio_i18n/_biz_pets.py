"""Pets. Business names stay as they are; pets keep their names (written in the script of the language)."""
from studio_i18n import make, rows, merge
from studio_i18n._biz import BIZ

T = merge(BIZ, make(rows("""
VETERINARY CLINIC | Clínica veterinária | Clínica veterinaria | Clinique vétérinaire | Veterinary clinic | Phòng khám thú y | 宠物诊所 | 동물병원 | Ветклиника | عيادة بيطرية
Vaccines due | Vacinas a tomar | Vacunas pendientes | Vaccins à faire | Bakunang dapat ibigay | Lịch tiêm phòng | 待打疫苗 | 접종 예정 | Прививки | اللقاحات المستحقة
Buddy | Buddy | Buddy | Buddy | Buddy | Buddy | 巴迪 | 버디 | Бадди | بادي
Luna | Luna | Luna | Luna | Luna | Luna | 露娜 | 루나 | Луна | لونا
Vaccines | Vacinas | Vacunas | Vaccins | Bakuna | Tiêm phòng | 疫苗 | 예방접종 | Прививки | اللقاحات
NAILS | Unhas | Uñas | Griffes | Kuko | Móng | 指甲 | 발톱 | Когти | الأظافر
Rabies | Raiva | Rabia | Rage | Rabies | Dại | 狂犬病 | 광견병 | Бешенство | داء الكلب
After hours emergency | Emergência fora do horário | Emergencias fuera de horario | Urgences hors horaires | Emergency pagkatapos ng oras | Cấp cứu ngoài giờ | 非营业时间急诊 | 야간 응급 | Экстренная помощь вне часов работы | طوارئ خارج ساعات العمل
1 cup, twice a day | 1 xícara, duas vezes ao dia | 1 taza, dos veces al día | 1 tasse, deux fois par jour | 1 tasa, dalawang beses sa isang araw | 1 cốc, ngày 2 lần | 每次1杯，每天两次 | 1컵씩, 하루 두 번 | 1 стакан дважды в день | كوب واحد، مرتين يوميًا
DOGS | Cães | Perros | Chiens | Aso | Chó | 狗狗 | 강아지 | Собаки | الكلاب
CATS | Gatos | Gatos | Chats | Pusa | Mèo | 猫咪 | 고양이 | Кошки | القطط
EXOTICS | Exóticos | Exóticos | NAC | Exotic | Thú ngoại lai | 异宠 | 특수동물 | Экзотические | الحيوانات الغريبة
Same-day sick visits | Consultas no mesmo dia | Consultas el mismo día | Consultations le jour même | Same-day sick visit | Khám bệnh trong ngày | 当日看病 | 당일 진료 | Приём в тот же день | زيارات مرضية في نفس اليوم
NEW PATIENTS | Novos pacientes | Pacientes nuevos | Nouveaux patients | Bagong pasyente | Bệnh nhân mới | 新患者 | 신규 환자 | Новым пациентам | المرضى الجدد
first exam | primeira consulta | primer examen | premier examen | unang exam | lần khám đầu | 首次检查 | 첫 진료 | первый осмотр | الفحص الأول
Happy pets,\\nhappy home. | Pets felizes,\\ncasa feliz. | Mascotas felices,\\nhogar feliz. | Animaux heureux,\\nfoyer heureux. | Masayang alaga,\\nmasayang tahanan. | Thú cưng vui,\\nnhà vui. | 宠物快乐，\\n家庭幸福。 | 행복한 반려동물,\\n행복한 집. | Счастливые питомцы —\\nсчастливый дом. | حيوانات سعيدة،\\nبيت سعيد.
Wellness exams | Check-ups | Chequeos de bienestar | Bilans de santé | Wellness exam | Khám sức khỏe | 健康检查 | 건강 검진 | Профилактические осмотры | فحوصات العافية
Care for\\nevery tail. | Cuidado para\\ntodo rabinho. | Cuidado para\\ncada colita. | Des soins pour\\nchaque queue. | Alaga para sa\\nbawat buntot. | Chăm sóc\\nmọi cái đuôi. | 呵护\\n每一条尾巴。 | 모든 꼬리를\\n돌봐요. | Забота\\nо каждом хвосте. | رعاية\\nلكل ذيل.
DOG GROOMING | Banho e tosa | Estética canina | Toilettage | Dog grooming | Cắt tỉa lông chó | 狗狗美容 | 애견 미용 | Груминг собак | تجميل الكلاب
BATH | Banho | Baño | Bain | Paligo | Tắm | 洗澡 | 목욕 | Мытьё | الاستحمام
Your 10th groom is free | Seu 10º banho e tosa é grátis | Tu 10.ª estética es gratis | Votre 10e toilettage est offert | Libre ang ika-10 grooming mo | Lần thứ 10 miễn phí | 第10次美容免费 | 10번째 미용은 무료 | 10-й груминг бесплатно | جلسة التجميل العاشرة مجانية
Book online | Agende online | Reserva en línea | Réservez en ligne | Mag-book online | Đặt lịch online | 在线预约 | 온라인 예약 | Запись онлайн | احجز عبر الإنترنت
Fresh & fluffy | Cheiroso e fofinho | Limpio y esponjoso | Propre et tout doux | Fresh at fluffy | Thơm tho & bông xù | 清新蓬松 | 뽀송뽀송 | Чистый и пушистый | منعش وناعم
YOUR 10TH GROOM | Seu 10º banho e tosa | Tu 10.ª estética | Votre 10e toilettage | Ang ika-10 grooming mo | Lần cắt tỉa thứ 10 | 第10次美容 | 10번째 미용 | Ваш 10-й груминг | جلسة التجميل العاشرة
Full groom | Banho e tosa completos | Estética completa | Toilettage complet | Full groom | Cắt tỉa trọn gói | 全套美容 | 전체 미용 | Полный груминг | تجميل كامل
Nail trims | Corte de unhas | Corte de uñas | Coupe des griffes | Nail trim | Cắt móng | 修剪指甲 | 발톱 깎기 | Стрижка когтей | قص الأظافر
Bath & brush | Banho e escovação | Baño y cepillado | Bain et brossage | Paligo at suklay | Tắm & chải lông | 洗澡和梳毛 | 목욕 & 브러싱 | Мытьё и вычёсывание | استحمام وتمشيط
Good dog,\\ngreat hair. | Cão bonzinho,\\npelo lindo. | Buen perro,\\ngran pelo. | Bon chien,\\nbelle coupe. | Mabait na aso,\\nmagandang buhok. | Chó ngoan,\\nlông đẹp. | 好狗狗，\\n好毛发。 | 착한 강아지,\\n멋진 털. | Хороший пёс —\\nотличная шерсть. | كلب مطيع،\\nوشعر رائع.
Teeth | Dentes | Dientes | Dents | Ngipin | Răng | 牙齿 | 치아 | Зубы | الأسنان
DOG WALKING | Passeio com cães | Paseo de perros | Promenade de chiens | Dog walking | Dắt chó đi dạo | 遛狗 | 산책 대행 | Выгул собак | تمشية الكلاب
PET SITTING | Pet sitter | Cuidado de mascotas | Garde d'animaux | Pet sitting | Trông thú cưng | 宠物看护 | 펫시팅 | Присмотр за питомцами | رعاية الحيوانات
BOARDING | Hospedagem | Hospedaje | Pension | Boarding | Lưu trú | 寄养 | 위탁 | Передержка | الإيواء
Good\\ndogs only. | Só cães\\nbonzinhos. | Solo perros\\nbuenos. | Que des\\ngentils chiens. | Mababait na\\naso lang. | Chỉ dành cho\\nchó ngoan. | 只接待\\n乖狗狗。 | 착한 강아지\\n전용. | Только\\nхорошие псы. | للكلاب\\nالطيبة فقط.
Daily walks | Passeios diários | Paseos diarios | Promenades quotidiennes | Araw-araw na lakad | Dắt đi dạo hằng ngày | 每日遛狗 | 매일 산책 | Ежедневные прогулки | تمشية يومية
Drop-ins | Visitas | Visitas | Visites | Drop-in | Ghé thăm | 上门探访 | 방문 돌봄 | Визиты | زيارات قصيرة
Overnight stays | Pernoites | Estancias nocturnas | Nuits | Overnight | Ở lại qua đêm | 过夜看护 | 밤샘 돌봄 | С ночёвкой | إقامة ليلية
FIRST WALK | Primeiro passeio | Primer paseo | Première promenade | Unang lakad | Lần dắt đầu tiên | 首次遛狗 | 첫 산책 | Первая прогулка | أول تمشية
meet & greet + walk | apresentação + passeio | presentación + paseo | rencontre + promenade | meet & greet + lakad | gặp mặt + dắt đi dạo | 见面 + 遛狗 | 첫 만남 + 산책 | знакомство + прогулка | تعارف + تمشية
WALKS | Passeios | Paseos | Promenades | Lakad | Dắt đi dạo | 遛狗 | 산책 | Прогулки | التمشية
OVERNIGHTS | Pernoites | Noches | Nuits | Overnight | Qua đêm | 过夜 | 밤샘 | Ночёвки | الإقامة الليلية
We walk,\\nthey wag. | A gente passeia,\\neles abanam o rabo. | Nosotros paseamos,\\nellos mueven la cola. | On promène,\\nils remuent la queue. | Kami ang maglalakad,\\nsila ang kakawag. | Chúng tôi dắt,\\nchúng vẫy đuôi. | 我们遛，\\n它们摇尾巴。 | 우리는 걷고,\\n아이들은 꼬리 흔들고. | Мы гуляем —\\nони виляют. | نحن نمشي،\\nوهم يهزّون ذيولهم.
Drop-in visits | Visitas rápidas | Visitas cortas | Visites à domicile | Drop-in visit | Ghé thăm nhanh | 上门探访 | 방문 돌봄 | Короткие визиты | زيارات قصيرة
PUPPY CLASS | Aula para filhotes | Clase para cachorros | Cours chiots | Puppy class | Lớp cho chó con | 幼犬课 | 퍼피 클래스 | Занятия для щенков | حصة الجراء
6-week puppy class | curso de 6 semanas para filhotes | clase de 6 semanas para cachorros | cours chiots de 6 semaines | 6-linggong puppy class | khóa 6 tuần cho chó con | 6周幼犬课程 | 6주 퍼피 클래스 | 6-недельный курс для щенков | دورة الجراء لمدة 6 أسابيع
PUPPY | Filhotes | Cachorros | Chiots | Tuta | Chó con | 幼犬 | 퍼피 | Щенки | الجراء
OBEDIENCE | Obediência | Obediencia | Obéissance | Obedience | Vâng lời | 服从训练 | 복종 훈련 | Послушание | الطاعة
BEHAVIOR | Comportamento | Conducta | Comportement | Ugali | Hành vi | 行为纠正 | 행동 교정 | Поведение | السلوك
Sit.\\nStay. Love. | Senta.\\nFica. Ama. | Sienta.\\nQuieto. Ama. | Assis.\\nPas bouger. Amour. | Upo.\\nStay. Love. | Ngồi.\\nỞ yên. Yêu. | 坐下。\\n别动。爱你。 | 앉아.\\n기다려. 사랑해. | Сидеть.\\nЖдать. Любить. | اجلس.\\nابقَ. أحبّ.
Puppy classes | Aulas para filhotes | Clases para cachorros | Cours chiots | Puppy classes | Lớp chó con | 幼犬课程 | 퍼피 클래스 | Занятия для щенков | حصص الجراء
Good dog\\nguaranteed. | Cão educado\\ngarantido. | Perro educado\\ngarantizado. | Chien sage\\ngaranti. | Garantisadong\\nmabait na aso. | Đảm bảo\\nchó ngoan. | 保证\\n乖狗狗。 | 착한 강아지\\n보장. | Послушный пёс\\nгарантирован. | كلب مطيع\\nمضمون.
""")))
