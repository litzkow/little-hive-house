"""The words of the Personalize / business / event designs (assets/designs/<set>.json) in the site's other languages.

One module per set (p_family.py for p-family...), each with T = make(rows(\"\"\" english | pt | es | fr | fil | vi | zh | ko | ru | ar \"\"\")).
A design opens with the words in the visitor's language (assets/designer.js words(), assets/studio.js open()) and the
customer changes them as they like. Names are local names, not translations: "The Garcias" is "Os Silva" for a Brazilian.
A word the table doesn't have stays as it is."""
import html
import importlib
import math
import re

LANGS = ["pt", "es", "fr", "fil", "vi", "zh", "ko", "ru", "ar"]
CASELESS = {"zh", "ko", "ar"}


def norm(s):
    return " ".join(html.unescape(s).replace("’", "'").replace("‘", "'").split()).casefold()


def rows(text):
    """One row per line: english | pt | es | fr | fil | vi | zh | ko | ru | ar (blank lines and # comments skipped).
    A cell left empty keeps the English. "\\n" in a cell is a line break."""
    out = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line or line == "#" or line.startswith("# "):
            continue
        parts = [p.strip().replace("\\n", "\n") for p in line.split("|")]
        assert len(parts) == 10, line
        out.append(parts)
    return out


def merge(*tables):
    """Tables put together; a later one wins (a set's own words over the shared ones)."""
    out = {}
    for t in tables:
        out.update(t)
    return out


def make(rs):
    out = {}
    for r in rs:
        k = norm(r[0])
        e = {l: v for l, v in zip(LANGS, r[1:]) if v != ""}
        assert k not in out or out[k] == e, f"twice in the table, with other words: {r[0]!r}"
        out[k] = e
    return out


def _cased(orig, t, lang):
    if lang in CASELESS:
        return t
    letters = [c for c in orig if c.isalpha()]
    if letters and all(c.isupper() for c in letters):
        return t.upper()
    if orig[:1].isupper() and t[:1].islower():   # "May 2027" -> "Maio de 2027"
        return t[:1].upper() + t[1:]
    if orig[:1].islower() and t[:1].isupper() and not t[1:2].isupper():   # "family deals" inside a sentence
        return t[:1].lower() + t[1:]
    return t


def _breaks(orig, t, lang):
    """The English had line breaks the translation doesn't: put them at the same place, by share of words."""
    if "\n" not in orig or "\n" in t:
        return t
    src = orig.split("\n")
    words = t.split(" ")
    if len(words) < 2 or lang in ("zh", "ko") and len(words) < 2:
        return t
    total = sum(len(x.split()) for x in src)
    out, i = [], 0
    for j, part in enumerate(src[:-1]):
        n = max(1, math.ceil(len(words) * len(part.split()) / max(1, total)))
        out.append(" ".join(words[i:i + n]))
        i += n
    out.append(" ".join(words[i:]))
    return "\n".join(x for x in out if x)


MONTHS = {
    "pt": "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro",
    "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre",
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre",
    "fil": "Enero Pebrero Marso Abril Mayo Hunyo Hulyo Agosto Setyembre Oktubre Nobyembre Disyembre",
    "ru": "января февраля марта апреля мая июня июля августа сентября октября ноября декабря",
    "ar": "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر",
}
EN_MONTHS = "january february march april may june july august september october november december".split()
SINCE = {"pt": "Desde {}", "es": "Desde {}", "fr": "Depuis {}", "fil": "Mula {}", "vi": "Từ năm {}", "zh": "始于{}", "ko": "{}년부터",
         "ru": "С {} года", "ar": "منذ {}"}
YEARS = {"pt": "{} anos", "es": "{} años", "fr": "{} ans", "fil": "{} taon", "vi": "{} năm", "zh": "{}年", "ko": "{}년", "ru": "{} лет", "ar": "{} سنوات"}
BORN = {"pt": "Nasceu em {}", "es": "Nació el {}", "fr": "Né le {}", "fil": "Ipinanganak {}", "vi": "Sinh ngày {}", "zh": "生于{}", "ko": "{} 출생",
        "ru": "Родился {}", "ar": "وُلد في {}"}


def _date(m, d, y, lang):
    m = int(m)
    if lang in MONTHS:
        mn = MONTHS[lang].split()[m - 1]
        return {"pt": f"{d} de {mn} de {y}", "es": f"{d} de {mn} de {y}", "fr": f"{d} {mn} {y}", "fil": f"{mn} {d}, {y}", "ru": f"{d} {mn} {y}",
                "ar": f"{d} {mn} {y}"}[lang]
    return {"vi": f"{d} tháng {m}, {y}", "zh": f"{y}年{m}月{d}日", "ko": f"{y}년 {m}월 {d}일"}[lang]


def _metric(s):
    """7 lb 2 oz · 20 in -> 3,2 kg · 51 cm (every language but English weighs a baby in kilos)"""
    def kg(m):
        v = (int(m.group(1)) * 16 + int(m.group(2) or 0)) * 0.0283495
        return f"{v:.1f} kg"
    s = re.sub(r"(\d+)\s*lb(?:\s*(\d+)\s*oz)?", kg, s, flags=re.I)
    s = re.sub(r"(\d+)\s*(?:in|inches)\b", lambda m: f"{round(int(m.group(1)) * 2.54)} cm", s, flags=re.I)
    return s


def _pattern(s, lang):
    """Words every set has, written the way each language writes them: years, dates, weights."""
    t = s.strip()
    m = re.fullmatch(r"(?:est\.?|established|since)\s+(\d{4})", t, re.I)
    if m:
        return SINCE[lang].format(m.group(1))
    m = re.fullmatch(r"(\d+)\s+years?", t, re.I)
    if m:
        return YEARS[lang].format(m.group(1))
    m = re.fullmatch(r"born\s+(\d\d)\.(\d\d)\.(\d\d)", t, re.I)
    if m:
        mm, dd, yy = m.groups()
        dt = f"{yy}.{mm}.{dd}" if lang in ("zh", "ko") else (f"{mm}.{dd}.{yy}" if lang == "fil" else f"{dd}.{mm}.{yy}")
        return BORN[lang].format(dt)
    m = re.fullmatch(r"(?:born\s+)?([a-z]+)\s+(\d{1,2}),\s*(\d{4})", t, re.I)
    if m and m.group(1).lower() in EN_MONTHS:
        out = _date(EN_MONTHS.index(m.group(1).lower()) + 1, m.group(2), m.group(3), lang)
        return BORN[lang].format(out) if t.lower().startswith("born") else out
    mo = r"(january|february|march|april|may|june|july|august|september|october|november|december)"
    m = re.fullmatch(mo + r"\s+(\d{1,2})", t, re.I)   # June 5
    if m:
        mi, d = EN_MONTHS.index(m.group(1).lower()) + 1, m.group(2)
        if lang in MONTHS:
            mn = MONTHS[lang].split()[mi - 1]
            return {"pt": f"{d} de {mn}", "es": f"{d} de {mn}", "fr": f"{d} {mn}", "fil": f"{mn} {d}", "ru": f"{d} {mn}", "ar": f"{d} {mn}"}[lang]
        return {"vi": f"{d} tháng {mi}", "zh": f"{mi}月{d}日", "ko": f"{mi}월 {d}일"}[lang]
    m = re.fullmatch(r"(jan|feb|mar|apr|jun|jul|aug|sept?|oct|nov|dec)\.?\s+(\d{1,2})", t, re.I)   # Mar 3 (an appointment card)
    if m:
        mi, d = [x[:3] for x in EN_MONTHS].index(m.group(1).lower()[:3]) + 1, m.group(2)
        short = {"pt": "jan fev mar abr mai jun jul ago set out nov dez", "es": "ene feb mar abr may jun jul ago sep oct nov dic",
                 "fr": "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.", "ru": "янв. февр. мар. апр. мая июн. июл. авг. сент. окт. нояб. дек."}
        if lang in short:
            return f"{d} {short[lang].split()[mi - 1]}"
        if lang in ("fil", "ar"):
            mn = MONTHS[lang].split()[mi - 1]
            return f"{mn[:3]} {d}" if lang == "fil" else f"{d} {mn}"
        return {"vi": f"{d} tháng {mi}", "zh": f"{mi}月{d}日", "ko": f"{mi}월 {d}일"}[lang]
    m = re.fullmatch(r"(?:(coming|born)\s+)?" + mo + r"\s+(\d{4})", t, re.I)   # May 2027
    if m and not m.group(1):
        mi, y = EN_MONTHS.index(m.group(2).lower()) + 1, m.group(3)
        if lang in MONTHS:
            mn = MONTHS[lang].split()[mi - 1]
            if lang == "ru":
                mn = "январь февраль март апрель май июнь июль август сентябрь октябрь ноябрь декабрь".split()[mi - 1]
            return {"pt": f"{mn} de {y}", "es": f"{mn} de {y}", "fr": f"{mn} {y}", "fil": f"{mn} {y}", "ru": f"{mn} {y}", "ar": f"{mn} {y}"}[lang]
        return {"vi": f"tháng {mi}, {y}", "zh": f"{y}年{mi}月", "ko": f"{y}년 {mi}월"}[lang]
    m = re.fullmatch(r"(\d{1,2})(?::(\d\d))?\s*(am|pm)", t, re.I)   # 4 pm
    if m:
        h, mm, ap = int(m.group(1)), m.group(2) or "00", m.group(3).lower()
        h24 = h % 12 + (12 if ap == "pm" else 0)
        return {"pt": f"{h24}h" + ("" if mm == "00" else mm), "es": f"{h}:{mm} {'p. m.' if ap == 'pm' else 'a. m.'}" if mm != "00" else f"{h} {'p. m.' if ap == 'pm' else 'a. m.'}",
                "fr": f"{h24} h" + ("" if mm == "00" else f" {mm}"), "fil": t, "vi": f"{h}:{mm} {'chiều' if ap == 'pm' else 'sáng'}" if mm != "00" else f"{h} giờ {'chiều' if ap == 'pm' else 'sáng'}",
                "zh": f"{'下午' if ap == 'pm' else '上午'}{h}点" + ("" if mm == "00" else f"{mm}分"), "ko": f"{'오후' if ap == 'pm' else '오전'} {h}시" + ("" if mm == "00" else f" {mm}분"),
                "ru": f"{h24}:{mm}", "ar": f"{h}:{mm} {'مساءً' if ap == 'pm' else 'صباحًا'}" if mm != "00" else f"{h} {'مساءً' if ap == 'pm' else 'صباحًا'}"}[lang]
    m = re.fullmatch(r"(\$\d+|\d+%)\s+off", t, re.I)   # $50 OFF, 15% OFF
    if m:
        v = m.group(1)
        return {"pt": "{} de desconto", "es": "{} de descuento", "fr": "{} de réduction", "fil": "{} off", "vi": "Giảm {}", "zh": "立减{}",
                "ko": "{} 할인", "ru": "Скидка {}", "ar": "خصم {}"}[lang].format(v)
    m = re.fullmatch(r"(\d{1,2}(?::\d\d)?\s*(?:am|pm))\s*[–-]\s*(\d{1,2}(?::\d\d)?\s*(?:am|pm))", t, re.I)   # 9 am – 6 pm
    if m:
        return _pattern(m.group(1), lang) + " – " + _pattern(m.group(2), lang)
    m = re.fullmatch(r"class of\s+(\d{4})", t, re.I)
    if m:
        return {"pt": "Formandos {}", "es": "Generación {}", "fr": "Promo {}", "fil": "Batch {}", "vi": "Khóa {}", "zh": "{}届", "ko": "{}년 졸업",
                "ru": "Выпуск {}", "ar": "دفعة {}"}[lang].format(m.group(1))
    if re.search(r"\d\s*(lb|in|inches)\b", t, re.I) and re.fullmatch(r"[\d\s.·lbozinches]+", t, re.I):
        return _metric(t).replace(".", ",") if lang in ("pt", "es", "fr", "ru") else _metric(t)
    return None


def tr(T, s, lang):
    if not isinstance(s, str) or not s.strip():
        return None
    m = re.fullmatch(r"(\d\d)\.(\d\d)\.(\d\d)", s.strip())   # 03.14.27 on its own
    if m and int(m.group(1)) <= 12 and int(m.group(2)) > 12:
        mm, dd, yy = m.groups()
        return f"{yy}.{mm}.{dd}" if lang in ("zh", "ko") else (None if lang == "fil" else f"{dd}.{mm}.{yy}")
    t = _tr(T, s, lang)
    if t is None and norm(s) not in T:   # "09 · 25 · 2027" (month first, as in the US): each language's order
        m = re.fullmatch(r"(\d\d) · (\d\d) · (\d{4})((?: · .+)?)", s.strip())
        if m and int(m.group(1)) <= 12:
            mm, dd, yy, rest = m.groups()
            d = f"{yy} · {mm} · {dd}" if lang in ("zh", "ko") else (f"{mm} · {dd} · {yy}" if lang == "fil" else f"{dd} · {mm} · {yy}")
            if not rest:
                return d
            r = tr(T, rest[3:], lang)
            return d + " · " + (r if r is not None else rest[3:])
    if t is None and norm(s) not in T:   # "Sat, May 8": the weekday and the date, each language's way
        m = re.fullmatch(r"(mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?, (.+)", s.strip(), re.I)
        if m:
            wd, dt = tr(T, s.strip().split(",")[0], lang), _pattern(m.group(2), lang)
            if wd and dt:
                t = f"{dt}（{wd}）" if lang == "zh" else f"{dt} ({wd})" if lang == "ko" else f"{wd}، {dt}" if lang == "ar" else f"{wd}, {dt}"
    if t is None and norm(s) not in T:
        t = _sentence(T, s, lang)
    sep = next((x for x in (" · ", " – ", " & ") if x in s), None)
    if t is None and sep and norm(s) not in T:
        # "THE GARCIAS · EST. 2015", "Mon – Fri": each part on its own (a part without letters stays as it is)
        parts = [x.strip() for x in s.split(sep)]
        # a part the table keeps as it is in this language (a pet's name) stays as it is
        def date(x):   # 06.19.27 -> 19.06.27 (27.06.19 in Chinese and Korean)
            m = re.fullmatch(r"(\d\d)\.(\d\d)\.(\d\d)", x)
            if not m or int(m.group(1)) > 12:
                return x
            mm, dd, yy = m.groups()
            return f"{yy}.{mm}.{dd}" if lang in ("zh", "ko") else (x if lang == "fil" else f"{dd}.{mm}.{yy}")
        out = [date(x) if not re.search(r"[^\W\d_]", x) else (tr(T, x, lang) or (x if norm(x) in T else None)) for x in parts]
        if all(o is not None for o in out):
            j = sep
            if sep == " & " and lang in ("ru",):
                j = " и "
            elif sep == " & " and lang == "ar":
                j = " و"
            t = j.join(out)
    return t


# sentences the business designs build from a kind of business's services ("Pizza by the slice, family deals and more.")
SENTENCES = [
    (r"(.+) and more, one tap away\.", {"pt": "{0} e mais, a um toque.", "es": "{0} y más, a un toque.", "fr": "{0} et plus, en un clic.",
        "fil": "{0} at iba pa, isang tap lang.", "vi": "{0} và hơn thế, chỉ một chạm.", "zh": "{0}等等，一触即达。", "ko": "{0} 등, 터치 한 번으로.",
        "ru": "{0} и не только — в одно касание.", "ar": "{0} والمزيد، بلمسة واحدة."}),
    (r"(.+?), (.+) and more\. Call or text anytime\.", {"pt": "{0}, {1} e mais. Ligue ou mande mensagem quando quiser.",
        "es": "{0}, {1} y más. Llama o escribe cuando quieras.", "fr": "{0}, {1} et plus. Appelez ou écrivez quand vous voulez.",
        "fil": "{0}, {1} at iba pa. Tumawag o mag-text anumang oras.", "vi": "{0}, {1} và hơn thế. Gọi hoặc nhắn tin bất cứ lúc nào.",
        "zh": "{0}、{1}等等。随时致电或发短信。", "ko": "{0}, {1} 등. 언제든 전화나 문자 주세요.",
        "ru": "{0}, {1} и не только. Звоните или пишите в любое время.", "ar": "{0} و{1} والمزيد. اتصل أو راسلنا في أي وقت."}),
    (r"(.+?), (.+) and more\.?", {"pt": "{0}, {1} e mais.", "es": "{0}, {1} y más.", "fr": "{0}, {1} et plus.", "fil": "{0}, {1} at iba pa.",
        "vi": "{0}, {1} và hơn thế.", "zh": "{0}、{1}等等。", "ko": "{0}, {1} 등.", "ru": "{0}, {1} и не только.", "ar": "{0} و{1} والمزيد."}),
    (r"(.+?), (.+) and (.+)\.", {"pt": "{0}, {1} e {2}.", "es": "{0}, {1} y {2}.", "fr": "{0}, {1} et {2}.", "fil": "{0}, {1} at {2}.",
        "vi": "{0}, {1} và {2}.", "zh": "{0}、{1}和{2}。", "ko": "{0}, {1}, {2}.", "ru": "{0}, {1} и {2}.", "ar": "{0} و{1} و{2}."}),
    (r"(.+) and more", {"pt": "{0} e mais", "es": "{0} y más", "fr": "{0} et plus", "fil": "{0} at iba pa", "vi": "{0} và hơn thế",
        "zh": "{0}等等", "ko": "{0} 등", "ru": "{0} и не только", "ar": "{0} والمزيد"}),
]


# the same, with a business's name that stays as it is
NAMED = [
    (r"A little help from your friends at (.+)", {"pt": "Uma ajudinha dos seus amigos da {0}", "es": "Una ayudita de tus amigos de {0}",
        "fr": "Un petit coup de main de vos amis de {0}", "fil": "Kaunting tulong mula sa mga kaibigan mo sa {0}",
        "vi": "Chút giúp đỡ từ những người bạn ở {0}", "zh": "来自{0}朋友们的小帮手", "ko": "{0}이(가) 드리는 작은 도움",
        "ru": "Небольшая помощь от друзей из {0}", "ar": "مساعدة صغيرة من أصدقائك في {0}"}),
    (r"Thanks to our sponsor, (.+)", {"pt": "Obrigado ao nosso patrocinador, {0}", "es": "Gracias a nuestro patrocinador, {0}",
        "fr": "Merci à notre partenaire, {0}", "fil": "Salamat sa aming sponsor, {0}", "vi": "Cảm ơn nhà tài trợ {0}", "zh": "感谢赞助商{0}",
        "ko": "후원해 주신 {0}에 감사드립니다", "ru": "Спасибо нашему спонсору — {0}", "ar": "شكرًا لراعينا {0}"}),
    (r"vs ([A-Z][\w’']+)", {"pt": "x {0}", "es": "vs. {0}", "fr": "contre {0}", "fil": "vs {0}", "vi": "gặp {0}", "zh": "对阵{0}", "ko": "vs {0}",
        "ru": "против {0}", "ar": "ضد {0}"}),
    (r"at ([A-Z][\w’']+)", {"pt": "fora, x {0}", "es": "visita a {0}", "fr": "chez {0}", "fil": "sa {0}", "vi": "sân khách {0}", "zh": "客场对阵{0}",
        "ko": "원정 {0}", "ru": "в гостях у {0}", "ar": "خارج الأرض ضد {0}"}),
    (r"Go\s+([A-Z][\w’']+)!", {"pt": "Vai, {0}!", "es": "¡Vamos, {0}!", "fr": "Allez les {0} !", "fil": "Go {0}!", "vi": "Cố lên {0}!", "zh": "{0}加油！",
        "ko": "{0} 파이팅!", "ru": "Вперёд, {0}!", "ar": "هيا يا {0}!"}),
]


def _sentence(T, s, lang):
    for rx, out in NAMED:
        m = re.fullmatch(rx, s.strip())
        if m:
            t = out[lang].format(*[tr(T, g, lang) or g for g in m.groups()])
            if "\n" in s and " " in t:   # "Go\nTigers!": keep the break
                t = t.replace(", ", ",\n", 1) if ", " in t else t.replace(" ", "\n", 1)
            return t
    for rx, out in SENTENCES:
        m = re.fullmatch(rx, s.strip())
        if not m:
            continue
        parts = [tr(T, g.strip(), lang) for g in m.groups()]
        if all(p is not None for p in parts):
            if lang in ("zh", "ko", "ar", "vi", "ru", "fil"):
                pass
            return out[lang].format(*parts)
    return None


def _tr(T, s, lang):
    p = _pattern(s, lang)
    if p is not None and norm(s) not in T:
        return _cased(s, p, lang)
    k = norm(s)
    e, end = T.get(k), ""
    if not e and k[-1:] in ".!":   # "Love lives here." is "Love lives here" with a full stop
        e, end = T.get(k[:-1].rstrip()), k[-1]
        if end == "." and lang in ("zh", "ko"):
            end = "。" if lang == "zh" else "."
    for p in ".!":
        if not e and T.get(k + p):   # the table has it with a full stop (or "!"), the design without
            e = {l: v.rstrip(".。!！ ") for l, v in T[k + p].items()}
    if not e or lang not in e:
        return None
    t = e[lang]
    if norm(t) == k:   # the same words (a name, "Latte"): exactly as the design writes them
        return s.strip()
    if end and t[-1:] not in ".!?。！":
        t += "！" if end == "!" and lang == "zh" else end
    return _breaks(s, _cased(s, t, lang), lang)


_cache = {}


def table(set_key):
    if set_key not in _cache:
        try:
            _cache[set_key] = importlib.import_module(f"studio_i18n.{set_key.replace('-', '_')}").T
        except ModuleNotFoundError:
            _cache[set_key] = None
    return _cache[set_key]


def apply(d):
    """An exported design (assets/designs/<set>.json item) -> the same with "i18n": {lang: {field: words}} for the
    fields whose words the set's table has."""
    T = table(d.get("set", ""))
    if not T:
        return d
    out = {}
    for lang in LANGS:
        f = {}
        for k, v in (d.get("text") or {}).items():
            t = tr(T, v, lang)
            if t is not None and t != v:
                f[k] = t
        if f:
            out[lang] = f
    if out:
        d["i18n"] = out
    return d
