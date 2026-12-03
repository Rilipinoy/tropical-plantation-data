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
  - never creates a page, never publishes or unpublishes one, never changes
    a title, a handle, a template or an SEO field
  - reads the page back after saving and reports whether the stored body
    matches the file byte for byte

App scopes needed: read_online_store_pages, write_online_store_pages.
"""
import json, os, sys, hashlib, urllib.request, urllib.parse, urllib.error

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
        raise SystemExit("STOP %s: HTTP %s %s" % (url.split("?")[0], e.code, e.read().decode("utf-8", "replace")[:300]))

def token(shop, cid, secret):
    body = urllib.parse.urlencode({"grant_type": "client_credentials", "client_id": cid, "client_secret": secret}).encode()
    j = post("https://%s.myshopify.com/admin/oauth/access_token" % shop, body, {"Content-Type": "application/x-www-form-urlencoded"})
    if "access_token" not in j:
        raise SystemExit("STOP %s: no access token returned" % shop)
    return j["access_token"], j.get("scope", "")

def gql(shop, tok, query, variables):
    j = post("https://%s.myshopify.com/admin/api/%s/graphql.json" % (shop, API),
             json.dumps({"query": query, "variables": variables}).encode("utf-8"),
             {"Content-Type": "application/json", "X-Shopify-Access-Token": tok})
    if j.get("errors"):
        raise SystemExit("STOP %s: %s" % (shop, json.dumps(j["errors"])[:400]))
    return j["data"]

FIND = "query($q: String!) { pages(first: 5, query: $q) { nodes { id handle isPublished body } } }"
SAVE = "mutation($id: ID!, $page: PageUpdateInput!) { pageUpdate(id: $id, page: $page) { page { id } userErrors { field message } } }"
READ = "query($id: ID!) { page(id: $id) { body } }"

def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]

def run(brand, manifest):
    env = lambda k: os.environ.get("SHOPIFY_%s_%s" % (brand.upper(), k), "").strip()
    shop, cid, secret = env("SHOP"), env("CLIENT_ID"), env("CLIENT_SECRET")
    if not (shop and cid and secret):
        print("%s: skipped, store credentials are not set" % brand)
        return 0
    shop = shop.replace("https://", "").replace(".myshopify.com", "").strip("/")
    tok, scope = token(shop, cid, secret)
    if "write_online_store_pages" not in scope and "write_content" not in scope:
        raise SystemExit("STOP %s: the app has no page write scope (has: %s)" % (brand, scope))
    bad = 0
    for key, meta in manifest.items():
        handle = meta["handle"]
        want = open(os.path.join(ROOT, "site", brand, handle + ".html"), encoding="utf-8").read()
        nodes = [n for n in gql(shop, tok, FIND, {"q": "handle:%s" % handle})["pages"]["nodes"] if n["handle"] == handle]
        if not nodes:
            print("%s/%s: no page with this handle yet, skipped" % (brand, handle))
            continue
        page = nodes[0]
        state = "published" if page["isPublished"] else "hidden"
        if page["body"] == want:
            print("%s/%s: already current (%s, %s)" % (brand, handle, state, sha(want)))
            continue
        if DRY:
            print("%s/%s: would update (%s, %d -> %d bytes)" % (brand, handle, state, len(page["body"].encode()), len(want.encode())))
            continue
        res = gql(shop, tok, SAVE, {"id": page["id"], "page": {"body": want}})["pageUpdate"]
        if res["userErrors"]:
            print("%s/%s: NOT saved: %s" % (brand, handle, json.dumps(res["userErrors"])[:300]))
            bad += 1
            continue
        got = gql(shop, tok, READ, {"id": page["id"]})["page"]["body"]
        if got == want:
            print("%s/%s: updated and verified (%s, %s)" % (brand, handle, state, sha(want)))
        else:
            print("%s/%s: saved, but the stored body differs from the file (%s vs %s)" % (brand, handle, sha(got), sha(want)))
            bad += 1
    return bad

if __name__ == "__main__":
    manifest = json.load(open(os.path.join(ROOT, "site", "manifest.json"), encoding="utf-8"))
    failed = sum(run(b, manifest[b]) for b in ("kudzu", "chemiseed") if b in manifest)
    sys.exit(1 if failed else 0)
