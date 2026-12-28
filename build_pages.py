#!/usr/bin/env python3
"""Turn data/*.json into ready page bodies for both stores: site/<brand>/<handle>.html

Each body is plain HTML with its own scoped CSS, so search engines and AI crawlers
read the figures without running scripts. Scripts only add the pickers.
"""
import datetime, functools, html, json, math, os, re, unicodedata
import languages

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "Rilipinoy/tropical-plantation-data"
RAW = "https://raw.githubusercontent.com/%s/main/data/" % REPO
CDN = "https://cdn.jsdelivr.net/gh/%s@main/data/" % REPO
# gj() in the page scripts: when jsDelivr refuses a file (28 Dec 2026: robot checks, 403, on part of the requests), the same file is asked for at GitHub itself (RAW).
GH = "https://github.com/%s" % REPO
EMB = "https://cdn.jsdelivr.net/gh/%s@main/site/embed/" % REPO
EMBEDS = []  # (brand, page key, file name, English SVG) filled by the page builders, written by main

BRANDS = {
    "kudzu": dict(co="Kudzu Seeds Trading", base="https://www.kudzuseeds.com", b="#1b4332", a="#f59e0b", at="#0f172a", fb="#f59e0b", ft="#0f172a", name="kudzu",
                  soft="#faf7f2", tint="#eef5f0", fert="fertilizer", Fert="Fertilizer", contact="/pages/contact",
                  seeds="/collections/all", tools="/pages/tools", ncalc="/pages/nitrogen-fixation-calculator",
                  ecalc="/pages/soil-erosion-calculator", climate="/pages/climate-suitability-checker",
                  pj="/pages/pueraria-javanica-vs-invasive-kudzu", cta="Request a quote", home="PH", homefao="Philippines"),
    "chemiseed": dict(co="Chemiseed Sdn. Bhd.", base="https://chemiseed.com", b="#0f4c3a", a="#10b981", at="#ffffff", fb="#0f4c3a", ft="#ffffff", name="chemiseed",
                      soft="#f7fafc", tint="#f0f7f4", fert="fertiliser", Fert="Fertiliser", contact="/pages/contact-us",
                      seeds="/collections/cover-crop-seeds", tools="/pages/tools", ncalc="/pages/nitrogen-fixation-calculator",
                      ecalc="/pages/soil-erosion-calculator", climate="/pages/climate-suitability-calculator",
                      pj="", cta="Request a quote", home="MY", homefao="Malaysia"),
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
.pd{container:pd/inline-size;--b:%(b)s;--a:%(a)s;--at:%(at)s;--fb:%(fb)s;--ft:%(ft)s;--ink:#0f172a;--mut:#475569;--line:#e2e8f0;--soft:%(soft)s;--tint:%(tint)s;color:var(--ink);font-size:17px;line-height:1.6;max-width:1120px;margin:0 auto;text-align:left}
.pd *{box-sizing:border-box}
.pd p{margin:0 0 16px}
.pd h2{font-size:clamp(22px,3.2vw,28px);line-height:1.25;color:var(--b);margin:44px 0 12px;scroll-margin-top:90px}
.pd h3{font-size:19px;line-height:1.3;color:var(--ink);margin:24px 0 6px}
.pd a{color:var(--b);text-decoration:underline;text-underline-offset:2px}
.pd .pd-lead{font-size:clamp(18px,2.4vw,21px);line-height:1.5}
.pd .pd-meta{font-size:16px;color:var(--mut)}
.pd .pd-nav{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0;padding:0;list-style:none}
.pd .pd-nav a{display:flex;align-items:center;min-height:44px;padding:8px 16px;border:1px solid var(--b);border-radius:999px;text-decoration:none;font-weight:600;font-size:16px}
.pd .pd-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:20px 0}
.pd .pd-stat{background:var(--tint);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.pd .pd-stat b{display:block;font-size:26px;line-height:1.2;color:var(--b)}
.pd .pd-stat span{display:block;font-size:16px;color:var(--mut)}
.pd .pd-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--line);border-radius:12px;margin:14px 0}
.pd table{width:100%%;border-collapse:collapse;font-size:16px;margin:0}
.pd th{background:var(--b);color:#fff;text-align:left;padding:11px 12px;font-weight:600;white-space:nowrap}
.pd td{padding:10px 12px;border-top:1px solid var(--line);vertical-align:middle}
.pd tr:nth-child(even) td{background:var(--soft)}
.pd .pd-r{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.pd .pd-bar{display:block;height:10px;border-radius:2px;background:var(--b);min-width:2px}
.pd .pd-barcell{width:28%%;min-width:90px}
.pd svg{display:block;width:100%%;height:auto}
.pd .pd-chart{border:1px solid var(--line);border-radius:12px;padding:14px;margin:14px 0;background:#fff}
.pd .pd-axis{display:flex;justify-content:space-between;font-size:16px;color:var(--mut);margin-top:4px}
.pd .pd-key{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:16px;margin:0 0 8px;padding:0;list-style:none}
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
.pd .pd-list li{padding:2px 0 12px;border-top:1px solid var(--line)}
.pd .pd-list li span{display:block;font-size:16px;color:var(--mut)}
.pd .pd-list a{display:block;padding:11px 0 9px;font-weight:600}
@media(max-width:600px){.pd{font-size:16px}.pd th,.pd td{padding:9px 10px}.pd .pd-hide{display:none}.pd .pd-stat b{font-size:22px}}
.pd p.pd-lead{font-size:clamp(20px,2.6vw,24px)!important}.pd p.pd-meta{font-size:16px!important}.pd p.pd-out{font-size:17px!important}.pd .pd-card p,.pd .pd-box,.pd .pd-box p{font-size:16px!important}
[data-cp-body]:has(>.pd){max-width:none!important}.pd>p{max-width:72ch}.pd.pd .pd-card.pd-card h3{margin-top:0!important}.pd.pd .pd-cta.pd-cta h2{margin:0 0 8px!important;color:#fff!important}.pd.pd .pd-cta.pd-cta p{color:#fff!important}
.pd.pd.pd table td,.pd.pd.pd table th{min-width:0}@media(max-width:600px){.pd.pd.pd table td,.pd.pd.pd table th{padding:10px 8px!important}}
.pd .pd-key svg{display:inline-block;width:14px;height:4px;margin-right:6px;vertical-align:middle}
.pd [hidden]{display:none!important}
.pd .pd-find{background:var(--tint);border:1px solid var(--line);border-radius:14px;padding:16px;margin:20px 0}
.pd .pd-cb{position:relative;margin-top:6px}
.pd .pd-cb input{display:block;width:100%%;min-height:52px;margin:0;padding:10px 52px 10px 14px;font-size:18px;line-height:1.3;border:2px solid var(--b);border-radius:10px;background:#fff;color:var(--ink);box-shadow:none}
.pd .pd-cb input:focus{outline:3px solid var(--a);outline-offset:2px}
.pd .pd-x{position:absolute;right:4px;top:4px;display:flex;align-items:center;justify-content:center;width:44px;height:44px;min-height:0;margin:0;padding:0;border:0;border-radius:8px;background:none;color:var(--mut);cursor:pointer}
.pd .pd-x svg{width:16px;height:16px}
.pd.pd .pd-lb{position:absolute;z-index:40;left:0;right:0;top:100%%;margin:4px 0 0!important;padding:4px!important;list-style:none;background:#fff;border:1px solid #94a3b8;border-radius:10px;box-shadow:0 8px 24px rgba(15,23,42,.18);max-height:336px;overflow-y:auto}
.pd.pd .pd-lb li{display:flex;flex-direction:column;justify-content:center;min-height:48px;margin:0!important;padding:6px 12px!important;border-radius:8px;cursor:pointer;font-size:17px;font-weight:600;line-height:1.3}
.pd .pd-lb li span{font-size:16px;font-weight:400;color:var(--mut)}
.pd .pd-lb li[aria-selected=true],.pd .pd-lb li:hover{background:var(--tint);box-shadow:inset 0 0 0 2px var(--b)}
.pd p.pd-hint{font-size:16px!important;color:var(--mut);margin:8px 0 0;min-height:24px}
.pd .pd-res{border:1px solid var(--line);border-radius:14px;padding:18px;margin:20px 0;background:#fff;scroll-margin-top:96px}
.pd.pd .pd-res.pd-res h3{margin:0 0 8px!important;color:var(--b);font-size:22px}
.pd .pd-res .pd-chart,.pd .pd-res .pd-scroll{margin:12px 0}
.pd.pd .pd-chips{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 12px!important;padding:0!important;list-style:none}
.pd.pd .pd-chips li{margin:0!important;padding:0!important}
.pd .pd-chip{display:inline-flex;align-items:center;min-height:48px;margin:0;padding:8px 14px;border:1px solid var(--b);border-radius:999px;background:transparent;color:var(--b);font:inherit;font-size:16px;font-weight:600;line-height:1.2;white-space:nowrap;cursor:pointer}
.pd .pd-chip[aria-pressed=true]{box-shadow:inset 0 0 0 2px var(--b);font-weight:700;color:var(--ink)}
.pd details{border:1px solid var(--line);border-radius:12px;margin:8px 0;background:#fff;scroll-margin-top:96px}
.pd summary{position:relative;display:flex;flex-wrap:wrap;align-items:center;gap:2px 12px;min-height:52px;padding:10px 48px 10px 16px;font-weight:700;cursor:pointer;list-style:none}
.pd summary::-webkit-details-marker{display:none}
.pd summary::after{content:'';position:absolute;right:20px;top:50%%;width:10px;height:10px;margin-top:-8px;border-right:2px solid var(--b);border-bottom:2px solid var(--b);transform:rotate(45deg)}
.pd details[open]>summary::after{transform:rotate(-135deg);margin-top:-2px}
.pd summary span{font-weight:400;font-size:16px;color:var(--mut)}
.pd details>.pd-scroll{border:0;border-top:1px solid var(--line);border-radius:0 0 12px 12px;margin:0}
.pd .pd-pt td:nth-child(n+2),.pd .pd-pt th:nth-child(n+2){text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.pd .pd-pt td span{display:block;font-size:16px;color:var(--mut);white-space:normal}
.pd td .pd-n{display:inline-block;min-width:2em;color:var(--mut);font-variant-numeric:tabular-nums}
.pd th button{all:unset;display:inline-flex;align-items:center;gap:6px;min-height:28px;cursor:pointer}
.pd th button::after{content:'';border:4px solid transparent;border-top-color:currentColor;margin-top:4px;opacity:.55}
.pd th[aria-sort=descending] button::after{opacity:1}
.pd th[aria-sort=ascending] button::after{border-top-color:transparent;border-bottom-color:currentColor;margin-top:-4px;opacity:1}
.pd th button:focus-visible{outline:2px solid #fff;outline-offset:3px}
.pd p.pd-swipe{display:none;font-size:16px!important;color:var(--mut);margin:0 0 4px}
.pd.pd .pd-ctry{columns:4 150px;column-gap:20px;margin:0!important;padding:4px 16px 12px!important;list-style:none}
.pd.pd .pd-ctry li{margin:0!important;padding:0!important;break-inside:avoid}
.pd .pd-ctry a{display:flex;align-items:center;min-height:44px}
@media(max-width:599px){.pd .pd-nav{flex-wrap:nowrap;overflow-x:auto;margin-right:-12px;padding:0 12px 4px 0;scrollbar-width:none}.pd .pd-nav a{white-space:nowrap}.pd .pd-stats{grid-template-columns:1fr 1fr}.pd td:first-child{white-space:normal}
.pd .pd-lock td:first-child,.pd .pd-lock th:first-child{position:sticky;left:0;z-index:1}.pd.pd.pd .pd-lock td:first-child{background:#fff!important;box-shadow:1px 0 0 var(--line)}.pd.pd th,.pd.pd .pd-pt th{white-space:normal}
.pd .pd-pl td:nth-child(3),.pd .pd-pl th:nth-child(3),.pd .pd-pl td:nth-child(4),.pd .pd-pl th:nth-child(4),.pd .pd-pl td:nth-child(6),.pd .pd-pl th:nth-child(6){display:none}
.pd p.pd-swipe{display:block}.pd .pd-wide{display:none}.pd .pd-find,.pd .pd-res{padding:14px}.pd.pd .pd-res .pd-chips{flex-wrap:nowrap;overflow-x:auto;margin-right:-14px!important;padding:0 14px 6px 0!important}}
@media(min-width:600px){.pd .pd-res2{display:grid;grid-template-columns:5fr 6fr;gap:20px;align-items:start}.pd .pd-res2>:first-child{order:2}.pd .pd-res2 .pd-chart{margin:0}}
@container pd (max-width:699px){.pd .pd-wide{display:none}}
@container pd (max-width:759px){.pd .pd-pl td:nth-child(6),.pd .pd-pl th:nth-child(6){display:none}}
@container pd (min-width:960px){.pd .pd-band{display:grid;grid-template-columns:280px minmax(0,1fr);gap:24px;align-items:start;margin:20px 0}.pd .pd-band .pd-find,.pd .pd-band .pd-res{margin:0}}
@media(hover:hover) and (pointer:fine){.pd tbody tr:hover td{background:var(--tint)}.pd.pd.pd .pd-pt td,.pd.pd.pd .pd-sort td{padding-top:7px!important;padding-bottom:7px!important}}
.pd .pd-qf{border:1px solid var(--line);border-top:4px solid var(--b);border-radius:14px;padding:22px;margin:40px 0 8px;background:#fff;scroll-margin-top:96px}
.pd.pd .pd-qf.pd-qf h2{margin:0 0 8px!important}
.pd .pd-qf form{margin:18px 0 0;padding:0}
.pd .pd-fg{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%%,230px),1fr));gap:0 16px;align-items:end}
.pd .pd-fr{margin:0 0 16px;min-width:0}
.pd .pd-qf label{display:block;margin:0 0 6px;font-weight:600;font-size:16px;line-height:1.4;color:var(--ink)}
.pd .pd-fh{display:block;font-weight:400;color:var(--mut);font-size:16px}
.pd .pd-req{color:#b42318;font-weight:700}
.pd .pd-qf input[type=text],.pd .pd-qf input[type=email],.pd .pd-qf input[type=tel],.pd .pd-qf select,.pd .pd-qf textarea{display:block;width:100%%;max-width:100%%;min-height:48px;margin:0;padding:12px 14px;border:1px solid #94a3b8;border-radius:8px;font:inherit;font-size:16px;line-height:1.4;color:var(--ink);background-color:#fff;box-shadow:none}
.pd .pd-qf textarea{min-height:120px!important;resize:vertical}
.pd .pd-qf input:focus-visible,.pd .pd-qf select:focus-visible,.pd .pd-qf textarea:focus-visible,.pd .pd-qf button:focus-visible{outline:3px solid var(--b);outline-offset:2px}
.pd .pd-qf .iti{display:block;width:100%%}
.pd .pd-opt{display:flex;gap:10px;align-items:flex-start;margin:4px 0 18px}
.pd .pd-qf .pd-opt input{width:22px;height:22px;min-width:22px;min-height:22px;margin:2px 0 0;padding:0;flex:0 0 auto;accent-color:var(--b)}
.pd .pd-qf .pd-opt label{font-weight:400;color:var(--mut);margin:0;line-height:1.5}
.pd .pd-qf button[type=submit]{display:inline-flex;align-items:center;justify-content:center;min-height:52px!important;margin:0;padding:12px 32px;border:0;border-radius:8px;background:var(--fb);color:var(--ft);font:inherit;font-size:17px;font-weight:700;cursor:pointer}
.pd p.pd-fn{font-size:16px!important;color:var(--mut);margin:14px 0 0}
.pd .pd-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.pd .pd-ok{border:1px solid var(--b);border-left:6px solid var(--a);border-radius:8px;background:var(--tint);padding:16px 18px;margin:12px 0 0;font-size:17px}
.pd .pd-ok strong{display:block;font-size:19px;margin:0 0 4px}
@media(max-width:599px){.pd .pd-qf{padding:16px}.pd .pd-qf button[type=submit]{width:100%%}}
.pd .pd-cite{margin:28px 0}
.pd.pd .pd-cite.pd-cite h2{margin:0 0 8px!important;font-size:clamp(20px,2.6vw,24px)}
.pd.pd .pd-cite p.pd-ref{background:#fff;border:1px solid var(--line);border-radius:8px;padding:12px 14px;margin:8px 0 12px;font-size:16px!important;line-height:1.5;overflow-wrap:anywhere}
.pd.pd .pd-cite p.pd-cact{margin:0}
.pd .pd-copy{display:inline-flex;align-items:center;justify-content:center;min-height:48px!important;min-width:44px;margin:0;padding:10px 20px;border:2px solid var(--b);border-radius:8px;background:#fff;color:var(--b);font:inherit;font-size:16px;font-weight:700;line-height:1.2;cursor:pointer}
.pd .pd-copy:hover{background:var(--tint)}
.pd .pd-copy:focus-visible{outline:3px solid var(--a);outline-offset:2px}
@media(max-width:599px){.pd .pd-copy{width:100%%}}
.pd .pd-emb{margin:8px 0 28px}
.pd.pd .pd-emb>div{border-top:1px solid var(--line);margin:0 16px;padding:14px 0 16px!important}
.pd.pd details>summary{margin:0 44px 0 16px}
.pd.pd details>summary::after{right:-26px}
.pd.pd .pd-emb p{margin:0 0 12px}
.pd .pd-embimg{display:block;width:100%%;max-width:640px;height:auto;margin:0 0 12px;border:1px solid var(--line);border-radius:8px;background:#fff}%(pcss)s
.pd.pd .pd-emb textarea{display:block;width:100%%;max-width:100%%;box-sizing:border-box;min-height:120px;margin:0 0 12px;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:#fff;color:#0f172a;font:16px/1.45 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;resize:vertical;overflow-wrap:anywhere;box-shadow:none}
.pd.pd .pd-emb textarea:focus-visible{outline:3px solid var(--a);outline-offset:2px}
</style>"""

def jsonld(obj):
    return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False, separators=(",", ":"))

# Source and licence of each dataset, for the entries listed in the hub's DataCatalog.
# Google reports a Dataset without a description as invalid, and asks for creator and license.
CAT_SRC = {"area": ("Food and Agriculture Organization of the United Nations", "https://www.fao.org/faostat/", "https://creativecommons.org/licenses/by/4.0/"),
           "prices": ("World Bank", "https://www.worldbank.org/en/research/commodity-markets", "https://creativecommons.org/licenses/by/4.0/"),
           "rain": ("NASA Langley Research Center POWER Project", "https://power.larc.nasa.gov/", "https://creativecommons.org/licenses/by/4.0/"),
           "papers": ("OpenAlex", "https://openalex.org/", "https://creativecommons.org/publicdomain/zero/1.0/")}


def dataset_ld(B, url, name, desc, src_name, src_url, licence_url, csv, pulled, coverage, based=None):
    return jsonld({"isBasedOn": based or [src_url], "@context": "https://schema.org", "@type": "Dataset", "name": name, "description": desc, "url": url,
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

# ------------------------------------------------------------------ quote form on every data page
# Built like the stores' own contact forms: posts to /contact, same field names, same hidden tracking fields, a honeypot field,
# and the same success handling. The themes add the supplier note to the first form in a page body by themselves, so it is not repeated here.
COUNTRIES = ("Malaysia|Indonesia|Philippines|Thailand|Vietnam|Myanmar|Cambodia|Laos|Brunei|Singapore|Timor-Leste|Papua New Guinea|Solomon Islands|Fiji|Vanuatu|Samoa|Tonga|New Caledonia|Australia|New Zealand|"
             "India|Sri Lanka|Bangladesh|Pakistan|Nepal|Bhutan|Maldives|Afghanistan|China|Hong Kong SAR|Taiwan|Japan|South Korea|Mongolia|Macao SAR|United Arab Emirates|Saudi Arabia|Oman|Qatar|Kuwait|Bahrain|Yemen|"
             "Iraq|Iran|Jordan|Lebanon|Syria|Israel|Palestine|Türkiye|Egypt|Libya|Tunisia|Algeria|Morocco|Sudan|Nigeria|Ghana|Côte d'Ivoire|Senegal|Mali|Burkina Faso|Niger|Guinea|Guinea-Bissau|Sierra Leone|Liberia|"
             "Togo|Benin|The Gambia|Cabo Verde|Mauritania|Cameroon|Gabon|Republic of the Congo|Democratic Republic of the Congo|Central African Republic|Chad|Equatorial Guinea|São Tomé and Príncipe|Kenya|Tanzania|"
             "Uganda|Rwanda|Burundi|Ethiopia|Eritrea|Djibouti|Somalia|South Sudan|Madagascar|Mauritius|Seychelles|Comoros|South Africa|Namibia|Botswana|Zimbabwe|Zambia|Malawi|Mozambique|Angola|Lesotho|Eswatini|"
             "Mexico|Guatemala|Belize|Honduras|El Salvador|Nicaragua|Costa Rica|Panama|Colombia|Venezuela|Ecuador|Peru|Bolivia|Brazil|Paraguay|Uruguay|Argentina|Chile|Guyana|Suriname|Cuba|Dominican Republic|Haiti|"
             "Jamaica|Trinidad and Tobago|Puerto Rico|Barbados|Bahamas|Antigua and Barbuda|Dominica|Grenada|Saint Lucia|Saint Kitts and Nevis|Saint Vincent and the Grenadines|United Kingdom|Ireland|France|Germany|"
             "Netherlands|Belgium|Luxembourg|Spain|Portugal|Italy|Switzerland|Austria|Denmark|Sweden|Norway|Finland|Iceland|Poland|Czechia|Slovakia|Hungary|Romania|Bulgaria|Greece|Croatia|Slovenia|Serbia|"
             "Bosnia and Herzegovina|Montenegro|North Macedonia|Albania|Kosovo|Estonia|Latvia|Lithuania|Ukraine|Moldova|Belarus|Russia|Georgia|Armenia|Azerbaijan|Cyprus|Malta|Kazakhstan|Uzbekistan|Turkmenistan|"
             "Kyrgyzstan|Tajikistan|United States|Canada").split("|")
QF = {
    "kudzu": dict(home="Philippines", r1="KZROUTEPH", r2="KZROUTEEXPORT", blank="1", gt="0", cls="", name_l="Your name", company_l="Company or estate",
                  phone_h="Include your country code", pick="Please choose", qty="area_or_quantity", qty_l="Area (ha) or quantity", qty_h="For example 120 ha, 40 bags or 200 lures",
                  msg_l="Your message", msg_h="Crop, planting date and soil type all help us answer properly.",
                  optin='Send me occasional agronomy updates from Kudzu Seeds Trading. Optional, we will answer your inquiry either way. See our <a href="/pages/privacy-policy">privacy policy</a>.',
                  btn="Send inquiry", note='We reply within one business day (Philippine time). We use what you send here only to answer your inquiry. We do not sell it. To see who handles it for us, read our <a href="/pages/privacy-policy">privacy policy</a>.',
                  ok_h="Thank you, your request is in.", ok_t='We reply within one business day (Philippine time). For anything urgent, message us on <a href="https://wa.me/60172374058">WhatsApp</a>.',
                  products=["mucuna-bracteata-mb=Mucuna bracteata (MB)", "pueraria-javanica-pj=Pueraria javanica (PJ)", "calopogonium-mucunoides-cm=Calopogonium mucunoides (CM)",
                            "calopogonium-caeruleum-cc=Calopogonium caeruleum (CC)", "centrosema-pubescens-cp=Centrosema pubescens (CP)", "soilboost-ea=SoilBoost EA soil conditioner",
                            "hyacinth-plus=Hyacinth Plus", "kudzu-rb-lure=Kudzu RB Lure (rhinoceros beetle pheromone lure)", "oil-palm-harvesting-pole=Oil palm harvesting pole",
                            "eggplant-long-purple-seeds=Eggplant Long Purple seeds", "squash-extra-maligat-seeds=Squash Extra Maligat seeds", "okra-smooth-green-seeds=Okra Smooth Green seeds",
                            "pechay-black-behi-seeds=Pechay Black Behi seeds", "pole-sitao-super-green-xl-seeds=Pole Sitao Super Green XL seeds", "coconet=Coconet (coco coir net)", "other=Other / not sure"]),
    "chemiseed": dict(home="Malaysia", r1="CSROUTEMY", r2="CSROUTEINTL", blank="", gt="1", cls=' class="tracked-form"', name_l="Full name", company_l="Company or organisation",
                      phone_h="Include your country code, e.g. +60 12-345 6789", pick="Select", qty="quantity", qty_l="Area (ha) or quantity needed", qty_h="For example 200 ha, 40 bags of 25 kg or 2 tonnes",
                      msg_l="Message", msg_h="Your crop, the planting date and what you need from us.",
                      optin='Send me occasional agronomy updates from Chemiseed. Optional. We will answer your enquiry either way. See our <a href="/pages/privacy-policy">privacy policy</a>.',
                      btn="Send enquiry", note="We reply within one business day (Malaysia time). We use your details only to answer your enquiry and route it to the right team.",
                      ok_h="Thank you, your enquiry has been sent.", ok_t='We reply within one business day (Malaysia time). If it is urgent, message us on <a href="https://wa.me/60172374058?text=Hello%20Chemiseed%2C%20I%20just%20sent%20an%20enquiry%20through%20your%20website">WhatsApp</a>.',
                      products=["Mucuna bracteata (MB)", "Pueraria javanica (PJ)", "Calopogonium mucunoides (CM)", "Calopogonium caeruleum (CC)", "Centrosema pubescens (CP)",
                                "Cover crop seeds=Cover crop seeds, species not decided yet", "Coconut Fibre Net=Coconut fibre net (coir netting)", "SoilBoost EA=SoilBoost EA soil conditioner",
                                "Rootlife biostimulant", "Seed Activator", "CSB Organico", "Hyacinth Plus", "RB Lure=RB Lure pheromone lure", "Eggplant Long Purple", "Squash Extra Maligat",
                                "Okra Smooth Green", "Pechay Black Behi", "Pole Sitao Super Green XL", "More than one - see message=More than one (described in my message)", "Not sure yet"]),
}
QPAGE = {"hub": ("Data hub", "hub"), "area": ("Crop area", "crop-area"), "prices": ("Prices", "prices"), "rain": ("Rainfall", "rainfall"), "papers": ("Research index", "research-index")}

def opts(items):
    out = []
    for it in items:
        v, _, t = it.partition("=")
        out.append(('<option value="%s">%s</option>' % (e(v), e(t))) if t else ("<option>%s</option>" % e(v)))
    return "".join(out)

def cta(B, text, key):
    F, (label, tag) = QF[B["name"]], QPAGE[key]
    H = handles(B["name"])
    countries = [F["home"]] + [c for c in COUNTRIES if c != F["home"]]
    star = ' <span class="pd-req" aria-hidden="true">*</span>'
    hid = [("form_type", "contact"), ("utf8", "✓"), ("return_to", "/pages/" + H[key] + "?contact_posted=true"), ("contact[form_name]", "Plantation data: " + label),
           ("contact[Lead route]", F["r1"] if F["blank"] else F["r2"]), ("contact[Was viewing]", ""), ("contact[Page locale]", "en")]
    hid += [("contact[%s_%s]" % (a, k), "") for a in ("ft", "lt") for k in "source medium campaign content term id landing date".split()]
    hid += [("contact[%s]" % k, "") for k in ("gclid", "ga_client_id", "referrer", "page_path", "page_title")] + [("contact[form_type_label]", "plantation-data-" + tag)]
    def row(i, lab, field, hint="", req=False):
        return ('<div class="pd-fr"><label for="pdq-%s">%s%s%s</label>%s</div>'
                % (i, e(lab), star if req else "", (' <span class="pd-fh">%s</span>' % e(hint)) if hint else "", field))
    out = ['<div class="pd-qf" id="pd-quote"><h2>Planning ground cover for a planting?</h2><p>', text, "</p>",
           '<div class="pd-ok" id="pdq-ok" role="status" tabindex="-1" hidden><strong>', F["ok_h"], "</strong>", F["ok_t"], "</div>",
           '<form method="post" action="/contact#pd-quote" id="contact_form"', F["cls"], ' accept-charset="UTF-8" data-home="', F["home"], '" data-r1="', F["r1"], '" data-r2="', F["r2"],
           '" data-blank="', F["blank"], '" data-gt="', F["gt"], '" data-lead="plantation-data-', tag, '">']
    out += ['<input type="hidden" name="%s" value="%s">' % (k, e(v)) for k, v in hid]
    out.append('<div class="pd-hp" aria-hidden="true"><label for="pdq-hp">Leave this field empty</label><input type="text" id="pdq-hp" name="contact[hp_url]" tabindex="-1" autocomplete="off"></div>')
    out.append('<div class="pd-fg">')
    out.append(row("name", F["name_l"], '<input type="text" id="pdq-name" name="contact[name]" autocomplete="name" required>', req=True))
    out.append(row("company", F["company_l"], '<input type="text" id="pdq-company" name="contact[company]" autocomplete="organization">'))
    out.append(row("email", "Email", '<input type="email" id="pdq-email" name="contact[email]" autocomplete="email" required>', req=True))
    out.append(row("phone", "Phone or WhatsApp", '<input type="tel" id="pdq-phone" name="contact[phone]" autocomplete="tel" required>', F["phone_h"], req=True))
    out.append(row("country", "Country", '<select id="pdq-country" name="contact[Country]" autocomplete="country-name" required><option value="">Select your country or region</option>'
                   + opts(countries) + '<option value="Other">Other or not listed</option></select>', req=True))
    out.append(row("product", "Product of interest", '<select id="pdq-product" name="contact[products_of_interest]"><option value="">%s</option>' % F["pick"] + opts(F["products"]) + "</select>"))
    out.append("</div>")
    out.append(row("qty", F["qty_l"], '<input type="text" id="pdq-qty" name="contact[%s]" maxlength="120">' % F["qty"], F["qty_h"]))
    out.append(row("body", F["msg_l"], '<textarea id="pdq-body" name="contact[body]"></textarea>', F["msg_h"]))
    out += ['<div class="pd-opt"><input type="checkbox" id="pdq-optin" name="contact[marketing_optin]" value="yes"><label for="pdq-optin">', F["optin"], "</label></div>",
            '<button type="submit">', F["btn"], '</button><p class="pd-fn">', F["note"], "</p></form></div>"]
    return "".join(out)

def more(B, H, skip):
    items = [("area", "Plantation area by country", "Oil palm, coconut, rubber, cocoa and banana hectares for every producing country, with a country search."),
             ("prices", "%s and commodity prices" % B["Fert"], "Monthly urea, DAP, potash, palm oil, coconut oil and rubber benchmarks."),
             ("rain", "Tropical rainfall by region", "Monthly rainfall for %s places in %d tropical countries and territories." % (n(len(load("rainfall.json")["regions"])), len({r["cc"] for r in load("rainfall.json")["regions"]}))),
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

# ------------------------------------------------------------------ search box, sorting, shared helpers
GROUPS = ["Asia", "Africa", "Americas", "Pacific and Australia"]

# Other names people type for a country. Keys are ISO codes; values are added to the search box only.
ALIAS = {"CI": "Côte d'Ivoire, Cote dIvoire, Ivory Coast", "MM": "Burma", "CD": "DRC, DR Congo, Congo Kinshasa, Zaire", "CG": "Congo Brazzaville, Congo",
         "TL": "East Timor, Timor-Leste", "CV": "Cape Verde", "SZ": "Swaziland", "VN": "Viet Nam, Vietnam", "LA": "Lao PDR, Laos", "BN": "Brunei Darussalam",
         "TZ": "Tanzania", "BO": "Bolivia", "VE": "Venezuela", "FM": "Federated States of Micronesia, FSM", "PG": "PNG", "PH": "Pilipinas", "ST": "Sao Tome",
         "US": "USA, Hawaii, United States of America", "LK": "Ceylon", "GM": "The Gambia", "BS": "The Bahamas", "TR": "Turkey, Turkiye", "IR": "Iran",
         "KR": "South Korea", "RE": "La Reunion", "BQ": "Bonaire, Saba, Sint Eustatius", "VI": "US Virgin Islands, USVI", "VG": "BVI", "TT": "Trinidad, Tobago",
         "AG": "Antigua, Barbuda", "KN": "St Kitts, Nevis", "LC": "St Lucia", "VC": "St Vincent, Grenadines", "GF": "Guyane", "PF": "Tahiti", "MP": "Saipan",
         "BR": "Brasil", "CM": "Cameroun", "MO": "Macau", "TW": "Chinese Taipei", "SY": "Syria", "CN": "China", "DO": "Dominicana", "SV": "Salvador"}

def fold(s):
    """Plain lower-case letters and digits, the same way the search box folds what is typed."""
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if not 0x300 <= ord(c) <= 0x36F).lower().replace("đ", "d")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def slug(s):
    return fold(s).replace(" ", "-")

@functools.lru_cache(None)
def root(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)

def keys(cc, *names):
    """Extra search words for a country: common name, other names and the three-letter code."""
    C = root("countries.json")
    words, seen = [], set(fold(names[0]).split()) if names else set()
    for t in list(names[1:]) + [C.get(cc, {}).get("name", ""), ALIAS.get(cc, ""), C.get(cc, {}).get("iso3", "")]:
        f = fold(t)
        if f and f not in words and not set(f.split()) <= seen:
            words.append(f)
    return " ".join(words)

CROSS = '<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13" stroke="currentColor" stroke-width="2" fill="none"/></svg>'

def finder(label, placeholder, hint=""):
    return ('<div class="pd-find"><label for="pd-q" id="pd-q-l">%s</label><div class="pd-cb">'
            '<input id="pd-q" type="text" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="pd-q-lb" autocomplete="off" autocapitalize="none" spellcheck="false" enterkeyhint="search" placeholder="%s">'
            '<button type="button" class="pd-x" id="pd-q-x" aria-label="Clear the search" hidden>%s</button>'
            '<ul class="pd-lb" id="pd-q-lb" role="listbox" aria-labelledby="pd-q-l" hidden></ul></div>'
            '<p class="pd-hint" id="pd-q-st" role="status" aria-live="polite">%s</p></div>' % (e(label), e(placeholder), CROSS, e(hint)))

def made(B, source, why):
    return ('<div class="pd-box"><strong>How this page is made.</strong> %s compiles it %s. A public script pulls the figures straight from %s on a schedule and builds the tables, '
            'so no number here is typed by hand. The script and the files are on <a href="%s" rel="noopener">GitHub</a>.</div>' % (e(B["co"]), why, source, GH))

# A ready citation for each page, with a copy button (tracked as data_action cite_copy). Reuse follows the source licence
# shown in the page's source box; we ask for credit to the source and a link, we do not add terms of our own.
CITE_SRC = {"hub": "FAOSTAT, World Bank, NASA POWER, OpenAlex", "area": "FAOSTAT", "prices": "World Bank Commodity Price Data", "rain": "NASA POWER", "papers": "OpenAlex"}

def cite(B, H, key, title, pulled, reuse=True):
    return ('<div class="pd-box pd-cite" id="cite"><h2>Cite or reuse this page</h2>'
            + ('<p>You may reuse these figures under the source licence named on this page. Please credit the original source and link to this page.</p>' if reuse else '')
            + '<p class="pd-meta">Suggested citation</p>'
            '<p class="pd-ref" id="pd-ref" translate="no">%s. %s. Compiled from %s. Updated %s. %s/pages/%s</p>'
            '<p class="pd-cact" aria-live="polite"><button type="button" class="pd-copy" data-copy="pd-ref" data-done="Copied">Copy the citation</button></p></div>'
            % (e(B["co"].rstrip(".")), e(title), CITE_SRC[key], nice_date(pulled), B["base"], H[key]))

# The search box follows the W3C combobox pattern (list autocomplete, manual selection): arrow keys move, Enter picks, Escape closes.
# Scripts here use single quotes only and no backslashes, because transit() keeps the page body free of both.
# ga(): on Chemiseed (form marked data-gt=1) page-level gtag events reach Google Ads but not GA4, so each event is also put on the
# data layer as pd_event for Tag Manager to forward. On Kudzu the gtag call reaches GA4 directly.
# ------------------------------------------------------------------ charts other sites can show (embed)
SVGFONT = {"kudzu": "Atkinson Hyperlegible, Arial, Helvetica, sans-serif", "chemiseed": "Public Sans, Arial, Helvetica, sans-serif"}

def month_name(m):
    return "%s %s" % (FULLM[int(m[5:]) - 1], m[:4])

def nicetop(v):
    mag = 10 ** math.floor(math.log10(v))
    for m in (1, 1.2, 1.6, 2, 2.4, 3.2, 4, 4.8, 6, 8, 10):
        if m * mag >= v:
            return m * mag
    return 10 * mag

def svg_doc(B, title, sub, inner, src, h):
    """A standalone chart: white card, brand bar, title, the drawing, then the source and the credit.
    svg_fit() wraps a long title or subtitle once the wording is final (after translation)."""
    site = B["base"].split("//")[1].replace("www.", "")
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 %d" width="640" height="%d" font-family="%s">'
            '<title>%s</title><rect width="100%%" height="100%%" fill="#ffffff"/><rect width="640" height="6" fill="%s"/>'
            '<text x="24" y="42" font-size="20" font-weight="700" fill="%s">%s</text>'
            '<g transform="translate(0,0)"><text x="24" y="68" font-size="15" fill="#334155">%s</text><g transform="translate(0,0)">%s'
            '<text x="24" y="%d" font-size="13" fill="#475569">Source: %s.</text>'
            '<text x="24" y="%d" font-size="13" font-weight="700" fill="%s">Chart: %s, %s</text></g></g></svg>'
            % (h, h, SVGFONT[B["name"]], e(title), B["b"], B["b"], e(title), e(sub), inner, h - 34, e(src), h - 14, B["b"], e(B["co"]), site))

def svg_fit(svg):
    """Wrap the title (20 px bold, about 48 characters a line) and the subtitle (15 px, about 72) and move
    everything below down, so no language runs off the card."""
    def lines(s, width):
        out, cur = [], ""
        for w in s.split(" "):
            if cur and len(cur) + 1 + len(w) > width:
                out.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        return out + [cur]
    extra = 0
    for size, width, step in (("20", 48, 24, ), ("15", 72, 19)):
        m = re.search(r'(<text x="24" y="\d+" font-size="%s"[^>]*>)([^<]*)(</text>)' % size, svg)
        ls = lines(m.group(2), width)
        add = step * (len(ls) - 1)
        if add:
            body = "".join('<tspan x="24" dy="%d">%s</tspan>' % (0 if i == 0 else step, x) for i, x in enumerate(ls))
            svg = svg[:m.start()] + m.group(1) + body + m.group(3) + svg[m.end():]
            k = svg.index('<g transform="translate(0,0)">', m.start())
            svg = svg[:k] + '<g transform="translate(0,%d)">' % add + svg[k + len('<g transform="translate(0,0)">'):]
            extra += add
    if extra:
        h = int(re.search(r'viewBox="0 0 640 (\d+)"', svg).group(1))
        svg = svg.replace('viewBox="0 0 640 %d" width="640" height="%d"' % (h, h), 'viewBox="0 0 640 %d" width="640" height="%d"' % (h + extra, h + extra), 1)
    return svg

def svg_lines(B, title, sub, rows, keys, labels, colors, src):
    W, X0, Y0, PH = 552, 64, 116, 220
    top = nicetop(max(r[k] for r in rows for k in keys if r[k] is not None))
    g = ""
    for i in range(5):
        y = Y0 + PH - PH * i / 4
        g += '<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (X0, X0 + W, y, y, "#94a3b8" if i == 0 else "#e2e8f0")
        g += '<text x="%d" y="%.1f" font-size="12" fill="#64748b" text-anchor="end">%s</text>' % (X0 - 8, y + 4, n(top * i / 4))
    leg = ""
    for i, (lab, c) in enumerate(zip(labels, colors)):
        x = 24 + i * 160
        leg += '<rect x="%d" y="88" width="18" height="4" fill="%s"/><text x="%d" y="95" font-size="14" fill="#0f172a">%s</text>' % (x, c, x + 26, e(lab))
    ln = ""
    for k, c in zip(keys, colors):
        pts = ["%.1f,%.1f" % (X0 + i * W / (len(rows) - 1), Y0 + PH - r[k] / top * PH) for i, r in enumerate(rows) if r[k] is not None]
        ln += '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round"/>' % (" ".join(pts), c)
    ax = ('<text x="%d" y="%d" font-size="13" fill="#475569"><tspan>%s</tspan></text><text x="%d" y="%d" font-size="13" fill="#475569" text-anchor="end"><tspan>%s</tspan></text>'
          % (X0, Y0 + PH + 22, month_name(rows[0]["month"]), X0 + W, Y0 + PH + 22, month_name(rows[-1]["month"])))
    return svg_doc(B, title, sub, leg + g + ln + ax, src, 420)

def svg_bars(B, title, sub, r, w, src):
    top = r[0][0]
    inner = ""
    for i, (v, name) in enumerate(r[:10]):
        y = 104 + i * 40
        inner += ('<text x="24" y="%d" font-size="14" fill="#0f172a">%s</text><text x="616" y="%d" font-size="14" fill="#0f172a" text-anchor="end">%s ha (%.1f%%)</text>'
                  '<rect x="24" y="%d" width="592" height="12" rx="2" fill="%s"/><rect x="24" y="%d" width="%.1f" height="12" rx="2" fill="%s"/>'
                  % (y, e(name.replace(", mainland", " (mainland)")), y, n(v), v / w * 100, y + 8, B["tint"], y + 8, max(2, v / top * 592), B["b"]))
    return svg_doc(B, title, sub, inner, src, 560)

# ------------------------------------------------------------------ the same charts in a phone size
# The 640-unit charts above carry 12 to 15 unit text, which a phone shows at about 6 px. Each chart of a store named in
# PHONE also comes as <name>-phone.svg: 320 units wide, no text under 18.5 units, so it reads at 16 px or more in any slot
# from 280 px wide (the preview on a 360 px phone is 284 px inside its border). A page or an embed picks it with <picture><source media>.
# The builders write the pieces in reading order and phone_fit() lays them out after translation, because the wording
# decides where the lines break. A chart shown as an image cannot load a web font, so lines are measured with the widest
# of Arial, Roboto and Atkinson Hyperlegible for each letter (hundredths of an em, regular then bold).
PHONE = {"kudzu", "chemiseed"}
# 23 Dec 2026 (Kudzu audit): stores whose tool wording does not use the word "free".
NOFREE = {"kudzu", "chemiseed"}
# On the page the phone-size preview is held to 360 px wide. The stores' themes set max-width:100%!important on every
# image, which is also why the 640 px limit on the wide preview has no effect; this rule has to outrank that one.
for _name, _brand in BRANDS.items():
    _brand["pcss"] = "@media(max-width:699px){.pd.pd .pd-embimg{max-width:360px!important}}" if _name in PHONE else ""
    # 23 Dec 2026 (Kudzu audit, B5): sort buttons and the short country links were under 44 px to tap.
    if _name in ("kudzu", "chemiseed"):   # Chemiseed since 25 Dec 2026
        _brand["pcss"] += ".pd.pd th button{min-height:44px}.pd.pd .pd-ctry a{min-width:44px}"
PH_W, PH_M, PH_T = 320, 14, 18.5   # canvas width, side margin, smallest text
PW_CHARS = ' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~\xa0°·’‘“”…€ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝÞßàáâãäåæçèéêëìíîïðñòóôõöøùúûüýþÿ'
PW_REG = [int(x) for x in "29 29 36 66 60 93 71 20 35 35 44 61 28 37 28 42 65 57 57 58 62 59 60 57 62 60 28 28 59 61 59 56 102 67 67 73 73 67 62 78 73 42 56 67 56 88 73 78 67 78 73 67 62 73 67 95 67 67 62 32 42 32 56 56 34 56 57 53 57 56 35 57 56 28 26 51 25 88 56 58 57 58 34 52 33 56 50 76 50 50 50 34 26 34 69 29 40 34 24 24 40 40 100 67 67 67 67 67 67 67 100 73 67 67 67 67 42 42 42 42 73 73 78 78 78 78 78 78 73 73 73 73 67 67 62 56 56 56 56 56 56 89 53 56 56 56 56 28 28 28 28 59 56 58 58 58 58 58 62 56 56 56 56 50 58 50".split()]
PW_BOLD = [int(x) for x in "32 34 48 79 62 98 73 24 37 37 46 62 28 40 30 45 66 58 59 61 63 62 64 58 63 58 34 34 59 62 59 62 98 73 73 73 73 67 62 78 73 46 57 73 62 88 73 78 67 79 73 67 62 73 67 95 70 69 63 34 45 34 59 56 34 56 62 56 62 57 37 62 62 32 28 57 32 89 62 62 62 62 39 56 38 62 56 78 56 56 52 39 28 39 65 32 41 34 28 28 50 50 100 68 73 73 73 73 73 73 102 73 67 67 67 67 46 46 46 46 78 73 78 78 78 78 78 78 73 73 73 73 69 67 64 56 56 56 56 56 56 89 56 57 57 57 57 31 31 31 31 62 62 62 62 62 62 62 62 62 62 62 62 56 62 56".split()]
PW = {c: (PW_REG[i], PW_BOLD[i]) for i, c in enumerate(PW_CHARS)}

def text_w(s, size, bold=False):
    """Width of a line of text in chart units, never less than a phone would draw it."""
    return sum((PW.get(c) or PW.get(unicodedata.normalize("NFD", c)[0]) or (100, 100))[1 if bold else 0] for c in html.unescape(s)) * size / 100.0

def wrap(s, size, width, bold=False):
    """Break escaped text into lines no wider than width. A no-break space never breaks."""
    out, cur = [], ""
    for w in s.split(" "):
        if cur and text_w(cur + " " + w, size, bold) > width:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + [cur]

def balance(s, size, width, bold=False):
    """wrap(), then the break points that leave the lines most alike in length for the same number of lines,
    so a heading does not end on one stray word."""
    best = wrap(s, size, width, bold)
    spread = lambda ls: max(text_w(x, size, bold) for x in ls) - min(text_w(x, size, bold) for x in ls)
    w = width
    while len(best) > 1 and w > 60:
        w -= 4
        ls = wrap(s, size, w, bold)
        if len(ls) != len(best):
            break
        if spread(ls) < spread(best):
            best = ls
    return best

def svg_phone(B, title, sub, body, src):
    site = B["base"].split("//")[1].replace("www.", "")
    return ('<svg xmlns="http://www.w3.org/2000/svg" data-phone="%s %s" font-family="%s"><title>%s</title>'
            '<text data-r="t">%s</text><text data-r="s">%s</text>%s<text data-r="f">Source: %s.</text><text data-r="c">Chart: %s, %s</text></svg>'
            % (B["b"], B["tint"], SVGFONT[B["name"]], e(title), e(title), e(sub), body, e(src), e(B["co"]), site))

def svg_phone_lines(B, title, sub, rows, keys, labels, colors, src):
    top = nicetop(max(r[k] for r in rows for k in keys if r[k] is not None))
    ticks = [n(top * i / 4) for i in range(5)]
    x0 = PH_M + int(math.ceil(max(text_w(t, PH_T) for t in ticks))) + 8
    pw, ph = PH_W - PH_M - x0, 200
    g = ""
    for i, t in enumerate(ticks):
        y = 10 + ph - ph * i / 4
        g += '<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (x0, x0 + pw, y, y, "#94a3b8" if i == 0 else "#e2e8f0")
        g += '<text x="%d" y="%.1f" font-size="%g" fill="#475569" text-anchor="end">%s</text>' % (x0 - 8, y + 6, PH_T, t)
    for k, c in zip(keys, colors):
        pts = ["%.1f,%.1f" % (x0 + i * pw / (len(rows) - 1), 10 + ph - r[k] / top * ph) for i, r in enumerate(rows) if r[k] is not None]
        g += '<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round"/>' % (" ".join(pts), c)
    key = "".join('<text data-r="k" data-c="%s">%s</text>' % (c, e(lab)) for lab, c in zip(labels, colors))
    short = lambda m: "%s %s" % (MONTHS[int(m[5:]) - 1], m[:4])
    ax = ('<text data-r="x" data-x="%d"><tspan>%s</tspan></text><text data-r="x" data-x="%d"><tspan>%s</tspan></text>'
          % (x0, short(rows[0]["month"]), x0 + pw, short(rows[-1]["month"])))
    return svg_phone(B, title, sub, key + '<g data-r="p" data-h="%d">%s</g>' % (ph + 10, g) + ax, src)

def svg_phone_bars(B, title, sub, r, w, src):
    top = r[0][0]
    rows = "".join('<text data-r="n">%s</text><text data-r="v">%s ha (%.1f%%)</text><rect data-r="b" width="%.1f"/>'
                   % (e(name.replace(", mainland", " (mainland)")), n(v), v / w * 100, max(2, v / top * (PH_W - 2 * PH_M))) for v, name in r[:10])
    return svg_phone(B, title, sub, rows, src)

def phone_fit(svg):
    """Lay out a phone-size chart from its pieces, top to bottom, once the wording is final."""
    b, tint = re.search(r'data-phone="(\S+) (\S+)"', svg).groups()
    head = re.search(r'font-family="[^"]*"><title>.*?</title>', svg, re.S).group(0)
    inner = PH_W - 2 * PH_M
    out, y, prev, keyrow = [], 5.0, "", None
    def put(lines, base, size, step, fill, bold=False, x=PH_M, anchor=""):
        for i, ln in enumerate(lines):
            out.append('<text x="%d" y="%.0f" font-size="%g"%s fill="%s"%s>%s</text>'
                       % (x, base + i * step, size, ' font-weight="700"' if bold else "", fill, ' text-anchor="%s"' % anchor if anchor else "", ln))
        return base + (len(lines) - 1) * step
    for kind, attr, body, bw, ph, plot in re.findall(r'<text data-r="(\w)"([^>]*)>(.*?)</text>|<rect data-r="b" width="([\d.]+)"/>|<g data-r="p" data-h="(\d+)">(.*?)</g>', svg, re.S):
        if kind == "t":
            y = put(balance(body, 20, inner, True), y + 28, 20, 25, b, True) + 7
        elif kind == "s":
            y = put(balance(body, PH_T, inner), y + 19, PH_T, 23, "#334155") + 7
        elif kind == "k":
            need = 29 + text_w(body, PH_T)
            if keyrow is None or keyrow[0] + need > PH_W - PH_M:
                y += 12 if keyrow is None else 6
                keyrow = [PH_M, y + 15]
                y += 20
            c = re.search(r'data-c="([^"]*)"', attr).group(1)
            out.append('<rect x="%.0f" y="%.0f" width="22" height="4" fill="%s"/>' % (keyrow[0], keyrow[1] - 8, c))
            put([body], keyrow[1], PH_T, 0, "#0f172a", x=int(keyrow[0]) + 29)
            keyrow[0] += need + 18
        elif ph:
            out.append('<g transform="translate(0,%.0f)">%s</g>' % (y + 8, plot))
            y += 8 + int(ph)
        elif kind == "x":
            end = prev == "x"
            if not end:
                y += 30
            put([body], y - 6, PH_T, 0, "#475569", x=int(re.search(r'data-x="(\d+)"', attr).group(1)), anchor="end" if end else "")
        elif kind == "n":
            y = put(balance(body, PH_T, inner, True), y + (36 if prev == "s" else 28), PH_T, 22, "#0f172a", True)
        elif kind == "v":
            y = put([body], y + 22, PH_T, 0, "#334155")
        elif bw:
            out.append('<rect x="%d" y="%.0f" width="%d" height="10" rx="2" fill="%s"/><rect x="%d" y="%.0f" width="%s" height="10" rx="2" fill="%s"/>'
                       % (PH_M, y + 9, inner, tint, PH_M, y + 9, bw, b))
            y += 19
        elif kind == "f":
            # the licence name stays on one line
            y = put(balance(body.replace("CC BY ", "CC\u00a0BY\u00a0"), PH_T, inner), y + 40, PH_T, 23, "#475569")
        elif kind == "c":
            y = put(wrap(body, PH_T, inner, True), y + 23, PH_T, 23, b, True)
        prev = kind or ("b" if bw else "p")
    h = int(math.ceil(y + 16))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" %s<rect width="100%%" height="100%%" fill="#ffffff"/><rect width="%d" height="5" fill="%s"/>%s</svg>'
            % (PH_W, h, PH_W, h, head, PH_W, b, "".join(out)))

def embed(B, H, key, anchor, fname, alt, src, h, lab):
    """The "Embed this chart" fold: a preview, the code to paste, a copy button (embed_copy).
    @@LP@@ and @@EL@@ become the language path and chart folder when the page is written."""
    page = "%s@@LP@@/pages/%s#%s" % (B["base"], H[key], anchor)
    img = "%s%s/@@EL@@%s" % (EMB, B["name"], fname)
    # A store in PHONE also offers the phone-size file. @@PH:<file>@@ becomes that chart's height in the page's language.
    pf = fname.replace(".svg", "-phone.svg")
    p0, p1 = (('<picture><source media="(max-width:699px)" srcset="%s" width="%d" height="@@PH:%s@@">' % (img.replace(fname, pf), PH_W, pf), "</picture>")
              if B["name"] in PHONE else ("", ""))
    code = ('<figure style="margin:0">%s<img src="%s" alt="%s" width="640" height="%d" style="max-width:100%%;height:auto">%s'
            '<figcaption>Chart: <a href="%s">%s</a>. Data: %s.</figcaption></figure>' % (p0, img, alt, h, p1, page, B["co"].rstrip("."), src))
    i = "pd-emb-" + anchor
    return ('<details class="pd-emb"><summary>Embed this chart</summary><div>'
            '<p>Show this chart on your own website: copy the code below into your page. The chart is redrawn when the source publishes new figures, and its caption links to this page.</p>'
            '%s<img class="pd-embimg" src="%s" alt="%s" width="640" height="%d" loading="lazy">%s'
            '<textarea id="%s" readonly rows="4" aria-label="Embed code" translate="no">%s</textarea>'
            '<p class="pd-cact" aria-live="polite"><button type="button" class="pd-copy" data-copy="%s" data-done="Copied" data-act="embed_copy" data-lab="%s">Copy the embed code</button></p></div></details>'
            % (p0, img, e(alt), h, p1, i, e(code), i, lab))

LIB = """function fold(s){return String(s||'').normalize('NFD').split('').filter(function(c){var k=c.charCodeAt(0);return k<768||k>879}).join('').toLowerCase().replace(/đ/g,'d').replace(/[^a-z0-9]+/g,' ').trim()}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function ga(n,p){var t=0,u=0,ce='pd_'+(n=='data_interaction'?(p.data_action||'action'):n),f=document.getElementById('contact_form');if(f&&f.dataset.gt=='1'&&n!='generate_lead'){(window.dataLayer=window.dataLayer||[]).push({event:'pd_event',pd_name:n,data_page:p.data_page||'',data_action:p.data_action||'',data_label:p.data_label||'',search_term:p.search_term||''})}(function w(){if(window.gtag){window.gtag('event',n,p)}else if(t++<40){setTimeout(w,500)}})();(function c(){if(window.clarity){window.clarity('event',ce);if(p.data_page){window.clarity('set','data_page',String(p.data_page))}if(n=='country_view'&&p.data_label){window.clarity('set','data_country',String(p.data_label))}}else if(u++<40){setTimeout(c,500)}})()}
function finder(o){var q=document.getElementById('pd-q'),lb=document.getElementById('pd-q-lb'),st=document.getElementById('pd-q-st'),x=document.getElementById('pd-q-x'),items=[],shown=[],act=-1,miss,ready=0,hint=st.textContent;
function close(){lb.hidden=true;q.setAttribute('aria-expanded','false');q.removeAttribute('aria-activedescendant');act=-1}
function mark(i){var k=lb.children,j;for(j=0;j<k.length;j++){k[j].setAttribute('aria-selected',j==i?'true':'false')}act=i;if(k[i]){q.setAttribute('aria-activedescendant',k[i].id);k[i].scrollIntoView({block:'nearest'})}}
function find(){var t=fold(q.value),g=[[],[],[]],i,it,p;x.hidden=!q.value;clearTimeout(miss);if(!t){close();st.textContent=hint;return}
if(!ready){st.textContent='Loading the list.';if(o.load){o.load()}return}
for(i=0;i<items.length;i++){it=items[i];p=(' '+it.k).indexOf(' '+t);if(p>=0){g[p==0?0:1].push(it)}else if(it.k.indexOf(t)>=0){g[2].push(it)}}
shown=g[0].concat(g[1],g[2]).slice(0,8);q.removeAttribute('aria-activedescendant');act=-1;
if(!shown.length){lb.innerHTML='';lb.hidden=true;q.setAttribute('aria-expanded','false');st.textContent='No match for '+q.value.trim()+'. '+o.none;if(t.length>2){miss=setTimeout(function(){ga('data_lookup_no_match',{search_term:q.value.trim().slice(0,40),data_page:o.page,data_action:'no_match',data_label:q.value.trim().slice(0,40)})},1500)}return}
lb.innerHTML=shown.map(function(it,i){return '<li role=option id=pd-q-o'+i+' aria-selected=false>'+esc(it.t)+'<span>'+esc(it.s)+'</span></li>'}).join('');
lb.hidden=false;q.setAttribute('aria-expanded','true');st.textContent=shown.length+(shown.length==1?' match.':' matches.')+' Choose one from the list.'}
function pick(it){q.value=it.t;x.hidden=false;close();st.textContent='Showing '+it.t+'.';o.pick(it);ga('search',{search_term:it.t,data_page:o.page,data_action:'pick_'+it.kind,data_label:it.t})}
q.addEventListener('input',find);
q.addEventListener('focus',function(){if(o.load){o.load()}if(q.value&&lb.hidden){find()}});
q.addEventListener('keydown',function(ev){var k=ev.key,n;
if(k=='ArrowDown'||k=='ArrowUp'){ev.preventDefault();if(lb.hidden){find()}n=shown.length;if(!lb.hidden&&n){mark(k=='ArrowDown'?(act+1)%n:(act<=0?n-1:act-1))}}
else if(k=='Enter'){if(!lb.hidden&&shown.length){ev.preventDefault();pick(shown[act<0?0:act])}}
else if(k=='Escape'){if(lb.hidden){q.value='';x.hidden=true;st.textContent=hint}else{close()}}});
q.addEventListener('blur',function(){setTimeout(close,200)});
lb.addEventListener('mousedown',function(ev){ev.preventDefault()});
lb.addEventListener('click',function(ev){var li=ev.target.closest('li');if(li){pick(shown[+li.id.split('-o').pop()])}});
x.addEventListener('click',function(){q.value='';x.hidden=true;close();st.textContent=hint;q.focus()});
return {set:function(a){items=a;ready=1;if(q.value&&st.textContent=='Loading the list.'){find()}},show:function(t){q.value=t;x.hidden=!t},fail:function(){st.textContent='The list could not be loaded. Use the tables below.'}}}
function track(pg){var R=document.querySelector('.pd');function t(a,l){ga('data_interaction',{data_page:pg,data_action:a,data_label:String(l||'').trim().slice(0,80)})}if(!R){return t}
function sel(s){if(s.select){s.focus();s.select();return}var r=document.createRange(),g=window.getSelection();r.selectNodeContents(s);g.removeAllRanges();g.addRange(r)}
function cp(b){var s=document.getElementById(b.dataset.copy),x=s?(s.value||s.textContent).trim():'',o=b.textContent;if(!s){return}function ok(){b.textContent=b.dataset.done;setTimeout(function(){b.textContent=o},2500)}if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(x).then(ok,function(){sel(s)})}else{sel(s)}}
R.addEventListener('click',function(ev){var e=ev.target.closest('a,button');if(!e||!R.contains(e)){return}var x=(e.textContent||'').trim(),k=e.classList;
if(e.closest('th')){t('sort',x)}else if(k.contains('pd-chip')){t('chip',x)}else if(e.closest('.pd-ctry')){t('browse_country',x)}else if(k.contains('pd-copy')){cp(e);t(e.dataset.act||'cite_copy',e.dataset.lab||'citation')}else if(e.tagName=='BUTTON'){return}
else if(e.closest('.pd-cta')){t('cta',x)}else if(k.contains('pd-btn')||k.contains('pd-btn2')){t('button',x)}else if(e.closest('.pd-nav')){t('jump',x)}else if(e.closest('.pd-list')){t('paper',x)}
else if(/[.]csv([?#]|$)/.test(e.getAttribute('href')||'')){t('csv',e.getAttribute('href').split('/').pop().split('?')[0])}else{t('link',x||e.getAttribute('href'))}});
R.addEventListener('toggle',function(ev){var d=ev.target,m;if(d.open&&d.tagName=='DETAILS'){m=d.querySelector('summary');t('fold_open',m&&m.firstChild?m.firstChild.nodeValue:'')}},true);return t}
function quote(pg){var f=document.getElementById('contact_form'),ok=document.getElementById('pdq-ok'),d,began=0,go;
if(!f){return function(){}}d=f.dataset;
function ck(n){var a=document.cookie.split('; '),i,p;for(i=0;i<a.length;i++){p=a[i].indexOf('=');if(a[i].slice(0,p)==n){try{return decodeURIComponent(a[i].slice(p+1))}catch(e){return a[i].slice(p+1)}}}return ''}
function set(n,v){var e=f.elements['contact['+n+']'];if(e){e.value=v||''}}
if(location.search.indexOf('contact_posted=true')>=0&&ok){ok.hidden=false;f.hidden=true;setTimeout(function(){ok.scrollIntoView({block:'center'})},400);
try{go=sessionStorage.getItem('pdq');sessionStorage.removeItem('pdq')}catch(e){go=1}
if(go){window.dataLayer=window.dataLayer||[];
if(d.gt=='1'){window.dataLayer.push({event:'generate_lead',event_category:'lead_gen',method:'contact_form',form_name:d.lead});ga('generate_lead',{event_category:'lead_gen',method:'contact_form',form_name:d.lead,currency:'MYR',value:1})}
else{window.dataLayer.push({event:'generate_lead',event_category:'lead_gen',method:'contact_form',form_name:d.lead,lead_form:d.lead,form_destination:location.pathname})}
ga('data_interaction',{data_page:pg,data_action:'form_sent',data_label:d.lead})}}
f.addEventListener('focusin',function(){if(!began){began=1;ga('data_interaction',{data_page:pg,data_action:'form_start',data_label:d.lead})}});
f.addEventListener('submit',function(){var c=f.elements['contact[Country]'].value,g=ck('_ga').split('.');
set('Lead route',c==d.home||(!c&&d.blank=='1')?d.r1:d.r2);
'source medium campaign content term id landing date'.split(' ').forEach(function(k){set('ft_'+k,ck('ft_'+k));set('lt_'+k,ck('lt_'+k))});
set('gclid',ck('cs_gclid')||ck('gclid'));set('ga_client_id',g.length==4?g[2]+'.'+g[3]:'');set('referrer',document.referrer.slice(0,200));set('page_path',location.pathname);set('page_title',document.title.slice(0,120));
set('Page locale',String((window.Shopify&&window.Shopify.locale)||document.documentElement.lang||'en').toLowerCase().slice(0,12));
f.elements.return_to.value=location.pathname+'?contact_posted=true';try{sessionStorage.setItem('pdq','1')}catch(e){}
ga('data_interaction',{data_page:pg,data_action:'form_submit',data_label:c})});
return function(t){set('Was viewing',t)}}
function sortable(){var R=document.querySelector('.pd');if(!R){return}
window.addEventListener('load',function(){Array.prototype.forEach.call(R.querySelectorAll('.pd-chip'),function(b){b.removeAttribute('style')})});
function heads(t){if(t.dataset.s||!t.tHead){return}t.dataset.s=1;Array.prototype.forEach.call(t.tHead.rows[0].cells,function(th){th.innerHTML='<button type=button>'+th.innerHTML+'</button>'})}
Array.prototype.forEach.call(R.querySelectorAll('table.pd-sort'),function(t){if(!t.closest('details')){heads(t)}});
R.addEventListener('toggle',function(ev){var t=ev.target.open&&ev.target.querySelector('table.pd-sort');if(t){heads(t)}},true);
R.addEventListener('click',function(ev){var b=ev.target.closest('th button');if(!b){return}var th=b.parentNode,tr=th.parentNode,i=Array.prototype.indexOf.call(tr.children,th),tb=tr.parentNode.parentNode.tBodies[0],c=th.getAttribute('aria-sort'),d=c=='descending'?1:c=='ascending'?-1:(i==0?1:-1),rows=Array.prototype.slice.call(tb.rows);
function key(r){var t=r.cells[i]?r.cells[i].textContent.trim():'';if(i==0){return {t:t.replace(/^[0-9]+/,''),v:NaN}}return {t:t,v:parseFloat(t.replace(/,/g,'').replace(/^[^0-9+-]+/,''))}}
rows=rows.map(function(r){return {r:r,k:key(r)}});
rows.sort(function(a,b){var x=a.k,y=b.k;if(!isNaN(x.v)&&!isNaN(y.v)){return (x.v-y.v)*d}if(isNaN(x.v)!=isNaN(y.v)){return isNaN(x.v)?1:-1}return x.t.localeCompare(y.t)*d});
Array.prototype.forEach.call(tr.children,function(h){h.removeAttribute('aria-sort')});th.setAttribute('aria-sort',d==1?'ascending':'descending');rows.forEach(function(o){tb.appendChild(o.r)})})}
"""

CORE = LIB.split("function finder(")[0] + LIB[LIB.index("function track("):LIB.index("function sortable(")]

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
    C = root("countries.json")
    cc_of = {v["m49"]: k for k, v in C.items()}
    url = "%s/pages/%s" % (B["base"], H["area"])
    order = ["oil-palm", "coconut", "rubber", "cocoa", "banana"]
    op = d["crops"]["oil-palm"]
    y = op["latest_year"]
    rank = lambda c: sorted(((v[c["latest_year"]], k) for k, v in c["countries"].items() if c["latest_year"] in v), reverse=True)
    disp = lambda nm: nm.replace(", mainland", " (mainland)")
    t1 = rank(op)[0]
    every = sorted({k for c in d["crops"].values() for k, v in c["countries"].items() if c["latest_year"] in v})
    body = [CSS % B, '<div class="pd">']
    body.append('<p class="pd-lead">%s harvested %s hectares of oil palm in %s, %d%% of the world total of %s hectares. '
                'This page gives the harvested area of five tropical plantation crops for all %d producing countries, from 1961 to %s. Type a country to see its figures.</p>'
                % (e(t1[1]), mha(t1[0]), y, round(t1[0] / op["world"][y] * 100), mha(op["world"][y]), len(every), y))
    body.append('<p class="pd-meta">Figures: FAOSTAT, area harvested. Updated %s.</p>' % nice_date(d["pulled"]))
    # the country card, drawn here for the home country so it reads without scripts
    home = B["homefao"]
    crow, chips, first = "", "", None
    for k in order:
        c = d["crops"][k]
        ly = c["latest_year"]
        if ly not in c["countries"].get(home, {}):
            continue
        first = first or k
        r = rank(c)
        v = c["countries"][home][ly]
        crow += ('<tr><td>%s</td><td>%s</td><td>%d of %d</td><td>%.1f%%</td><td class="pd-hide">%s</td><td class="pd-hide">%s</td></tr>'
                 % (e(c["name"]), n(v), [x[1] for x in r].index(home) + 1, len(r), v / c["world"][ly] * 100, pct(v, c["countries"][home].get(str(int(ly) - 10))), FLAG.get(c["flags"].get(home, ""), "")))
        chips += '<li><button type="button" class="pd-chip" data-k="%s" aria-pressed="%s">%s</button></li>' % (k, "true" if k == first else "false", e(c["name"]))
    fc = d["crops"][first]
    ser = fc["countries"][home]
    ys = sorted(ser)
    body.append('<h2 id="explore">Look up a country</h2><div class="pd-band">'
                + finder("Find a country", "For example: %s" % ("Ghana" if brand == "kudzu" else "Indonesia"), "%d countries. Start typing a name." % len(every))
                + '<div class="pd-res"><h3 id="pd-cn">%s</h3><p class="pd-meta">Area harvested in %s. Rank among producing countries and share of the world area.</p>'
                  '<div class="pd-scroll"><table class="pd-pt pd-lock"><thead><tr><th>Crop</th><th>Hectares</th><th>Rank</th><th>Share</th>'
                  '<th class="pd-hide">Since %s</th><th class="pd-hide">FAO flag</th></tr></thead><tbody id="pd-cr">%s</tbody></table></div>'
                  '<p class="pd-meta">Area by year. Pick a crop.</p><ul class="pd-chips" id="pd-crops">%s</ul>'
                  '<div class="pd-chart"><div id="pd-plot">%s</div><div class="pd-axis"><span id="pd-x0">%s: %s ha</span><span id="pd-x1">%s: %s ha</span></div>'
                  '<p class="pd-out" id="pd-out">%s harvested %s hectares of %s in %s. Peak: %s hectares.</p></div><p><a class="pd-btn2" id="pd-pf" href="/pages/%s?country=%s">%s country profile</a></p></div></div>'
                % (e(disp(home)), y, int(y) - 10, crow, chips, spark(ser, 640, 200), ys[0], n(ser[ys[0]]), ys[-1], n(ser[ys[-1]]),
                   e(disp(home)), n(ser[ys[-1]]), e(fc["name"].lower()), ys[-1], n(max(ser.values())), H["hub"], slug(C[B["home"]]["name"]), e(disp(home))))
    body.append('<ul class="pd-nav">' + "".join('<li><a href="#%s">%s</a></li>' % (k, e(d["crops"][k]["name"])) for k in order) + '</ul>')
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
        body.append('<p>The world harvested %s hectares of %s in %s (%s since %s) across %d countries. %s, %s and %s hold the three largest areas.</p>'
                    % (mha(w), e(nm.lower()), y, pct(w, c["world"].get(y0)), y0, len(r), e(r[0][1]), e(r[1][1]), e(r[2][1])))
        body.append('<div class="pd-chart">%s<div class="pd-axis"><span>%s: %s ha</span><span>%s: %s ha</span></div></div>'
                    % (spark(c["world"]), min(c["world"]), mha(c["world"][min(c["world"])]), y, mha(w)))
        rows, allrows = "", ""
        for i, (v, name) in enumerate(r):
            cells = ('<td><span class="pd-n">%d</span>%s</td><td class="pd-r">%s</td><td class="pd-r">%.1f%%</td><td class="pd-r pd-hide">%s</td><td class="pd-hide">%s</td>'
                     % (i + 1, e(disp(name)), n(v), v / w * 100, pct(v, c["countries"][name].get(y0)), FLAG.get(c.get("flags", {}).get(name, ""), "")))
            allrows += "<tr>%s</tr>" % cells
            if i < 10:
                rows += '<tr>%s<td class="pd-barcell pd-wide"><span class="pd-bar" style="width:%.0f%%"></span></td></tr>' % (cells, v / top * 100)
        head = ('<th>Country</th><th class="pd-r">Hectares</th><th class="pd-r">World share</th><th class="pd-r pd-hide">Since %s</th><th class="pd-hide">FAO flag</th>' % y0)
        body.append('<div class="pd-scroll"><table><thead><tr>%s<th class="pd-wide">Relative size</th></tr></thead><tbody>%s</tbody></table></div>' % (head, rows))
        body.append('<p class="pd-meta">FAO flags on the %s figures. %s.</p>' % (y, e(basis(c, [x[1] for x in r[:10]]))))
        body.append('<details id="all-%s"><summary>All %d countries<span>%s area harvested, %s. Tap a heading to sort.</span></summary>'
                    '<div class="pd-scroll"><table class="pd-sort"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></details>' % (k, len(r), e(nm), y, head, allrows))
        fname = "%s-area-top-ten.svg" % k
        EMBEDS.append((B["name"], "area", fname, svg_bars(B, "%s area harvested: top ten countries, %s" % (nm, y), "Hectares, and share of the world total of %s hectares" % n(w), r, w, "FAOSTAT, CC BY 4.0")))
        if brand in PHONE:
            EMBEDS.append((B["name"], "area", fname.replace(".svg", "-phone.svg"),
                           svg_phone_bars(B, "%s area harvested: top ten countries, %s" % (nm, y), "Hectares, and share of the world total of %s hectares" % n(w), r, w, "FAOSTAT, CC BY 4.0")))
        body.append(embed(B, H, "area", k, fname, "%s area harvested: the ten largest countries in %s" % (nm, y), "FAOSTAT, CC BY 4.0", 560, "area_" + k))
        qa.append(("Which country has the largest %s area?" % nm.lower(),
                   "%s, with %s hectares harvested in %s, %.0f%% of the world total (FAOSTAT)." % (r[0][1], n(r[0][0]), y, r[0][0] / w * 100) + flag_note(c, r[0][1])))
    body.append(credit('FAO. %s. FAOSTAT: Crops and livestock products. <a href="https://www.fao.org/faostat/en/#data/QCL" rel="noopener">fao.org/faostat</a>. '
                       'Licence: CC BY 4.0. "Area harvested" counts land a crop was gathered from in the year, so young plantings that are not yet bearing are not included, '
                       'and FAO flags each figure as official, estimated, imputed by the receiving agency, or taken from an external source.' % d["pulled"][:4], "fao_area.csv", d["pulled"]))
    body.append(made(B, 'FAOSTAT', 'for growers, buyers and students who need plantation crop areas in one place'))
    body.append(cite(B, H, "area", "Plantation area by country", d["pulled"]))
    qa.append(("How many countries grow these crops?", "In %s FAO recorded harvested area for %s." % (y, ", ".join("%s in %d countries" % (d["crops"][k]["name"].lower(), len(rank(d["crops"][k]))) for k in order))))
    qa.append(("What does area harvested mean?", "It is the land a crop was actually gathered from in that year. Immature plantings that have not started bearing are left out, so the planted area of a tree crop is usually larger."))
    qa.append(("Where do these figures come from?", "From FAOSTAT, the statistics database of the Food and Agriculture Organization of the United Nations, under a CC BY 4.0 licence. %s compiles the tables and refreshes them when FAO publishes a new year." % B["co"]))
    body.append(faq_html(qa))
    body.append(cta(B, "Legume cover crops protect the soil between young palms, coconuts and rubber. Tell us the crop, the area and the country and we will reply with a quotation.", "area"))
    body.append(more(B, H, "area"))
    body.append("</div>")
    body.append(dataset_ld(B, url, "Harvested area of tropical plantation crops by country, 1961 to %s" % y,
                           "Harvested area in hectares of oil palm, coconut, natural rubber, cocoa and banana for all %d producing countries, compiled from FAOSTAT." % len(every),
                           "Food and Agriculture Organization of the United Nations", "https://www.fao.org/faostat/", "https://creativecommons.org/licenses/by/4.0/",
                           "fao_area.csv", d["pulled"], "1961/%s" % y, ["https://www.fao.org/faostat/en/#data/QCL"]))
    trop = {x["cc"]: x["country"] for x in load("rainfall.json")["regions"]}
    pr = {slug(name): slug(trop[cc_of[d["m49"][name]]]) for name in every if cc_of.get(d["m49"].get(name, "")) in trop}
    al = {}
    for name in every:
        cc = cc_of.get(d["m49"].get(name, ""))
        k = keys(cc, name) if cc else ""
        if k:
            al[slug(name)] = k
    js = """(function(){@@LIB@@
var U='@@URL@@',AL=@@AL@@,O=['oil-palm','coconut','rubber','cocoa','banana'],FL={A:'Official',E:'Estimated',I:'Imputed',X:'External source'},D,busy,wait=[],names=[],cur='@@HOME@@',PR=@@PR@@,T=track('crop area'),QV=quote('crop area');
function f(v){return Math.round(v).toLocaleString('en-US')}
function sl(n){return fold(n).replace(/ /g,'-')}
function disp(n){return n.replace(', mainland',' (mainland)')}
function pc(a,b){if(!a||!b){return ''}var p=Math.round((a-b)/b*100);return p==0?'unchanged':(p>0?'+':'-')+Math.abs(p)+'%'}
function has(k,n){var c=D.crops[k];return c.countries[n]&&c.countries[n][c.latest_year]!=null}
function draw(k){var cr=D.crops[k],ser=cr.countries[cur],ys=Object.keys(ser).sort(),m=0,i;for(i=0;i<ys.length;i++){m=Math.max(m,ser[ys[i]])}
var pts=ys.map(function(y,i){return (ys.length>1?i*640/(ys.length-1):0).toFixed(1)+','+(194-ser[y]/(m||1)*188).toFixed(1)}),a=ys[0],b=ys[ys.length-1];
document.getElementById('pd-plot').innerHTML=`<svg viewBox='0 0 640 200' role=img aria-label='Harvested area by year'><polygon points='-9,209 -9,${pts[0].split(',')[1]} ${pts.join(' ')} 649,${pts[pts.length-1].split(',')[1]} 649,209' fill=var(--tint) stroke=var(--b) stroke-width=2.5 vector-effect=non-scaling-stroke /></svg>`;
document.getElementById('pd-x0').textContent=a+': '+f(ser[a])+' ha';document.getElementById('pd-x1').textContent=b+': '+f(ser[b])+' ha';
document.getElementById('pd-out').textContent=disp(cur)+' harvested '+f(ser[b])+' hectares of '+cr.name.toLowerCase()+' in '+b+'. Peak: '+f(m)+' hectares.';
Array.prototype.forEach.call(document.getElementById('pd-crops').querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x.dataset.k==k?'true':'false')})}
function show(n){cur=n;var rows='',ch='',first;O.forEach(function(k){if(!has(k,n)){return}var cr=D.crops[k],y=cr.latest_year,v=cr.countries[n][y],r=1,t=0,x;for(x in cr.countries){if(cr.countries[x][y]!=null){t++;if(cr.countries[x][y]>v){r++}}}if(!first){first=k}
rows+='<tr><td>'+cr.name+'</td><td>'+f(v)+'</td><td>'+r+' of '+t+'</td><td>'+(v/cr.world[y]*100).toFixed(1)+'%</td><td class=pd-hide>'+pc(v,cr.countries[n][String(y-10)])+'</td><td class=pd-hide>'+(FL[cr.flags[n]]||'')+'</td></tr>';
ch+='<li><button type=button class=pd-chip data-k='+k+'>'+cr.name+'</button></li>'});
QV('Crop area: '+disp(n));document.getElementById('pd-cn').textContent=disp(n);document.getElementById('pd-cr').innerHTML=rows;document.getElementById('pd-crops').innerHTML=ch;draw(first);var pf=document.getElementById('pd-pf'),ps=PR[sl(n)];pf.hidden=!ps;if(ps){pf.setAttribute('href','/pages/@@HUB@@?country='+ps);pf.textContent=disp(n)+' country profile'}history.replaceState(null,'','#country='+sl(n))}
function gj(u){function j(r){if(!r.ok){throw r.status}return r.json()}return fetch(u).then(j).catch(function(){return fetch(u.replace('cdn.jsdelivr.net/gh/','raw.githubusercontent.com/').replace('@main/','/main/')).then(j)})}function load(cb){if(D){if(cb){cb()}return}if(cb){wait.push(cb)}if(busy){return}busy=1;gj(U).then(function(j){D=j;var s={},a=[];O.forEach(function(k){var c=j.crops[k],n;for(n in c.countries){if(c.countries[n][c.latest_year]!=null){(s[n]=s[n]||[]).push(c.name.toLowerCase())}}});
names=Object.keys(s).sort();names.forEach(function(n){a.push({t:disp(n),s:s[n].join(', '),k:fold(n)+' '+(AL[sl(n)]||''),kind:'country',n:n})});F.set(a);wait.forEach(function(g){g()});wait=[]}).catch(function(){busy=0;F.fail()})}
var F=finder({page:'crop area',none:'Try the English name of the country.',load:load,pick:function(it){show(it.n)}});
document.getElementById('pd-crops').addEventListener('click',function(ev){var b=ev.target.closest('button');if(b){load(function(){draw(b.dataset.k)})}});
function hash(first){var h=location.hash.slice(1);if(h.indexOf('country=')==0){load(function(){var s=h.slice(8),i;for(i=0;i<names.length;i++){if(sl(names[i])==s){show(names[i]);F.show(disp(names[i]));document.getElementById('explore').scrollIntoView();if(first){T('link_arrival',names[i])}break}}})}}
window.addEventListener('hashchange',function(){hash(0)});hash(1);sortable()})();"""
    js = js.replace("@@LIB@@", LIB).replace("@@URL@@", CDN + "fao_area.json?v=" + d["pulled"].replace("-", "")).replace("@@AL@@", jsq(al)).replace("@@HOME@@", home).replace("@@PR@@", jsq(pr)).replace("@@HUB@@", H["hub"])
    body.append(faq_ld(qa))
    body.append("<script>%s</script>" % js)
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
    fname = "%s-prices.svg" % B["fert"]
    EMBEDS.append((B["name"], "prices", fname, svg_lines(B, "%s prices over ten years" % B["Fert"], "Urea, DAP and potash in US dollars a tonne",
                                                       ten, ["urea", "dap", "potash"], ["Urea", "DAP", "Potash (MOP)"], [B["b"], "#d97706", "#64748b"], "World Bank Commodity Price Data, CC BY 4.0")))
    if brand in PHONE:
        EMBEDS.append((B["name"], "prices", fname.replace(".svg", "-phone.svg"),
                       svg_phone_lines(B, "%s prices over ten years" % B["Fert"], "Urea, DAP and potash in US dollars a tonne",
                                       ten, ["urea", "dap", "potash"], ["Urea", "DAP", "Potash (MOP)"], [B["b"], "#d97706", "#64748b"], "World Bank Commodity Price Data, CC BY 4.0")))
    body.append(embed(B, H, "prices", B["fert"], fname, "%s prices over ten years: urea, DAP and potash in US dollars a tonne" % B["Fert"], "World Bank Commodity Price Data, CC BY 4.0", 420, "fertilizer_prices"))
    hi = max(ten, key=lambda r: r["urea"])
    body.append('<p>Over these ten years urea peaked at US$%s a tonne in %s. A legume cover crop supplies part of a young planting\'s nitrogen from the air, which is why growers watch this line. '
                'The <a href="%s">Nitrogen Fixation Calculator</a> lets you enter the current urea price and see what that nitrogen is worth.</p>' % (n(hi["urea"]), mname(hi["month"]), B["ncalc"]))
    svg, top = lines(ten, ["palm_oil", "coconut_oil"], [B["b"], "#d97706"])
    body.append('<h2 id="crops">Palm oil and coconut oil prices over ten years</h2><p>US dollars a tonne. The top of the chart is US$%s.</p>' % n(top))
    body.append('<div class="pd-chart"><ul class="pd-key"><li><svg viewBox="0 0 14 4" width="14" height="4" aria-hidden="true"><rect width="14" height="4" fill="%s"/></svg>Palm oil</li><li><svg viewBox="0 0 14 4" width="14" height="4" aria-hidden="true"><rect width="14" height="4" fill="#d97706"/></svg>Coconut oil</li></ul>%s%s</div>' % (B["b"], svg, axis))
    fname = "palm-and-coconut-oil-prices.svg"
    EMBEDS.append((B["name"], "prices", fname, svg_lines(B, "Palm oil and coconut oil prices over ten years", "US dollars a tonne",
                                                       ten, ["palm_oil", "coconut_oil"], ["Palm oil", "Coconut oil"], [B["b"], "#d97706"], "World Bank Commodity Price Data, CC BY 4.0")))
    if brand in PHONE:
        EMBEDS.append((B["name"], "prices", fname.replace(".svg", "-phone.svg"),
                       svg_phone_lines(B, "Palm oil and coconut oil prices over ten years", "US dollars a tonne",
                                       ten, ["palm_oil", "coconut_oil"], ["Palm oil", "Coconut oil"], [B["b"], "#d97706"], "World Bank Commodity Price Data, CC BY 4.0")))
    body.append(embed(B, H, "prices", "crops", fname, "Palm oil and coconut oil prices over ten years in US dollars a tonne", "World Bank Commodity Price Data, CC BY 4.0", 420, "oil_prices"))
    trs = ""
    for r in reversed(rows[-12:]):
        trs += "<tr><td>%s&nbsp;%s</td>%s</tr>" % (MONTHS[int(r["month"][5:]) - 1], r["month"][:4],
                                             "".join('<td class="pd-r">%s</td>' % (fmt(k, r[k]) if r[k] is not None else "") for k, _, _ in ser))
    body.append('<h2 id="table">Monthly prices, last 12 months</h2><p>US dollars a tonne, except rubber in US dollars a kilogram. Nominal prices.</p><p class="pd-swipe">Swipe the table sideways to see every column.</p>'
                '<div class="pd-scroll"><table class="pd-lock"><thead><tr><th>Month</th>%s</tr></thead><tbody>%s</tbody></table></div>'
                % ("".join('<th class="pd-r">%s</th>' % e(lab) for _, lab, _ in ser), trs))
    body.append('<div class="pd-box"><strong>What these prices are.</strong> They are world reference prices at export points, such as urea free on board in the Middle East and palm oil from Malaysia. '
                'They are not farm-gate prices and they are not %s prices. Our products are quoted on request.</div>' % e(B["co"]))
    body.append(credit('World Bank Commodity Price Data (The Pink Sheet), <a href="https://www.worldbank.org/en/research/commodity-markets" rel="noopener">worldbank.org/commodities</a>. Licence: CC BY 4.0.', "prices.csv", d["pulled"]))
    body.append(made(B, 'the World Bank', 'for growers who budget inputs against crop prices'))
    body.append(cite(B, H, "prices", "%s and commodity prices" % B["Fert"], d["pulled"]))
    qa = [("What is the current world price of urea?", "Urea averaged US$%s a tonne in %s, %s on a year earlier, according to World Bank Commodity Price Data." % (n(last["urea"]), mname(last["month"]), pct(last["urea"], yago["urea"]))),
          ("What is the current world price of palm oil?", "Palm oil averaged US$%s a tonne in %s, %s on a year earlier, according to World Bank Commodity Price Data." % (n(last["palm_oil"]), mname(last["month"]), pct(last["palm_oil"], yago["palm_oil"]))),
          ("How often are these prices updated?", "The World Bank publishes the series early each month. This page is refreshed after each release.")]
    body.append(faq_html(qa))
    body.append(cta(B, "Cover crops and soil conditioners are planned around input costs. Tell us your crop and area and we will reply with a quotation.", "prices"))
    body.append(more(B, H, "prices"))
    body.append("</div>")
    body.append(dataset_ld(B, url, "Monthly %s and plantation commodity prices" % B["fert"],
                           "Monthly world benchmark prices for urea, DAP, TSP, potash, palm oil, coconut oil and natural rubber since 1990, compiled from World Bank Commodity Price Data.",
                           "World Bank", "https://www.worldbank.org/en/research/commodity-markets", "https://creativecommons.org/licenses/by/4.0/",
                           "prices.csv", d["pulled"], "1990-01/%s" % last["month"]))
    body.append(faq_ld(qa))
    body.append("<script>(function(){" + CORE + "track('prices');quote('prices')})();</script>")
    return H["prices"], "".join(body)

def page_rain(brand):
    B, H = BRANDS[brand], handles(brand)
    d = load("rainfall.json")
    R = d["regions"]
    url = "%s/pages/%s" % (B["base"], H["rain"])
    per = re.search(r"\((.*?)\)", d["period"]).group(1).replace(" - ", " to ")
    wet = max(R, key=lambda r: r["annual_mm"])
    dry = min(R, key=lambda r: r["annual_mm"])
    by = {}
    for r in R:
        by.setdefault(r["cc"], []).append(r)
    nc = len(by)
    ng = {g: len({r["cc"] for r in R if r["group"] == g}) for g in GROUPS}
    feat = [r for r in R if r.get("featured")]
    full = lambda r: ", ".join(x for i, x in enumerate([r["place"], r["region"], r["country"]]) if i != 1 or x != r["place"])
    def says(r):
        mm = r["rain_mm"]
        hi, lo = mm.index(max(mm)), mm.index(min(mm))
        dm = sum(1 for v in mm if v < 100)
        return ("%s mm in an average year. Wettest month %s (%d mm), driest %s (%d mm). %d %s under 100 mm. Mean temperature %s C.%s"
                % (n(r["annual_mm"]), FULLM[hi], mm[hi], FULLM[lo], mm[lo], dm, "month" if dm == 1 else "months", "%g" % r["temp_c"], " Selected plantation region." if r.get("featured") else ""))
    bars = lambda r: "".join('<rect x="%d" y="%.1f" width="38" height="%.1f" rx="3" fill="var(--b)"/>' % (8 + i * 53, 180 - v / max(max(r["rain_mm"]), 1) * 176, v / max(max(r["rain_mm"]), 1) * 176) for i, v in enumerate(r["rain_mm"]))
    i0 = next(i for i, r in enumerate(R) if r["cc"] == B["home"])
    r0 = R[i0]
    body = [CSS % B, '<div class="pd">']
    body.append('<p class="pd-lead">Average monthly rainfall for %s places in %d tropical countries and territories, from NASA\'s POWER climate record (%s). '
                'Type a country or a town to see its twelve months. The wettest place on the list is %s, %s, at %s mm a year. The driest is %s, %s, at %s mm.</p>'
                % (n(len(R)), nc, e(per), e(wet["place"]), e(wet["country"]), n(wet["annual_mm"]), e(dry["place"]), e(dry["country"]), n(dry["annual_mm"])))
    body.append('<p class="pd-meta">Figures: NASA POWER climatology. Places: GeoNames. Updated %s.</p>' % nice_date(d["pulled"]))
    chips = "".join('<li><button type="button" class="pd-chip" data-i="%d" aria-pressed="%s">%s</button></li>' % (i, "true" if i == i0 else "false", e(r["place"]))
                    for i, r in enumerate(R) if r["cc"] == r0["cc"])
    body.append('<h2 id="explore">Find a country or a town</h2><div class="pd-band">'
                + finder("Country, region or town", "For example: %s" % ("Ghana" if brand == "kudzu" else "Sabah"), "%s places in %d countries. Start typing a name." % (n(len(R)), nc))
                + '<div class="pd-res"><h3 id="pd-rt">%s</h3><div class="pd-res2"><div class="pd-chart"><svg id="pd-bars" viewBox="0 0 640 180" role="img" aria-label="Monthly rainfall bars">%s</svg>'
                  '<div class="pd-axis">%s</div></div><div><p class="pd-out" id="pd-out">%s</p><p class="pd-meta" id="pd-ct">Places in %s</p><ul class="pd-chips" id="pd-plist">%s</ul>'
                  '<p><a id="pd-all" href="#c-%s">See the table for %s</a></p><p><a class="pd-btn2" id="pd-pf" href="/pages/%s?country=%s">%s country profile</a></p></div></div></div></div>'
                % (e(full(r0)), bars(r0), "".join("<span>%s</span>" % m[0] for m in MONTHS), e(says(r0)), e(r0["country"]), chips, r0["cc"].lower(), e(r0["country"]), H["hub"], slug(r0["country"]), e(r0["country"])))
    body.append('<ul class="pd-nav">' + "".join('<li><a href="#g-%s">%s</a></li>' % (slug(g), e(g)) for g in GROUPS) + '<li><a href="#plantation">Plantation regions</a></li></ul>')
    body.append('<h2 id="countries">Rainfall by country</h2><p>Open a country to see its places. Millimetres of rain in an average year, the wettest and driest months, and how many months get less than 100 mm. Tap a column heading to sort.</p>')
    head = '<thead><tr><th>Place</th><th>Year, mm</th><th>Wettest</th><th>Driest</th><th>Under 100 mm</th><th>Temp, C</th></tr></thead>'
    def prow(r):
        mm = r["rain_mm"]
        hi, lo = mm.index(max(mm)), mm.index(min(mm))
        return ('<tr><td>%s%s</td><td>%s</td><td>%s %s</td><td>%s %s</td><td>%d</td><td>%s</td></tr>'
                % (e(r["place"]), "<span>%s</span>" % e(r["region"]) if r["region"] != r["place"] else "", n(r["annual_mm"]), MONTHS[hi], n(mm[hi]), MONTHS[lo], n(mm[lo]), sum(1 for v in mm if v < 100), "%g" % r["temp_c"]))
    for g in GROUPS:
        ccs = sorted({r["cc"] for r in R if r["group"] == g}, key=lambda c: fold(by[c][0]["country"]))
        body.append('<h3 id="g-%s">%s: %d countries and territories</h3>' % (slug(g), e(g), len(ccs)))
        for cc in ccs:
            rows = by[cc]
            lo, hi = min(r["annual_mm"] for r in rows), max(r["annual_mm"] for r in rows)
            rng = ("%s mm a year" % n(lo)) if lo == hi else ("%s to %s mm a year" % (n(lo), n(hi)))
            body.append('<details id="c-%s"><summary>%s<span>%d %s, %s</span></summary><div class="pd-scroll"><table class="pd-pt pd-pl pd-sort">%s<tbody>%s</tbody></table></div></details>'
                        % (cc.lower(), e(rows[0]["country"]), len(rows), "place" if len(rows) == 1 else "places", rng, head, "".join(prow(r) for r in rows)))
    trs = ""
    for r in feat:
        mm = r["rain_mm"]
        hi, lo = mm.index(max(mm)), mm.index(min(mm))
        trs += ('<tr><td>%s<span>%s, %s</span></td><td>%s</td><td>%s %s</td><td>%s %s</td><td>%d</td><td>%s</td></tr>'
                % (e(r["place"]), e(r["region"]), e(r["country"]), n(r["annual_mm"]), MONTHS[hi], n(mm[hi]), MONTHS[lo], n(mm[lo]), sum(1 for v in mm if v < 100), "%g" % r["temp_c"]))
    body.append('<h2 id="plantation">Selected plantation regions</h2><p>%d districts known for oil palm, coconut, rubber, cocoa or banana, picked by hand. Millimetres. "Under 100 mm" counts the months in an average year with less than 100 mm of rain.</p>'
                '<div class="pd-scroll"><table class="pd-pt pd-pl pd-sort">%s<tbody>%s</tbody></table></div>' % (len(feat), head, trs))
    body.append('<div class="pd-box"><strong>How to read this.</strong> The values come from a climate model grid of about 50 km, read at the named town. They describe the average for the district, not a rain gauge on your estate, and hills or coasts nearby can differ a good deal. '
                'A country that lies partly outside the tropics is listed for its tropical part only. '
                'Any legume cover needs enough moisture and time to establish, so check local records before fixing a sowing date. The <a href="%s">climate suitability tool</a> gives a species ranking for your site.</div>' % B["climate"])
    body.append(credit('NASA Langley Research Center (LaRC) POWER Project, funded through the NASA Earth Science Directorate Applied Science Program, <a href="https://power.larc.nasa.gov/" rel="noopener">power.larc.nasa.gov</a>. Licence: CC BY 4.0. Climatology period: %s. '
                       'Place names and coordinates: <a href="https://www.geonames.org/" rel="noopener">GeoNames</a>, licence CC BY 4.0.' % e(per), "rainfall.csv", d["pulled"]))
    body.append(made(B, 'NASA POWER', 'for growers and planners who ask us when the rains come where they plant'))
    body.append(cite(B, H, "rain", "Tropical rainfall by region", d["pulled"]))
    qa = [("Which place on this list is the wettest?", "%s in %s, with about %s mm of rain in an average year (NASA POWER, %s)." % (wet["place"], wet["country"], n(wet["annual_mm"]), per)),
          ("Which place on this list is the driest?", "%s in %s, with about %s mm of rain in an average year (NASA POWER, %s)." % (dry["place"], dry["country"], n(dry["annual_mm"]), per)),
          ("Which countries are covered?", "%d countries and territories that have a national or regional capital between the Tropic of Cancer and the Tropic of Capricorn: %s." % (nc, ", ".join("%d in %s" % (ng[g], g if g != "Americas" else "the Americas") for g in GROUPS))),
          ("How were the places chosen?", "They are national capitals and the seats of first-level regions inside the tropics, taken from the GeoNames gazetteer, up to 12 for each country, plus %d plantation districts selected by hand." % len(feat)),
          ("How accurate is the rainfall data?", "It is a modelled average on a grid of about 50 km, not a station record. It is reliable for comparing regions and seasons, and less so for a single estate."),
          ("Can you add my town?", "Yes. Send us the name of the town through the contact page and it will be added at the next refresh.")]
    body.append(faq_html(qa))
    body.append(cta(B, "Tell us where the planting is and when the rains start. We will reply with a quotation and the seed quantity for your area.", "rain"))
    body.append(more(B, H, "rain"))
    body.append("</div>")
    body.append(dataset_ld(B, url, "Average monthly rainfall for %s places in %d tropical countries and territories" % (n(len(R)), nc),
                           "Average monthly and annual rainfall and mean temperature for %d places in %d tropical countries and territories, compiled from the NASA POWER climatology. Places are national and regional capitals from GeoNames plus selected plantation districts." % (len(R), nc),
                           "NASA Langley Research Center POWER Project", "https://power.larc.nasa.gov/", "https://creativecommons.org/licenses/by/4.0/", "rainfall.csv", d["pulled"], "2001/2025",
                           ["https://power.larc.nasa.gov/", "https://www.geonames.org/"]))
    body.append(faq_ld(qa))
    C = root("countries.json")
    al = {cc: fold(" ".join([ALIAS.get(cc, ""), C[cc]["iso3"]])) for cc in by}
    js = """(function(){@@LIB@@
var U='@@URL@@',AL=@@AL@@,M=@@M@@,D,busy,wait=[],T=track('rainfall'),QV=quote('rainfall');
function sl(p,c){return fold(p).replace(/ /g,'-')+'-'+c.toLowerCase()}
function show(i){var p=D.places[i],c=D.countries[p[0]],v=p.slice(6),m=Math.max.apply(null,v)||1,tot=0,hi=0,lo=0,dry=0,h='',ch='',j,b,a;
for(j=0;j<12;j++){tot+=v[j];if(v[j]>v[hi]){hi=j}if(v[j]<v[lo]){lo=j}if(v[j]<100){dry++}b=v[j]/m*176;h+=`<rect x=${8+j*53} y=${(180-b).toFixed(1)} width=38 height=${b.toFixed(1)} rx=3 fill=var(--b) />`}
document.getElementById('pd-bars').innerHTML=h;
document.getElementById('pd-rt').textContent=p[1]+(p[2]&&p[2]!=p[1]?', '+p[2]:'')+', '+c[1];
QV('Rainfall: '+document.getElementById('pd-rt').textContent);
document.getElementById('pd-out').textContent=tot.toLocaleString('en-US')+' mm in an average year. Wettest month '+M[hi]+' ('+v[hi]+' mm), driest '+M[lo]+' ('+v[lo]+' mm). '+dry+(dry==1?' month':' months')+' under 100 mm. Mean temperature '+p[4]+' C.'+(p[5]?' Selected plantation region.':'');
D.places.forEach(function(x,k){if(x[0]==p[0]){ch+='<li><button type=button class=pd-chip data-i='+k+' aria-pressed='+(k==i?'true':'false')+'>'+esc(x[1])+'</button></li>'}});
document.getElementById('pd-plist').innerHTML=ch;document.getElementById('pd-ct').textContent='Places in '+c[1];
a=document.getElementById('pd-all');a.setAttribute('href','#c-'+c[0].toLowerCase());a.textContent='See the table for '+c[1];a=document.getElementById('pd-pf');a.setAttribute('href','/pages/@@HUB@@?country='+fold(c[1]).replace(/ /g,'-'));a.textContent=c[1]+' country profile';
history.replaceState(null,'','#place='+sl(p[1],c[0]))}
function gj(u){function j(r){if(!r.ok){throw r.status}return r.json()}return fetch(u).then(j).catch(function(){return fetch(u.replace('cdn.jsdelivr.net/gh/','raw.githubusercontent.com/').replace('@main/','/main/')).then(j)})}function load(cb){if(D){if(cb){cb()}return}if(cb){wait.push(cb)}if(busy){return}busy=1;gj(U).then(function(j){D=j;var a=[],n={},i,p,c;
for(i=0;i<j.places.length;i++){n[j.places[i][0]]=(n[j.places[i][0]]||0)+1}
for(i=0;i<j.countries.length;i++){c=j.countries[i];a.push({t:c[1],s:n[i]+(n[i]==1?' place, ':' places, ')+c[2],k:fold(c[1])+' '+(AL[c[0]]||''),kind:'country',c:i})}
var rg={},ro=[];for(i=0;i<j.places.length;i++){p=j.places[i];if(p[2]){var rk=p[0]+'|'+p[2];if(!rg[rk]){rg[rk]={c:p[0],r:p[2],i:i,n:0,same:0};ro.push(rk)}rg[rk].n++;if(fold(p[1])==fold(p[2])){rg[rk].same=1}}}
ro.forEach(function(rk){var g=rg[rk];if(!g.same){a.push({t:g.r,s:'Region in '+j.countries[g.c][1]+', '+g.n+(g.n==1?' place':' places'),k:fold(g.r),kind:'region',i:g.i})}});
for(i=0;i<j.places.length;i++){p=j.places[i];c=j.countries[p[0]];a.push({t:p[1],s:(p[2]&&p[2]!=p[1]?p[2]+', ':'')+c[1],k:fold(p[1])+' '+fold(p[3]),kind:'place',i:i})}
F.set(a);wait.forEach(function(g){g()});wait=[]}).catch(function(){busy=0;F.fail()})}
function open(id){var d=document.getElementById(id);if(d&&d.tagName=='DETAILS'){d.open=true}return d}
var F=finder({page:'rainfall',none:'Try the country name or the nearest large town.',load:load,pick:function(it){var i;if(it.kind=='country'){for(i=0;i<D.places.length;i++){if(D.places[i][0]==it.c){break}}show(i);open('c-'+D.countries[it.c][0].toLowerCase())}else{show(it.i);if(it.kind=='region'){F.show(it.t)}}}});
document.getElementById('pd-plist').addEventListener('click',function(ev){var b=ev.target.closest('button');if(b){load(function(){show(+b.dataset.i)})}});
function hash(first){var h=location.hash.slice(1),d;if(h.indexOf('place=')==0){load(function(){var s=h.slice(6),i;for(i=0;i<D.places.length;i++){if(sl(D.places[i][1],D.countries[D.places[i][0]][0])==s){show(i);F.show(D.places[i][1]);document.getElementById('explore').scrollIntoView();if(first){T('link_arrival',D.places[i][1])}break}}})}
else if(h.indexOf('c-')==0){d=open(h);if(d){d.scrollIntoView();if(first){T('link_arrival',h)}}}}
window.addEventListener('hashchange',function(){hash(0)});hash(1);sortable()})();"""
    js = js.replace("@@LIB@@", LIB).replace("@@URL@@", CDN + "rain_lookup.json?v=" + d["pulled"].replace("-", "")).replace("@@AL@@", jsq(al)).replace("@@M@@", jsq(FULLM)).replace("@@HUB@@", H["hub"])
    body.append("<script>%s</script>" % js)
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
    body.append(made(B, 'OpenAlex', 'for agronomists and students looking for the published evidence on each species'))
    body.append(cite(B, H, "papers", "Cover crop research index", d["pulled"]))
    mx = max(order, key=lambda k: S[k]["total"])
    qa = [("Which legume cover crop has the most published research?", "%s, with %s journal articles and reviews indexed by OpenAlex that name it in the title or abstract." % (S[mx]["name"], n(S[mx]["total"]))),
          ("How many papers are there on Mucuna bracteata?", "OpenAlex indexes %s journal articles and reviews that name Mucuna bracteata in the title or abstract." % n(S["mb"]["total"])),
          ("How is the list kept current?", "A scheduled job queries OpenAlex each month and adds any newly indexed articles.")]
    body.append(faq_html(qa))
    body.append(cta(B, "We supply seed of all five species, germination- and purity-tested to ISTA and AOSA methods. Tell us the species and area and we will reply with a quotation.", "papers"))
    body.append(more(B, H, "papers"))
    body.append("</div>")
    body.append(dataset_ld(B, url, "Research index for tropical legume cover crops",
                           "Recent journal articles and reviews on Mucuna bracteata, Pueraria javanica, Calopogonium mucunoides, Calopogonium caeruleum and Centrosema pubescens, compiled from OpenAlex.",
                           "OpenAlex", "https://openalex.org/", "https://creativecommons.org/publicdomain/zero/1.0/", "papers.csv", d["pulled"], "../%s" % d["pulled"][:4]))
    body.append(faq_ld(qa))
    body.append("<script>(function(){" + CORE + "track('research index');quote('research index')})();</script>")
    return H["papers"], "".join(body)

def write_profiles():
    """One small file for the country block on the hub: rainfall summary and crop areas for each tropical country."""
    a, r = load("fao_area.json"), load("rainfall.json")
    C = root("countries.json")
    cc_of = {v["m49"]: k for k, v in C.items()}
    by = {}
    for x in r["regions"]:
        by.setdefault(x["cc"], []).append(x)
    crops = {}
    for k in ["oil-palm", "coconut", "rubber", "cocoa", "banana"]:
        c = a["crops"][k]
        ly = c["latest_year"]
        rk = sorted(((v[ly], nm) for nm, v in c["countries"].items() if ly in v), reverse=True)
        for i, (v, nm) in enumerate(rk):
            cc = cc_of.get(a["m49"].get(nm, ""))
            if cc in by:
                crops.setdefault(cc, {"fao": slug(nm), "rows": []})["rows"].append(
                    [c["name"], v, i + 1, len(rk), round(v / c["world"][ly] * 100, 1), pct(v, c["countries"][nm].get(str(int(ly) - 10))), c["flags"].get(nm, "")])
    out = {}
    for cc, rows in by.items():
        lead = next((x for x in rows if x.get("capital")), rows[0])
        lo, hi = min(rows, key=lambda x: x["annual_mm"]), max(rows, key=lambda x: x["annual_mm"])
        out[cc.lower()] = {"n": rows[0]["country"], "s": slug(rows[0]["country"]), "g": rows[0]["group"], "p": len(rows),
                           "lo": [lo["annual_mm"], lo["place"]], "hi": [hi["annual_mm"], hi["place"]],
                           "lead": [lead["place"], lead["region"], lead["temp_c"], lead["rain_mm"]],
                           "fao": crops.get(cc, {}).get("fao", ""), "crops": crops.get(cc, {}).get("rows", [])}
    with open(os.path.join(HERE, "data", "country_profiles.json"), "w", encoding="utf-8") as f:
        json.dump({"pulled": max(a["pulled"], r["pulled"]), "year": a["crops"]["oil-palm"]["latest_year"],
                   "note": "Rainfall: NASA POWER. Crop area: FAOSTAT area harvested. Rows: crop, hectares, world rank, countries ranked, world share %, change in ten years, FAO flag.",
                   "c": out}, f, ensure_ascii=False, separators=(",", ":"))

def page_hub(brand):
    B, H = BRANDS[brand], handles(brand)
    a, p, r, s = load("fao_area.json"), load("prices.json"), load("rainfall.json"), load("papers.json")
    url = "%s/pages/%s" % (B["base"], H["hub"])
    op = a["crops"]["oil-palm"]
    last = p["rows"][-1]
    R = r["regions"]
    by = {}
    for x in R:
        by.setdefault(x["cc"], []).append(x)
    every = {k for c in a["crops"].values() for k, v in c["countries"].items() if c["latest_year"] in v}
    cards = [("area", "Plantation area by country", "%s million hectares of oil palm were harvested worldwide in %s. Five crops, %d producing countries, 1961 to %s." % ("%.1f" % (op["world"][op["latest_year"]] / 1e6), op["latest_year"], len(every), op["latest_year"]), "FAOSTAT"),
             ("prices", "%s and commodity prices" % B["Fert"], "Urea averaged US$%s a tonne in %s %s. Monthly urea, DAP, potash, palm oil, coconut oil and rubber." % (n(last["urea"]), FULLM[int(last["month"][5:]) - 1], last["month"][:4]), "World Bank"),
             ("rain", "Tropical rainfall by region", "Average monthly rainfall for %s places in %d tropical countries and territories." % (n(len(R)), len(by)), "NASA POWER"),
             ("papers", "Cover crop research index", "%s indexed papers on the five legume cover crops, newest first." % n(sum(x["total"] for x in s["species"].values())), "OpenAlex")]
    body = [CSS % B, '<div class="pd">']
    body.append('<p class="pd-lead">Open figures for people who plan and manage tropical plantations: crop area, input and crop prices, rainfall and published research. '
                'Every number comes from a public source, carries its credit and is refreshed on a schedule.</p>')
    body.append('<div class="pd-band">' + finder("Find your country", "For example: %s" % ("Ghana" if brand == "kudzu" else "Indonesia"), "%d tropical countries and territories. Start typing a name." % len(by))
                + '<div class="pd-res" id="pd-prof"><h3 id="pd-hn">Country profiles</h3><div id="pd-ho"><p>Rainfall for %s places in %d tropical countries and territories, and plantation crop area for %d producing countries. '
                  'Type a country, or pick one from the list below, to see its rainfall and crop figures in one place.</p></div></div></div>'
                % (n(len(R)), len(by), len(every)))
    body.append('<div class="pd-cards">' + "".join('<div class="pd-card"><h3>%s</h3><p>%s</p><p class="pd-meta">Source: %s</p><a class="pd-btn" href="/pages/%s">Open</a></div>' % (e(t), e(dsc), src, H[k]) for k, t, dsc, src in cards) + "</div>")
    body.append('<h2 id="countries">Browse by country</h2><p>Pick a country to see its profile here: rainfall, crop areas and links to the full tables.</p>')
    for g in GROUPS:
        ccs = sorted({x["cc"] for x in R if x["group"] == g}, key=lambda c: fold(by[c][0]["country"]))
        lis = ""
        for cc in ccs:
            k = keys(cc, by[cc][0]["country"])
            lis += ('<li><a href="/pages/%s#c-%s" data-c="%s" data-s="%d %s, %s"%s>%s</a></li>'
                    % (H["rain"], cc.lower(), cc.lower(), len(by[cc]), "place" if len(by[cc]) == 1 else "places", e(g), ' data-k="%s"' % k if k else "", e(by[cc][0]["country"])))
        body.append('<details><summary>%s<span>%d countries and territories</span></summary><ul class="pd-ctry">%s</ul></details>' % (e(g), len(ccs), lis))
    body.append('<h2>Where the figures come from</h2><div class="pd-scroll"><table><thead><tr><th>Page</th><th>Source</th><th>Licence</th><th class="pd-hide">Refreshed</th></tr></thead><tbody>'
                '<tr><td>Plantation area</td><td><a href="https://www.fao.org/faostat/en/#data/QCL" rel="noopener">FAOSTAT</a>, Food and Agriculture Organization of the United Nations</td><td>CC BY 4.0</td><td class="pd-hide">Yearly</td></tr>'
                '<tr><td>Prices</td><td><a href="https://www.worldbank.org/en/research/commodity-markets" rel="noopener">World Bank Commodity Price Data</a></td><td>CC BY 4.0</td><td class="pd-hide">Monthly</td></tr>'
                '<tr><td>Rainfall</td><td><a href="https://power.larc.nasa.gov/" rel="noopener">NASA POWER</a>, Langley Research Center. Place names from <a href="https://www.geonames.org/" rel="noopener">GeoNames</a></td><td>CC BY 4.0</td><td class="pd-hide">Yearly</td></tr>'
                '<tr><td>Research index</td><td><a href="https://openalex.org/" rel="noopener">OpenAlex</a></td><td>CC0</td><td class="pd-hide">Monthly</td></tr></tbody></table></div>')
    body.append('<p>The cleaned tables and the script that collects them are public at <a href="%s" rel="noopener">github.com/%s</a>. You may reuse them under the same licences, with credit to the original source.</p>' % (GH, REPO))
    body.append(cite(B, H, "hub", "Tropical plantation data", max(a["pulled"], p["pulled"], r["pulled"], s["pulled"]), reuse=False))
    _tools = ('<h2>Planning tools</h2><p>The data pages sit beside our free calculators: the <a href="%s">Nitrogen Fixation Calculator</a>, the <a href="%s">Soil Erosion Calculator</a> and the <a href="%s">climate suitability tool</a>. <a href="%s">See all tools</a>.</p>' % (B["ncalc"], B["ecalc"], B["climate"], B["tools"]))
    if B["name"] in NOFREE:
        _tools = _tools.replace("our free calculators:", "our calculators:")
    body.append(_tools)
    body.append(cta(B, "We supply legume cover crop seed for oil palm, coconut and rubber plantings. Tell us the crop, the area and the country and we will reply with a quotation.", "hub"))
    body.append("</div>")
    body.append(jsonld({"@context": "https://schema.org", "@type": "DataCatalog", "name": "Tropical plantation data", "url": url,
                        "description": "Open data on tropical plantation crops compiled from FAOSTAT, the World Bank, NASA POWER and OpenAlex.",
                        "publisher": {"@type": "Organization", "name": B["co"], "url": B["base"]}, "dateModified": max(a["pulled"], p["pulled"], r["pulled"], s["pulled"]),
                        "dataset": [{"@type": "Dataset", "name": t, "description": dsc, "url": "%s/pages/%s" % (B["base"], H[k]),
                                     "license": CAT_SRC[k][2], "isAccessibleForFree": True,
                                     "creator": {"@type": "Organization", "name": CAT_SRC[k][0], "url": CAT_SRC[k][1]}} for k, t, dsc, _ in cards]}))
    js = """(function(){@@LIB@@
var T=track('data hub'),QV=quote('data hub'),U='@@URL@@',P,busy,wait=[],a=[],H0=document.getElementById('pd-ho').innerHTML,N0=document.getElementById('pd-hn').textContent,T0=document.title;
Array.prototype.forEach.call(document.querySelectorAll('.pd-ctry a'),function(l){a.push({t:l.textContent,s:l.dataset.s,k:fold(l.textContent)+' '+(l.dataset.k||''),kind:'country',c:l.dataset.c})});
function f(v){return Math.round(v).toLocaleString('en-US')}
function gj(u){function j(r){if(!r.ok){throw r.status}return r.json()}return fetch(u).then(j).catch(function(){return fetch(u.replace('cdn.jsdelivr.net/gh/','raw.githubusercontent.com/').replace('@main/','/main/')).then(j)})}function load(cb){if(P){cb();return}wait.push(cb);if(busy){return}busy=1;gj(U).then(function(j){P=j;wait.forEach(function(g){g()});wait=[]}).catch(function(){busy=0;wait=[];F.fail()})}
function show(cc,how){load(function(){var c=P.c[cc];if(!c){return}var v=c.lead[3],m=Math.max.apply(null,v)||1,h='',rows='',t=0,j,b,o;
for(j=0;j<12;j++){t+=v[j];b=v[j]/m*176;h+=`<rect x=${8+j*53} y=${(180-b).toFixed(1)} width=38 height=${b.toFixed(1)} rx=3 fill=var(--b) />`}
c.crops.forEach(function(r){rows+='<tr><td>'+r[0]+'</td><td>'+f(r[1])+'</td><td>'+r[2]+' of '+r[3]+'</td><td>'+r[4]+'%</td></tr>'});
o=`<p class=pd-meta>${esc(c.g)}. Rainfall for ${c.p} ${c.p==1?'place':'places'}${c.crops.length?', crop area for '+c.crops.length+(c.crops.length==1?' crop':' crops'):''}.</p>`
+`<div class=pd-res2><div class=pd-chart><svg viewBox='0 0 640 180' role=img aria-label='Monthly rainfall bars'>${h}</svg><div class=pd-axis><span>J</span><span>F</span><span>M</span><span>A</span><span>M</span><span>J</span><span>J</span><span>A</span><span>S</span><span>O</span><span>N</span><span>D</span></div></div>`
+`<div><p class=pd-out>${esc(c.lead[0])}: ${f(t)} mm of rain in an average year.${c.p>1?' Across '+c.p+' places the yearly total runs from '+f(c.lo[0])+' mm ('+esc(c.lo[1])+') to '+f(c.hi[0])+' mm ('+esc(c.hi[1])+').':''}</p>`
+`<p><a class=pd-btn2 data-cp-btn href=/pages/@@RAIN@@#c-${cc}>Rainfall table for ${esc(c.n)}</a></p></div></div>`;
if(rows){o+=`<p class=pd-meta>Area harvested in ${P.year}, FAOSTAT. Rank among producing countries and share of the world area.</p><div class=pd-scroll><table class='pd-pt pd-lock'><thead><tr><th>Crop</th><th>Hectares</th><th>Rank</th><th>Share</th></tr></thead><tbody>${rows}</tbody></table></div>`
+`<p><a class=pd-btn2 data-cp-btn href=/pages/@@AREA@@#country=${c.fao}>Crop area by year for ${esc(c.n)}</a></p>`}
o+=`<p><a class=pd-btn2 data-cp-btn href=#pd-quote>Request a quote for a planting in ${esc(c.n)}</a></p>`;
QV('Country profile: '+c.n);document.getElementById('pd-hn').textContent=c.n;document.getElementById('pd-ho').innerHTML=o;F.show(c.n);
document.title=c.n+' rainfall and crop area | Tropical Plantation Data';
if(how!='pop'&&new URLSearchParams(location.search).get('country')!=c.s){history.pushState({c:cc},'',location.pathname+'?country='+c.s)}
ga('country_view',{data_page:'data hub',data_action:how,data_label:c.n});
if(how!='search'){document.getElementById('pd-prof').scrollIntoView()}})}
function fromUrl(how){var s=new URLSearchParams(location.search).get('country');if(!s){document.getElementById('pd-hn').textContent=N0;document.getElementById('pd-ho').innerHTML=H0;document.title=T0;F.show('');return}
load(function(){var k;for(k in P.c){if(P.c[k].s==s){show(k,how);return}}})}
var F=finder({page:'data hub',none:'Try the English name of the country.',pick:function(it){show(it.c,'search')}});F.set(a);
document.querySelector('.pd').addEventListener('click',function(ev){var l=ev.target.closest('.pd-ctry a');if(l&&!ev.metaKey&&!ev.ctrlKey&&!ev.shiftKey){ev.preventDefault();show(l.dataset.c,'browse')}});
window.addEventListener('popstate',function(){fromUrl('pop')});
if(location.search.indexOf('country=')>=0){fromUrl('link')}})();"""
    js = (js.replace("@@LIB@@", LIB).replace("@@URL@@", CDN + "country_profiles.json?v=" + max(a["pulled"], r["pulled"]).replace("-", ""))
          .replace("@@RAIN@@", H["rain"]).replace("@@AREA@@", H["area"]).replace("@@CONTACT@@", B["contact"]))
    body.append("<script>%s</script>" % js)
    return H["hub"], "".join(body)

NAMES = ["pd-barcell", "pd-scroll", "pd-stats", "pd-cards", "pd-btn2", "pd-chart", "pd-lead", "pd-meta", "pd-stat", "pd-card", "pd-axis",
         "pd-pick", "pd-list", "pd-hide", "pd-nav", "pd-key", "pd-box", "pd-btn", "pd-cta", "pd-bar", "pd-r",
         "pd-find", "pd-cb", "pd-x", "pd-lb", "pd-hint", "pd-res2", "pd-res", "pd-chips", "pd-chip", "pd-pt", "pd-pl", "pd-n", "pd-sort",
         "pd-swipe", "pd-wide", "pd-band", "pd-lock", "pd-ctry",
         "pd-qf", "pd-fg", "pd-fr", "pd-fh", "pd-req", "pd-opt", "pd-fn", "pd-hp", "pd-ok"]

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
        short = "qz"[i // 26] + chr(97 + i % 26)
        body = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(nm), short, body)
    return body

US = [("Licence", "License"), ("licence", "license"), ("a tonne", "a metric ton"), ("per tonne", "per metric ton"),
      ("Millimetres", "Millimeters"), ("millimetres", "millimeters"), ("modelled", "modeled"), ("kilogram", "kilogram")]

def american(body):
    for a, b in US:
        body = body.replace(a, b)
    return body

META = {
    "hub": ("Tropical Plantation Data", "Tropical Plantation Data: Area, Prices, Rainfall, Research", "Open data for tropical plantations: crop area by country, {fert} and commodity prices, rainfall for 144 countries and a cover crop research index."),
    "area": ("Plantation Area by Country", "Oil Palm, Coconut and Rubber Area by Country (FAOSTAT)", "Harvested area of oil palm, coconut, rubber, cocoa and banana for every producing country, 1961 to the latest year. FAOSTAT figures with a country search."),
    "prices": ("{Fert} and Commodity Prices", "Urea, {Fert} and Palm Oil Prices by Month (World Bank)", "Monthly world prices for urea, DAP, potash, palm oil, coconut oil and rubber, with ten-year charts. World Bank Commodity Price Data, refreshed monthly."),
    "rain": ("Tropical Rainfall by Region", "Monthly Rainfall in 144 Tropical Countries (NASA POWER)", "Average monthly rainfall for more than 900 places in 144 tropical countries across Asia, Africa, the Americas and the Pacific. Search by country or town."),
    "papers": ("Cover Crop Research Index", "Legume Cover Crop Research Index: Mucuna, Pueraria and More", "The newest journal articles on Mucuna bracteata, Pueraria javanica, Calopogonium and Centrosema cover crops, with links to each paper. From OpenAlex."),
}

if __name__ == "__main__":
    write_profiles()
    manifest = {}
    hits = {}
    for brand in BRANDS:
        out = os.path.join(HERE, "site", brand)
        os.makedirs(out, exist_ok=True)
        H = handles(brand)
        manifest[brand] = {}
        charts = {}  # (language or "", file name) -> a finished chart file of this store

        def draw():
            for b2, ekey, fname, svg in EMBEDS:
                if b2 != brand or ("", fname) in charts:
                    continue
                fit = phone_fit if fname.endswith("-phone.svg") else svg_fit
                assert not any(c in svg for c in ("—", "–")), "dash in chart " + fname
                # the English files of the Kudzu store use its American wording, as its pages do
                charts[("", fname)] = fit(american(svg) if brand == "kudzu" else svg)
                for lang in languages.LANGS[brand]:
                    ts = languages.translate(svg, brand, ekey, lang, hits.setdefault((brand, lang), {}))
                    assert not any(c in ts for c in ("—", "–")), "dash in chart %s %s" % (lang, fname)
                    charts[(lang, fname)] = fit(ts)

        def sized(body, lang):
            return re.sub(r"@@PH:([\w.-]+)@@", lambda m: re.search(r'viewBox="0 0 \d+ (\d+)"', charts[(lang, m.group(1))]).group(1), body)

        for key, fn in (("hub", page_hub), ("area", page_area), ("prices", page_prices), ("rain", page_rain), ("papers", page_papers)):
            handle, body = fn(brand)
            draw()
            raw = body
            body = sized(body.replace("@@LP@@", "").replace("@@EL@@", ""), "")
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
            # The same page in the store's other languages (languages.py): only the fixed wording changes.
            manifest[brand][key]["languages"] = {}
            for lang in languages.LANGS[brand]:
                tb = transit(shrink(themefit(languages.translate(sized(raw.replace("@@LP@@", "/" + lang).replace("@@EL@@", lang + "/"), lang), brand, key, lang, hits.setdefault((brand, lang), {})))))
                bad = [c for c in ("—", "–") if c in tb]
                assert not bad, "dash found in %s %s %s" % (brand, lang, key)
                os.makedirs(os.path.join(out, lang), exist_ok=True)
                with open(os.path.join(out, lang, handle + ".html"), "w", encoding="utf-8") as f:
                    f.write(tb)
                lt, lst, lsd = languages.META[key][lang]
                assert len(lst) <= 60 and len(lsd) <= 160, "search title or description too long: %s %s %s" % (brand, lang, key)
                manifest[brand][key]["languages"][lang] = {"title": lt, "seo_title": lst, "seo_description": lsd, "bytes": len(tb.encode("utf-8"))}
        # the chart files other sites embed: site/embed/<brand>/<file>.svg and site/embed/<brand>/<lang>/<file>.svg
        emb = os.path.join(HERE, "site", "embed", brand)
        for (lang, fname), svg in charts.items():
            os.makedirs(os.path.join(emb, lang), exist_ok=True)
            with open(os.path.join(emb, lang, fname), "w", encoding="utf-8") as f:
                f.write(svg)
        missing = languages.unused(hits, brand)
        assert not missing, "wording not found, update languages.py:\n" + "\n".join(missing)
    with open(os.path.join(HERE, "site", "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
    print(json.dumps({b: {k: v["bytes"] for k, v in m.items()} for b, m in manifest.items()}))
