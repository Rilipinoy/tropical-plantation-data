#!/usr/bin/env python3
"""Exact wording changes on store content, with a dry run first.

Reads each patches/*.json whose "active" is true:

  {"store": "kudzu", "active": true, "apply": false, "languages": ["fil", "es", "id"],
   "rules": [{"id": "n1-en", "locale": "en", "find": "<regular expression>", "put": "<replacement>"}]}

A rule's "locale" is a language code or "*". "types" (page, article, product, collection,
metafield, policy) and "handles" (a list of handles the rule is limited to) are optional. A rule with "note": true only reports and never changes text.

"refresh": [{"type": "page", "handle": "<handle>", "locale": "es"}] (optional "key", default body_html)
registers that translation again, unchanged, against the current default-language text. It clears the
"outdated" mark that a change to the default-language text leaves on a translation that did not need
that change. Use it only after checking that the translation is current. "report_outdated": true lists
every translation the store marks outdated in the report's "outdated" field (17 Dec 2026).

Dry run ("apply": false) changes nothing and writes patches/reports/<file>.dry.json.
Apply ("apply": true) saves the default-language text with the resource's own update,
registers the translated text for each other language, keeps the text as it was under
patch_backup/ (stored by the workflow as an artifact), scans again, and writes
patches/reports/<file>.applied.json.

It signs in the same way as push_shopify.py. What the app's scopes do not cover is reported
and left alone: pages need write_online_store_pages or write_content, articles write_content,
products and collections write_products, other languages read_translations and
write_translations. Titles, search titles and descriptions, and metafields in the default
language are reported only, never written. Policies (type "policy", handle = the number at the end
of the policy's id): other languages only; the default-language policy text is reported, never
written (1 Jan 2027).
"""
import json, os, re, sys, glob, time
from push_shopify import token, gql, ROOT

PRIMARY = "en"
KINDS = {
    "PAGE": ("page", "pages", "body", ("write_online_store_pages", "write_content"), "pageUpdate",
             "mutation($id: ID!, $v: String!) { pageUpdate(id: $id, page: {body: $v}) { userErrors { field message } } }"),
    "ARTICLE": ("article", "articles", "body", ("write_content",), "articleUpdate",
                "mutation($id: ID!, $v: HTML!) { articleUpdate(id: $id, article: {body: $v}) { userErrors { field message } } }"),
    "PRODUCT": ("product", "products", "descriptionHtml", ("write_products",), "productUpdate",
                "mutation($id: ID!, $v: String!) { productUpdate(product: {id: $id, descriptionHtml: $v}) { userErrors { field message } } }"),
    "COLLECTION": ("collection", "collections", "descriptionHtml", ("write_products",), "collectionUpdate",
                   "mutation($id: ID!, $v: String!) { collectionUpdate(input: {id: $id, descriptionHtml: $v}) { userErrors { field message } } }"),
    "METAFIELD": ("metafield", None, None, (), None, None),
    "SHOP_POLICY": ("policy", None, None, (), None, None),
}
TR_GET = "query($id: ID!) { translatableResource(resourceId: $id) { translatableContent { key digest } } }"
TR_SET = "mutation($id: ID!, $t: [TranslationInput!]!) { translationsRegister(resourceId: $id, translations: $t) { userErrors { field message } } }"

def call(shop, tok, q, v):
    for i in range(6):
        try:
            return gql(shop, tok, q, v)
        except RuntimeError as e:
            s = str(e)
            if "THROTTLED" in s or "HTTP 429" in s or "HTTP 50" in s:
                time.sleep(3 + 3 * i)
                continue
            raise
    raise RuntimeError("still throttled after six tries")

def paged(shop, tok, q, root):
    cur = None
    while True:
        d = call(shop, tok, q, {"c": cur})[root]
        for n in d["nodes"]:
            yield n
        if not d["pageInfo"]["hasNextPage"]:
            return
        cur = d["pageInfo"]["endCursor"]

def work(text, rules, loc, short, handle=None):
    hits = []
    for r in rules:
        if r.get("locale", "*") not in ("*", loc):
            continue
        if r.get("handles") and handle not in r["handles"]:
            continue
        if r.get("types") and short not in r["types"]:
            continue
        ms = list(r["rx"].finditer(text))
        if not ms:
            continue
        m = ms[0]
        hits.append({"rule": r["id"], "n": len(ms), "matched": sorted({x.group(0)[:90] for x in ms})[:8],
                     "near": text[max(0, m.start() - 80):m.end() + 80], "note": bool(r.get("note"))})
        if not r.get("note"):
            text = r["rx"].sub(r["put"], text)
    return text, hits

def scan(p, name, shop, tok, have, apply):
    rules, langs = p["rules"], p.get("languages", [])
    rep = {"rows": [], "check": [], "errors": [], "skipped": [], "saved": 0, "outdated": []}
    tr_read = bool(have & {"read_translations", "write_translations"})
    tr_write = "write_translations" in have
    if not tr_read:
        rep["skipped"].append("other languages: the app has no read_translations scope")
        langs = []
    elif apply and not tr_write:
        rep["skipped"].append("other languages: the app has no write_translations scope")

    def keep(short, handle, loc, key, old):
        d = os.path.join(ROOT, "patch_backup", name, short)
        os.makedirs(d, exist_ok=True)
        f = re.sub(r"[^A-Za-z0-9_.-]", "_", "%s.%s.%s.html" % (handle, loc, key))
        open(os.path.join(d, f), "w", encoding="utf-8").write(old)

    def one(kind, rid, handle, content, trans):
        short, can = KINDS[kind][0], KINDS[kind][5] and bool(have & set(KINDS[kind][3]))
        en_new, tr_new = None, {}
        for key, val in content.items():
            if not val:
                continue
            new, hits = work(val, rules, PRIMARY, short, handle)
            body = key == "body_html" and KINDS[kind][5]
            for h in hits:
                h.update(type=short, handle=handle, locale=PRIMARY, key=key,
                         action="note" if h["note"] else ("change" if body and can else ("no scope" if body else "by hand")))
                rep["rows"].append(h)
            if new != val and body:
                en_new = (val, new)
        for loc, kv in trans.items():
            for key, val in kv.items():
                if not val:
                    continue
                new, hits = work(val, rules, loc, short, handle)
                for h in hits:
                    h.update(type=short, handle=handle, locale=loc, key=key,
                             action="note" if h["note"] else ("change" if tr_write else "no scope"))
                    rep["rows"].append(h)
                if new != val:
                    tr_new[(loc, key)] = (val, new)
            if en_new and kv.get("body_html") and (loc, "body_html") not in tr_new:
                rep["check"].append({"type": short, "handle": handle, "locale": loc})
        for rf in p.get("refresh", []):
            if rf.get("type") == short and rf.get("handle") == handle:
                loc, key = rf.get("locale"), rf.get("key", "body_html")
                val = trans.get(loc, {}).get(key)
                if val and (loc, key) not in tr_new:
                    tr_new[(loc, key)] = (val, val)
                    rep["rows"].append({"rule": "refresh", "n": 1, "matched": [], "near": "", "note": False,
                                        "type": short, "handle": handle, "locale": loc, "key": key,
                                        "action": "refresh" if tr_write else "no scope"})
        if not apply:
            return
        if en_new and can:
            keep(short, handle, PRIMARY, "body_html", en_new[0])
            d = call(shop, tok, KINDS[kind][5], {"id": rid, "v": en_new[1]})[KINDS[kind][4]]
            if d["userErrors"]:
                rep["errors"].append("%s %s: %s" % (short, handle, json.dumps(d["userErrors"])[:200]))
                return
            rep["saved"] += 1
        if tr_new and tr_write:
            dig = {c["key"]: c["digest"] for c in call(shop, tok, TR_GET, {"id": rid})["translatableResource"]["translatableContent"]}
            items = []
            for (loc, key), (old, new) in tr_new.items():
                if key in dig:
                    keep(short, handle, loc, key, old)
                    items.append({"locale": loc, "key": key, "value": new, "translatableContentDigest": dig[key]})
            if items:
                d = call(shop, tok, TR_SET, {"id": rid, "t": items})["translationsRegister"]
                if d["userErrors"]:
                    rep["errors"].append("%s %s translations: %s" % (short, handle, json.dumps(d["userErrors"])[:200]))
                else:
                    rep["saved"] += len(items)

    for kind, (short, plural, field, need, _, _) in KINDS.items():
        try:
            names = {}
            if plural:
                q = "query($c: String) { %s(first: 100, after: $c) { nodes { id handle %s } pageInfo { hasNextPage endCursor } } }"
                if tr_read:
                    names = {n["id"]: n["handle"] for n in paged(shop, tok, q % (plural, ""), plural)}
                else:
                    for n in paged(shop, tok, (q % (plural, field)).replace("first: 100", "first: 25"), plural):
                        one(kind, n["id"], n["handle"], {"body_html": n[field] or ""}, {})
                    continue
            tr = " ".join('t_%s: translations(locale: "%s") { key value outdated }' % (l.replace("-", "_"), l) for l in langs)
            q = ("query($c: String) { translatableResources(first: 20, after: $c, resourceType: %s) { nodes { resourceId "
                 "translatableContent { key value } %s } pageInfo { hasNextPage endCursor } } }") % (kind, tr)
            for n in paged(shop, tok, q, "translatableResources"):
                rid = n["resourceId"]
                content = {c["key"]: c["value"] for c in n["translatableContent"]}
                trans = {l: {t["key"]: t["value"] for t in n["t_" + l.replace("-", "_")]} for l in langs}
                if p.get("report_outdated"):
                    for l in langs:
                        for t in n["t_" + l.replace("-", "_")]:
                            if t.get("outdated"):
                                rep["outdated"].append({"type": short, "handle": names.get(rid, rid.rsplit("/", 1)[-1]),
                                                        "locale": l, "key": t["key"]})
                one(kind, rid, names.get(rid, rid.rsplit("/", 1)[-1]), content, trans)
        except RuntimeError as err:
            rep["skipped"].append("%s: %s" % (short, str(err)[:220]))
    return rep

def run(path):
    p = json.load(open(path, encoding="utf-8"))
    if not p.get("active"):
        return 0
    name, brand, apply = os.path.splitext(os.path.basename(path))[0], p["store"], bool(p.get("apply"))
    env = lambda k: os.environ.get("SHOPIFY_%s_%s" % (brand.upper(), k), "").strip()
    shop, cid, secret = env("SHOP"), env("CLIENT_ID"), env("CLIENT_SECRET")
    if not (shop and cid and secret):
        print("%s: skipped, store credentials are not set" % name)
        return 1
    shop = shop.replace("https://", "").replace(".myshopify.com", "").strip("/")
    tok, scope = token(shop, cid, secret)
    have = {s.strip() for s in scope.split(",") if s.strip()}
    for r in p["rules"]:
        r["rx"] = re.compile(r["find"], re.S if r.get("dotall") else 0)
    rep = scan(p, name, shop, tok, have, apply)
    if apply:
        again = scan(p, name, shop, tok, have, False)
        rep["left_after"] = [r for r in again["rows"] if r["action"] not in ("note", "refresh")]
    tally = {}
    for r in rep["rows"]:
        k = "%s | %s | %s | %s" % (r["rule"], r["locale"], r["type"], r["action"])
        t = tally.setdefault(k, [0, 0])
        t[0] += 1
        t[1] += r["n"]
    rep.update(patch=name, store=brand, mode="applied" if apply else "dry", scopes=sorted(have),
               tally={k: {"records": v[0], "matches": v[1]} for k, v in sorted(tally.items())})
    os.makedirs(os.path.join(ROOT, "patches", "reports"), exist_ok=True)
    out = os.path.join(ROOT, "patches", "reports", "%s.%s.json" % (name, rep["mode"]))
    json.dump(rep, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    print("%s (%s, %s): scopes %s" % (name, brand, rep["mode"], ", ".join(sorted(have))))
    for k, v in rep["tally"].items():
        print("  %s: %d records, %d matches" % (k, v["records"], v["matches"]))
    for k in ("skipped", "errors"):
        for s in rep[k]:
            print("  %s: %s" % (k, s))
    print("  saved %d, to check %d, left after %s" % (rep["saved"], len(rep["check"]), len(rep.get("left_after", [])) if apply else "n/a"))
    if p.get("report_outdated"):
        print("  translations marked outdated: %d" % len(rep["outdated"]))
    return 1 if rep["errors"] else 0

if __name__ == "__main__":
    failed = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "patches", "*.json"))):
        try:
            failed += run(f)
        except Exception as err:
            import traceback
            print("%s: stopped: %s" % (os.path.basename(f), err))
            os.makedirs(os.path.join(ROOT, "patches", "reports"), exist_ok=True)
            open(os.path.join(ROOT, "patches", "reports", os.path.basename(f) + ".stopped.txt"), "w").write(traceback.format_exc()[-2000:])
            failed += 1
    sys.exit(1 if failed else 0)
