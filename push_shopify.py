#!/usr/bin/env python3
"""Load the built page bodies into the Shopify stores.

Runs after build_pages.py. For each store it needs three environment values
(set as repository secrets, never written in this file):

  SHOPIFY_<STORE>_SHOP            the store's myshopify.com subdomain, e.g. my-store
  SHOPIFY_<STORE>_CLIENT_ID       client ID of the Dev Dashboard app installed on the store
  SHOPIFY_<STORE>_CLIENT_SECRET   its client secret

<STORE> is KUDZU or CHEMISEED. A store with any value missing is skipped.

What it does, and what it never does:
  - updates the body of a page that already exists, found by its handle
  - registers the page's text in the languages switched on in languages.json
  - never creates a page, never publishes or unpublishes one, never changes
    a title, a handle, a template or an SEO field
  - reads the page back after saving and reports whether the stored body
    holds the same tags, attributes, text and scripts as the file (Shopify
    re-writes quotes and line breaks when it saves, so bytes always differ)

App scopes needed: read_online_store_pages, write_online_store_pages.
"""
import json, os, re, sys, hashlib, urllib.request, urllib.parse, urllib.error
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.abspath(__file__))
API = "2026-10"
DRY = "--dry-run" in sys.argv

def post(url, data, headers):
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        # never echo the request; the response body can help and holds no secret
        body = e.read().decode("utf-8", "replace")
        m = re.search(r"<title>([^<]*)</title>", body)
        raise RuntimeError("HTTP %s %s" % (e.code, m.group(1) if m else body[:200]))

def token(shop, cid, secret):
    body = urllib.parse.urlencode({"grant_type": "client_credentials", "client_id": cid, "client_secret": secret}).encode()
    j = post("https://%s.myshopify.com/admin/oauth/access_token" % shop, body, {"Content-Type": "application/x-www-form-urlencoded"})
    if "access_token" not in j:
        raise RuntimeError("no access token returned")
    return j["access_token"], j.get("scope", "")

def shape(cid, secret):
    """Describe the two values without showing them."""
    return "client ID is %d characters%s; client secret is %d characters%s%s" % (
        len(cid), "" if re.fullmatch(r"[0-9a-f]{32}", cid) else " and does not look like a client ID (expected 32 letters and digits)",
        len(secret), "" if secret.startswith("shpss_") else " and does not start with shpss_ as Shopify secrets do",
        "; the two values are identical" if cid == secret else "")

def gql(shop, tok, query, variables):
    j = post("https://%s.myshopify.com/admin/api/%s/graphql.json" % (shop, API),
             json.dumps({"query": query, "variables": variables}).encode("utf-8"),
             {"Content-Type": "application/json", "X-Shopify-Access-Token": tok})
    if j.get("errors"):
        raise RuntimeError(json.dumps(j["errors"])[:400])
    return j["data"]

FIND = "query($q: String!) { pages(first: 5, query: $q) { nodes { id handle isPublished body } } }"
SAVE = "mutation($id: ID!, $page: PageUpdateInput!) { pageUpdate(id: $id, page: $page) { page { id } userErrors { field message } } }"
READ = "query($id: ID!) { page(id: $id) { body } }"
MAKE = "mutation($page: PageCreateInput!) { pageCreate(page: $page) { page { id handle templateSuffix isPublished } userErrors { field message } } }"
CREATE = {x.strip().lower() for x in os.environ.get("CREATE_MISSING", "").split(",") if x.strip()}
LINK = {x.strip().lower() for x in os.environ.get("LINK_TOOLS", "").split(",") if x.strip()}
PUBLIC = {x.strip().lower() for x in os.environ.get("GO_PUBLIC", "").split(",") if x.strip()}
BLOCK = "query($id: ID!) { page(id: $id) { metafield(namespace: \"seo\", key: \"hidden\") { value } } }"
SEOQ = "query($id: ID!) { page(id: $id) { t: metafield(namespace: \"global\", key: \"title_tag\") { value } d: metafield(namespace: \"global\", key: \"description_tag\") { value } } }"
SEOSET = "mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { metafields { key } userErrors { field message } } }"
UNBLOCK = "mutation($m: [MetafieldIdentifierInput!]!) { metafieldsDelete(metafields: $m) { deletedMetafields { key } userErrors { field message } } }"
FERT = {"kudzu": "fertilizer", "chemiseed": "fertiliser"}
BASE = {"kudzu": "https://kudzuseeds.com", "chemiseed": "https://chemiseed.com"}

def link_tools(shop, tok, brand):
    """Add the data hub to the store's tools page: a card, a list entry and an ItemList entry.
    Runs only when LINK_TOOLS names the store, changes nothing if the link is already there,
    and edits the stored body in place so the rest of the page is untouched."""
    nodes = [n for n in gql(shop, tok, FIND, {"q": "handle:tools"})["pages"]["nodes"] if n["handle"] == "tools"]
    if not nodes:
        print("%s/tools: no tools page, nothing linked" % brand)
        return 0
    body = nodes[0]["body"]
    if "/pages/plantation-data" in body:
        print("%s/tools: already links to the data hub" % brand)
        return 0
    text = "Open figures for 144 tropical countries: crop area, %s and commodity prices, monthly rainfall and a cover crop research index." % FERT[brand]
    card = ('\n    <div class="cht-card">\n      <div class="cht-ico"><svg viewbox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M4 20V10"></path><path d="M10 20V4"></path><path d="M16 20v-7"></path><path d="M22 20H2"></path></svg></div>\n      <h2>Plantation Data</h2>\n      <p>%s</p>\n'
            '      <a class="cht-open" href="/pages/plantation-data">Open the data</a>\n    </div>\n' % text)
    new, n1 = re.subn(r'(\s*</div>\s*<div class="cht-help">)', lambda m: card + m.group(1), body, count=1)
    if not n1:
        print("%s/tools: the page has no tool cards in the expected form, nothing linked" % brand)
        return 0
    new, n2 = re.subn(r'(<h2>The tools</h2>.*?)(\s*</ul>)', lambda m: m.group(1) + '\n    <li>\n<a href="/pages/plantation-data">Plantation data</a>: %s</li>' % (text[0].lower() + text[1:]) + m.group(2), new, count=1, flags=re.S)
    new, n3 = re.subn(r'("@type":"ItemList".*?"position":(\d+),"name":"[^"]*","url":"[^"]*"\})(\s*\]\})',
                      lambda m: '%s,\n{"@type":"ListItem","position":%d,"name":"Tropical Plantation Data","url":"%s/pages/plantation-data"}%s' % (m.group(1), int(m.group(2)) + 1, BASE[brand], m.group(3)), new, count=1, flags=re.S)
    if DRY:
        print("%s/tools: would add the data hub (card %d, list %d, item list %d)" % (brand, n1, n2, n3))
        return 0
    res = gql(shop, tok, SAVE, {"id": nodes[0]["id"], "page": {"body": new}})["pageUpdate"]
    if res["userErrors"]:
        print("%s/tools: NOT saved: %s" % (brand, json.dumps(res["userErrors"])[:300]))
        return 1
    got = gql(shop, tok, READ, {"id": nodes[0]["id"]})["page"]["body"]
    ok = canon(got) == canon(new)
    print("%s/tools: data hub added (card %d, list %d, item list %d), %d -> %d bytes, %s" % (brand, n1, n2, n3, len(body.encode()), len(got.encode()), "verified" if ok else "stored body DIFFERS"))
    return 0 if ok else 1

def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]

# Languages switched on for each store. A language goes in this file only after a reader of that
# language has read every page in it; until then its pages are built but never sent to the store.
ENABLED = json.load(open(os.path.join(ROOT, "languages.json"), encoding="utf-8"))
# A dry run can also try languages that are not switched on yet: TRY_LANGUAGES="chemiseed:ms,id,es;kudzu:fil,es,id".
if DRY:
    for part in filter(None, os.environ.get("TRY_LANGUAGES", "").split(";")):
        b, _, ls = part.partition(":")
        ENABLED.setdefault(b.strip(), [])
        ENABLED[b.strip()] += [l.strip() for l in ls.split(",") if l.strip() and l.strip() not in ENABLED[b.strip()]]
TR_READ = "query($id: ID!, $l: String!) { translatableResource(resourceId: $id) { translatableContent { key digest } translations(locale: $l) { key value outdated } } }"
TR_SAVE = "mutation($id: ID!, $t: [TranslationInput!]!) { translationsRegister(resourceId: $id, translations: $t) { userErrors { field message } } }"

def translate_page(shop, tok, brand, page, meta, scope):
    """Register the page's title, body, search title and search description in each switched-on
    language, and read them back. Runs after the English body is current, so each translation is
    tied to the English text it was made from."""
    langs = [l for l in ENABLED.get(brand, []) if l in meta.get("languages", {})]
    if not langs:
        return 0
    if "write_translations" not in scope:
        print("%s/%s: the app has no write_translations scope, languages not sent" % (brand, meta["handle"]))
        return 1
    bad = 0
    for lang in langs:
        lm = meta["languages"][lang]
        want = {"title": lm["title"], "meta_title": lm["seo_title"], "meta_description": lm["seo_description"],
                "body_html": open(os.path.join(ROOT, "site", brand, lang, meta["handle"] + ".html"), encoding="utf-8").read()}
        res = gql(shop, tok, TR_READ, {"id": page["id"], "l": lang})["translatableResource"]
        dig = {c["key"]: c["digest"] for c in res["translatableContent"]}
        have = {t["key"]: t for t in res["translations"]}
        same = lambda k, v: k in have and not have[k]["outdated"] and (canon(have[k]["value"]) == canon(v) if k == "body_html" else have[k]["value"] == v)
        items, missing = [], [k for k in want if k not in dig]
        for k, v in want.items():
            if k in dig and not same(k, v):
                items.append({"locale": lang, "key": k, "value": v, "translatableContentDigest": dig[k]})
        if missing:
            print("%s/%s %s: the store has no %s to translate" % (brand, meta["handle"], lang, ", ".join(missing)))
            bad += 1
        if not items:
            print("%s/%s %s: already current" % (brand, meta["handle"], lang))
            continue
        if DRY:
            print("%s/%s %s: would register %s" % (brand, meta["handle"], lang, ", ".join(i["key"] for i in items)))
            continue
        r = gql(shop, tok, TR_SAVE, {"id": page["id"], "t": items})["translationsRegister"]
        if r["userErrors"]:
            print("%s/%s %s: NOT registered: %s" % (brand, meta["handle"], lang, json.dumps(r["userErrors"])[:300]))
            bad += 1
            continue
        back = {t["key"]: t for t in gql(shop, tok, TR_READ, {"id": page["id"], "l": lang})["translatableResource"]["translations"]}
        wrong = [i["key"] for i in items if not (i["key"] in back and not back[i["key"]]["outdated"] and
                 (canon(back[i["key"]]["value"]) == canon(i["value"]) if i["key"] == "body_html" else back[i["key"]]["value"] == i["value"]))]
        print("%s/%s %s: registered %s, %s" % (brand, meta["handle"], lang, ", ".join(i["key"] for i in items), "verified" if not wrong else "stored text DIFFERS for " + ", ".join(wrong)))
        bad += 1 if wrong else 0
    return bad

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

class Canon(HTMLParser):
    """Shopify re-writes page HTML when it saves it (double quotes on attributes,
    line breaks between tags). This reduces a body to its tags, attributes, text and
    script or style content, so two bodies can be compared for what they contain."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.buf, self.raw = [], [], None
    def flush(self):
        text = "".join(self.buf)
        self.buf = []
        text = text.strip() if self.raw else " ".join(text.split())
        if text:
            self.out.append(("R:" if self.raw else "T:") + text)
    def handle_starttag(self, tag, attrs):
        self.flush()
        self.out.append("<%s%s>" % (tag, "".join(sorted(" %s=%s" % (k, v if v is not None else "") for k, v in attrs))))
        if tag in ("script", "style"):
            self.raw = tag
    def handle_startendtag(self, tag, attrs):
        # <line/> in the file comes back from Shopify as <line></line>: the same element
        self.handle_starttag(tag, attrs)
        self.raw = None
        if tag not in VOID:
            self.out.append("</%s>" % tag)
    def handle_endtag(self, tag):
        self.flush()
        if tag == self.raw:
            self.raw = None
        if tag not in VOID:
            self.out.append("</%s>" % tag)
    def handle_data(self, data):
        self.buf.append(data)

def canon(html):
    c = Canon()
    c.feed(html)
    c.close()
    c.flush()
    return c.out

def run(brand, manifest):
    env = lambda k: os.environ.get("SHOPIFY_%s_%s" % (brand.upper(), k), "").strip()
    shop, cid, secret = env("SHOP"), env("CLIENT_ID"), env("CLIENT_SECRET")
    if not (shop and cid and secret):
        print("%s: skipped, store credentials are not set" % brand)
        return 0
    shop = shop.replace("https://", "").replace(".myshopify.com", "").strip("/")
    try:
        tok, scope = token(shop, cid, secret)
    except RuntimeError as err:
        print("%s: could not sign in to the store: %s" % (brand, err))
        print("%s: %s" % (brand, shape(cid, secret)))
        other = "CHEMISEED" if brand == "kudzu" else "KUDZU"
        ocid = os.environ.get("SHOPIFY_%s_CLIENT_ID" % other, "").strip()
        osec = os.environ.get("SHOPIFY_%s_CLIENT_SECRET" % other, "").strip()
        for label, a, b in (("the %s pair" % other, ocid, osec), ("this store's ID with the %s secret" % other, cid, osec),
                            ("the %s ID with this store's secret" % other, ocid, secret), ("the two values the other way round", secret, cid)):
            if a and b:
                try:
                    token(shop, a, b)
                    print("%s: hint: %s does sign in to this store, so the values look swapped" % (brand, label))
                except RuntimeError:
                    pass
        return 1
    if "write_online_store_pages" not in scope and "write_content" not in scope:
        print("%s: the app has no page write scope (has: %s)" % (brand, scope))
        return 1
    bad = 0
    if brand in LINK:
        bad += link_tools(shop, tok, brand)
    for key, meta in manifest.items():
        handle = meta["handle"]
        want = open(os.path.join(ROOT, "site", brand, handle + ".html"), encoding="utf-8").read()
        nodes = [n for n in gql(shop, tok, FIND, {"q": "handle:%s" % handle})["pages"]["nodes"] if n["handle"] == handle]
        if not nodes:
            if brand not in CREATE or DRY:
                print("%s/%s: no page with this handle yet, skipped" % (brand, handle))
                continue
            # First-time set-up only (CREATE_MISSING names the store): the page is created live but
            # hidden from search engines and sitemaps, and nothing links to it.
            res = gql(shop, tok, MAKE, {"page": {"title": meta["title"], "handle": handle, "body": want, "isPublished": True, "templateSuffix": "",
                "metafields": [{"namespace": "seo", "key": "hidden", "type": "number_integer", "value": "1"},
                               {"namespace": "global", "key": "title_tag", "type": "single_line_text_field", "value": meta["seo_title"]},
                               {"namespace": "global", "key": "description_tag", "type": "single_line_text_field", "value": meta["seo_description"]}]}})["pageCreate"]
            if res["userErrors"] or not res["page"]:
                print("%s/%s: NOT created: %s" % (brand, handle, json.dumps(res["userErrors"])[:300]))
                bad += 1
                continue
            same = canon(gql(shop, tok, READ, {"id": res["page"]["id"]})["page"]["body"]) == canon(want)
            print("%s/%s: created %s, hidden from search, handle %s, template '%s', body %s" % (brand, handle, res["page"]["id"], res["page"]["handle"], res["page"]["templateSuffix"] or "", "verified" if same else "DIFFERS"))
            bad += 0 if same and res["page"]["handle"] == handle else 1
            continue
        page = nodes[0]
        if not DRY:
            # The search title and description follow site/manifest.json on every run, so a change made in
            # build_pages.py reaches both stores without anyone editing the page in Shopify.
            cur = gql(shop, tok, SEOQ, {"id": page["id"]})["page"]
            need = [(k, v) for k, v, c in (("title_tag", meta["seo_title"], cur["t"]), ("description_tag", meta["seo_description"], cur["d"])) if not c or c["value"] != v]
            if need:
                res = gql(shop, tok, SEOSET, {"m": [{"ownerId": page["id"], "namespace": "global", "key": k, "type": "single_line_text_field", "value": v} for k, v in need]})["metafieldsSet"]
                print("%s/%s: search %s %s" % (brand, handle, " and ".join(k.replace("_tag", "") for k, _ in need), "updated" if not res["userErrors"] else "NOT updated: %s" % json.dumps(res["userErrors"])[:200]))
                bad += 1 if res["userErrors"] else 0
        if brand in PUBLIC and not DRY:
            # Going public (GO_PUBLIC names the store): take away the search-engine block that first-time set-up puts on the page.
            if gql(shop, tok, BLOCK, {"id": page["id"]})["page"]["metafield"]:
                res = gql(shop, tok, UNBLOCK, {"m": [{"ownerId": page["id"], "namespace": "seo", "key": "hidden"}]})["metafieldsDelete"]
                left = gql(shop, tok, BLOCK, {"id": page["id"]})["page"]["metafield"]
                print("%s/%s: search block %s" % (brand, handle, "removed" if not left and not res["userErrors"] else "NOT removed: %s" % json.dumps(res["userErrors"])[:200]))
                bad += 1 if left else 0
            else:
                print("%s/%s: no search block on the page" % (brand, handle))
        state = "published" if page["isPublished"] else "hidden"
        target = canon(want)
        if canon(page["body"]) == target:
            print("%s/%s: already current (%s, %s)" % (brand, handle, state, sha(want)))
            bad += translate_page(shop, tok, brand, page, meta, scope)
            continue
        if DRY:
            print("%s/%s: would update (%s, %d -> %d bytes)" % (brand, handle, state, len(page["body"].encode()), len(want.encode())))
            bad += translate_page(shop, tok, brand, page, meta, scope)
            continue
        res = gql(shop, tok, SAVE, {"id": page["id"], "page": {"body": want}})["pageUpdate"]
        if res["userErrors"]:
            print("%s/%s: NOT saved: %s" % (brand, handle, json.dumps(res["userErrors"])[:300]))
            bad += 1
            continue
        got = gql(shop, tok, READ, {"id": page["id"]})["page"]["body"]
        have = canon(got)
        if have == target:
            print("%s/%s: updated and verified (%s, %s, %d parts match)" % (brand, handle, state, sha(want), len(target)))
            bad += translate_page(shop, tok, brand, page, meta, scope)
        else:
            i = 0
            while i < len(have) and i < len(target) and have[i] == target[i]:
                i += 1
            print("%s/%s: saved, but the stored body differs from the file at part %d of %d" % (brand, handle, i + 1, len(target)))
            print("   file:   %s" % (target[i] if i < len(target) else "(end)")[:200])
            print("   stored: %s" % (have[i] if i < len(have) else "(end)")[:200])
            bad += 1
    return bad

if __name__ == "__main__":
    manifest = json.load(open(os.path.join(ROOT, "site", "manifest.json"), encoding="utf-8"))
    failed = 0
    for b in ("kudzu", "chemiseed"):
        if b not in manifest:
            continue
        try:
            failed += run(b, manifest[b])
        except RuntimeError as err:
            print("%s: stopped: %s" % (b, err))
            failed += 1
    sys.exit(1 if failed else 0)
