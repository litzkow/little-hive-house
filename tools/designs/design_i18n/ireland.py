"""Ireland: the Irish (céad míle fáilte, sláinte, a stór mo chroí) and the Irish-English sayings stay; the lines that
explain them, and the old blessing, are in each language."""
from design_i18n import make

T = make([
    ("A HUNDRED THOUSAND WELCOMES", "cem mil boas-vindas", "cien mil bienvenidas", "cent mille bienvenues", "sandaang libong pagsalubong", "trăm nghìn lời chào đón",
     "十万个欢迎", "십만 번의 환영", "сто тысяч приветствий", "مئة ألف ترحيب"),
    ("TO YOUR HEALTH", "à sua saúde", "a tu salud", "à ta santé", "sa iyong kalusugan", "chúc sức khỏe", "祝你健康", "건강을 위하여", "за твоё здоровье", "في صحتك"),
    ("Maytheroad", "Que o caminho", "Que el camino", "Que la route", "Nawa'y ang daan", "Mong con đường", "愿道路", "길이 너를", "Пусть дорога", "ليتقدّم الطريق"),
    ("risetomeetyou", "venha ao seu encontro", "salga a tu encuentro", "vienne à ta rencontre", "ay sumalubong sa iyo", "đón bước chân bạn", "迎你而来",
     "맞이하러 오기를", "выйдет тебе навстречу", "للقائك"),
    ("MAY THE WIND BE ALWAYS AT YOUR BACK", "e o vento sempre sopre a seu favor", "y que el viento siempre sople a tu espalda",
     "et que le vent soit toujours dans ton dos", "at ang hangin ay laging nasa likod mo", "và gió luôn thổi sau lưng bạn", "愿风永远在你身后",
     "바람이 늘 네 등 뒤에서 불기를", "и ветер всегда дует в спину", "والريح دائمًا خلفك"),
    ("COME IN, SIT DOWN", "entra, senta aí", "pasa, siéntate", "entre, assieds-toi", "pasok, upo ka", "vào đây, ngồi đi", "进来坐吧", "들어와서 앉아", "заходи, садись",
     "تفضّل، اجلس"),
    ("LOVE · LOYALTY · FRIENDSHIP", "amor · lealdade · amizade", "amor · lealtad · amistad", "amour · loyauté · amitié", "pag-ibig · katapatan · pagkakaibigan",
     "tình yêu · lòng trung thành · tình bạn", "爱 · 忠诚 · 友谊", "사랑 · 충성 · 우정", "любовь · верность · дружба", "حب · وفاء · صداقة"),
    ("AND A POT OF TEA", "e um bule de chá", "y una tetera", "et une théière", "at isang tsarera ng tsaa", "và một ấm trà", "和一壶茶", "그리고 차 한 주전자",
     "и чайник чая", "وإبريق شاي"),
])
TITLE = {"may-the-road-rise": ["Maytheroad", "risetomeetyou"]}
