#!/usr/bin/env python3
"""Compare each translated data page with its English page and report anything that differs
beyond the wording: figures, links, the enquiry form, structured data, script syntax, and any
English left in the visible text. Exit status 1 if a hard check fails.

Run after build_pages.py:  python3 check_languages.py
"""
import collections, html, json, os, re, subprocess, sys, tempfile
import languages as L

HERE = os.path.dirname(os.path.abspath(__file__))
man = json.load(open(os.path.join(HERE, "site", "manifest.json"), encoding="utf-8"))

def load(*p):
    return open(os.path.join(HERE, "site", *p), encoding="utf-8").read()

def scripts(t):
    return re.findall(r"<script>(.*?)</script>", t, flags=re.S)

def lds(t):
    return [json.loads(x) for x in re.findall(r"<script type='application/ld\+json'>(.*?)</script>", t, flags=re.S)]

def visible(t):
    t = re.sub(r"<script.*?</script>|<style>.*?</style>|<svg.*?</svg>", " ", t, flags=re.S)
    return t

def block(t, start, end):
    i = t.find(start)
    return t[i:t.index(end, i) + len(end)] if i >= 0 else None

def skeleton(b):
    """A form or note reduced to what it sends and links to: tags with their attributes, option
    values, and link targets without a WhatsApp opening message; visible text left out."""
    if b is None:
        return None
    b = re.sub(r"<option>([^<]*)</option>", lambda m: "<option value='%s'></option>" % html.unescape(m.group(1)), b)
    b = re.sub(r"(<option value='[^']*'[^>]*>)[^<]*", r"\1", b)
    b = re.sub(r"(wa\.me/\d+)\?text=[^'\"]*", r"\1", b)
    return [html.unescape(x) for x in re.findall(r"<[^>]+>", b)]   # a value written with &#x27; is the same value

def nums(text, lang):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    toks = re.findall(r"\d[\d,.\u202f\u00a0]*\d|\d", text)
    out = []
    for x in toks:
        if lang == "es":
            x = x.replace("\u202f", "").replace("\u00a0", "").replace(",", ".")
        elif lang == "id":
            if "," in x or re.fullmatch(r"\d{1,3}(\.\d{3})+", x):
                x = x.replace(".", "")
            x = x.replace(",", ".")
        else:
            x = x.replace(",", "")
        out.append(x.rstrip("."))
    return collections.Counter(out)

def no_heights(t):
    """The height of a phone-size chart follows where its wording wraps, so it differs by language.
    It is layout, not a figure: take it out of the code to paste before the figures are compared."""
    return re.sub(r"(&lt;source [^<>]*?height=&quot;)\d+", r"\1", t)

def strip_text(o):
    if isinstance(o, dict):
        return {k: strip_text(v) for k, v in o.items() if k not in ("name", "description", "text", "inLanguage") or o.get("@type") == "Organization"}
    if isinstance(o, list):
        return [strip_text(v) for v in o]
    return o

# names that are data, not wording: countries, places, regions, sources
data = os.path.join(HERE, "data")
names = set()
fao = json.load(open(os.path.join(data, "fao_area.json"), encoding="utf-8"))
for c in fao["crops"].values():
    names |= set(c["countries"])
for r in json.load(open(os.path.join(data, "rainfall.json"), encoding="utf-8"))["regions"]:
    names |= {r["place"], r["region"], r["country"], "%s, %s" % (r["region"], r["country"])}
names = {html.unescape(n).replace(", mainland", " (mainland)") for n in names}
SOURCES = ["Food and Agriculture Organization of the United Nations", "World Bank Commodity Price Data", "Langley Research Center", "NASA Langley Research Center (LaRC) POWER Project",
           "funded through the NASA Earth Science Directorate Applied Science Program", "Crops and livestock products", "The Pink Sheet", "Organization of the United Nations"]
EN = re.compile(r"\b(the|of|and|with|from|is|are|this|countries|country|places|area|rainfall|prices|harvested|hectares|months|year|see|find|licence|license|updated|figures|average)\b", re.I)
KEEP = {"Urea", "DAP", "FAOSTAT", "World Bank", "NASA POWER", "OpenAlex", "GitHub", "WhatsApp", "CC BY 4.0", "CC0", "fao.org/faostat", "worldbank.org/commodities",
        "power.larc.nasa.gov", "GeoNames", "Oil palm", "Palm oil", "Potash (MOP)", "Rubber, TSR20", "Imputed"}

hard, soft = [], []
for brand, pages in man.items():
    for key, m in pages.items():
        en = load(brand, m["handle"] + ".html")
        for lang, lm in m.get("languages", {}).items():
            tr = load(brand, lang, m["handle"] + ".html")
            tag = "%s %s %s" % (brand, lang, key)
                        # the form sends exactly what the English form sends: same fields, names, hidden values,
            # option values (an option's text counts as its value when it has none) and attributes
            for s, e in (("<form", "</form>"), ("id='pdq-ok'", "</div>")):
                if skeleton(block(en, s, e)) != skeleton(block(tr, s, e)):
                    hard.append("%s: %s block sends or links differently from English" % (tag, s))
                if block(en, s, e) == block(tr, s, e):
                    hard.append("%s: %s block not translated" % (tag, s))
            # 2. every link and anchor is the same, in the same order
            ha = re.findall(r"href='([^']*)'", visible(en)) + re.findall(r'href="([^"]*)"', visible(en))
            hb = re.findall(r"href='([^']*)'", visible(tr)) + re.findall(r'href="([^"]*)"', visible(tr))
            wa = lambda l: [re.sub(r"(wa\.me/\d+)\?text=.*", r"\1", x) for x in l]
            if wa(ha) != wa(hb):
                hard.append("%s: links differ (%d vs %d)" % (tag, len(ha), len(hb)))
            # 3. every figure in the visible text and the structured data is the same
            na, nb = nums(no_heights(visible(en)), "en"), nums(no_heights(visible(tr)), lang)
            if na != nb:
                hard.append("%s: figures differ: only English %s; only %s %s" % (tag, dict(list((na - nb).items())[:12]), lang, dict(list((nb - na).items())[:12])))
            la, lb = lds(en), lds(tr)
            if [strip_text(x) for x in la] != [strip_text(x) for x in lb]:
                hard.append("%s: structured data differs beyond its text" % tag)
            ta = json.dumps(la, ensure_ascii=False)
            tb = json.dumps(lb, ensure_ascii=False)
            if nums(ta, "en") != nums(tb.replace('"inLanguage":"%s"' % lang, ""), lang):
                hard.append("%s: figures in structured data differ" % tag)
            # 4. the scripts parse
            for i, s in enumerate(scripts(tr)):
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
                    f.write(s)
                r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
                os.unlink(f.name)
                if r.returncode:
                    hard.append("%s: script %d does not parse: %s" % (tag, i, r.stderr.strip().splitlines()[-1][:200]))
            for w in ("'Loading the list.'", "' harvested '", "'Places in '", "' country profile'", "Rainfall table for", "toLocaleString('en-US')" if lang in ("id", "es") else "@@"):
                if any(w in s for s in scripts(tr)):
                    hard.append("%s: English left in a script: %s" % (tag, w))
            # 5. English left in the visible text (outside the form, the success note and the paper list)
            v = visible(tr)
            for s, e in (("<form", "</form>"), ("id='pdq-ok'", "</div>")):
                b = block(v, s, e)
                if b:
                    v = v.replace(b, " ")
            v = re.sub(r"<textarea.*?</textarea>", " ", v, flags=re.S)
            v = re.sub(r"<ul class='qm'>.*?</ul>|<ul class=\"qm\">.*?</ul>", " ", v, flags=re.S)
            ennodes = {html.unescape(x).strip() for x in re.findall(r">([^<>]+)<", visible(en))}
            for node in re.findall(r">([^<>]+)<", v):
                t = html.unescape(node).strip()
                if not t or t in names or not re.search(r"[A-Za-z]{3}", t):
                    continue
                if t in ennodes and t not in KEEP:
                    soft.append("%s: same as English: %s" % (tag, t[:160]))
                    continue
                for s in SOURCES:
                    t = t.replace(s, "")
                if EN.search(t):
                    soft.append("%s: %s" % (tag, t[:160]))
            for a in re.findall(r"(?:placeholder|aria-label)='([^']*)'", v):
                if EN.search(a):
                    soft.append("%s: attribute %s" % (tag, a))
            # 6. no long dash, no emoji
            if re.search("[–—\U0001F300-\U0001FAFF]", tr):
                hard.append("%s: dash or emoji" % tag)

# the chart files: each parses, and each translation carries the same figures as the English chart
import xml.etree.ElementTree as ET
for brand in man:
    top = os.path.join(HERE, "site", "embed", brand)
    if not os.path.isdir(top):
        hard.append("%s: no chart files" % brand)
        continue
    for fn in sorted(f for f in os.listdir(top) if f.endswith(".svg")):
        en = load("embed", brand, fn)
        for lang in L.LANGS[brand]:
            for tag, txt in (("en", en), (lang, load("embed", brand, lang, fn))):
                try:
                    ET.fromstring(txt)
                except ET.ParseError as x:
                    hard.append("chart %s %s %s does not parse: %s" % (brand, tag, fn, x))
            tr = load("embed", brand, lang, fn)
            if nums(en, "en") != nums(tr, lang):
                hard.append("chart %s %s %s: figures differ" % (brand, lang, fn))
            if tr == en:
                hard.append("chart %s %s %s: not translated" % (brand, lang, fn))

print("hard failures: %d" % len(hard))
for x in hard:
    print("  " + x)
c = collections.Counter(soft)
print("English-looking text to read: %d distinct" % len(c))
for x, k in sorted(c.items()):
    print("  %s%s" % (x, "  (x%d)" % k if k > 1 else ""))
sys.exit(1 if hard else 0)
