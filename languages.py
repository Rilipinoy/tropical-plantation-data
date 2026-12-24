#!/usr/bin/env python3
"""The fixed text of the plantation data pages in other languages.

build_pages.py builds each page in English. translate() turns that English page into another
language by replacing the fixed wording only. Figures, country and place names, paper titles,
source citations, links and the enquiry form stay exactly as built: the form, its success note
and the style block are taken out before any rule runs and put back unchanged afterwards.

Each rule is an English template and its wording in each language. Slots in the template:
  {x} any text without tags   {h} any text, tags included   {n} a number as built
  {c} a crop name in lower case   {C} a crop name with a capital   {g} a region group
  {d} a full date   {m} a month and year   {F} a month name   {S} a short month name
  {p} a change such as +8% or unchanged   {P} a period such as January 2001 to December 2025
  {L} the list of crops and country counts   {A} species names joined by "and"
The wording refers to slots as {1}, {2}, ... in order; {1l} puts the first letter in lower case.
[[fert]] and [[Fert]] match fertiliser or fertilizer; [[ncalc]], [[ecalc]] and [[climate]] are
the names of the store's own calculators in that language.

A rule that finds nothing on a store's pages stops the build (unless marked optional), so a
change to the English text in build_pages.py cannot leave a page half translated without notice.
"""
import json, os, re

LANGS = {"kudzu": ["fil", "es", "id"], "chemiseed": ["ms", "id", "es"]}
ORDER = ["ms", "id", "es", "fil"]

# Thousands separator and decimal mark used in the text of each language, and the matching
# locale for numbers the page scripts write. Malay and Filipino write numbers as English does.
# Spanish (format approved 15 Dec 2026): decimal comma; thousands grouped with a no-break space from five digits
# (14 320 000); four-digit numbers unspaced (1000). numbers() applies the four-digit rule; the page scripts use es-ES,
# which leaves four digits unspaced and groups longer numbers with a point that run_js turns into a no-break space.
GROUP = {"ms": ",", "fil": ",", "id": ".", "es": "\u00a0"}
DECIMAL = {"ms": ".", "fil": ".", "id": ",", "es": ","}
JSLOC = {"ms": "en-US", "fil": "en-US", "id": "id-ID", "es": "es-ES"}

EN_FULLM = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
EN_SHORT = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
FULLM = {
    "ms": ["Januari", "Februari", "Mac", "April", "Mei", "Jun", "Julai", "Ogos", "September", "Oktober", "November", "Disember"],
    "id": ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
    "fil": ["Enero", "Pebrero", "Marso", "Abril", "Mayo", "Hunyo", "Hulyo", "Agosto", "Setyembre", "Oktubre", "Nobyembre", "Disyembre"],
}
SHORT = {
    "ms": ["Jan", "Feb", "Mac", "Apr", "Mei", "Jun", "Jul", "Ogo", "Sep", "Okt", "Nov", "Dis"],
    "id": ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"],
    "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"],
    "fil": ["Ene", "Peb", "Mar", "Abr", "May", "Hun", "Hul", "Ago", "Set", "Okt", "Nob", "Dis"],
}
DATE = {"ms": "{d} {m} {y}", "id": "{d} {m} {y}", "es": "{d} de {m} de {y}", "fil": "{d} {m} {y}"}
MONTHYEAR = {"ms": "{m} {y}", "id": "{m} {y}", "es": "{m} de {y}", "fil": "{m} {y}"}
PERIOD_TO = {"ms": " hingga ", "id": " sampai ", "es": " a ", "fil": " hanggang "}
AND = {"ms": "dan", "id": "dan", "es": "y", "fil": "at"}
UNCHANGED = {"ms": "tidak berubah", "id": "tidak berubah", "es": "sin cambio", "fil": "walang pagbabago"}

CROPS = {
    "Oil palm": {"ms": "Kelapa sawit", "id": "Kelapa sawit", "es": "Palma de aceite", "fil": "Oil palm"},
    "Coconut": {"ms": "Kelapa", "id": "Kelapa", "es": "Cocotero", "fil": "Niyog"},
    "Natural rubber": {"ms": "Getah asli", "id": "Karet alam", "es": "Caucho natural", "fil": "Goma"},
    "Cocoa": {"ms": "Koko", "id": "Kakao", "es": "Cacao", "fil": "Kakaw"},
    "Banana": {"ms": "Pisang", "id": "Pisang", "es": "Banano", "fil": "Saging"},
}
GROUPS = {
    "Asia": {"ms": "Asia", "id": "Asia", "es": "Asia", "fil": "Asya"},
    "Africa": {"ms": "Afrika", "id": "Afrika", "es": "África", "fil": "Aprika"},
    "Americas": {"ms": "Amerika", "id": "Amerika", "es": "América", "fil": "Amerika"},
    "Pacific and Australia": {"ms": "Pasifik dan Australia", "id": "Pasifik dan Australia", "es": "Pacífico y Australia", "fil": "Pasipiko at Australia"},
}
SERIES = {
    "Urea": {"ms": "Urea", "id": "Urea", "es": "Urea", "fil": "Urea"},
    "DAP": {"ms": "DAP", "id": "DAP", "es": "DAP", "fil": "DAP"},
    "Potash (MOP)": {"ms": "Potas (MOP)", "id": "Kalium (MOP)", "es": "Potasa (MOP)", "fil": "Potash (MOP)"},
    "Palm oil": {"ms": "Minyak sawit", "id": "Minyak sawit", "es": "Aceite de palma", "fil": "Palm oil"},
    "Coconut oil": {"ms": "Minyak kelapa", "id": "Minyak kelapa", "es": "Aceite de coco", "fil": "Langis ng niyog"},
    "Rubber, TSR20": {"ms": "Getah, TSR20", "id": "Karet, TSR20", "es": "Caucho, TSR20", "fil": "Goma, TSR20"},
}
FLAGS = {
    "Official": {"ms": "Rasmi", "id": "Resmi", "es": "Oficial", "fil": "Opisyal"},
    "Estimated": {"ms": "Anggaran", "id": "Estimasi", "es": "Estimado", "fil": "Tantiya"},
    "Imputed": {"ms": "Diimput", "id": "Imputasi", "es": "Imputado", "fil": "Imputed"},
    "External source": {"ms": "Sumber luar", "id": "Sumber eksternal", "es": "Fuente externa", "fil": "Panlabas na source"},
    "Not flagged": {"ms": "Tiada penanda", "id": "Tanpa penanda", "es": "Sin indicador", "fil": "Walang flag"},
}
# The store's own calculator names, as its tools page shows them in each language.
BV = {
    "chemiseed": {
        "ms": {"ncalc": "Kalkulator Pengikatan Nitrogen", "ecalc": "Kalkulator Hakisan Tanah", "climate": "Kalkulator Kesesuaian Iklim"},
        "id": {"ncalc": "Kalkulator Fiksasi Nitrogen", "ecalc": "Kalkulator Erosi Tanah", "climate": "Kalkulator Kesesuaian Iklim"},
        "es": {"ncalc": "Calculadora de fijación de nitrógeno", "ecalc": "Calculadora de erosión del suelo", "climate": "Calculadora de aptitud climática"},
    },
    "kudzu": {
        "fil": {"ncalc": "Calculator ng Nitrogen Fixation", "ecalc": "Calculator ng Pagguho ng Lupa", "climate": "Tagasuri ng Pagkakaangkop sa Klima"},
        "es": {"ncalc": "Calculadora de fijación de nitrógeno", "ecalc": "Calculadora de erosión del suelo", "climate": "Verificador de aptitud climática"},
        "id": {"ncalc": "Kalkulator penambatan nitrogen", "ecalc": "Kalkulator erosi tanah", "climate": "Pemeriksa kesesuaian iklim"},
    },
}

# Page title, search title and search description in each language (search titles within 60
# characters, descriptions within 160; the build checks both).
META = {
    "hub": {
        "ms": ("Data Perladangan Tropika", "Data Perladangan Tropika: Keluasan, Harga, Hujan, Kajian",
               "Data terbuka untuk ladang tropika: keluasan tanaman mengikut negara, harga baja dan komoditi, hujan bagi 144 negara dan indeks penyelidikan tanaman penutup."),
        "id": ("Data Perkebunan Tropis", "Data Perkebunan Tropis: Luas, Harga, Curah Hujan, Riset",
               "Data terbuka untuk perkebunan tropis: luas tanaman per negara, harga pupuk dan komoditas, curah hujan 144 negara, dan indeks riset tanaman penutup tanah."),
        "es": ("Datos de plantaciones tropicales", "Datos de plantaciones tropicales: superficie, precio, lluvia",
               "Datos abiertos para plantaciones tropicales: superficie de cultivos por país, precios de fertilizantes y materias primas, lluvia en 144 países e investigación."),
        "fil": ("Datos ng Tropikal na Plantasyon", "Datos ng Plantasyon: Lawak, Presyo, Ulan, Pananaliksik",
                "Bukás na datos para sa tropikal na plantasyon: lawak ng pananim bawat bansa, presyo ng pataba at commodity, ulan sa 144 bansa at index ng pananaliksik."),
    },
    "area": {
        "ms": ("Keluasan Ladang Mengikut Negara", "Keluasan Sawit, Kelapa dan Getah Mengikut Negara (FAOSTAT)",
               "Keluasan dituai kelapa sawit, kelapa, getah, koko dan pisang bagi setiap negara pengeluar, 1961 hingga tahun terkini. Angka FAOSTAT dengan carian negara."),
        "id": ("Luas Perkebunan Menurut Negara", "Luas Kelapa Sawit, Kelapa, dan Karet per Negara (FAOSTAT)",
               "Luas panen kelapa sawit, kelapa, karet, kakao, dan pisang di setiap negara produsen, 1961 hingga tahun terbaru. Angka FAOSTAT dengan pencarian negara."),
        "es": ("Superficie de plantaciones por país", "Superficie de palma, cocotero y caucho por país (FAOSTAT)",
               "Superficie cosechada de palma de aceite, cocotero, caucho, cacao y banano en cada país productor, de 1961 al último año. Cifras de FAOSTAT con buscador."),
        "fil": ("Lawak ng Plantasyon ayon sa Bansa", "Lawak ng Oil Palm, Niyog at Goma ayon sa Bansa (FAOSTAT)",
                "Lawak na inanihan ng oil palm, niyog, goma, kakaw at saging sa bawat bansang nagpoprodyus, 1961 hanggang sa pinakabagong taon. Datos ng FAOSTAT."),
    },
    "prices": {
        "ms": ("Harga Baja dan Komoditi", "Harga Bulanan Urea, Baja dan Minyak Sawit (Bank Dunia)",
               "Harga dunia bulanan urea, DAP, potas, minyak sawit, minyak kelapa dan getah, dengan carta sepuluh tahun. Data Bank Dunia, dikemas kini setiap bulan."),
        "id": ("Harga Pupuk dan Komoditas", "Harga Bulanan Urea, Pupuk, dan Minyak Sawit (Bank Dunia)",
               "Harga dunia bulanan urea, DAP, kalium, minyak sawit, minyak kelapa, dan karet, dengan grafik sepuluh tahun. Data Bank Dunia, diperbarui setiap bulan."),
        "es": ("Precios de fertilizantes y materias primas", "Precios mensuales de urea, fertilizantes y aceite de palma",
               "Precios mundiales mensuales de urea, DAP, potasa, aceite de palma, aceite de coco y caucho, con gráficos de diez años. Datos del Banco Mundial."),
        "fil": ("Presyo ng Pataba at Commodity", "Buwanang Presyo ng Urea, Pataba at Palm Oil (World Bank)",
                "Buwanang pandaigdigang presyo ng urea, DAP, potash, palm oil, langis ng niyog at goma, may chart ng sampung taon. Datos ng World Bank, buwan-buwan."),
    },
    "rain": {
        "ms": ("Taburan Hujan Tropika Mengikut Wilayah", "Hujan Bulanan bagi 144 Negara Tropika (NASA POWER)",
               "Purata hujan bulanan bagi lebih 900 lokasi di 144 negara tropika di Asia, Afrika, Amerika dan Pasifik. Cari mengikut negara atau bandar."),
        "id": ("Curah Hujan Tropis Menurut Wilayah", "Curah Hujan Bulanan 144 Negara Tropis (NASA POWER)",
               "Rata-rata curah hujan bulanan untuk lebih dari 900 lokasi di 144 negara tropis di Asia, Afrika, Amerika, dan Pasifik. Cari menurut negara atau kota."),
        "es": ("Lluvia tropical por región", "Lluvia mensual en 144 países tropicales (NASA POWER)",
               "Lluvia mensual promedio de más de 900 lugares en 144 países tropicales de Asia, África, América y el Pacífico. Busque por país o ciudad."),
        "fil": ("Tropikal na Ulan ayon sa Rehiyon", "Buwanang Ulan sa 144 Tropikal na Bansa (NASA POWER)",
                "Karaniwang buwanang ulan sa mahigit 900 lugar sa 144 tropikal na bansa sa Asya, Aprika, Amerika at Pasipiko. Maghanap ayon sa bansa o bayan."),
    },
    "papers": {
        "ms": ("Indeks Penyelidikan Tanaman Penutup Bumi", "Indeks Kajian: Mucuna, Pueraria, Calopogonium, Centrosema",
               "Artikel jurnal terbaharu tentang Mucuna bracteata, Pueraria javanica, Calopogonium dan Centrosema sebagai tanaman penutup, dengan pautan ke setiap artikel."),
        "id": ("Indeks Riset Tanaman Penutup Tanah", "Indeks Riset: Mucuna, Pueraria, Calopogonium, Centrosema",
               "Artikel jurnal terbaru tentang tanaman penutup Mucuna bracteata, Pueraria javanica, Calopogonium, dan Centrosema, dengan tautan ke tiap makalah. Dari OpenAlex."),
        "es": ("Índice de investigación sobre cultivos de cobertura", "Investigación: Mucuna, Pueraria, Calopogonium, Centrosema",
               "Los artículos más recientes sobre Mucuna bracteata, Pueraria javanica, Calopogonium y Centrosema como cultivos de cobertura, con enlace a cada uno. De OpenAlex."),
        "fil": ("Index ng Pananaliksik sa Cover Crop", "Pananaliksik: Mucuna, Pueraria, Calopogonium, Centrosema",
                "Pinakabagong artikulo sa journal tungkol sa Mucuna bracteata, Pueraria javanica, Calopogonium at Centrosema bilang cover crop, may link sa bawat papel."),
    },
}

RULES = []

def R(en, ms=None, id=None, es=None, fil=None, opt=False, only=None):
    # only: the stores a rule belongs to (23 Dec 2026). A rule for one store is not reported as unused on the other.
    RULES.append({"en": en, "t": {"ms": ms, "id": id, "es": es, "fil": fil}, "opt": opt, "only": only})

# ---------------------------------------------------------------- data hub
R('<p class="pd-lead">Open figures for people who plan and manage tropical plantations: crop area, input and crop prices, rainfall and published research. Every number comes from a public source, carries its credit and is refreshed on a schedule.</p>',
  '<p class="pd-lead">Angka terbuka untuk mereka yang merancang dan mengurus ladang tropika: keluasan tanaman, harga input dan hasil tanaman, taburan hujan serta penyelidikan yang diterbitkan. Setiap angka datang daripada sumber awam, disertakan kreditnya dan dikemas kini secara berkala.</p>',
  '<p class="pd-lead">Angka terbuka bagi siapa pun yang merencanakan dan mengelola perkebunan tropis: luas tanaman, harga input dan hasil panen, curah hujan, serta riset yang telah terbit. Setiap angka berasal dari sumber publik, mencantumkan sumbernya, dan diperbarui secara berkala.</p>',
  '<p class="pd-lead">Cifras abiertas para quienes planifican y gestionan plantaciones tropicales: superficie de cultivos, precios de insumos y de cosechas, lluvia e investigación publicada. Cada cifra procede de una fuente pública, indica su origen y se actualiza periódicamente.</p>',
  '<p class="pd-lead">Bukás na datos para sa mga nagpaplano at namamahala ng mga tropikal na plantasyon: lawak ng pananim, presyo ng input at ani, ulan at nailathalang pananaliksik. Bawat numero ay mula sa pampublikong source, may kasamang credit at regular na ina-update.</p>')
R('id="pd-q-l">Find your country</label>', 'id="pd-q-l">Cari negara anda</label>', 'id="pd-q-l">Cari negara Anda</label>', 'id="pd-q-l">Busque su país</label>', 'id="pd-q-l">Hanapin ang iyong bansa</label>')
R('aria-live="polite">{n} tropical countries and territories. Start typing a name.</p>',
  'aria-live="polite">{1} negara dan wilayah tropika. Mula menaip nama.</p>', 'aria-live="polite">{1} negara dan wilayah tropis. Mulai ketik nama.</p>',
  'aria-live="polite">{1} países y territorios tropicales. Empiece a escribir un nombre.</p>', 'aria-live="polite">{1} tropikal na bansa at teritoryo. Simulang i-type ang pangalan.</p>')
R('<h3 id="pd-hn">Country profiles</h3>', '<h3 id="pd-hn">Profil negara</h3>', '<h3 id="pd-hn">Profil negara</h3>', '<h3 id="pd-hn">Perfiles de países</h3>', '<h3 id="pd-hn">Mga profile ng bansa</h3>')
R('<p>Rainfall for {n} places in {n} tropical countries and territories, and plantation crop area for {n} producing countries. Type a country, or pick one from the list below, to see its rainfall and crop figures in one place.</p>',
  '<p>Taburan hujan bagi {1} lokasi di {2} negara dan wilayah tropika, dan keluasan tanaman ladang bagi {3} negara pengeluar. Taip nama negara, atau pilih daripada senarai di bawah, untuk melihat angka hujan dan tanamannya di satu tempat.</p>',
  '<p>Curah hujan untuk {1} lokasi di {2} negara dan wilayah tropis, serta luas tanaman perkebunan untuk {3} negara produsen. Ketik nama negara, atau pilih dari daftar di bawah, untuk melihat angka curah hujan dan tanamannya di satu tempat.</p>',
  '<p>Lluvia de {1} lugares en {2} países y territorios tropicales, y superficie de cultivos de plantación de {3} países productores. Escriba un país, o elija uno de la lista de abajo, para ver juntas sus cifras de lluvia y de cultivos.</p>',
  '<p>Ulan sa {1} lugar sa {2} tropikal na bansa at teritoryo, at lawak ng pananim sa plantasyon sa {3} bansang nagpoprodyus. Mag-type ng bansa, o pumili mula sa listahan sa ibaba, para makita ang datos ng ulan at pananim nito sa iisang lugar.</p>')
R('{n} million hectares of oil palm were harvested worldwide in {n}. Five crops, {n} producing countries, 1961 to {n}.',
  '{1} juta hektar kelapa sawit dituai di seluruh dunia pada {2}. Lima tanaman, {3} negara pengeluar, 1961 hingga {4}.',
  '{1} juta hektare kelapa sawit dipanen di seluruh dunia pada {2}. Lima tanaman, {3} negara produsen, 1961 sampai {4}.',
  'En {2} se cosecharon en el mundo {1} millones de hectáreas de palma de aceite. Cinco cultivos, {3} países productores, de 1961 a {4}.',
  '{1} milyong ektarya ng oil palm ang inani sa buong mundo noong {2}. Limang pananim, {3} bansang nagpoprodyus, 1961 hanggang {4}.')
R('Urea averaged US${n} a tonne in {m}. Monthly urea, DAP, potash, palm oil, coconut oil and rubber.',
  'Purata harga urea ialah US${1} setan pada {2}. Urea, DAP, potas, minyak sawit, minyak kelapa dan getah setiap bulan.',
  'Harga rata-rata urea US${1} per ton pada {2}. Urea, DAP, kalium, minyak sawit, minyak kelapa, dan karet per bulan.',
  'La urea promedió US${1} por tonelada en {2}. Urea, DAP, potasa, aceite de palma, aceite de coco y caucho, mes a mes.',
  'Nag-average ang urea ng US${1} bawat tonelada noong {2}. Buwanang urea, DAP, potash, palm oil, langis ng niyog at goma.')
R('{n} indexed papers on the five legume cover crops, newest first.',
  '{1} kertas kajian berindeks tentang lima kekacang penutup bumi, yang terbaharu dahulu.',
  '{1} makalah terindeks tentang lima kacangan penutup tanah, yang terbaru lebih dulu.',
  '{1} artículos indexados sobre las cinco leguminosas de cobertura, los más recientes primero.',
  '{1} naka-index na papel tungkol sa limang legume cover crop, pinakabago muna.')
R('<p class="pd-meta">Source: ', '<p class="pd-meta">Sumber: ', '<p class="pd-meta">Sumber: ', '<p class="pd-meta">Fuente: ', '<p class="pd-meta">Pinagmulan: ')
R('<a class="pd-btn" href="{x}">Open</a>', '<a class="pd-btn" href="{1}">Buka</a>', '<a class="pd-btn" href="{1}">Buka</a>', '<a class="pd-btn" href="{1}">Abrir</a>', '<a class="pd-btn" href="{1}">Buksan</a>')
R('<h2 id="countries">Browse by country</h2>', '<h2 id="countries">Layari mengikut negara</h2>', '<h2 id="countries">Jelajahi menurut negara</h2>', '<h2 id="countries">Explore por país</h2>', '<h2 id="countries">Mag-browse ayon sa bansa</h2>')
R('<p>Pick a country to see its profile here: rainfall, crop areas and links to the full tables.</p>',
  '<p>Pilih negara untuk melihat profilnya di sini: taburan hujan, keluasan tanaman dan pautan ke jadual penuh.</p>',
  '<p>Pilih negara untuk melihat profilnya di sini: curah hujan, luas tanaman, dan tautan ke tabel lengkap.</p>',
  '<p>Elija un país para ver aquí su perfil: lluvia, superficie de cultivos y enlaces a las tablas completas.</p>',
  '<p>Pumili ng bansa para makita rito ang profile nito: ulan, lawak ng pananim at mga link sa buong talahanayan.</p>')
R('<summary>{g}<span>{n} countries and territories</span>', '<summary>{1}<span>{2} negara dan wilayah</span>', '<summary>{1}<span>{2} negara dan wilayah</span>',
  '<summary>{1}<span>{2} países y territorios</span>', '<summary>{1}<span>{2} bansa at teritoryo</span>')
R('data-s="1 place, {g}"', 'data-s="1 lokasi, {1}"', 'data-s="1 lokasi, {1}"', 'data-s="1 lugar, {1}"', 'data-s="1 lugar, {1}"')
R('data-s="{n} places, {g}"', 'data-s="{1} lokasi, {2}"', 'data-s="{1} lokasi, {2}"', 'data-s="{1} lugares, {2}"', 'data-s="{1} lugar, {2}"')
R('<h2>Where the figures come from</h2>', '<h2>Dari mana angka ini datang</h2>', '<h2>Asal angka-angka ini</h2>', '<h2>De dónde proceden las cifras</h2>', '<h2>Saan galing ang mga numero</h2>')
R('<th>Page</th><th>Source</th><th>Licence</th><th class="pd-hide">Refreshed</th>',
  '<th>Halaman</th><th>Sumber</th><th>Lesen</th><th class="pd-hide">Dikemas kini</th>', '<th>Halaman</th><th>Sumber</th><th>Lisensi</th><th class="pd-hide">Diperbarui</th>',
  '<th>Página</th><th>Fuente</th><th>Licencia</th><th class="pd-hide">Actualización</th>', '<th>Pahina</th><th>Pinagmulan</th><th>Lisensya</th><th class="pd-hide">Ina-update</th>')
R('<td>Plantation area</td>', '<td>Keluasan ladang</td>', '<td>Luas perkebunan</td>', '<td>Superficie de plantaciones</td>', '<td>Lawak ng plantasyon</td>')
R('<td>Prices</td>', '<td>Harga</td>', '<td>Harga</td>', '<td>Precios</td>', '<td>Presyo</td>')
R('<td>Rainfall</td>', '<td>Hujan</td>', '<td>Curah hujan</td>', '<td>Lluvia</td>', '<td>Ulan</td>')
R('<td>Research index</td>', '<td>Indeks penyelidikan</td>', '<td>Indeks riset</td>', '<td>Índice de investigación</td>', '<td>Index ng pananaliksik</td>')
R('<td class="pd-hide">Yearly</td>', '<td class="pd-hide">Tahunan</td>', '<td class="pd-hide">Tahunan</td>', '<td class="pd-hide">Anual</td>', '<td class="pd-hide">Taun-taon</td>')
R('<td class="pd-hide">Monthly</td>', '<td class="pd-hide">Bulanan</td>', '<td class="pd-hide">Bulanan</td>', '<td class="pd-hide">Mensual</td>', '<td class="pd-hide">Buwan-buwan</td>')
R('. Place names from <a', '. Nama tempat daripada <a', '. Nama tempat dari <a', '. Nombres de lugares de <a', '. Mga pangalan ng lugar mula sa <a')
R('<p>The cleaned tables and the script that collects them are public at <a href="{x}" rel="noopener">{x}</a>. You may reuse them under the same licences, with credit to the original source.</p>',
  '<p>Jadual yang telah dibersihkan dan skrip yang mengumpulkannya terbuka kepada umum di <a href="{1}" rel="noopener">{2}</a>. Anda boleh menggunakannya semula di bawah lesen yang sama, dengan kredit kepada sumber asal.</p>',
  '<p>Tabel yang sudah dibersihkan dan skrip pengumpulnya terbuka untuk umum di <a href="{1}" rel="noopener">{2}</a>. Anda boleh menggunakannya kembali dengan lisensi yang sama, dengan mencantumkan sumber aslinya.</p>',
  '<p>Las tablas depuradas y el script que las recopila son públicos en <a href="{1}" rel="noopener">{2}</a>. Puede reutilizarlos con las mismas licencias, citando la fuente original.</p>',
  '<p>Pampubliko ang nilinis na mga talahanayan at ang script na kumukuha ng mga ito sa <a href="{1}" rel="noopener">{2}</a>. Maaari mong gamitin muli ang mga ito sa ilalim ng parehong lisensya, basta bigyan ng credit ang orihinal na pinagmulan.</p>')
R('<h2>Planning tools</h2>', '<h2>Alat perancangan</h2>', '<h2>Alat perencanaan</h2>', '<h2>Herramientas de planificación</h2>', '<h2>Mga tool sa pagpaplano</h2>')
R('<p>The data pages sit beside our free calculators: the <a href="{x}">Nitrogen Fixation Calculator</a>, the <a href="{x}">Soil Erosion Calculator</a> and the <a href="{x}">climate suitability tool</a>. <a href="{x}">See all tools</a>.</p>',
  '<p>Halaman data ini melengkapi kalkulator percuma kami: <a href="{1}">[[ncalc]]</a>, <a href="{2}">[[ecalc]]</a> dan <a href="{3}">[[climate]]</a>. <a href="{4}">Lihat semua alat</a>.</p>',
  '<p>Halaman data ini melengkapi kalkulator gratis kami: <a href="{1}">[[ncalc]]</a>, <a href="{2}">[[ecalc]]</a>, dan <a href="{3}">[[climate]]</a>. <a href="{4}">Lihat semua alat</a>.</p>',
  '<p>Las páginas de datos acompañan a nuestras calculadoras gratuitas: <a href="{1}">[[ncalc]]</a>, <a href="{2}">[[ecalc]]</a> y <a href="{3}">[[climate]]</a>. <a href="{4}">Ver todas las herramientas</a>.</p>',
  '<p>Kasama ng mga pahina ng datos ang aming mga libreng calculator: ang <a href="{1}">[[ncalc]]</a>, ang <a href="{2}">[[ecalc]]</a> at ang <a href="{3}">[[climate]]</a>. <a href="{4}">Tingnan ang lahat ng tool</a>.</p>', only=("chemiseed",))
# 23 Dec 2026: the same sentence without the word "free", for a store in build_pages.NOFREE.
R('<p>The data pages sit beside our calculators: the <a href="{x}">Nitrogen Fixation Calculator</a>, the <a href="{x}">Soil Erosion Calculator</a> and the <a href="{x}">climate suitability tool</a>. <a href="{x}">See all tools</a>.</p>',
  '<p>Halaman data ini melengkapi kalkulator kami: <a href="{1}">[[ncalc]]</a>, <a href="{2}">[[ecalc]]</a> dan <a href="{3}">[[climate]]</a>. <a href="{4}">Lihat semua alat</a>.</p>',
  '<p>Halaman data ini melengkapi kalkulator kami: <a href="{1}">[[ncalc]]</a>, <a href="{2}">[[ecalc]]</a>, dan <a href="{3}">[[climate]]</a>. <a href="{4}">Lihat semua alat</a>.</p>',
  '<p>Las páginas de datos acompañan a nuestras calculadoras: <a href="{1}">[[ncalc]]</a>, <a href="{2}">[[ecalc]]</a> y <a href="{3}">[[climate]]</a>. <a href="{4}">Ver todas las herramientas</a>.</p>',
  '<p>Kasama ng mga pahina ng datos ang aming mga calculator: ang <a href="{1}">[[ncalc]]</a>, ang <a href="{2}">[[ecalc]]</a> at ang <a href="{3}">[[climate]]</a>. <a href="{4}">Tingnan ang lahat ng tool</a>.</p>', only=("kudzu",))
R('Tropical plantation data', 'Data perladangan tropika', 'Data perkebunan tropis', 'Datos de plantaciones tropicales', 'Datos ng tropikal na plantasyon')
R('Open data on tropical plantation crops compiled from FAOSTAT, the World Bank, NASA POWER and OpenAlex.',
  'Data terbuka tentang tanaman ladang tropika yang disusun daripada FAOSTAT, Bank Dunia, NASA POWER dan OpenAlex.',
  'Data terbuka tentang tanaman perkebunan tropis yang dihimpun dari FAOSTAT, Bank Dunia, NASA POWER, dan OpenAlex.',
  'Datos abiertos sobre cultivos de plantaciones tropicales recopilados de FAOSTAT, el Banco Mundial, NASA POWER y OpenAlex.',
  'Bukás na datos tungkol sa mga tropikal na pananim sa plantasyon na tinipon mula sa FAOSTAT, World Bank, NASA POWER at OpenAlex.')

# ---------------------------------------------------------------- shared by several pages
R('Plantation area by country', 'Keluasan ladang mengikut negara', 'Luas perkebunan menurut negara', 'Superficie de plantaciones por país', 'Lawak ng plantasyon ayon sa bansa')
R('[[Fert]] and commodity prices', 'Harga baja dan komoditi', 'Harga pupuk dan komoditas', 'Precios de fertilizantes y materias primas', 'Presyo ng pataba at commodity')
R('Tropical rainfall by region', 'Taburan hujan tropika mengikut wilayah', 'Curah hujan tropis menurut wilayah', 'Lluvia tropical por región', 'Tropikal na ulan ayon sa rehiyon')
R('Cover crop research index', 'Indeks penyelidikan tanaman penutup bumi', 'Indeks riset tanaman penutup tanah', 'Índice de investigación sobre cultivos de cobertura', 'Index ng pananaliksik sa cover crop')
R('<h2>More plantation data</h2>', '<h2>Data perladangan lain</h2>', '<h2>Data perkebunan lainnya</h2>', '<h2>Más datos de plantaciones</h2>', '<h2>Iba pang datos ng plantasyon</h2>')
R('<p>Oil palm, coconut, rubber, cocoa and banana hectares for every producing country, with a country search.</p>',
  '<p>Hektar kelapa sawit, kelapa, getah, koko dan pisang bagi setiap negara pengeluar, dengan carian negara.</p>',
  '<p>Luas kelapa sawit, kelapa, karet, kakao, dan pisang dalam hektare untuk setiap negara produsen, dengan pencarian negara.</p>',
  '<p>Hectáreas de palma de aceite, cocotero, caucho, cacao y banano en cada país productor, con buscador por país.</p>',
  '<p>Ektarya ng oil palm, niyog, goma, kakaw at saging sa bawat bansang nagpoprodyus, may paghahanap ayon sa bansa.</p>')
R('<p>Monthly urea, DAP, potash, palm oil, coconut oil and rubber benchmarks.</p>',
  '<p>Harga penanda aras bulanan urea, DAP, potas, minyak sawit, minyak kelapa dan getah.</p>',
  '<p>Harga acuan bulanan urea, DAP, kalium, minyak sawit, minyak kelapa, dan karet.</p>',
  '<p>Precios de referencia mensuales de urea, DAP, potasa, aceite de palma, aceite de coco y caucho.</p>',
  '<p>Buwanang benchmark na presyo ng urea, DAP, potash, palm oil, langis ng niyog at goma.</p>')
R('<p>Monthly rainfall for {n} places in {n} tropical countries and territories.</p>',
  '<p>Hujan bulanan bagi {1} lokasi di {2} negara dan wilayah tropika.</p>', '<p>Curah hujan bulanan untuk {1} lokasi di {2} negara dan wilayah tropis.</p>',
  '<p>Lluvia mensual de {1} lugares en {2} países y territorios tropicales.</p>', '<p>Buwanang ulan sa {1} lugar sa {2} tropikal na bansa at teritoryo.</p>')
R('<p>Recent journal articles on the five legume cover crops.</p>',
  '<p>Artikel jurnal terkini tentang lima kekacang penutup bumi.</p>', '<p>Artikel jurnal terbaru tentang lima kacangan penutup tanah.</p>',
  '<p>Artículos de revistas recientes sobre las cinco leguminosas de cobertura.</p>', '<p>Mga bagong artikulo sa journal tungkol sa limang legume cover crop.</p>')
R('<a class="pd-btn2" href="{x}">Open the page</a>', '<a class="pd-btn2" href="{1}">Buka halaman</a>', '<a class="pd-btn2" href="{1}">Buka halaman</a>',
  '<a class="pd-btn2" href="{1}">Abrir la página</a>', '<a class="pd-btn2" href="{1}">Buksan ang pahina</a>')
R('aria-label="Clear the search"', 'aria-label="Kosongkan carian"', 'aria-label="Hapus pencarian"', 'aria-label="Borrar la búsqueda"', 'aria-label="I-clear ang paghahanap"')
R('placeholder="For example: {x}"', 'placeholder="Contoh: {1}"', 'placeholder="Contoh: {1}"', 'placeholder="Por ejemplo: {1}"', 'placeholder="Halimbawa: {1}"')
R('aria-label="Trend line"', 'aria-label="Garis arah aliran"', 'aria-label="Garis tren"', 'aria-label="Línea de tendencia"', 'aria-label="Linya ng trend"')
R('aria-label="Price lines"', 'aria-label="Garis harga"', 'aria-label="Garis harga"', 'aria-label="Líneas de precios"', 'aria-label="Mga linya ng presyo"')
R('aria-label="Monthly rainfall bars"', 'aria-label="Bar hujan bulanan"', 'aria-label="Batang curah hujan bulanan"', 'aria-label="Barras de lluvia mensual"', 'aria-label="Mga bar ng buwanang ulan"')
R('<strong>Source and licence.</strong> {h} Data pulled on {d} and refreshed on a schedule. <a href="{x}" rel="noopener">Download the full table (CSV)</a> or see <a href="{x}" rel="noopener">how the figures are collected</a>.',
  '<strong>Sumber dan lesen.</strong> {1} Data diambil pada {2} dan dikemas kini secara berkala. <a href="{3}" rel="noopener">Muat turun jadual penuh (CSV)</a> atau lihat <a href="{4}" rel="noopener">cara angka ini dikumpulkan</a>.',
  '<strong>Sumber dan lisensi.</strong> {1} Data diambil pada {2} dan diperbarui secara berkala. <a href="{3}" rel="noopener">Unduh tabel lengkap (CSV)</a> atau lihat <a href="{4}" rel="noopener">cara angka ini dikumpulkan</a>.',
  '<strong>Fuente y licencia.</strong> {1} Datos obtenidos el {2} y actualizados periódicamente. <a href="{3}" rel="noopener">Descargue la tabla completa (CSV)</a> o vea <a href="{4}" rel="noopener">cómo se recopilan las cifras</a>.',
  '<strong>Pinagmulan at lisensya.</strong> {1} Kinuha ang datos noong {2} at regular na ina-update. <a href="{3}" rel="noopener">I-download ang buong talahanayan (CSV)</a> o tingnan <a href="{4}" rel="noopener">kung paano kinokolekta ang mga numero</a>.')

# ---------------------------------------------------------------- citation box (every page)
R('<h2>Cite or reuse this page</h2>', '<h2>Petik atau guna semula halaman ini</h2>', '<h2>Kutip atau gunakan kembali halaman ini</h2>',
  '<h2>Cite o reutilice esta página</h2>', '<h2>I-cite o gamitin muli ang pahinang ito</h2>')
R('<p>You may reuse these figures under the source licence named on this page. Please credit the original source and link to this page.</p>',
  '<p>Anda boleh menggunakan semula angka ini di bawah lesen sumber yang dinyatakan di halaman ini. Sila kreditkan sumber asal dan pautkan ke halaman ini.</p>',
  '<p>Anda boleh menggunakan kembali angka ini dengan lisensi sumber yang disebutkan di halaman ini. Mohon cantumkan sumber aslinya dan tautkan ke halaman ini.</p>',
  '<p>Puede reutilizar estas cifras con la licencia de la fuente indicada en esta página. Cite la fuente original y enlace a esta página.</p>',
  '<p>Maaari mong gamitin muli ang mga numerong ito sa ilalim ng lisensya ng pinagmulan na nakasaad sa pahinang ito. Pakibigyan ng credit ang orihinal na pinagmulan at mag-link sa pahinang ito.</p>')
R('<p class="pd-meta">Suggested citation</p>', '<p class="pd-meta">Cadangan petikan</p>', '<p class="pd-meta">Contoh kutipan</p>',
  '<p class="pd-meta">Cita sugerida</p>', '<p class="pd-meta">Mungkahing citation</p>')
R('. Compiled from {x}. Updated {d}. {x}/pages/', '. Disusun daripada {1}. Dikemas kini {2}. {3}/ms/pages/', '. Dihimpun dari {1}. Diperbarui {2}. {3}/id/pages/',
  '. Compilado a partir de {1}. Actualizado el {2}. {3}/es/pages/', '. Tinipon mula sa {1}. Na-update noong {2}. {3}/fil/pages/')
R('data-done="Copied">Copy the citation</button>', 'data-done="Disalin">Salin petikan</button>', 'data-done="Tersalin">Salin kutipan</button>',
  'data-done="Copiada">Copiar la cita</button>', 'data-done="Nakopya na">Kopyahin ang citation</button>')

# ---------------------------------------------------------------- chart embeds: the fold on the prices and area pages, the code to paste, the chart files
def RA(en, ms, id, es, fil):
    """Alt text of an embeddable chart: once on the page preview, once inside the code to paste."""
    R('alt="%s"' % en, 'alt="%s"' % ms, 'alt="%s"' % id, 'alt="%s"' % es, 'alt="%s"' % fil)
    R('alt=&quot;%s&quot;' % en, 'alt=&quot;%s&quot;' % ms, 'alt=&quot;%s&quot;' % id, 'alt=&quot;%s&quot;' % es, 'alt=&quot;%s&quot;' % fil)

R('<summary>Embed this chart</summary>', '<summary>Benamkan carta ini</summary>', '<summary>Sematkan grafik ini</summary>', '<summary>Insertar este gráfico</summary>', '<summary>I-embed ang chart na ito</summary>')
R('<p>Show this chart on your own website: copy the code below into your page. The chart is redrawn when the source publishes new figures, and its caption links to this page.</p>',
  '<p>Paparkan carta ini di laman web anda sendiri: salin kod di bawah ke dalam halaman anda. Carta ini dilukis semula apabila sumbernya menerbitkan angka baharu, dan kapsyennya memaut ke halaman ini.</p>',
  '<p>Tampilkan grafik ini di situs web Anda sendiri: salin kode di bawah ke halaman Anda. Grafik digambar ulang setiap kali sumbernya menerbitkan angka baru, dan keterangannya menautkan ke halaman ini.</p>',
  '<p>Muestre este gráfico en su propio sitio web: copie el código de abajo en su página. El gráfico se actualiza cuando la fuente publica nuevas cifras, y su leyenda enlaza a esta página.</p>',
  '<p>Ipakita ang chart na ito sa sarili mong website: kopyahin ang code sa ibaba papunta sa iyong pahina. Ginagawang muli ang chart kapag naglathala ang source ng bagong datos, at may link ang caption nito pabalik sa pahinang ito.</p>')
R('aria-label="Embed code"', 'aria-label="Kod benam"', 'aria-label="Kode sematan"', 'aria-label="Código para insertar"', 'aria-label="Code para sa embed"')
R('data-done="Copied" data-act="embed_copy" data-lab="{x}">Copy the embed code</button>',
  'data-done="Disalin" data-act="embed_copy" data-lab="{1}">Salin kod benam</button>', 'data-done="Tersalin" data-act="embed_copy" data-lab="{1}">Salin kode sematan</button>',
  'data-done="Copiado" data-act="embed_copy" data-lab="{1}">Copiar el código</button>', 'data-done="Nakopya na" data-act="embed_copy" data-lab="{1}">Kopyahin ang embed code</button>')
R('&lt;figcaption&gt;Chart: &lt;a href=', '&lt;figcaption&gt;Carta: &lt;a href=', '&lt;figcaption&gt;Grafik: &lt;a href=', '&lt;figcaption&gt;Gráfico: &lt;a href=', '&lt;figcaption&gt;Chart: &lt;a href=')
R('&lt;/a&gt;. Data: {x}.&lt;/figcaption&gt;', '&lt;/a&gt;. Data: {1}.&lt;/figcaption&gt;', '&lt;/a&gt;. Data: {1}.&lt;/figcaption&gt;', '&lt;/a&gt;. Datos: {1}.&lt;/figcaption&gt;', '&lt;/a&gt;. Datos: {1}.&lt;/figcaption&gt;')
RA('[[Fert]] prices over ten years: urea, DAP and potash in US dollars a tonne', 'Harga baja dalam sepuluh tahun: urea, DAP dan potas dalam dolar AS setan',
   'Harga pupuk selama sepuluh tahun: urea, DAP, dan kalium dalam dolar AS per ton', 'Precios de fertilizantes en diez años: urea, DAP y potasa en dólares estadounidenses por tonelada',
   'Presyo ng pataba sa loob ng sampung taon: urea, DAP at potash sa US dollar bawat tonelada')
RA('Palm oil and coconut oil prices over ten years in US dollars a tonne', 'Harga minyak sawit dan minyak kelapa dalam sepuluh tahun dalam dolar AS setan',
   'Harga minyak sawit dan minyak kelapa selama sepuluh tahun dalam dolar AS per ton', 'Precios del aceite de palma y del aceite de coco en diez años, en dólares estadounidenses por tonelada',
   'Presyo ng palm oil at langis ng niyog sa loob ng sampung taon sa US dollar bawat tonelada')
RA('{C} area harvested: the ten largest countries in {n}', 'Keluasan {1l} dituai: sepuluh negara terbesar pada {2}', 'Luas panen {1l}: sepuluh negara terbesar pada {2}',
   'Superficie cosechada de {1l}: los diez países con mayor superficie en {2}', 'Lawak na inanihan ng {1l}: ang sampung pinakamalaking bansa noong {2}')
# inside the chart files (</t closes both the title and the heading text)
R('>[[Fert]] prices over ten years</t', '>Harga baja dalam sepuluh tahun</t', '>Harga pupuk selama sepuluh tahun</t', '>Precios de fertilizantes en diez años</t', '>Presyo ng pataba sa loob ng sampung taon</t')
R('>Urea, DAP and potash in US dollars a tonne</text>', '>Urea, DAP dan potas dalam dolar AS setan</text>', '>Urea, DAP, dan kalium dalam dolar AS per ton</text>',
  '>Urea, DAP y potasa en dólares estadounidenses por tonelada</text>', '>Urea, DAP at potash sa US dollar bawat tonelada</text>')
R('>Palm oil and coconut oil prices over ten years</t', '>Harga minyak sawit dan minyak kelapa dalam sepuluh tahun</t', '>Harga minyak sawit dan minyak kelapa selama sepuluh tahun</t',
  '>Precios del aceite de palma y del aceite de coco en diez años</t', '>Presyo ng palm oil at langis ng niyog sa loob ng sampung taon</t')
R('>US dollars a tonne</text>', '>Dolar AS setan</text>', '>Dolar AS per ton</text>', '>Dólares estadounidenses por tonelada</text>', '>US dollar bawat tonelada</text>')
R('<tspan>{m}</tspan>', '<tspan>{1}</tspan>', '<tspan>{1}</tspan>', '<tspan>{1}</tspan>', '<tspan>{1}</tspan>')
# phone-size charts: a short month and the year at each end of the time axis (optional: only a store named in build_pages.PHONE has them)
R('<tspan>{S} {x}</tspan>', '<tspan>{1} {2}</tspan>', '<tspan>{1} {2}</tspan>', '<tspan>{1} {2}</tspan>', '<tspan>{1} {2}</tspan>', opt=True)
R('>{C} area harvested: top ten countries, {n}</t', '>Keluasan {1l} dituai: sepuluh negara teratas, {2}</t', '>Luas panen {1l}: sepuluh negara teratas, {2}</t',
  '>Superficie cosechada de {1l}: los diez primeros países, {2}</t', '>Lawak na inanihan ng {1l}: nangungunang sampung bansa, {2}</t')
R('>Hectares, and share of the world total of {n} hectares</text>', '>Hektar, dan bahagian daripada jumlah dunia sebanyak {1} hektar</text>', '>Hektare, dan pangsa dari total dunia sebesar {1} hektare</text>',
  '>Hectáreas y porcentaje del total mundial de {1} hectáreas</text>', '>Ektarya, at bahagi sa kabuuang {1} ektarya ng buong mundo</text>')
R('>Source: {x}.</text>', '>Sumber: {1}.</text>', '>Sumber: {1}.</text>', '>Fuente: {1}.</text>', '>Pinagmulan: {1}.</text>')
R('>Chart: {x}</text>', '>Carta: {1}</text>', '>Grafik: {1}</text>', '>Gráfico: {1}</text>', '>Chart: {1}</text>')

def made(why_en, src_en, why, src):
    head = {"ms": "<strong>Cara halaman ini dihasilkan.</strong> {1} menyusunnya %s. Skrip awam mengambil angka terus daripada %s secara berkala dan membina jadualnya, jadi tiada angka di sini yang ditaip dengan tangan. Skrip dan fail-failnya ada di <a href=\"{2}\" rel=\"noopener\">GitHub</a>.",
            "id": "<strong>Cara halaman ini dibuat.</strong> {1} menyusunnya %s. Skrip publik mengambil angka langsung dari %s secara berkala dan menyusun tabelnya, sehingga tidak ada angka di sini yang diketik dengan tangan. Skrip dan berkasnya ada di <a href=\"{2}\" rel=\"noopener\">GitHub</a>.",
            "es": "<strong>Cómo se elabora esta página.</strong> {1} la compila %s. Un script público toma las cifras directamente %s de forma periódica y genera las tablas, de modo que ninguna cifra se escribe a mano. El script y los archivos están en <a href=\"{2}\" rel=\"noopener\">GitHub</a>.",
            "fil": "<strong>Paano ginawa ang pahinang ito.</strong> Tinitipon ito ng {1} %s. Isang pampublikong script ang kumukuha ng mga numero nang direkta mula sa %s ayon sa iskedyul at bumubuo ng mga talahanayan, kaya walang numero rito na tinipa nang mano-mano. Nasa <a href=\"{2}\" rel=\"noopener\">GitHub</a> ang script at ang mga file."}
    R('<strong>How this page is made.</strong> {x} compiles it %s. A public script pulls the figures straight from %s on a schedule and builds the tables, so no number here is typed by hand. The script and the files are on <a href="{x}" rel="noopener">GitHub</a>.' % (why_en, src_en),
      *[head[l] % (why[l], src[l]) for l in ORDER])

made("for growers, buyers and students who need plantation crop areas in one place", "FAOSTAT",
     {"ms": "untuk penanam, pembeli dan pelajar yang memerlukan keluasan tanaman ladang di satu tempat", "id": "untuk pekebun, pembeli, dan pelajar yang membutuhkan luas tanaman perkebunan di satu tempat",
      "es": "para productores, compradores y estudiantes que necesitan en un solo lugar la superficie de los cultivos de plantación", "fil": "para sa mga nagtatanim, mamimili at estudyanteng kailangan ang lawak ng mga pananim sa plantasyon sa iisang lugar"},
     {"ms": "FAOSTAT", "id": "FAOSTAT", "es": "de FAOSTAT", "fil": "FAOSTAT"})
made("for growers who budget inputs against crop prices", "the World Bank",
     {"ms": "untuk penanam yang merancang belanjawan input berbanding harga hasil tanaman", "id": "untuk pekebun yang menyusun anggaran input terhadap harga hasil panen",
      "es": "para productores que presupuestan los insumos frente a los precios de las cosechas", "fil": "para sa mga nagtatanim na nagba-budget ng input batay sa presyo ng ani"},
     {"ms": "Bank Dunia", "id": "Bank Dunia", "es": "del Banco Mundial", "fil": "World Bank"})
made("for growers and planners who ask us when the rains come where they plant", "NASA POWER",
     {"ms": "untuk penanam dan perancang yang bertanya kepada kami bila musim hujan bermula di kawasan tanaman mereka", "id": "untuk pekebun dan perencana yang menanyakan kepada kami kapan musim hujan datang di lokasi tanam mereka",
      "es": "para productores y planificadores que nos preguntan cuándo llegan las lluvias donde siembran", "fil": "para sa mga nagtatanim at nagpaplano na nagtatanong sa amin kung kailan dumarating ang ulan sa kanilang taniman"},
     {"ms": "NASA POWER", "id": "NASA POWER", "es": "de NASA POWER", "fil": "NASA POWER"})
made("for agronomists and students looking for the published evidence on each species", "OpenAlex",
     {"ms": "untuk ahli agronomi dan pelajar yang mencari bukti terbitan bagi setiap spesies", "id": "untuk agronom dan pelajar yang mencari bukti terbitan tentang setiap spesies",
      "es": "para agrónomos y estudiantes que buscan la evidencia publicada sobre cada especie", "fil": "para sa mga agronomist at estudyanteng naghahanap ng nailathalang ebidensya tungkol sa bawat species"},
     {"ms": "OpenAlex", "id": "OpenAlex", "es": "de OpenAlex", "fil": "OpenAlex"})

R('<h2 id="faq">Common questions</h2>', '<h2 id="faq">Soalan lazim</h2>', '<h2 id="faq">Pertanyaan umum</h2>', '<h2 id="faq">Preguntas frecuentes</h2>', '<h2 id="faq">Mga karaniwang tanong</h2>')
R('<h2>Planning ground cover for a planting?</h2>', '<h2>Merancang litupan bumi untuk tanaman anda?</h2>', '<h2>Merencanakan penutup tanah untuk penanaman Anda?</h2>',
  '<h2>¿Planifica la cobertura del suelo de una plantación?</h2>', '<h2>Nagpaplano ng ground cover para sa isang taniman?</h2>')
R('We supply legume cover crop seed for oil palm, coconut and rubber plantings.', 'Kami membekalkan benih kekacang penutup bumi untuk tanaman kelapa sawit, kelapa dan getah.',
  'Kami memasok benih kacangan penutup tanah untuk pertanaman kelapa sawit, kelapa, dan karet.', 'Suministramos semilla de leguminosas de cobertura para plantaciones de palma de aceite, cocotero y caucho.',
  'Nagsusuplay kami ng buto ng legume cover crop para sa mga taniman ng oil palm, niyog at goma.')
R('Legume cover crops protect the soil between young palms, coconuts and rubber.', 'Kekacang penutup bumi melindungi tanah di antara pokok sawit, kelapa dan getah yang masih muda.',
  'Kacangan penutup tanah melindungi tanah di antara tanaman kelapa sawit, kelapa, dan karet yang masih muda.', 'Las leguminosas de cobertura protegen el suelo entre palmas, cocoteros y árboles de caucho jóvenes.',
  'Pinoprotektahan ng legume cover crop ang lupa sa pagitan ng mga batang palma, niyog at goma.')
R('Tell us the crop, the area and the country and we will reply with a quotation.', 'Beritahu kami tanaman, keluasan dan negara anda, dan kami akan membalas dengan sebut harga.',
  'Sampaikan tanaman, luas lahan, dan negara Anda, dan kami akan membalas dengan penawaran harga.', 'Indíquenos el cultivo, la superficie y el país, y le responderemos con una cotización.',
  'Sabihin sa amin ang pananim, ang lawak at ang bansa, at sasagot kami ng quotation.')
R('Cover crops and soil conditioners are planned around input costs. Tell us your crop and area and we will reply with a quotation.',
  'Tanaman penutup bumi dan perapi tanah dirancang berdasarkan kos input. Beritahu kami tanaman dan keluasan anda, dan kami akan membalas dengan sebut harga.',
  'Tanaman penutup tanah dan pembenah tanah direncanakan berdasarkan biaya input. Sampaikan tanaman dan luas lahan Anda, dan kami akan membalas dengan penawaran harga.',
  'Los cultivos de cobertura y los acondicionadores de suelo se planifican según el costo de los insumos. Indíquenos su cultivo y su superficie, y le responderemos con una cotización.',
  'Pinaplano ang mga cover crop at soil conditioner batay sa gastos sa input. Sabihin sa amin ang iyong pananim at lawak, at sasagot kami ng quotation.')
R('Tell us where the planting is and when the rains start. We will reply with a quotation and the seed quantity for your area.',
  'Beritahu kami lokasi tanaman dan bila hujan bermula. Kami akan membalas dengan sebut harga dan kuantiti benih untuk keluasan anda.',
  'Sampaikan lokasi penanaman dan kapan musim hujan dimulai. Kami akan membalas dengan penawaran harga dan jumlah benih untuk luas lahan Anda.',
  'Indíquenos dónde está la plantación y cuándo empiezan las lluvias. Le responderemos con una cotización y la cantidad de semilla para su superficie.',
  'Sabihin sa amin kung saan ang taniman at kung kailan nagsisimula ang tag-ulan. Sasagot kami ng quotation at ng dami ng buto para sa iyong lawak.')
R('We supply seed of all five species, germination- and purity-tested to ISTA and AOSA methods. Tell us the species and area and we will reply with a quotation.',
  'Kami membekalkan benih kesemua lima spesies, yang diuji percambahan dan ketulenannya mengikut kaedah ISTA dan AOSA. Beritahu kami spesies dan keluasan, dan kami akan membalas dengan sebut harga.',
  'Kami memasok benih kelima spesies, yang diuji daya kecambah dan kemurniannya menurut metode ISTA dan AOSA. Sampaikan spesies dan luas lahan, dan kami akan membalas dengan penawaran harga.',
  'Suministramos semilla de las cinco especies, con germinación y pureza analizadas según los métodos ISTA y AOSA. Indíquenos la especie y la superficie, y le responderemos con una cotización.',
  'Nagsusuplay kami ng buto ng lahat ng limang species, na sinuri ang germination at purity ayon sa mga pamamaraan ng ISTA at AOSA. Sabihin sa amin ang species at lawak, at sasagot kami ng quotation.')

# ---------------------------------------------------------------- plantation area by country
R('<p class="pd-lead">{x} harvested {x} hectares of oil palm in {n}, {n}% of the world total of {x} hectares. This page gives the harvested area of five tropical plantation crops for all {n} producing countries, from 1961 to {n}. Type a country to see its figures.</p>',
  '<p class="pd-lead">{1} menuai {2} hektar kelapa sawit pada {3}, iaitu {4}% daripada jumlah dunia sebanyak {5} hektar. Halaman ini memberikan keluasan dituai bagi lima tanaman ladang tropika untuk kesemua {6} negara pengeluar, dari 1961 hingga {7}. Taip nama negara untuk melihat angkanya.</p>',
  '<p class="pd-lead">{1} memanen {2} hektare kelapa sawit pada {3}, {4}% dari total dunia sebesar {5} hektare. Halaman ini menyajikan luas panen lima tanaman perkebunan tropis untuk seluruh {6} negara produsen, dari 1961 sampai {7}. Ketik nama negara untuk melihat angkanya.</p>',
  '<p class="pd-lead">{1} cosechó {2} hectáreas de palma de aceite en {3}, el {4}% del total mundial de {5} hectáreas. Esta página ofrece la superficie cosechada de cinco cultivos de plantación tropicales en los {6} países productores, de 1961 a {7}. Escriba un país para ver sus cifras.</p>',
  '<p class="pd-lead">Nakapag-ani ang {1} ng {2} ektarya ng oil palm noong {3}, {4}% ng kabuuan sa mundo na {5} ektarya. Ibinibigay ng pahinang ito ang lawak na inanihan ng limang tropikal na pananim sa plantasyon para sa lahat ng {6} bansang nagpoprodyus, mula 1961 hanggang {7}. Mag-type ng bansa para makita ang mga numero nito.</p>')
R('<p class="pd-meta">Figures: FAOSTAT, area harvested. Updated {d}.</p>', '<p class="pd-meta">Angka: FAOSTAT, keluasan dituai. Dikemas kini {1}.</p>',
  '<p class="pd-meta">Angka: FAOSTAT, luas panen. Diperbarui {1}.</p>', '<p class="pd-meta">Cifras: FAOSTAT, superficie cosechada. Actualizado el {1}.</p>',
  '<p class="pd-meta">Datos: FAOSTAT, lawak na inanihan. Na-update noong {1}.</p>')
R('<h2 id="explore">Look up a country</h2>', '<h2 id="explore">Cari negara</h2>', '<h2 id="explore">Cari negara</h2>', '<h2 id="explore">Consulte un país</h2>', '<h2 id="explore">Maghanap ng bansa</h2>')
R('id="pd-q-l">Find a country</label>', 'id="pd-q-l">Cari negara</label>', 'id="pd-q-l">Cari negara</label>', 'id="pd-q-l">Buscar un país</label>', 'id="pd-q-l">Maghanap ng bansa</label>')
R('aria-live="polite">{n} countries. Start typing a name.</p>', 'aria-live="polite">{1} negara. Mula menaip nama.</p>', 'aria-live="polite">{1} negara. Mulai ketik nama.</p>',
  'aria-live="polite">{1} países. Empiece a escribir un nombre.</p>', 'aria-live="polite">{1} bansa. Simulang i-type ang pangalan.</p>')
R('<p class="pd-meta">Area harvested in {n}. Rank among producing countries and share of the world area.</p>',
  '<p class="pd-meta">Keluasan dituai pada {1}. Kedudukan dalam kalangan negara pengeluar dan bahagian daripada keluasan dunia.</p>',
  '<p class="pd-meta">Luas panen pada {1}. Peringkat di antara negara produsen dan pangsa dari luas dunia.</p>',
  '<p class="pd-meta">Superficie cosechada en {1}. Puesto entre los países productores y participación en la superficie mundial.</p>',
  '<p class="pd-meta">Lawak na inanihan noong {1}. Ranggo sa mga bansang nagpoprodyus at bahagi sa lawak ng mundo.</p>')
R('<th>Crop</th>', '<th>Tanaman</th>', '<th>Tanaman</th>', '<th>Cultivo</th>', '<th>Pananim</th>')
R('>Hectares</th>', '>Hektar</th>', '>Hektare</th>', '>Hectáreas</th>', '>Ektarya</th>')
R('<th>Rank</th>', '<th>Kedudukan</th>', '<th>Peringkat</th>', '<th>Puesto</th>', '<th>Ranggo</th>')
R('<th>Share</th>', '<th>Bahagian</th>', '<th>Pangsa</th>', '<th>Participación</th>', '<th>Bahagi</th>')
R('>Since {n}</th>', '>Sejak {1}</th>', '>Sejak {1}</th>', '>Desde {1}</th>', '>Mula {1}</th>')
R('>FAO flag</th>', '>Penanda FAO</th>', '>Penanda FAO</th>', '>Indicador FAO</th>', '>Flag ng FAO</th>')
R('<th>Country</th>', '<th>Negara</th>', '<th>Negara</th>', '<th>País</th>', '<th>Bansa</th>')
R('>World share</th>', '>Bahagian dunia</th>', '>Pangsa dunia</th>', '>Participación mundial</th>', '>Bahagi sa mundo</th>')
R('>Relative size</th>', '>Saiz relatif</th>', '>Ukuran relatif</th>', '>Tamaño relativo</th>', '>Relatibong laki</th>')
R('<td>{n} of {n}</td>', '<td>{1} daripada {2}</td>', '<td>{1} dari {2}</td>', '<td>{1} de {2}</td>', '<td>{1} sa {2}</td>')
R('<p class="pd-meta">Area by year. Pick a crop.</p>', '<p class="pd-meta">Keluasan mengikut tahun. Pilih tanaman.</p>', '<p class="pd-meta">Luas per tahun. Pilih tanaman.</p>',
  '<p class="pd-meta">Superficie por año. Elija un cultivo.</p>', '<p class="pd-meta">Lawak bawat taon. Pumili ng pananim.</p>')
R('id="pd-out">{x} harvested {x} hectares of {c} in {n}. Peak: {x} hectares.</p>',
  'id="pd-out">{1} menuai {2} hektar {3} pada {4}. Puncak: {5} hektar.</p>', 'id="pd-out">{1} memanen {2} hektare {3} pada {4}. Puncak: {5} hektare.</p>',
  'id="pd-out">{1} cosechó {2} hectáreas de {3} en {4}. Máximo: {5} hectáreas.</p>', 'id="pd-out">Nakapag-ani ang {1} ng {2} ektarya ng {3} noong {4}. Pinakamataas: {5} ektarya.</p>')
R('id="pd-pf" href="{x}">{x} country profile</a>', 'id="pd-pf" href="{1}">Profil negara {2}</a>', 'id="pd-pf" href="{1}">Profil negara {2}</a>',
  'id="pd-pf" href="{1}">Perfil de país: {2}</a>', 'id="pd-pf" href="{1}">Profile ng bansa: {2}</a>')
R('">{C} area by country, {n}</h2>', '">Keluasan {1l} mengikut negara, {2}</h2>', '">Luas {1l} menurut negara, {2}</h2>', '">Superficie de {1l} por país, {2}</h2>', '">Lawak ng {1l} ayon sa bansa, {2}</h2>')
R('<p>The world harvested {x} hectares of {c} in {n} ({p} since {n}) across {n} countries. {x}, {x} and {x} hold the three largest areas.</p>',
  '<p>Dunia menuai {1} hektar {2} pada {3} ({4} sejak {5}) di {6} negara. {7}, {8} dan {9} mempunyai tiga keluasan terbesar.</p>',
  '<p>Dunia memanen {1} hektare {2} pada {3} ({4} sejak {5}) di {6} negara. {7}, {8}, dan {9} memiliki tiga luas terbesar.</p>',
  '<p>El mundo cosechó {1} hectáreas de {2} en {3} ({4} desde {5}) en {6} países. {7}, {8} y {9} tienen las tres superficies más grandes.</p>',
  '<p>Nakapag-ani ang mundo ng {1} ektarya ng {2} noong {3} ({4} mula {5}) sa {6} bansa. Ang {7}, {8} at {9} ang may tatlong pinakamalaking lawak.</p>')
R('<p class="pd-meta">FAO flags on the {n} figures. ', '<p class="pd-meta">Penanda FAO bagi angka {1}. ', '<p class="pd-meta">Penanda FAO pada angka {1}. ',
  '<p class="pd-meta">Indicadores FAO de las cifras de {1}. ', '<p class="pd-meta">Mga flag ng FAO sa mga numero ng {1}. ')
R('<summary>All {n} countries<span>{C} area harvested, {n}. Tap a heading to sort.</span>',
  '<summary>Kesemua {1} negara<span>Keluasan {2l} dituai, {3}. Ketik tajuk lajur untuk menyusun.</span>',
  '<summary>Semua {1} negara<span>Luas panen {2l}, {3}. Ketuk judul kolom untuk mengurutkan.</span>',
  '<summary>Los {1} países<span>Superficie cosechada de {2l}, {3}. Toque un encabezado para ordenar.</span>',
  '<summary>Lahat ng {1} bansa<span>Lawak na inanihan ng {2l}, {3}. I-tap ang heading para i-sort.</span>')
R('"Area harvested" counts land a crop was gathered from in the year, so young plantings that are not yet bearing are not included, and FAO flags each figure as official, estimated, imputed by the receiving agency, or taken from an external source.',
  '"Keluasan dituai" mengira tanah tempat sesuatu tanaman dituai dalam tahun itu, jadi tanaman muda yang belum berbuah tidak dikira, dan FAO menandakan setiap angka sebagai rasmi, anggaran, diimput oleh agensi penerima, atau diambil daripada sumber luar.',
  '"Luas panen" menghitung lahan tempat suatu tanaman dipanen dalam tahun tersebut, sehingga tanaman muda yang belum menghasilkan tidak dihitung, dan FAO menandai setiap angka sebagai resmi, estimasi, imputasi oleh lembaga penerima, atau diambil dari sumber eksternal.',
  '"Superficie cosechada" cuenta la tierra de la que se recogió un cultivo en el año, de modo que las plantaciones jóvenes que aún no producen no se incluyen, y la FAO indica si cada cifra es oficial, estimada, imputada por el organismo receptor o tomada de una fuente externa.',
  '"Lawak na inanihan" ang bilang ng lupang pinag-anihan ng pananim sa taong iyon, kaya hindi kasama ang mga batang taniman na hindi pa namumunga, at minamarkahan ng FAO ang bawat numero bilang opisyal, tantiya, imputed ng ahensyang tumatanggap, o kinuha mula sa panlabas na source.')
R('Which country has the largest {c} area?', 'Negara manakah yang mempunyai keluasan {1} terbesar?', 'Negara mana yang memiliki luas {1} terbesar?',
  '¿Qué país tiene la mayor superficie de {1}?', 'Aling bansa ang may pinakamalaking lawak ng {1}?')
R('{x}, with {x} hectares harvested in {n}, {n}% of the world total (FAOSTAT).', '{1}, dengan {2} hektar dituai pada {3}, iaitu {4}% daripada jumlah dunia (FAOSTAT).',
  '{1}, dengan {2} hektare dipanen pada {3}, {4}% dari total dunia (FAOSTAT).', '{1}, con {2} hectáreas cosechadas en {3}, el {4}% del total mundial (FAOSTAT).',
  '{1}, na may {2} ektaryang inani noong {3}, {4}% ng kabuuan sa mundo (FAOSTAT).')
R(' FAO flags this figure as estimated.', ' FAO menandakan angka ini sebagai anggaran.', ' FAO menandai angka ini sebagai estimasi.', ' La FAO indica que esta cifra es estimada.', ' Minamarkahan ng FAO ang numerong ito bilang tantiya.', opt=True)
R(' FAO flags this figure as imputed.', ' FAO menandakan angka ini sebagai diimput.', ' FAO menandai angka ini sebagai imputasi.', ' La FAO indica que esta cifra es imputada.', ' Minamarkahan ng FAO ang numerong ito bilang imputed.', opt=True)
R(' FAO flags this figure as coming from an external source.', ' FAO menandakan angka ini sebagai daripada sumber luar.', ' FAO menandai angka ini sebagai berasal dari sumber eksternal.',
  ' La FAO indica que esta cifra procede de una fuente externa.', ' Minamarkahan ng FAO ang numerong ito bilang galing sa panlabas na source.', opt=True)
R('How many countries grow these crops?', 'Berapa banyak negara yang menanam tanaman ini?', 'Berapa banyak negara yang menanam tanaman ini?', '¿En cuántos países se cultivan estos productos?', 'Ilang bansa ang nagtatanim ng mga pananim na ito?')
R('In {n} FAO recorded harvested area for {L}.', 'Pada {1}, FAO merekodkan keluasan dituai bagi {2}.', 'Pada {1}, FAO mencatat luas panen untuk {2}.',
  'En {1}, la FAO registró superficie cosechada de {2}.', 'Noong {1}, nagtala ang FAO ng lawak na inanihan para sa {2}.')
R('What does area harvested mean?', 'Apakah maksud keluasan dituai?', 'Apa arti luas panen?', '¿Qué significa superficie cosechada?', 'Ano ang ibig sabihin ng lawak na inanihan?')
R('It is the land a crop was actually gathered from in that year. Immature plantings that have not started bearing are left out, so the planted area of a tree crop is usually larger.',
  'Ia ialah tanah yang benar-benar dituai hasilnya dalam tahun itu. Tanaman muda yang belum mula berbuah tidak dikira, jadi keluasan tanaman pokok yang ditanam biasanya lebih besar.',
  'Ini adalah lahan yang benar-benar dipanen dalam tahun tersebut. Tanaman muda yang belum mulai berbuah tidak dihitung, sehingga luas tanam tanaman tahunan biasanya lebih besar.',
  'Es la tierra de la que realmente se recogió un cultivo en ese año. Las plantaciones jóvenes que aún no producen quedan fuera, por lo que la superficie plantada de un cultivo arbóreo suele ser mayor.',
  'Ito ang lupang talagang pinag-anihan ng pananim sa taong iyon. Hindi kasama ang mga batang taniman na hindi pa namumunga, kaya karaniwang mas malaki ang lawak na tinamnan ng isang punong pananim.')
R('Where do these figures come from?', 'Dari manakah angka ini datang?', 'Dari mana angka-angka ini berasal?', '¿De dónde proceden estas cifras?', 'Saan galing ang mga numerong ito?')
R('From FAOSTAT, the statistics database of the Food and Agriculture Organization of the United Nations, under a CC BY 4.0 licence. {x} compiles the tables and refreshes them when FAO publishes a new year.',
  'Daripada FAOSTAT, pangkalan data statistik Food and Agriculture Organization of the United Nations (FAO), di bawah lesen CC BY 4.0. {1} menyusun jadual ini dan mengemas kininya apabila FAO menerbitkan data tahun baharu.',
  'Dari FAOSTAT, basis data statistik Food and Agriculture Organization of the United Nations (FAO), dengan lisensi CC BY 4.0. {1} menyusun tabelnya dan memperbaruinya saat FAO menerbitkan data tahun baru.',
  'De FAOSTAT, la base de datos estadísticos de la Organización de las Naciones Unidas para la Alimentación y la Agricultura (FAO), con licencia CC BY 4.0. {1} compila las tablas y las actualiza cuando la FAO publica un año nuevo.',
  'Mula sa FAOSTAT, ang statistics database ng Food and Agriculture Organization of the United Nations (FAO), sa ilalim ng lisensyang CC BY 4.0. Tinitipon ng {1} ang mga talahanayan at ina-update ang mga ito kapag naglabas ang FAO ng bagong taon.')
R('Harvested area of tropical plantation crops by country, 1961 to {n}', 'Keluasan dituai tanaman ladang tropika mengikut negara, 1961 hingga {1}',
  'Luas panen tanaman perkebunan tropis menurut negara, 1961 sampai {1}', 'Superficie cosechada de cultivos de plantación tropicales por país, de 1961 a {1}',
  'Lawak na inanihan ng mga tropikal na pananim sa plantasyon ayon sa bansa, 1961 hanggang {1}')
R('Harvested area in hectares of oil palm, coconut, natural rubber, cocoa and banana for all {n} producing countries, compiled from FAOSTAT.',
  'Keluasan dituai dalam hektar bagi kelapa sawit, kelapa, getah asli, koko dan pisang untuk kesemua {1} negara pengeluar, disusun daripada FAOSTAT.',
  'Luas panen dalam hektare untuk kelapa sawit, kelapa, karet alam, kakao, dan pisang di seluruh {1} negara produsen, dihimpun dari FAOSTAT.',
  'Superficie cosechada en hectáreas de palma de aceite, cocotero, caucho natural, cacao y banano en los {1} países productores, recopilada de FAOSTAT.',
  'Lawak na inanihan sa ektarya ng oil palm, niyog, natural rubber, kakaw at saging para sa lahat ng {1} bansang nagpoprodyus, tinipon mula sa FAOSTAT.')

# ---------------------------------------------------------------- fertiliser and commodity prices
R('<p class="pd-lead">Urea averaged US${n} a tonne in {m}, {p} on a year earlier, and palm oil averaged US${n} a tonne ({p}). These are the World Bank\'s monthly world benchmark prices for the inputs and crops that matter most to tropical plantations.</p>',
  '<p class="pd-lead">Purata harga urea ialah US${1} setan pada {2}, {3} berbanding setahun sebelumnya, dan purata harga minyak sawit ialah US${4} setan ({5}). Ini ialah harga penanda aras dunia bulanan Bank Dunia bagi input dan hasil tanaman yang paling penting untuk ladang tropika.</p>',
  '<p class="pd-lead">Harga rata-rata urea US${1} per ton pada {2}, {3} dibanding setahun sebelumnya, dan minyak sawit rata-rata US${4} per ton ({5}). Ini adalah harga acuan dunia bulanan dari Bank Dunia untuk input dan hasil panen yang paling penting bagi perkebunan tropis.</p>',
  '<p class="pd-lead">La urea promedió US${1} por tonelada en {2}, {3} respecto al año anterior, y el aceite de palma promedió US${4} por tonelada ({5}). Son los precios de referencia mundiales mensuales del Banco Mundial para los insumos y cultivos más importantes de las plantaciones tropicales.</p>',
  '<p class="pd-lead">Nag-average ang urea ng US${1} bawat tonelada noong {2}, {3} kumpara noong nakaraang taon, at nag-average ang palm oil ng US${4} bawat tonelada ({5}). Ito ang buwanang pandaigdigang benchmark na presyo ng World Bank para sa mga input at ani na pinakamahalaga sa mga tropikal na plantasyon.</p>')
R('<p class="pd-meta">Figures: World Bank Commodity Price Data. Latest month: {m}. Updated {d}.</p>',
  '<p class="pd-meta">Angka: World Bank Commodity Price Data. Bulan terkini: {1}. Dikemas kini {2}.</p>', '<p class="pd-meta">Angka: World Bank Commodity Price Data. Bulan terbaru: {1}. Diperbarui {2}.</p>',
  '<p class="pd-meta">Cifras: World Bank Commodity Price Data. Último mes: {1}. Actualizado el {2}.</p>', '<p class="pd-meta">Datos: World Bank Commodity Price Data. Pinakabagong buwan: {1}. Na-update noong {2}.</p>')
R('">[[Fert]] prices</a>', '">Harga baja</a>', '">Harga pupuk</a>', '">Precios de fertilizantes</a>', '">Presyo ng pataba</a>')
R('">Crop prices</a>', '">Harga hasil tanaman</a>', '">Harga hasil panen</a>', '">Precios de cultivos</a>', '">Presyo ng ani</a>')
R('">Last 12 months</a>', '">12 bulan terakhir</a>', '">12 bulan terakhir</a>', '">Últimos 12 meses</a>', '">Huling 12 buwan</a>')
R('<span>US$ per tonne, {p} on year</span>', '<span>US$ setan, {1} berbanding setahun</span>', '<span>US$ per ton, {1} dalam setahun</span>',
  '<span>US$ por tonelada, {1} interanual</span>', '<span>US$ bawat tonelada, {1} sa loob ng isang taon</span>')
R('<span>US$ per kg, {p} on year</span>', '<span>US$ sekilogram, {1} berbanding setahun</span>', '<span>US$ per kg, {1} dalam setahun</span>',
  '<span>US$ por kg, {1} interanual</span>', '<span>US$ bawat kg, {1} sa loob ng isang taon</span>')
R('">[[Fert]] prices over ten years</h2>', '">Harga baja dalam sepuluh tahun</h2>', '">Harga pupuk selama sepuluh tahun</h2>', '">Precios de fertilizantes en diez años</h2>', '">Presyo ng pataba sa loob ng sampung taon</h2>')
R('<p>Urea, DAP and potash in US dollars a tonne. The top of the chart is US${n}.</p>', '<p>Urea, DAP dan potas dalam dolar AS setan. Bahagian atas carta ialah US${1}.</p>',
  '<p>Urea, DAP, dan kalium dalam dolar AS per ton. Batas atas grafik adalah US${1}.</p>', '<p>Urea, DAP y potasa en dólares estadounidenses por tonelada. La parte superior del gráfico es US${1}.</p>',
  '<p>Urea, DAP at potash sa US dollar bawat tonelada. Ang itaas ng chart ay US${1}.</p>')
R('<p>Over these ten years urea peaked at US${n} a tonne in {m}. A legume cover crop supplies part of a young planting\'s nitrogen from the air, which is why growers watch this line. The <a href="{x}">Nitrogen Fixation Calculator</a> lets you enter the current urea price and see what that nitrogen is worth.</p>',
  '<p>Dalam tempoh sepuluh tahun ini, harga urea memuncak pada US${1} setan pada {2}. Kekacang penutup bumi membekalkan sebahagian nitrogen tanaman muda daripada udara, sebab itulah penanam memerhatikan garis ini. <a href="{3}">[[ncalc]]</a> membolehkan anda memasukkan harga urea semasa dan melihat nilai nitrogen tersebut.</p>',
  '<p>Selama sepuluh tahun ini, harga urea mencapai puncak US${1} per ton pada {2}. Kacangan penutup tanah memasok sebagian nitrogen bagi tanaman muda dari udara, itulah sebabnya pekebun memperhatikan garis ini. <a href="{3}">[[ncalc]]</a> memungkinkan Anda memasukkan harga urea saat ini dan melihat nilai nitrogen tersebut.</p>',
  '<p>En estos diez años la urea alcanzó un máximo de US${1} por tonelada en {2}. Una leguminosa de cobertura aporta desde el aire parte del nitrógeno de una plantación joven, y por eso los productores siguen esta línea. La <a href="{3}">[[ncalc]]</a> le permite introducir el precio actual de la urea y ver cuánto vale ese nitrógeno.</p>',
  '<p>Sa loob ng sampung taong ito, umabot ang urea sa pinakamataas na US${1} bawat tonelada noong {2}. Nagbibigay ang legume cover crop ng bahagi ng nitrogen ng batang taniman mula sa hangin, kaya binabantayan ng mga nagtatanim ang linyang ito. Sa <a href="{3}">[[ncalc]]</a>, maaari mong ilagay ang kasalukuyang presyo ng urea at makita kung magkano ang halaga ng nitrogen na iyon.</p>')
R('<h2 id="crops">Palm oil and coconut oil prices over ten years</h2>', '<h2 id="crops">Harga minyak sawit dan minyak kelapa dalam sepuluh tahun</h2>',
  '<h2 id="crops">Harga minyak sawit dan minyak kelapa selama sepuluh tahun</h2>', '<h2 id="crops">Precios del aceite de palma y del aceite de coco en diez años</h2>',
  '<h2 id="crops">Presyo ng palm oil at langis ng niyog sa loob ng sampung taon</h2>')
R('<p>US dollars a tonne. The top of the chart is US${n}.</p>', '<p>Dolar AS setan. Bahagian atas carta ialah US${1}.</p>', '<p>Dolar AS per ton. Batas atas grafik adalah US${1}.</p>',
  '<p>Dólares estadounidenses por tonelada. La parte superior del gráfico es US${1}.</p>', '<p>US dollar bawat tonelada. Ang itaas ng chart ay US${1}.</p>')
R('<h2 id="table">Monthly prices, last 12 months</h2>', '<h2 id="table">Harga bulanan, 12 bulan terakhir</h2>', '<h2 id="table">Harga bulanan, 12 bulan terakhir</h2>',
  '<h2 id="table">Precios mensuales, últimos 12 meses</h2>', '<h2 id="table">Buwanang presyo, huling 12 buwan</h2>')
R('<p>US dollars a tonne, except rubber in US dollars a kilogram. Nominal prices.</p>', '<p>Dolar AS setan, kecuali getah dalam dolar AS sekilogram. Harga nominal.</p>',
  '<p>Dolar AS per ton, kecuali karet dalam dolar AS per kilogram. Harga nominal.</p>', '<p>Dólares estadounidenses por tonelada, salvo el caucho, en dólares por kilogramo. Precios nominales.</p>',
  '<p>US dollar bawat tonelada, maliban sa goma na US dollar bawat kilo. Nominal na presyo.</p>')
R('Swipe the table sideways to see every column.', 'Leret jadual ke tepi untuk melihat semua lajur.', 'Geser tabel ke samping untuk melihat semua kolom.',
  'Deslice la tabla hacia los lados para ver todas las columnas.', 'I-swipe pakanan o pakaliwa ang talahanayan para makita ang bawat column.')
R('<th>Month</th>', '<th>Bulan</th>', '<th>Bulan</th>', '<th>Mes</th>', '<th>Buwan</th>')
R('<strong>What these prices are.</strong> They are world reference prices at export points, such as urea free on board in the Middle East and palm oil from Malaysia. They are not farm-gate prices and they are not {x} prices. Our products are quoted on request.',
  '<strong>Apakah harga ini.</strong> Ia ialah harga rujukan dunia di titik eksport, seperti urea free on board (FOB) di Timur Tengah dan minyak sawit dari Malaysia. Ia bukan harga di ladang dan bukan harga {1}. Sebut harga produk kami diberikan atas permintaan.',
  '<strong>Apa arti harga ini.</strong> Ini adalah harga acuan dunia di titik ekspor, seperti urea free on board (FOB) di Timur Tengah dan minyak sawit dari Malaysia. Ini bukan harga di tingkat petani dan bukan harga {1}. Penawaran harga produk kami diberikan atas permintaan.',
  '<strong>Qué son estos precios.</strong> Son precios de referencia mundiales en puntos de exportación, como la urea libre a bordo (FOB) en Oriente Medio y el aceite de palma de Malasia. No son precios en finca ni precios de {1}. Nuestros productos se cotizan a solicitud.',
  '<strong>Ano ang mga presyong ito.</strong> Ito ang pandaigdigang reference price sa mga export point, tulad ng urea na free on board (FOB) sa Middle East at palm oil mula sa Malaysia. Hindi ito farm-gate price at hindi ito presyo ng {1}. Kinokotahan ang aming mga produkto kapag hiniling.')
R('What is the current world price of urea?', 'Berapakah harga dunia urea semasa?', 'Berapa harga dunia urea saat ini?', '¿Cuál es el precio mundial actual de la urea?', 'Magkano ang kasalukuyang pandaigdigang presyo ng urea?')
R('Urea averaged US${n} a tonne in {m}, {p} on a year earlier, according to World Bank Commodity Price Data.',
  'Purata harga urea ialah US${1} setan pada {2}, {3} berbanding setahun sebelumnya, menurut World Bank Commodity Price Data.',
  'Harga rata-rata urea US${1} per ton pada {2}, {3} dibanding setahun sebelumnya, menurut World Bank Commodity Price Data.',
  'La urea promedió US${1} por tonelada en {2}, {3} respecto al año anterior, según World Bank Commodity Price Data.',
  'Nag-average ang urea ng US${1} bawat tonelada noong {2}, {3} kumpara noong nakaraang taon, ayon sa World Bank Commodity Price Data.')
R('What is the current world price of palm oil?', 'Berapakah harga dunia minyak sawit semasa?', 'Berapa harga dunia minyak sawit saat ini?', '¿Cuál es el precio mundial actual del aceite de palma?', 'Magkano ang kasalukuyang pandaigdigang presyo ng palm oil?')
R('Palm oil averaged US${n} a tonne in {m}, {p} on a year earlier, according to World Bank Commodity Price Data.',
  'Purata harga minyak sawit ialah US${1} setan pada {2}, {3} berbanding setahun sebelumnya, menurut World Bank Commodity Price Data.',
  'Harga rata-rata minyak sawit US${1} per ton pada {2}, {3} dibanding setahun sebelumnya, menurut World Bank Commodity Price Data.',
  'El aceite de palma promedió US${1} por tonelada en {2}, {3} respecto al año anterior, según World Bank Commodity Price Data.',
  'Nag-average ang palm oil ng US${1} bawat tonelada noong {2}, {3} kumpara noong nakaraang taon, ayon sa World Bank Commodity Price Data.')
R('How often are these prices updated?', 'Berapa kerapkah harga ini dikemas kini?', 'Seberapa sering harga ini diperbarui?', '¿Con qué frecuencia se actualizan estos precios?', 'Gaano kadalas ina-update ang mga presyong ito?')
R('The World Bank publishes the series early each month. This page is refreshed after each release.', 'Bank Dunia menerbitkan siri ini pada awal setiap bulan. Halaman ini dikemas kini selepas setiap terbitan.',
  'Bank Dunia menerbitkan seri ini setiap awal bulan. Halaman ini diperbarui setelah setiap rilis.', 'El Banco Mundial publica la serie a principios de cada mes. Esta página se actualiza después de cada publicación.',
  'Inilalabas ng World Bank ang serye sa simula ng bawat buwan. Ina-update ang pahinang ito pagkatapos ng bawat paglabas.')
R('Monthly [[fert]] and plantation commodity prices', 'Harga bulanan baja dan komoditi ladang', 'Harga bulanan pupuk dan komoditas perkebunan',
  'Precios mensuales de fertilizantes y materias primas de plantación', 'Buwanang presyo ng pataba at commodity ng plantasyon')
R('Monthly world benchmark prices for urea, DAP, TSP, potash, palm oil, coconut oil and natural rubber since 1990, compiled from World Bank Commodity Price Data.',
  'Harga penanda aras dunia bulanan bagi urea, DAP, TSP, potas, minyak sawit, minyak kelapa dan getah asli sejak 1990, disusun daripada World Bank Commodity Price Data.',
  'Harga acuan dunia bulanan untuk urea, DAP, TSP, kalium, minyak sawit, minyak kelapa, dan karet alam sejak 1990, dihimpun dari World Bank Commodity Price Data.',
  'Precios de referencia mundiales mensuales de urea, DAP, TSP, potasa, aceite de palma, aceite de coco y caucho natural desde 1990, recopilados de World Bank Commodity Price Data.',
  'Buwanang pandaigdigang benchmark na presyo ng urea, DAP, TSP, potash, palm oil, langis ng niyog at natural rubber mula 1990, tinipon mula sa World Bank Commodity Price Data.')

# ---------------------------------------------------------------- tropical rainfall by region
R('<p class="pd-lead">Average monthly rainfall for {n} places in {n} tropical countries and territories, from NASA\'s POWER climate record ({P}). Type a country or a town to see its twelve months. The wettest place on the list is {x}, {x}, at {n} mm a year. The driest is {x}, {x}, at {n} mm.</p>',
  '<p class="pd-lead">Purata hujan bulanan bagi {1} lokasi di {2} negara dan wilayah tropika, daripada rekod iklim POWER NASA ({3}). Taip nama negara atau bandar untuk melihat dua belas bulannya. Lokasi paling basah dalam senarai ialah {4}, {5}, dengan {6} mm setahun. Yang paling kering ialah {7}, {8}, dengan {9} mm.</p>',
  '<p class="pd-lead">Rata-rata curah hujan bulanan untuk {1} lokasi di {2} negara dan wilayah tropis, dari catatan iklim POWER milik NASA ({3}). Ketik nama negara atau kota untuk melihat dua belas bulannya. Lokasi terbasah dalam daftar ini adalah {4}, {5}, dengan {6} mm per tahun. Yang terkering adalah {7}, {8}, dengan {9} mm.</p>',
  '<p class="pd-lead">Lluvia mensual promedio de {1} lugares en {2} países y territorios tropicales, según el registro climático POWER de la NASA ({3}). Escriba un país o una ciudad para ver sus doce meses. El lugar más lluvioso de la lista es {4}, {5}, con {6} mm al año. El más seco es {7}, {8}, con {9} mm.</p>',
  '<p class="pd-lead">Karaniwang buwanang ulan sa {1} lugar sa {2} tropikal na bansa at teritoryo, mula sa POWER climate record ng NASA ({3}). Mag-type ng bansa o bayan para makita ang labindalawang buwan nito. Ang pinakamaulang lugar sa listahan ay {4}, {5}, na may {6} mm bawat taon. Ang pinakatuyo ay {7}, {8}, na may {9} mm.</p>')
R('<p class="pd-meta">Figures: NASA POWER climatology. Places: GeoNames. Updated {d}.</p>', '<p class="pd-meta">Angka: klimatologi NASA POWER. Lokasi: GeoNames. Dikemas kini {1}.</p>',
  '<p class="pd-meta">Angka: klimatologi NASA POWER. Lokasi: GeoNames. Diperbarui {1}.</p>', '<p class="pd-meta">Cifras: climatología NASA POWER. Lugares: GeoNames. Actualizado el {1}.</p>',
  '<p class="pd-meta">Datos: NASA POWER climatology. Mga lugar: GeoNames. Na-update noong {1}.</p>')
R('<h2 id="explore">Find a country or a town</h2>', '<h2 id="explore">Cari negara atau bandar</h2>', '<h2 id="explore">Cari negara atau kota</h2>', '<h2 id="explore">Busque un país o una ciudad</h2>', '<h2 id="explore">Maghanap ng bansa o bayan</h2>')
R('id="pd-q-l">Country, region or town</label>', 'id="pd-q-l">Negara, wilayah atau bandar</label>', 'id="pd-q-l">Negara, wilayah, atau kota</label>',
  'id="pd-q-l">País, región o ciudad</label>', 'id="pd-q-l">Bansa, rehiyon o bayan</label>')
R('aria-live="polite">{n} places in {n} countries. Start typing a name.</p>', 'aria-live="polite">{1} lokasi di {2} negara. Mula menaip nama.</p>',
  'aria-live="polite">{1} lokasi di {2} negara. Mulai ketik nama.</p>', 'aria-live="polite">{1} lugares en {2} países. Empiece a escribir un nombre.</p>',
  'aria-live="polite">{1} lugar sa {2} bansa. Simulang i-type ang pangalan.</p>')
R('id="pd-out">{n} mm in an average year. Wettest month {F} ({n} mm), driest {F} ({n} mm). 1 month under 100 mm. Mean temperature {n} C.',
  'id="pd-out">{1} mm dalam setahun biasa. Bulan paling basah {2} ({3} mm), paling kering {4} ({5} mm). 1 bulan di bawah 100 mm. Suhu purata {6} C.',
  'id="pd-out">{1} mm dalam setahun rata-rata. Bulan terbasah {2} ({3} mm), terkering {4} ({5} mm). 1 bulan di bawah 100 mm. Suhu rata-rata {6} C.',
  'id="pd-out">{1} mm en un año promedio. Mes más lluvioso: {2} ({3} mm); más seco: {4} ({5} mm). 1 mes con menos de 100 mm. Temperatura media: {6} C.',
  'id="pd-out">{1} mm sa karaniwang taon. Pinakamaulang buwan: {2} ({3} mm), pinakatuyo: {4} ({5} mm). 1 buwan na mas mababa sa 100 mm. Karaniwang temperatura: {6} C.', opt=True)
R('id="pd-out">{n} mm in an average year. Wettest month {F} ({n} mm), driest {F} ({n} mm). {n} months under 100 mm. Mean temperature {n} C.',
  'id="pd-out">{1} mm dalam setahun biasa. Bulan paling basah {2} ({3} mm), paling kering {4} ({5} mm). {6} bulan di bawah 100 mm. Suhu purata {7} C.',
  'id="pd-out">{1} mm dalam setahun rata-rata. Bulan terbasah {2} ({3} mm), terkering {4} ({5} mm). {6} bulan di bawah 100 mm. Suhu rata-rata {7} C.',
  'id="pd-out">{1} mm en un año promedio. Mes más lluvioso: {2} ({3} mm); más seco: {4} ({5} mm). {6} meses con menos de 100 mm. Temperatura media: {7} C.',
  'id="pd-out">{1} mm sa karaniwang taon. Pinakamaulang buwan: {2} ({3} mm), pinakatuyo: {4} ({5} mm). {6} buwan na mas mababa sa 100 mm. Karaniwang temperatura: {7} C.', opt=True)
R(' Selected plantation region.</p>', ' Kawasan ladang terpilih.</p>', ' Wilayah perkebunan terpilih.</p>', ' Región de plantación seleccionada.</p>', ' Piling rehiyon ng plantasyon.</p>', opt=True)
R('id="pd-ct">Places in {x}</p>', 'id="pd-ct">Lokasi di {1}</p>', 'id="pd-ct">Lokasi di {1}</p>', 'id="pd-ct">Lugares en {1}</p>', 'id="pd-ct">Mga lugar sa {1}</p>')
R('id="pd-all" href="{x}">See the table for {x}</a>', 'id="pd-all" href="{1}">Lihat jadual bagi {2}</a>', 'id="pd-all" href="{1}">Lihat tabel untuk {2}</a>',
  'id="pd-all" href="{1}">Ver la tabla de {2}</a>', 'id="pd-all" href="{1}">Tingnan ang talahanayan para sa {2}</a>')
R('">Plantation regions</a>', '">Kawasan ladang</a>', '">Wilayah perkebunan</a>', '">Regiones de plantación</a>', '">Mga rehiyon ng plantasyon</a>')
R('<h2 id="countries">Rainfall by country</h2>', '<h2 id="countries">Hujan mengikut negara</h2>', '<h2 id="countries">Curah hujan menurut negara</h2>', '<h2 id="countries">Lluvia por país</h2>', '<h2 id="countries">Ulan ayon sa bansa</h2>')
R('<p>Open a country to see its places. Millimetres of rain in an average year, the wettest and driest months, and how many months get less than 100 mm. Tap a column heading to sort.</p>',
  '<p>Buka sesebuah negara untuk melihat lokasinya. Milimeter hujan dalam setahun biasa, bulan paling basah dan paling kering, dan berapa bulan yang menerima kurang daripada 100 mm. Ketik tajuk lajur untuk menyusun.</p>',
  '<p>Buka sebuah negara untuk melihat lokasinya. Milimeter hujan dalam setahun rata-rata, bulan terbasah dan terkering, serta berapa bulan yang mendapat kurang dari 100 mm. Ketuk judul kolom untuk mengurutkan.</p>',
  '<p>Abra un país para ver sus lugares. Milímetros de lluvia en un año promedio, los meses más lluvioso y más seco, y cuántos meses reciben menos de 100 mm. Toque el encabezado de una columna para ordenar.</p>',
  '<p>Buksan ang isang bansa para makita ang mga lugar nito. Milimetro ng ulan sa karaniwang taon, ang pinakamaulan at pinakatuyong buwan, at kung ilang buwan ang may mas mababa sa 100 mm. I-tap ang heading ng column para i-sort.</p>')
R('<thead><tr><th>Place</th><th>Year, mm</th><th>Wettest</th><th>Driest</th><th>Under 100 mm</th><th>Temp, C</th></tr></thead>',
  '<thead><tr><th>Lokasi</th><th>Setahun, mm</th><th>Paling basah</th><th>Paling kering</th><th>Bawah 100 mm</th><th>Suhu, C</th></tr></thead>',
  '<thead><tr><th>Lokasi</th><th>Setahun, mm</th><th>Terbasah</th><th>Terkering</th><th>Di bawah 100 mm</th><th>Suhu, C</th></tr></thead>',
  '<thead><tr><th>Lugar</th><th>Año, mm</th><th>Más lluvioso</th><th>Más seco</th><th>Menos de 100 mm</th><th>Temp., C</th></tr></thead>',
  '<thead><tr><th>Lugar</th><th>Taon, mm</th><th>Pinakamaulan</th><th>Pinakatuyo</th><th>Mababa sa 100 mm</th><th>Temp, C</th></tr></thead>')
R('">{g}: {n} countries and territories</h3>', '">{1}: {2} negara dan wilayah</h3>', '">{1}: {2} negara dan wilayah</h3>', '">{1}: {2} países y territorios</h3>', '">{1}: {2} bansa at teritoryo</h3>')
R('<span>1 place, {n} mm a year</span>', '<span>1 lokasi, {1} mm setahun</span>', '<span>1 lokasi, {1} mm per tahun</span>', '<span>1 lugar, {1} mm al año</span>', '<span>1 lugar, {1} mm bawat taon</span>')
R('<span>{n} places, {n} mm a year</span>', '<span>{1} lokasi, {2} mm setahun</span>', '<span>{1} lokasi, {2} mm per tahun</span>', '<span>{1} lugares, {2} mm al año</span>', '<span>{1} lugar, {2} mm bawat taon</span>', opt=True)
R('<span>{n} places, {n} to {n} mm a year</span>', '<span>{1} lokasi, {2} hingga {3} mm setahun</span>', '<span>{1} lokasi, {2} sampai {3} mm per tahun</span>',
  '<span>{1} lugares, de {2} a {3} mm al año</span>', '<span>{1} lugar, {2} hanggang {3} mm bawat taon</span>')
R('<h2 id="plantation">Selected plantation regions</h2>', '<h2 id="plantation">Kawasan ladang terpilih</h2>', '<h2 id="plantation">Wilayah perkebunan terpilih</h2>',
  '<h2 id="plantation">Regiones de plantación seleccionadas</h2>', '<h2 id="plantation">Mga piling rehiyon ng plantasyon</h2>')
R('<p>{n} districts known for oil palm, coconut, rubber, cocoa or banana, picked by hand. Millimetres. "Under 100 mm" counts the months in an average year with less than 100 mm of rain.</p>',
  '<p>{1} daerah yang terkenal dengan kelapa sawit, kelapa, getah, koko atau pisang, dipilih secara manual. Milimeter. "Bawah 100 mm" mengira bulan dalam setahun biasa yang menerima kurang daripada 100 mm hujan.</p>',
  '<p>{1} kabupaten yang dikenal dengan kelapa sawit, kelapa, karet, kakao, atau pisang, dipilih secara manual. Milimeter. "Di bawah 100 mm" menghitung bulan dalam setahun rata-rata dengan curah hujan kurang dari 100 mm.</p>',
  '<p>{1} distritos conocidos por la palma de aceite, el cocotero, el caucho, el cacao o el banano, elegidos a mano. Milímetros. "Menos de 100 mm" cuenta los meses de un año promedio con menos de 100 mm de lluvia.</p>',
  '<p>{1} distrito na kilala sa oil palm, niyog, goma, kakaw o saging, pinili nang mano-mano. Milimetro. Ang "Mababa sa 100 mm" ay bilang ng mga buwan sa karaniwang taon na may mas mababa sa 100 mm na ulan.</p>')
R('<strong>How to read this.</strong> The values come from a climate model grid of about 50 km, read at the named town. They describe the average for the district, not a rain gauge on your estate, and hills or coasts nearby can differ a good deal. A country that lies partly outside the tropics is listed for its tropical part only. Any legume cover needs enough moisture and time to establish, so check local records before fixing a sowing date. The <a href="{x}">climate suitability tool</a> gives a species ranking for your site.',
  '<strong>Cara membaca data ini.</strong> Nilai ini datang daripada grid model iklim kira-kira 50 km, dibaca di bandar yang dinamakan. Ia menggambarkan purata bagi daerah tersebut, bukan tolok hujan di ladang anda, dan bukit atau pantai berhampiran boleh berbeza dengan ketara. Negara yang sebahagiannya terletak di luar kawasan tropika hanya disenaraikan bagi bahagian tropikanya. Setiap litupan kekacang memerlukan kelembapan dan masa yang mencukupi untuk tumbuh, jadi semak rekod tempatan sebelum menetapkan tarikh semaian. <a href="{1}">[[climate]]</a> memberikan kedudukan spesies untuk tapak anda.',
  '<strong>Cara membaca data ini.</strong> Nilainya berasal dari grid model iklim sekitar 50 km, dibaca di kota yang disebutkan. Nilai ini menggambarkan rata-rata untuk wilayah tersebut, bukan alat penakar hujan di kebun Anda, dan perbukitan atau pantai di dekatnya bisa sangat berbeda. Negara yang sebagian wilayahnya berada di luar daerah tropis hanya dicantumkan untuk bagian tropisnya. Setiap penutup kacangan membutuhkan kelembapan dan waktu yang cukup untuk tumbuh, jadi periksa catatan setempat sebelum menetapkan tanggal tanam. <a href="{1}">[[climate]]</a> memberikan peringkat spesies untuk lokasi Anda.',
  '<strong>Cómo leer estos datos.</strong> Los valores proceden de una cuadrícula de un modelo climático de unos 50 km, leída en la ciudad indicada. Describen el promedio del distrito, no un pluviómetro en su finca, y las colinas o costas cercanas pueden variar bastante. Un país situado en parte fuera del trópico figura solo por su parte tropical. Toda cobertura de leguminosas necesita humedad y tiempo suficientes para establecerse, así que consulte los registros locales antes de fijar la fecha de siembra. Con la herramienta <a href="{1}">[[climate]]</a> obtendrá una clasificación de especies para su sitio.',
  '<strong>Paano basahin ito.</strong> Galing ang mga value sa grid ng climate model na mga 50 km, binasa sa nakapangalang bayan. Inilalarawan nito ang average ng distrito, hindi isang rain gauge sa iyong taniman, at maaaring malaki ang kaibahan ng kalapit na burol o baybayin. Ang bansang bahagyang nasa labas ng tropiko ay nakalista lamang para sa tropikal na bahagi nito. Kailangan ng anumang legume cover ng sapat na halumigmig at panahon para tumubo, kaya tingnan muna ang lokal na rekord bago magtakda ng petsa ng pagtatanim. Nagbibigay ang <a href="{1}">[[climate]]</a> ng ranggo ng mga species para sa iyong site.')
R('Climatology period: {P}.', 'Tempoh klimatologi: {1}.', 'Periode klimatologi: {1}.', 'Período climatológico: {1}.', 'Panahon ng climatology: {1}.')
R('Place names and coordinates: ', 'Nama tempat dan koordinat: ', 'Nama tempat dan koordinat: ', 'Nombres de lugares y coordenadas: ', 'Mga pangalan ng lugar at coordinate: ')
R(', licence CC BY 4.0.', ', lesen CC BY 4.0.', ', lisensi CC BY 4.0.', ', licencia CC BY 4.0.', ', lisensya CC BY 4.0.')
R('Which place on this list is the wettest?', 'Lokasi manakah dalam senarai ini yang paling basah?', 'Lokasi mana dalam daftar ini yang paling basah?', '¿Qué lugar de esta lista es el más lluvioso?', 'Aling lugar sa listahang ito ang pinakamaulan?')
R('Which place on this list is the driest?', 'Lokasi manakah dalam senarai ini yang paling kering?', 'Lokasi mana dalam daftar ini yang paling kering?', '¿Qué lugar de esta lista es el más seco?', 'Aling lugar sa listahang ito ang pinakatuyo?')
R('{x} in {x}, with about {n} mm of rain in an average year (NASA POWER, {P}).', '{1} di {2}, dengan kira-kira {3} mm hujan dalam setahun biasa (NASA POWER, {4}).',
  '{1} di {2}, dengan sekitar {3} mm hujan dalam setahun rata-rata (NASA POWER, {4}).', '{1}, en {2}, con unos {3} mm de lluvia en un año promedio (NASA POWER, {4}).',
  '{1} sa {2}, na may humigit-kumulang {3} mm na ulan sa karaniwang taon (NASA POWER, {4}).')
R('Which countries are covered?', 'Negara manakah yang diliputi?', 'Negara mana saja yang dicakup?', '¿Qué países se incluyen?', 'Aling mga bansa ang sakop?')
R('{n} countries and territories that have a national or regional capital between the Tropic of Cancer and the Tropic of Capricorn: {n} in Asia, {n} in Africa, {n} in the Americas, {n} in Pacific and Australia.',
  '{1} negara dan wilayah yang mempunyai ibu negara atau ibu wilayah di antara Garisan Sartan dan Garisan Jadi: {2} di Asia, {3} di Afrika, {4} di Amerika, {5} di Pasifik dan Australia.',
  '{1} negara dan wilayah yang memiliki ibu kota negara atau ibu kota wilayah di antara Garis Balik Utara dan Garis Balik Selatan: {2} di Asia, {3} di Afrika, {4} di Amerika, {5} di Pasifik dan Australia.',
  '{1} países y territorios con una capital nacional o regional entre el trópico de Cáncer y el trópico de Capricornio: {2} en Asia, {3} en África, {4} en América y {5} en el Pacífico y Australia.',
  '{1} bansa at teritoryo na may pambansa o panrehiyong kabisera sa pagitan ng Tropic of Cancer at Tropic of Capricorn: {2} sa Asya, {3} sa Aprika, {4} sa Amerika, {5} sa Pasipiko at Australia.')
R('How were the places chosen?', 'Bagaimanakah lokasi ini dipilih?', 'Bagaimana lokasi-lokasi ini dipilih?', '¿Cómo se eligieron los lugares?', 'Paano pinili ang mga lugar?')
R('They are national capitals and the seats of first-level regions inside the tropics, taken from the GeoNames gazetteer, up to 12 for each country, plus {n} plantation districts selected by hand.',
  'Ia ialah ibu negara dan pusat pentadbiran wilayah peringkat pertama di dalam kawasan tropika, diambil daripada gazetir GeoNames, sehingga 12 bagi setiap negara, serta {1} daerah ladang yang dipilih secara manual.',
  'Lokasi ini adalah ibu kota negara dan pusat pemerintahan wilayah tingkat pertama di daerah tropis, diambil dari gazetir GeoNames, hingga 12 per negara, ditambah {1} daerah perkebunan yang dipilih secara manual.',
  'Son capitales nacionales y sedes de las regiones de primer nivel dentro del trópico, tomadas del nomenclátor GeoNames, hasta 12 por país, más {1} distritos de plantación elegidos a mano.',
  'Ito ang mga pambansang kabisera at mga kabisera ng unang antas na rehiyon sa loob ng tropiko, kinuha mula sa GeoNames gazetteer, hanggang 12 bawat bansa, dagdag ang {1} distrito ng plantasyon na pinili nang mano-mano.')
R('How accurate is the rainfall data?', 'Sejauh manakah ketepatan data hujan ini?', 'Seberapa akurat data curah hujan ini?', '¿Qué tan precisos son los datos de lluvia?', 'Gaano katumpak ang datos ng ulan?')
R('It is a modelled average on a grid of about 50 km, not a station record. It is reliable for comparing regions and seasons, and less so for a single estate.',
  'Ia ialah purata model pada grid kira-kira 50 km, bukan rekod stesen. Ia boleh dipercayai untuk membandingkan wilayah dan musim, tetapi kurang tepat bagi satu ladang.',
  'Ini adalah rata-rata hasil model pada grid sekitar 50 km, bukan catatan stasiun. Data ini andal untuk membandingkan wilayah dan musim, tetapi kurang tepat untuk satu kebun.',
  'Es un promedio modelado en una cuadrícula de unos 50 km, no un registro de estación. Es fiable para comparar regiones y estaciones, y menos para una sola finca.',
  'Isa itong modeled na average sa grid na mga 50 km, hindi rekord ng istasyon. Maaasahan ito sa paghahambing ng mga rehiyon at panahon, at hindi gaano para sa iisang taniman.')
R('Can you add my town?', 'Bolehkah anda menambah bandar saya?', 'Bisakah Anda menambahkan kota saya?', '¿Pueden añadir mi ciudad?', 'Puwede ba ninyong idagdag ang aking bayan?')
R('Yes. Send us the name of the town through the contact page and it will be added at the next refresh.',
  'Boleh. Hantar nama bandar itu kepada kami melalui halaman hubungi dan ia akan ditambah pada kemas kini seterusnya.',
  'Bisa. Kirimkan nama kota tersebut melalui halaman kontak dan kota itu akan ditambahkan pada pembaruan berikutnya.',
  'Sí. Envíenos el nombre de la ciudad desde la página de contacto y se añadirá en la próxima actualización.',
  'Oo. Ipadala sa amin ang pangalan ng bayan sa pamamagitan ng contact page at idadagdag ito sa susunod na update.')
R('Average monthly and annual rainfall and mean temperature for {n} places in {n} tropical countries and territories, compiled from the NASA POWER climatology. Places are national and regional capitals from GeoNames plus selected plantation districts.',
  'Purata hujan bulanan dan tahunan serta suhu purata bagi {1} lokasi di {2} negara dan wilayah tropika, disusun daripada klimatologi NASA POWER. Lokasi terdiri daripada ibu negara dan ibu wilayah daripada GeoNames serta daerah ladang terpilih.',
  'Rata-rata curah hujan bulanan dan tahunan serta suhu rata-rata untuk {1} lokasi di {2} negara dan wilayah tropis, dihimpun dari klimatologi NASA POWER. Lokasinya adalah ibu kota negara dan ibu kota wilayah dari GeoNames ditambah daerah perkebunan terpilih.',
  'Lluvia mensual y anual promedio y temperatura media de {1} lugares en {2} países y territorios tropicales, recopiladas de la climatología NASA POWER. Los lugares son capitales nacionales y regionales de GeoNames y distritos de plantación seleccionados.',
  'Karaniwang buwanan at taunang ulan at karaniwang temperatura para sa {1} lugar sa {2} tropikal na bansa at teritoryo, tinipon mula sa NASA POWER climatology. Ang mga lugar ay pambansa at panrehiyong kabisera mula sa GeoNames at mga piling distrito ng plantasyon.')
R('Average monthly rainfall for {n} places in {n} tropical countries and territories', 'Purata hujan bulanan bagi {1} lokasi di {2} negara dan wilayah tropika',
  'Rata-rata curah hujan bulanan untuk {1} lokasi di {2} negara dan wilayah tropis', 'Lluvia mensual promedio de {1} lugares en {2} países y territorios tropicales',
  'Karaniwang buwanang ulan sa {1} lugar sa {2} tropikal na bansa at teritoryo')

# ---------------------------------------------------------------- cover crop research index
R('<p class="pd-lead">OpenAlex indexes {n} journal articles and reviews that name one of the five legume cover crops used in tropical plantations in their title or abstract. This page lists the newest ones on soils, cover cropping and plantation crops for each species, with a link to every paper.</p>',
  '<p class="pd-lead">OpenAlex mengindeks {1} artikel jurnal dan ulasan yang menamakan salah satu daripada lima kekacang penutup bumi yang digunakan di ladang tropika dalam tajuk atau abstraknya. Halaman ini menyenaraikan yang terbaharu tentang tanah, penanaman tanaman penutup bumi dan tanaman ladang bagi setiap spesies, dengan pautan ke setiap kertas kajian.</p>',
  '<p class="pd-lead">OpenAlex mengindeks {1} artikel jurnal dan ulasan yang menyebut salah satu dari lima kacangan penutup tanah yang digunakan di perkebunan tropis dalam judul atau abstraknya. Halaman ini mencantumkan yang terbaru tentang tanah, penanaman penutup tanah, dan tanaman perkebunan untuk setiap spesies, dengan tautan ke setiap makalah.</p>',
  '<p class="pd-lead">OpenAlex indexa {1} artículos de revistas y revisiones que mencionan en el título o el resumen una de las cinco leguminosas de cobertura usadas en plantaciones tropicales. Esta página enumera los más recientes sobre suelos, cultivos de cobertura y cultivos de plantación para cada especie, con un enlace a cada artículo.</p>',
  '<p class="pd-lead">Nag-i-index ang OpenAlex ng {1} artikulo sa journal at review na bumabanggit sa pamagat o abstract ng isa sa limang legume cover crop na ginagamit sa mga tropikal na plantasyon. Inililista ng pahinang ito ang pinakabago tungkol sa lupa, cover cropping at mga pananim sa plantasyon para sa bawat species, may link sa bawat papel.</p>')
R('<p class="pd-meta">Figures: OpenAlex. Updated {d}.</p>', '<p class="pd-meta">Angka: OpenAlex. Dikemas kini {1}.</p>', '<p class="pd-meta">Angka: OpenAlex. Diperbarui {1}.</p>',
  '<p class="pd-meta">Cifras: OpenAlex. Actualizado el {1}.</p>', '<p class="pd-meta">Datos: OpenAlex. Na-update noong {1}.</p>')
R('<span>indexed papers</span>', '<span>kertas kajian berindeks</span>', '<span>makalah terindeks</span>', '<span>artículos indexados</span>', '<span>naka-index na papel</span>')
R('</em>: {n} papers</h2>', '</em>: {1} kertas kajian</h2>', '</em>: {1} makalah</h2>', '</em>: {1} artículos</h2>', '</em>: {1} papel</h2>')
R('<p>The search also covers the names {A}, which the literature uses for the same plant.</p>', '<p>Carian ini juga merangkumi nama {1}, yang digunakan dalam literatur bagi tumbuhan yang sama.</p>',
  '<p>Pencarian ini juga mencakup nama {1}, yang digunakan dalam literatur untuk tanaman yang sama.</p>', '<p>La búsqueda también incluye los nombres {1}, que la bibliografía usa para la misma planta.</p>',
  '<p>Saklaw din ng paghahanap ang mga pangalang {1}, na ginagamit ng literatura para sa parehong halaman.</p>')
R('<p><em>Pueraria javanica</em> is the tropical plantation cover crop. It is not <em>Pueraria montana</em>, the invasive kudzu vine. <a href="{x}">See the difference</a>.</p>', None,
  '<p><em>Pueraria javanica</em> adalah tanaman penutup tanah di perkebunan tropis. Tanaman ini bukan <em>Pueraria montana</em>, tanaman merambat kudzu yang invasif. <a href="{1}">Lihat perbedaannya</a>.</p>',
  '<p><em>Pueraria javanica</em> es el cultivo de cobertura de las plantaciones tropicales. No es <em>Pueraria montana</em>, el kudzu invasor. <a href="{1}">Vea la diferencia</a>.</p>',
  '<p>Ang <em>Pueraria javanica</em> ang cover crop ng tropikal na plantasyon. Hindi ito ang <em>Pueraria montana</em>, ang invasive na kudzu vine. <a href="{1}">Tingnan ang pagkakaiba</a>.</p>', opt=True)
R(', cited 1 times', ', dipetik 1 kali', ', dikutip 1 kali', ', citado 1 vez', ', 1 beses na binanggit', opt=True)
R(', cited {n} times', ', dipetik {1} kali', ', dikutip {1} kali', ', citado {1} veces', ', {1} beses na binanggit')
R(', open access</span>', ', akses terbuka</span>', ', akses terbuka</span>', ', acceso abierto</span>', ', open access</span>', opt=True)
R('<strong>How to use this list.</strong> It is a reading list, not an endorsement. The counts cover every indexed article that names the species. The lists keep the articles whose titles concern soils, cover cropping or plantation crops, and leave out animal feed, pharmacology and materials research. A paper is picked by the words in its title, so some entries mention a species only in passing. The figures we quote elsewhere on this site are checked against the paper they come from before they are published.',
  '<strong>Cara menggunakan senarai ini.</strong> Ini ialah senarai bacaan, bukan pengesahan. Bilangannya merangkumi setiap artikel berindeks yang menamakan spesies tersebut. Senarai ini mengekalkan artikel yang tajuknya berkaitan tanah, penanaman tanaman penutup bumi atau tanaman ladang, dan mengecualikan kajian makanan haiwan, farmakologi dan bahan. Kertas kajian dipilih berdasarkan perkataan dalam tajuknya, jadi sesetengah entri hanya menyebut spesies itu secara sepintas lalu. Angka yang kami petik di bahagian lain laman ini disemak dengan kertas kajian asalnya sebelum diterbitkan.',
  '<strong>Cara menggunakan daftar ini.</strong> Ini adalah daftar bacaan, bukan dukungan. Jumlahnya mencakup setiap artikel terindeks yang menyebut spesies tersebut. Daftar ini memuat artikel yang judulnya menyangkut tanah, penanaman penutup tanah, atau tanaman perkebunan, dan tidak memuat riset pakan ternak, farmakologi, dan material. Makalah dipilih berdasarkan kata-kata dalam judulnya, sehingga sebagian entri hanya menyebut spesies itu secara sepintas. Angka yang kami kutip di bagian lain situs ini diperiksa terhadap makalah sumbernya sebelum diterbitkan.',
  '<strong>Cómo usar esta lista.</strong> Es una lista de lectura, no un respaldo. Los recuentos incluyen todos los artículos indexados que mencionan la especie. Las listas conservan los artículos cuyos títulos tratan de suelos, cultivos de cobertura o cultivos de plantación, y dejan fuera la investigación sobre alimentación animal, farmacología y materiales. Cada artículo se elige por las palabras de su título, así que algunas entradas solo mencionan la especie de pasada. Las cifras que citamos en otras partes de este sitio se comprueban con el artículo del que proceden antes de publicarlas.',
  '<strong>Paano gamitin ang listahang ito.</strong> Isa itong listahan ng babasahin, hindi pag-endorso. Sakop ng bilang ang bawat naka-index na artikulong bumabanggit sa species. Itinatabi ng mga listahan ang mga artikulong ang pamagat ay tungkol sa lupa, cover cropping o pananim sa plantasyon, at hindi isinasama ang pananaliksik sa pakain ng hayop, pharmacology at materyales. Pinipili ang papel batay sa mga salita sa pamagat nito, kaya may ilang entry na bahagya lang bumabanggit sa species. Sinusuri ang mga numerong sinisipi namin sa ibang bahagi ng site na ito laban sa papel na pinagmulan nito bago ilathala.')
R(', an open index of scholarly works.', ', indeks terbuka karya ilmiah.', ', indeks terbuka karya ilmiah.', ', un índice abierto de obras académicas.', ', isang bukás na index ng mga akdang akademiko.')
R('The full file lists up to {n} of the newest selected papers for each species.', 'Fail penuh menyenaraikan sehingga {1} kertas kajian terpilih yang terbaharu bagi setiap spesies.',
  'Berkas lengkap memuat hingga {1} makalah terpilih terbaru untuk setiap spesies.', 'El archivo completo incluye hasta {1} de los artículos seleccionados más recientes de cada especie.',
  'Inililista ng buong file ang hanggang {1} sa pinakabagong napiling papel para sa bawat species.')
R('Which legume cover crop has the most published research?', 'Kekacang penutup bumi manakah yang paling banyak dikaji?', 'Kacangan penutup tanah mana yang paling banyak diteliti?',
  '¿Qué leguminosa de cobertura tiene más investigación publicada?', 'Aling legume cover crop ang may pinakamaraming nailathalang pananaliksik?')
R('{x}, with {n} journal articles and reviews indexed by OpenAlex that name it in the title or abstract.', '{1}, dengan {2} artikel jurnal dan ulasan berindeks di OpenAlex yang menamakannya dalam tajuk atau abstrak.',
  '{1}, dengan {2} artikel jurnal dan ulasan terindeks di OpenAlex yang menyebutnya dalam judul atau abstrak.', '{1}, con {2} artículos de revistas y revisiones indexados en OpenAlex que la mencionan en el título o el resumen.',
  '{1}, na may {2} artikulo sa journal at review na naka-index sa OpenAlex na bumabanggit dito sa pamagat o abstract.')
R('How many papers are there on Mucuna bracteata?', 'Berapa banyakkah kertas kajian tentang Mucuna bracteata?', 'Berapa banyak makalah tentang Mucuna bracteata?',
  '¿Cuántos artículos hay sobre Mucuna bracteata?', 'Ilang papel ang mayroon tungkol sa Mucuna bracteata?')
R('OpenAlex indexes {n} journal articles and reviews that name Mucuna bracteata in the title or abstract.', 'OpenAlex mengindeks {1} artikel jurnal dan ulasan yang menamakan Mucuna bracteata dalam tajuk atau abstrak.',
  'OpenAlex mengindeks {1} artikel jurnal dan ulasan yang menyebut Mucuna bracteata dalam judul atau abstrak.', 'OpenAlex indexa {1} artículos de revistas y revisiones que mencionan Mucuna bracteata en el título o el resumen.',
  'Nag-i-index ang OpenAlex ng {1} artikulo sa journal at review na bumabanggit sa Mucuna bracteata sa pamagat o abstract.')
R('How is the list kept current?', 'Bagaimanakah senarai ini dikemas kini?', 'Bagaimana daftar ini dijaga tetap terbaru?', '¿Cómo se mantiene actualizada la lista?', 'Paano pinapanatiling napapanahon ang listahan?')
R('A scheduled job queries OpenAlex each month and adds any newly indexed articles.', 'Tugas berjadual menyemak OpenAlex setiap bulan dan menambah artikel yang baru diindeks.',
  'Tugas terjadwal menelusuri OpenAlex setiap bulan dan menambahkan artikel yang baru terindeks.', 'Una tarea programada consulta OpenAlex cada mes y añade los artículos recién indexados.',
  'Isang naka-iskedyul na job ang nagtatanong sa OpenAlex bawat buwan at nagdadagdag ng anumang bagong naka-index na artikulo.')
R('Research index for tropical legume cover crops', 'Indeks penyelidikan kekacang penutup bumi tropika', 'Indeks riset kacangan penutup tanah tropis',
  'Índice de investigación sobre leguminosas de cobertura tropicales', 'Index ng pananaliksik sa tropikal na legume cover crop')
R('Recent journal articles and reviews on Mucuna bracteata, Pueraria javanica, Calopogonium mucunoides, Calopogonium caeruleum and Centrosema pubescens, compiled from OpenAlex.',
  'Artikel jurnal dan ulasan terkini tentang Mucuna bracteata, Pueraria javanica, Calopogonium mucunoides, Calopogonium caeruleum dan Centrosema pubescens, disusun daripada OpenAlex.',
  'Artikel jurnal dan ulasan terbaru tentang Mucuna bracteata, Pueraria javanica, Calopogonium mucunoides, Calopogonium caeruleum, dan Centrosema pubescens, dihimpun dari OpenAlex.',
  'Artículos de revistas y revisiones recientes sobre Mucuna bracteata, Pueraria javanica, Calopogonium mucunoides, Calopogonium caeruleum y Centrosema pubescens, recopilados de OpenAlex.',
  'Mga bagong artikulo sa journal at review tungkol sa Mucuna bracteata, Pueraria javanica, Calopogonium mucunoides, Calopogonium caeruleum at Centrosema pubescens, tinipon mula sa OpenAlex.')

# ---------------------------------------------------------------- short pieces, run last
R('Licence: ', 'Lesen: ', 'Lisensi: ', 'Licencia: ', 'Lisensya: ')
R('<div class="pd-axis"><span>J</span><span>F</span><span>M</span><span>A</span><span>M</span><span>J</span><span>J</span><span>A</span><span>S</span><span>O</span><span>N</span><span>D</span></div>',
  *['<div class="pd-axis">' + "".join("<span>%s</span>" % m[0].upper() for m in SHORT[l]) + '</div>' for l in ORDER])

# ---------------------------------------------------------------- the engine
MONTHS_RE = "|".join(EN_FULLM)
SHORT_RE = "|".join(EN_SHORT)
CROP_RE = "|".join(sorted(CROPS, key=len, reverse=True))
CROP_LOWER_RE = "|".join(c.lower() for c in sorted(CROPS, key=len, reverse=True))
GROUP_RE = "|".join(sorted(GROUPS, key=len, reverse=True))
SLOT = {
    "x": r"([^<>]*?)", "h": r"(.*?)", "n": r"(\d[\d,]*(?:\.\d+)?)", "c": "(%s)" % CROP_LOWER_RE, "C": "(%s)" % CROP_RE,
    "g": "(%s)" % GROUP_RE, "d": r"(\d{1,2} (?:%s) \d{4})" % MONTHS_RE, "m": r"((?:%s) \d{4})" % MONTHS_RE, "F": "(%s)" % MONTHS_RE,
    "S": "(%s)" % SHORT_RE, "p": r"([+-]\d+%|unchanged)", "P": r"((?:%s) \d{4} to (?:%s) \d{4})" % (MONTHS_RE, MONTHS_RE),
    "L": r"(.+?)", "A": r"(.*?)",
}

def lower1(s):
    return s[:1].lower() + s[1:]

def crop(name, lang):
    for en, t in CROPS.items():
        if en.lower() == name.lower():
            return t[lang] if name[:1].isupper() else lower1(t[lang])
    raise KeyError(name)

def date(s, lang):
    d, m, y = s.split(" ")
    return DATE[lang].format(d=d, m=FULLM[lang][EN_FULLM.index(m)], y=y)

def monthyear(s, lang):
    m, y = s.split(" ")
    return MONTHYEAR[lang].format(m=FULLM[lang][EN_FULLM.index(m)], y=y)

def slot_value(kind, v, lang):
    if kind in ("c", "C"):
        return crop(v, lang)
    if kind == "g":
        return GROUPS[v][lang]
    if kind == "d":
        return date(v, lang)
    if kind == "m":
        return monthyear(v, lang)
    if kind == "F":
        return FULLM[lang][EN_FULLM.index(v)]
    if kind == "S":
        return SHORT[lang][EN_SHORT.index(v)]
    if kind == "p":
        return UNCHANGED[lang] if v == "unchanged" else v
    if kind == "P":
        a, b = v.split(" to ")
        return monthyear(a, lang) + PERIOD_TO[lang] + monthyear(b, lang)
    if kind == "L":
        word = {"ms": "di %s negara", "id": "di %s negara", "es": "en %s países", "fil": "sa %s bansa"}[lang]
        return re.sub(r"(%s) in (\d+) countries" % CROP_LOWER_RE, lambda m: crop(m.group(1), lang) + " " + word % m.group(2), v)
    if kind == "A":
        return v.replace("</em> and <em>", "</em> %s <em>" % AND[lang])
    return v

def compile_rule(en):
    kinds = []
    def tok(m):
        kinds.append(m.group(1))
        return SLOT[m.group(1)]
    pat = re.escape(en)
    pat = pat.replace(r"\[\[fert\]\]", "fertili[sz]er").replace(r"\[\[Fert\]\]", "Fertili[sz]er")
    pat = re.sub(r"\\\{([xhncCgdmFSpPLA])\\\}", tok, pat)
    return re.compile(pat, re.S), kinds

for r in RULES:
    r["re"], r["kinds"] = compile_rule(r["en"])

def fill(template, values, brand, lang):
    out = re.sub(r"\{(\d+)(l?)\}", lambda m: (lower1 if m.group(2) else str)(values[int(m.group(1)) - 1]), template)
    return re.sub(r"\[\[(\w+)\]\]", lambda m: BV[brand][lang][m.group(1)], out)

def run_rules(text, brand, lang, hits):
    for i, r in enumerate(RULES):
        t = r["t"][lang]
        if t is None:
            continue
        def rep(m):
            return fill(t, [slot_value(k, v, lang) for k, v in zip(r["kinds"], m.groups())], brand, lang)
        text, k = r["re"].subn(rep, text)
        hits[i] = hits.get(i, 0) + k
    return text

def words(text, lang):
    """Names that sit inside the page structure: crops, price series, FAO flags, regions, months."""
    def sub(names, after):
        return lambda t: re.sub(r">(%s)%s" % ("|".join(re.escape(x) for x in sorted(names, key=len, reverse=True)), after),
                                lambda m: ">" + names[m.group(1)][lang] + m.group(0)[len(m.group(1)) + 1:], t)
    text = sub(CROPS, "<")(text)
    text = sub(SERIES, "<")(text)
    text = sub(FLAGS, "</td>")(text)
    text = sub(GROUPS, "<")(text)
    text = re.sub(r"\b(%s): " % "|".join(FLAGS), lambda m: FLAGS[m.group(1)][lang] + ": ", text)
    text = text.replace(">unchanged<", ">%s<" % UNCHANGED[lang])
    text = re.sub(r"<span>((?:%s) \d{4})</span>" % MONTHS_RE, lambda m: "<span>%s</span>" % monthyear(m.group(1), lang), text)
    text = re.sub(r"<td>(%s)&nbsp;(\d{4})</td>" % SHORT_RE, lambda m: "<td>%s&nbsp;%s</td>" % (SHORT[lang][EN_SHORT.index(m.group(1))], m.group(2)), text)
    text = re.sub(r"<td>(%s) (\d[\d,]*)</td>" % SHORT_RE, lambda m: "<td>%s %s</td>" % (SHORT[lang][EN_SHORT.index(m.group(1))], m.group(2)), text)
    million = {"ms": " juta", "id": " juta", "es": " millones de", "fil": " milyong"}[lang]
    text = re.sub(r"(\d+\.\d) million\b", lambda m: m.group(1) + million, text)
    return text

NUM_RE = re.compile(r"(?<![\w.,])(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d+)(?![\w.,]*\d)")

def numbers(text, lang):
    """Write the numbers in a piece of plain text the way the language writes them."""
    if GROUP[lang] == "," and DECIMAL[lang] == ".":
        return text
    def rep(m):
        if text[max(0, m.start() - 3):m.start()] == "BY ":
            return m.group(0)
        if lang == "es":
            ip, _, dp = m.group(1).partition(".")
            ip = ip.replace(",", "")
            if len(ip) > 4:
                ip = GROUP[lang].join([ip[max(0, i - 3):i] for i in range(len(ip), 0, -3)][::-1])
            return ip + (DECIMAL[lang] + dp if dp else "")
        return m.group(1).replace(",", "\0").replace(".", DECIMAL[lang]).replace("\0", GROUP[lang])
    return NUM_RE.sub(rep, text)

def numbers_html(part, lang):
    keep = re.split(r'(<ul class="pd-list">.*?</ul>)', part, flags=re.S)
    for i in range(0, len(keep), 2):
        keep[i] = re.sub(r">([^<>]+)<", lambda m: ">" + numbers(m.group(1), lang) + "<", ">" + keep[i] + "<")[1:-1]
    return "".join(keep)

# ---------------------------------------------------------------- the page scripts
# Exact pieces of the page scripts and their wording in each language. Scripts may hold no double
# quotes and no backslashes (build_pages.transit), so none of these do. Event names and the
# "Was viewing" note sent with the enquiry stay in English for the team.
JS = []

def J(en, ms, id, es, fil, pages):
    JS.append({"en": en, "t": {"ms": ms, "id": id, "es": es, "fil": fil}, "pages": pages})

F3 = ("hub", "area", "rain")
J("'Loading the list.'", "'Memuatkan senarai.'", "'Memuat daftar.'", "'Cargando la lista.'", "'Nilo-load ang listahan.'", F3)
J("'No match for '", "'Tiada padanan untuk '", "'Tidak ada yang cocok untuk '", "'Sin resultados para '", "'Walang tugma para sa '", F3)
J("(shown.length==1?' match.':' matches.')+' Choose one from the list.'", "' padanan. Pilih satu daripada senarai.'", "' hasil. Pilih salah satu dari daftar.'",
  "(shown.length==1?' resultado.':' resultados.')+' Elija uno de la lista.'", "' tugma. Pumili ng isa mula sa listahan.'", F3)
J("'Showing '+it.t+'.'", "'Memaparkan '+it.t+'.'", "'Menampilkan '+it.t+'.'", "'Mostrando '+it.t+'.'", "'Ipinapakita ang '+it.t+'.'", F3)
J("'The list could not be loaded. Use the tables below.'", "'Senarai tidak dapat dimuatkan. Gunakan jadual di bawah.'", "'Daftar tidak dapat dimuat. Gunakan tabel di bawah.'",
  "'No se pudo cargar la lista. Use las tablas de abajo.'", "'Hindi ma-load ang listahan. Gamitin ang mga talahanayan sa ibaba.'", F3)
J("none:'Try the English name of the country.'", "none:'Cuba nama negara dalam bahasa Inggeris.'", "none:'Coba nama negara dalam bahasa Inggris.'",
  "none:'Pruebe con el nombre del país en inglés.'", "none:'Subukan ang pangalan ng bansa sa Ingles.'", ("hub", "area"))
# crop area
J("FL={A:'Official',E:'Estimated',I:'Imputed',X:'External source'}", *["FL={A:'%s',E:'%s',I:'%s',X:'%s'}" % tuple(FLAGS[k][l] for k in ("Official", "Estimated", "Imputed", "External source")) for l in ORDER], pages=("area",))
J("?'unchanged':", *["?'%s':" % UNCHANGED[l] for l in ORDER], pages=("area",))
J("aria-label='Harvested area by year'", "aria-label='Keluasan dituai mengikut tahun'", "aria-label='Luas panen per tahun'", "aria-label='Superficie cosechada por año'",
  "aria-label='Lawak na inanihan bawat taon'", ("area",))
J("disp(cur)+' harvested '+f(ser[b])+' hectares of '+cr.name.toLowerCase()+' in '+b+'. Peak: '+f(m)+' hectares.'",
  "disp(cur)+' menuai '+f(ser[b])+' hektar '+CN(cr.name).toLowerCase()+' pada '+b+'. Puncak: '+f(m)+' hektar.'",
  "disp(cur)+' memanen '+f(ser[b])+' hektare '+CN(cr.name).toLowerCase()+' pada '+b+'. Puncak: '+f(m)+' hektare.'",
  "disp(cur)+' cosechó '+f(ser[b])+' hectáreas de '+CN(cr.name).toLowerCase()+' en '+b+'. Máximo: '+f(m)+' hectáreas.'",
  "'Nakapag-ani ang '+disp(cur)+' ng '+f(ser[b])+' ektarya ng '+CN(cr.name).toLowerCase()+' noong '+b+'. Pinakamataas: '+f(m)+' ektarya.'", ("area",))
J("'<tr><td>'+cr.name+'</td><td>'+f(v)+'</td><td>'+r+' of '+t+'</td><td>'+(v/cr.world[y]*100).toFixed(1)+'%</td>",
  *["'<tr><td>'+CN(cr.name)+'</td><td>'+f(v)+'</td><td>'+r+' %s '+t+'</td><td>'+DP((v/cr.world[y]*100).toFixed(1))+'%%</td>" % w for w in ("daripada", "dari", "de", "sa")], pages=("area",))
J("data-k='+k+'>'+cr.name+'</button>", *["data-k='+k+'>'+CN(cr.name)+'</button>"] * 4, pages=("area",))
J("(s[n]=s[n]||[]).push(c.name.toLowerCase())", *["(s[n]=s[n]||[]).push(CN(c.name).toLowerCase())"] * 4, pages=("area",))
J("pf.textContent=disp(n)+' country profile'", "pf.textContent='Profil negara '+disp(n)", "pf.textContent='Profil negara '+disp(n)", "pf.textContent='Perfil de país: '+disp(n)",
  "pf.textContent='Profile ng bansa: '+disp(n)", ("area",))
J("'/pages/plantation-data?country='", *["RT+'pages/plantation-data?country='"] * 4, pages=("area", "rain"))
# rainfall
J("tot.toLocaleString('en-US')+' mm in an average year. Wettest month '+M[hi]+' ('+v[hi]+' mm), driest '+M[lo]+' ('+v[lo]+' mm). '+dry+(dry==1?' month':' months')+' under 100 mm. Mean temperature '+p[4]+' C.'+(p[5]?' Selected plantation region.':'')",
  "tot.toLocaleString('en-US')+' mm dalam setahun biasa. Bulan paling basah '+M[hi]+' ('+v[hi]+' mm), paling kering '+M[lo]+' ('+v[lo]+' mm). '+dry+' bulan di bawah 100 mm. Suhu purata '+DP(p[4])+' C.'+(p[5]?' Kawasan ladang terpilih.':'')",
  "tot.toLocaleString('en-US')+' mm dalam setahun rata-rata. Bulan terbasah '+M[hi]+' ('+v[hi]+' mm), terkering '+M[lo]+' ('+v[lo]+' mm). '+dry+' bulan di bawah 100 mm. Suhu rata-rata '+DP(p[4])+' C.'+(p[5]?' Wilayah perkebunan terpilih.':'')",
  "tot.toLocaleString('en-US')+' mm en un año promedio. Mes más lluvioso: '+M[hi]+' ('+v[hi]+' mm); más seco: '+M[lo]+' ('+v[lo]+' mm). '+dry+(dry==1?' mes':' meses')+' con menos de 100 mm. Temperatura media: '+DP(p[4])+' C.'+(p[5]?' Región de plantación seleccionada.':'')",
  "tot.toLocaleString('en-US')+' mm sa karaniwang taon. Pinakamaulang buwan: '+M[hi]+' ('+v[hi]+' mm), pinakatuyo: '+M[lo]+' ('+v[lo]+' mm). '+dry+' buwan na mas mababa sa 100 mm. Karaniwang temperatura: '+DP(p[4])+' C.'+(p[5]?' Piling rehiyon ng plantasyon.':'')", ("rain",))
J("'Places in '+c[1]", "'Lokasi di '+c[1]", "'Lokasi di '+c[1]", "'Lugares en '+c[1]", "'Mga lugar sa '+c[1]", ("rain",))
J("a.textContent='See the table for '+c[1]", "a.textContent='Lihat jadual bagi '+c[1]", "a.textContent='Lihat tabel untuk '+c[1]", "a.textContent='Ver la tabla de '+c[1]",
  "a.textContent='Tingnan ang talahanayan para sa '+c[1]", ("rain",))
J("a.textContent=c[1]+' country profile'", "a.textContent='Profil negara '+c[1]", "a.textContent='Profil negara '+c[1]", "a.textContent='Perfil de país: '+c[1]",
  "a.textContent='Profile ng bansa: '+c[1]", ("rain",))
J("s:n[i]+(n[i]==1?' place, ':' places, ')+c[2]", "s:n[i]+' lokasi, '+GN(c[2])", "s:n[i]+' lokasi, '+GN(c[2])", "s:n[i]+(n[i]==1?' lugar, ':' lugares, ')+GN(c[2])",
  "s:n[i]+' lugar, '+GN(c[2])", ("rain",))
J("s:'Region in '+j.countries[g.c][1]+', '+g.n+(g.n==1?' place':' places')", "s:'Wilayah di '+j.countries[g.c][1]+', '+g.n+' lokasi'", "s:'Wilayah di '+j.countries[g.c][1]+', '+g.n+' lokasi'",
  "s:'Región de '+j.countries[g.c][1]+', '+g.n+(g.n==1?' lugar':' lugares')", "s:'Rehiyon sa '+j.countries[g.c][1]+', '+g.n+' lugar'", ("rain",))
J("none:'Try the country name or the nearest large town.'", "none:'Cuba nama negara atau bandar besar yang terdekat.'", "none:'Coba nama negara atau kota besar terdekat.'",
  "none:'Pruebe con el nombre del país o de la ciudad grande más cercana.'", "none:'Subukan ang pangalan ng bansa o ng pinakamalapit na malaking bayan.'", ("rain",))
J("M=" + json.dumps(EN_FULLM, separators=(",", ":")).replace('"', "'"), *["M=" + json.dumps(FULLM[l], ensure_ascii=False, separators=(",", ":")).replace('"', "'") for l in ORDER], pages=("rain",))
# data hub
J("rows+='<tr><td>'+r[0]+'</td><td>'+f(r[1])+'</td><td>'+r[2]+' of '+r[3]+'</td><td>'+r[4]+'%</td></tr>'",
  *["rows+='<tr><td>'+CN(r[0])+'</td><td>'+f(r[1])+'</td><td>'+r[2]+' %s '+r[3]+'</td><td>'+DP(r[4])+'%%</td></tr>'" % w for w in ("daripada", "dari", "de", "sa")], pages=("hub",))
J("<p class=pd-meta>${esc(c.g)}. Rainfall for ${c.p} ${c.p==1?'place':'places'}${c.crops.length?', crop area for '+c.crops.length+(c.crops.length==1?' crop':' crops'):''}.</p>",
  "<p class=pd-meta>${esc(GN(c.g))}. Taburan hujan bagi ${c.p} lokasi${c.crops.length?', keluasan tanaman bagi '+c.crops.length+' tanaman':''}.</p>",
  "<p class=pd-meta>${esc(GN(c.g))}. Curah hujan untuk ${c.p} lokasi${c.crops.length?', luas tanaman untuk '+c.crops.length+' tanaman':''}.</p>",
  "<p class=pd-meta>${esc(GN(c.g))}. Lluvia de ${c.p} ${c.p==1?'lugar':'lugares'}${c.crops.length?', superficie de '+c.crops.length+(c.crops.length==1?' cultivo':' cultivos'):''}.</p>",
  "<p class=pd-meta>${esc(GN(c.g))}. Ulan sa ${c.p} lugar${c.crops.length?', lawak ng '+c.crops.length+' pananim':''}.</p>", ("hub",))
J("aria-label='Monthly rainfall bars'", "aria-label='Bar hujan bulanan'", "aria-label='Batang curah hujan bulanan'", "aria-label='Barras de lluvia mensual'", "aria-label='Mga bar ng buwanang ulan'", ("hub",))
J("<span>J</span><span>F</span><span>M</span><span>A</span><span>M</span><span>J</span><span>J</span><span>A</span><span>S</span><span>O</span><span>N</span><span>D</span>",
  *["".join("<span>%s</span>" % m[0].upper() for m in SHORT[l]) for l in ORDER], pages=("hub",))
J("${esc(c.lead[0])}: ${f(t)} mm of rain in an average year.${c.p>1?' Across '+c.p+' places the yearly total runs from '+f(c.lo[0])+' mm ('+esc(c.lo[1])+') to '+f(c.hi[0])+' mm ('+esc(c.hi[1])+').':''}",
  "${esc(c.lead[0])}: ${f(t)} mm hujan dalam setahun biasa.${c.p>1?' Di '+c.p+' lokasi, jumlah tahunan berjulat dari '+f(c.lo[0])+' mm ('+esc(c.lo[1])+') hingga '+f(c.hi[0])+' mm ('+esc(c.hi[1])+').':''}",
  "${esc(c.lead[0])}: ${f(t)} mm hujan dalam setahun rata-rata.${c.p>1?' Di '+c.p+' lokasi, total tahunan berkisar dari '+f(c.lo[0])+' mm ('+esc(c.lo[1])+') sampai '+f(c.hi[0])+' mm ('+esc(c.hi[1])+').':''}",
  "${esc(c.lead[0])}: ${f(t)} mm de lluvia en un año promedio.${c.p>1?' En '+c.p+' lugares, el total anual va de '+f(c.lo[0])+' mm ('+esc(c.lo[1])+') a '+f(c.hi[0])+' mm ('+esc(c.hi[1])+').':''}",
  "${esc(c.lead[0])}: ${f(t)} mm na ulan sa karaniwang taon.${c.p>1?' Sa '+c.p+' lugar, ang taunang kabuuan ay mula '+f(c.lo[0])+' mm ('+esc(c.lo[1])+') hanggang '+f(c.hi[0])+' mm ('+esc(c.hi[1])+').':''}", ("hub",))
J("href=/pages/tropical-rainfall-by-region#c-${cc}>Rainfall table for ${esc(c.n)}</a>",
  "href=${RT}pages/tropical-rainfall-by-region#c-${cc}>Jadual hujan bagi ${esc(c.n)}</a>", "href=${RT}pages/tropical-rainfall-by-region#c-${cc}>Tabel curah hujan untuk ${esc(c.n)}</a>",
  "href=${RT}pages/tropical-rainfall-by-region#c-${cc}>Tabla de lluvia de ${esc(c.n)}</a>", "href=${RT}pages/tropical-rainfall-by-region#c-${cc}>Talahanayan ng ulan para sa ${esc(c.n)}</a>", ("hub",))
J("Area harvested in ${P.year}, FAOSTAT. Rank among producing countries and share of the world area.",
  "Keluasan dituai pada ${P.year}, FAOSTAT. Kedudukan dalam kalangan negara pengeluar dan bahagian daripada keluasan dunia.",
  "Luas panen pada ${P.year}, FAOSTAT. Peringkat di antara negara produsen dan pangsa dari luas dunia.",
  "Superficie cosechada en ${P.year}, FAOSTAT. Puesto entre los países productores y participación en la superficie mundial.",
  "Lawak na inanihan noong ${P.year}, FAOSTAT. Ranggo sa mga bansang nagpoprodyus at bahagi sa lawak ng mundo.", ("hub",))
J("<th>Crop</th><th>Hectares</th><th>Rank</th><th>Share</th>", "<th>Tanaman</th><th>Hektar</th><th>Kedudukan</th><th>Bahagian</th>", "<th>Tanaman</th><th>Hektare</th><th>Peringkat</th><th>Pangsa</th>",
  "<th>Cultivo</th><th>Hectáreas</th><th>Puesto</th><th>Participación</th>", "<th>Pananim</th><th>Ektarya</th><th>Ranggo</th><th>Bahagi</th>", ("hub",))
J("href=/pages/plantation-area-by-country#country=${c.fao}>Crop area by year for ${esc(c.n)}</a>",
  "href=${RT}pages/plantation-area-by-country#country=${c.fao}>Keluasan tanaman mengikut tahun bagi ${esc(c.n)}</a>",
  "href=${RT}pages/plantation-area-by-country#country=${c.fao}>Luas tanaman per tahun untuk ${esc(c.n)}</a>",
  "href=${RT}pages/plantation-area-by-country#country=${c.fao}>Superficie de cultivos por año de ${esc(c.n)}</a>",
  "href=${RT}pages/plantation-area-by-country#country=${c.fao}>Lawak ng pananim bawat taon para sa ${esc(c.n)}</a>", ("hub",))
J("href=#pd-quote>Request a quote for a planting in ${esc(c.n)}</a>", "href=#pd-quote>Minta sebut harga untuk tanaman di ${esc(c.n)}</a>",
  "href=#pd-quote>Minta penawaran harga untuk penanaman di ${esc(c.n)}</a>", "href=#pd-quote>Solicite una cotización para una plantación en ${esc(c.n)}</a>",
  "href=#pd-quote>Humingi ng quote para sa taniman sa ${esc(c.n)}</a>", ("hub",))
J("document.title=c.n+' rainfall and crop area | Tropical Plantation Data';", "document.title='Hujan dan keluasan tanaman: '+c.n+' | Data Perladangan Tropika';",
  "document.title='Curah hujan dan luas tanaman: '+c.n+' | Data Perkebunan Tropis';", "document.title='Lluvia y superficie de cultivos: '+c.n+' | Datos de plantaciones tropicales';",
  "document.title='Ulan at lawak ng pananim: '+c.n+' | Datos ng Tropikal na Plantasyon';", ("hub",))

def jsq(obj):
    t = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    assert "'" not in t and "\\" not in t
    return t.replace('"', "'")

def run_js(js, key, lang, hits):
    for i, r in enumerate(JS):
        if key not in r["pages"]:
            continue
        k = js.count(r["en"])
        hits[("js", i, key)] = hits.get(("js", i, key), 0) + k
        js = js.replace(r["en"], r["t"][lang])
    js = js.replace("toLocaleString('en-US')", "toLocaleString('%s')" % JSLOC[lang])
    if lang == "es":
        # es-ES groups numbers of five digits or more with a point; write a no-break space instead, as the text does (20 Dec 2026)
        js = js.replace("toLocaleString('es-ES')", "toLocaleString('es-ES').split('.').join(String.fromCharCode(160))")
    pre = ("var RT=(window.Shopify&&window.Shopify.routes&&window.Shopify.routes.root)||'/',CN0=%s,GN0=%s;"
           "function CN(n){return CN0[n]||n}function GN(n){return GN0[n]||n}function DP(v){return String(v).replace('.','%s')}"
           % (jsq({k: v[lang] for k, v in CROPS.items()}), jsq({k: v[lang] for k, v in GROUPS.items()}), DECIMAL[lang]))
    assert js.startswith("(function(){")
    return "(function(){" + pre + js[len("(function(){"):]

def run_ld(raw, brand, lang, hits):
    obj = json.loads(raw)
    def walk(o):
        if isinstance(o, dict):
            if o.get("@type") == "Organization":
                return o
            for k, v in o.items():
                if k in ("name", "description", "text") and isinstance(v, str):
                    o[k] = numbers(words(run_rules(v, brand, lang, hits), lang), lang)
                else:
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
        return o
    walk(obj)
    if obj.get("@type") in ("Dataset", "DataCatalog", "FAQPage"):
        obj["inLanguage"] = lang
    out = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    assert "</" not in out
    return out

PROTECT = re.compile(r'(<style>.*?</style>|<form .*?</form>|<div class="pd-ok".*?</div>|<script[^>]*>.*?</script>)', re.S)

def translate(body, brand, key, lang, hits):
    """The English page body in another language. hits counts how often each rule matched."""
    parts = PROTECT.split(body)
    out = []
    for i, part in enumerate(parts):
        if i % 2 == 0:
            part = run_rules(part, brand, lang, hits)
            part = words(part, lang)
            part = numbers_html(part, lang)
        elif part.startswith('<script type="application/ld+json">'):
            inner = part[len('<script type="application/ld+json">'):-len("</script>")]
            part = '<script type="application/ld+json">' + run_ld(inner, brand, lang, hits) + "</script>"
        elif part.startswith("<script>"):
            part = "<script>" + run_js(part[len("<script>"):-len("</script>")], key, lang, hits) + "</script>"
        elif part.startswith("<form ") or part.startswith('<div class="pd-ok"'):
            part = run_form(part, brand, lang, hits)
        out.append(part)
    return "".join(out)

def unused(hits, brand):
    """Rules that matched nothing on any page of a store in a language: the English text has changed."""
    bad = []
    for lang in LANGS[brand]:
        h = hits.get((brand, lang), {})
        for i, r in enumerate(RULES):
            if r["t"][lang] is not None and not r["opt"] and not h.get(i) and (not r.get("only") or brand in r["only"]):
                bad.append("%s %s: %s" % (brand, lang, r["en"][:90]))
        for i, r in enumerate(JS):
            for key in r["pages"]:
                if not h.get(("js", i, key)):
                    bad.append("%s %s script %s: %s" % (brand, lang, key, r["en"][:90]))
        for i, (en, t) in enumerate(FORM[brand]):
            if not h.get(("form", i)):
                bad.append("%s %s form: %s" % (brand, lang, en[:90]))
    return bad

# ---------------------------------------------------------------- the enquiry form's visible wording
# Shaharil, 15 Dec 2026: translate the form's labels and thank-you note. Only what a visitor reads
# changes: every field name, hidden value, option value, route and tracking value stays as built.
# The wording is the stores' own contact forms in each language (checked live 15 Dec). A product
# option that has no value of its own gets its English text as its value first, so what is sent
# with the enquiry does not change. The WhatsApp number stays; the theme swaps it where it should.
FORM = {
    "chemiseed": [
        ("Leave this field empty", {"ms": "Biarkan ruangan ini kosong", "id": "Biarkan kolom ini kosong", "es": "Deje este campo vacío"}),
        ("Full name", {"ms": "Nama penuh", "id": "Nama lengkap", "es": "Nombre completo"}),
        ("Company or organisation", {"ms": "Syarikat atau organisasi", "id": "Perusahaan atau organisasi", "es": "Empresa u organización"}),
        ("Email", {"ms": "E-mel", "id": "Email", "es": "Correo electrónico"}),
        ("Phone or WhatsApp", {"ms": "Telefon atau WhatsApp", "id": "Telepon atau WhatsApp", "es": "Teléfono o WhatsApp"}),
        # the example is a made-up number, as on the store since cs-039 (18 Dec 2026, audit L14), so the monthly run does not put the real one back
        ("Include your country code, e.g. +60 12-345 6789", {"ms": "Sertakan kod negara anda, cth. +60 12-345 6789", "id": "Sertakan kode negara Anda, mis. +60 12-345 6789", "es": "Incluya el código de su país, por ejemplo +60 12-345 6789"}),
        ("Country", {"ms": "Negara", "id": "Negara", "es": "País"}),
        ("Select your country or region", {"ms": "Pilih negara atau wilayah anda", "id": "Pilih negara atau wilayah Anda", "es": "Seleccione su país o región"}),
        ("Other or not listed", {"ms": "Lain-lain atau tiada dalam senarai", "id": "Lainnya atau tidak tercantum", "es": "Otro o no figura en la lista"}),
        ("Product of interest", {"ms": "Produk yang diminati", "id": "Produk yang diminati", "es": "Producto de interés"}),
        ("Select", {"ms": "Pilih", "id": "Pilih", "es": "Seleccione"}),
        ("Cover crop seeds, species not decided yet", {"ms": "Benih tanaman penutup bumi, spesies belum ditentukan", "id": "Benih tanaman penutup tanah, spesies belum ditentukan", "es": "Semillas de cultivos de cobertura, especie aún no definida"}),
        ("Coconut fibre net (coir netting)", {"ms": "Jaring sabut kelapa (coir netting)", "id": "Cocomesh (jaring sabut kelapa)", "es": "Red de fibra de coco (malla de coco)"}),
        ("SoilBoost EA soil conditioner", {"ms": "Perapi tanah SoilBoost EA", "id": "Pembenah tanah SoilBoost EA", "es": "Acondicionador de suelo SoilBoost EA"}),
        ("Rootlife biostimulant", {"ms": "Biostimulan Rootlife", "id": "Biostimulan Rootlife", "es": "Bioestimulante Rootlife"}),
        ("RB Lure pheromone trap", {"ms": "Perangkap feromon RB Lure", "id": "Perangkap feromon RB Lure", "es": "Trampa de feromona RB Lure"}),
        ("More than one (described in my message)", {"ms": "Lebih daripada satu (diterangkan dalam mesej saya)", "id": "Lebih dari satu (dijelaskan dalam pesan saya)", "es": "Más de uno (descrito en mi mensaje)"}),
        ("Not sure yet", {"ms": "Belum pasti", "id": "Belum pasti", "es": "Aún no lo sé"}),
        ("Area (ha) or quantity needed", {"ms": "Keluasan (ha) atau kuantiti diperlukan", "id": "Luas (ha) atau jumlah yang dibutuhkan", "es": "Superficie (ha) o cantidad necesaria"}),
        ("For example 200 ha, 40 bags of 25 kg or 2 tonnes", {"ms": "Contohnya 200 ha, 40 beg 25 kg atau 2 tan", "id": "Misalnya 200 ha, 40 karung 25 kg, atau 2 ton", "es": "Por ejemplo, 200 ha, 40 sacos de 25 kg o 2 toneladas"}),
        ("Message", {"ms": "Mesej", "id": "Pesan", "es": "Mensaje"}),
        ("Your crop, the planting date and what you need from us.", {"ms": "Tanaman anda, tarikh penanaman dan apa yang anda perlukan daripada kami.", "id": "Tanaman Anda, tanggal tanam, dan apa yang Anda butuhkan dari kami.", "es": "Su cultivo, la fecha de siembra y lo que necesita de nosotros."}),
        ('Send me occasional agronomy updates from Chemiseed. Optional. We will answer your enquiry either way. See our <a href="/pages/privacy-policy">privacy policy</a>.',
         {"ms": 'Hantar kepada saya maklumat agronomi terkini daripada Chemiseed sekali-sekala. Pilihan sahaja. Kami tetap akan menjawab pertanyaan anda. Lihat <a href="/pages/privacy-policy">dasar privasi</a> kami.',
          "id": 'Kirimi saya informasi agronomi terbaru dari Chemiseed sesekali. Opsional. Kami tetap akan menjawab pertanyaan Anda. Lihat <a href="/pages/privacy-policy">kebijakan privasi</a> kami.',
          "es": 'Envíenme ocasionalmente novedades agronómicas de Chemiseed. Opcional. Responderemos su consulta de todos modos. Consulte nuestra <a href="/pages/privacy-policy">política de privacidad</a>.'}),
        ("Send enquiry", {"ms": "Hantar pertanyaan", "id": "Kirim pertanyaan", "es": "Enviar consulta"}),
        ("We reply within one business day (Malaysia time). We use your details only to answer your enquiry and route it to the right team.",
         {"ms": "Kami membalas dalam tempoh satu hari bekerja (waktu Malaysia). Kami menggunakan butiran anda hanya untuk menjawab pertanyaan anda dan menyalurkannya kepada pasukan yang sesuai.",
          "id": "Kami membalas dalam satu hari kerja (waktu Malaysia). Kami menggunakan data Anda hanya untuk menjawab pertanyaan Anda dan meneruskannya ke tim yang tepat.",
          "es": "Respondemos en un día hábil (hora de Malasia). Utilizamos sus datos únicamente para responder su consulta y dirigirla al equipo adecuado."}),
        ("Thank you, your enquiry has been sent.", {"ms": "Terima kasih, pertanyaan anda telah dihantar.", "id": "Terima kasih, pertanyaan Anda telah terkirim.", "es": "Gracias, su consulta ha sido enviada."}),
        ('We reply within one business day (Malaysia time). If it is urgent, message us on <a href="https://wa.me/60172374058?text=Hello%20Chemiseed%2C%20I%20just%20sent%20an%20enquiry%20through%20your%20website">WhatsApp</a>.',
         {"ms": 'Kami membalas dalam tempoh satu hari bekerja (waktu Malaysia). Jika mendesak, hantar mesej kepada kami di <a href="https://wa.me/60172374058?text=Helo%20Chemiseed%2C%20saya%20baru%20menghantar%20pertanyaan%20melalui%20laman%20web%20anda">WhatsApp</a>.',
          "id": 'Kami membalas dalam satu hari kerja (waktu Malaysia). Jika mendesak, kirim pesan kepada kami di <a href="https://wa.me/60172374058?text=Halo%20Chemiseed%2C%20saya%20baru%20saja%20mengirim%20pertanyaan%20melalui%20situs%20web%20Anda">WhatsApp</a>.',
          "es": 'Respondemos en un día hábil (hora de Malasia). Si es urgente, escríbanos por <a href="https://wa.me/60172374058?text=Hola%20Chemiseed%2C%20acabo%20de%20enviar%20una%20consulta%20a%20trav%C3%A9s%20de%20su%20sitio%20web">WhatsApp</a>.'}),
    ],
    "kudzu": [
        ("Leave this field empty", {"fil": "Iwanang blangko ang field na ito", "es": "Deje este campo vacío", "id": "Biarkan kolom ini kosong"}),
        ("Your name", {"fil": "Pangalan", "es": "Su nombre", "id": "Nama Anda"}),
        ("Company or estate", {"fil": "Kompanya o estate", "es": "Empresa o finca", "id": "Perusahaan atau kebun"}),
        ("Email", {"fil": "Email", "es": "Correo electrónico", "id": "Email"}),
        ("Phone or WhatsApp", {"fil": "Telepono o WhatsApp", "es": "Teléfono o WhatsApp", "id": "Telepon atau WhatsApp"}),
        ("Include your country code", {"fil": "Isama ang country code", "es": "Incluya el código de su país", "id": "Sertakan kode negara Anda"}),
        ("Country", {"fil": "Bansa", "es": "País", "id": "Negara"}),
        ("Select your country or region", {"fil": "Piliin ang iyong bansa o rehiyon", "es": "Seleccione su país o región", "id": "Pilih negara atau wilayah Anda"}),
        ("Other or not listed", {"fil": "Iba pa o wala sa listahan", "es": "Otro o no figura en la lista", "id": "Lainnya atau tidak ada dalam daftar"}),
        ("Product of interest", {"fil": "Produktong interesado kayo", "es": "Producto de interés", "id": "Produk yang diminati"}),
        ("Please choose", {"fil": "Pumili", "es": "Seleccione una opción", "id": "Silakan pilih"}),
        ("SoilBoost EA soil conditioner", {"fil": "SoilBoost EA soil conditioner", "es": "SoilBoost EA, acondicionador de suelo", "id": "SoilBoost EA, pembenah tanah"}),
        ("Kudzu RB Lure (rhinoceros beetle pheromone lure)", {"fil": "Kudzu RB Lure (pang-akit para sa rhinoceros beetle)", "es": "Kudzu RB Lure (cebo de feromona para escarabajo rinoceronte)", "id": "Kudzu RB Lure (feromon pemikat kumbang tanduk)"}),
        ("Oil palm harvesting pole", {"fil": "Oil palm harvesting pole (pamputol ng bunga ng palma)", "es": "Vara de cosecha para palma de aceite", "id": "Galah panen kelapa sawit"}),
        ("Eggplant Long Purple seeds", {"fil": "Eggplant Long Purple (binhi ng talong)", "es": "Eggplant Long Purple (semillas de berenjena)", "id": "Eggplant Long Purple (benih terung)"}),
        ("Squash Extra Maligat seeds", {"fil": "Squash Extra Maligat (binhi ng kalabasa)", "es": "Squash Extra Maligat (semillas de calabaza)", "id": "Squash Extra Maligat (benih labu)"}),
        ("Okra Smooth Green seeds", {"fil": "Okra Smooth Green (binhi ng okra)", "es": "Okra Smooth Green (semillas de okra)", "id": "Okra Smooth Green (benih okra)"}),
        ("Pechay Black Behi seeds", {"fil": "Pechay Black Behi (binhi ng pechay)", "es": "Pechay Black Behi (semillas de pechay, pak choi)", "id": "Pechay Black Behi (benih pakcoy)"}),
        ("Pole Sitao Super Green XL seeds", {"fil": "Pole Sitao Super Green XL (binhi ng sitaw)", "es": "Pole Sitao Super Green XL (semillas de frijol de metro)", "id": "Pole Sitao Super Green XL (benih kacang panjang)"}),
        ("Coconet (coco coir net)", {"fil": "Coconet (coco coir net)", "es": "Coconet (malla de fibra de coco)", "id": "Coconet (jaring sabut kelapa)"}),
        ("Other / not sure", {"fil": "Iba pa / hindi pa sigurado", "es": "Otro / aún no lo sé", "id": "Lainnya / belum yakin"}),
        ("Area (ha) or quantity", {"fil": "Sukat (ektarya) o dami", "es": "Superficie (ha) o cantidad", "id": "Luas (ha) atau jumlah"}),
        ("For example 120 ha, 40 bags or 200 lures", {"fil": "Halimbawa: 120 ha, 40 sako o 200 lure", "es": "Por ejemplo, 120 ha, 40 sacos o 200 cebos", "id": "Misalnya 120 ha, 40 karung, atau 200 feromon pemikat"}),
        ("Your message", {"fil": "Inyong mensahe", "es": "Su mensaje", "id": "Pesan Anda"}),
        ("Crop, planting date and soil type all help us answer properly.", {"fil": "Malaking tulong ang pananim, petsa ng pagtatanim at uri ng lupa upang masagot namin ito nang maayos.", "es": "El cultivo, la fecha de siembra y el tipo de suelo nos ayudan a responderle bien.", "id": "Tanaman, tanggal tanam, dan jenis tanah membantu kami menjawab dengan tepat."}),
        ('Send me occasional agronomy updates from Kudzu Seeds Trading. Optional, we will answer your inquiry either way. See our <a href="/pages/privacy-policy">privacy policy</a>.',
         {"fil": 'Padalhan ninyo ako paminsan-minsan ng mga update sa agronomy mula sa Kudzu Seeds Trading. Opsyonal ito, sasagutin namin ang inyong katanungan sa alinmang paraan. Tingnan ang aming <a href="/pages/privacy-policy">privacy policy</a>.',
          "es": 'Deseo recibir ocasionalmente novedades de agronomía de Kudzu Seeds Trading. Es opcional; responderemos su consulta de todos modos. Consulte nuestra <a href="/pages/privacy-policy">política de privacidad</a>.',
          "id": 'Kirimi saya kabar agronomi sesekali dari Kudzu Seeds Trading. Opsional, kami tetap menjawab pertanyaan Anda. Lihat <a href="/pages/privacy-policy">kebijakan privasi</a> kami.'}),
        ("Send inquiry", {"fil": "Ipadala ang katanungan", "es": "Enviar consulta", "id": "Kirim pertanyaan"}),
        ('We reply within one business day (Philippine time). We use what you send here only to answer your inquiry. We do not sell it. To see who handles it for us, read our <a href="/pages/privacy-policy">privacy policy</a>.',
         {"fil": 'Sasagot kami sa loob ng isang araw ng trabaho (oras sa Pilipinas). Ginagamit lamang namin ang ipinadala ninyo dito upang sagutin ang inyong katanungan. Hindi namin ito ibinebenta. Para malaman kung sino ang humahawak nito para sa amin, tingnan ang aming <a href="/pages/privacy-policy">privacy policy</a>.',
          "es": 'Respondemos en el plazo de un día hábil (hora de Filipinas). Usamos lo que nos envíe aquí únicamente para responder su consulta. No lo vendemos. Para saber quién lo gestiona por nosotros, consulte nuestra <a href="/pages/privacy-policy">política de privacidad</a>.',
          "id": 'Kami membalas dalam satu hari kerja (waktu Filipina). Data yang Anda kirim di sini hanya kami gunakan untuk menjawab pertanyaan Anda. Kami tidak menjualnya. Untuk mengetahui siapa yang menanganinya bagi kami, lihat <a href="/pages/privacy-policy">kebijakan privasi</a> kami.'}),
        ("Thank you, your request is in.", {"fil": "Salamat, natanggap na namin ang iyong kahilingan.", "es": "Gracias, recibimos su solicitud.", "id": "Terima kasih, permintaan Anda sudah kami terima."}),
        ('We reply within one business day (Philippine time). For anything urgent, message us on <a href="https://wa.me/60172374058">WhatsApp</a>.',
         {"fil": 'Sasagot kami sa loob ng isang araw ng trabaho (oras sa Pilipinas). Kung apurahan, i-message kami sa <a href="https://wa.me/60172374058">WhatsApp</a>.',
          "es": 'Respondemos en el plazo de un día hábil (hora de Filipinas). Si es urgente, escríbanos por <a href="https://wa.me/60172374058">WhatsApp</a>.',
          "id": 'Kami membalas dalam satu hari kerja (waktu Filipina). Untuk hal mendesak, kirim pesan kepada kami di <a href="https://wa.me/60172374058">WhatsApp</a>.'}),
    ],
}

COUNTRY_NAMES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "country_names.json"), encoding="utf-8"))

def run_form(block, brand, lang, hits):
    """The form or its thank-you note with the visible wording in the language. Pieces are matched
    as whole text between tags, so a country name or an option value is never touched."""
    for i, (en, t) in enumerate(FORM[brand]):
        tr = t[lang]
        n = 0
        # an option with no value of its own keeps its English text as the value it sends
        k = block.count("<option>%s</option>" % en)
        block = block.replace("<option>%s</option>" % en, '<option value="%s">%s</option>' % (en, tr))
        n += k
        for a, b in ((">%s<" % en, ">%s<" % tr), (">%s <" % en, ">%s <" % tr)):
            n += block.count(a)
            block = block.replace(a, b)
        if "<a " in en:
            n += block.count(en)
            block = block.replace(en, tr)
        hits[("form", i)] = hits.get(("form", i), 0) + n
    # 24 Dec 2026: the country list reads in the page's language (as on the contact page); the form still sends the English name
    # Kudzu only for now: Chemiseed's pages follow in its own round (its contact page has the names in ms, id, es)
    for en, tr in (COUNTRY_NAMES.get(lang, {}) if brand == "kudzu" else {}).items():
        q = en.replace("'", "&#x27;")
        for a in {en, q}:
            block = block.replace("<option>%s</option>" % a, '<option value="%s">%s</option>' % (a, tr.replace("'", "&#x27;")))
    return block
