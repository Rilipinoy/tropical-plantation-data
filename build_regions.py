#!/usr/bin/env python3
"""Build regions.json: the rainfall points for every country and territory with land in the tropics.

Rule (mechanical, so anyone can reproduce it):
  - Gazetteer: GeoNames cities1000 (CC BY 4.0, https://www.geonames.org/).
  - A place qualifies if it lies between the Tropic of Cancer and the Tropic of Capricorn
    (23.4368 degrees north or south) and is a national capital (PPLC) or the seat of a
    first-order administrative division (PPLA).
  - Up to 12 places per country: the capital first, then the largest by population,
    skipping any place within 0.3 degrees of one already chosen (the rainfall model's
    grid is about 0.5 degrees, so closer points would repeat the same cell).
  - The hand-picked plantation regions in featured_regions.json are always kept.

It also writes countries.json (ISO codes, UN M49 numbers and names) so the page builder can match
FAO country names to the same countries.

Run: python3 build_regions.py   (downloads the GeoNames files to a temporary folder)
"""
import io, json, os, sys, tempfile, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
TROPIC = 23.4368
CAP = 12
NEAR = 0.3
BASE = "https://download.geonames.org/export/dump/"
GROUP = {"AS": "Asia", "AF": "Africa", "NA": "Americas", "SA": "Americas", "OC": "Pacific and Australia"}
FEATURED_CC = {"Malaysia": "MY", "Indonesia": "ID", "Brunei": "BN", "Philippines": "PH", "Thailand": "TH", "Vietnam": "VN",
               "Cambodia": "KH", "Papua New Guinea": "PG", "India": "IN", "Sri Lanka": "LK", "Nigeria": "NG", "Ghana": "GH",
               "Cote d'Ivoire": "CI", "Côte d'Ivoire": "CI", "Cameroon": "CM", "Liberia": "LR", "Colombia": "CO", "Ecuador": "EC",
               "Honduras": "HN", "Guatemala": "GT", "Costa Rica": "CR", "Mexico": "MX", "Brazil": "BR"}

def fetch(name, folder):
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        req = urllib.request.Request(BASE + name, headers={"User-Agent": "tropical-plantation-data"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return path

def main():
    folder = os.environ.get("GEONAMES_DIR") or os.path.join(tempfile.gettempdir(), "geonames")
    os.makedirs(folder, exist_ok=True)
    countries = {}
    for line in open(fetch("countryInfo.txt", folder), encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        p = line.rstrip("\n").split("\t")
        countries[p[0]] = {"name": p[4].strip(), "continent": p[8], "iso3": p[1], "m49": p[2]}
    countries["TL"]["continent"] = "AS"  # Timor-Leste sits in Southeast Asia; GeoNames files it under Oceania
    admin = {}
    for line in open(fetch("admin1CodesASCII.txt", folder), encoding="utf-8"):
        p = line.rstrip("\n").split("\t")
        admin[p[0]] = p[1]
    places = {}
    with zipfile.ZipFile(fetch("cities1000.zip", folder)) as z:
        with z.open(z.namelist()[0]) as fh:
            for line in io.TextIOWrapper(fh, encoding="utf-8"):
                p = line.rstrip("\n").split("\t")
                lat, lon = float(p[4]), float(p[5])
                if abs(lat) > TROPIC or p[7] not in ("PPLC", "PPLA") or p[8] not in countries:
                    continue
                places.setdefault(p[8], []).append({"id": p[0], "place": p[1], "ascii": p[2], "lat": round(lat, 2), "lon": round(lon, 2),
                                                    "capital": p[7] == "PPLC", "adm": admin.get(p[8] + "." + p[10], ""), "pop": int(p[14] or 0)})
    featured = json.load(open(os.path.join(HERE, "featured_regions.json"), encoding="utf-8"))
    out = []
    chosen = {}
    for f in featured:
        cc = FEATURED_CC[f["country"]]
        chosen.setdefault(cc, []).append((f["lat"], f["lon"]))
        out.append({"cc": cc, "country": countries[cc]["name"], "group": GROUP[countries[cc]["continent"]], "region": f["region"],
                    "place": f["place"], "lat": f["lat"], "lon": f["lon"], "featured": True, "source": "selected plantation region"})
    for cc, rows in places.items():
        rows.sort(key=lambda r: (not r["capital"], -r["pop"], r["place"]))
        taken = chosen.setdefault(cc, [])
        added = 0
        for r in rows:
            if added >= CAP:
                break
            if any(abs(r["lat"] - a) < NEAR and abs(r["lon"] - b) < NEAR for a, b in taken):
                continue
            taken.append((r["lat"], r["lon"]))
            added += 1
            row = {"cc": cc, "country": countries[cc]["name"], "group": GROUP.get(countries[cc]["continent"], "Other"),
                   "region": r["adm"] or r["place"], "place": r["place"], "lat": r["lat"], "lon": r["lon"],
                   "capital": r["capital"], "source": "geonames:" + r["id"]}
            if r["ascii"] and r["ascii"] != r["place"]:
                row["ascii"] = r["ascii"]
            out.append(row)
    out.sort(key=lambda r: (r["group"], r["country"], not r.get("featured", False), not r.get("capital", False), r["region"], r["place"]))
    with open(os.path.join(HERE, "regions.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=0)
    with open(os.path.join(HERE, "countries.json"), "w", encoding="utf-8") as f:
        json.dump({cc: {"name": c["name"], "iso3": c["iso3"], "m49": c["m49"], "group": GROUP.get(c["continent"], "Other")}
                   for cc, c in sorted(countries.items())}, f, ensure_ascii=False, indent=0)
    by = {}
    for r in out:
        by.setdefault(r["group"], set()).add(r["cc"])
    print("regions", len(out), "countries", len({r["cc"] for r in out}), {k: len(v) for k, v in by.items()})

if __name__ == "__main__":
    main()
