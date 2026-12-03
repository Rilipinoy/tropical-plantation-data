#!/usr/bin/env python3
"""Pull public plantation data and write it to data/ as CSV and JSON.

Sources and licences:
  FAOSTAT crop area (FAO, CC BY 4.0), bulk file, no key
  World Bank Commodity Price Data, "Pink Sheet" (World Bank, CC BY 4.0)
  NASA POWER climatology (NASA Langley Research Center, CC BY 4.0), no key
  OpenAlex scholarly works (OurResearch, CC0), optional key in OPENALEX_KEY
Run:  python3 fetch.py [fao] [prices] [rain] [papers]   (no argument = all)
"""
import csv, datetime, io, json, os, re, sys, time, urllib.parse, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
UA = {"User-Agent": "plantation-data/1.0 (public data aggregation; https://www.kudzuseeds.com)"}
TODAY = datetime.date.today().isoformat()

def get(url, timeout=180, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # network errors are retried, then raised
            last = e
            time.sleep(5 * (i + 1))
    raise last

def write_json(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))

def read_json(name):
    p = os.path.join(DATA, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def guard(label, old, new, limit=0.25):
    """Stop if a figure that should be stable moved more than the limit."""
    if old and new and abs(new - old) / old > limit:
        sys.exit("STOP %s moved from %s to %s (more than %d%%). Source may be broken." % (label, old, new, limit * 100))

# ---------------------------------------------------------------- FAOSTAT
FAO_URL = "https://bulks-faostat.fao.org/production/Production_Crops_Livestock_E_All_Data_(Normalized).zip"
CROPS = {"254": "oil-palm", "249": "coconut", "836": "rubber", "661": "cocoa", "486": "banana"}
CROP_NAMES = {"oil-palm": "Oil palm", "coconut": "Coconut", "rubber": "Natural rubber", "cocoa": "Cocoa", "banana": "Banana"}

def fao():
    raw = get(FAO_URL, timeout=600)
    z = zipfile.ZipFile(io.BytesIO(raw))
    name = [n for n in z.namelist() if n.endswith("(Normalized).csv")][0]
    out = {c: {"name": CROP_NAMES[c], "world": {}, "countries": {}} for c in CROPS.values()}
    flags, codes = {}, {}
    with z.open(name) as fh:
        rd = csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8", errors="replace"))
        for r in rd:
            if r["Element Code"] != "5312" or r["Item Code"] not in CROPS:
                continue
            try:
                v = float(r["Value"])
            except ValueError:
                continue
            crop = out[CROPS[r["Item Code"]]]
            code = int(r["Area Code"])
            year = r["Year"]
            if code == 5000:
                crop["world"][year] = round(v)
            elif code < 5000 and code != 351:  # 351 is the China aggregate
                c = crop["countries"].setdefault(r["Area"], {})
                c[year] = round(v)
                codes[r["Area"]] = (r.get("Area Code (M49)") or "").strip("'").zfill(3)
                flags[(CROPS[r["Item Code"]], r["Area"], year)] = (r.get("Flag") or "").strip()
    old = read_json("fao_area.json")
    for key, crop in out.items():
        years = sorted(crop["world"])
        crop["latest_year"] = years[-1]
        crop["countries"] = {k: v for k, v in crop["countries"].items() if max(v.values()) >= 1000}
        crop["flags"] = {k: flags.get((key, k, crop["latest_year"]), "") for k, v in crop["countries"].items() if crop["latest_year"] in v}
        if old and key in old["crops"]:
            y = old["crops"][key]["latest_year"]
            guard("FAO world %s %s" % (key, y), old["crops"][key]["world"].get(y), crop["world"].get(y))
    write_json("fao_area.json", {"source": "FAO. FAOSTAT: Crops and livestock products.", "licence": "CC BY 4.0",
        "url": "https://www.fao.org/faostat/en/#data/QCL", "element": "Area harvested (hectares)",
        "flag_key": {"A": "Official figure", "E": "Estimated value", "I": "Value imputed by a receiving agency", "X": "Figure from external organization"},
        "flags_note": "FAO flags, given for each country's latest_year figure",
        "m49": {k: codes[k] for k in sorted({n for c in out.values() for n in c["countries"]})},
        "m49_note": "UN M49 area code for each country name, as given by FAO", "pulled": TODAY, "crops": out})
    with open(os.path.join(DATA, "fao_area.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["crop", "country", "year", "area_harvested_ha", "fao_flag"])
        for key, crop in out.items():
            for country in sorted(crop["countries"]):
                for year in sorted(crop["countries"][country]):
                    w.writerow([key, country, year, crop["countries"][country][year], flags.get((key, country, year), "")])
    print("fao ok", {k: (v["latest_year"], len(v["countries"])) for k, v in out.items()})

# ---------------------------------------------------------------- World Bank
WB_PAGE = "https://www.worldbank.org/en/research/commodity-markets"
SERIES = {"urea": "urea", "dap": "dap", "tsp": "tsp", "potassium chloride": "potash",
          "palm oil": "palm_oil", "coconut oil": "coconut_oil", "rubber, tsr20": "rubber_tsr20_kg"}

def prices():
    import openpyxl
    html = get(WB_PAGE).decode("utf-8", "replace")
    m = re.search(r'https://thedocs\.worldbank\.org[^"]*CMO-Historical-Data-Monthly\.xlsx', html)
    if not m:
        sys.exit("STOP World Bank monthly file link not found on the page")
    wb = openpyxl.load_workbook(io.BytesIO(get(m.group(0))), read_only=True, data_only=True)
    ws = wb["Monthly Prices"]
    cols, rows, header = {}, [], []
    for r in ws.iter_rows(values_only=True):
        first = str(r[0]) if r[0] is not None else ""
        if re.match(r"^\d{4}M\d{2}$", first):
            if not cols:
                for hr in header:
                    for j, c in enumerate(hr):
                        k = re.sub(r"[*\s]+$", "", str(c or "").strip().lower())
                        if k in SERIES and SERIES[k] not in cols:
                            cols[SERIES[k]] = j
                missing = set(SERIES.values()) - set(cols)
                if missing:
                    sys.exit("STOP World Bank columns not found: %s" % sorted(missing))
            row = {"month": first[:4] + "-" + first[5:]}
            for k, j in cols.items():
                v = r[j]
                row[k] = round(float(v), 2) if isinstance(v, (int, float)) else None
            if any(row[k] is not None for k in cols):
                rows.append(row)
        else:
            header.append(r)
    rows = [r for r in rows if r["month"] >= "1990-01"]
    old = read_json("prices.json")
    if old:
        prev = {r["month"]: r for r in old["rows"]}
        chk = rows[-13]["month"]
        if chk in prev:
            guard("World Bank urea %s" % chk, prev[chk]["urea"], rows[-13]["urea"], 0.10)
    write_json("prices.json", {"source": "World Bank Commodity Price Data (The Pink Sheet)", "licence": "CC BY 4.0",
        "url": WB_PAGE, "file": m.group(0), "units": "US dollars per tonne, nominal; rubber_tsr20_kg is US dollars per kilogram", "pulled": TODAY, "rows": rows})
    keys = ["month"] + list(SERIES.values())
    with open(os.path.join(DATA, "prices.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    print("prices ok", rows[-1])

# ---------------------------------------------------------------- NASA POWER
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
DAYS = [31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def rain_key(rg):
    return "%.2f,%.2f" % (rg["lat"], rg["lon"])

def rain_point(rg):
    u = ("https://power.larc.nasa.gov/api/temporal/climatology/point?parameters=PRECTOTCORR,T2M"
         "&community=AG&longitude=%s&latitude=%s&format=JSON" % (rg["lon"], rg["lat"]))
    d = json.loads(get(u, timeout=120, tries=4))
    p = d["properties"]["parameter"]
    mm = [round(p["PRECTOTCORR"][m] * DAYS[i]) for i, m in enumerate(MONTHS)]
    if min(mm) < 0 or sum(mm) > 12000:
        raise ValueError("impossible rainfall value")
    time.sleep(0.4)
    return {"rain_mm": mm, "temp_c": round(p["T2M"]["ANN"], 1), "period": d["header"]["range"]}

def rain():
    """Climatology changes only when NASA re-issues it, so points are fetched once and kept in
    data/rainfall_cache.json. Delete that file to pull everything again."""
    from concurrent.futures import ThreadPoolExecutor
    with open(os.path.join(HERE, "regions.json"), encoding="utf-8") as f:
        regions = json.load(f)
    cache = read_json("rainfall_cache.json") or {}
    todo = [rg for rg in regions if rain_key(rg) not in cache]
    failed = []
    def work(rg):
        try:
            return rain_key(rg), rain_point(rg)
        except BaseException as err:
            return rain_key(rg), None
    if todo:
        with ThreadPoolExecutor(4) as ex:
            for n, (k, v) in enumerate(ex.map(work, todo), 1):
                if v:
                    cache[k] = v
                else:
                    failed.append(k)
                if n % 40 == 0:
                    write_json("rainfall_cache.json", cache)
                    print("rain", n, "of", len(todo), "failed", len(failed), flush=True)
        write_json("rainfall_cache.json", cache)
    if len(failed) > max(5, len(regions) * 0.03):
        sys.exit("STOP NASA POWER failed for %d of %d points" % (len(failed), len(regions)))
    out, periods = [], {}
    for rg in regions:
        c = cache.get(rain_key(rg))
        if not c:
            continue
        periods[c["period"]] = periods.get(c["period"], 0) + 1
        out.append(dict(rg, rain_mm=c["rain_mm"], annual_mm=sum(c["rain_mm"]), temp_c=c["temp_c"]))
    period = max(periods, key=periods.get)
    write_json("rainfall.json", {"source": "NASA Langley Research Center POWER Project", "licence": "CC BY 4.0",
        "url": "https://power.larc.nasa.gov/", "period": period, "note": "Model grid of about 50 km; point values, not station records.",
        "places": "Place names and coordinates: GeoNames (CC BY 4.0), national capitals and first-order administrative seats within the tropics, up to 12 per country, plus selected plantation regions.",
        "pulled": TODAY, "regions": out})
    # A small file for the search box on the page: countries, then places with their twelve monthly values.
    names = []
    for r in out:
        if not names or names[-1][0] != r["cc"]:
            names.append([r["cc"], r["country"], r["group"]])
    idx = {c[0]: i for i, c in enumerate(names)}
    write_json("rain_lookup.json", {"pulled": TODAY, "period": period, "countries": names,
        "fields": ["country index", "place", "region", "plain spelling", "mean temp C", "selected plantation region", "12 monthly mm"],
        "places": [[idx[r["cc"]], r["place"], r["region"], r.get("ascii", ""), r["temp_c"], 1 if r.get("featured") else 0] + r["rain_mm"] for r in out]})
    with open(os.path.join(DATA, "rainfall.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["country", "country_code", "group", "region", "place", "lat", "lon", "selected_plantation_region"] + [m.title() for m in MONTHS] + ["annual_mm", "mean_temp_c"])
        for r in out:
            w.writerow([r["country"], r["cc"], r["group"], r["region"], r["place"], r["lat"], r["lon"], "yes" if r.get("featured") else ""] + r["rain_mm"] + [r["annual_mm"], r["temp_c"]])
    print("rain ok", len(out), "of", len(regions), "points;", len({r["cc"] for r in out}), "countries; skipped", len(failed), period)

# ---------------------------------------------------------------- OpenAlex
SPECIES = [
    ("mb", "Mucuna bracteata", ['"Mucuna bracteata"']),
    ("pj", "Pueraria javanica", ['"Pueraria javanica"', '"Pueraria phaseoloides"', '"Neustanthus phaseoloides"']),
    ("cm", "Calopogonium mucunoides", ['"Calopogonium mucunoides"']),
    ("cc", "Calopogonium caeruleum", ['"Calopogonium caeruleum"']),
    ("cp", "Centrosema pubescens", ['"Centrosema pubescens"', '"Centrosema molle"']),
]

KEEP = re.compile(r"cover crop|legume cover|ground cover|kacangan|penutup tanah|\\blcc\\b|oil palm|kelapa sawit|elaeis|rubber|hevea|karet|coconut|cocoa|plantation|perkebunan|"
                  r"soil|tanah|erosion|runoff|nitrogen|fixation|nodul|rhizob|weed|gulma|biomass|mulch|seed|benih|germinat|scarif|establish|shade|"
                  r"carbon|green manure|fallow|intercrop|agroforest|replant|reclamation|restoration|degraded", re.I)
DROP = re.compile(r"disease|pathogen|blast|wilt|\\brot\\b|ganoderma|fusarium|phytophthora|nematod|antimicrob|antifung|antibacter|anti-?inflam|antioxid|"
                  r"cancer|pharm|phytochem|medicin|toxic|broiler|carcass|haemato|hemato|rumen|digestib|silage|feed|fodder|forage|pakan|ternak|"
                  r"corrosion|composite|nano|puerarin|dye|adsorb|steel|tissue culture|organogenesis|ecoprint", re.I)
SKIP_SOURCES = ("zenodo", "plantwise", "figshare", "ssrn", "research square", "preprints")

def papers():
    """Newest journal articles per species, kept only when the title concerns soils, cover cropping or plantation crops."""
    key = os.environ.get("OPENALEX_KEY", "")
    out = {}
    for code, name, terms in SPECIES:
        flt = "title_and_abstract.search:" + " OR ".join(terms) + ",type:article|review"
        works, total = [], 0
        for page in (1, 2, 3):
            u = ("https://api.openalex.org/works?filter=" + urllib.parse.quote(flt) + "&sort=publication_year:desc&per_page=100&page=%d"
                 "&select=id,doi,title,publication_year,cited_by_count,primary_location,open_access" % page)
            if key:
                u += "&api_key=" + key
            d = json.loads(get(u))
            total = d["meta"]["count"]
            for w in d["results"]:
                title = re.sub(r"<[^>]+>", "", w.get("title") or "").strip()
                src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
                if not title or not w.get("doi") or not src or src.lower().startswith(SKIP_SOURCES):
                    continue
                if not KEEP.search(title) or DROP.search(title):
                    continue
                works.append({"title": title, "year": w["publication_year"], "doi": w["doi"], "journal": src,
                              "cited": w["cited_by_count"], "oa": bool((w.get("open_access") or {}).get("is_oa"))})
            time.sleep(1)
            if len(d["results"]) < 100:
                break
        if total < 5:
            sys.exit("STOP OpenAlex returned almost nothing for %s" % name)
        out[code] = {"name": name, "search": terms, "total": total, "works": works[:60]}
    write_json("papers.json", {"source": "OpenAlex", "licence": "CC0", "url": "https://openalex.org/",
        "note": "Search of titles and abstracts; journal articles and reviews only; listed when the title concerns soils, cover cropping or plantation crops.",
        "pulled": TODAY, "species": out})
    with open(os.path.join(DATA, "papers.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["species", "year", "title", "journal", "doi", "cited_by", "open_access"])
        for code, s in out.items():
            for x in s["works"]:
                w.writerow([s["name"], x["year"], x["title"], x["journal"], x["doi"], x["cited"], x["oa"]])
    print("papers ok", {k: (v["total"], len(v["works"])) for k, v in out.items()})

if __name__ == "__main__":
    os.makedirs(DATA, exist_ok=True)
    jobs = {"fao": fao, "prices": prices, "rain": rain, "papers": papers}
    for name in (sys.argv[1:] or list(jobs)):
        jobs[name]()
