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
Schnauzer|Schnauzer|Schnauzer|Schnauzer|Schnauzer|Chó schnauzer|雪纳瑞|슈나우저|Шнауцер|شناوزر""")}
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
