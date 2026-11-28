"""Faith: the other faiths (Nov 2026), at the same level as the Christian set: 15 phrases per faith, each in English,
Portuguese and Spanish, the original script alongside where the faith has one. One collection per faith
(faith-jewish, faith-islamic ...), all gathered under the Faith group on the site.

Sources are public domain or short, widely used phrases: Hebrew Bible and prayers, the Qur'an (short phrases),
the Upanishads and the Gita, the Dhammapada (Müller 1881), Allan Kardec (d. 1869), the Guru Granth Sahib,
Bahá'u'lláh (short phrases), the Tao Te Ching (Legge 1891). Orixá salutations are traditional greetings. Islamic
designs never show figures; orixás are shown by their symbols and colours, never drawn as characters.

Run from tools/designs:  python3 faith_world.py [faith ...] [--only slug ...]
"""
import sys

from common import save
from storybook_classics_painted import Doc2
import faith_styles as S

from faith_i18n import SUFFIX, ACTIVE as LANG_LIST, text as _text  # every language the designs are drawn in

THEMES = {
    "jewish": {
        "ink": "#1E2E52", "acc": "#A8822E", "paper": "#F7F4EC", "blooms": ["#E2E8F2", "#F2E8D2"], "sfont": "hebrew",
        "flowers": [("#FFFFFF", "#E8EEF6", "#8AA0C0"), ("#FCE2C8", "#F0B878", "#B8783A"), ("#F2F0FA", "#C8C0E8", "#6E62A8")],
        "leaves": S.OLIVE_L, "glass": ["blue", "sky", "violet"], "glass_motif": "#2A4A8A", "motif": "star", "line_motif": "menorah",
        "deep": "#1C2C4E", "deep2": "#1C2C4E", "plaque": ("#F8F1E2", "#ECDFC6", "#CDB890", "#22385A", "#B08A3E", "#8FA3BF"),
        "land": "hills", "plant": "pomegranate", "house_motif": "star", "tile": "mandala", "tile_cols": ("#2A4A8A", "#D9A945", "#1C2C4E"),
        "illum": ("#2A4A8A", "#8A2A3A"), "trio_cols": ["#2A4A8A", "#A8822E", "#8A2A3A"], "rainbow": ["#2A4A8A", "#6E8AC0", "#D9A945", "#F2D88A"],
        "cute": ("#E4ECF6", "#FBFAF6", "#1E2E52", "#3E5A9A"), "cute_dots": ["#2A4A8A", "#D9A945", "#6E8AC0", "#F2D88A"],
        "heart": ("#F6F8FC", "#BCD0EC", "#7E9CCC", "#1E2E52"), "sun": ("#F6F2E6", "#D9C08A", "#C8A050", "#A8822E", "#1E2E52", "#3E5A9A"),
    },
    "islamic": {
        "ink": "#1E4A46", "acc": "#A8822E", "paper": "#F6F2E6", "blooms": ["#DCEAE4", "#F2E8D2"], "sfont": "arabic",
        "flowers": [("#FFFFFF", "#EAF2EE", "#8AB0A2"), ("#FCE8C8", "#F0C078", "#B8843A"), ("#FAE2DC", "#E8A49A", "#A85A50")],
        "leaves": S.SAGE, "glass": ["green", "blue", "sky"], "glass_motif": "#1E6A5E", "motif": "crescent", "line_motif": "niche",
        "deep": "#173F3A", "deep2": "#173F3A", "pattern": "stars", "plaque": ("#F6F2E3", "#E7E0C6", "#C6BB92", "#2F5148", "#B08A3E", "#8FAE9F"),
        "land": "dunes", "plant": "palm", "house_motif": "crescent", "tile": "zellige", "tile_cols": ("#2E6E64", "#D9A945", "#1E4A46"),
        "illum": ("#1E5A54", "#8A2A3A"), "trio_cols": ["#1E6A5E", "#A8822E", "#8A2A3A"], "arch": "pointed",
        "cute": ("#E2EFEA", "#FBFAF4", "#1E4A46", "#2E7A6E"), "cute_dots": ["#2E7A6E", "#D9A945", "#8AB0A2", "#C8643A"],
        "heart": ("#F4F8F6", "#B8DCD2", "#7EB8A8", "#1E4A46"), "sun": ("#F7F0E0", "#E8C98A", "#D9A945", "#C08A2E", "#1E4A46", "#2E7A6E"),
    },
    "hindu": {
        "ink": "#6E2A14", "acc": "#C7772E", "paper": "#FBF2E2", "blooms": ["#FCE2C0", "#F8D8D0"], "sfont": "deva",
        "flowers": [("#FFE2A8", "#F6A830", "#B8641A"), ("#FAD4D0", "#E88A9A", "#A8405A"), ("#FFF4DA", "#F2C86A", "#B88A2A")],
        "leaves": S.SAGE, "glass": ["ruby", "green", "violet"], "glass_motif": "#E88A9A", "motif": "lotus", "line_motif": "diya",
        "deep": "#5A1E2E", "deep2": "#5A1E2E", "pattern": "dots", "plaque": ("#FBF0DD", "#F2DDBA", "#DDB585", "#6E2F1C", "#C7772E", "#E3A869"),
        "land": "mountains", "plant": "marigold", "house_motif": "glyph:deva:ॐ", "tile": "mandala", "tile_cols": ("#C7772E", "#F2C86A", "#7A2E2A"),
        "illum": ("#B8641A", "#A8302A"), "trio_cols": ["#C7772E", "#A8302A", "#5E7A3A"],
        "rainbow": ["#E8508A", "#F2A21E", "#F6D23A", "#5AAE6A", "#3E8AD0"],
        "cute": ("#FCE6D4", "#FFF8EE", "#6E2A14", "#C7772E"), "cute_dots": ["#F2A21E", "#E8508A", "#F6D23A", "#C7772E"],
        "heart": ("#FFF6EC", "#F6C8A0", "#E89A60", "#6E2A14"),
    },
    "buddhist": {
        "ink": "#5E2C24", "acc": "#C98A2E", "paper": "#F8F2E6", "blooms": ["#F2E2D2", "#E8ECD8"], "sfont": "deva",
        "flowers": [("#FFE6EC", "#F2A0B4", "#B8506A"), ("#FFFFFF", "#F6E6EA", "#C89AAA"), ("#FFF2D2", "#F2CC7A", "#B88A30")],
        "leaves": S.SAGE, "glass": ["ruby", "sky", "green"], "glass_motif": "#C98A2E", "motif": "wheel", "line_motif": "lotus",
        "deep": "#4A2A20", "deep2": "#5E2C24", "pattern": "dots", "plaque": ("#F8F0E0", "#EEDFC4", "#D2B98E", "#5E2C24", "#C98A2E", "#D9A86A"),
        "land": "mountains", "plant": "bamboo", "house_motif": "wheel", "tile": "lattice", "tile_cols": ("#8A3A2A", "#D9A945", "#4A2A20"),
        "illum": ("#8A3A2A", "#C98A2E"), "trio_cols": ["#8A3A2A", "#C98A2E", "#5E7A3A"], "rainbow": ["#C98A2E", "#E2B15A", "#E9CF9A", "#B8C49A"],
        "cute": ("#F6E8DC", "#FFFAF2", "#5E2C24", "#C98A2E"), "cute_dots": ["#C98A2E", "#E2B15A", "#B8506A", "#8EB07A"],
        "heart": ("#FFF6F2", "#F2C2C8", "#E098A6", "#5E2C24"), "leaf": ("#D2E2BC", "#8EB07A", "#4E6E3E"),
    },
    "spiritist": {
        "ink": "#2E3A5A", "acc": "#A88A4E", "paper": "#F6F4F0", "blooms": ["#E4E8F2", "#F2ECE0"], "sfont": "hebrew",
        "flowers": [("#FFFFFF", "#EEF0F6", "#9AA6C0"), ("#FCEFD8", "#F2D2A0", "#B89A5A"), ("#F6EAF0", "#E2C2D2", "#A07A90")],
        "leaves": S.OLIVE_L, "glass": ["sky", "blue", "violet"], "glass_motif": "#6A80B0", "motif": "dove", "line_motif": "book",
        "deep": "#26314E", "deep2": "#26314E", "pattern": "dots", "plaque": ("#F7F4EC", "#E8E2D4", "#C8BCA4", "#2E3A5A", "#A88A4E", "#9AA6C0"),
        "land": "dawn", "plant": "olive", "house_motif": "dove", "tile": "mandala", "tile_cols": ("#6A80B0", "#E2C88A", "#2E3A5A"),
        "illum": ("#3E5A9A", "#A88A4E"), "trio_cols": ["#3E5A9A", "#A88A4E", "#8A5A7A"], "rainbow": ["#9AA6C0", "#C8B4D8", "#F2D2A0", "#C8DAB0"],
        "cute": ("#E8ECF4", "#FBFAF8", "#2E3A5A", "#6A80B0"), "cute_dots": ["#9AA6C0", "#F2D2A0", "#C8B4D8", "#C8DAB0"],
        "heart": ("#F8F8FA", "#D0D8EC", "#9AA6C0", "#2E3A5A"),
    },
    "sikh": {
        "ink": "#1E2E5A", "acc": "#D98A1E", "paper": "#FBF4E6", "blooms": ["#FCE2B8", "#E2E8F2"], "sfont": "gurmukhi",
        "flowers": [("#FFE2A8", "#F6A830", "#B8641A"), ("#FFFFFF", "#EEF0F6", "#9AA6C0"), ("#FFF4DA", "#F2C86A", "#B88A2A")],
        "leaves": S.SAGE, "glass": ["blue", "gold", "sky"], "glass_motif": "#1E3A7A", "motif": "glyph:gurmukhi:ੴ", "line_motif": "glyph:gurmukhi:ੴ",
        "deep": "#1C2A50", "deep2": "#1C2A50", "pattern": "stars", "plaque": ("#FBF2E0", "#F0DEBA", "#D8B888", "#1E2E5A", "#D98A1E", "#E8B868"),
        "land": "hills", "plant": "marigold", "house_motif": "glyph:gurmukhi:ੴ", "tile": "mandala", "tile_cols": ("#1E3A7A", "#F2B23A", "#1C2A50"),
        "illum": ("#1E3A7A", "#D98A1E"), "trio_cols": ["#1E3A7A", "#D98A1E", "#5E7A3A"], "rainbow": ["#1E3A7A", "#3E6AB0", "#F2B23A", "#F6D88A"],
        "cute": ("#FCEBD2", "#FFFAF0", "#1E2E5A", "#D98A1E"), "cute_dots": ["#F2B23A", "#1E3A7A", "#D98A1E", "#6E8AC0"],
        "heart": ("#FFF8EE", "#F8D49A", "#F0A848", "#1E2E5A"), "sun": ("#FBF2E0", "#F6C860", "#F2A830", "#E0882A", "#1E2E5A", "#C8641A"),
    },
    "umbanda-candomble": {
        "ink": "#3A2418", "acc": "#B8862E", "paper": "#FAF4EA", "blooms": ["#F2E2D0", "#E2ECE6"], "sfont": "hebrew",
        "flowers": [("#FFFFFF", "#F2EEE6", "#B8AE9A"), ("#FFF0C0", "#F2CC4A", "#B88A1A"), ("#DCEAF6", "#8AB8E0", "#3E6EA8")],
        "leaves": S.SAGE, "glass": ["blue", "sky", "green"], "glass_motif": "#2A5AB0", "motif": "cowrie", "line_motif": "cowrie",
        "deep": "#3A2418", "deep2": "#2A1A12", "pattern": "dots", "plaque": ("#FBF2E4", "#F0E0C6", "#D8C0A0", "#3A2418", "#B8862E", "#D8B080"),
        "land": "sea", "plant": "leaves", "house_motif": "cowrie", "tile": "mandala", "tile_cols": ("#B8862E", "#F2E2C0", "#5A3422"),
        "illum": ("#2A5AB0", "#B0262A"), "trio_cols": ["#2A5AB0", "#B8862E", "#B0262A"],
        "cute": ("#F6E8DA", "#FFFAF4", "#3A2418", "#B8862E"), "heart": ("#FFF8F2", "#F2D2B8", "#E0A880", "#3A2418"),
    },
    "bahai": {
        "ink": "#3A2E5A", "acc": "#B08A3E", "paper": "#F8F4EE", "blooms": ["#ECE4F2", "#F2EAD8"], "sfont": "arabic",
        "flowers": [("#FAD4D0", "#E88A88", "#A8404A"), ("#FDF2E4", "#F2D2B0", "#C88E60"), ("#F2ECF8", "#D2C4E8", "#8A78B8")],
        "leaves": S.SAGE, "glass": ["violet", "gold", "sky"], "glass_motif": "#6A4AA0", "motif": "ninestar", "line_motif": "ninestar",
        "deep": "#2E2448", "deep2": "#2E2448", "pattern": "stars", "plaque": ("#F8F2EC", "#ECE0D4", "#CDBCA8", "#3A2E5A", "#B08A3E", "#B8A6D0"),
        "land": "hills", "plant": "blossom", "house_motif": "ninestar", "tile": "mandala", "tile_cols": ("#6A4AA0", "#E2C88A", "#2E2448"),
        "illum": ("#5A3E9A", "#A8302A"), "trio_cols": ["#5A3E9A", "#B08A3E", "#A8405A"], "rainbow": ["#A8405A", "#E2A15A", "#E9C98A", "#9AAE8A", "#7AAAD0", "#8A78B8"],
        "cute": ("#EEE6F4", "#FCFAFE", "#3A2E5A", "#6A4AA0"), "heart": ("#FAF6FC", "#E2D2EE", "#B8A0D8", "#3A2E5A"),
    },
    "taoist": {
        "ink": "#1E1E1E", "acc": "#A8302A", "paper": "#F6F0E2", "blooms": ["#E8E2D2", "#E2E8DC"], "sfont": "cjk",
        "flowers": [("#FCE2E6", "#F0A8B8", "#B8506A"), ("#FFFFFF", "#F4EEE6", "#B8AE9A"), ("#FDF0D8", "#F2C88A", "#B8863A")],
        "leaves": S.SAGE, "glass": ["ruby", "green", "gold"], "glass_motif": "#1E1E1E", "motif": "yinyang", "line_motif": "yinyang",
        "deep": "#1E2A24", "deep2": "#7A1E1A", "pattern": "dots", "plaque": ("#F8F2E4", "#ECE2CC", "#CDBC9A", "#1E1E1E", "#A8302A", "#C8A06A"),
        "land": "mountains", "plant": "bamboo", "house_motif": "yinyang", "tile": "lattice", "tile_cols": ("#A8302A", "#D9A945", "#3A1A14"),
        "illum": ("#1E4A3A", "#A8302A"), "trio_cols": ["#1E4A3A", "#A8302A", "#B8863A"], "brocade": "#7A2A22",
        "cute": ("#F4E8DC", "#FFFAF2", "#1E1E1E", "#A8302A"), "heart": ("#FBF6F2", "#E8D2C8", "#C89A8A", "#3A1E1A"),
    },
}



P = {"jewish": [
    {"key": "shalom", "style": "plaque", "script": "שָׁלוֹם",
     "en": (["Shalom"], "peace be upon this home", None), "pt": (["Shalom"], "paz sobre este lar", None), "es": (["Shalom"], "paz en este hogar", None)},
    {"key": "shabbat-shalom", "style": "shabbat", "script": "שַׁבָּת שָׁלוֹם",
     "en": (["Shabbat Shalom"], "a peaceful Sabbath", None), "pt": (["Shabat Shalom"], "um Shabat de paz", None), "es": (["Shabat Shalom"], "un Shabat de paz", None)},
    {"key": "lchaim", "style": "sunburst", "script": "לְחַיִּים",
     "en": (["L'chaim!"], "to life", None), "pt": (["L'chaim!"], "à vida", None), "es": (["¡L'jaim!"], "por la vida", None)},
    {"key": "shema-yisrael", "style": "script", "script": "שְׁמַע יִשְׂרָאֵל", "big": "שְׁמַע יִשְׂרָאֵל",
     "en": (["Hear, O Israel"], "the Lord is One", "DEUTERONOMY 6:4"), "pt": (["Ouve, Israel"], "o Senhor é um", "DEUTERONÔMIO 6:4"),
     "es": (["Oye, Israel"], "el Señor uno es", "DEUTERONOMIO 6:4")},
    {"key": "mazel-tov", "style": "cute", "script": "מַזָּל טוֹב",
     "en": (["Mazel", "Tov!"], None, None), "pt": (["Mazel", "Tov!"], "parabéns e boa sorte", None), "es": (["Mazel", "Tov!"], "felicidades", None)},
    {"key": "baruch-haba", "style": "house", "script": "בָּרוּךְ הַבָּא",
     "en": (["Baruch Haba"], "welcome to our home", None), "pt": (["Baruch Haba"], "bem-vindo ao nosso lar", None), "es": (["Baruj Habá"], "bienvenido a nuestro hogar", None)},
    {"key": "happy-hanukkah", "style": "glass", "script": "חַג חֲנֻכָּה שָׂמֵחַ", "motif_glass": "menorah",
     "en": (["Happy Hanukkah"], None, "THE FESTIVAL OF LIGHTS"), "pt": (["Feliz Chanuká"], None, "A FESTA DAS LUZES"), "es": (["Feliz Janucá"], None, "LA FIESTA DE LAS LUCES")},
    {"key": "shanah-tovah", "style": "corners", "script": "שָׁנָה טוֹבָה",
     "en": (["Shanah Tovah"], "a good and sweet year", None), "pt": (["Shaná Tová"], "um ano bom e doce", None), "es": (["Shaná Tová"], "un año bueno y dulce", None)},
    {"key": "tikkun-olam", "style": "land", "script": "תִּקּוּן עוֹלָם", "land": "dawn",
     "en": (["Tikkun Olam"], "repair the world", None), "pt": (["Tikun Olam"], "consertar o mundo", None), "es": (["Tikún Olam"], "reparar el mundo", None)},
    {"key": "hinei-ma-tov", "style": "wreath", "script": "הִנֵּה מַה טּוֹב",
     "en": (["How good", "and pleasant"], "to dwell together in unity", "PSALM 133:1"), "pt": (["Como é bom", "e agradável"], "viverem unidos os irmãos", "SALMOS 133:1"),
     "es": (["Qué bueno", "y delicioso"], "es habitar juntos en armonía", "SALMOS 133:1")},
    {"key": "love-your-neighbor", "style": "heart", "script": "וְאָהַבְתָּ לְרֵעֲךָ כָּמוֹךָ",
     "en": (["Love your neighbor", "as yourself"], None, "LEVITICUS 19:18"), "pt": (["Ama o teu próximo", "como a ti mesmo"], None, "LEVÍTICO 19:18"),
     "es": (["Ama a tu prójimo", "como a ti mismo"], None, "LEVÍTICO 19:18")},
    {"key": "yevarechecha", "style": "night", "script": "יְבָרֶכְךָ וְיִשְׁמְרֶךָ",
     "en": (["May the Lord", "bless you"], "and keep you", "NUMBERS 6:24"), "pt": (["O Senhor", "te abençoe"], "e te guarde", "NÚMEROS 6:24"),
     "es": (["El Señor", "te bendiga"], "y te guarde", "NÚMEROS 6:24")},
    {"key": "chai", "style": "illum", "script": "חַי", "main_size": 130, "script_size": 170,
     "en": (["Chai"], "life", None), "pt": (["Chai"], "vida", None), "es": (["Jai"], "vida", None)},
    {"key": "let-there-be-light", "style": "line", "script": "יְהִי אוֹר",
     "en": (["Let there", "be light"], None, "GENESIS 1:3"), "pt": (["Haja luz"], None, "GÊNESIS 1:3"), "es": (["Sea la luz"], None, "GÉNESIS 1:3")},
    {"key": "bless-this-home", "style": "tile", "script": "בְּרָכָה", "tile_motif": "hamsa",
     "en": (["Bless", "this home"], None, None), "pt": (["Abençoe", "este lar"], None, None), "es": (["Bendice", "este hogar"], None, None)},
]}

P["islamic"] = [
    {"key": "bismillah", "style": "plaque", "script": "بِسْمِ ٱللَّٰهِ",
     "en": (["Bismillah"], "in the name of God", None), "pt": (["Bismillah"], "em nome de Deus", None), "es": (["Bismillah"], "en el nombre de Dios", None)},
    {"key": "assalamu-alaikum", "style": "arch", "script": "ٱلسَّلَامُ عَلَيْكُمْ",
     "en": (["Assalamu Alaikum"], "peace be upon you", None), "pt": (["Assalamu Alaikum"], "a paz esteja com você", None), "es": (["Assalamu Alaikum"], "la paz sea contigo", None)},
    {"key": "alhamdulillah", "style": "wreath", "script": "ٱلْحَمْدُ لِلَّٰهِ",
     "en": (["Alhamdulillah"], "all praise is due to God", None), "pt": (["Alhamdulillah"], "louvado seja Deus", None), "es": (["Alhamdulillah"], "alabado sea Dios", None)},
    {"key": "subhanallah", "style": "script", "script": "سُبْحَانَ ٱللَّٰهِ",
     "en": (["SubhanAllah"], "glory be to God", None), "pt": (["SubhanAllah"], "glória a Deus", None), "es": (["SubhanAllah"], "gloria a Dios", None)},
    {"key": "inshallah", "style": "sunburst", "script": "إِن شَاءَ ٱللَّٰهُ",
     "en": (["InshaAllah"], "God willing", None), "pt": (["InshaAllah"], "se Deus quiser", None), "es": (["InshaAllah"], "si Dios quiere", None)},
    {"key": "mashallah", "style": "corners", "script": "مَا شَاءَ ٱللَّٰهُ",
     "en": (["MashaAllah"], "what God has willed", None), "pt": (["MashaAllah"], "o que Deus quis", None), "es": (["MashaAllah"], "lo que Dios ha querido", None)},
    {"key": "ramadan-kareem", "style": "glass", "script": "رَمَضَان كَرِيم", "motif_glass": "lantern",
     "en": (["Ramadan Kareem"], None, "A GENEROUS RAMADAN"), "pt": (["Ramadã Kareem"], None, "UM RAMADÃ GENEROSO"), "es": (["Ramadán Karim"], None, "UN RAMADÁN GENEROSO")},
    {"key": "eid-mubarak", "style": "cute", "script": "عِيد مُبَارَك",
     "en": (["Eid", "Mubarak"], "a blessed Eid", None), "pt": (["Eid", "Mubarak"], "um Eid abençoado", None), "es": (["Eid", "Mubarak"], "un Eid bendecido", None)},
    {"key": "with-hardship-comes-ease", "style": "land", "script": "إِنَّ مَعَ ٱلْعُسْرِ يُسْرًا", "land": "dunes",
     "en": (["With hardship", "comes ease"], None, "QUR'AN 94:6"), "pt": (["Com a dificuldade", "vem a facilidade"], None, "ALCORÃO 94:6"),
     "es": (["Con la dificultad", "viene la facilidad"], None, "CORÁN 94:6")},
    {"key": "he-is-with-you", "style": "night", "script": "وَهُوَ مَعَكُمْ أَيْنَ مَا كُنتُمْ",
     "en": (["He is with you", "wherever you are"], None, "QUR'AN 57:4"), "pt": (["Ele está contigo", "onde quer que estejas"], None, "ALCORÃO 57:4"),
     "es": (["Él está contigo", "dondequiera que estés"], None, "CORÁN 57:4")},
    {"key": "god-is-with-the-patient", "style": "tile", "script": "إِنَّ ٱللَّٰهَ مَعَ ٱلصَّابِرِينَ",
     "en": (["God is with", "the patient"], None, "QUR'AN 2:153"), "pt": (["Deus está com", "os pacientes"], None, "ALCORÃO 2:153"),
     "es": (["Dios está con", "los pacientes"], None, "CORÁN 2:153")},
    {"key": "remember-me", "style": "illum", "script": "فَٱذْكُرُونِىٓ أَذْكُرْكُمْ",
     "en": (["Remember Me", "I will remember you"], None, "QUR'AN 2:152"), "pt": (["Lembrai-vos de Mim", "e Eu Me lembrarei de vós"], None, "ALCORÃO 2:152"),
     "es": (["Acordaos de Mí", "y Yo me acordaré de vosotros"], None, "CORÁN 2:152")},
    {"key": "god-is-the-light", "style": "line", "script": "ٱللَّٰهُ نُورُ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ",
     "en": (["God is the Light"], "of the heavens and the earth", "QUR'AN 24:35"), "pt": (["Deus é a Luz"], "dos céus e da terra", "ALCORÃO 24:35"),
     "es": (["Dios es la Luz"], "de los cielos y de la tierra", "CORÁN 24:35")},
    {"key": "bless-this-home", "style": "house", "script": "ٱللَّٰهُمَّ بَارِكْ فِي بَيْتِنَا",
     "en": (["Bless", "this home"], None, None), "pt": (["Abençoa", "este lar"], None, None), "es": (["Bendice", "este hogar"], None, None)},
    {"key": "my-mercy", "style": "heart", "script": "وَرَحْمَتِي وَسِعَتْ كُلَّ شَيْءٍ",
     "en": (["My mercy", "embraces all things"], None, "QUR'AN 7:156"), "pt": (["Minha misericórdia", "abrange todas as coisas"], None, "ALCORÃO 7:156"),
     "es": (["Mi misericordia", "abarca todas las cosas"], None, "CORÁN 7:156")},
]

P["hindu"] = [
    {"key": "om-shanti", "style": "plaque", "script": "ॐ शान्ति",
     "en": (["Om Shanti"], "peace, peace, peace", None), "pt": (["Om Shanti"], "paz, paz, paz", None), "es": (["Om Shanti"], "paz, paz, paz", None)},
    {"key": "om", "style": "pond", "script": "ॐ", "script_size": 150,
     "en": (["Om"], "the sacred sound of creation", None), "pt": (["Om"], "o som sagrado da criação", None), "es": (["Om"], "el sonido sagrado de la creación", None)},
    {"key": "lead-me-to-light", "style": "line", "script": "तमसो मा ज्योतिर्गमय",
     "en": (["Lead me", "from darkness to light"], None, "THE UPANISHADS"), "pt": (["Conduz-me", "das trevas à luz"], None, "OS UPANISHADS"),
     "es": (["Guíame", "de la oscuridad a la luz"], None, "LOS UPANISHADS")},
    {"key": "namaste", "style": "wreath", "script": "नमस्ते",
     "en": (["Namaste"], "I bow to you", None), "pt": (["Namastê"], "eu me curvo a você", None), "es": (["Namasté"], "me inclino ante ti", None)},
    {"key": "happy-diwali", "style": "glass", "script": "शुभ दीपावली", "motif_glass": "diya",
     "en": (["Happy Diwali"], None, "THE FESTIVAL OF LIGHTS"), "pt": (["Feliz Diwali"], None, "A FESTA DAS LUZES"), "es": (["Feliz Diwali"], None, "LA FIESTA DE LAS LUCES")},
    {"key": "the-world-is-one-family", "style": "sunburst", "script": "वसुधैव कुटुम्बकम्",
     "en": (["The world", "is one family"], None, None), "pt": (["O mundo", "é uma só família"], None, None), "es": (["El mundo", "es una sola familia"], None, None)},
    {"key": "do-your-duty", "style": "tile", "script": "कर्मण्येवाधिकारस्ते",
     "en": (["Do your duty"], "without attachment to the fruits", "BHAGAVAD GITA 2:47"), "pt": (["Cumpra o seu dever"], "sem apego aos frutos", "BHAGAVAD GITA 2:47"),
     "es": (["Cumple tu deber"], "sin apego a los frutos", "BHAGAVAD GITA 2:47")},
    {"key": "the-soul-is-never-born", "style": "night", "script": "न जायते म्रियते वा",
     "en": (["The soul is", "never born"], "and it never dies", "BHAGAVAD GITA 2:20"), "pt": (["A alma", "nunca nasce"], "e nunca morre", "BHAGAVAD GITA 2:20"),
     "es": (["El alma", "nunca nace"], "y nunca muere", "BHAGAVAD GITA 2:20")},
    {"key": "truth-alone-triumphs", "style": "script", "script": "सत्यमेव जयते",
     "en": (["Truth alone", "triumphs"], None, "MUNDAKA UPANISHAD"), "pt": (["Só a verdade", "triunfa"], None, "MUNDAKA UPANISHAD"),
     "es": (["Solo la verdad", "triunfa"], None, "MUNDAKA UPANISHAD")},
    {"key": "shubh-labh", "style": "house", "script": "शुभ लाभ",
     "en": (["Shubh Labh"], "goodness and prosperity", None), "pt": (["Shubh Labh"], "bondade e prosperidade", None), "es": (["Shubh Labh"], "bondad y prosperidad", None)},
    {"key": "the-guest-is-god", "style": "corners", "script": "अतिथि देवो भव",
     "en": (["The guest", "is God"], None, "TAITTIRIYA UPANISHAD"), "pt": (["O hóspede", "é Deus"], None, "TAITTIRIYA UPANISHAD"),
     "es": (["El huésped", "es Dios"], None, "TAITTIRIYA UPANISHAD")},
    {"key": "happy-holi", "style": "rainbow",
     "en": (["Happy", "Holi"], "the festival of colors", None), "pt": (["Feliz", "Holi"], "a festa das cores", None), "es": (["Feliz", "Holi"], "la fiesta de los colores", None)},
    {"key": "may-all-be-happy", "style": "heart", "script": "लोकाः समस्ताः सुखिनो भवन्तु",
     "en": (["May all beings", "be happy"], None, None), "pt": (["Que todos os seres", "sejam felizes"], None, None), "es": (["Que todos los seres", "sean felices"], None, None)},
    {"key": "lift-yourself-up", "style": "land", "script": "उद्धरेदात्मनात्मानं", "land": "mountains",
     "en": (["Lift yourself up"], "by your own self", "BHAGAVAD GITA 6:5"), "pt": (["Eleve-se"], "por si mesmo", "BHAGAVAD GITA 6:5"),
     "es": (["Elévate"], "por ti mismo", "BHAGAVAD GITA 6:5")},
    {"key": "jai-shri-krishna", "style": "illum", "script": "जय श्री कृष्ण",
     "en": (["Jai Shri Krishna"], "glory to Lord Krishna", None), "pt": (["Jai Shri Krishna"], "glória ao Senhor Krishna", None), "es": (["Jai Shri Krishna"], "gloria al Señor Krishna", None)},
]

P["buddhist"] = [
    {"key": "may-all-beings-be-happy", "style": "plaque",
     "en": (["May all beings", "be happy"], "sabbe sattā sukhī hontu", None), "pt": (["Que todos os seres", "sejam felizes"], "sabbe sattā sukhī hontu", None),
     "es": (["Que todos los seres", "sean felices"], "sabbe sattā sukhī hontu", None)},
    {"key": "hatred-ceases-by-love", "style": "sumi",
     "en": (["Hatred ceases", "by love"], "this is an old rule", "THE DHAMMAPADA"), "pt": (["O ódio cessa", "pelo amor"], "esta é uma lei antiga", "O DHAMMAPADA"),
     "es": (["El odio cesa", "con el amor"], "esta es una ley antigua", "EL DHAMMAPADA")},
    {"key": "all-that-we-are", "style": "land", "land": "dawn",
     "en": (["All that we are"], "is the result of what we have thought", "THE DHAMMAPADA"), "pt": (["Tudo o que somos"], "é fruto do que pensamos", "O DHAMMAPADA"),
     "es": (["Todo lo que somos"], "es fruto de lo que pensamos", "EL DHAMMAPADA")},
    {"key": "overcome-anger-with-love", "style": "heart",
     "en": (["Overcome anger", "with love"], None, "THE DHAMMAPADA"), "pt": (["Vença a raiva", "com amor"], None, "O DHAMMAPADA"), "es": (["Vence la ira", "con amor"], None, "EL DHAMMAPADA")},
    {"key": "om-mani-padme-hum", "style": "glass", "script": "ॐ मणि पद्मे हूँ", "motif_glass": "lotus",
     "en": (["Om Mani", "Padme Hum"], "the jewel in the lotus", None), "pt": (["Om Mani", "Padme Hum"], "a joia no lótus", None), "es": (["Om Mani", "Padme Hum"], "la joya en el loto", None)},
    {"key": "be-a-lamp-unto-yourself", "style": "line", "motif": "candle",
     "en": (["Be a lamp", "unto yourself"], None, "THE BUDDHA"), "pt": (["Seja uma luz", "para si mesmo"], None, "O BUDA"), "es": (["Sé una luz", "para ti mismo"], None, "EL BUDA")},
    {"key": "avoid-evil-do-good", "style": "corners",
     "en": (["Avoid evil,", "do good"], "and purify the mind", "THE DHAMMAPADA"), "pt": (["Evite o mal,", "faça o bem"], "e purifique a mente", "O DHAMMAPADA"),
     "es": (["Evita el mal,", "haz el bien"], "y purifica la mente", "EL DHAMMAPADA")},
    {"key": "namo-buddhaya", "style": "tile",
     "en": (["Namo", "Buddhaya"], "homage to the Buddha", None), "pt": (["Namo", "Buddhaya"], "homenagem ao Buda", None), "es": (["Namo", "Buddhaya"], "homenaje al Buda", None)},
    {"key": "may-you-be-well", "style": "cute",
     "en": (["May you", "be well"], "may you be happy", None), "pt": (["Que você", "esteja bem"], "que você seja feliz", None), "es": (["Que estés", "bien"], "que seas feliz", None)},
    {"key": "contentment", "style": "sunburst",
     "en": (["Contentment"], "is the greatest wealth", "THE DHAMMAPADA"), "pt": (["O contentamento"], "é a maior riqueza", "O DHAMMAPADA"),
     "es": (["El contento"], "es la mayor riqueza", "EL DHAMMAPADA")},
    {"key": "one-word-of-peace", "style": "rainbow",
     "en": (["One word", "of peace"], "is worth more than a thousand empty words", "THE DHAMMAPADA"), "pt": (["Uma palavra", "de paz"], "vale mais que mil palavras vazias", "O DHAMMAPADA"),
     "es": (["Una palabra", "de paz"], "vale más que mil palabras vacías", "EL DHAMMAPADA")},
    {"key": "treasure-this-moment", "style": "scroll", "script": "一期一会", "sfont": "cjk",
     "en": (["Treasure", "this moment"], "one time, one meeting", None), "pt": (["Valorize", "este momento"], "uma vez, um encontro", None),
     "es": (["Valora", "este momento"], "una vez, un encuentro", None)},
    {"key": "like-the-lotus", "style": "pond", "pond_ink": "#7A2E4A",
     "en": (["Like the lotus"], "we rise from the mud and bloom", None), "pt": (["Como a flor de lótus"], "nascemos da lama e florescemos", None),
     "es": (["Como la flor de loto"], "nacemos del lodo y florecemos", None)},
    {"key": "happy-vesak", "style": "wreath",
     "en": (["Happy Vesak"], "the day of the Buddha", None), "pt": (["Feliz Vesak"], "o dia do Buda", None), "es": (["Feliz Vesak"], "el día de Buda", None)},
    {"key": "awaken", "style": "leaf",
     "en": (["Awaken"], "Buddha means the one who is awake", None), "pt": (["Desperte"], "Buda quer dizer o desperto", None), "es": (["Despierta"], "Buda significa el despierto", None)},
]


def col_of(faith):
    return "faith-" + faith


def all_slugs(faith):
    return [p["key"] + SUFFIX[L] for p in P[faith] for L in LANG_LIST]


def make(faith, p, L):
    v, over = _text(faith, p["key"], L, {k: p[k] for k in ("en", "pt", "es")})
    p = dict(p, **over)
    p[L] = v
    th = dict(THEMES[faith])
    th.update(p.get("th", {}))
    if p.get("motif_glass"):
        th["motif"] = p["motif_glass"]
    for k in ("sfont", "pond_ink", "night_motif", "plant"):
        if p.get(k):
            th[k] = p[k]
    slug = p["key"] + SUFFIX[L]
    uid = "fw-" + faith[:2] + "".join(w[0] for w in p["key"].split("-"))[:4] + L
    body = S.STYLES[p["style"]](Doc2(uid), p, th, L, slug, col_of(faith))
    if body is not None:
        save(col_of(faith), slug, body)
    return slug


def build(faiths=None, only=None):
    for f in (faiths or list(P)):
        for p in P[f]:
            for L in LANG_LIST:
                slug = p["key"] + SUFFIX[L]
                if only and slug not in only:
                    continue
                make(f, p, L)
        print("made", f)



P["spiritist"] = [
    {"key": "without-charity", "style": "plaque",
     "en": (["Without charity"], "there is no salvation", "ALLAN KARDEC"), "pt": (["Fora da caridade"], "não há salvação", "ALLAN KARDEC"),
     "es": (["Fuera de la caridad"], "no hay salvación", "ALLAN KARDEC")},
    {"key": "be-born-die-be-reborn", "style": "land", "land": "dawn",
     "en": (["Be born, die,", "be reborn"], "and progress without ceasing, such is the law", "ALLAN KARDEC"),
     "pt": (["Nascer, morrer,", "renascer ainda"], "e progredir sem cessar, tal é a lei", "ALLAN KARDEC"),
     "es": (["Nacer, morir,", "renacer aún"], "y progresar sin cesar, tal es la ley", "ALLAN KARDEC")},
    {"key": "love-one-another-and-learn", "style": "heart",
     "en": (["Love one another"], "and instruct yourselves", "THE SPIRIT OF TRUTH"), "pt": (["Amai-vos"], "e instruí-vos", "O ESPÍRITO DE VERDADE"),
     "es": (["Amaos"], "e instruíos", "EL ESPÍRITU DE VERDAD")},
    {"key": "unshakable-faith", "style": "line",
     "en": (["Unshakable faith"], "is the one that can face reason, face to face", "ALLAN KARDEC"),
     "pt": (["Fé inabalável"], "é a que pode encarar a razão face a face", "ALLAN KARDEC"),
     "es": (["Fe inquebrantable"], "es la que puede mirar de frente a la razón", "ALLAN KARDEC")},
    {"key": "moral-transformation", "style": "corners",
     "en": (["A true spiritist"], "is known by their moral transformation", "ALLAN KARDEC"),
     "pt": (["O verdadeiro espírita"], "se reconhece pela sua transformação moral", "ALLAN KARDEC"),
     "es": (["El verdadero espírita"], "se reconoce por su transformación moral", "ALLAN KARDEC")},
    {"key": "god-is-supreme-intelligence", "style": "night",
     "en": (["God is", "the supreme intelligence"], "the first cause of all things", "THE SPIRITS' BOOK"),
     "pt": (["Deus é a", "inteligência suprema"], "causa primária de todas as coisas", "O LIVRO DOS ESPÍRITOS"),
     "es": (["Dios es la", "inteligencia suprema"], "causa primera de todas las cosas", "EL LIBRO DE LOS ESPÍRITUS")},
    {"key": "work-solidarity-tolerance", "style": "symbols", "icons": ["sun", "heart", "dove"],
     "en": (["work", "solidarity", "tolerance"], None, "ALLAN KARDEC"), "pt": (["trabalho", "solidariedade", "tolerância"], None, "ALLAN KARDEC"),
     "es": (["trabajo", "solidaridad", "tolerancia"], None, "ALLAN KARDEC")},
    {"key": "peace-and-light", "style": "cute",
     "en": (["Peace", "and light"], None, None), "pt": (["Paz", "e luz"], None, None), "es": (["Paz", "y luz"], None, None)},
    {"key": "do-good", "style": "sunburst",
     "en": (["Do good"], "without looking at whom", None), "pt": (["Faça o bem"], "sem olhar a quem", None), "es": (["Haz el bien"], "sin mirar a quién", None)},
    {"key": "no-effect-without-cause", "style": "illum",
     "en": (["There is no effect", "without a cause"], None, "ALLAN KARDEC"), "pt": (["Não há efeito", "sem causa"], None, "ALLAN KARDEC"),
     "es": (["No hay efecto", "sin causa"], None, "ALLAN KARDEC")},
    {"key": "gratitude", "style": "wreath",
     "en": (["Gratitude"], "peace, love and light", None), "pt": (["Gratidão"], "paz, amor e luz", None), "es": (["Gratitud"], "paz, amor y luz", None)},
    {"key": "life-goes-on", "style": "glass",
     "en": (["Life goes on"], None, None), "pt": (["A vida continua"], None, None), "es": (["La vida continúa"], None, None)},
    {"key": "home-of-peace-and-light", "style": "house",
     "en": (["May this home"], "be filled with peace and light", None), "pt": (["Que este lar"], "seja de paz e luz", None), "es": (["Que este hogar"], "sea de paz y luz", None)},
    {"key": "forgive", "style": "leaf",
     "en": (["Forgive"], "so that God may forgive you", "ALLAN KARDEC"), "pt": (["Perdoai"], "para que Deus vos perdoe", "ALLAN KARDEC"),
     "es": (["Perdonad"], "para que Dios os perdone", "ALLAN KARDEC")},
    {"key": "god-our-father", "style": "rainbow",
     "en": (["God,", "our Father"], "who are all power and goodness", "PRAYER OF CÁRITAS"), "pt": (["Deus,", "nosso Pai"], "que sois todo poder e bondade", "PRECE DE CÁRITAS"),
     "es": (["Dios,", "Padre nuestro"], "que sois todo poder y bondad", "PLEGARIA DE CÁRITAS")},
]

P["sikh"] = [
    {"key": "ik-onkar", "style": "script", "script": "ੴ", "big": "ੴ", "big_size": 200,
     "en": (["Ik Onkar"], "there is one Creator", None), "pt": (["Ik Onkar"], "há um só Criador", None), "es": (["Ik Onkar"], "hay un solo Creador", None)},
    {"key": "waheguru", "style": "plaque", "script": "ਵਾਹਿਗੁਰੂ",
     "en": (["Waheguru"], "the Wondrous Lord", None), "pt": (["Waheguru"], "o Senhor maravilhoso", None), "es": (["Waheguru"], "el Señor maravilloso", None)},
    {"key": "sat-sri-akal", "style": "glass", "script": "ਸਤਿ ਸ੍ਰੀ ਅਕਾਲ",
     "en": (["Sat Sri Akal"], "God is the eternal truth", None), "pt": (["Sat Sri Akal"], "Deus é a verdade eterna", None), "es": (["Sat Sri Akal"], "Dios es la verdad eterna", None)},
    {"key": "chardi-kala", "style": "sunburst", "script": "ਚੜ੍ਹਦੀ ਕਲਾ",
     "en": (["Chardi Kala"], "always in high spirits", None), "pt": (["Chardi Kala"], "sempre de ânimo elevado", None), "es": (["Chardi Kala"], "siempre con el ánimo en alto", None)},
    {"key": "sarbat-da-bhala", "style": "heart", "script": "ਸਰਬੱਤ ਦਾ ਭਲਾ",
     "en": (["Sarbat da Bhala"], "wellbeing for all", None), "pt": (["Sarbat da Bhala"], "o bem de todos", None), "es": (["Sarbat da Bhala"], "el bien de todos", None)},
    {"key": "three-pillars", "style": "symbols", "icons": ["glyph:gurmukhi:ੴ", "sun", "heart"],
     "en": (["remember God", "work honestly", "share with all"], None, "GURU NANAK"), "pt": (["lembre de Deus", "trabalhe honesto", "partilhe com todos"], None, "GURU NANAK"),
     "es": (["recuerda a Dios", "trabaja honesto", "comparte con todos"], None, "GURU NANAK")},
    {"key": "khalsa-fateh", "style": "illum", "script": "ਵਾਹਿਗੁਰੂ ਜੀ ਕੀ ਫ਼ਤਿਹ",
     "en": (["Waheguru Ji", "Ki Fateh"], "victory belongs to God", None), "pt": (["Waheguru Ji", "Ki Fateh"], "a vitória pertence a Deus", None),
     "es": (["Waheguru Ji", "Ki Fateh"], "la victoria pertenece a Dios", None)},
    {"key": "all-humanity-as-one", "style": "land", "land": "hills", "script": "ਮਾਨਸ ਕੀ ਜਾਤ ਸਬੈ ਏਕੈ",
     "en": (["Recognize all humanity", "as one"], None, "GURU GOBIND SINGH"), "pt": (["Reconheça toda", "a humanidade como uma"], None, "GURU GOBIND SINGH"),
     "es": (["Reconoce a toda", "la humanidad como una"], None, "GURU GOBIND SINGH")},
    {"key": "welcome-to-our-table", "style": "house",
     "en": (["Welcome"], "all are equal at this table", None), "pt": (["Bem-vindo"], "nesta mesa todos são iguais", None), "es": (["Bienvenido"], "en esta mesa todos son iguales", None)},
    {"key": "truthful-living", "style": "corners",
     "en": (["Truth is high"], "higher still is truthful living", "GURU NANAK"), "pt": (["A verdade é elevada"], "mais ainda é viver na verdade", "GURU NANAK"),
     "es": (["La verdad es elevada"], "más aún es vivir en la verdad", "GURU NANAK")},
    {"key": "happy-vaisakhi", "style": "harvest", "script": "ਵਿਸਾਖੀ",
     "en": (["Happy", "Vaisakhi"], "the harvest festival", None), "pt": (["Feliz", "Vaisakhi"], "a festa da colheita", None), "es": (["Feliz", "Vaisakhi"], "la fiesta de la cosecha", None)},
    {"key": "happy-gurpurab", "style": "night", "script": "ਗੁਰਪੁਰਬ", "night_motif": "diya",
     "en": (["Happy", "Gurpurab"], None, None), "pt": (["Feliz", "Gurpurab"], None, None), "es": (["Feliz", "Gurpurab"], None, None)},
    {"key": "seva", "style": "cute", "script": "ਸੇਵਾ",
     "en": (["Seva"], "selfless service", None), "pt": (["Seva"], "servir sem esperar nada", None), "es": (["Seva"], "servicio desinteresado", None)},
    {"key": "fear-no-one", "style": "rainbow",
     "en": (["Fear no one", "frighten no one"], None, "GURU TEGH BAHADUR"), "pt": (["Não tema ninguém", "nem assuste ninguém"], None, "GURU TEGH BAHADUR"),
     "es": (["No temas a nadie", "ni asustes a nadie"], None, "GURU TEGH BAHADUR")},
    {"key": "nanak-naam-chardi-kala", "style": "line", "script": "ਨਾਨਕ ਨਾਮ ਚੜ੍ਹਦੀ ਕਲਾ",
     "en": (["In God's name", "spirits rise"], "may all be blessed", None), "pt": (["No nome de Deus", "o ânimo se eleva"], "que todos sejam abençoados", None),
     "es": (["En el nombre de Dios", "el ánimo se eleva"], "que todos sean bendecidos", None)},
]

ORIXA = {
    "iemanja": {"ink": "#1E3E66", "acc": "#5A8AC0", "glass": ["sky", "blue", "white"], "glass_motif": "#3E78A8", "motif": "waves", "deep": "#1E3E66", "deep2": "#1E3E66",
                "flowers": [("#FFFFFF", "#EEF4FA", "#9AB4D0"), ("#DCEAF6", "#8AB8E0", "#3E6EA8"), ("#FFFFFF", "#F2EEE6", "#B8AE9A")]},
    "oxum": {"ink": "#7A5410", "acc": "#D9A41E", "glass": ["gold", "gold", "sky"], "glass_motif": "#D9A41E", "motif": "mirror", "deep": "#6A4A0E", "deep2": "#6A4A0E",
             "flowers": [("#FFF0C0", "#F2CC4A", "#B88A1A"), ("#FFF8E0", "#F6DC8A", "#C8A040"), ("#FCE2C8", "#F0B878", "#B8783A")],
             "heart": ("#FFFAEC", "#F8E09A", "#F0C850", "#6A4A0E")},
    "ogum": {"ink": "#1E3A5A", "acc": "#2E7A5A", "glass": ["blue", "green", "sky"], "glass_motif": "#1E3A5A", "motif": "sword", "deep": "#1C2E4A", "deep2": "#1C2E4A"},
    "xango": {"ink": "#5A1E14", "acc": "#B0402A", "glass": ["ruby", "gold", "white"], "glass_motif": "#8A2A1A", "motif": "oxe", "deep": "#4A1A12", "deep2": "#5A1E14",
              "plaque": ("#FBF0E4", "#F0DCC6", "#D8B898", "#5A1E14", "#B0402A", "#D89A7A")},
    "oxossi": {"ink": "#1E4A2E", "acc": "#3E8A4A", "glass": ["green", "sky", "gold"], "glass_motif": "#1E4A2E", "motif": "bow", "deep": "#183A26", "deep2": "#183A26", "plant": "leaves"},
    "iansa": {"ink": "#6A1A1E", "acc": "#C8403A", "motif": "bolt", "deep": "#4A1418", "deep2": "#4A1418", "night_motif": "bolt"},
    "oxala": {"ink": "#3A3A3A", "acc": "#B8A06A", "glass": ["white", "sky", "white"], "glass_motif": "#B8A06A", "motif": "dove", "deep": "#3A3A44", "deep2": "#3A3A44"},
    "nana": {"ink": "#3E2A5A", "acc": "#7A5AA8", "motif": "spiral", "tile_cols": ("#7A5AA8", "#E2D2F2", "#2E2048"), "deep": "#2E2048", "deep2": "#2E2048"},
    "obaluae": {"ink": "#4A3418", "acc": "#A8863E", "motif": "sun", "deep": "#3A2A14", "deep2": "#3A2A14", "plaque": ("#FAF2E2", "#EEDFC2", "#D6BE92", "#4A3418", "#A8863E", "#C8A86A")},
    "ibeji": {"ink": "#5A2A4A", "acc": "#E0607A", "motif": "twins", "cute": ("#FCE6EE", "#FFFAFC", "#5A2A4A", "#E0607A"),
              "cute_dots": ["#E07A6A", "#F2A65A", "#F2CF6A", "#9AC08A", "#7AAAD0", "#A88AC8"]},
    "oxumare": {"ink": "#2E3A2A", "acc": "#3E8A6A", "rainbow": ["#C8403A", "#F2A21E", "#F6D23A", "#5AAE6A", "#3E8AD0", "#8A5AB8"]},
    "exu": {"ink": "#1E1E1E", "acc": "#B0262A", "motif": "crossroads", "sun": ("#FBF0E6", "#E8806A", "#D0503A", "#A8262A", "#1E1E1E", "#B0262A")},
    "ossain": {"ink": "#1E4A2E", "acc": "#3E8A4A", "leaf": ("#B8DCA0", "#5E9A4E", "#2E5A2E"), "paper": "#F4F6EC"},
}

P["umbanda-candomble"] = [
    {"key": "axe", "style": "plaque", "th": {},
     "en": (["Axé"], "strength, energy and blessing", None), "pt": (["Axé"], "força, energia e bênção", None), "es": (["Axé"], "fuerza, energía y bendición", None)},
    {"key": "sarava", "style": "wreath",
     "en": (["Saravá"], "may the good forces be with you", None), "pt": (["Saravá"], "salve as boas forças", None), "es": (["Saravá"], "salve a las buenas fuerzas", None)},
    {"key": "odoya-iemanja", "style": "land", "land": "sea", "land_motif": "waves", "th": ORIXA["iemanja"],
     "en": (["Odoyá!"], "Iemanjá, mother of the waters", None), "pt": (["Odoyá!"], "Iemanjá, mãe das águas", None), "es": (["¡Odoyá!"], "Yemayá, madre de las aguas", None)},
    {"key": "ora-ye-ye-o-oxum", "style": "wreath", "th": ORIXA["oxum"],
     "en": (["Ora yê yê ô!"], "Oxum, lady of love and sweet waters", None), "pt": (["Ora yê yê ô!"], "Oxum, senhora do amor e das águas doces", None),
     "es": (["¡Ora yeyé o!"], "Oshún, señora del amor y de las aguas dulces", None)},
    {"key": "ogunhe-ogum", "style": "glass", "th": ORIXA["ogum"],
     "en": (["Ogunhê!"], "Ogum, lord of paths and battles", None), "pt": (["Ogunhê!"], "Ogum, senhor dos caminhos", None), "es": (["¡Ogunhé!"], "Ogún, señor de los caminos", None)},
    {"key": "kao-kabecile-xango", "style": "plaque", "th": ORIXA["xango"],
     "en": (["Kaô", "Kabecilê!"], "Xangô, lord of justice", None), "pt": (["Kaô", "Kabecilê!"], "Xangô, senhor da justiça", None), "es": (["Kaó", "Kabiesile!"], "Changó, señor de la justicia", None)},
    {"key": "oke-aro-oxossi", "style": "corners", "plant": "leaves", "th": ORIXA["oxossi"],
     "en": (["Okê Arô!"], "Oxóssi, lord of the forests", None), "pt": (["Okê Arô!"], "Oxóssi, senhor das matas", None), "es": (["¡Oke Aro!"], "Ochosi, señor de los bosques", None)},
    {"key": "eparrei-iansa", "style": "night", "night_motif": "bolt", "th": ORIXA["iansa"],
     "en": (["Eparrei Oyá!"], "Iansã, lady of winds and storms", None), "pt": (["Eparrei Oyá!"], "Iansã, senhora dos ventos e tempestades", None),
     "es": (["¡Eparrei Oyá!"], "Oyá, señora de los vientos y tormentas", None)},
    {"key": "epa-baba-oxala", "style": "line", "motif": "dove", "th": ORIXA["oxala"],
     "en": (["Epa Babá!"], "Oxalá, father of creation and peace", None), "pt": (["Epa Babá!"], "Oxalá, pai da criação e da paz", None),
     "es": (["¡Epa Babá!"], "Obatalá, padre de la creación y la paz", None)},
    {"key": "saluba-nana", "style": "tile", "th": ORIXA["nana"],
     "en": (["Saluba Nanã!"], "lady of ancestral wisdom", None), "pt": (["Saluba Nanã!"], "senhora da sabedoria ancestral", None), "es": (["¡Saluba Naná!"], "señora de la sabiduría ancestral", None)},
    {"key": "atoto-obaluae", "style": "illum", "th": ORIXA["obaluae"],
     "en": (["Atotô!"], "Obaluaê, lord of healing", None), "pt": (["Atotô!"], "Obaluaê, senhor da cura", None), "es": (["¡Atotó!"], "Babalú Ayé, señor de la sanación", None)},
    {"key": "ibeji", "style": "cute", "th": ORIXA["ibeji"],
     "en": (["Ibeji"], "the joy of the children", None), "pt": (["Ibeji"], "a alegria das crianças", None), "es": (["Ibeyi"], "la alegría de los niños", None)},
    {"key": "arroboboi-oxumare", "style": "rainbow", "th": ORIXA["oxumare"],
     "en": (["Arroboboi!", "Oxumarê"], "lord of the rainbow", None), "pt": (["Arroboboi!", "Oxumarê"], "senhor do arco-íris", None), "es": (["¡Arroboboi!", "Oshumaré"], "señor del arcoíris", None)},
    {"key": "laroye-exu", "style": "sunburst", "th": ORIXA["exu"],
     "en": (["Laroyê!"], "Exu, guardian of the crossroads", None), "pt": (["Laroyê!"], "Exu, guardião dos caminhos", None), "es": (["¡Laroyé!"], "Eleguá, guardián de los caminos", None)},
    {"key": "ewe-o-ossain", "style": "leaf", "th": ORIXA["ossain"],
     "en": (["Ewê ô!"], "Ossain, lord of the sacred leaves", None), "pt": (["Ewê ô!"], "Ossain, senhor das folhas sagradas", None), "es": (["¡Ewe o!"], "Osain, señor de las hojas sagradas", None)},
]

P["bahai"] = [
    {"key": "one-country", "style": "land", "land": "hills", "land_motif": "globe",
     "en": (["The earth is", "but one country"], "and mankind its citizens", "BAHÁ'U'LLÁH"), "pt": (["A Terra é", "um só país"], "e a humanidade, seus cidadãos", "BAHÁ'U'LLÁH"),
     "es": (["La Tierra es", "un solo país"], "y la humanidad, sus ciudadanos", "BAHÁ'U'LLÁH")},
    {"key": "light-of-unity", "style": "line", "motif": "sun",
     "en": (["So powerful is", "the light of unity"], "it can illuminate the whole earth", "BAHÁ'U'LLÁH"),
     "pt": (["Tão poderosa é", "a luz da unidade"], "que pode iluminar a Terra inteira", "BAHÁ'U'LLÁH"),
     "es": (["Tan poderosa es", "la luz de la unidad"], "que puede iluminar toda la Tierra", "BAHÁ'U'LLÁH")},
    {"key": "fruits-of-one-tree", "style": "corners", "plant": "leaves",
     "en": (["Ye are the fruits", "of one tree"], "and the leaves of one branch", "BAHÁ'U'LLÁH"), "pt": (["Sois os frutos", "de uma só árvore"], "e as folhas de um só ramo", "BAHÁ'U'LLÁH"),
     "es": (["Sois los frutos", "de un solo árbol"], "y las hojas de una sola rama", "BAHÁ'U'LLÁH")},
    {"key": "world-embracing", "style": "sunburst",
     "en": (["Let your vision", "be world-embracing"], None, "BAHÁ'U'LLÁH"), "pt": (["Que a vossa visão", "abrace o mundo"], None, "BAHÁ'U'LLÁH"),
     "es": (["Que vuestra visión", "abarque el mundo"], None, "BAHÁ'U'LLÁH")},
    {"key": "generous-and-thankful", "style": "harvest",
     "en": (["Be generous", "in prosperity"], "and thankful in adversity", "BAHÁ'U'LLÁH"), "pt": (["Sê generoso", "na prosperidade"], "e grato na adversidade", "BAHÁ'U'LLÁH"),
     "es": (["Sé generoso", "en la prosperidad"], "y agradecido en la adversidad", "BAHÁ'U'LLÁH")},
    {"key": "justice", "style": "plaque",
     "en": (["Justice"], "the best beloved of all things", "BAHÁ'U'LLÁH"), "pt": (["A justiça"], "a mais amada de todas as coisas", "BAHÁ'U'LLÁH"),
     "es": (["La justicia"], "la más amada de todas las cosas", "BAHÁ'U'LLÁH")},
    {"key": "ya-baha-ul-abha", "style": "script", "script": "يا بهاء الأبهى", "big": "يا بهاء الأبهى",
     "en": (["Yá Bahá'u'l-Abhá"], "O Glory of the Most Glorious", None), "pt": (["Yá Bahá'u'l-Abhá"], "ó Glória do Mais Glorioso", None),
     "es": (["Yá Bahá'u'l-Abhá"], "oh Gloria de lo Más Glorioso", None)},
    {"key": "friendliness-and-fellowship", "style": "heart",
     "en": (["Consort with", "all religions"], "in friendliness and fellowship", "BAHÁ'U'LLÁH"), "pt": (["Convivei com", "todas as religiões"], "com amizade e fraternidade", "BAHÁ'U'LLÁH"),
     "es": (["Convivid con", "todas las religiones"], "con amistad y fraternidad", "BAHÁ'U'LLÁH")},
    {"key": "mine-of-gems", "style": "glass",
     "en": (["Regard man", "as a mine rich in gems"], None, "BAHÁ'U'LLÁH"), "pt": (["Vede o homem", "como uma mina de joias"], None, "BAHÁ'U'LLÁH"),
     "es": (["Mirad al hombre", "como una mina de joyas"], None, "BAHÁ'U'LLÁH")},
    {"key": "unity-in-diversity", "style": "rainbow",
     "en": (["Unity", "in diversity"], None, None), "pt": (["Unidade", "na diversidade"], None, None), "es": (["Unidad", "en la diversidad"], None, None)},
    {"key": "allah-u-abha", "style": "cute", "script": "الله أبهى",
     "en": (["Alláh-u-Abhá"], "God is Most Glorious", None), "pt": (["Alláh-u-Abhá"], "Deus é o Mais Glorioso", None), "es": (["Alláh-u-Abhá"], "Dios es el Más Glorioso", None)},
    {"key": "happy-ridvan", "style": "wreath",
     "en": (["Happy Riḍván"], "the festival of paradise", None), "pt": (["Feliz Riḍván"], "a festa do paraíso", None), "es": (["Feliz Riḍván"], "la fiesta del paraíso", None)},
    {"key": "happy-naw-ruz", "style": "corners", "plant": "blossom",
     "en": (["Happy", "Naw-Rúz"], "a new day, a new year", None), "pt": (["Feliz", "Naw-Rúz"], "um novo dia, um novo ano", None), "es": (["Feliz", "Naw-Rúz"], "un nuevo día, un nuevo año", None)},
    {"key": "blessed-is-the-house", "style": "house",
     "en": (["Blessed", "is this house"], "where God is remembered", "BAHÁ'U'LLÁH"), "pt": (["Bendita", "é esta casa"], "onde Deus é lembrado", "BAHÁ'U'LLÁH"),
     "es": (["Bendita", "es esta casa"], "donde Dios es recordado", "BAHÁ'U'LLÁH")},
    {"key": "a-pure-heart", "style": "illum",
     "en": (["Possess a pure,", "kindly and", "radiant heart"], None, "THE HIDDEN WORDS"), "pt": (["Tem um coração", "puro, bondoso", "e radiante"], None, "PALAVRAS OCULTAS"),
     "es": (["Ten un corazón", "puro, bondadoso", "y radiante"], None, "PALABRAS OCULTAS")},
]

P["taoist"] = [
    {"key": "the-way", "style": "script", "script": "道", "big": "道", "big_size": 220,
     "en": (["The Tao"], "the Way", "TAO TE CHING"), "pt": (["O Tao"], "o Caminho", "TAO TE CHING"), "es": (["El Tao"], "el Camino", "TAO TE CHING")},
    {"key": "a-journey-of-a-thousand-miles", "style": "land", "land": "mountains", "script": "千里之行始於足下",
     "en": (["A journey of a thousand miles"], "begins with a single step", "LAO TZU"), "pt": (["Uma jornada de mil léguas"], "começa com um único passo", "LAO TSÉ"),
     "es": (["Un viaje de mil millas"], "comienza con un solo paso", "LAO TSE")},
    {"key": "softest-water", "style": "land", "land": "sea", "script": "天下莫柔弱於水",
     "en": (["Nothing is softer", "than water"], "yet nothing is stronger", "LAO TZU"), "pt": (["Nada é mais suave", "que a água"], "e nada é mais forte", "LAO TSÉ"),
     "es": (["Nada es más suave", "que el agua"], "y nada es más fuerte", "LAO TSE")},
    {"key": "know-yourself", "style": "plaque", "script": "自知者明",
     "en": (["Knowing yourself"], "is enlightenment", "LAO TZU"), "pt": (["Conhecer a si mesmo"], "é iluminação", "LAO TSÉ"), "es": (["Conocerse a sí mismo"], "es iluminación", "LAO TSE")},
    {"key": "like-water", "style": "sumi", "script": "上善若水",
     "en": (["The highest good", "is like water"], None, "LAO TZU"), "pt": (["O bem supremo", "é como a água"], None, "LAO TSÉ"), "es": (["El bien supremo", "es como el agua"], None, "LAO TSE")},
    {"key": "balance", "style": "glass",
     "en": (["Yin and Yang"], "balance in all things", None), "pt": (["Yin e Yang"], "equilíbrio em todas as coisas", None), "es": (["Yin y Yang"], "equilibrio en todas las cosas", None)},
    {"key": "content-is-rich", "style": "corners", "script": "知足者富",
     "en": (["Who knows", "he has enough"], "is rich", "LAO TZU"), "pt": (["Quem sabe", "que tem o bastante"], "é rico", "LAO TSÉ"),
     "es": (["Quien sabe", "que tiene suficiente"], "es rico", "LAO TSE")},
    {"key": "wu-wei", "style": "leaf", "script": "無為",
     "en": (["Wu wei"], "act without forcing", None), "pt": (["Wu wei"], "agir sem forçar", None), "es": (["Wu wei"], "actuar sin forzar", None)},
    {"key": "return-to-stillness", "style": "night", "script": "守靜",
     "en": (["Return", "to stillness"], None, "LAO TZU"), "pt": (["Volte", "à quietude"], None, "LAO TSÉ"), "es": (["Vuelve", "a la quietud"], None, "LAO TSE")},
    {"key": "know-when-to-stop", "style": "tile", "script": "知止不殆",
     "en": (["Know when", "to stop"], "and you will meet no danger", "LAO TZU"), "pt": (["Saiba quando", "parar"], "e não correrá perigo", "LAO TSÉ"),
     "es": (["Sabe cuándo", "detenerte"], "y no correrás peligro", "LAO TSE")},
    {"key": "three-treasures", "style": "symbols", "icons": ["heart", "leaf", "yinyang"],
     "en": (["compassion", "simplicity", "humility"], "the three treasures", "LAO TZU"), "pt": (["compaixão", "simplicidade", "humildade"], "os três tesouros", "LAO TSÉ"),
     "es": (["compasión", "sencillez", "humildad"], "los tres tesoros", "LAO TSE")},
    {"key": "harmony", "style": "cute", "script": "和", "script_size": 120,
     "en": (["Harmony"], None, None), "pt": (["Harmonia"], None, None), "es": (["Armonía"], None, None)},
    {"key": "small-deeds", "style": "sunburst",
     "en": (["Great things", "are done"], "through small deeds", "LAO TZU"), "pt": (["Grandes coisas", "se fazem"], "com pequenos gestos", "LAO TSÉ"),
     "es": (["Las grandes cosas", "se hacen"], "con pequeños gestos", "LAO TSE")},
    {"key": "the-tao-that-can-be-told", "style": "scroll", "script": "道可道非常道",
     "en": (["The Tao that can be told"], "is not the eternal Tao", "TAO TE CHING"), "pt": (["O Tao que pode ser dito"], "não é o Tao eterno", "TAO TE CHING"),
     "es": (["El Tao que puede decirse"], "no es el Tao eterno", "TAO TE CHING")},
    {"key": "blessings", "style": "house", "script": "福", "script_size": 120, "main_size": 90,
     "en": (["Fu"], "blessings on this home", None), "pt": (["Fu"], "bênçãos sobre este lar", None), "es": (["Fu"], "bendiciones sobre este hogar", None)},
]


if __name__ == "__main__":
    args = sys.argv[1:]
    only = None
    if "--only" in args:
        i = args.index("--only")
        only, args = set(args[i + 1:]), args[:i]
    build(args or None, only)
