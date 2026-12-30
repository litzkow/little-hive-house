"""Adesivos fofos, sem palavras (ChatGPT, 30/dez/2026): gpt/ad/AD-<TEMA>-NN.png. Os nomes só aparecem na loja, nas 10 línguas."""
import pathlib
from PIL import Image
R=pathlib.Path('/home/claude/little-hive-house'); D=pathlib.Path('/home/claude/papel/gpt/ad')
LG=['en','pt','es','fr','fil','vi','zh','ko','ru','ar']
F={ # tema: (arquivo, nomes na ordem dos números)
'love':('NAMORO',"""Lovebirds|Passarinhos apaixonados|Pajaritos enamorados|Oiseaux amoureux|Magkasintahang ibon|Đôi chim yêu nhau|恩爱小鸟|사랑새 한 쌍|Влюблённые птички|عصفوران عاشقان
Love letter|Carta de amor|Carta de amor|Lettre d’amour|Liham ng pag-ibig|Thư tình|情书|러브레터|Любовное письмо|رسالة حب
Bear hug|Abraço de urso|Abrazo de oso|Câlin d’ours|Yakap ng oso|Gấu ôm nhau|熊抱|곰돌이 포옹|Медвежьи объятия|عناق الدببة
Otters holding hands|Lontras de mãos dadas|Nutrias de la mano|Loutres main dans la main|Magkahawak-kamay na otter|Rái cá nắm tay|牵手的水獭|손잡은 수달|Выдры за лапки|ثعلبا ماء يدًا بيد
Two strawberries|Dois moranguinhos|Dos fresitas|Deux petites fraises|Dalawang strawberry|Hai quả dâu|两颗草莓|딸기 두 알|Две клубнички|حبتا فراولة
Cats in love|Gatinhos apaixonados|Gatitos enamorados|Chats amoureux|Mga pusang nagmamahalan|Đôi mèo yêu nhau|相爱的猫|사랑하는 고양이들|Влюблённые котики|قطتان عاشقتان
Heart full of chocolates|Coração de chocolates|Corazón de chocolates|Cœur de chocolats|Pusong puno ng tsokolate|Trái tim sô-cô-la|巧克力爱心盒|초콜릿 하트 상자|Сердце с конфетами|قلب من الشوكولاتة
Happy tulips|Tulipas felizes|Tulipanes felices|Tulipes joyeuses|Masasayang tulip|Hoa tulip vui vẻ|开心郁金香|웃는 튤립|Весёлые тюльпаны|زهور توليب سعيدة
Mushrooms in love|Cogumelos apaixonados|Hongos enamorados|Champignons amoureux|Mga kabuteng nagmamahalan|Đôi nấm yêu nhau|相爱的蘑菇|사랑하는 버섯들|Влюблённые грибочки|فطران عاشقان
Tea for two|Chá a dois|Té para dos|Thé à deux|Tsaa para sa dalawa|Trà cho hai người|两人茶|둘이서 차 한 잔|Чай на двоих|شاي لاثنين
Bunny with a heart|Coelhinho com coração|Conejito con corazón|Lapin au grand cœur|Kunehong may puso|Thỏ ôm trái tim|抱爱心的兔子|하트를 안은 토끼|Зайка с сердечком|أرنب مع قلب
A pair of cherries|Um par de cerejas|Un par de cerezas|Une paire de cerises|Pares ng cherry|Đôi quả anh đào|一对樱桃|체리 한 쌍|Пара вишенок|حبتا كرز"""),
'dino':('DINO',"""T-Rex with coffee|T-Rex com café|T-Rex con café|T-Rex et son café|T-Rex na may kape|Khủng long uống cà phê|喝咖啡的霸王龙|커피 마시는 티라노|Тираннозавр с кофе|تي ريكس مع القهوة
Reading stegosaurus|Estegossauro leitor|Estegosaurio lector|Stégosaure lecteur|Stegosaurus na nagbabasa|Khủng long đọc sách|看书的剑龙|책 읽는 스테고사우루스|Стегозавр с книгой|ستيغوصور يقرأ
Long neck with a scarf|Pescoçudo de cachecol|Cuellilargo con bufanda|Long cou à l’écharpe|Mahabang leeg na may bandana|Cổ dài quàng khăn|围围巾的长颈龙|목도리 두른 목 긴 공룡|Длинношей в шарфе|طويل العنق مع وشاح
Triceratops with a flower|Tricerátops com flor|Triceratops con flor|Tricératops à la fleur|Triceratops na may bulaklak|Khủng long ba sừng và hoa|拿花的三角龙|꽃 든 트리케라톱스|Трицератопс с цветком|تريسيراتوبس مع زهرة
Roller skating raptor|Raptor de patins|Raptor en patines|Raptor à roulettes|Raptor na nag-iiskeyt|Khủng long trượt patin|轮滑迅猛龙|롤러스케이트 타는 랩터|Раптор на роликах|رابتور على الزلاجات
Backpack ankylosaurus|Anquilossauro de mochila|Anquilosaurio con mochila|Ankylosaure à sac à dos|Ankylosaurus na may backpack|Khủng long đeo ba lô|背书包的甲龙|배낭 멘 안킬로사우루스|Анкилозавр с рюкзаком|أنكيلوصور مع حقيبة ظهر
Sleepy dino|Dino soninho|Dino dormilón|Dino endormi|Inaantok na dino|Khủng long buồn ngủ|爱睡觉的小恐龙|잠꾸러기 공룡|Сонный динозаврик|ديناصور نعسان
Ukulele dino|Dino do ukulele|Dino con ukelele|Dino au ukulélé|Dino na may ukulele|Khủng long chơi ukulele|弹尤克里里的恐龙|우쿨렐레 치는 공룡|Динозавр с укулеле|ديناصور يعزف الأوكوليلي
Photographer T-Rex|T-Rex fotógrafo|T-Rex fotógrafo|T-Rex photographe|T-Rex na litratista|Khủng long chụp ảnh|摄影师霸王龙|사진사 티라노|Тираннозавр-фотограф|تي ريكس المصوّر
Ramen dino|Dino do lámen|Dino con ramen|Dino au ramen|Dino na may ramen|Khủng long ăn ramen|吃拉面的恐龙|라멘 먹는 공룡|Динозавр с раменом|ديناصور يأكل الرامن
Rainy day triceratops|Tricerátops de guarda-chuva|Triceratops con paraguas|Tricératops au parapluie|Triceratops na may payong|Khủng long cầm ô|拿雨伞的三角龙|우산 든 트리케라톱스|Трицератопс с зонтом|تريسيراتوبس مع مظلة
Star-blowing dino|Dino que sopra estrela|Dino que sopla estrellas|Dino souffleur d’étoile|Dinong umiihip ng bituin|Khủng long thổi sao|吹星星的恐龙|별을 부는 공룡|Динозавр и звёздочка|ديناصور ينفخ نجمة"""),
'cat':('GATO',"""Cat in a box|Gato na caixa|Gato en la caja|Chat dans sa boîte|Pusa sa kahon|Mèo trong hộp|纸箱里的猫|상자 속 고양이|Кот в коробке|قطة في صندوق
Reading cat|Gato leitor|Gato lector|Chat lecteur|Pusang nagbabasa|Mèo đọc sách|看书的猫|책 읽는 고양이|Кот с книгой|قطة تقرأ
Cat in a teacup|Gato na xícara|Gato en la taza|Chat dans une tasse|Pusa sa tasa|Mèo trong tách trà|茶杯里的猫|찻잔 속 고양이|Кот в чашке|قطة في فنجان
Potted cat|Gato no vaso|Gato en maceta|Chat en pot|Pusa sa paso|Mèo trong chậu cây|花盆里的猫|화분 속 고양이|Кот в горшке|قطة في أصيص
Bread basket cat|Gato na cesta de pão|Gato en la canasta de pan|Chat dans la corbeille à pain|Pusa sa basket ng tinapay|Mèo trong giỏ bánh mì|面包篮里的猫|빵 바구니 고양이|Кот в хлебной корзине|قطة في سلة الخبز
Yarn cat|Gato do novelo|Gato con ovillo|Chat à la pelote|Pusa at sinulid|Mèo và cuộn len|玩毛线的猫|털실 고양이|Кот с клубком|قطة مع كرة صوف
Donut cat|Gato na rosquinha|Gato en la dona|Chat dans un donut|Pusa sa donut|Mèo trong bánh donut|甜甜圈猫|도넛 고양이|Кот в пончике|قطة في دونات
Music cat|Gato musical|Gato musical|Chat mélomane|Pusang mahilig sa musika|Mèo nghe nhạc|听音乐的猫|음악 듣는 고양이|Кот-меломан|قطة الموسيقى
Chef cat|Gato cozinheiro|Gato cocinero|Chat cuisinier|Pusang kusinero|Mèo đầu bếp|厨师猫|요리사 고양이|Кот-повар|قطة طاهية
Cat with a flower|Gato com flor|Gato con flor|Chat à la fleur|Pusa na may bulaklak|Mèo cầm hoa|拿花的猫|꽃 든 고양이|Кот с цветком|قطة مع زهرة
Cat hugging a fish|Gato abraçando um peixe|Gato abrazando un pez|Chat au poisson|Pusang yakap ang isda|Mèo ôm cá|抱鱼的猫|물고기를 안은 고양이|Кот с рыбкой|قطة تعانق سمكة
Goodnight cat|Gato boa noite|Gato buenas noches|Chat bonne nuit|Pusang matutulog na|Mèo chúc ngủ ngon|晚安猫|잘 자요 고양이|Кот на ночь|قطة تصبح على خير"""),
'dog':('CACHORRO',"""Golden retriever|Golden retriever|Golden retriever|Golden retriever|Golden retriever|Chó golden retriever|金毛犬|골든 리트리버|Золотистый ретривер|جولدن ريتريفر
Beagle|Beagle|Beagle|Beagle|Beagle|Chó beagle|比格犬|비글|Бигль|بيغل
Dachshund|Salsicha|Perro salchicha|Teckel|Dachshund|Chó lạp xưởng|腊肠犬|닥스훈트|Такса|داشهند
White poodle|Poodle branco|Poodle blanco|Caniche blanc|Puting poodle|Chó poodle trắng|白色贵宾犬|하얀 푸들|Белый пудель|بودل أبيض
French bulldog|Buldogue francês|Bulldog francés|Bouledogue français|French bulldog|Chó bull Pháp|法国斗牛犬|프렌치 불도그|Французский бульдог|بولدوغ فرنسي
German shepherd|Pastor alemão|Pastor alemán|Berger allemand|German shepherd|Chó béc giê Đức|德国牧羊犬|저먼 셰퍼드|Немецкая овчарка|راعٍ ألماني
Corgi|Corgi|Corgi|Corgi|Corgi|Chó corgi|柯基犬|웰시코기|Корги|كورغي
Dalmatian|Dálmata|Dálmata|Dalmatien|Dalmatian|Chó đốm|斑点狗|달마시안|Далматин|دلماسي
Husky|Husky|Husky|Husky|Husky|Chó husky|哈士奇|허스키|Хаски|هاسكي
Cavalier spaniel|Cavalier spaniel|Cavalier spaniel|Cavalier spaniel|Cavalier spaniel|Chó cavalier|骑士查理王犬|캐벌리어 스패니얼|Кавалер-спаниель|كافاليير سبانييل
Chihuahua|Chihuahua|Chihuahua|Chihuahua|Chihuahua|Chó chihuahua|吉娃娃|치와와|Чихуахуа|شيواوا
Schnauzer|Schnauzer|Schnauzer|Schnauzer|Schnauzer|Chó schnauzer|雪纳瑞|슈나우저|Шнауцер|شناوزر"""),
'book':('LIVRO',"""Cat on a book pile|Gato na pilha de livros|Gato sobre los libros|Chat sur une pile de livres|Pusa sa tambak ng libro|Mèo trên chồng sách|书堆上的猫|책 더미 위 고양이|Кот на стопке книг|قطة فوق الكتب
Book with wings|Livro com asas|Libro con alas|Livre ailé|Librong may pakpak|Sách có cánh|长翅膀的书|날개 달린 책|Книга с крыльями|كتاب بأجنحة
Reading owl|Coruja leitora|Búho lector|Chouette lectrice|Kuwagong nagbabasa|Cú đọc sách|看书的猫头鹰|책 읽는 부엉이|Сова с книгой|بومة تقرأ
Tea and a book|Chá e um livro|Té y un libro|Un thé et un livre|Tsaa at libro|Trà và sách|茶与书|차와 책|Чай и книга|شاي وكتاب
Bedtime book|Livro na hora de dormir|Libro de buenas noches|Livre du soir|Libro bago matulog|Sách trước giờ ngủ|睡前故事书|잠자리 책|Книга перед сном|كتاب ما قبل النوم
Reading mouse|Ratinho leitor|Ratoncito lector|Souris lectrice|Dagang nagbabasa|Chuột đọc sách|看书的小老鼠|책 읽는 생쥐|Мышонок с книгой|فأر يقرأ
Book with a bow|Livro com laço|Libro con moño|Livre au ruban|Librong may laso|Sách thắt nơ|系蝴蝶结的书|리본 묶은 책|Книга с бантом|كتاب بشريطة
Reading fox|Raposa leitora|Zorro lector|Renard lecteur|Sorang nagbabasa|Cáo đọc sách|看书的狐狸|책 읽는 여우|Лиса с книгой|ثعلب يقرأ
Reading lamp|Luminária de leitura|Lámpara de lectura|Lampe de lecture|Ilawan sa pagbabasa|Đèn đọc sách|阅读台灯|독서등|Лампа для чтения|مصباح القراءة
Bookish ghost|Fantasminha leitor|Fantasmita lector|Fantôme lecteur|Multong nagbabasa|Hồn ma mê sách|爱看书的小幽灵|책 읽는 유령|Призрак-книголюб|شبح يقرأ
Bookworm turtle|Tartaruga dos livros|Tortuga lectora|Tortue aux livres|Pagong na may libro|Rùa cõng sách|驮书的乌龟|책 짊어진 거북이|Черепаха с книгами|سلحفاة الكتب
Glasses and lavender|Óculos e lavanda|Lentes y lavanda|Lunettes et lavande|Salamin at lavender|Kính và oải hương|眼镜与薰衣草|안경과 라벤더|Очки и лаванда|نظارة وخزامى"""),
'cafe':('CAFE',"""Happy cappuccino|Cappuccino feliz|Capuchino feliz|Cappuccino joyeux|Masayang cappuccino|Cappuccino vui vẻ|开心卡布奇诺|행복한 카푸치노|Весёлый капучино|كابتشينو سعيد
Happy croissant|Croissant feliz|Cuernito feliz|Croissant joyeux|Masayang croissant|Bánh sừng bò vui vẻ|开心可颂|행복한 크루아상|Весёлый круассан|كرواسون سعيد
Happy donut|Rosquinha feliz|Dona feliz|Donut joyeux|Masayang donut|Donut vui vẻ|开心甜甜圈|행복한 도넛|Весёлый пончик|دونات سعيدة
Happy avocado|Abacate feliz|Aguacate feliz|Avocat joyeux|Masayang abokado|Quả bơ vui vẻ|开心牛油果|행복한 아보카도|Весёлый авокадо|أفوكادو سعيدة
Happy strawberry|Moranguinho feliz|Fresa feliz|Fraise joyeuse|Masayang strawberry|Dâu tây vui vẻ|开心草莓|행복한 딸기|Весёлая клубника|فراولة سعيدة
Happy cookie|Cookie feliz|Galleta feliz|Cookie joyeux|Masayang cookie|Bánh quy vui vẻ|开心曲奇|행복한 쿠키|Весёлое печенье|كوكيز سعيدة
Happy cheese bread|Pão de queijo feliz|Pan de queso feliz|Pain au fromage joyeux|Masayang cheese bread|Bánh phô mai vui vẻ|开心芝士面包球|행복한 치즈빵|Весёлая сырная булочка|خبز جبن سعيد
Happy cupcake|Cupcake feliz|Cupcake feliz|Cupcake joyeux|Masayang cupcake|Cupcake vui vẻ|开心纸杯蛋糕|행복한 컵케이크|Весёлый капкейк|كب كيك سعيد
Happy macaron|Macaron feliz|Macarrón feliz|Macaron joyeux|Masayang macaron|Macaron vui vẻ|开心马卡龙|행복한 마카롱|Весёлый макарон|ماكرون سعيد
Happy pretzel|Pretzel feliz|Pretzel feliz|Bretzel joyeux|Masayang pretzel|Pretzel vui vẻ|开心椒盐卷饼|행복한 프레첼|Весёлый крендель|بريتزل سعيد
Hot cocoa friends|Chocolate quente e marshmallows|Chocolate caliente con malvaviscos|Chocolat chaud et guimauves|Mainit na tsokolate at marshmallow|Ca cao nóng và kẹo dẻo|热可可与棉花糖|핫초코와 마시멜로|Какао с зефирками|كاكاو ساخن ومارشميلو
Happy moka pot|Cafeteira italiana feliz|Cafetera moka feliz|Cafetière moka joyeuse|Masayang moka pot|Ấm moka vui vẻ|开心摩卡壶|행복한 모카포트|Весёлая гейзерная кофеварка|إبريق موكا سعيد"""),
'forest':('FLORESTA',"""Happy fox|Raposa feliz|Zorro feliz|Renard joyeux|Masayang soro|Cáo vui vẻ|开心狐狸|행복한 여우|Весёлая лиса|ثعلب سعيد
Little bear|Ursinho|Osito|Petit ours|Munting oso|Gấu con|小熊|아기 곰|Мишка|دب صغير
Hedgehog with a leaf|Ouriço com folhinha|Erizo con hoja|Hérisson à la feuille|Hedgehog na may dahon|Nhím đội lá|顶叶子的刺猬|나뭇잎 쓴 고슴도치|Ёжик с листиком|قنفذ مع ورقة
Bunny with berries|Coelho com frutinhas|Conejo con bayas|Lapin aux baies|Kunehong may berry|Thỏ và quả mọng|拿浆果的兔子|열매 든 토끼|Зайка с ягодами|أرنب مع توت
Little fawn|Filhote de veado|Cervatillo|Petit faon|Munting usa|Nai con|小鹿|아기 사슴|Оленёнок|غزال صغير
Little raccoon|Guaxinim|Mapachito|Petit raton laveur|Munting raccoon|Gấu mèo|小浣熊|아기 너구리|Енотик|راكون صغير
Happy mushroom|Cogumelo feliz|Hongo feliz|Champignon joyeux|Masayang kabute|Nấm vui vẻ|开心蘑菇|행복한 버섯|Весёлый гриб|فطر سعيد
Squirrel with an acorn|Esquilo com bolota|Ardilla con bellota|Écureuil au gland|Ardilyang may acorn|Sóc ôm hạt dẻ|抱橡果的松鼠|도토리 든 다람쥐|Белка с жёлудем|سنجاب مع بلوطة
Little owl|Corujinha|Buhito|Petite chouette|Munting kuwago|Cú con|小猫头鹰|아기 부엉이|Совёнок|بومة صغيرة
Little badger|Texugo|Tejoncito|Petit blaireau|Munting badger|Lửng con|小獾|아기 오소리|Барсучок|غرير صغير
Little wolf|Lobinho|Lobito|Petit loup|Munting lobo|Sói con|小狼|아기 늑대|Волчонок|ذئب صغير
Kingfisher|Martim-pescador|Martín pescador|Martin-pêcheur|Kingfisher|Chim bói cá|翠鸟|물총새|Зимородок|رفراف"""),
'sea':('MAR',"""Happy octopus|Polvo feliz|Pulpo feliz|Pieuvre joyeuse|Masayang pugita|Bạch tuộc vui vẻ|开心章鱼|행복한 문어|Весёлый осьминог|أخطبوط سعيد
Happy whale|Baleia feliz|Ballena feliz|Baleine joyeuse|Masayang balyena|Cá voi vui vẻ|开心鲸鱼|행복한 고래|Весёлый кит|حوت سعيد
Sea turtle|Tartaruga marinha|Tortuga marina|Tortue de mer|Pawikan|Rùa biển|海龟|바다거북|Морская черепаха|سلحفاة بحرية
Jellyfish|Água-viva|Medusa|Méduse|Dikya|Sứa|水母|해파리|Медуза|قنديل البحر
Seahorse|Cavalo-marinho|Caballito de mar|Hippocampe|Kabayo ng dagat|Cá ngựa|海马|해마|Морской конёк|فرس البحر
Otter with a shell|Lontra com concha|Nutria con concha|Loutre au coquillage|Otter na may kabibe|Rái cá và vỏ sò|抱贝壳的水獭|조개 든 수달|Выдра с ракушкой|ثعلب ماء مع صدفة
Happy crab|Caranguejo feliz|Cangrejo feliz|Crabe joyeux|Masayang alimango|Cua vui vẻ|开心螃蟹|행복한 게|Весёлый краб|سلطعون سعيد
Starfish|Estrela-do-mar|Estrella de mar|Étoile de mer|Isdang-bituin|Sao biển|海星|불가사리|Морская звезда|نجم البحر
Clownfish|Peixe-palhaço|Pez payaso|Poisson-clown|Clownfish|Cá hề|小丑鱼|흰동가리|Рыба-клоун|سمكة المهرج
Baby seal|Filhote de foca|Foquita|Bébé phoque|Munting seal|Hải cẩu con|小海豹|아기 물범|Детёныш тюленя|فقمة صغيرة
Manta ray|Raia-manta|Mantarraya|Raie manta|Manta ray|Cá đuối manta|蝠鲼|만타가오리|Скат-манта|شيطان البحر
Happy dolphin|Golfinho feliz|Delfín feliz|Dauphin joyeux|Masayang lumba-lumba|Cá heo vui vẻ|开心海豚|행복한 돌고래|Весёлый дельфин|دلفين سعيد"""),
'space':('ESPACO',"""Astronaut cat|Gato astronauta|Gato astronauta|Chat astronaute|Astronautang pusa|Mèo phi hành gia|宇航员猫|우주비행사 고양이|Кот-космонавт|قطة رائدة فضاء
Happy planet|Planeta feliz|Planeta feliz|Planète joyeuse|Masayang planeta|Hành tinh vui vẻ|开心星球|행복한 행성|Весёлая планета|كوكب سعيد
Little rocket|Foguetinho|Cohetito|Petite fusée|Munting rocket|Tên lửa nhỏ|小火箭|꼬마 로켓|Маленькая ракета|صاروخ صغير
Sleepy moon|Lua soninho|Luna dormilona|Lune endormie|Inaantok na buwan|Trăng buồn ngủ|爱困的月亮|졸린 달님|Сонная луна|قمر نعسان
Shooting star|Estrela cadente|Estrella fugaz|Étoile filante|Bulalakaw|Sao băng|流星|별똥별|Падающая звезда|شهاب
Frog in a flying saucer|Sapo no disco voador|Rana en platillo volador|Grenouille en soucoupe volante|Palaka sa flying saucer|Ếch lái đĩa bay|开飞碟的青蛙|비행접시 탄 개구리|Лягушка в летающей тарелке|ضفدع في طبق طائر
Little robot|Robozinho|Robotito|Petit robot|Munting robot|Robot nhỏ|小机器人|꼬마 로봇|Маленький робот|روبوت صغير
Happy Earth|Terra feliz|Tierra feliz|Terre joyeuse|Masayang Mundo|Trái Đất vui vẻ|开心地球|행복한 지구|Весёлая Земля|أرض سعيدة
Astronaut dog|Cachorro astronauta|Perro astronauta|Chien astronaute|Astronautang aso|Chó phi hành gia|宇航员狗|우주비행사 강아지|Пёс-космонавт|كلب رائد فضاء
Happy meteor|Meteoro feliz|Meteoro feliz|Météore joyeux|Masayang meteor|Thiên thạch vui vẻ|开心陨石|행복한 유성|Весёлый метеор|نيزك سعيد
Flying saucer|Disco voador|Platillo volador|Soucoupe volante|Flying saucer|Đĩa bay|飞碟|비행접시|Летающая тарелка|طبق طائر
Happy telescope|Telescópio feliz|Telescopio feliz|Télescope joyeux|Masayang teleskopyo|Kính thiên văn vui vẻ|开心望远镜|행복한 망원경|Весёлый телескоп|تلسكوب سعيد"""),
'farm':('FAZENDA',"""Little cow|Vaquinha|Vaquita|Petite vache|Munting baka|Bò con|小奶牛|아기 젖소|Коровка|بقرة صغيرة
Happy pig|Porquinho feliz|Cerdito feliz|Cochon joyeux|Masayang baboy|Heo vui vẻ|开心小猪|행복한 돼지|Весёлая свинка|خنزير سعيد
Speckled hen|Galinha carijó|Gallina pinta|Poule mouchetée|Batik-batik na inahin|Gà mái đốm|芦花鸡|얼룩 암탉|Рябая курочка|دجاجة مرقطة
Fluffy sheep|Ovelha fofinha|Ovejita esponjosa|Mouton tout doux|Mabalahibong tupa|Cừu bông|蓬松小羊|복슬복슬 양|Пушистая овечка|خروف منفوش
Little horse|Cavalinho|Caballito|Petit cheval|Munting kabayo|Ngựa con|小马|아기 말|Лошадка|حصان صغير
White duck|Patinho branco|Patito blanco|Canard blanc|Puting pato|Vịt trắng|小白鸭|하얀 오리|Белая уточка|بطة بيضاء
Baby goat|Cabritinho|Cabrita|Petite chèvre|Munting kambing|Dê con|小山羊|아기 염소|Козлёнок|ماعز صغير
Little chick|Pintinho|Pollito|Petit poussin|Munting sisiw|Gà con|小鸡|병아리|Цыплёнок|كتكوت
Little donkey|Burrinho|Burrito|Petit âne|Munting asno|Lừa con|小毛驴|아기 당나귀|Ослик|حمار صغير
Red tractor|Trator vermelho|Tractor rojo|Tracteur rouge|Pulang traktora|Máy cày đỏ|红色拖拉机|빨간 트랙터|Красный трактор|جرار أحمر
Bunny with a carrot|Coelho com cenoura|Conejo con zanahoria|Lapin à la carotte|Kunehong may karot|Thỏ ôm cà rốt|抱胡萝卜的兔子|당근 안은 토끼|Зайка с морковкой|أرنب مع جزرة
Red barn|Celeiro vermelho|Granero rojo|Grange rouge|Pulang kamalig|Nhà kho đỏ|红色谷仓|빨간 헛간|Красный амбар|حظيرة حمراء"""),
'plant':('PLANTA',"""Blooming cactus|Cacto em flor|Cactus en flor|Cactus en fleur|Namumulaklak na cactus|Xương rồng nở hoa|开花的仙人掌|꽃 핀 선인장|Цветущий кактус|صبار مزهر
Monstera|Costela-de-adão|Monstera|Monstera|Monstera|Trầu bà Nam Mỹ|龟背竹|몬스테라|Монстера|مونستيرا
Succulent|Suculenta|Suculenta|Succulente|Succulent|Sen đá|多肉植物|다육식물|Суккулент|نبتة عصارية
Bonsai in bloom|Bonsai em flor|Bonsái en flor|Bonsaï en fleurs|Namumulaklak na bonsai|Bonsai nở hoa|开花的盆景|꽃 핀 분재|Цветущий бонсай|بونساي مزهر
Potted lavender|Lavanda no vaso|Lavanda en maceta|Lavande en pot|Lavender sa paso|Chậu oải hương|盆栽薰衣草|라벤더 화분|Лаванда в горшке|خزامى في أصيص
Potted sunflower|Girassol no vaso|Girasol en maceta|Tournesol en pot|Sunflower sa paso|Chậu hướng dương|盆栽向日葵|해바라기 화분|Подсолнух в горшке|دوار شمس في أصيص
Hanging pothos|Jiboia pendente|Potus colgante|Pothos suspendu|Nakasabit na pothos|Trầu bà treo|垂吊绿萝|걸이 스킨답서스|Подвесной потос|بوتس معلق
Peace lily|Lírio-da-paz|Lirio de la paz|Spathiphyllum|Peace lily|Lan ý|白掌|스파티필룸|Спатифиллум|زنبق السلام
Begonia|Begônia|Begonia|Bégonia|Begonia|Thu hải đường|秋海棠|베고니아|Бегония|بيغونيا
Fern|Samambaia|Helecho|Fougère|Pako|Dương xỉ|蕨类植物|고사리|Папоротник|سرخس
Pilea|Planta-da-amizade|Planta china del dinero|Pilea|Pilea|Cây kim tiền Trung Quốc|镜面草|필레아|Пилея|بيليا
Potted mint|Hortelã no vaso|Menta en maceta|Menthe en pot|Mint sa paso|Chậu bạc hà|盆栽薄荷|민트 화분|Мята в горшке|نعناع في أصيص"""),
'frog':('SAPO',"""Happy frog|Sapinho feliz|Ranita feliz|Grenouille joyeuse|Masayang palaka|Ếch vui vẻ|开心青蛙|행복한 개구리|Весёлый лягушонок|ضفدع سعيد
Frog with an umbrella|Sapo de guarda-chuva|Rana con paraguas|Grenouille au parapluie|Palakang may payong|Ếch che ô|打伞的青蛙|우산 쓴 개구리|Лягушонок с зонтом|ضفدع مع مظلة
Frog in rain boots|Sapo de botas|Rana con botas|Grenouille en bottes|Palakang naka-bota|Ếch đi ủng|穿雨靴的青蛙|장화 신은 개구리|Лягушонок в сапожках|ضفدع بحذاء مطر
Flute frog|Sapo flautista|Rana flautista|Grenouille flûtiste|Palakang nagpaplawta|Ếch thổi sáo|吹笛子的青蛙|피리 부는 개구리|Лягушонок-флейтист|ضفدع يعزف الناي
Frog with a flower crown|Sapo com coroa de flores|Rana con corona de flores|Grenouille à la couronne de fleurs|Palakang may koronang bulaklak|Ếch đội vòng hoa|戴花环的青蛙|화관 쓴 개구리|Лягушонок в венке|ضفدع بتاج زهور
Little tadpoles|Girininhos|Renacuajos|Petits têtards|Mga butete|Nòng nọc con|小蝌蚪|올챙이들|Головастики|شراغيف صغيرة
Reading frog|Sapo leitor|Rana lectora|Grenouille lectrice|Palakang nagbabasa|Ếch đọc sách|看书的青蛙|책 읽는 개구리|Лягушонок с книгой|ضفدع يقرأ
Frog in a teacup|Sapo na xícara|Rana en la taza|Grenouille dans une tasse|Palaka sa tasa|Ếch trong tách trà|茶杯里的青蛙|찻잔 속 개구리|Лягушонок в чашке|ضفدع في فنجان
Frog with a water lily|Sapo com vitória-régia|Rana con nenúfar|Grenouille au nénuphar|Palakang may water lily|Ếch và hoa súng|抱睡莲的青蛙|수련 든 개구리|Лягушонок с кувшинкой|ضفدع مع زنبق الماء
Backpack frog|Sapo de mochila|Rana con mochila|Grenouille à sac à dos|Palakang may backpack|Ếch đeo ba lô|背书包的青蛙|배낭 멘 개구리|Лягушонок с рюкзаком|ضفدع مع حقيبة ظهر
Frog on the moon|Sapo na lua|Rana en la luna|Grenouille sur la lune|Palaka sa buwan|Ếch trên trăng|月亮上的青蛙|달 위의 개구리|Лягушонок на луне|ضفدع على القمر
Frog on a bike|Sapo de bicicleta|Rana en bicicleta|Grenouille à vélo|Palaka sa bisikleta|Ếch đạp xe|骑车的青蛙|자전거 타는 개구리|Лягушонок на велосипеде|ضفدع على دراجة"""),
'magic':('MAGICO',"""Wizard bunny|Coelho mago|Conejo mago|Lapin magicien|Salamangkerong kuneho|Thỏ pháp sư|魔法师兔子|마법사 토끼|Кролик-волшебник|أرنب ساحر
Magic wand|Varinha mágica|Varita mágica|Baguette magique|Mahiwagang wand|Đũa thần|魔法棒|마법 지팡이|Волшебная палочка|عصا سحرية
Magic cauldron|Caldeirão mágico|Caldero mágico|Chaudron magique|Mahiwagang kaldero|Vạc phép|魔法坩埚|마법 솥|Волшебный котёл|قدر سحري
Little dragon|Dragãozinho|Dragoncito|Petit dragon|Munting dragon|Rồng con|小龙|아기 용|Дракончик|تنين صغير
Unicorn|Unicórnio|Unicornio|Licorne|Unicorn|Kỳ lân|独角兽|유니콘|Единорог|وحيد القرن الخيالي
Spell book|Livro de feitiços|Libro de hechizos|Grimoire|Aklat ng mahika|Sách phép thuật|魔法书|마법책|Книга заклинаний|كتاب التعاويذ
Mermaid|Sereia|Sirena|Sirène|Sirena|Nàng tiên cá|美人鱼|인어|Русалка|حورية البحر
Crystal tower|Torre de cristal|Torre de cristal|Tour de cristal|Toreng kristal|Tháp pha lê|水晶塔|수정 탑|Хрустальная башня|برج الكريستال
Potion bottle|Frasco de poção|Frasco de poción|Fiole de potion|Bote ng potion|Lọ thuốc phép|魔药瓶|마법 물약|Флакон с зельем|زجاجة جرعة سحرية
Phoenix|Fênix|Fénix|Phénix|Phoenix|Phượng hoàng lửa|凤凰|불사조|Феникс|طائر الفينيق
Forest fairy|Fada da floresta|Hada del bosque|Fée de la forêt|Diwata ng gubat|Tiên rừng|森林仙子|숲속 요정|Лесная фея|جنية الغابة
Wizard cat|Gato mago|Gato mago|Chat magicien|Salamangkerong pusa|Mèo pháp sư|魔法师猫|마법사 고양이|Кот-волшебник|قطة ساحرة"""),
'faith':('FE-FOFO',"""Sleeping angel|Anjinho dormindo|Angelito dormido|Ange endormi|Natutulog na anghel|Thiên thần ngủ|睡着的天使|잠자는 천사|Спящий ангел|ملاك نائم
Noah’s ark|Arca de Noé|Arca de Noé|Arche de Noé|Arko ni Noe|Tàu Nô-ê|诺亚方舟|노아의 방주|Ноев ковчег|سفينة نوح
Dove of peace|Pomba da paz|Paloma de la paz|Colombe de la paix|Kalapati ng kapayapaan|Bồ câu hòa bình|和平鸽|평화의 비둘기|Голубь мира|حمامة السلام
Lamb with lilies|Cordeirinho com lírios|Corderito con lirios|Agneau aux lys|Tupa na may lirio|Chiên con và hoa huệ|羔羊与百合|백합과 어린양|Ягнёнок с лилиями|حمل مع زنابق
Candlelight|Luz de vela|Luz de vela|Lueur de bougie|Liwanag ng kandila|Ánh nến|烛光|촛불|Свет свечи|ضوء شمعة
Little church|Igrejinha|Iglesita|Petite église|Munting simbahan|Nhà thờ nhỏ|小教堂|작은 교회|Маленькая церковь|كنيسة صغيرة
Cross with a flower|Cruz com flor|Cruz con flor|Croix fleurie|Krus na may bulaklak|Thánh giá và hoa|十字架与花|꽃과 십자가|Крест с цветком|صليب مع زهرة
Praying hands|Mãos em oração|Manos en oración|Mains en prière|Mga kamay na nagdarasal|Đôi tay cầu nguyện|祈祷的双手|기도하는 손|Молитвенные руки|يدان في صلاة
Heart with a star|Coração com estrela|Corazón con estrella|Cœur étoilé|Pusong may bituin|Trái tim và ngôi sao|心与星|별을 품은 하트|Сердце со звездой|قلب مع نجمة
Rainbow of hope|Arco-íris da esperança|Arcoíris de esperanza|Arc-en-ciel d’espoir|Bahaghari ng pag-asa|Cầu vồng hy vọng|希望彩虹|희망의 무지개|Радуга надежды|قوس قزح الأمل
Olive branch|Ramo de oliveira|Rama de olivo|Rameau d’olivier|Sanga ng olibo|Cành ô liu|橄榄枝|올리브 가지|Оливковая ветвь|غصن زيتون
Holy book|Livro sagrado|Libro sagrado|Livre saint|Banal na aklat|Sách thánh|圣书|거룩한 책|Священная книга|كتاب مقدس""")}
T={}; ARQ={}
for k,(arq,nomes) in F.items():
    for n,l in enumerate(nomes.split('\n'),1):
        v=l.split('|'); assert len(v)==10,(k,n,len(v)); T[f'cute-{k}-{n:02d}']=v; ARQ[f'cute-{k}-{n:02d}']=D/f'AD-{arq}-{n:02d}.png'
def imagens(so=None):
    for i,f in ARQ.items():
        if so and i not in so: continue
        im=Image.open(f).convert('RGB'); m=Image.new('RGB',(240,240),(255,246,229)); m.paste(im.resize((200,200),Image.LANCZOS),(20,20))
        for pasta,ext,x,kw in(('assets/art/_paper','webp',im.resize((600,600),Image.LANCZOS),{'quality':84,'method':6}),('assets/print/_paper','jpg',im.resize((1350,1350),Image.LANCZOS),{'quality':93,'subsampling':0,'dpi':(450,450)}),('assets/email/paper','jpg',m,{'quality':84})):
            q=R/pasta/'sticker'/f'{i}.{ext}'; q.parent.mkdir(parents=True,exist_ok=True); x.save(q,**kw)
if __name__=='__main__': imagens()
