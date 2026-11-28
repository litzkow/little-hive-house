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
    t = _tr(T, s, lang)
    if t is None and " · " in s and norm(s) not in T:
        # "THE GARCIAS · EST. 2015": each part on its own (a part without letters stays as it is)
        parts = [x.strip() for x in s.split(" · ")]
        # a part the table keeps as it is in this language (a pet's name) stays as it is
        out = [x if not re.search(r"[^\W\d_]", x) else (_tr(T, x, lang) or (x if norm(x) in T else None)) for x in parts]
        if all(o is not None for o in out):
            t = " · ".join(out)
    return t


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
