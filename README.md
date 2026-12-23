# Tropical plantation data

Open figures for people who plan and manage tropical plantations, compiled from public sources and refreshed on a schedule.
Maintained by Kudzu Seeds Trading (Philippines) and its sister company Chemiseed Sdn. Bhd. (Malaysia).

| File | What it holds | Source | Licence |
| --- | --- | --- | --- |
| `data/fao_area.csv` | Harvested area of oil palm, coconut, natural rubber, cocoa and banana by country, 1961 to the latest year, with FAO's flag for each figure (A official, E estimated, I imputed, X external source) | FAO. FAOSTAT: Crops and livestock products. https://www.fao.org/faostat/en/#data/QCL | CC BY 4.0 |
| `data/prices.csv` | Monthly world prices for urea, DAP, TSP, potash, palm oil, coconut oil and rubber since 1990 | World Bank Commodity Price Data (The Pink Sheet). https://www.worldbank.org/en/research/commodity-markets | CC BY 4.0 |
| `data/rainfall.csv` | Average monthly rainfall and mean temperature for 953 places in 144 tropical countries and territories | NASA Langley Research Center (LaRC) POWER Project. https://power.larc.nasa.gov/ Place names and coordinates: GeoNames. https://www.geonames.org/ | CC BY 4.0 |
| `data/papers.csv` | Recent journal articles on five tropical legume cover crops | OpenAlex. https://openalex.org/ | CC0 |

Each CSV has a JSON twin with the same figures plus the pull date.

## Where it is published

- https://www.kudzuseeds.com/pages/plantation-data
- https://chemiseed.com/pages/plantation-data

## How it works

`fetch.py` pulls the four sources and writes `data/`. It stops without saving if a figure that should be stable moves more than a set limit, so a broken source cannot overwrite good data.
`build_pages.py` turns the data into the page bodies in `site/`. A scheduled workflow runs both on the 6th of every month, and again whenever `build_pages.py`, `fetch.py`, `push_shopify.py` or `regions.json` changes on `main`.
`build_pages.py` also writes `data/country_profiles.json`, the small file behind the country profile block on the hub page.

## Which places are in the rainfall file

`build_regions.py` writes `regions.json` by a fixed rule, so the list can be reproduced:

- A place qualifies if it lies between the Tropic of Cancer and the Tropic of Capricorn and GeoNames lists it as a national capital or the seat of a first-level region.
- Up to 12 places per country: the capital first, then the largest by population, skipping any place within 0.3 degrees of one already chosen.
- The plantation districts in `featured_regions.json` were picked by hand and are always kept.

A country that lies partly outside the tropics is listed for its tropical part only. NASA POWER answers are kept in `data/rainfall_cache.json`, so the monthly job only asks for places that are new. Delete that file to pull everything again.

`data/rain_lookup.json` is a compact copy of the rainfall table for the search box on the page.

## Chart files

`build_pages.py` also writes the charts other sites can show, in `site/embed/<store>/` with one folder per language. The "Embed this chart" fold on the area and prices pages gives the code to paste.
A store named in `PHONE` gets every chart in two sizes: the wide file (640 units, for screens from 700 px) and `<name>-phone.svg` (320 units wide, no text under 18.5 units, so it reads at 16 px or more on a phone). The page and the pasted code choose between them with `<picture>`.
The phone file is laid out after translation (`phone_fit`), because the wording decides where the lines break. A chart shown as an image cannot load a web font, so lines are measured with a width table that covers Arial, Roboto and Atkinson Hyperlegible.

## Reuse

You may reuse these tables under the licences above. Credit the original source named for each file. A link back to one of the pages above is appreciated.

## Notes on the figures

- FAOSTAT "area harvested" leaves out young plantings that are not yet bearing, and some country figures are FAO estimates.
- World Bank prices are world reference prices in nominal US dollars, not farm-gate prices.
- NASA POWER rainfall is a model grid of about 50 km read at the named town, not a rain gauge record.
- The research index is a search of titles and abstracts. Inclusion is not an endorsement.

## Loading the pages into the stores

`push_shopify.py` runs last in the monthly job. It updates the body of pages that already exist on each store, found by handle, and reads each one back to confirm the stored text matches the file. It never publishes or unpublishes a page and never touches the title or SEO fields of an existing page. It creates a page only during first-time set-up, when the `CREATE_MISSING` variable names the store; such a page is created live but unlinked and hidden from search engines. When `LINK_TOOLS` names a store, it adds a data hub card to that store's tools page once and leaves the rest of that page as it is. Both variables are set in the workflow only for the run that needs them. A store is skipped until its three repository secrets are set: `SHOPIFY_<STORE>_SHOP`, `SHOPIFY_<STORE>_CLIENT_ID` and `SHOPIFY_<STORE>_CLIENT_SECRET` (`<STORE>` is `KUDZU` or `CHEMISEED`). The app behind those credentials needs only `read_online_store_pages` and `write_online_store_pages`.

`GO_PUBLIC: <store>` in the workflow removes the search-engine block (`seo.hidden`) that first-time set-up puts on that store's pages. Like `CREATE_MISSING` and `LINK_TOOLS`, it is set for one run and then taken out again.

Every page ends with a quote form that posts to the store's own `/contact` endpoint, with the same field names, hidden tracking fields and honeypot field as the stores' other forms. The themes add the supplier note to it.

## Search titles and descriptions

Each page's search title and description are set in `build_pages.py` and written to `site/manifest.json`. `push_shopify.py` compares them with the store on every run and updates the store when they differ, so do not edit them in Shopify: the next run would put the repo's wording back. Keep descriptions within 160 characters.

## Wording patches on store content

`site_patch.py` makes exact find-and-replace changes to text already on the two stores (pages, and with wider app scopes also articles, products, collections and their translations). It is separate from the data refresh. Each file in `patches/` lists its rules; a file runs only while `"active"` is true, and changes nothing unless `"apply"` is true. Every run writes a report to `patches/reports/` (each match, what was saved, what was skipped for lack of scope, and what is left afterwards), and the text as it was is kept as a workflow artifact. The workflow is `.github/workflows/site-patch.yml`.

## Other languages

`languages.py` holds the fixed wording of the five pages, and of their enquiry form, in each store's other languages (Kudzu: Filipino, Spanish, Indonesian; Chemiseed: Malay, Indonesian, Spanish). `build_pages.py` builds every page in English, then writes the same page in each language to `site/<store>/<language>/`, changing only the wording: figures, names, citations, links and what the form sends stay as built. If an English sentence changes and its translation no longer matches, the build stops and names the sentence.

`push_shopify.py` sends a language's title, body and search title and description to the store only when the language is listed for that store in `languages.json`. A manual run of the workflow can be a dry run, and can try languages that are not listed yet. `check_languages.py` compares each translated page with its English page (figures, links, form, structured data, script syntax) and lists any English left in the text.
