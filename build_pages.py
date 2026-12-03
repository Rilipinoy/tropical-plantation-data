#!/usr/bin/env python3
"""Turn data/*.json into ready page bodies for both stores: site/<brand>/<handle>.html

Each body is plain HTML with its own scoped CSS, so search engines and AI crawlers
read the figures without running scripts. Scripts only add the pickers.
"""
import datetime, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "Rilipinoy/tropical-plantation-data"
RAW = "https://raw.githubusercontent.com/%s/main/data/" % REPO
CDN = "https://cdn.jsdelivr.net/gh/%s@main/data/" % REPO
GH = "https://github.com/%s" % REPO

BRANDS = {
    "kudzu": dict(co="Kudzu Seeds Trading", base="https://www.kudzuseeds.com", b="#1b4332", a="#f59e0b", at="#0f172a",
                  soft="#faf7f2", tint="#eef5f0", fert="fertilizer", Fert="Fertilizer", contact="/pages/contact",
                  seeds="/collections/all", tools="/pages/tools", ncalc="/pages/nitrogen-fixation-calculator",
                  ecalc="/pages/soil-erosion-calculator", climate="/pages/climate-suitability-checker",
                  pj="/pages/about-pueraria-javanica", cta="Request a quote"),
    "chemiseed": dict(co="Chemiseed Sdn. Bhd.", base="https://chemiseed.com", b="#0f4c3a", a="#10b981", at="#ffffff",
                      soft="#f7fafc", tint="#f0f7f4", fert="fertiliser", Fert="Fertiliser", contact="/pages/contact-us",
                      seeds="/collections/cover-crop-seeds", tools="/pages/tools", ncalc="/pages/nitrogen-fixation-calculator",
                      ecalc="/pages/soil-erosion-calculator", climate="/pages/climate-suitability-calculator",
                      pj="", cta="Request a quote"),
}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
FULLM = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

def load(name):
    with open(os.path.join(HERE, "data", name), encoding="utf-8") as f:
        return json.load(f)

def e(s):
    return html.escape(str(s), quote=True).replace("—", "-").replace("–", "-")

def n(v):
    return "{:,}".format(int(round(v)))

def mha(v):
    return ("%.1f million" % (v / 1e6)) if v >= 1e6 else n(v)

def pct(a, b):
    if not a or not b:
        return ""
    p = round((a - b) / b * 100)
    if p == 0:
        return "unchanged"
    return ("+" if p > 0 else "-") + ("%d%%" % abs(p))

def nice_date(iso):
    y, m, d = iso.split("-")
    return "%d %s %s" % (int(d), FULLM[int(m) - 1], y)

def handles(brand):
    f = BRANDS[brand]["fert"]
    return dict(hub="plantation-data", area="plantation-area-by-country", prices="%s-and-commodity-prices" % f,
                rain="tropical-rainfall-by-region", papers="cover-crop-research-index")

CSS = """<style>
.pd{--b:%(b)s;--a:%(a)s;--at:%(at)s;--ink:#0f172a;--mut:#475569;--line:#e2e8f0;--soft:%(soft)s;--tint:%(tint)s;color:var(--ink);font-size:17px;line-height:1.6;max-width:1040px;margin:0 auto;text-align:left}
.pd *{box-sizing:border-box}
.pd p{margin:0 0 16px}
.pd h2{font-size:clamp(22px,3.2vw,28px);line-height:1.25;color:var(--b);margin:44px 0 12px;scroll-margin-top:90px}
.pd h3{font-size:19px;line-height:1.3;color:var(--ink);margin:24px 0 6px}
.pd a{color:var(--b);text-decoration:underline;text-underline-offset:2px}
.pd .pd-lead{font-size:clamp(18px,2.4vw,21px);line-height:1.5}
.pd .pd-meta{font-size:15px;color:var(--mut)}
.pd .pd-nav{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0;padding:0;list-style:none}
.pd .pd-nav a{display:flex;align-items:center;min-height:44px;padding:8px 16px;border:1px solid var(--b);border-radius:999px;text-decoration:none;font-weight:600;font-size:16px}
.pd .pd-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:20px 0}
.pd .pd-stat{background:var(--tint);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.pd .pd-stat b{display:block;font-size:26px;line-height:1.2;color:var(--b)}
.pd .pd-stat span{display:block;font-size:15px;color:var(--mut)}
.pd .pd-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--line);border-radius:12px;margin:14px 0}
.pd table{width:100%%;border-collapse:collapse;font-size:16px;margin:0}
.pd th{background:var(--b);color:#fff;text-align:left;padding:11px 12px;font-weight:600;white-space:nowrap}
.pd td{padding:10px 12px;border-top:1px solid var(--line);vertical-align:middle}
.pd tr:nth-child(even) td{background:var(--soft)}
.pd td:first-child{white-space:nowrap}
.pd .pd-r{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.pd .pd-bar{display:block;height:10px;border-radius:2px;background:var(--b);min-width:2px}
.pd .pd-barcell{width:28%%;min-width:90px}
.pd svg{display:block;width:100%%;height:auto}
.pd .pd-chart{border:1px solid var(--line);border-radius:12px;padding:14px;margin:14px 0;background:#fff}
.pd .pd-axis{display:flex;justify-content:space-between;font-size:14px;color:var(--mut);margin-top:4px}
.pd .pd-key{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:15px;margin:0 0 8px;padding:0;list-style:none}
.pd .pd-key i{display:inline-block;width:14px;height:4px;border-radius:0;margin-right:6px;vertical-align:middle}
.pd .pd-pick{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:12px 0}
.pd label{display:block;font-weight:600;font-size:16px}
.pd select{display:block;width:100%%;min-height:48px;margin-top:4px;padding:8px 12px;font-size:16px;border:1px solid #94a3b8;border-radius:8px;background:#fff;color:var(--ink)}
.pd .pd-out{font-size:17px;margin:8px 0 0}
.pd .pd-box{background:var(--soft);border:1px solid var(--line);border-left:4px solid var(--b);border-radius:8px;padding:14px 16px;margin:20px 0;font-size:16px}
.pd .pd-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;margin:20px 0}
.pd .pd-card{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:14px;padding:18px;background:#fff}
.pd .pd-card h3{margin-top:0;color:var(--b)}
.pd .pd-card p{font-size:16px;flex:1}
.pd .pd-btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:10px 22px;border-radius:8px;background:var(--a);color:var(--at);font-weight:700;text-decoration:none;font-size:17px}
.pd .pd-btn2{display:inline-flex;align-items:center;min-height:44px;font-weight:600}
.pd .pd-cta{background:var(--b);color:#fff;border-radius:14px;padding:22px;margin:40px 0 8px}
.pd .pd-cta h2{color:#fff;margin:0 0 8px}
.pd .pd-cta p{color:#fff}
.pd .pd-list{padding:0;margin:8px 0;list-style:none}
.pd .pd-list li{padding:12px 0;border-top:1px solid var(--line)}
.pd .pd-list li span{display:block;font-size:15px;color:var(--mut)}
.pd .pd-list a{font-weight:600}
@media(max-width:600px){.pd{font-size:16px}.pd th,.pd td{padding:9px 10px}.pd .pd-hide{display:none}.pd .pd-stat b{font-size:22px}}
.pd p.pd-lead{font-size:clamp(20px,2.6vw,24px)!important}.pd p.pd-meta{font-size:15px!important}.pd p.pd-out{font-size:17px!important}.pd .pd-card p,.pd .pd-box,.pd .pd-box p{font-size:16px!important}
[data-cp-body]:has(>.pd){max-width:none!important}.pd>p{max-width:72ch}.pd.pd .pd-card.pd-card h3{margin-top:0!important}.pd.pd .pd-cta.pd-cta h2{margin:0 0 8px!important;color:#fff!important}.pd.pd .pd-cta.pd-cta p{color:#fff!important}
.pd.pd.pd table td,.pd.pd.pd table th{min-width:0}@media(max-width:600px){.pd.pd.pd table td,.pd.pd.pd table th{padding:10px 8px!important}}
.pd .pd-key svg{display:inline-block;width:14px;height:4px;margin-right:6px;vertical-align:middle}
</style>"""

def jsonld(obj):
    return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False, separators=(",", ":"))

def dataset_ld(B, url, name, desc, src_name, src_url, licence_url, csv, pulled, coverage):
    return jsonld({"@context": "https://schema.org", "@type": "Dataset", "name": name, "description": desc, "url": url,
                   "license": licence_url, "isAccessibleForFree": True, "dateModified": pulled, "temporalCoverage": coverage,
                   "creator": {"@type": "Organization", "name": src_name, "url": src_url},
                   "publisher": {"@type": "Organization", "name": B["co"], "url": B["base"]},
                   "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": RAW + csv}]})

def faq_ld(qa):
    return jsonld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})

def faq_html(qa):
    return "<h2 id=\"faq\">Common questions</h2>" + "".join("<h3>%s</h3><p>%s</p>" % (e(q), e(a)) for q, a in qa)

def credit(text, csv, pulled):
    return ('<div class="pd-box"><strong>Source and licence.</strong> %s Data pulled on %s and refreshed on a schedule. '
            '<a href="%s%s" rel="noopener">Download the full table (CSV)</a> or see <a href="%s" rel="noopener">how the figures are collected</a>.</div>'
            % (text, nice_date(pulled), RAW, csv, GH))

def cta(B, text):
    return ('<div class="pd-cta"><h2>Planning ground cover for a planting?</h2><p>%s</p>'
            '<a class="pd-btn" href="%s">%s</a></div>' % (text, B["contact"], B["cta"]))

def more(B, H, skip):
    items = [("area", "Plantation area by country", "Oil palm, coconut, rubber, cocoa and banana hectares for every producing country."),
             ("prices", "%s and commodity prices" % B["Fert"], "Monthly urea, DAP, potash, palm oil, coconut oil and rubber benchmarks."),
             ("rain", "Tropical rainfall by region", "Monthly rainfall for plantation regions across four continents."),
             ("papers", "Cover crop research index", "Recent journal articles on the five legume cover crops.")]
    out = "<h2>More plantation data</h2><div class=\"pd-cards\">"
    for k, t, d in items:
        if k != skip:
            out += '<div class="pd-card"><h3>%s</h3><p>%s</p><a class="pd-btn2" href="/pages/%s">Open the page</a></div>' % (e(t), e(d), H[k])
    return out + "</div>"

def spark(series, w=640, h=120):
    xs = sorted(series)
    vals = [series[x] for x in xs]
    top = max(vals) or 1
    pts = ["%d,%d" % (round(i * w / (len(xs) - 1)), round(h - 6 - v / top * (h - 12))) for i, v in enumerate(vals)]
    y0, y1 = pts[0].split(",")[1], pts[-1].split(",")[1]
    return ('<svg viewBox="0 0 %d %d" role="img" aria-label="Trend line"><polygon points="-9,%d -9,%s %s %d,%s %d,%d" fill="var(--tint)" '
            'stroke="var(--b)" stroke-width="2.5" vector-effect="non-scaling-stroke"/></svg>' % (w, h, h + 9, y0, " ".join(pts), w + 9, y1, w + 9, h + 9))

def lines(rows, keys, colors, w=640, h=220):
    top = max(r[k] for r in rows for k in keys if r[k] is not None)
    out = '<svg viewBox="0 0 %d %d" role="img" aria-label="Price lines">' % (w, h)
    for g in (0.25, 0.5, 0.75):
        out += '<line x1="0" x2="%d" y1="%.0f" y2="%.0f" stroke="#e2e8f0" stroke-width="1" vector-effect="non-scaling-stroke"/>' % (w, h * g, h * g)
    for k, c in zip(keys, colors):
        pts = ["%d,%d" % (round(i * w / (len(rows) - 1)), round(h - 4 - r[k] / top * (h - 8))) for i, r in enumerate(rows) if r[k] is not None]
        out += '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5" vector-effect="non-scaling-stroke"/>' % (" ".join(pts), c)
    return out + "</svg>", top

# ------------------------------------------------------------------ pages
FLAG = {"A": "Official", "E": "Estimated", "I": "Imputed", "X": "External source"}

def basis(c, names):
    g = {}
    for nm in names:
        g.setdefault(FLAG.get(c.get("flags", {}).get(nm, ""), "Not flagged"), []).append(nm.replace(", mainland", " (mainland)"))
    return ". ".join("%s: %s" % (k, ", ".join(g[k])) for k in ["Official", "Estimated", "Imputed", "External source", "Not flagged"] if k in g)

def flag_note(c, name):
    f = c.get("flags", {}).get(name, "")
    return {"E": " FAO flags this figure as estimated.", "I": " FAO flags this figure as imputed.",
            "X": " FAO flags this figure as coming from an external source."}.get(f, "")

def page_area(brand):
    B, H = BRANDS[brand], handles(brand)
    d = load("fao_area.json")
    url = "%s/pages/%s" % (B["base"], H["area"])
    order = ["oil-palm", "coconut", "rubber", "cocoa", "banana"]
    op = d["crops"]["oil-palm"]
    y = op["latest_year"]
    rank = lambda c: sorted(((v.get(c["latest_year"], 0), k) for k, v in c["countries"].items()), reverse=True)
    t1 = rank(op)[0]
    body = [CSS % B, '<div class="pd">']
    body.append('<p class="pd-lead">%s harvested %s hectares of oil palm in %s, %d%% of the world total of %s hectares. '
                'This page gives the harvested area of five tropical plantation crops for every producing country, from 1961 to %s.</p>'
                % (e(t1[1]), mha(t1[0]), y, round(t1[0] / op["world"][y] * 100), mha(op["world"][y]), y))
    body.append('<p class="pd-meta">Figures: FAOSTAT, area harvested. Updated %s.</p>' % nice_date(d["pulled"]))
    body.append('<ul class="pd-nav">' + "".join('<li><a href="#%s">%s</a></li>' % (k, e(d["crops"][k]["name"])) for k in order)
                + '<li><a href="#explore">Look up a country</a></li></ul>')
    qa = []
    for k in order:
        c = d["crops"][k]
        y = c["latest_year"]
        y0 = str(int(y) - 10)
        r = rank(c)
        w = c["world"][y]
        top = r[0][0]
        nm = c["name"]
        body.append('<h2 id="%s">%s area by country, %s</h2>' % (k, e(nm), y))
        body.append('<p>The world harvested %s hectares of %s in %s (%s since %s). %s, %s and %s hold the three largest areas.</p>'
                    % (mha(w), e(nm.lower()), y, pct(w, c["world"].get(y0)), y0, e(r[0][1]), e(r[1][1]), e(r[2][1])))
        body.append('<div class="pd-chart">%s<div class="pd-axis"><span>%s: %s ha</span><span>%s: %s ha</span></div></div>'
                    % (spark(c["world"]), min(c["world"]), mha(c["world"][min(c["world"])]), y, mha(w)))
        rows = ""
        for i, (v, name) in enumerate(r[:10]):
            rows += ('<tr><td>%d</td><td>%s</td><td class="pd-r">%s</td><td class="pd-r">%.1f%%</td><td class="pd-r pd-hide">%s</td><td class="pd-hide">%s</td>'
                     '<td class="pd-barcell pd-hide"><span class="pd-bar" style="width:%.0f%%"></span></td></tr>'
                     % (i + 1, e(name), n(v), v / w * 100, pct(v, c["countries"][name].get(y0)), FLAG.get(c.get("flags", {}).get(name, ""), ""), v / top * 100))
        body.append('<div class="pd-scroll"><table><thead><tr><th>#</th><th>Country</th><th class="pd-r">Hectares</th><th class="pd-r">World share</th>'
                    '<th class="pd-r pd-hide">Since %s</th><th class="pd-hide">FAO flag</th><th class="pd-hide">Relative size</th></tr></thead><tbody>%s</tbody></table></div>' % (y0, rows))
        body.append('<p class="pd-meta">FAO flags on the %s figures. %s.</p>' % (y, e(basis(c, [x[1] for x in r[:10]]))))
        qa.append(("Which country has the largest %s area?" % nm.lower(),
                   "%s, with %s hectares harvested in %s, %.0f%% of the world total (FAOSTAT)." % (r[0][1], n(r[0][0]), y, r[0][0] / w * 100) + flag_note(c, r[0][1])))
    body.append('<h2 id="explore">Look up a country</h2><p>Pick a crop and a country to see its harvested area for each year since 1961.</p>'
                '<div class="pd-pick"><label>Crop<select id="pd-crop">%s</select></label><label>Country<select id="pd-ctry"><option>Loading</option></select></label></div>'
                '<div class="pd-chart"><div id="pd-plot"></div><div class="pd-axis"><span id="pd-x0"></span><span id="pd-x1"></span></div><p class="pd-out" id="pd-out" aria-live="polite">The full table is also in the CSV file linked below.</p></div>'
                % "".join('<option value="%s">%s</option>' % (k, e(d["crops"][k]["name"])) for k in order))
    body.append(credit('FAO. %s. FAOSTAT: Crops and livestock products. <a href="https://www.fao.org/faostat/en/#data/QCL" rel="noopener">fao.org/faostat</a>. '
                       'Licence: CC BY 4.0. "Area harvested" counts land a crop was gathered from in the year, so young plantings that are not yet bearing are not included, '
                       'and FAO flags each figure as official, estimated, imputed by the receiving agency, or taken from an external source.' % d["pulled"][:4], "fao_area.csv", d["pulled"]))
    qa.append(("What does area harvested mean?", "It is the land a crop was actually gathered from in that year. Immature plantings that have not started bearing are left out, so the planted area of a tree crop is usually larger."))
    qa.append(("Where do these figures come from?", "From FAOSTAT, the statistics database of the Food and Agriculture Organization of the United Nations, under a CC BY 4.0 licence. %s compiles the tables and refreshes them when FAO publishes a new year." % B["co"]))
    body.append(faq_html(qa))
    body.append(cta(B, "Legume cover crops protect the soil between young palms, coconuts and rubber. Tell us the crop, the area and the country and we will reply with a quotation."))
    body.append(more(B, H, "area"))
    body.append("</div>")
    body.append(dataset_ld(B, url, "Harvested area of tropical plantation crops by country, 1961 to %s" % y,
                           "Harvested area in hectares of oil palm, coconut, natural rubber, cocoa and banana for every producing country, compiled from FAOSTAT.",
                           "Food and Agriculture Organization of the United Nations", "https://www.fao.org/faostat/", "https://creativecommons.org/licenses/by/4.0/",
                           "fao_area.csv", d["pulled"], "1961/%s" % y))
    body.append(faq_ld(qa))
    body.append("""<script>(function(){var c=document.getElementById('pd-crop'),s=document.getElementById('pd-ctry'),p=document.getElementById('pd-plot'),o=document.getElementById('pd-out'),D;
function f(v){return Math.round(v).toLocaleString('en-US')}
function draw(){var cr=D.crops[c.value],ser=cr.countries[s.value];if(!ser)return;var ys=Object.keys(ser).sort(),m=0,i;for(i=0;i<ys.length;i++)m=Math.max(m,ser[ys[i]]);
var pts=ys.map(function(y,i){return (ys.length>1?i*640/(ys.length-1):0).toFixed(1)+','+(194-ser[y]/(m||1)*188).toFixed(1)}).join(' ');
p.innerHTML=`<svg viewBox='0 0 640 200' role=img aria-label='Harvested area by year'><polygon points='-9,209 -9,${pts.split(' ')[0].split(',')[1]} ${pts} 649,${pts.split(' ').pop().split(',')[1]} 649,209' fill=var(--tint) stroke=var(--b) stroke-width=2.5 vector-effect=non-scaling-stroke /></svg>`;
var a=ys[0],b=ys[ys.length-1];document.getElementById('pd-x0').textContent=a+': '+f(ser[a])+' ha';document.getElementById('pd-x1').textContent=b+': '+f(ser[b])+' ha';
o.textContent=s.value+' harvested '+f(ser[b])+' hectares of '+cr.name.toLowerCase()+' in '+b+'. Peak: '+f(m)+' hectares.'+(cr.flags&&cr.flags[s.value]&&b==cr.latest_year?' FAO flag: '+({A:'official',E:'estimated',I:'imputed',X:'external source'}[cr.flags[s.value]]||'none')+'.':'')}
function fill(){var cr=D.crops[c.value],y=cr.latest_year,ns=Object.keys(cr.countries).sort(function(a,b){return (cr.countries[b][y]||0)-(cr.countries[a][y]||0)});
s.innerHTML=ns.map(function(n){return '<option>'+n.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</option>'}).join('');draw()}
fetch('%s').then(function(r){return r.json()}).then(function(j){D=j;c.onchange=fill;s.onchange=draw;fill()}).catch(function(){s.innerHTML='<option>Not available right now</option>'})})();</script>""" % (CDN + "fao_area.json?v=" + d["pulled"].replace("-", "")))
    return H["area"], "".join(body)

def page_prices(brand):
    B, H = BRANDS[brand], handles(brand)
    d = load("prices.json")
    rows = d["rows"]
    url = "%s/pages/%s" % (B["base"], H["prices"])
    last, prev, yago = rows[-1], rows[-2], rows[-13]
    mname = lambda m: "%s %s" % (FULLM[int(m[5:]) - 1], m[:4])
    ser = [("urea", "Urea", "US$ per tonne"), ("dap", "DAP", "US$ per tonne"), ("potash", "Potash (MOP)", "US$ per tonne"),
           ("palm_oil", "Palm oil", "US$ per tonne"), ("coconut_oil", "Coconut oil", "US$ per tonne"), ("rubber_tsr20_kg", "Rubber, TSR20", "US$ per kg")]
    fmt = lambda k, v: ("%.2f" % v) if k.endswith("_kg") else n(v)
    body = [CSS % B, '<div class="pd">']
    body.append('<p class="pd-lead">Urea averaged US$%s a tonne in %s, %s on a year earlier, and palm oil averaged US$%s a tonne (%s). '
                'These are the World Bank\'s monthly world benchmark prices for the inputs and crops that matter most to tropical plantations.</p>'
                % (n(last["urea"]), mname(last["month"]), pct(last["urea"], yago["urea"]), n(last["palm_oil"]), pct(last["palm_oil"], yago["palm_oil"])))
    body.append('<p class="pd-meta">Figures: World Bank Commodity Price Data. Latest month: %s. Updated %s.</p>' % (mname(last["month"]), nice_date(d["pulled"])))
    body.append('<ul class="pd-nav"><li><a href="#%s">%s prices</a></li><li><a href="#crops">Crop prices</a></li><li><a href="#table">Last 12 months</a></li></ul>' % (B["fert"], B["Fert"]))
    body.append('<div class="pd-stats">' + "".join('<div class="pd-stat"><span>%s</span><b>$%s</b><span>%s, %s on year</span></div>'
                % (lab, fmt(k, last[k]), unit, pct(last[k], yago[k])) for k, lab, unit in ser) + "</div>")
    ten = rows[-120:]
    axis = '<div class="pd-axis"><span>%s</span><span>%s</span></div>' % (mname(ten[0]["month"]), mname(ten[-1]["month"]))
    svg, top = lines(ten, ["urea", "dap", "potash"], [B["b"], "#d97706", "#64748b"])
    body.append('<h2 id="%s">%s prices over ten years</h2><p>Urea, DAP and potash in US dollars a tonne. The top of the chart is US$%s.</p>' % (B["fert"], B["Fert"], n(top)))
    body.append('<div class="pd-chart"><ul class="pd-key"><li><svg viewBox="0 0 14 4" width="14" height="4" aria-hidden="true"><rect width="14" height="4" fill="%s"/></svg>Urea</li><li><svg viewBox="0 0 14 4" width="14" height="4" aria-hidden="true"><rect width="14" height="4" fill="#d97706"/></svg>DAP</li><li><svg viewBox="0 0 14 4" width="14" height="4" aria-hidden="true"><rect width="14" height="4" fill="#64748b"/></svg>Potash (MOP)</li></ul>%s%s</div>' % (B["b"], svg, axis))
    hi = max(ten, key=lambda r: r["urea"])
    body.append('<p>Over these ten years urea peaked at US$%s a tonne in %s. A legume cover crop supplies part of a young planting\'s nitrogen from the air, which is why growers watch this line. '
                'The <a href="%s">Nitrogen Fixation Calculator</a> lets you enter the current urea price and see what that nitrogen is worth.</p>' % (n(hi["urea"]), mname(hi["month"]), B["ncalc"]))
    svg, top = lines(ten, ["palm_oil", "coconut_oil"], [B["b"], "#d97706"])
    body.append('<h2 id="crops">Palm oil and coconut oil prices over ten years</h2><p>US dollars a tonne. The top of the chart is US$%s.</p>' % n(top))
    body.append('<div class="pd-chart"><ul class="pd-key"><li><svg viewBox="0 0 14 4" width="14" height="4" aria-hidden="true"><rect width="14" height="4" fill="%s"/></svg>Palm oil</li><li><svg viewBox="0 0 14 4" width="14" height="4" aria-hidden="true"><rect width="14" height="4" fill="#d97706"/></svg>Coconut oil</li></ul>%s%s</div>' % (B["b"], svg, axis))
    trs = ""
    for r in reversed(rows[-12:]):
        trs += "<tr><td>%s %s</td>%s</tr>" % (MONTHS[int(r["month"][5:]) - 1], r["month"][:4],
                                             "".join('<td class="pd-r">%s</td>' % (fmt(k, r[k]) if r[k] is not None else "") for k, _, _ in ser))
    body.append('<h2 id="table">Monthly prices, last 12 months</h2><p>US dollars a tonne, except rubber in US dollars a kilogram. Nominal prices.</p>'
                '<div class="pd-scroll"><table><thead><tr><th>Month</th>%s</tr></thead><tbody>%s</tbody></table></div>'
                % ("".join('<th class="pd-r">%s</th>' % e(lab) for _, lab, _ in ser), trs))
    body.append('<div class="pd-box"><strong>What these prices are.</strong> They are world reference prices at export points, such as urea free on board in the Middle East and palm oil from Malaysia. '
                'They are not farm-gate prices and they are not %s prices. Our products are quoted on request.</div>' % e(B["co"]))
    body.append(credit('World Bank Commodity Price Data (The Pink Sheet), <a href="https://www.worldbank.org/en/research/commodity-markets" rel="noopener">worldbank.org/commodities</a>. Licence: CC BY 4.0.', "prices.csv", d["pulled"]))
    qa = [("What is the current world price of urea?", "Urea averaged US$%s a tonne in %s, %s on a year earlier, according to World Bank Commodity Price Data." % (n(last["urea"]), mname(last["month"]), pct(last["urea"], yago["urea"]))),
          ("What is the current world price of palm oil?", "Palm oil averaged US$%s a tonne in %s, %s on a year earlier, according to World Bank Commodity Price Data." % (n(last["palm_oil"]), mname(last["month"]), pct(last["palm_oil"], yago["palm_oil"]))),
          ("How often are these prices updated?", "The World Bank publishes the series early each month. This page is refreshed after each release.")]
    body.append(faq_html(qa))
    body.append(cta(B, "Cover crops and soil conditioners are planned around input costs. Tell us your crop and area and we will reply with a quotation."))
    body.append(more(B, H, "prices"))
    body.append("</div>")
    body.append(dataset_ld(B, url, "Monthly %s and plantation commodity prices" % B["fert"],
                           "Monthly world benchmark prices for urea, DAP, TSP, potash, palm oil, coconut oil and natural rubber since 1990, compiled from World Bank Commodity Price Data.",
                           "World Bank", "https://www.worldbank.org/en/research/commodity-markets", "https://creativecommons.org/licenses/by/4.0/",
                           "prices.csv", d["pulled"], "1990-01/%s" % last["month"]))
    body.append(faq_ld(qa))
    return H["prices"], "".join(body)

def page_rain(brand):
    B, H = BRANDS[brand], handles(brand)
    d = load("rainfall.json")
    R = d["regions"]
    url = "%s/pages/%s" % (B["base"], H["rain"])
    per = re.search(r"\((.*?)\)", d["period"]).group(1).replace(" - ", " to ")
    wet = max(R, key=lambda r: r["annual_mm"])
    dry = min(R, key=lambda r: r["annual_mm"])
    body = [CSS % B, '<div class="pd">']
    body.append('<p class="pd-lead">Average monthly rainfall for %d plantation regions in %d countries, from NASA\'s POWER climate record (%s). '
                'The wettest point on the list is %s, %s, at %s mm a year. The driest is %s, %s, at %s mm.</p>'
                % (len(R), len(set(r["country"] for r in R)), e(per), e(wet["place"]), e(wet["country"]), n(wet["annual_mm"]), e(dry["place"]), e(dry["country"]), n(dry["annual_mm"])))
    body.append('<p class="pd-meta">Figures: NASA POWER climatology. Updated %s.</p>' % nice_date(d["pulled"]))
    opts = "".join('<option value="%d">%s: %s (%s)</option>' % (i, e(r["country"]), e(r["region"]), e(r["place"])) for i, r in enumerate(R))
    r0 = R[0]
    bars = lambda r: "".join('<rect x="%d" y="%.1f" width="38" height="%.1f" rx="3" fill="var(--b)"/>' % (8 + i * 53, 180 - v / max(max(r["rain_mm"]), 1) * 176, v / max(max(r["rain_mm"]), 1) * 176) for i, v in enumerate(r["rain_mm"]))
    body.append('<h2 id="explore">Monthly rainfall for a region</h2><div class="pd-pick"><label>Region<select id="pd-reg">%s</select></label></div>'
                '<div class="pd-chart"><svg id="pd-bars" viewBox="0 0 640 180" role="img" aria-label="Monthly rainfall bars">%s</svg>'
                '<div class="pd-axis">%s</div><p class="pd-out" id="pd-out" aria-live="polite">%s</p></div>'
                % (opts, bars(r0), "".join("<span>%s</span>" % m[0] for m in MONTHS), ""))
    cur, trs = None, ""
    for r in R:
        mm = r["rain_mm"]
        hi, lo = mm.index(max(mm)), mm.index(min(mm))
        trs += ('<tr><td>%s</td><td>%s <span class="pd-hide">(%s)</span></td><td class="pd-r">%s</td><td class="pd-r">%s, %s</td><td class="pd-r">%s, %s</td><td class="pd-r pd-hide">%d</td><td class="pd-r pd-hide">%s</td></tr>'
                % (e(r["country"]) if r["country"] != cur else "", e(r["region"]), e(r["place"]), n(r["annual_mm"]), MONTHS[hi], n(mm[hi]), MONTHS[lo], n(mm[lo]), sum(1 for v in mm if v < 100), r["temp_c"]))
        cur = r["country"]
    body.append('<h2 id="table">Rainfall by region</h2><p>Millimetres. "Months under 100 mm" counts the months in an average year with less than 100 mm of rain.</p>'
                '<div class="pd-scroll"><table><thead><tr><th>Country</th><th>Region</th><th class="pd-r">Year, mm</th><th class="pd-r">Wettest</th><th class="pd-r">Driest</th><th class="pd-r pd-hide">Months under 100 mm</th><th class="pd-r pd-hide">Mean temp, C</th></tr></thead><tbody>%s</tbody></table></div>' % trs)
    body.append('<div class="pd-box"><strong>How to read this.</strong> The values come from a climate model grid of about 50 km, read at the named town. They describe the average for the district, not a rain gauge on your estate, and hills or coasts nearby can differ a good deal. '
                'Any legume cover needs enough moisture and time to establish, so check local records before fixing a sowing date. The <a href="%s">climate suitability tool</a> gives a species ranking for your site.</div>' % B["climate"])
    body.append(credit('NASA Langley Research Center (LaRC) POWER Project, funded through the NASA Earth Science Directorate Applied Science Program, <a href="https://power.larc.nasa.gov/" rel="noopener">power.larc.nasa.gov</a>. Licence: CC BY 4.0. Climatology period: %s.' % e(per), "rainfall.csv", d["pulled"]))
    qa = [("Which plantation region on this list is the wettest?", "%s in %s, %s, with about %s mm of rain in an average year (NASA POWER, %s)." % (wet["place"], wet["region"], wet["country"], n(wet["annual_mm"]), per)),
          ("How accurate is the rainfall data?", "It is a modelled average on a grid of about 50 km, not a station record. It is reliable for comparing regions and seasons, and less so for a single estate."),
          ("Can you add my region?", "Yes. Send us the nearest town through the contact page and it will be added at the next refresh.")]
    body.append(faq_html(qa))
    body.append(cta(B, "Tell us where the planting is and when the rains start. We will reply with a quotation and the seed quantity for your area."))
    body.append(more(B, H, "rain"))
    body.append("</div>")
    body.append(dataset_ld(B, url, "Average monthly rainfall for tropical plantation regions",
                           "Average monthly and annual rainfall and mean temperature for %d plantation regions in %d countries, compiled from the NASA POWER climatology." % (len(R), len(set(r["country"] for r in R))),
                           "NASA Langley Research Center POWER Project", "https://power.larc.nasa.gov/", "https://creativecommons.org/licenses/by/4.0/", "rainfall.csv", d["pulled"], "2001/2025"))
    body.append(faq_ld(qa))
    compact = [[r["place"], r["region"], r["annual_mm"]] + r["rain_mm"] for r in R]
    body.append("""<script>(function(){var R=%s,M=%s,s=document.getElementById('pd-reg'),g=document.getElementById('pd-bars'),o=document.getElementById('pd-out');
function d(){var r=R[+s.value],v=r.slice(3),m=Math.max.apply(null,v)||1,h='',i,hi=0,lo=0;for(i=0;i<12;i++){var b=v[i]/m*176;h+=`<rect x=${8+i*53} y=${(180-b).toFixed(1)} width=38 height=${b.toFixed(1)} rx=3 fill=var(--b) />`;if(v[i]>v[hi])hi=i;if(v[i]<v[lo])lo=i}
g.innerHTML=h;o.textContent=r[0]+', '+r[1]+': '+r[2].toLocaleString('en-US')+' mm in an average year. Wettest month '+M[hi]+' ('+v[hi]+' mm), driest '+M[lo]+' ('+v[lo]+' mm).'}
s.onchange=d;d()})();</script>""" % (jsq(compact), jsq(FULLM)))
    return H["rain"], "".join(body)

def page_papers(brand):
    B, H = BRANDS[brand], handles(brand)
    d = load("papers.json")
    S = d["species"]
    url = "%s/pages/%s" % (B["base"], H["papers"])
    total = sum(s["total"] for s in S.values())
    body = [CSS % B, '<div class="pd">']
    body.append('<p class="pd-lead">OpenAlex indexes %s journal articles and reviews that name one of the five legume cover crops used in tropical plantations in their title or abstract. '
                'This page lists the newest ones on soils, cover cropping and plantation crops for each species, with a link to every paper.</p>' % n(total))
    body.append('<p class="pd-meta">Figures: OpenAlex. Updated %s.</p>' % nice_date(d["pulled"]))
    order = ["mb", "pj", "cm", "cc", "cp"]
    body.append('<ul class="pd-nav">' + "".join('<li><a href="#%s"><em>%s</em></a></li>' % (k, e(S[k]["name"])) for k in order) + "</ul>")
    body.append('<div class="pd-stats">' + "".join('<div class="pd-stat"><span><em>%s</em></span><b>%s</b><span>indexed papers</span></div>' % (e(S[k]["name"]), n(S[k]["total"])) for k in order) + "</div>")
    for k in order:
        s = S[k]
        also = [t.strip('"') for t in s["search"] if t.strip('"') != s["name"]]
        body.append('<h2 id="%s"><em>%s</em>: %s papers</h2>' % (k, e(s["name"]), n(s["total"])))
        if also:
            body.append('<p>The search also covers the names %s, which the literature uses for the same plant.</p>' % " and ".join("<em>%s</em>" % e(a) for a in also))
        if k == "pj" and B["pj"]:
            body.append('<p><em>Pueraria javanica</em> is the tropical plantation cover crop. It is not <em>Pueraria montana</em>, the invasive kudzu vine. <a href="%s">See the difference</a>.</p>' % B["pj"])
        lis = ""
        for w in s["works"][:6]:
            bits = [str(w["year"])]
            if w["journal"]:
                bits.append(e(w["journal"]))
            if w["cited"]:
                bits.append("cited %d times" % w["cited"])
            if w["oa"]:
                bits.append("open access")
            t = w["title"]
            t = t if len(t) <= 150 else t[:147].rsplit(" ", 1)[0] + "..."
            lis += '<li><a href="%s" rel="noopener nofollow">%s</a><span>%s</span></li>' % (e(w["doi"]), e(t), ", ".join(bits))
        body.append('<ul class="pd-list">%s</ul>' % lis)
    body.append('<div class="pd-box"><strong>How to use this list.</strong> It is a reading list, not an endorsement. The counts cover every indexed article that names the species. The lists keep the articles whose titles concern soils, cover cropping or plantation crops, and leave out animal feed, pharmacology and materials research. A paper is picked by the words in its title, so some entries mention a species only in passing. '
                'The figures we quote elsewhere on this site are checked against the paper they come from before they are published.</div>')
    body.append(credit('OpenAlex, <a href="https://openalex.org/" rel="noopener">openalex.org</a>, an open index of scholarly works. Licence: CC0. The full file lists up to 60 of the newest selected papers for each species.', "papers.csv", d["pulled"]))
    mx = max(order, key=lambda k: S[k]["total"])
    qa = [("Which legume cover crop has the most published research?", "%s, with %s journal articles and reviews indexed by OpenAlex that name it in the title or abstract." % (S[mx]["name"], n(S[mx]["total"]))),
          ("How many papers are there on Mucuna bracteata?", "OpenAlex indexes %s journal articles and reviews that name Mucuna bracteata in the title or abstract." % n(S["mb"]["total"])),
          ("How is the list kept current?", "A scheduled job queries OpenAlex each month and adds any newly indexed articles.")]
    body.append(faq_html(qa))
    body.append(cta(B, "We supply seed of all five species, germination- and purity-tested to ISTA and AOSA methods. Tell us the species and area and we will reply with a quotation."))
    body.append(more(B, H, "papers"))
    body.append("</div>")
    body.append(dataset_ld(B, url, "Research index for tropical legume cover crops",
                           "Recent journal articles and reviews on Mucuna bracteata, Pueraria javanica, Calopogonium mucunoides, Calopogonium caeruleum and Centrosema pubescens, compiled from OpenAlex.",
                           "OpenAlex", "https://openalex.org/", "https://creativecommons.org/publicdomain/zero/1.0/", "papers.csv", d["pulled"], "../%s" % d["pulled"][:4]))
    body.append(faq_ld(qa))
    return H["papers"], "".join(body)

def page_hub(brand):
    B, H = BRANDS[brand], handles(brand)
    a, p, r, s = load("fao_area.json"), load("prices.json"), load("rainfall.json"), load("papers.json")
    url = "%s/pages/%s" % (B["base"], H["hub"])
    op = a["crops"]["oil-palm"]
    last = p["rows"][-1]
    cards = [("area", "Plantation area by country", "%s million hectares of oil palm were harvested worldwide in %s. Five crops, every producing country, 1961 to %s." % ("%.1f" % (op["world"][op["latest_year"]] / 1e6), op["latest_year"], op["latest_year"]), "FAOSTAT"),
             ("prices", "%s and commodity prices" % B["Fert"], "Urea averaged US$%s a tonne in %s %s. Monthly urea, DAP, potash, palm oil, coconut oil and rubber." % (n(last["urea"]), FULLM[int(last["month"][5:]) - 1], last["month"][:4]), "World Bank"),
             ("rain", "Tropical rainfall by region", "Average monthly rainfall for %d plantation regions in %d countries." % (len(r["regions"]), len(set(x["country"] for x in r["regions"]))), "NASA POWER"),
             ("papers", "Cover crop research index", "%s indexed papers on the five legume cover crops, newest first." % n(sum(x["total"] for x in s["species"].values())), "OpenAlex")]
    body = [CSS % B, '<div class="pd">']
    body.append('<p class="pd-lead">Open figures for people who plan and manage tropical plantations: crop area, input and crop prices, rainfall and published research. '
                'Every number comes from a public source, carries its credit and is refreshed on a schedule.</p>')
    body.append('<div class="pd-cards">' + "".join('<div class="pd-card"><h3>%s</h3><p>%s</p><p class="pd-meta">Source: %s</p><a class="pd-btn" href="/pages/%s">Open</a></div>' % (e(t), e(dsc), src, H[k]) for k, t, dsc, src in cards) + "</div>")
    body.append('<h2>Where the figures come from</h2><div class="pd-scroll"><table><thead><tr><th>Page</th><th>Source</th><th>Licence</th><th class="pd-hide">Refreshed</th></tr></thead><tbody>'
                '<tr><td>Plantation area</td><td><a href="https://www.fao.org/faostat/en/#data/QCL" rel="noopener">FAOSTAT</a>, Food and Agriculture Organization of the United Nations</td><td>CC BY 4.0</td><td class="pd-hide">Yearly</td></tr>'
                '<tr><td>Prices</td><td><a href="https://www.worldbank.org/en/research/commodity-markets" rel="noopener">World Bank Commodity Price Data</a></td><td>CC BY 4.0</td><td class="pd-hide">Monthly</td></tr>'
                '<tr><td>Rainfall</td><td><a href="https://power.larc.nasa.gov/" rel="noopener">NASA POWER</a>, Langley Research Center</td><td>CC BY 4.0</td><td class="pd-hide">Yearly</td></tr>'
                '<tr><td>Research index</td><td><a href="https://openalex.org/" rel="noopener">OpenAlex</a></td><td>CC0</td><td class="pd-hide">Monthly</td></tr></tbody></table></div>')
    body.append('<p>The cleaned tables and the script that collects them are public at <a href="%s" rel="noopener">github.com/%s</a>. You may reuse them under the same licences, with credit to the original source.</p>' % (GH, REPO))
    body.append('<h2>Planning tools</h2><p>The data pages sit beside our free calculators: the <a href="%s">Nitrogen Fixation Calculator</a>, the <a href="%s">Soil Erosion Calculator</a> and the <a href="%s">climate suitability tool</a>. <a href="%s">See all tools</a>.</p>' % (B["ncalc"], B["ecalc"], B["climate"], B["tools"]))
    body.append(cta(B, "We supply legume cover crop seed for oil palm, coconut and rubber plantings. Tell us the crop, the area and the country and we will reply with a quotation."))
    body.append("</div>")
    body.append(jsonld({"@context": "https://schema.org", "@type": "DataCatalog", "name": "Tropical plantation data", "url": url,
                        "description": "Open data on tropical plantation crops compiled from FAOSTAT, the World Bank, NASA POWER and OpenAlex.",
                        "publisher": {"@type": "Organization", "name": B["co"], "url": B["base"]}, "dateModified": max(a["pulled"], p["pulled"], r["pulled"], s["pulled"]),
                        "dataset": [{"@type": "Dataset", "name": t, "url": "%s/pages/%s" % (B["base"], H[k])} for k, t, _, _ in cards]}))
    return H["hub"], "".join(body)

NAMES = ["pd-barcell", "pd-scroll", "pd-stats", "pd-cards", "pd-btn2", "pd-chart", "pd-lead", "pd-meta", "pd-stat", "pd-card", "pd-axis",
         "pd-pick", "pd-list", "pd-hide", "pd-nav", "pd-key", "pd-box", "pd-btn", "pd-cta", "pd-bar", "pd-r"]

def jsq(obj):
    """JSON as a JavaScript literal with single quotes, so the page body carries no double quotes outside JSON-LD."""
    t = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    assert "'" not in t and "\\" not in t, "quote in data"
    return t.replace('"', "'")

def themefit(body):
    """Mark buttons and jump links with the hook the store themes use to leave buttons alone."""
    body = re.sub(r'<a class="(pd-btn2?)"', r'<a class="\1" data-cp-btn', body)
    def nav(m):
        return m.group(0).replace("<a href=", "<a data-cp-btn href=")
    return re.sub(r'<ul class="pd-nav">.*?</ul>', nav, body, flags=re.S)

def transit(body):
    """One line, no backslashes, double quotes only inside JSON-LD. Keeps the body safe to pass through any API client."""
    parts = re.split(r"(<script[^>]*>.*?</script>)", body, flags=re.S)
    out = []
    for part in parts:
        if part.startswith("<script type=\"application/ld+json\">"):
            inner = part[len('<script type="application/ld+json">'):-len("</script>")]
            assert "</" not in inner
            part = "<script type='application/ld+json'>" + inner + "</script>"
        elif part.startswith("<script"):
            part = part.replace("\n", "")
            assert '"' not in part, "double quote in script"
        else:
            part = re.sub(r'=\"([^\"\']*)\"', r"='\1'", part)
            part = part.replace('"', "&quot;").replace("\n", "")
        out.append(part)
    body = "".join(out)
    assert "\\" not in body and "\n" not in body
    return body

def shrink(body):
    """Minify the style block and shorten class names. Ids used by the scripts are left alone."""
    def css(m):
        c = re.sub(r"\s*([{};:,])\s*", r"\1", m.group(1))
        return "<style>" + c.replace(";}", "}").strip() + "</style>"
    body = re.sub(r"<style>(.*?)</style>", css, body, flags=re.S)
    for i, nm in enumerate(NAMES):
        short = "q" + chr(97 + i)
        body = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(nm), short, body)
    return body

US = [("Licence", "License"), ("licence", "license"), ("a tonne", "a metric ton"), ("per tonne", "per metric ton"),
      ("Millimetres", "Millimeters"), ("millimetres", "millimeters"), ("modelled", "modeled"), ("kilogram", "kilogram")]

def american(body):
    for a, b in US:
        body = body.replace(a, b)
    return body

META = {
    "hub": ("Tropical Plantation Data", "Tropical Plantation Data: Area, Prices, Rainfall, Research", "Open data for tropical plantations: crop area by country, {fert} and commodity prices, rainfall by region and a cover crop research index. Sourced and credited."),
    "area": ("Plantation Area by Country", "Oil Palm, Coconut and Rubber Area by Country (FAOSTAT)", "Harvested area of oil palm, coconut, rubber, cocoa and banana for every producing country, 1961 to the latest year. FAOSTAT figures with a country lookup."),
    "prices": ("{Fert} and Commodity Prices", "Urea, {Fert} and Palm Oil Prices by Month (World Bank)", "Monthly world prices for urea, DAP, potash, palm oil, coconut oil and rubber, with ten-year charts. World Bank Commodity Price Data, refreshed monthly."),
    "rain": ("Tropical Rainfall by Region", "Monthly Rainfall for Tropical Plantation Regions (NASA POWER)", "Average monthly and annual rainfall for plantation regions in Southeast Asia, South Asia, Africa and Latin America. NASA POWER climatology."),
    "papers": ("Cover Crop Research Index", "Cover Crop Research Index: Mucuna, Pueraria, Calopogonium, Centrosema", "The newest journal articles on Mucuna bracteata, Pueraria javanica, Calopogonium and Centrosema cover crops, with links to each paper. From OpenAlex."),
}

if __name__ == "__main__":
    manifest = {}
    for brand in BRANDS:
        out = os.path.join(HERE, "site", brand)
        os.makedirs(out, exist_ok=True)
        H = handles(brand)
        manifest[brand] = {}
        for key, fn in (("hub", page_hub), ("area", page_area), ("prices", page_prices), ("rain", page_rain), ("papers", page_papers)):
            handle, body = fn(brand)
            body = shrink(themefit(body))
            if brand == "kudzu":
                body = american(body)
            body = transit(body)
            bad = [c for c in ("—", "–") if c in body]
            assert not bad, "dash found in %s %s" % (brand, key)
            with open(os.path.join(out, handle + ".html"), "w", encoding="utf-8") as f:
                f.write(body)
            t, st, sd = [x.replace("{fert}", BRANDS[brand]["fert"]).replace("{Fert}", BRANDS[brand]["Fert"]) for x in META[key]]
            manifest[brand][key] = {"handle": handle, "title": t, "seo_title": st, "seo_description": sd, "bytes": len(body.encode("utf-8"))}
    with open(os.path.join(HERE, "site", "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    print(json.dumps({b: {k: v["bytes"] for k, v in m.items()} for b, m in manifest.items()}))
