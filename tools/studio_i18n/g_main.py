"""Graduation: grads, schools, parties, reunions."""
from studio_i18n import make, rows, merge
from studio_i18n._common import COMMON

T = merge(COMMON, make(rows("""
CONGRATS, GRADS! | Parabéns, formandos! | ¡Felicidades, graduados! | Bravo, les diplômés ! | Congrats, mga Grad! | Chúc mừng các tân cử nhân! | 毕业快乐！ | 졸업 축하해요! | Поздравляем, выпускники! | مبروك يا خريجين!
So proud of you! | Muito orgulho de você! | ¡Muy orgullosos de ti! | Tellement fiers de toi ! | Ipinagmamalaki ka namin! | Tự hào về con! | 真为你骄傲！ | 정말 자랑스러워! | Мы так гордимся тобой! | فخورون بك جدًا!
Maria | Maria | María | Marie | Maria | Hoa | 小红 | 수진 | Мария | مريم
NURSING | Enfermagem | Enfermería | Soins infirmiers | Nursing | Điều dưỡng | 护理学 | 간호학 | Сестринское дело | التمريض
NURSING · BSN | Bacharel em Enfermagem | Licenciatura en Enfermería | Licence en soins infirmiers | BS Nursing | Cử nhân Điều dưỡng | 护理学学士 | 간호학 학사 | Бакалавр сестринского дела | بكالوريوس التمريض
Nursing BSN | Bacharel em Enfermagem | Licenciatura en Enfermería | Licence en soins infirmiers | BS Nursing | Cử nhân Điều dưỡng | 护理学学士 | 간호학 학사 | Бакалавр сестринского дела | بكالوريوس التمريض
CONGRATULATIONS | Parabéns | Felicidades | Félicitations | Congratulations | Chúc mừng | 恭喜 | 축하합니다 | Поздравляем | تهانينا
CONGRATULATIONS, GRAD! | Parabéns, formando! | ¡Felicidades, graduado! | Félicitations, diplômé ! | Congratulations, Grad! | Chúc mừng tốt nghiệp! | 恭喜毕业！ | 졸업을 축하해! | Поздравляем, выпускник! | مبروك التخرّج!
Jordan Ellis | Gabriel Rocha | Diego Herrera | Lucas Girard | Paolo Mendoza | Đặng Huy | 陈子轩 | 박지훈 | Артём Орлов | آدم الخطيب
Ellis | Rocha | Herrera | Girard | Mendoza | Đặng | 陈 | 박 | Орлов | الخطيب
Mia Thompson | Júlia Costa | Valeria Ruiz | Manon Roux | Mia Reyes | Vũ Thảo | 林佳怡 | 이수진 | Полина Соколова | ريم سعيد
Ethan Brooks | Enzo Almeida | Emiliano Castro | Ethan Fontaine | Ethan Bautista | Đỗ Khôi | 周浩宇 | 최준호 | Егор Волков | إياد ناصر
Sophia | Sofia | Lucía | Léa | Sophia | An | 欣欣 | 서연 | Соня | ليلى
Marcus | Marcos | Marcos | Marc | Marcus | Mạnh | 明轩 | 민규 | Марк | مروان
LINCOLN HIGH SCHOOL | Colégio Estadual | Preparatoria Lincoln | Lycée Victor-Hugo | Lincoln High School | Trường THPT Lê Lợi | 林肯高中 | 링컨 고등학교 | Школа № 5 | ثانوية لينكولن
Lincoln High | Colégio Estadual | Preparatoria Lincoln | Lycée Victor-Hugo | Lincoln High | Trường THPT Lê Lợi | 林肯高中 | 링컨 고등학교 | Школа № 5 | ثانوية لينكولن
UNIVERSITY OF GEORGIA | Universidade da Geórgia | Universidad de Georgia | Université de Géorgie | University of Georgia | Đại học Georgia | 佐治亚大学 | 조지아 대학교 | Университет Джорджии | جامعة جورجيا
JEFFERSON HIGH | Colégio Jefferson | Preparatoria Jefferson | Lycée Jefferson | Jefferson High | Trường THPT Jefferson | 杰斐逊高中 | 제퍼슨 고등학교 | Школа Джефферсона | ثانوية جيفرسون
Maple Hill College | Faculdade Maple Hill | Universidad Maple Hill | Université Maple Hill | Maple Hill College | Đại học Maple Hill | 枫丘学院 | 메이플힐 대학 | Колледж Мейпл-Хилл | كلية مابل هيل
Maple Hill | Maple Hill | Maple Hill | Maple Hill | Maple Hill | Maple Hill | 枫丘 | 메이플힐 | Мейпл-Хилл | مابل هيل
Westview High | Colégio Westview | Preparatoria Westview | Lycée Westview | Westview High | Trường THPT Westview | 西景高中 | 웨스트뷰 고등학교 | Школа Уэствью | ثانوية ويستفيو
CENTRAL HIGH BOOSTER CLUB | Torcida do Colégio Central | Club de apoyo de la Prepa Central | Club des supporters du lycée Central | Central High Booster Club | Hội cổ động trường Central | 中央高中后援会 | 센트럴 고등학교 응원단 | Клуб болельщиков школы | نادي مشجعي الثانوية المركزية
THE GRADUATE | O formando | El graduado | Le diplômé | Ang nagtapos | Tân cử nhân | 毕业生 | 졸업생 | Выпускник | الخرّيج
CLASS OF | Formandos | Generación | Promo | Batch | Khóa | 届 | 졸업 | Выпуск | دفعة
We did it! | Conseguimos! | ¡Lo logramos! | On l'a fait ! | Nagawa namin! | Chúng ta làm được rồi! | 我们做到了！ | 우리가 해냈어! | Мы сделали это! | فعلناها!
MAYA’S GRADUATION PARTY | Festa de formatura da Maia | Fiesta de graduación de Maya | Fête de diplôme de Maëlle | Graduation party ni Maya | Tiệc tốt nghiệp của My | 美美的毕业派对 | 민지의 졸업 파티 | Выпускной Майи | حفلة تخرج مايا
Maya’s grad party | Festa de formatura da Maia | Fiesta de graduación de Maya | Fête de diplôme de Maëlle | Grad party ni Maya | Tiệc tốt nghiệp của My | 美美的毕业派对 | 민지의 졸업 파티 | Выпускной Майи | حفلة تخرج مايا
Scan for details | Escaneie para ver os detalhes | Escanea para ver los detalles | Scannez pour les infos | I-scan para sa detalye | Quét để xem chi tiết | 扫码查看详情 | 스캔해서 자세히 보기 | Сканируйте, чтобы узнать детали | امسح للتفاصيل
YOU’RE INVITED | Você está convidado | Estás invitado | Vous êtes invité | Imbitado ka | Trân trọng kính mời | 诚邀您参加 | 초대합니다 | Приглашаем | أنت مدعو
Grad party | Festa de formatura | Fiesta de graduación | Fête de diplôme | Grad party | Tiệc tốt nghiệp | 毕业派对 | 졸업 파티 | Выпускной | حفلة التخرّج
Celebrating Marcus | Celebrando o Marcos | Celebrando a Marcos | On fête Marc | Ipinagdiriwang si Marcus | Chúc mừng Mạnh | 为明轩庆祝 | 민규를 축하하며 | Празднуем с Марком | نحتفل بمروان
Welcome Week | Semana de boas-vindas | Semana de bienvenida | Semaine d'accueil | Welcome Week | Tuần lễ chào đón | 迎新周 | 환영 주간 | Неделя первокурсника | أسبوع الترحيب
August 23–27 | 23 a 27 de agosto | 23 al 27 de agosto | 23–27 août | Agosto 23–27 | 23–27 tháng 8 | 8月23–27日 | 8월 23–27일 | 23–27 августа | 23–27 أغسطس
Go Tigers | Vai, Tigres | Vamos, Tigres | Allez les Tigres | Go Tigers | Cố lên Hổ | 猛虎队加油 | 타이거즈 파이팅 | Вперёд, Тигры | هيا يا نمور
Roar louder! | Ruja mais alto! | ¡Ruge más fuerte! | Rugis plus fort ! | Umungol nang mas malakas! | Gầm to hơn nữa! | 吼得更响！ | 더 크게 포효해! | Рычи громче! | زمجر أعلى!
Thanks for cheering with us | Obrigado por torcer com a gente | Gracias por echar porras con nosotros | Merci de nous avoir encouragés | Salamat sa pakikisigaw kasama namin | Cảm ơn đã cổ vũ cùng chúng tôi | 谢谢和我们一起加油 | 함께 응원해 줘서 고마워요 | Спасибо, что болели с нами | شكرًا لتشجيعكم معنا
Welcome, Class of 2031 | Bem-vindos, calouros de 2031 | Bienvenida, generación 2031 | Bienvenue, promo 2031 | Welcome, Batch 2031 | Chào mừng khóa 2031 | 欢迎2031届新生 | 2031학번 환영해요 | Добро пожаловать, выпуск 2031 | أهلًا بدفعة 2031
CAMPUS MAP · EVENTS · HELP | Mapa do campus · Eventos · Ajuda | Mapa del campus · Eventos · Ayuda | Plan du campus · Événements · Aide | Campus map · Events · Tulong | Bản đồ trường · Sự kiện · Trợ giúp | 校园地图 · 活动 · 帮助 | 캠퍼스 지도 · 행사 · 도움말 | Карта кампуса · События · Помощь | خريطة الحرم · الفعاليات · المساعدة
Scan for the map | Escaneie para ver o mapa | Escanea para ver el mapa | Scannez pour le plan | I-scan para sa mapa | Quét để xem bản đồ | 扫码查看地图 | 스캔해서 지도 보기 | Сканируйте, чтобы открыть карту | امسح لرؤية الخريطة
Big Little Reveal · Fall 2027 | Revelação Big/Little · 2027 | Revelación Big/Little · 2027 | Révélation Big/Little · 2027 | Big Little Reveal · Fall 2027 | Công bố Big/Little · 2027 | 大小姐妹揭晓 · 2027秋 | 빅리틀 공개 · 2027 가을 | Big/Little · Осень 2027 | كشف الكبيرة والصغيرة · خريف 2027
Love, your Big | Com carinho, sua Big | Con cariño, tu Big | Bisous, ta Big | Nagmamahal, ang iyong Big | Thương em, Big của em | 爱你的大姐姐 | 사랑을 담아, 너의 빅이 | С любовью, твоя Big | مع الحب، الكبيرة
CLASS OF 2007 REUNION | Reencontro da turma de 2007 | Reunión de la generación 2007 | Retrouvailles de la promo 2007 | Reunion ng Batch 2007 | Họp lớp khóa 2007 | 2007届同学聚会 | 2007년 졸업 동창회 | Встреча выпускников 2007 | لقاء دفعة 2007
20 years later. | 20 anos depois. | 20 años después. | 20 ans plus tard. | Pagkalipas ng 20 taon. | 20 năm sau. | 20年后。 | 20년 후. | 20 лет спустя. | بعد 20 عامًا.
Saturday, July 17, 2027 | Sábado, 17 de julho de 2027 | Sábado, 17 de julio de 2027 | Samedi 17 juillet 2027 | Sabado, Hulyo 17, 2027 | Thứ Bảy, 17 tháng 7, 2027 | 2027年7月17日（周六） | 2027년 7월 17일 토요일 | Суббота, 17 июля 2027 | السبت 17 يوليو 2027
The Lakeside Club | Clube do Lago | Club del Lago | Club du Lac | The Lakeside Club | CLB Ven Hồ | 湖畔俱乐部 | 레이크사이드 클럽 | Клуб «Озеро» | نادي البحيرة
See you there! | Nos vemos lá! | ¡Nos vemos ahí! | On se voit là-bas ! | Kita-kits! | Hẹn gặp ở đó! | 到时见！ | 거기서 만나요! | До встречи! | نراكم هناك!
Grad 2027 | Formatura 2027 | Graduación 2027 | Diplôme 2027 | Grad 2027 | Tốt nghiệp 2027 | 2027毕业 | 2027 졸업 | Выпуск 2027 | تخرّج 2027
Marcus did it! | O Marcos conseguiu! | ¡Marcos lo logró! | Marc l'a fait ! | Nagawa ni Marcus! | Mạnh làm được rồi! | 明轩做到了！ | 민규가 해냈어! | Марк сделал это! | مروان فعلها!
Proud of you! | Orgulho de você! | ¡Orgullosos de ti! | Fiers de toi ! | Proud kami sa iyo! | Tự hào về con! | 为你骄傲！ | 자랑스러워! | Гордимся тобой! | فخورون بك!
Garcia home | Casa dos Silva | Casa García | Chez les Martin | Bahay ng mga Santos | Nhà Phạm | 王家 | 김씨네 집 | Дом Ивановых | بيت آل أحمد
For celebrating with me. | Por comemorar comigo. | Por celebrar conmigo. | D'avoir fêté ça avec moi. | Sa pakikipagdiwang kasama ko. | Vì đã chung vui cùng mình. | 谢谢你和我一起庆祝。 | 함께 축하해 줘서. | За то, что праздновали со мной. | لاحتفالكم معي.
Party details | Detalhes da festa | Detalles de la fiesta | Infos de la fête | Detalye ng party | Chi tiết bữa tiệc | 派对详情 | 파티 안내 | О празднике | تفاصيل الحفلة
Scan for time, place and the map. | Escaneie para ver horário, local e mapa. | Escanea para ver hora, lugar y mapa. | Scannez pour l'heure, le lieu et le plan. | I-scan para sa oras, lugar at mapa. | Quét để xem giờ, địa điểm và bản đồ. | 扫码查看时间、地点和地图。 | 스캔해서 시간, 장소, 지도 보기. | Сканируйте: время, место и карта. | امسح للوقت والمكان والخريطة.
""")))
