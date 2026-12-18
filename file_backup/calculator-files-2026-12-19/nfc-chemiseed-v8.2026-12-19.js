(function(){var CSLOC=(function(){var pre="",lang="en",mk="";try{var r=window.Shopify&&window.Shopify.routes&&window.Shopify.routes.root;r&&r!=="/"&&(pre=String(r).replace(/\/+$/,"").toLowerCase())}catch{}if(!pre){var m=/^\/(id-id|en-id|ms|id|es)(?=\/|$)/i.exec(location.pathname||"");m&&(pre="/"+m[1].toLowerCase())}try{mk=String(window.csPage&&window.csPage.page_market||"").toLowerCase()}catch{}var dl=(document.documentElement.getAttribute("lang")||"").toLowerCase().slice(0,2);dl==="ms"||dl==="id"||dl==="en"||dl==="es"?lang=dl:lang=pre==="/ms"?"ms":pre==="/id"||pre==="/id-id"?"id":pre==="/es"?"es":"en";var idm=pre==="/id-id"||pre==="/en-id"||mk==="id";return{lang,pre,idm,base:"https://chemiseed.com"+pre,wa:lang==="id"||idm||/^\/(es|fr|pt|th)(\/|$)/i.test(location.pathname)||String((window.csPage||{}).market_handle||"my").toLowerCase()!=="my"?"6287778374714":"60172374058",nl:lang==="ms"?"ms-MY":lang==="id"?"id-ID":lang==="es"?"es-ES":void 0}})(),CSS=`/* ===== BEGIN EMBED (styles) ===== */
.nfc-tool{
  --nfc-bg:#ffffff;
  --nfc-surface:#f7fafc;
  --nfc-line:#e2e8f0;
  --nfc-ink:#0f172a;
  --nfc-ink-soft:#475569;
  --nfc-brand:#0f4c3a;
  --nfc-brand-dark:#0a3a2c;
  --nfc-accent:#10b981;
  --nfc-result:#0a3325;
  --nfc-radius:12px;
  --nfc-focus:#0f4c3a;
  font-family:system-ui,-apple-system,"Inter","Segoe UI",Roboto,Arial,sans-serif;
  color:var(--nfc-ink);
  background:var(--nfc-bg);
  line-height:1.5;
  max-width:720px;
  margin:0 auto;
  padding:8px;
  box-sizing:border-box;
}
.nfc-tool *,.nfc-tool *::before,.nfc-tool *::after{box-sizing:border-box;}
.nfc-tool h1{font-size:clamp(20px,5vw,28px);line-height:1.2;margin:.2em 0 .1em;color:var(--nfc-brand-dark);}
.nfc-tool h2{font-size:clamp(17px,3.5vw,20px);margin:0 0 .4em;color:var(--nfc-brand-dark);}
.nfc-intro{font-size:clamp(15px,2.6vw,16px);color:var(--nfc-ink-soft);margin:.2em 0 1em;}
.nfc-card{background:var(--nfc-surface);border:1px solid var(--nfc-line);border-radius:var(--nfc-radius);padding:16px;margin:0 0 16px;}
.nfc-field{margin:0 0 16px;}
.nfc-field:last-child{margin-bottom:0;}
.nfc-label{display:block;font-weight:600;font-size:16px;margin:0 0 6px;color:var(--nfc-ink);}
.nfc-help{font-size:14px;color:var(--nfc-ink-soft);margin:4px 0 0;}
.nfc-row{display:flex;gap:8px;}
.nfc-row .nfc-grow{flex:1 1 auto;}
.nfc-row .nfc-shrink{flex:0 0 38%;max-width:170px;}
.nfc-tool select,.nfc-tool input[type="number"],.nfc-tool input[type="text"],.nfc-tool input[type="email"],.nfc-tool input[type="tel"],.nfc-tool textarea{
  width:100%;font-size:16px;min-height:48px;padding:10px 12px;
  border:1px solid var(--nfc-line);border-radius:10px;background:#fff;color:var(--nfc-ink);
  -webkit-appearance:none;appearance:none;font-family:inherit;
}.nfc-tool .iti{display:block;width:100%}
.nfc-tool textarea{min-height:84px;}
.nfc-tool select:focus,.nfc-tool input:focus,.nfc-tool textarea:focus,.nfc-seg button:focus-visible,.nfc-btn:focus-visible,.nfc-tool input[type="range"]:focus-visible{
  outline:3px solid var(--nfc-focus);outline-offset:2px;
}
.nfc-seg{display:flex;gap:8px;flex-wrap:wrap;}
.nfc-seg button{
  flex:1 1 30%;min-width:96px;min-height:48px;font-size:15px;font-weight:600;cursor:pointer;
  border:1px solid var(--nfc-line);border-radius:10px;background:#fff;color:var(--nfc-ink-soft);
}
.nfc-seg button[aria-pressed="true"]{background:var(--nfc-brand);border-color:var(--nfc-brand);color:#fff;}
.nfc-slider-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:4px 8px;}
.nfc-slider-val{font-weight:700;color:var(--nfc-brand-dark);font-size:16px;}
.nfc-tool input[type="range"]{width:100%;height:44px;-webkit-appearance:none;appearance:none;background:transparent;cursor:pointer;}
.nfc-tool input[type="range"]::-webkit-slider-runnable-track{height:8px;border-radius:6px;background:var(--nfc-line);}
.nfc-tool input[type="range"]::-moz-range-track{height:8px;border-radius:6px;background:var(--nfc-line);}
.nfc-tool input[type="range"]::-webkit-slider-thumb{-webkit-appearance:none;appearance:none;width:28px;height:28px;border-radius:50%;background:var(--nfc-brand);margin-top:-10px;border:3px solid #fff;box-shadow:0 0 0 1px var(--nfc-brand);}
.nfc-tool input[type="range"]::-moz-range-thumb{width:28px;height:28px;border-radius:50%;background:var(--nfc-brand);border:3px solid #fff;}
.nfc-species{display:flex;gap:14px;align-items:center;}
.nfc-species-imgwrap{flex:0 0 84px;width:84px;height:84px;border-radius:10px;overflow:hidden;background:var(--nfc-brand-dark);position:relative;}
.nfc-species-imgwrap img{width:100%;height:100%;object-fit:cover;display:block;}
.nfc-species-svg{width:100%;height:100%;display:block;}
.nfc-species-meta h2{margin:0 0 4px;font-size:16px;}
.nfc-conf{display:inline-block;font-size:12px;font-weight:700;padding:2px 8px;border-radius:999px;background:rgba(16,185,129,.12);color:var(--nfc-brand-dark);}
.nfc-species-meta h2 em{font-style:italic;}
.nfc-result{background:var(--nfc-result);color:#fff;border-radius:var(--nfc-radius);padding:18px;}
.nfc-result .nfc-r-amt{font-size:clamp(22px,6.4vw,34px);font-weight:700;line-height:1.15;margin:0 0 4px;}
.nfc-result .nfc-r-sub{font-size:15px;opacity:.95;margin:0 0 14px;}
.nfc-result .nfc-r-line{font-size:15px;margin:8px 0;}
.nfc-result .nfc-r-line strong{font-weight:700;}
.nfc-result .nfc-r-cost{font-size:clamp(18px,4.5vw,22px);font-weight:700;margin-top:12px;padding-top:12px;border-top:1px solid rgba(255,255,255,.25);}
.nfc-viz{margin:14px 0 4px;}
.nfc-viz .nfc-viz-row{margin:8px 0;}
.nfc-viz .nfc-viz-head{display:flex;justify-content:space-between;font-size:13px;margin:0 0 3px;opacity:.95;}
.nfc-viz .nfc-bar{height:16px;background:rgba(255,255,255,.18);border-radius:8px;overflow:hidden;}
.nfc-viz .nfc-bar-fill{height:100%;border-radius:8px;background:var(--nfc-accent);transition:width .35s ease;}
.nfc-viz .nfc-bar-fill.alt{background:rgba(255,255,255,.45);}
.nfc-btnrow{display:flex;flex-direction:column;gap:10px;margin:16px 0 8px;}
.nfc-btn{display:inline-flex;align-items:center;justify-content:center;text-align:center;
  min-height:50px;padding:12px 16px;font-size:16px;font-weight:700;border-radius:10px;cursor:pointer;
  text-decoration:none;border:2px solid transparent;width:100%;font-family:inherit;}
.nfc-btn-primary{background:var(--nfc-accent);color:#fff;border-color:var(--nfc-accent);}
.nfc-btn-primary:hover{background:var(--nfc-brand);}
.nfc-btn-secondary{background:#fff;color:var(--nfc-brand-dark);border-color:var(--nfc-brand);}
.nfc-acc{border:1px solid var(--nfc-line);border-radius:10px;margin:0 0 12px;background:#fff;overflow:hidden;}
.nfc-acc>summary{cursor:pointer;font-weight:600;font-size:15px;padding:14px 16px;list-style:none;color:var(--nfc-brand-dark);}
.nfc-acc>summary::-webkit-details-marker{display:none;}
.nfc-acc>summary::after{content:"+";float:right;font-weight:700;}
.nfc-acc[open]>summary::after{content:"\\2212";}
.nfc-acc .nfc-acc-body{padding:0 16px 16px;font-size:15px;color:var(--nfc-ink-soft);}
.nfc-acc .nfc-acc-body p{margin:.5em 0;}
.nfc-acc .nfc-acc-body ul{margin:.5em 0;padding-left:1.2em;}
.nfc-acc .nfc-acc-body li{margin:.35em 0;}
.nfc-spec-note{background:var(--nfc-surface);border-left:3px solid var(--nfc-brand);padding:8px 12px;border-radius:6px;margin:.6em 0;font-size:14px;}
.nfc-form-grid{display:grid;grid-template-columns:1fr;gap:12px;}
.nfc-honey{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden;}
.nfc-form-msg{font-size:14px;margin:8px 0 0;min-height:18px;}
.nfc-form-msg.err{color:#b22020;}
.nfc-form-msg.ok{color:var(--nfc-brand-dark);}
.nfc-related{font-size:15px;}
.nfc-related a{color:var(--nfc-brand);font-weight:600;}
.nfc-faq h3{font-size:15px;margin:.8em 0 .2em;color:var(--nfc-brand-dark);}
.nfc-faq p{font-size:14px;color:var(--nfc-ink-soft);margin:.2em 0 .6em;}
.nfc-disclaimer{font-size:13px;color:var(--nfc-ink-soft);border-top:1px solid var(--nfc-line);padding-top:12px;margin-top:8px;}
.nfc-vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);}
@media(min-width:560px){ .nfc-form-grid{grid-template-columns:1fr 1fr;} .nfc-form-grid .nfc-span2{grid-column:1 / -1;} }
@media(min-width:640px){ .nfc-btnrow{flex-direction:row;} .nfc-tool{padding:16px;} }
/* ===== END EMBED (styles) ===== */`;CSLOC.lang==="ms"?(function(){var HTML=`<div class="nfc-tool" id="nfcTool">

  <div class="nfc-card">
    <div class="nfc-field">
      <label class="nfc-label" for="nfcArea">Keluasan ladang</label>
      <div class="nfc-row">
        <span class="nfc-grow"><input type="number" id="nfcArea" min="0" step="any" inputmode="decimal" value="10" aria-label="Nilai keluasan ladang"></span>
        <span class="nfc-shrink">
          <label class="nfc-vh" for="nfcUnit">Unit keluasan</label>
          <select id="nfcUnit"><option value="ha">hektar</option><option value="ac">ekar</option></select>
        </span>
      </div>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcCrop">Tanaman utama</label>
      <select id="nfcCrop">
        <option value="oil_palm">Kelapa sawit</option>
        <option value="rubber">Getah</option>
        <option value="durian">Durian</option>
        <option value="coconut">Kelapa</option>
        <option value="cacao">Koko</option>
        <option value="banana">Pisang</option>
        <option value="other">Tanaman tropika lain</option>
      </select>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcSpecies">Spesies atau campuran tanaman penutup bumi</label>
      <select id="nfcSpecies">
        <option value="mpob_mix">Campuran MPOB (PJ + CP + CC)</option>
        <option value="mucuna_bracteata">Mucuna bracteata (MB)</option>
        <option value="pueraria" selected>Pueraria (PJ)</option>
        <option value="calopogonium_mucunoides">Calopogonium mucunoides (CM)</option>
        <option value="centrosema_pubescens">Centrosema pubescens (CP)</option>
        <option value="calopogonium_caeruleum">Calopogonium caeruleum (CC)</option>
      </select>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcRate">Angka nitrogen tahunan yang anda gunakan untuk perancangan (kg N/ha/yr)</label>
      <input type="number" id="nfcRate" min="0" max="400" step="any" inputmode="decimal" value="150" aria-describedby="nfcRateHelp">
      <p class="nfc-help" id="nfcRateHelp">Bagi Pueraria, angka ini bermula pada 150, iaitu andaian perancangan dan bukan ukuran. Tiada kadar tahunan yang disahkan bagi spesies lain atau campuran, jadi masukkan angka daripada ahli agronomi anda atau data tapak anda sendiri. Stok nitrogen biojisim (kg N/ha) bukan kadar tahunan dan tidak diterima di sini.</p>
    </div>

    <div class="nfc-field">
      <span class="nfc-label" id="nfcEstLabel">Tahap penubuhan dan umur dirian</span>
      <div class="nfc-seg" role="group" aria-labelledby="nfcEstLabel" id="nfcEst">
        <button type="button" data-est="partial" aria-pressed="false">Separa, atau matang dan terlindung</button>
        <button type="button" data-est="good" aria-pressed="true">Baik, atau umur pertengahan</button>
        <button type="button" data-est="full" aria-pressed="false">Penuh, atau belum matang</button>
      </div>
      <p class="nfc-help">Dirian yang lebih tua dan terlindung mempunyai litupan tanah yang kurang dan mengikat kurang nitrogen.</p>
    </div>

    <div class="nfc-field">
      <div class="nfc-slider-head">
        <label class="nfc-label" for="nfcRecovery">Kredit nitrogen yang diambil kira</label>
        <span class="nfc-slider-val" id="nfcRecoveryVal">40 peratus</span>
      </div>
      <input type="range" id="nfcRecovery" min="25" max="60" step="5" value="40" aria-describedby="nfcRecoveryHelp">
      <p class="nfc-help" id="nfcRecoveryHelp">Bahagian nitrogen yang diikat yang dikira sebagai nilai pengganti baja. Nilai lalai 40 peratus ialah anggaran perancangan yang konservatif.</p>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcPrice">Harga urea anda (setiap guni 50 kg)</label>
      <div class="nfc-row">
        <span class="nfc-shrink">
          <label class="nfc-vh" for="nfcCurrency">Mata wang</label>
          <select id="nfcCurrency">
            <option value="MYR">MYR (Ringgit Malaysia)</option>
            <option value="PHP">PHP (Peso Filipina)</option>
            <option value="IDR">IDR (Rupiah Indonesia)</option>
            <option value="THB">THB (Baht Thailand)</option>
            <option value="VND">VND (Dong Vietnam)</option>
            <option value="INR">INR (Rupee India)</option>
            <option value="SGD">SGD (Dolar Singapura)</option>
            <option value="USD">USD (Dolar AS)</option>
            <option value="EUR">EUR (Euro)</option>
          </select>
        </span>
        <span class="nfc-grow"><input type="number" id="nfcPrice" min="0" step="any" inputmode="decimal" value="130" aria-label="Harga urea setiap guni 50 kg"></span>
      </div>
      <p class="nfc-help">Masukkan kos urea anda sendiri. Ini ialah harga input anda, bukan harga produk Chemiseed.</p>
    </div>
  </div>

  <div class="nfc-card nfc-species" id="nfcSpeciesCard">
    <div class="nfc-species-imgwrap" id="nfcSpeciesImgWrap"></div>
    <div class="nfc-species-meta">
      <h2 id="nfcSpeciesName">Pueraria (PJ)</h2>
      <span class="nfc-conf" id="nfcSpeciesConf"></span>
    </div>
  </div>

  <div class="nfc-result" id="nfcResult" aria-live="polite">
    <p class="nfc-r-amt" id="nfcRGross">Masukkan butiran anda</p>
    <p class="nfc-r-sub" id="nfcRGrossSub"></p>

    <div class="nfc-viz" id="nfcViz" hidden>
      <div class="nfc-viz-row">
        <div class="nfc-viz-head"><span>Nitrogen yang disumbangkan</span><span id="nfcVizGrossVal"></span></div>
        <div class="nfc-bar"><div class="nfc-bar-fill alt" id="nfcVizGrossBar" style="width:100%"></div></div>
      </div>
      <div class="nfc-viz-row">
        <div class="nfc-viz-head"><span>Dikira sebagai kredit baja</span><span id="nfcVizCreditVal"></span></div>
        <div class="nfc-bar"><div class="nfc-bar-fill" id="nfcVizCreditBar" style="width:40%"></div></div>
      </div>
    </div>

    <p class="nfc-r-line" id="nfcRCredit"></p>
    <p class="nfc-r-cost" id="nfcRCost"></p>
  </div>

  <div class="nfc-btnrow">
    <a class="nfc-btn nfc-btn-primary" id="nfcWa" href="#" target="_blank" rel="noopener">Dapatkan sebut harga benih tanaman penutup bumi</a>
    <button class="nfc-btn nfc-btn-secondary" id="nfcCopy" type="button">Salin keputusan ini</button>
  </div>

  <details class="nfc-acc" id="nfcAccProspect">
    <summary>Minta maklumat lanjut daripada pasukan kami</summary>
    <div class="nfc-acc-body">
      <p>Hantar butiran anda bersama keputusan anda dan kami akan menghubungi anda semula dengan cadangan dan sebut harga. Input anda di atas disertakan secara automatik.</p>
      <form id="nfcForm" novalidate>
        <div class="nfc-form-grid">
          <div>
            <label class="nfc-label" for="nfcLeadName">Nama</label>
            <input type="text" id="nfcLeadName" autocomplete="name" required>
          </div>
          <div>
            <label class="nfc-label" for="nfcLeadCompany">Syarikat</label>
            <input type="text" id="nfcLeadCompany" autocomplete="organization">
          </div>
          <div>
            <label class="nfc-label" for="nfcLeadEmail">E-mel</label>
            <input type="email" id="nfcLeadEmail" autocomplete="email" required>
          </div><div><label class="nfc-label" for="nfcLeadPhone">Telefon atau WhatsApp</label><input type="tel" id="nfcLeadPhone" autocomplete="tel" required></div>
          <div>
            <label class="nfc-label" for="nfcLeadCountry">Negara</label>
            <input type="text" id="nfcLeadCountry" autocomplete="country-name">
          </div>
          <div class="nfc-span2">
            <label class="nfc-label" for="nfcLeadMsg">Mesej (pilihan)</label>
            <textarea id="nfcLeadMsg" placeholder="Ceritakan tentang ladang anda atau apa yang anda perlukan."></textarea>
          </div>
          <div class="nfc-honey" aria-hidden="true">
            <label for="nfcLeadUrl">Jangan isi medan ini</label>
            <input type="text" id="nfcLeadUrl" tabindex="-1" autocomplete="off">
          </div>
        </div>
        <div class="nfc-btnrow">
          <button class="nfc-btn nfc-btn-primary" type="button" id="nfcLeadWa">Hantar melalui WhatsApp</button>
          <button class="nfc-btn nfc-btn-secondary" type="button" id="nfcLeadEmailBtn">Hantar melalui e-mel</button>
        </div>
        <p class="nfc-form-msg" id="nfcFormMsg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </details>

  <details class="nfc-acc" id="nfcAccAssume">
    <summary>Andaian bagi spesies yang anda pilih</summary>
    <div class="nfc-acc-body" id="nfcAssumeBody"></div>
  </details>

  <details class="nfc-acc" id="nfcAccMethod">
    <summary>Cara pengiraan dibuat, dan istilah nitrogen di sebaliknya</summary>
    <div class="nfc-acc-body">
      <p>Pengiraan dibuat dalam lima langkah:</p>
      <ul>
        <li>Nitrogen yang disumbangkan = angka nitrogen tahunan yang anda gunakan untuk perancangan (kg N/ha/yr) x faktor penubuhan x keluasan.</li>
        <li>Kredit nitrogen = nitrogen yang disumbangkan x faktor perolehan semula yang anda tetapkan.</li>
        <li>Bersamaan urea = kredit nitrogen / 0.46 (urea mengandungi kira-kira 46 peratus nitrogen).</li>
        <li>Guni = kilogram bersamaan urea / 50 (guni 50 kg).</li>
        <li>Kos yang diimbangi = guni x harga urea anda.</li>
      </ul>
      <p>Mengapa faktor perolehan semula: hanya sebahagian daripada nitrogen yang diikat oleh kekacang sampai kepada tanaman pokok dalam satu musim. Sebahagiannya tersimpan dalam bahan organik tanah, sebahagian lagi hilang melalui larut lesap atau pemeruapan. Perolehan semula pada musim pertama selalunya hanya 10 hingga 30 peratus, dan kitar semula berbilang musim yang diurus berada dalam julat 0.2 hingga 0.6, jadi alat ini mengira bahagian yang konservatif dan tidak menganggap urea boleh diganti satu dengan satu.</p>
      <p>Empat istilah nitrogen diasingkan, kerana mencampuradukkannya ialah kesilapan yang paling biasa:</p>
      <ul>
        <li>Peratus Ndfa: bahagian nitrogen tumbuhan yang diperoleh daripada udara. Ia peratusan, bukan jumlah sehektar.</li>
        <li>Input nitrogen tahunan melalui pengikatan: kilogram yang diikat sehektar setahun. Inilah satu-satunya angka yang digunakan untuk penjimatan.</li>
        <li>Jumlah nitrogen biojisim: nitrogen yang tersimpan dalam keseluruhan tumbuhan pada satu-satu masa. Ia stok, biasanya lebih besar, dan bukan kadar tahunan. Kalkulator tidak sekali-kali menerima stok (kg N/ha) sebagai angka tahunan (kg N/ha/yr).</li>
        <li>Nitrogen yang dipindahkan kepada tanaman: pecahan yang benar-benar diserap oleh pokok dalam satu musim.</li>
      </ul>
      <p>Nitrat tanah penting: kekacang mengikat kurang nitrogen di tanah yang kaya nitrogen, kerana ia menyerap nitrogen tanah yang lebih murah dan tidak mengikatnya. Sebagai konteks, kelapa sawit belum matang biasanya menerima kira-kira 48 hingga 90 kg nitrogen mineral sehektar setahun, dan ini menetapkan had realistik bagi apa yang boleh diimbangi oleh tanaman penutup bumi.</p>
      <p>Sumber termasuk MPOB Oil Palm Bulletin 60 (Mucuna, pencairan isotop 15N), Pipai et al. 2023 (Plant and Soil), dan Clermont-Dauphin et al. 2016 (Pueraria dalam getah).</p>
    </div>
  </details>

  <div class="nfc-card nfc-related">
    <h2>Benih tanaman penutup bumi</h2>
    <p id="nfcRelated">Teroka <a class="nfc-link-all" href="#">semua benih tanaman penutup bumi</a> atau lihat <a class="nfc-link-species" href="#">spesies yang anda pilih</a>. Untuk penubuhan yang lebih cepat, gandingkan dengan <a class="nfc-link-activator" href="#">Seed Activator</a>.</p>
  </div>

  <div class="nfc-card nfc-faq">
    <h2>Soalan lazim</h2>
    <h3>Berapa banyak nitrogen yang diikat oleh Mucuna bracteata di bawah kelapa sawit?</h3>
    <p>Satu kajian pencairan isotop 15N di bawah kelapa sawit berumur tiga tahun pada tanah siri Jawa di Malaysia mendapati Mucuna bracteata memperoleh 67 hingga 84 peratus nitrogennya daripada udara (Cheah, Zaharah dan Aminuddin, 2010). Tiada kadar pengikatan tahunan rutin tunggal yang dinyatakan baginya, jadi kalkulator meminta angka tahunan yang anda gunakan untuk perancangan.</p>
    <h3>Bolehkah tanaman penutup bumi kekacang menggantikan baja urea?</h3>
    <p>Ia mengimbangi sebahagian yang bermakna dan bukan menggantikannya sepenuhnya. Hanya sebahagian daripada nitrogen yang diikat sampai kepada tanaman dalam satu musim, sebab itulah alat ini menggunakan faktor perolehan semula yang konservatif dan melaporkan potensi kredit bersamaan urea, bukan penggantian yang dijamin.</p>
    <h3>Mengapakah nitrogen biojisim berbeza daripada pengikatan nitrogen tahunan?</h3>
    <p>Nitrogen biojisim ialah jumlah yang tersimpan dalam tumbuhan pada satu-satu masa, terkumpul sepanjang beberapa musim dan termasuk nitrogen yang berasal dari tanah. Pengikatan tahunan ialah nitrogen baharu dari atmosfera yang ditambah setiap tahun. Hanya angka tahunan yang patut digunakan untuk anggaran penjimatan baja.</p>
    <h3>Tanaman penutup bumi manakah yang mengikat nitrogen paling banyak?</h3>
    <p>Angka yang diterbitkan mengukur perkara yang berbeza dan tidak boleh disusun mengikut kedudukan. Bagi Pueraria, sehingga 250 kg N sehektar setahun terkumpul dalam biojisim atas tanah dalam satu percubaan di bawah getah muda di timur laut Thailand (Clermont-Dauphin et al. 2016). Bagi Mucuna bracteata, bahagian nitrogennya yang diperoleh daripada udara ialah 67 hingga 84 peratus. Bagi Calopogonium mucunoides dan Centrosema pubescens, tiada angka nitrogen khusus spesies yang disahkan telah diterbitkan.</p>
  </div>

  <p class="nfc-disclaimer">Kalkulator ini memberikan anggaran perancangan berdasarkan angka nitrogen tahunan yang anda masukkan dan andaian anda sendiri. Prestasi sebenar di lapangan bergantung pada keadaan tanah, hujan, umur tanaman, pengurusan dan kualiti penubuhan. Gunakannya sebagai saringan dan panduan sebut harga, bukan sebagai pengganti cadangan agronomi khusus untuk tapak anda.</p>

</div>`,LD=[`{
  "@context":"https://schema.org",
  "@type":"WebApplication",
  "name":"Kalkulator Pengikatan Nitrogen dan Kredit Bersamaan Urea",
  "applicationCategory":"BusinessApplication",
  "operatingSystem":"Web",
  "offers":{"@type":"Offer","price":"0","priceCurrency":"MYR"},
  "provider":{"@type":"Organization","name":"Chemiseed Sdn. Bhd.","url":"https://chemiseed.com"},
  "description":"Menganggarkan nitrogen yang mungkin disumbangkan oleh tanaman penutup bumi kekacang tropika berdasarkan angka tahunan yang anda gunakan untuk perancangan, serta kredit bersamaan urea yang konservatif, bagi kelapa sawit, getah dan tanaman tropika lain."
}`,`{
  "@context":"https://schema.org",
  "@type":"HowTo",
  "name":"Cara menganggarkan kredit nitrogen bersamaan urea daripada tanaman penutup bumi kekacang",
  "step":[
    {"@type":"HowToStep","name":"Nitrogen yang disumbangkan","text":"Darabkan angka nitrogen tahunan yang anda gunakan untuk perancangan (kg N sehektar setahun) dengan faktor penubuhan dan dengan keluasan anda dalam hektar. Stok nitrogen biojisim tidak sekali-kali digunakan sebagai angka tahunan."},
    {"@type":"HowToStep","name":"Gunakan faktor perolehan semula","text":"Darabkan nitrogen yang disumbangkan dengan faktor perolehan semula yang konservatif, kerana hanya sebahagian daripada nitrogen yang diikat sampai kepada tanaman dalam satu musim."},
    {"@type":"HowToStep","name":"Tukar kepada urea","text":"Bahagikan kredit nitrogen dengan 0.46, iaitu kandungan nitrogen urea, untuk mendapatkan kilogram bersamaan urea, kemudian bahagikan dengan 50 untuk bilangan guni."},
    {"@type":"HowToStep","name":"Tukar kepada kos","text":"Darabkan bilangan guni bersamaan urea dengan harga urea anda untuk anggaran kos yang diimbangi."}
  ]
}`,`{
  "@context":"https://schema.org",
  "@type":"FAQPage",
  "mainEntity":[
    {"@type":"Question","name":"Berapa banyak nitrogen yang diikat oleh Mucuna bracteata di bawah kelapa sawit?","acceptedAnswer":{"@type":"Answer","text":"Satu kajian pencairan isotop 15N di bawah kelapa sawit berumur tiga tahun pada tanah siri Jawa di Malaysia mendapati Mucuna bracteata memperoleh 67 hingga 84 peratus nitrogennya daripada udara (Cheah, Zaharah dan Aminuddin, 2010). Tiada kadar pengikatan tahunan rutin tunggal yang dinyatakan baginya."}},
    {"@type":"Question","name":"Bolehkah tanaman penutup bumi kekacang menggantikan baja urea?","acceptedAnswer":{"@type":"Answer","text":"Ia mengimbangi sebahagian yang bermakna dan bukan menggantikannya sepenuhnya, kerana hanya sebahagian daripada nitrogen yang diikat sampai kepada tanaman dalam satu musim. Faktor perolehan semula yang konservatif memberikan potensi kredit bersamaan urea, bukan penggantian yang dijamin."}},
    {"@type":"Question","name":"Mengapakah nitrogen biojisim berbeza daripada pengikatan nitrogen tahunan?","acceptedAnswer":{"@type":"Answer","text":"Nitrogen biojisim ialah jumlah yang tersimpan dalam tumbuhan pada satu-satu masa, terkumpul sepanjang beberapa musim dan termasuk nitrogen tanah. Pengikatan tahunan ialah nitrogen baharu dari atmosfera yang ditambah setiap tahun, dan hanya angka tahunan yang patut digunakan untuk anggaran penjimatan baja."}},
    {"@type":"Question","name":"Tanaman penutup bumi manakah yang mengikat nitrogen paling banyak?","acceptedAnswer":{"@type":"Answer","text":"Angka yang diterbitkan mengukur perkara yang berbeza dan tidak boleh disusun mengikut kedudukan: sehingga 250 kg N sehektar setahun terkumpul dalam biojisim atas tanah Pueraria dalam satu percubaan di bawah getah muda di timur laut Thailand (Clermont-Dauphin et al. 2016); 67 hingga 84 peratus nitrogen Mucuna bracteata diperoleh daripada udara; bagi Calopogonium mucunoides dan Centrosema pubescens, tiada angka nitrogen khusus spesies yang disahkan telah diterbitkan."}}
  ]
}`];function boot(){if(!document.getElementById("nfcTool")){var st=document.createElement("style");st.textContent=CSS,document.head.appendChild(st);var host=document.getElementById("nfc-chemiseed-root")||document.body;host.insertAdjacentHTML("beforeend",HTML),LD.forEach(function(j){var s=document.createElement("script");s.type="application/ld+json",s.textContent=j,document.head.appendChild(s)}),(function(){"use strict";var CONFIG={brand:"Chemiseed Sdn. Bhd.",brandShort:"Chemiseed",wa:CSLOC.wa,email:"info@chemiseed.com",base:CSLOC.base,defaultCurrency:"MYR",allowedHosts:["chemiseed.com","kudzuseeds.com"],links:{all:"/collections/cover-crop-seeds",activator:"/products/seed-activator",mucuna_bracteata:"/products/mucuna-bracteata-mb",pueraria:"/products/pueraria-javanica-pj",calopogonium_mucunoides:"/products/calopogonium-mucunoides-cm",centrosema_pubescens:"/products/centrosema-pubescens-cp",calopogonium_caeruleum:"/products/calopogonium-caeruleum-cc",mpob_mix:"/collections/cover-crop-seeds"},images:{mpob_mix:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-pueraria-javanica-pj-7206742.jpg?v=1752388976",mucuna_bracteata:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-mucuna-bracteata-mb-3116690.jpg?v=1752388976",pueraria:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-pueraria-javanica-pj-7206742.jpg?v=1752388976",calopogonium_mucunoides:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-calopogonium-mucunoides-cm-1387940.jpg?v=1752388976",centrosema_pubescens:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-centrosema-pubescens-cp-1400424.jpg?v=1752388977",calopogonium_caeruleum:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-calopogonium-caeruleum-cc-9923214.jpg?v=1752388977"}};(function(){var host2=(location.hostname||"").replace(/^www\./,"").toLowerCase(),preview=location.protocol==="file:"||host2==="localhost"||host2==="127.0.0.1"||host2==="",ok=preview||CONFIG.allowedHosts.some(function(d){return host2===d||host2.endsWith("."+d)});if(!ok){var t=document.getElementById("nfcTool");throw t&&(t.innerHTML='<div class="nfc-card"><h2>Tool unavailable</h2><p>This calculator is licensed for use on the official Chemiseed Sdn. Bhd. and Kudzu Seeds Trading websites.</p></div>'),new Error("nfc: host not permitted")}})();var UNIT_RATE="kg N/ha/yr",UNIT_STOCK="kg N/ha",SPECIES={mpob_mix:{label:"Campuran MPOB (PJ + CP + CC)",confidence:"Tiada angka yang disahkan bagi campuran ini",measured:null,planning:null,ndfa:null,stock:null,note:"Tiada angka nitrogen yang disahkan bagi campuran ini, dan sumbangan di lapangan bukan purata nisbah benih. Masukkan angka tahunan yang anda gunakan untuk perancangan."},mucuna_bracteata:{label:"Mucuna bracteata (MB)",confidence:"Ndfa diukur; tiada kadar tahunan",measured:null,planning:null,ndfa:{v:[67,84],basis:"pencairan isotop 15N di bawah kelapa sawit berumur tiga tahun, tanah siri Jawa, Malaysia (Cheah, Zaharah dan Aminuddin 2010, Oil Palm Bulletin 60)"},stock:null,note:"Tiada kadar pengikatan tahunan rutin tunggal yang dinyatakan bagi Mucuna bracteata. Masukkan angka daripada ahli agronomi anda atau data tapak anda sendiri."},pueraria:{label:"Pueraria (PJ)",confidence:"Satu percubaan yang diukur",measured:{v:250,unit:UNIT_RATE,basis:"sehingga 250 kg N/ha/yr terkumpul dalam biojisim atas tanah dalam satu percubaan di bawah getah muda di timur laut Thailand, 85 hingga 93 peratus daripada pengikatan (Clermont-Dauphin et al. 2016). Jangkakan angka yang lebih rendah di bawah kanopi yang semakin tertutup atau di tanah yang mudah kemarau."},planning:{v:150,unit:UNIT_RATE},ndfa:{v:[85,93],basis:"percubaan yang sama"},stock:null,note:"Angka 150 yang diisi awal untuk Pueraria ialah andaian perancangan, bukan nilai yang diukur. Gantikan dengan angka anda sendiri jika ada."},calopogonium_mucunoides:{label:"Calopogonium mucunoides (CM)",confidence:"Tiada kadar tahunan yang disahkan",measured:null,planning:null,ndfa:null,stock:null,note:"Tiada kadar pengikatan tahunan yang disahkan bagi Calopogonium mucunoides. Masukkan angka daripada ahli agronomi anda atau data tapak anda sendiri."},centrosema_pubescens:{label:"Centrosema pubescens (CP)",confidence:"Tiada kadar tahunan yang disahkan",measured:null,planning:null,ndfa:null,stock:null,note:"Tiada kadar pengikatan tahunan yang disahkan bagi Centrosema pubescens. Masukkan angka daripada ahli agronomi anda atau data tapak anda sendiri."},calopogonium_caeruleum:{label:"Calopogonium caeruleum (CC)",confidence:"Tiada kadar tahunan yang disahkan",measured:null,planning:null,ndfa:{v:[28,75],basis:"satu tinjauan ladang kelapa sawit di Papua New Guinea (Pipai et al. 2023, Plant and Soil 491)"},stock:null,note:"Buat masa ini, tiada kadar pengikatan tahunan khusus spesies yang diterbitkan daripada bukti yang disahkan. Masukkan angka daripada ahli agronomi anda atau data tapak anda sendiri."}};function annualFrom(rec){if(!rec)return null;if(rec.unit!==UNIT_RATE)throw new Error("nfc: a "+rec.unit+" value cannot populate a field expecting "+UNIT_RATE);return rec.v}Object.keys(SPECIES).forEach(function(k){var sp=SPECIES[k];if([sp.measured,sp.planning].forEach(function(r){if(r&&r.unit!==UNIT_RATE)throw new Error("nfc: annual field of "+k+" holds "+r.unit)}),sp.stock&&sp.stock.unit!==UNIT_STOCK)throw new Error("nfc: stock field of "+k+" holds "+sp.stock.unit)});var ESTABLISHMENT={partial:.4,good:.7,full:1},EST_LABEL={partial:"Separa, atau matang dan terlindung",good:"Baik, atau umur pertengahan",full:"Penuh, atau belum matang"},UREA_N=.46,SACK=50,HA_PER_ACRE=.404686,CURRENCY={MYR:{def:130},PHP:{def:1700},IDR:{def:25e4},THB:{def:800},VND:{def:6e5},INR:{def:300},SGD:{def:40},USD:{def:30},EUR:{def:28}},state={area:10,unit:"ha",crop:"oil_palm",species:"pueraria",rate:150,rateTouched:!1,est:"good",recovery:40,currency:CONFIG.defaultCurrency,price:CURRENCY[CONFIG.defaultCurrency].def,priceTouched:!1},$=function(id){return document.getElementById(id)};function nf(n,dp){return new Intl.NumberFormat(CSLOC.nl,{maximumFractionDigits:dp??0}).format(n)}function money(n){var v=Math.round(n);try{return new Intl.NumberFormat(CSLOC.nl,{style:"currency",currency:state.currency,maximumFractionDigits:0}).format(v)}catch{return state.currency+" "+nf(v)}}function areaHa(){var a=parseFloat(state.area);return a>0?state.unit==="ac"?a*HA_PER_ACRE:a:0}function esc(s){return String(s).replace(/[<>&"]/g,function(c){return{"<":"&lt;",">":"&gt;","&":"&amp;",'"':"&quot;"}[c]})}function recoveryLabel(v){return v<=25?"berhati-hati":v>=55?"diurus dengan baik, optimistik":"perancangan konservatif"}function cropLabel(c){var m={oil_palm:"kelapa sawit",rubber:"getah",durian:"durian",coconut:"kelapa",cacao:"koko",banana:"pisang",other:"tanaman tropika"};return m[c]||"tanaman"}function placeholderSvg(label){var initials=label.replace(/[^A-Za-z ]/g,"").split(/\s+/).slice(0,2).map(function(w){return w.charAt(0)}).join("").toUpperCase();return'<svg class="nfc-species-svg" viewBox="0 0 84 84" role="img" aria-label="'+esc(label)+'"><rect width="84" height="84" fill="var(--nfc-brand-dark)"/><path d="M42 20 C56 28 56 48 42 64 C28 48 28 28 42 20 Z" fill="#7ed3a6" opacity="0.9"/><line x1="42" y1="26" x2="42" y2="60" stroke="var(--nfc-brand-dark)" stroke-width="2"/><text x="42" y="79" text-anchor="middle" fill="#cdeadb" font-size="9" font-family="sans-serif">'+esc(initials)+"</text></svg>"}function renderSpeciesImage(){var sp=SPECIES[state.species],wrap=$("nfcSpeciesImgWrap"),url=CONFIG.images[state.species];if(url){var img=new Image;img.alt=sp.label+", benih tanaman penutup bumi",img.loading="lazy",img.onerror=function(){wrap.innerHTML=placeholderSvg(sp.label)},img.src=url,wrap.innerHTML="",wrap.appendChild(img)}else wrap.innerHTML=placeholderSvg(sp.label);$("nfcSpeciesName").innerHTML=state.species==="mpob_mix"?esc(sp.label):"<em>"+esc(sp.label)+"</em>",$("nfcSpeciesConf").textContent=sp.confidence}function compute(){var ha=areaHa();if(ha<=0)return null;var sp=SPECIES[state.species],rate=parseFloat(state.rate);if(!(rate>0))return{needRate:!0};if(sp.stock&&Math.abs(rate-sp.stock.v)<.5)return{stockMisuse:!0};var estF=ESTABLISHMENT[state.est],recF=state.recovery/100,nFixed=rate*estF*ha,nCredit=nFixed*recF,ureaKg=nCredit/UREA_N,sacks=ureaKg/SACK,price=parseFloat(state.price);return price>=0||(price=0),{ha,rate,nFixed,nCredit,ureaKg,sacks,cost:sacks*price}}function computeOk(){var o=compute();return o&&!o.needRate&&!o.stockMisuse?o:null}function isPlanning(){var sp=SPECIES[state.species];return!state.rateTouched&&!!sp.planning&&parseFloat(state.rate)===annualFrom(sp.planning)}function rateLabel(){return isPlanning()?"andaian perancangan, bukan ukuran":"angka anda"}function render(){var sp=SPECIES[state.species];$("nfcRecoveryVal").textContent=state.recovery+" peratus ("+recoveryLabel(state.recovery)+")",$("nfcRecovery").setAttribute("aria-valuetext",state.recovery+" peratus, "+recoveryLabel(state.recovery)),renderSpeciesImage();var o=compute(),gross=$("nfcRGross"),gsub=$("nfcRGrossSub"),credit=$("nfcRCredit"),cost=$("nfcRCost"),viz=$("nfcViz");if(!o){gross.textContent="Masukkan keluasan melebihi sifar",gsub.textContent="",credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}if(o.needRate){gross.textContent="Masukkan angka nitrogen tahunan yang anda gunakan untuk perancangan",gsub.textContent=sp.note,credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}if(o.stockMisuse){gross.textContent="Angka itu ialah stok, bukan kadar tahunan",gsub.textContent="Kira-kira "+sp.stock.v+" kg N/ha ialah nitrogen biojisim yang dilaporkan bagi spesies ini. Kalkulator tidak menggunakan stok sebagai angka tahunan, jadi masukkan angka tahunan dalam kg N/ha/yr.",credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}var areaTxt=nf(state.area)+" "+(state.unit==="ac"?"ekar":"ha");gross.textContent="Kira-kira "+nf(o.nFixed)+" kg N disumbangkan setahun",gsub.textContent="untuk "+areaTxt+" "+cropLabel(state.crop)+" dengan "+sp.label+", menggunakan "+nf(o.rate,1)+" kg N/ha/yr ("+rateLabel()+")",credit.innerHTML="<strong>Potensi kredit bersamaan urea:</strong> kira-kira "+nf(o.sacks,1)+" guni ("+nf(o.ureaKg)+" kg urea) setahun, pada faktor perolehan semula "+state.recovery+" peratus.",cost.textContent="Anggaran kos urea yang diimbangi: kira-kira "+money(o.cost)+" setahun (pada harga anda)",viz.hidden=!1,$("nfcVizGrossVal").textContent=nf(o.nFixed)+" kg N",$("nfcVizCreditVal").textContent=nf(o.nCredit)+" kg N",$("nfcVizCreditBar").style.width=state.recovery+"%",updateWa(o),renderAssumptions()}function renderAssumptions(){var sp=SPECIES[state.species],r=parseFloat(state.rate),h=[];h.push("<div class='nfc-spec-note'><strong>"+esc(sp.label)+"</strong> &middot; <span class='nfc-conf'>"+esc(sp.confidence)+"</span></div>"),h.push("<p>Angka tahunan yang digunakan: <strong>"+(r>0?nf(r,1)+" "+UNIT_RATE:"belum dimasukkan")+"</strong>"+(r>0?" ("+rateLabel()+")":"")+".</p>"),h.push("<p>Angka tahunan yang diukur: "+(sp.measured?esc(sp.measured.basis):"tiada yang disahkan bagi pilihan ini.")+"</p>"),h.push("<p>Bahagian nitrogen daripada pengikatan (Ndfa, sebagai konteks sahaja, tidak digunakan dalam pengiraan): "+(sp.ndfa?sp.ndfa.v[0]+" hingga "+sp.ndfa.v[1]+" peratus, "+esc(sp.ndfa.basis)+".":"belum ditentukan.")+"</p>"),h.push("<p>Stok nitrogen biojisim: "+(sp.stock?"kira-kira "+sp.stock.v+" "+sp.stock.unit+", "+esc(sp.stock.basis)+". Stok bukan kadar tahunan dan tidak sekali-kali digunakan sebagai kadar tahunan di sini.":"belum ditentukan.")+"</p>"),h.push("<p>"+esc(sp.note)+"</p>"),h.push("<p>Faktor penubuhan yang digunakan: <strong>"+ESTABLISHMENT[state.est]+"</strong> ("+EST_LABEL[state.est]+"). Faktor perolehan semula: <strong>"+state.recovery+" peratus</strong> ("+recoveryLabel(state.recovery)+").</p>"),$("nfcAssumeBody").innerHTML=h.join("")}function resultLines(o){return"Tanaman: "+cropLabel(state.crop)+`
Keluasan: `+nf(state.area)+" "+(state.unit==="ac"?"ekar":"ha")+`
Tanaman penutup bumi: `+SPECIES[state.species].label+`
Angka tahunan yang digunakan: `+nf(o.rate,1)+" kg N/ha/yr ("+rateLabel()+`)
Penubuhan: `+EST_LABEL[state.est]+", perolehan semula "+state.recovery+` peratus
Nitrogen yang disumbangkan: kira-kira `+nf(o.nFixed)+` kg N/tahun
Potensi kredit bersamaan urea: kira-kira `+nf(o.sacks,1)+" guni ("+nf(o.ureaKg)+` kg urea)/tahun
Anggaran kos urea yang diimbangi: kira-kira `+money(o.cost)+"/tahun"}function updateWa(o){var msg=o?"Hai "+CONFIG.brandShort+`, saya telah menggunakan Kalkulator Pengikatan Nitrogen anda.
`+resultLines(o)+`
Sila cadangkan pelan benih tanaman penutup bumi dan berikan sebut harga.`:"Hai "+CONFIG.brandShort+", saya ingin mendapatkan sebut harga benih tanaman penutup bumi.";$("nfcWa").setAttribute("href","https://wa.me/"+CONFIG.wa+"?text="+encodeURIComponent(msg)+"&utm_source=tool&utm_medium=calculator&utm_campaign=nitrogen_calculator")}function copyResult(){var o=computeOk(),text=o?`Anggaran pengikatan nitrogen
`+resultLines(o):"Anggaran pengikatan nitrogen: masukkan butiran anda dalam kalkulator.";navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(text).then(flash,fallback.bind(null,text)):fallback(text),pushEvent("tool_copy_result")}function flash(){var b=$("nfcCopy"),t=b.textContent;b.textContent="Disalin",setTimeout(function(){b.textContent=t},1400)}function fallback(text){try{var ta=document.createElement("textarea");ta.value=text,document.body.appendChild(ta),ta.select(),document.execCommand("copy"),document.body.removeChild(ta),flash()}catch{}}function leadValid(){if($("nfcLeadUrl").value)return!1;var name=$("nfcLeadName").value.trim(),email=$("nfcLeadEmail").value.trim(),phone,okEmail=/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);return name?okEmail?(phone=(function(){var el=$("nfcLeadPhone"),raw=el?el.value.trim():"",iti=el&&window.intlTelInput&&window.intlTelInput.getInstance?window.intlTelInput.getInstance(el):null,ok=null,full="",cd=null;if(iti)try{ok=iti.isValidNumber(),full=iti.getNumber()||"",cd=iti.getSelectedCountryData()}catch{}return ok!==!0&&ok!==!1&&(ok=/^[+]?[0-9][0-9 ().-]{6,18}$/.test(raw)),full||(full=(cd&&cd.dialCode&&raw.charAt(0)!=="+"?"+"+cd.dialCode+" ":"")+raw),raw&&ok?full:""})())?{name,email,phone}:(formMsg("Sila masukkan nombor telefon yang sah dan pilih kod negara anda.",!0),!1):(formMsg("Sila masukkan alamat e-mel yang sah.",!0),!1):(formMsg("Sila masukkan nama anda.",!0),!1)}function formMsg(t,err){var el=$("nfcFormMsg");el.textContent=t,el.className="nfc-form-msg "+(err?"err":"ok")}function leadText(lead){var o=computeOk(),s="Nama: "+lead.name+`
Syarikat: `+($("nfcLeadCompany").value.trim()||"-")+`
E-mel: `+lead.email+`
Telefon atau WhatsApp: `+lead.phone+`
Negara: `+($("nfcLeadCountry").value.trim()||"-")+`
Mesej: `+($("nfcLeadMsg").value.trim()||"-")+`
`;return o&&(s+=`
Keputusan kalkulator
`+resultLines(o)),s}function leadWhatsApp(){var lead=leadValid();if(lead){var msg="Hai "+CONFIG.brandShort+`, saya ingin mendapatkan maklumat lanjut.

`+leadText(lead);window.open("https://wa.me/"+CONFIG.wa+"?text="+encodeURIComponent(msg)+"&utm_source=tool&utm_medium=calculator&utm_campaign=nitrogen_lead","_blank","noopener"),formMsg("Membuka WhatsApp dengan butiran anda.",!1),pushEvent("tool_lead_whatsapp")}}function leadEmail(){var lead=leadValid();if(lead){var subject="Pertanyaan tanaman penutup bumi daripada "+lead.name,body="Hai "+CONFIG.brandShort+`,

Saya ingin mendapatkan maklumat lanjut.

`+leadText(lead);window.location.href="mailto:"+CONFIG.email+"?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(body),formMsg("Membuka aplikasi e-mel anda dengan butiran anda.",!1),pushEvent("tool_lead_email")}}var started=!1;function pushEvent(name){var payload={event:name,tool_name:"nitrogen_fixation_calculator",crop:state.crop,species:state.species,area_ha:Number(areaHa().toFixed(2)),recovery:state.recovery,rate_source:isPlanning()?"planning_assumption":"user",region:CONFIG.defaultCurrency==="PHP"?"PH":"MY"};window.dataLayer&&window.dataLayer.push&&window.dataLayer.push(payload)}function applyConfig(){for(var names=document.querySelectorAll(".nfc-brandname"),i=0;i<names.length;i++)names[i].textContent=CONFIG.brand;$("nfcCurrency").value=CONFIG.defaultCurrency,state.currency=CONFIG.defaultCurrency,state.priceTouched||(state.price=CURRENCY[CONFIG.defaultCurrency].def,$("nfcPrice").value=state.price),applyLinks()}function applyLinks(){var all=document.querySelector(".nfc-link-all");all&&all.setAttribute("href",CONFIG.base+CONFIG.links.all);var act=document.querySelector(".nfc-link-activator");act&&act.setAttribute("href",CONFIG.base+CONFIG.links.activator);var spLink=document.querySelector(".nfc-link-species");spLink&&spLink.setAttribute("href",CONFIG.base+(CONFIG.links[state.species]||CONFIG.links.all))}var timer=null;function onChange(){state.area=$("nfcArea").value,state.unit=$("nfcUnit").value,state.crop=$("nfcCrop").value,state.species!==$("nfcSpecies").value&&(state.species=$("nfcSpecies").value,state.rate=(function(p){return p??""})(annualFrom(SPECIES[state.species].planning)),state.rateTouched=!1,$("nfcRate").value=state.rate),state.recovery=parseInt($("nfcRecovery").value,10),state.currency=$("nfcCurrency").value,applyLinks(),clearTimeout(timer),timer=setTimeout(function(){render(),pushEvent("tool_calculate")},250)}$("nfcArea").addEventListener("input",onChange),$("nfcRate").addEventListener("input",function(){state.rate=$("nfcRate").value,state.rateTouched=!0,onChange()}),$("nfcUnit").addEventListener("change",onChange),$("nfcCrop").addEventListener("change",onChange),$("nfcSpecies").addEventListener("change",onChange),$("nfcRecovery").addEventListener("input",onChange),$("nfcPrice").addEventListener("input",function(){state.priceTouched=!0,state.price=$("nfcPrice").value,onChange()}),$("nfcCurrency").addEventListener("change",function(){state.currency=$("nfcCurrency").value,state.priceTouched||(state.price=CURRENCY[state.currency].def,$("nfcPrice").value=state.price),onChange()});var estBtns=$("nfcEst").querySelectorAll("button");Array.prototype.forEach.call(estBtns,function(btn){btn.addEventListener("click",function(){Array.prototype.forEach.call(estBtns,function(b){b.setAttribute("aria-pressed","false")}),btn.setAttribute("aria-pressed","true"),state.est=btn.getAttribute("data-est"),onChange()})}),$("nfcCopy").addEventListener("click",copyResult),$("nfcWa").addEventListener("click",function(){pushEvent("tool_whatsapp_click")}),$("nfcLeadWa").addEventListener("click",leadWhatsApp),$("nfcLeadEmailBtn").addEventListener("click",leadEmail),$("nfcAccProspect").addEventListener("toggle",function(){this.open&&pushEvent("tool_lead_open")}),$("nfcAccAssume").addEventListener("toggle",function(){this.open&&pushEvent("tool_assumptions_open")}),$("nfcAccMethod").addEventListener("toggle",function(){this.open&&pushEvent("tool_sources_open")}),applyConfig(),render(),pushEvent("tool_view")})()}}document.readyState!=="loading"?boot():document.addEventListener("DOMContentLoaded",boot)})():CSLOC.lang==="id"?(function(){var HTML=`<div class="nfc-tool" id="nfcTool">

  <div class="nfc-card">
    <div class="nfc-field">
      <label class="nfc-label" for="nfcArea">Luas perkebunan</label>
      <div class="nfc-row">
        <span class="nfc-grow"><input type="number" id="nfcArea" min="0" step="any" inputmode="decimal" value="10" aria-label="Nilai luas perkebunan"></span>
        <span class="nfc-shrink">
          <label class="nfc-vh" for="nfcUnit">Satuan luas</label>
          <select id="nfcUnit"><option value="ha">hektare</option><option value="ac">acre</option></select>
        </span>
      </div>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcCrop">Tanaman utama</label>
      <select id="nfcCrop">
        <option value="oil_palm">Kelapa sawit</option>
        <option value="rubber">Karet</option>
        <option value="durian">Durian</option>
        <option value="coconut">Kelapa</option>
        <option value="cacao">Kakao</option>
        <option value="banana">Pisang</option>
        <option value="other">Tanaman tropis lainnya</option>
      </select>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcSpecies">Spesies atau campuran tanaman penutup tanah</label>
      <select id="nfcSpecies">
        <option value="mpob_mix">Campuran MPOB (PJ + CP + CC)</option>
        <option value="mucuna_bracteata">Mucuna bracteata (MB)</option>
        <option value="pueraria" selected>Pueraria (PJ)</option>
        <option value="calopogonium_mucunoides">Calopogonium mucunoides (CM)</option>
        <option value="centrosema_pubescens">Centrosema pubescens (CP)</option>
        <option value="calopogonium_caeruleum">Calopogonium caeruleum (CC)</option>
      </select>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcRate">Angka nitrogen tahunan yang Anda gunakan dalam perencanaan (kg N/ha/yr)</label>
      <input type="number" id="nfcRate" min="0" max="400" step="any" inputmode="decimal" value="150" aria-describedby="nfcRateHelp">
      <p class="nfc-help" id="nfcRateHelp">Untuk Pueraria, angka ini dimulai dari 150, sebuah asumsi perencanaan, bukan hasil pengukuran. Tidak ada laju tahunan yang terverifikasi untuk spesies lain atau campuran, jadi masukkan angka dari agronom Anda atau dari data lokasi Anda sendiri. Stok nitrogen biomassa (kg N/ha) bukan laju tahunan dan tidak diterima di sini.</p>
    </div>

    <div class="nfc-field">
      <span class="nfc-label" id="nfcEstLabel">Keberhasilan tumbuh dan umur tegakan</span>
      <div class="nfc-seg" role="group" aria-labelledby="nfcEstLabel" id="nfcEst">
        <button type="button" data-est="partial" aria-pressed="false">Sebagian, atau dewasa dan ternaungi</button>
        <button type="button" data-est="good" aria-pressed="true">Baik, atau umur menengah</button>
        <button type="button" data-est="full" aria-pressed="false">Penuh, atau belum menghasilkan</button>
      </div>
      <p class="nfc-help">Tegakan yang lebih tua dan ternaungi memiliki penutupan tanah yang lebih sedikit dan memfiksasi lebih sedikit nitrogen.</p>
    </div>

    <div class="nfc-field">
      <div class="nfc-slider-head">
        <label class="nfc-label" for="nfcRecovery">Kredit nitrogen yang diperhitungkan</label>
        <span class="nfc-slider-val" id="nfcRecoveryVal">40 persen</span>
      </div>
      <input type="range" id="nfcRecovery" min="25" max="60" step="5" value="40" aria-describedby="nfcRecoveryHelp">
      <p class="nfc-help" id="nfcRecoveryHelp">Porsi nitrogen hasil fiksasi yang dihitung sebagai nilai pengganti pupuk. Nilai bawaan 40 persen adalah estimasi perencanaan yang konservatif.</p>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcPrice">Harga urea Anda (per karung 50 kg)</label>
      <div class="nfc-row">
        <span class="nfc-shrink">
          <label class="nfc-vh" for="nfcCurrency">Mata uang</label>
          <select id="nfcCurrency">
            <option value="MYR">MYR (Ringgit Malaysia)</option>
            <option value="PHP">PHP (Peso Filipina)</option>
            <option value="IDR">IDR (Rupiah Indonesia)</option>
            <option value="THB">THB (Baht Thailand)</option>
            <option value="VND">VND (Dong Vietnam)</option>
            <option value="INR">INR (Rupee India)</option>
            <option value="SGD">SGD (Dolar Singapura)</option>
            <option value="USD">USD (Dolar AS)</option>
            <option value="EUR">EUR (Euro)</option>
          </select>
        </span>
        <span class="nfc-grow"><input type="number" id="nfcPrice" min="0" step="any" inputmode="decimal" value="130" aria-label="Harga urea per karung 50 kg"></span>
      </div>
      <p class="nfc-help">Masukkan biaya urea Anda sendiri. Ini adalah harga input Anda, bukan harga produk Chemiseed.</p>
    </div>
  </div>

  <div class="nfc-card nfc-species" id="nfcSpeciesCard">
    <div class="nfc-species-imgwrap" id="nfcSpeciesImgWrap"></div>
    <div class="nfc-species-meta">
      <h2 id="nfcSpeciesName">Pueraria (PJ)</h2>
      <span class="nfc-conf" id="nfcSpeciesConf"></span>
    </div>
  </div>

  <div class="nfc-result" id="nfcResult" aria-live="polite">
    <p class="nfc-r-amt" id="nfcRGross">Masukkan data Anda</p>
    <p class="nfc-r-sub" id="nfcRGrossSub"></p>

    <div class="nfc-viz" id="nfcViz" hidden>
      <div class="nfc-viz-row">
        <div class="nfc-viz-head"><span>Nitrogen yang disumbangkan</span><span id="nfcVizGrossVal"></span></div>
        <div class="nfc-bar"><div class="nfc-bar-fill alt" id="nfcVizGrossBar" style="width:100%"></div></div>
      </div>
      <div class="nfc-viz-row">
        <div class="nfc-viz-head"><span>Dihitung sebagai kredit pupuk</span><span id="nfcVizCreditVal"></span></div>
        <div class="nfc-bar"><div class="nfc-bar-fill" id="nfcVizCreditBar" style="width:40%"></div></div>
      </div>
    </div>

    <p class="nfc-r-line" id="nfcRCredit"></p>
    <p class="nfc-r-cost" id="nfcRCost"></p>
  </div>

  <div class="nfc-btnrow">
    <a class="nfc-btn nfc-btn-primary" id="nfcWa" href="#" target="_blank" rel="noopener">Dapatkan penawaran harga benih tanaman penutup tanah</a>
    <button class="nfc-btn nfc-btn-secondary" id="nfcCopy" type="button">Salin hasil ini</button>
  </div>

  <details class="nfc-acc" id="nfcAccProspect">
    <summary>Minta informasi lebih lanjut dari tim kami</summary>
    <div class="nfc-acc-body">
      <p>Kirimkan data Anda beserta hasil perhitungan, dan kami akan menindaklanjutinya dengan rekomendasi dan penawaran harga. Input Anda di atas disertakan secara otomatis.</p>
      <form id="nfcForm" novalidate>
        <div class="nfc-form-grid">
          <div>
            <label class="nfc-label" for="nfcLeadName">Nama</label>
            <input type="text" id="nfcLeadName" autocomplete="name" required>
          </div>
          <div>
            <label class="nfc-label" for="nfcLeadCompany">Perusahaan</label>
            <input type="text" id="nfcLeadCompany" autocomplete="organization">
          </div>
          <div>
            <label class="nfc-label" for="nfcLeadEmail">Email</label>
            <input type="email" id="nfcLeadEmail" autocomplete="email" required>
          </div><div><label class="nfc-label" for="nfcLeadPhone">Telepon atau WhatsApp</label><input type="tel" id="nfcLeadPhone" autocomplete="tel" required></div>
          <div>
            <label class="nfc-label" for="nfcLeadCountry">Negara</label>
            <input type="text" id="nfcLeadCountry" autocomplete="country-name">
          </div>
          <div class="nfc-span2">
            <label class="nfc-label" for="nfcLeadMsg">Pesan (opsional)</label>
            <textarea id="nfcLeadMsg" placeholder="Ceritakan tentang perkebunan Anda atau apa yang Anda butuhkan."></textarea>
          </div>
          <div class="nfc-honey" aria-hidden="true">
            <label for="nfcLeadUrl">Jangan isi kolom ini</label>
            <input type="text" id="nfcLeadUrl" tabindex="-1" autocomplete="off">
          </div>
        </div>
        <div class="nfc-btnrow">
          <button class="nfc-btn nfc-btn-primary" type="button" id="nfcLeadWa">Kirim melalui WhatsApp</button>
          <button class="nfc-btn nfc-btn-secondary" type="button" id="nfcLeadEmailBtn">Kirim melalui email</button>
        </div>
        <p class="nfc-form-msg" id="nfcFormMsg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </details>

  <details class="nfc-acc" id="nfcAccAssume">
    <summary>Asumsi untuk spesies yang Anda pilih</summary>
    <div class="nfc-acc-body" id="nfcAssumeBody"></div>
  </details>

  <details class="nfc-acc" id="nfcAccMethod">
    <summary>Cara kerja perhitungan, dan istilah nitrogen di baliknya</summary>
    <div class="nfc-acc-body">
      <p>Perhitungan berjalan dalam lima langkah:</p>
      <ul>
        <li>Nitrogen yang disumbangkan = angka nitrogen tahunan yang Anda gunakan dalam perencanaan (kg N/ha/yr) x faktor keberhasilan tumbuh x luas.</li>
        <li>Kredit nitrogen = nitrogen yang disumbangkan x faktor perolehan kembali yang Anda tetapkan.</li>
        <li>Ekuivalen urea = kredit nitrogen / 0,46 (urea mengandung sekitar 46 persen nitrogen).</li>
        <li>Karung = kilogram ekuivalen urea / 50 (karung 50 kg).</li>
        <li>Biaya yang diimbangi = karung x harga urea Anda.</li>
      </ul>
      <p>Mengapa ada faktor perolehan kembali: hanya sebagian nitrogen yang difiksasi legum yang sampai ke tanaman utama dalam satu musim. Sebagian tertahan dalam bahan organik tanah, sebagian hilang melalui pencucian atau penguapan. Perolehan kembali pada musim pertama sering hanya 10 sampai 30 persen, dan daur ulang beberapa musim yang dikelola berada pada kisaran 0,2 sampai 0,6, sehingga alat ini menghitung porsi yang konservatif alih-alih menganggap urea dapat digantikan satu banding satu.</p>
      <p>Empat istilah nitrogen dipisahkan, karena mencampuradukkannya adalah kesalahan yang paling umum:</p>
      <ul>
        <li>Persen Ndfa: porsi nitrogen tanaman yang berasal dari udara. Ini persentase, bukan jumlah per hektare.</li>
        <li>Input nitrogen tahunan melalui fiksasi: kilogram yang difiksasi per hektare per tahun. Hanya angka ini yang digunakan untuk penghematan.</li>
        <li>Total nitrogen biomassa: nitrogen yang tersimpan dalam seluruh tanaman pada satu waktu. Ini stok, biasanya lebih besar, dan bukan laju tahunan. Kalkulator tidak pernah menerima stok (kg N/ha) sebagai angka tahunan (kg N/ha/yr).</li>
        <li>Nitrogen yang berpindah ke tanaman: fraksi yang benar-benar diserap pohon dalam satu musim.</li>
      </ul>
      <p>Nitrat tanah berpengaruh: legum memfiksasi lebih sedikit nitrogen di tanah yang kaya nitrogen, karena legum menyerap nitrogen tanah yang lebih murah alih-alih memfiksasinya. Sebagai gambaran, kelapa sawit belum menghasilkan biasanya menerima sekitar 48 sampai 90 kg nitrogen mineral per hektare per tahun, yang menjadi batas atas realistis bagi apa yang dapat diimbangi oleh tanaman penutup tanah.</p>
      <p>Sumber meliputi MPOB Oil Palm Bulletin 60 (Mucuna, pengenceran isotop 15N), Pipai et al. 2023 (Plant and Soil), dan Clermont-Dauphin et al. 2016 (Pueraria pada karet).</p>
    </div>
  </details>

  <div class="nfc-card nfc-related">
    <h2>Benih tanaman penutup tanah</h2>
    <p id="nfcRelated">Jelajahi <a class="nfc-link-all" href="#">semua benih tanaman penutup tanah</a> atau lihat <a class="nfc-link-species" href="#">spesies yang Anda pilih</a>. Untuk keberhasilan tumbuh yang lebih cepat, padukan dengan <a class="nfc-link-activator" href="#">Seed Activator</a>.</p>
  </div>

  <div class="nfc-card nfc-faq">
    <h2>Pertanyaan umum</h2>
    <h3>Berapa banyak nitrogen yang difiksasi Mucuna bracteata di bawah kelapa sawit?</h3>
    <p>Sebuah studi pengenceran isotop 15N di bawah kelapa sawit berumur tiga tahun pada tanah seri Jawa di Malaysia menemukan bahwa Mucuna bracteata memperoleh 67 sampai 84 persen nitrogennya dari udara (Cheah, Zaharah dan Aminuddin, 2010). Tidak ada satu laju fiksasi tahunan rutin yang dinyatakan untuknya, sehingga kalkulator meminta angka tahunan yang Anda gunakan dalam perencanaan.</p>
    <h3>Dapatkah tanaman penutup tanah legum menggantikan pupuk urea?</h3>
    <p>Tanaman penutup ini mengimbangi sebagian yang berarti, bukan menggantikannya sepenuhnya. Hanya sebagian nitrogen hasil fiksasi yang sampai ke tanaman dalam satu musim, itulah sebabnya alat ini menerapkan faktor perolehan kembali yang konservatif dan melaporkan potensi kredit ekuivalen urea, bukan penggantian yang dijamin.</p>
    <h3>Mengapa nitrogen biomassa berbeda dari fiksasi nitrogen tahunan?</h3>
    <p>Nitrogen biomassa adalah total yang tersimpan dalam tanaman pada satu waktu, terbentuk selama beberapa musim dan termasuk nitrogen yang berasal dari tanah. Fiksasi tahunan adalah nitrogen atmosfer baru yang ditambahkan setiap tahun. Hanya angka tahunan yang semestinya menjadi dasar estimasi penghematan pupuk.</p>
    <h3>Tanaman penutup tanah mana yang memfiksasi nitrogen paling banyak?</h3>
    <p>Angka yang dipublikasikan mengukur hal yang berbeda dan tidak dapat diperingkatkan. Untuk Pueraria, hingga 250 kg N per hektare per tahun terakumulasi dalam biomassa di atas tanah dalam satu uji lapang di bawah karet muda di timur laut Thailand (Clermont-Dauphin et al. 2016). Untuk Mucuna bracteata, porsi nitrogennya yang berasal dari udara adalah 67 sampai 84 persen. Untuk Calopogonium mucunoides dan Centrosema pubescens, belum ada angka nitrogen khusus spesies yang terverifikasi dan dipublikasikan.</p>
  </div>

  <p class="nfc-disclaimer">Kalkulator ini memberikan estimasi perencanaan berdasarkan angka nitrogen tahunan yang Anda masukkan dan asumsi Anda sendiri. Kinerja sebenarnya di lapangan bergantung pada kondisi tanah, curah hujan, umur tanaman, pengelolaan, dan kualitas keberhasilan tumbuh. Gunakan sebagai penyaringan dan panduan penawaran harga, bukan sebagai pengganti rekomendasi agronomi yang spesifik untuk lokasi Anda.</p>

</div>`,LD=[`{
  "@context":"https://schema.org",
  "@type":"WebApplication",
  "name":"Kalkulator Fiksasi Nitrogen dan Kredit Ekuivalen Urea",
  "applicationCategory":"BusinessApplication",
  "operatingSystem":"Web",
  "offers":{"@type":"Offer","price":"0","priceCurrency":"MYR"},
  "provider":{"@type":"Organization","name":"Chemiseed Sdn. Bhd.","url":"https://chemiseed.com"},
  "description":"Memperkirakan nitrogen yang dapat disumbangkan tanaman penutup tanah legum tropis berdasarkan angka tahunan yang Anda gunakan dalam perencanaan, serta kredit ekuivalen urea yang konservatif, untuk kelapa sawit, karet, dan tanaman tropis lainnya."
}`,`{
  "@context":"https://schema.org",
  "@type":"HowTo",
  "name":"Cara memperkirakan kredit nitrogen ekuivalen urea dari tanaman penutup tanah legum",
  "step":[
    {"@type":"HowToStep","name":"Nitrogen yang disumbangkan","text":"Kalikan angka nitrogen tahunan yang Anda gunakan dalam perencanaan (kg N per hektare per tahun) dengan faktor keberhasilan tumbuh dan dengan luas lahan Anda dalam hektare. Stok nitrogen biomassa tidak pernah digunakan sebagai angka tahunan."},
    {"@type":"HowToStep","name":"Terapkan faktor perolehan kembali","text":"Kalikan nitrogen yang disumbangkan dengan faktor perolehan kembali yang konservatif, karena hanya sebagian nitrogen hasil fiksasi yang sampai ke tanaman dalam satu musim."},
    {"@type":"HowToStep","name":"Konversi ke urea","text":"Bagi kredit nitrogen dengan 0,46, yaitu kandungan nitrogen urea, untuk mendapatkan kilogram ekuivalen urea, lalu bagi dengan 50 untuk jumlah karung."},
    {"@type":"HowToStep","name":"Konversi ke biaya","text":"Kalikan jumlah karung ekuivalen urea dengan harga urea Anda untuk estimasi biaya yang diimbangi."}
  ]
}`,`{
  "@context":"https://schema.org",
  "@type":"FAQPage",
  "mainEntity":[
    {"@type":"Question","name":"Berapa banyak nitrogen yang difiksasi Mucuna bracteata di bawah kelapa sawit?","acceptedAnswer":{"@type":"Answer","text":"Sebuah studi pengenceran isotop 15N di bawah kelapa sawit berumur tiga tahun pada tanah seri Jawa di Malaysia menemukan bahwa Mucuna bracteata memperoleh 67 sampai 84 persen nitrogennya dari udara (Cheah, Zaharah dan Aminuddin, 2010). Tidak ada satu laju fiksasi tahunan rutin yang dinyatakan untuknya."}},
    {"@type":"Question","name":"Dapatkah tanaman penutup tanah legum menggantikan pupuk urea?","acceptedAnswer":{"@type":"Answer","text":"Tanaman penutup ini mengimbangi sebagian yang berarti, bukan menggantikannya sepenuhnya, karena hanya sebagian nitrogen hasil fiksasi yang sampai ke tanaman dalam satu musim. Faktor perolehan kembali yang konservatif memberikan potensi kredit ekuivalen urea, bukan penggantian yang dijamin."}},
    {"@type":"Question","name":"Mengapa nitrogen biomassa berbeda dari fiksasi nitrogen tahunan?","acceptedAnswer":{"@type":"Answer","text":"Nitrogen biomassa adalah total yang tersimpan dalam tanaman pada satu waktu, terakumulasi selama beberapa musim dan termasuk nitrogen tanah. Fiksasi tahunan adalah nitrogen atmosfer baru yang ditambahkan setiap tahun, dan hanya angka tahunan yang semestinya menjadi dasar estimasi penghematan pupuk."}},
    {"@type":"Question","name":"Tanaman penutup tanah mana yang memfiksasi nitrogen paling banyak?","acceptedAnswer":{"@type":"Answer","text":"Angka yang dipublikasikan mengukur hal yang berbeda dan tidak dapat diperingkatkan: hingga 250 kg N per hektare per tahun terakumulasi dalam biomassa Pueraria di atas tanah dalam satu uji lapang di bawah karet muda di timur laut Thailand (Clermont-Dauphin et al. 2016); 67 sampai 84 persen nitrogen Mucuna bracteata berasal dari udara; untuk Calopogonium mucunoides dan Centrosema pubescens, belum ada angka nitrogen khusus spesies yang terverifikasi dan dipublikasikan."}}
  ]
}`];function boot(){if(!document.getElementById("nfcTool")){var st=document.createElement("style");st.textContent=CSS,document.head.appendChild(st);var host=document.getElementById("nfc-chemiseed-root")||document.body;host.insertAdjacentHTML("beforeend",HTML),LD.forEach(function(j){var s=document.createElement("script");s.type="application/ld+json",s.textContent=j,document.head.appendChild(s)}),(function(){"use strict";var CONFIG={brand:"Chemiseed Sdn. Bhd.",brandShort:"Chemiseed",wa:CSLOC.wa,email:"info@chemiseed.com",base:CSLOC.base,defaultCurrency:"MYR",allowedHosts:["chemiseed.com","kudzuseeds.com"],links:{all:"/collections/cover-crop-seeds",activator:"/products/seed-activator",mucuna_bracteata:"/products/mucuna-bracteata-mb",pueraria:"/products/pueraria-javanica-pj",calopogonium_mucunoides:"/products/calopogonium-mucunoides-cm",centrosema_pubescens:"/products/centrosema-pubescens-cp",calopogonium_caeruleum:"/products/calopogonium-caeruleum-cc",mpob_mix:"/collections/cover-crop-seeds"},images:{mpob_mix:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-pueraria-javanica-pj-7206742.jpg?v=1752388976",mucuna_bracteata:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-mucuna-bracteata-mb-3116690.jpg?v=1752388976",pueraria:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-pueraria-javanica-pj-7206742.jpg?v=1752388976",calopogonium_mucunoides:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-calopogonium-mucunoides-cm-1387940.jpg?v=1752388976",centrosema_pubescens:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-centrosema-pubescens-cp-1400424.jpg?v=1752388977",calopogonium_caeruleum:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-calopogonium-caeruleum-cc-9923214.jpg?v=1752388977"}};(function(){var host2=(location.hostname||"").replace(/^www\./,"").toLowerCase(),preview=location.protocol==="file:"||host2==="localhost"||host2==="127.0.0.1"||host2==="",ok=preview||CONFIG.allowedHosts.some(function(d){return host2===d||host2.endsWith("."+d)});if(!ok){var t=document.getElementById("nfcTool");throw t&&(t.innerHTML='<div class="nfc-card"><h2>Tool unavailable</h2><p>This calculator is licensed for use on the official Chemiseed Sdn. Bhd. and Kudzu Seeds Trading websites.</p></div>'),new Error("nfc: host not permitted")}})();var UNIT_RATE="kg N/ha/yr",UNIT_STOCK="kg N/ha",SPECIES={mpob_mix:{label:"Campuran MPOB (PJ + CP + CC)",confidence:"Tidak ada angka terverifikasi untuk campuran ini",measured:null,planning:null,ndfa:null,stock:null,note:"Tidak ada angka nitrogen terverifikasi untuk campuran ini, dan kontribusi di lapangan bukan rata-rata rasio benih. Masukkan angka tahunan yang Anda gunakan dalam perencanaan."},mucuna_bracteata:{label:"Mucuna bracteata (MB)",confidence:"Ndfa terukur; tidak ada laju tahunan",measured:null,planning:null,ndfa:{v:[67,84],basis:"pengenceran isotop 15N di bawah kelapa sawit berumur tiga tahun, tanah seri Jawa, Malaysia (Cheah, Zaharah dan Aminuddin 2010, Oil Palm Bulletin 60)"},stock:null,note:"Tidak ada satu laju fiksasi tahunan rutin yang dinyatakan untuk Mucuna bracteata. Masukkan angka dari agronom Anda atau data lokasi Anda sendiri."},pueraria:{label:"Pueraria (PJ)",confidence:"Satu uji lapang terukur",measured:{v:250,unit:UNIT_RATE,basis:"hingga 250 kg N/ha/yr terakumulasi dalam biomassa di atas tanah dalam satu uji lapang di bawah karet muda di timur laut Thailand, 85 sampai 93 persen dari fiksasi (Clermont-Dauphin et al. 2016). Perkirakan angka yang lebih rendah di bawah kanopi yang mulai menutup atau di lahan yang rawan kekeringan."},planning:{v:150,unit:UNIT_RATE},ndfa:{v:[85,93],basis:"uji lapang yang sama"},stock:null,note:"Angka 150 yang terisi otomatis untuk Pueraria adalah asumsi perencanaan, bukan nilai terukur. Ganti dengan angka Anda sendiri jika ada."},calopogonium_mucunoides:{label:"Calopogonium mucunoides (CM)",confidence:"Tidak ada laju tahunan terverifikasi",measured:null,planning:null,ndfa:null,stock:null,note:"Tidak ada laju fiksasi tahunan terverifikasi untuk Calopogonium mucunoides. Masukkan angka dari agronom Anda atau data lokasi Anda sendiri."},centrosema_pubescens:{label:"Centrosema pubescens (CP)",confidence:"Tidak ada laju tahunan terverifikasi",measured:null,planning:null,ndfa:null,stock:null,note:"Tidak ada laju fiksasi tahunan terverifikasi untuk Centrosema pubescens. Masukkan angka dari agronom Anda atau data lokasi Anda sendiri."},calopogonium_caeruleum:{label:"Calopogonium caeruleum (CC)",confidence:"Tidak ada laju tahunan terverifikasi",measured:null,planning:null,ndfa:{v:[28,75],basis:"satu survei perkebunan kelapa sawit di Papua Nugini (Pipai et al. 2023, Plant and Soil 491)"},stock:null,note:"Saat ini belum ada laju fiksasi tahunan khusus spesies yang dipublikasikan dari bukti terverifikasi. Masukkan angka dari agronom Anda atau data lokasi Anda sendiri."}};function annualFrom(rec){if(!rec)return null;if(rec.unit!==UNIT_RATE)throw new Error("nfc: a "+rec.unit+" value cannot populate a field expecting "+UNIT_RATE);return rec.v}Object.keys(SPECIES).forEach(function(k){var sp=SPECIES[k];if([sp.measured,sp.planning].forEach(function(r){if(r&&r.unit!==UNIT_RATE)throw new Error("nfc: annual field of "+k+" holds "+r.unit)}),sp.stock&&sp.stock.unit!==UNIT_STOCK)throw new Error("nfc: stock field of "+k+" holds "+sp.stock.unit)});var ESTABLISHMENT={partial:.4,good:.7,full:1},EST_LABEL={partial:"Sebagian, atau dewasa dan ternaungi",good:"Baik, atau umur menengah",full:"Penuh, atau belum menghasilkan"},UREA_N=.46,SACK=50,HA_PER_ACRE=.404686,CURRENCY={MYR:{def:130},PHP:{def:1700},IDR:{def:25e4},THB:{def:800},VND:{def:6e5},INR:{def:300},SGD:{def:40},USD:{def:30},EUR:{def:28}},state={area:10,unit:"ha",crop:"oil_palm",species:"pueraria",rate:150,rateTouched:!1,est:"good",recovery:40,currency:CONFIG.defaultCurrency,price:CURRENCY[CONFIG.defaultCurrency].def,priceTouched:!1},$=function(id){return document.getElementById(id)};function nf(n,dp){return new Intl.NumberFormat(CSLOC.nl,{maximumFractionDigits:dp??0}).format(n)}function money(n){var v=Math.round(n);try{return new Intl.NumberFormat(CSLOC.nl,{style:"currency",currency:state.currency,maximumFractionDigits:0}).format(v)}catch{return state.currency+" "+nf(v)}}function areaHa(){var a=parseFloat(state.area);return a>0?state.unit==="ac"?a*HA_PER_ACRE:a:0}function esc(s){return String(s).replace(/[<>&"]/g,function(c){return{"<":"&lt;",">":"&gt;","&":"&amp;",'"':"&quot;"}[c]})}function recoveryLabel(v){return v<=25?"hati-hati":v>=55?"dikelola dengan baik, optimistis":"perencanaan konservatif"}function cropLabel(c){var m={oil_palm:"kelapa sawit",rubber:"karet",durian:"durian",coconut:"kelapa",cacao:"kakao",banana:"pisang",other:"tanaman tropis"};return m[c]||"tanaman"}function placeholderSvg(label){var initials=label.replace(/[^A-Za-z ]/g,"").split(/\s+/).slice(0,2).map(function(w){return w.charAt(0)}).join("").toUpperCase();return'<svg class="nfc-species-svg" viewBox="0 0 84 84" role="img" aria-label="'+esc(label)+'"><rect width="84" height="84" fill="var(--nfc-brand-dark)"/><path d="M42 20 C56 28 56 48 42 64 C28 48 28 28 42 20 Z" fill="#7ed3a6" opacity="0.9"/><line x1="42" y1="26" x2="42" y2="60" stroke="var(--nfc-brand-dark)" stroke-width="2"/><text x="42" y="79" text-anchor="middle" fill="#cdeadb" font-size="9" font-family="sans-serif">'+esc(initials)+"</text></svg>"}function renderSpeciesImage(){var sp=SPECIES[state.species],wrap=$("nfcSpeciesImgWrap"),url=CONFIG.images[state.species];if(url){var img=new Image;img.alt=sp.label+", benih tanaman penutup tanah",img.loading="lazy",img.onerror=function(){wrap.innerHTML=placeholderSvg(sp.label)},img.src=url,wrap.innerHTML="",wrap.appendChild(img)}else wrap.innerHTML=placeholderSvg(sp.label);$("nfcSpeciesName").innerHTML=state.species==="mpob_mix"?esc(sp.label):"<em>"+esc(sp.label)+"</em>",$("nfcSpeciesConf").textContent=sp.confidence}function compute(){var ha=areaHa();if(ha<=0)return null;var sp=SPECIES[state.species],rate=parseFloat(state.rate);if(!(rate>0))return{needRate:!0};if(sp.stock&&Math.abs(rate-sp.stock.v)<.5)return{stockMisuse:!0};var estF=ESTABLISHMENT[state.est],recF=state.recovery/100,nFixed=rate*estF*ha,nCredit=nFixed*recF,ureaKg=nCredit/UREA_N,sacks=ureaKg/SACK,price=parseFloat(state.price);return price>=0||(price=0),{ha,rate,nFixed,nCredit,ureaKg,sacks,cost:sacks*price}}function computeOk(){var o=compute();return o&&!o.needRate&&!o.stockMisuse?o:null}function isPlanning(){var sp=SPECIES[state.species];return!state.rateTouched&&!!sp.planning&&parseFloat(state.rate)===annualFrom(sp.planning)}function rateLabel(){return isPlanning()?"asumsi perencanaan, bukan hasil pengukuran":"angka Anda"}function render(){var sp=SPECIES[state.species];$("nfcRecoveryVal").textContent=state.recovery+" persen ("+recoveryLabel(state.recovery)+")",$("nfcRecovery").setAttribute("aria-valuetext",state.recovery+" persen, "+recoveryLabel(state.recovery)),renderSpeciesImage();var o=compute(),gross=$("nfcRGross"),gsub=$("nfcRGrossSub"),credit=$("nfcRCredit"),cost=$("nfcRCost"),viz=$("nfcViz");if(!o){gross.textContent="Masukkan luas lebih dari nol",gsub.textContent="",credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}if(o.needRate){gross.textContent="Masukkan angka nitrogen tahunan yang Anda gunakan dalam perencanaan",gsub.textContent=sp.note,credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}if(o.stockMisuse){gross.textContent="Angka itu adalah stok, bukan laju tahunan",gsub.textContent="Sekitar "+sp.stock.v+" kg N/ha adalah nitrogen biomassa yang dilaporkan untuk spesies ini. Kalkulator tidak menggunakan stok sebagai angka tahunan, jadi masukkan angka tahunan dalam kg N/ha/yr.",credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}var areaTxt=nf(state.area)+" "+(state.unit==="ac"?"acre":"ha");gross.textContent="Sekitar "+nf(o.nFixed)+" kg N disumbangkan per tahun",gsub.textContent="untuk "+areaTxt+" "+cropLabel(state.crop)+" dengan "+sp.label+", menggunakan "+nf(o.rate,1)+" kg N/ha/yr ("+rateLabel()+")",credit.innerHTML="<strong>Potensi kredit ekuivalen urea:</strong> sekitar "+nf(o.sacks,1)+" karung ("+nf(o.ureaKg)+" kg urea) per tahun, dengan faktor perolehan kembali "+state.recovery+" persen.",cost.textContent="Estimasi biaya urea yang diimbangi: sekitar "+money(o.cost)+" per tahun (dengan harga Anda)",viz.hidden=!1,$("nfcVizGrossVal").textContent=nf(o.nFixed)+" kg N",$("nfcVizCreditVal").textContent=nf(o.nCredit)+" kg N",$("nfcVizCreditBar").style.width=state.recovery+"%",updateWa(o),renderAssumptions()}function renderAssumptions(){var sp=SPECIES[state.species],r=parseFloat(state.rate),h=[];h.push("<div class='nfc-spec-note'><strong>"+esc(sp.label)+"</strong> &middot; <span class='nfc-conf'>"+esc(sp.confidence)+"</span></div>"),h.push("<p>Angka tahunan yang digunakan: <strong>"+(r>0?nf(r,1)+" "+UNIT_RATE:"belum dimasukkan")+"</strong>"+(r>0?" ("+rateLabel()+")":"")+".</p>"),h.push("<p>Angka tahunan terukur: "+(sp.measured?esc(sp.measured.basis):"tidak ada yang terverifikasi untuk pilihan ini.")+"</p>"),h.push("<p>Porsi nitrogen dari fiksasi (Ndfa, hanya sebagai konteks, tidak digunakan dalam perhitungan): "+(sp.ndfa?sp.ndfa.v[0]+" sampai "+sp.ndfa.v[1]+" persen, "+esc(sp.ndfa.basis)+".":"belum ditentukan.")+"</p>"),h.push("<p>Stok nitrogen biomassa: "+(sp.stock?"sekitar "+sp.stock.v+" "+sp.stock.unit+", "+esc(sp.stock.basis)+". Stok bukan laju tahunan dan tidak pernah digunakan sebagai laju tahunan di sini.":"belum ditentukan.")+"</p>"),h.push("<p>"+esc(sp.note)+"</p>"),h.push("<p>Faktor keberhasilan tumbuh yang diterapkan: <strong>"+ESTABLISHMENT[state.est]+"</strong> ("+EST_LABEL[state.est]+"). Faktor perolehan kembali: <strong>"+state.recovery+" persen</strong> ("+recoveryLabel(state.recovery)+").</p>"),$("nfcAssumeBody").innerHTML=h.join("")}function resultLines(o){return"Tanaman: "+cropLabel(state.crop)+`
Luas: `+nf(state.area)+" "+(state.unit==="ac"?"acre":"ha")+`
Tanaman penutup tanah: `+SPECIES[state.species].label+`
Angka tahunan yang digunakan: `+nf(o.rate,1)+" kg N/ha/yr ("+rateLabel()+`)
Keberhasilan tumbuh: `+EST_LABEL[state.est]+", perolehan kembali "+state.recovery+` persen
Nitrogen yang disumbangkan: sekitar `+nf(o.nFixed)+` kg N/tahun
Potensi kredit ekuivalen urea: sekitar `+nf(o.sacks,1)+" karung ("+nf(o.ureaKg)+` kg urea)/tahun
Estimasi biaya urea yang diimbangi: sekitar `+money(o.cost)+"/tahun"}function updateWa(o){var msg=o?"Halo "+CONFIG.brandShort+`, saya menggunakan Kalkulator Fiksasi Nitrogen Anda.
`+resultLines(o)+`
Mohon rekomendasikan rencana benih tanaman penutup tanah dan kirimkan penawaran harga.`:"Halo "+CONFIG.brandShort+", saya ingin meminta penawaran harga benih tanaman penutup tanah.";$("nfcWa").setAttribute("href","https://wa.me/"+CONFIG.wa+"?text="+encodeURIComponent(msg)+"&utm_source=tool&utm_medium=calculator&utm_campaign=nitrogen_calculator")}function copyResult(){var o=computeOk(),text=o?`Estimasi fiksasi nitrogen
`+resultLines(o):"Estimasi fiksasi nitrogen: masukkan data Anda di kalkulator.";navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(text).then(flash,fallback.bind(null,text)):fallback(text),pushEvent("tool_copy_result")}function flash(){var b=$("nfcCopy"),t=b.textContent;b.textContent="Disalin",setTimeout(function(){b.textContent=t},1400)}function fallback(text){try{var ta=document.createElement("textarea");ta.value=text,document.body.appendChild(ta),ta.select(),document.execCommand("copy"),document.body.removeChild(ta),flash()}catch{}}function leadValid(){if($("nfcLeadUrl").value)return!1;var name=$("nfcLeadName").value.trim(),email=$("nfcLeadEmail").value.trim(),phone,okEmail=/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);return name?okEmail?(phone=(function(){var el=$("nfcLeadPhone"),raw=el?el.value.trim():"",iti=el&&window.intlTelInput&&window.intlTelInput.getInstance?window.intlTelInput.getInstance(el):null,ok=null,full="",cd=null;if(iti)try{ok=iti.isValidNumber(),full=iti.getNumber()||"",cd=iti.getSelectedCountryData()}catch{}return ok!==!0&&ok!==!1&&(ok=/^[+]?[0-9][0-9 ().-]{6,18}$/.test(raw)),full||(full=(cd&&cd.dialCode&&raw.charAt(0)!=="+"?"+"+cd.dialCode+" ":"")+raw),raw&&ok?full:""})())?{name,email,phone}:(formMsg("Mohon masukkan nomor telepon yang valid dan pilih kode negara Anda.",!0),!1):(formMsg("Mohon masukkan alamat email yang valid.",!0),!1):(formMsg("Mohon masukkan nama Anda.",!0),!1)}function formMsg(t,err){var el=$("nfcFormMsg");el.textContent=t,el.className="nfc-form-msg "+(err?"err":"ok")}function leadText(lead){var o=computeOk(),s="Nama: "+lead.name+`
Perusahaan: `+($("nfcLeadCompany").value.trim()||"-")+`
Email: `+lead.email+`
Telepon atau WhatsApp: `+lead.phone+`
Negara: `+($("nfcLeadCountry").value.trim()||"-")+`
Pesan: `+($("nfcLeadMsg").value.trim()||"-")+`
`;return o&&(s+=`
Hasil kalkulator
`+resultLines(o)),s}function leadWhatsApp(){var lead=leadValid();if(lead){var msg="Halo "+CONFIG.brandShort+`, saya ingin mendapatkan informasi lebih lanjut.

`+leadText(lead);window.open("https://wa.me/"+CONFIG.wa+"?text="+encodeURIComponent(msg)+"&utm_source=tool&utm_medium=calculator&utm_campaign=nitrogen_lead","_blank","noopener"),formMsg("Membuka WhatsApp dengan data Anda.",!1),pushEvent("tool_lead_whatsapp")}}function leadEmail(){var lead=leadValid();if(lead){var subject="Pertanyaan tanaman penutup tanah dari "+lead.name,body="Halo "+CONFIG.brandShort+`,

Saya ingin mendapatkan informasi lebih lanjut.

`+leadText(lead);window.location.href="mailto:"+CONFIG.email+"?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(body),formMsg("Membuka aplikasi email Anda dengan data Anda.",!1),pushEvent("tool_lead_email")}}var started=!1;function pushEvent(name){var payload={event:name,tool_name:"nitrogen_fixation_calculator",crop:state.crop,species:state.species,area_ha:Number(areaHa().toFixed(2)),recovery:state.recovery,rate_source:isPlanning()?"planning_assumption":"user",region:CONFIG.defaultCurrency==="PHP"?"PH":"MY"};window.dataLayer&&window.dataLayer.push&&window.dataLayer.push(payload)}function applyConfig(){for(var names=document.querySelectorAll(".nfc-brandname"),i=0;i<names.length;i++)names[i].textContent=CONFIG.brand;$("nfcCurrency").value=CONFIG.defaultCurrency,state.currency=CONFIG.defaultCurrency,state.priceTouched||(state.price=CURRENCY[CONFIG.defaultCurrency].def,$("nfcPrice").value=state.price),applyLinks()}function applyLinks(){var all=document.querySelector(".nfc-link-all");all&&all.setAttribute("href",CONFIG.base+CONFIG.links.all);var act=document.querySelector(".nfc-link-activator");act&&act.setAttribute("href",CONFIG.base+CONFIG.links.activator);var spLink=document.querySelector(".nfc-link-species");spLink&&spLink.setAttribute("href",CONFIG.base+(CONFIG.links[state.species]||CONFIG.links.all))}var timer=null;function onChange(){state.area=$("nfcArea").value,state.unit=$("nfcUnit").value,state.crop=$("nfcCrop").value,state.species!==$("nfcSpecies").value&&(state.species=$("nfcSpecies").value,state.rate=(function(p){return p??""})(annualFrom(SPECIES[state.species].planning)),state.rateTouched=!1,$("nfcRate").value=state.rate),state.recovery=parseInt($("nfcRecovery").value,10),state.currency=$("nfcCurrency").value,applyLinks(),clearTimeout(timer),timer=setTimeout(function(){render(),pushEvent("tool_calculate")},250)}$("nfcArea").addEventListener("input",onChange),$("nfcRate").addEventListener("input",function(){state.rate=$("nfcRate").value,state.rateTouched=!0,onChange()}),$("nfcUnit").addEventListener("change",onChange),$("nfcCrop").addEventListener("change",onChange),$("nfcSpecies").addEventListener("change",onChange),$("nfcRecovery").addEventListener("input",onChange),$("nfcPrice").addEventListener("input",function(){state.priceTouched=!0,state.price=$("nfcPrice").value,onChange()}),$("nfcCurrency").addEventListener("change",function(){state.currency=$("nfcCurrency").value,state.priceTouched||(state.price=CURRENCY[state.currency].def,$("nfcPrice").value=state.price),onChange()});var estBtns=$("nfcEst").querySelectorAll("button");Array.prototype.forEach.call(estBtns,function(btn){btn.addEventListener("click",function(){Array.prototype.forEach.call(estBtns,function(b){b.setAttribute("aria-pressed","false")}),btn.setAttribute("aria-pressed","true"),state.est=btn.getAttribute("data-est"),onChange()})}),$("nfcCopy").addEventListener("click",copyResult),$("nfcWa").addEventListener("click",function(){pushEvent("tool_whatsapp_click")}),$("nfcLeadWa").addEventListener("click",leadWhatsApp),$("nfcLeadEmailBtn").addEventListener("click",leadEmail),$("nfcAccProspect").addEventListener("toggle",function(){this.open&&pushEvent("tool_lead_open")}),$("nfcAccAssume").addEventListener("toggle",function(){this.open&&pushEvent("tool_assumptions_open")}),$("nfcAccMethod").addEventListener("toggle",function(){this.open&&pushEvent("tool_sources_open")}),applyConfig(),render(),pushEvent("tool_view")})()}}document.readyState!=="loading"?boot():document.addEventListener("DOMContentLoaded",boot)})():CSLOC.lang==="es"?(function(){var HTML=`<div class="nfc-tool" id="nfcTool">

  <div class="nfc-card">
    <div class="nfc-field">
      <label class="nfc-label" for="nfcArea">Superficie de la plantaci\u00f3n</label>
      <div class="nfc-row">
        <span class="nfc-grow"><input type="number" id="nfcArea" min="0" step="any" inputmode="decimal" value="10" aria-label="Valor de la superficie de la plantaci\u00f3n"></span>
        <span class="nfc-shrink">
          <label class="nfc-vh" for="nfcUnit">Unidad de superficie</label>
          <select id="nfcUnit"><option value="ha">hect\u00e1reas</option><option value="ac">acres</option></select>
        </span>
      </div>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcCrop">Cultivo principal</label>
      <select id="nfcCrop">
        <option value="oil_palm">Palma de aceite</option>
        <option value="rubber">Caucho</option>
        <option value="durian">Duri\u00e1n</option>
        <option value="coconut">Cocotero</option>
        <option value="cacao">Cacao</option>
        <option value="banana">Banano</option>
        <option value="other">Otro cultivo tropical</option>
      </select>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcSpecies">Especie o mezcla de cultivo de cobertura</label>
      <select id="nfcSpecies">
        <option value="mpob_mix">Mezcla MPOB (PJ + CP + CC)</option>
        <option value="mucuna_bracteata">Mucuna bracteata (MB)</option>
        <option value="pueraria" selected>Pueraria (PJ)</option>
        <option value="calopogonium_mucunoides">Calopogonium mucunoides (CM)</option>
        <option value="centrosema_pubescens">Centrosema pubescens (CP)</option>
        <option value="calopogonium_caeruleum">Calopogonium caeruleum (CC)</option>
      </select>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcRate">Cifra anual de nitr\u00f3geno con la que usted planifica (kg N/ha/a\u00f1o)</label>
      <input type="number" id="nfcRate" min="0" max="400" step="any" inputmode="decimal" value="150" aria-describedby="nfcRateHelp">
      <p class="nfc-help" id="nfcRateHelp">Para Pueraria parte de 150, un supuesto de planificaci\u00f3n y no una medici\u00f3n. No existe una tasa anual verificada para las dem\u00e1s especies ni para la mezcla, as\u00ed que introduzca una cifra de su agr\u00f3nomo o de los datos de su propia plantaci\u00f3n. Una reserva de nitr\u00f3geno en la biomasa (kg N/ha) no es una tasa anual y no se acepta aqu\u00ed.</p>
    </div>

    <div class="nfc-field">
      <span class="nfc-label" id="nfcEstLabel">Establecimiento y edad de la plantaci\u00f3n</span>
      <div class="nfc-seg" role="group" aria-labelledby="nfcEstLabel" id="nfcEst">
        <button type="button" data-est="partial" aria-pressed="false">Parcial o madura con sombra</button>
        <button type="button" data-est="good" aria-pressed="true">Buena o de edad media</button>
        <button type="button" data-est="full" aria-pressed="false">Completa o joven</button>
      </div>
      <p class="nfc-help">En las plantaciones m\u00e1s viejas y sombreadas hay menos cobertura del suelo y se fija menos nitr\u00f3geno.</p>
    </div>

    <div class="nfc-field">
      <div class="nfc-slider-head">
        <label class="nfc-label" for="nfcRecovery">Cr\u00e9dito de nitr\u00f3geno aprovechado</label>
        <span class="nfc-slider-val" id="nfcRecoveryVal">40\u00a0por ciento</span>
      </div>
      <input type="range" id="nfcRecovery" min="25" max="60" step="5" value="40" aria-describedby="nfcRecoveryHelp">
      <p class="nfc-help" id="nfcRecoveryHelp">La parte del nitr\u00f3geno fijado que se cuenta como valor de sustituci\u00f3n de fertilizante. El valor predeterminado del 40\u00a0por ciento es una estimaci\u00f3n de planificaci\u00f3n conservadora.</p>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcPrice">Su precio de la urea (por saco de 50\u00a0kg)</label>
      <div class="nfc-row">
        <span class="nfc-shrink">
          <label class="nfc-vh" for="nfcCurrency">Moneda</label>
          <select id="nfcCurrency">
            <option value="MYR">MYR (ringgit malasio)</option>
            <option value="PHP">PHP (peso filipino)</option>
            <option value="IDR">IDR (rupia indonesia)</option>
            <option value="THB">THB (baht tailand\u00e9s)</option>
            <option value="VND">VND (dong vietnamita)</option>
            <option value="INR">INR (rupia india)</option>
            <option value="SGD">SGD (d\u00f3lar de Singapur)</option>
            <option value="USD">USD (d\u00f3lar estadounidense)</option>
            <option value="EUR">EUR (euro)</option>
          </select>
        </span>
        <span class="nfc-grow"><input type="number" id="nfcPrice" min="0" step="any" inputmode="decimal" value="130" aria-label="Precio de la urea por saco de 50\u00a0kg"></span>
      </div>
      <p class="nfc-help">Introduzca su propio costo de la urea. Es el precio de su insumo, no un precio de un producto de Chemiseed.</p>
    </div>
  </div>

  <div class="nfc-card nfc-species" id="nfcSpeciesCard">
    <div class="nfc-species-imgwrap" id="nfcSpeciesImgWrap"></div>
    <div class="nfc-species-meta">
      <h2 id="nfcSpeciesName">Pueraria (PJ)</h2>
      <span class="nfc-conf" id="nfcSpeciesConf"></span>
    </div>
  </div>

  <div class="nfc-result" id="nfcResult" aria-live="polite">
    <p class="nfc-r-amt" id="nfcRGross">Introduzca sus datos</p>
    <p class="nfc-r-sub" id="nfcRGrossSub"></p>

    <div class="nfc-viz" id="nfcViz" hidden>
      <div class="nfc-viz-row">
        <div class="nfc-viz-head"><span>Nitr\u00f3geno aportado</span><span id="nfcVizGrossVal"></span></div>
        <div class="nfc-bar"><div class="nfc-bar-fill alt" id="nfcVizGrossBar" style="width:100%"></div></div>
      </div>
      <div class="nfc-viz-row">
        <div class="nfc-viz-head"><span>Contado como cr\u00e9dito de fertilizante</span><span id="nfcVizCreditVal"></span></div>
        <div class="nfc-bar"><div class="nfc-bar-fill" id="nfcVizCreditBar" style="width:40%"></div></div>
      </div>
    </div>

    <p class="nfc-r-line" id="nfcRCredit"></p>
    <p class="nfc-r-cost" id="nfcRCost"></p>
  </div>

  <div class="nfc-btnrow">
    <a class="nfc-btn nfc-btn-primary" id="nfcWa" href="#" target="_blank" rel="noopener">Solicitar una cotizaci\u00f3n de semillas de cobertura</a>
    <button class="nfc-btn nfc-btn-secondary" id="nfcCopy" type="button">Copiar este resultado</button>
  </div>

  <details class="nfc-acc" id="nfcAccProspect">
    <summary>Solicite m\u00e1s informaci\u00f3n a nuestro equipo</summary>
    <div class="nfc-acc-body">
      <p>Env\u00edenos sus datos junto con su resultado y le responderemos con una recomendaci\u00f3n y una cotizaci\u00f3n. Los datos que introdujo arriba se incluyen autom\u00e1ticamente.</p>
      <form id="nfcForm" novalidate>
        <div class="nfc-form-grid">
          <div>
            <label class="nfc-label" for="nfcLeadName">Nombre</label>
            <input type="text" id="nfcLeadName" autocomplete="name" required>
          </div>
          <div>
            <label class="nfc-label" for="nfcLeadCompany">Empresa</label>
            <input type="text" id="nfcLeadCompany" autocomplete="organization">
          </div>
          <div>
            <label class="nfc-label" for="nfcLeadEmail">Correo electr\u00f3nico</label>
            <input type="email" id="nfcLeadEmail" autocomplete="email" required>
          </div><div><label class="nfc-label" for="nfcLeadPhone">Tel\u00e9fono o WhatsApp</label><input type="tel" id="nfcLeadPhone" autocomplete="tel" required></div>
          <div>
            <label class="nfc-label" for="nfcLeadCountry">Pa\u00eds</label>
            <input type="text" id="nfcLeadCountry" autocomplete="country-name">
          </div>
          <div class="nfc-span2">
            <label class="nfc-label" for="nfcLeadMsg">Mensaje (opcional)</label>
            <textarea id="nfcLeadMsg" placeholder="Cu\u00e9ntenos sobre su plantaci\u00f3n o lo que necesita."></textarea>
          </div>
          <div class="nfc-honey" aria-hidden="true">
            <label for="nfcLeadUrl">No rellene este campo</label>
            <input type="text" id="nfcLeadUrl" tabindex="-1" autocomplete="off">
          </div>
        </div>
        <div class="nfc-btnrow">
          <button class="nfc-btn nfc-btn-primary" type="button" id="nfcLeadWa">Enviar por WhatsApp</button>
          <button class="nfc-btn nfc-btn-secondary" type="button" id="nfcLeadEmailBtn">Enviar por correo electr\u00f3nico</button>
        </div>
        <p class="nfc-form-msg" id="nfcFormMsg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </details>

  <details class="nfc-acc" id="nfcAccAssume">
    <summary>Supuestos para la especie seleccionada</summary>
    <div class="nfc-acc-body" id="nfcAssumeBody"></div>
  </details>

  <details class="nfc-acc" id="nfcAccMethod">
    <summary>C\u00f3mo funciona el c\u00e1lculo y los t\u00e9rminos de nitr\u00f3geno en los que se basa</summary>
    <div class="nfc-acc-body">
      <p>El c\u00e1lculo se hace en cinco pasos:</p>
      <ul>
        <li>Nitr\u00f3geno aportado = la cifra anual de nitr\u00f3geno con la que usted planifica (kg N/ha/a\u00f1o) x factor de establecimiento x superficie.</li>
        <li>Cr\u00e9dito de nitr\u00f3geno = nitr\u00f3geno aportado x el factor de recuperaci\u00f3n que usted fije.</li>
        <li>Equivalente en urea = cr\u00e9dito de nitr\u00f3geno / 0,46 (la urea contiene alrededor de 46\u00a0por ciento de nitr\u00f3geno).</li>
        <li>Sacos = kilogramos equivalentes en urea / 50 (un saco de 50\u00a0kg).</li>
        <li>Costo compensado = sacos x su precio de la urea.</li>
      </ul>
      <p>Por qu\u00e9 un factor de recuperaci\u00f3n: solo una parte del nitr\u00f3geno que fija una leguminosa llega al cultivo arb\u00f3reo en una temporada. Una parte queda retenida en la materia org\u00e1nica del suelo y otra se pierde por lixiviaci\u00f3n o volatilizaci\u00f3n. La recuperaci\u00f3n en la primera temporada suele ser de solo 10 a 30\u00a0por ciento, y el reciclaje gestionado durante varias temporadas se sit\u00faa en el rango de 0,2 a 0,6, por lo que la herramienta cuenta una parte conservadora en lugar de suponer un intercambio uno a uno por urea.</p>
      <p>Se mantienen separados cuatro t\u00e9rminos de nitr\u00f3geno, porque mezclarlos es el error m\u00e1s com\u00fan:</p>
      <ul>
        <li>Porcentaje de Ndfa: la proporci\u00f3n del nitr\u00f3geno de la planta que procede del aire. Es un porcentaje, no una cantidad por hect\u00e1rea.</li>
        <li>Aporte anual de nitr\u00f3geno por fijaci\u00f3n: kilogramos fijados por hect\u00e1rea y a\u00f1o. Es la \u00fanica cifra que se usa para el ahorro.</li>
        <li>Nitr\u00f3geno total en la biomasa: el nitr\u00f3geno presente en toda la planta en un momento dado. Es una reserva, normalmente mayor, y no una tasa anual. La calculadora nunca acepta una reserva (kg N/ha) como cifra anual (kg N/ha/a\u00f1o).</li>
        <li>Nitr\u00f3geno transferido al cultivo: la fracci\u00f3n que el \u00e1rbol absorbe realmente en una temporada.</li>
      </ul>
      <p>El nitrato del suelo importa: las leguminosas fijan menos en suelos ricos en nitr\u00f3geno, porque absorben el nitr\u00f3geno del suelo, que les cuesta menos, en lugar de fijarlo. Como referencia, la palma de aceite inmadura suele recibir de 48 a 90\u00a0kg de nitr\u00f3geno mineral por hect\u00e1rea y a\u00f1o, lo que marca un techo realista para lo que una cobertura puede compensar.</p>
      <p>Las fuentes incluyen MPOB Oil Palm Bulletin 60 (Mucuna, diluci\u00f3n isot\u00f3pica de 15N), Pipai et al. 2023 (Plant and Soil) y Clermont-Dauphin et al. 2016 (Pueraria en caucho).</p>
    </div>
  </details>

  <div class="nfc-card nfc-related">
    <h2>Semillas de cultivos de cobertura</h2>
    <p id="nfcRelated">Vea <a class="nfc-link-all" href="#">todas las semillas de cultivos de cobertura</a> o la <a class="nfc-link-species" href="#">especie que seleccion\u00f3</a>. Para un establecimiento m\u00e1s r\u00e1pido, comb\u00ednelas con <a class="nfc-link-activator" href="#">Seed Activator</a>.</p>
  </div>

  <div class="nfc-card nfc-faq">
    <h2>Preguntas frecuentes</h2>
    <h3>\u00bfCu\u00e1nto nitr\u00f3geno fija Mucuna bracteata bajo palma de aceite?</h3>
    <p>Un estudio de diluci\u00f3n isot\u00f3pica de 15N bajo palma de aceite de tres a\u00f1os, en suelo de la serie Jawa en Malasia, encontr\u00f3 que Mucuna bracteata obtuvo del aire de 67 a 84\u00a0por ciento de su nitr\u00f3geno (Cheah, Zaharah y Aminuddin, 2010). No se afirma para ella ninguna tasa anual de fijaci\u00f3n habitual \u00fanica, por lo que la calculadora le pide la cifra anual con la que usted planifica.</p>
    <h3>\u00bfPueden los cultivos de cobertura de leguminosas sustituir al fertilizante de urea?</h3>
    <p>Compensan una parte significativa en lugar de sustituirlo por completo. Solo una parte del nitr\u00f3geno fijado llega al cultivo en una temporada, por eso esta herramienta aplica un factor de recuperaci\u00f3n conservador e informa de un posible cr\u00e9dito equivalente en urea, no de una sustituci\u00f3n garantizada.</p>
    <h3>\u00bfPor qu\u00e9 el nitr\u00f3geno de la biomasa es distinto de la fijaci\u00f3n anual de nitr\u00f3geno?</h3>
    <p>El nitr\u00f3geno de la biomasa es el total presente en la planta en un momento dado, acumulado durante varias temporadas e incluyendo nitr\u00f3geno procedente del suelo. La fijaci\u00f3n anual es el nitr\u00f3geno atmosf\u00e9rico nuevo que se a\u00f1ade cada a\u00f1o. Solo la cifra anual debe guiar una estimaci\u00f3n del ahorro de fertilizante.</p>
    <h3>\u00bfQu\u00e9 cultivo de cobertura fija m\u00e1s nitr\u00f3geno?</h3>
    <p>Las cifras publicadas miden cosas distintas y no se pueden ordenar. Para Pueraria, hasta 250\u00a0kg N por hect\u00e1rea y a\u00f1o acumulados en la biomasa a\u00e9rea en un ensayo bajo caucho joven en el noreste de Tailandia (Clermont-Dauphin et al. 2016). Para Mucuna bracteata, la proporci\u00f3n de su nitr\u00f3geno obtenida del aire, de 67 a 84\u00a0por ciento. Para Calopogonium mucunoides y Centrosema pubescens no se ha publicado ninguna cifra de nitr\u00f3geno verificada y espec\u00edfica de la especie.</p>
  </div>

  <p class="nfc-disclaimer">Esta calculadora ofrece una estimaci\u00f3n de planificaci\u00f3n basada en la cifra anual de nitr\u00f3geno que usted introduce y en sus propios supuestos. El resultado real en campo depende del estado del suelo, la lluvia, la edad del cultivo, el manejo y la calidad del establecimiento. \u00dasela como orientaci\u00f3n preliminar y para cotizaciones, no como sustituto de una recomendaci\u00f3n agron\u00f3mica espec\u00edfica para su plantaci\u00f3n.</p>

</div>`,LD=[`{
  "@context":"https://schema.org",
  "@type":"WebApplication",
  "name":"Calculadora de fijaci\u00f3n de nitr\u00f3geno y cr\u00e9dito en urea",
  "applicationCategory":"BusinessApplication",
  "operatingSystem":"Web",
  "offers":{"@type":"Offer","price":"0","priceCurrency":"MYR"},
  "provider":{"@type":"Organization","name":"Chemiseed Sdn. Bhd.","url":"https://chemiseed.com"},
  "description":"Estima el nitr\u00f3geno que podr\u00eda aportar un cultivo de cobertura de leguminosas tropicales a partir de la cifra anual con la que usted planifica, y un cr\u00e9dito conservador equivalente en urea, para palma de aceite, caucho y otros cultivos tropicales."
}`,`{
  "@context":"https://schema.org",
  "@type":"HowTo",
  "name":"C\u00f3mo estimar el cr\u00e9dito de nitr\u00f3geno equivalente en urea de un cultivo de cobertura de leguminosas",
  "step":[
    {"@type":"HowToStep","name":"Nitr\u00f3geno aportado","text":"Multiplique la cifra anual de nitr\u00f3geno con la que usted planifica (kg N por hect\u00e1rea y a\u00f1o) por un factor de establecimiento y por su superficie en hect\u00e1reas. Una reserva de nitr\u00f3geno en la biomasa nunca se usa como cifra anual."},
    {"@type":"HowToStep","name":"Aplicar un factor de recuperaci\u00f3n","text":"Multiplique el nitr\u00f3geno aportado por un factor de recuperaci\u00f3n conservador, ya que solo una parte del nitr\u00f3geno fijado llega al cultivo en una temporada."},
    {"@type":"HowToStep","name":"Convertir a urea","text":"Divida el cr\u00e9dito de nitr\u00f3geno entre 0,46, el contenido de nitr\u00f3geno de la urea, para obtener los kilogramos equivalentes en urea, y luego divida entre 50 para obtener los sacos."},
    {"@type":"HowToStep","name":"Convertir a costo","text":"Multiplique los sacos equivalentes en urea por su precio de la urea para obtener el costo compensado estimado."}
  ]
}`,`{
  "@context":"https://schema.org",
  "@type":"FAQPage",
  "mainEntity":[
    {"@type":"Question","name":"\u00bfCu\u00e1nto nitr\u00f3geno fija Mucuna bracteata bajo palma de aceite?","acceptedAnswer":{"@type":"Answer","text":"Un estudio de diluci\u00f3n isot\u00f3pica de 15N bajo palma de aceite de tres a\u00f1os, en suelo de la serie Jawa en Malasia, encontr\u00f3 que Mucuna bracteata obtuvo del aire de 67 a 84 por ciento de su nitr\u00f3geno (Cheah, Zaharah y Aminuddin, 2010). No se afirma para ella ninguna tasa anual de fijaci\u00f3n habitual \u00fanica."}},
    {"@type":"Question","name":"\u00bfPueden los cultivos de cobertura de leguminosas sustituir al fertilizante de urea?","acceptedAnswer":{"@type":"Answer","text":"Compensan una parte significativa en lugar de sustituirlo por completo, porque solo una parte del nitr\u00f3geno fijado llega al cultivo en una temporada. Un factor de recuperaci\u00f3n conservador da un posible cr\u00e9dito equivalente en urea, no una sustituci\u00f3n garantizada."}},
    {"@type":"Question","name":"\u00bfPor qu\u00e9 el nitr\u00f3geno de la biomasa es distinto de la fijaci\u00f3n anual de nitr\u00f3geno?","acceptedAnswer":{"@type":"Answer","text":"El nitr\u00f3geno de la biomasa es el total presente en la planta en un momento dado, acumulado durante varias temporadas e incluyendo el nitr\u00f3geno del suelo. La fijaci\u00f3n anual es el nitr\u00f3geno atmosf\u00e9rico nuevo que se a\u00f1ade cada a\u00f1o, y solo la cifra anual debe guiar una estimaci\u00f3n del ahorro de fertilizante."}},
    {"@type":"Question","name":"\u00bfQu\u00e9 cultivo de cobertura fija m\u00e1s nitr\u00f3geno?","acceptedAnswer":{"@type":"Answer","text":"Las cifras publicadas miden cosas distintas y no se pueden ordenar: hasta 250 kg N por hect\u00e1rea y a\u00f1o acumulados en la biomasa a\u00e9rea de Pueraria en un ensayo bajo caucho joven en el noreste de Tailandia (Clermont-Dauphin et al. 2016); de 67 a 84 por ciento del nitr\u00f3geno de Mucuna bracteata obtenido del aire; para Calopogonium mucunoides y Centrosema pubescens no se ha publicado ninguna cifra de nitr\u00f3geno verificada y espec\u00edfica de la especie."}}
  ]
}`];function boot(){if(!document.getElementById("nfcTool")){var st=document.createElement("style");st.textContent=CSS,document.head.appendChild(st);var host=document.getElementById("nfc-chemiseed-root")||document.body;host.insertAdjacentHTML("beforeend",HTML),LD.forEach(function(j){var s=document.createElement("script");s.type="application/ld+json",s.textContent=j,document.head.appendChild(s)}),(function(){"use strict";var CONFIG={brand:"Chemiseed Sdn. Bhd.",brandShort:"Chemiseed",wa:CSLOC.wa,email:"info@chemiseed.com",base:CSLOC.base,defaultCurrency:"MYR",allowedHosts:["chemiseed.com","kudzuseeds.com"],links:{all:"/collections/cover-crop-seeds",activator:"/products/seed-activator",mucuna_bracteata:"/products/mucuna-bracteata-mb",pueraria:"/products/pueraria-javanica-pj",calopogonium_mucunoides:"/products/calopogonium-mucunoides-cm",centrosema_pubescens:"/products/centrosema-pubescens-cp",calopogonium_caeruleum:"/products/calopogonium-caeruleum-cc",mpob_mix:"/collections/cover-crop-seeds"},images:{mpob_mix:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-pueraria-javanica-pj-7206742.jpg?v=1752388976",mucuna_bracteata:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-mucuna-bracteata-mb-3116690.jpg?v=1752388976",pueraria:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-pueraria-javanica-pj-7206742.jpg?v=1752388976",calopogonium_mucunoides:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-calopogonium-mucunoides-cm-1387940.jpg?v=1752388976",centrosema_pubescens:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-centrosema-pubescens-cp-1400424.jpg?v=1752388977",calopogonium_caeruleum:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-calopogonium-caeruleum-cc-9923214.jpg?v=1752388977"}};(function(){var host2=(location.hostname||"").replace(/^www\./,"").toLowerCase(),preview=location.protocol==="file:"||host2==="localhost"||host2==="127.0.0.1"||host2==="",ok=preview||CONFIG.allowedHosts.some(function(d){return host2===d||host2.endsWith("."+d)});if(!ok){var t=document.getElementById("nfcTool");throw t&&(t.innerHTML='<div class="nfc-card"><h2>Herramienta no disponible</h2><p>Esta calculadora tiene licencia de uso solo en los sitios web oficiales de Chemiseed Sdn. Bhd. y Kudzu Seeds Trading.</p></div>'),new Error("nfc: host not permitted")}})();var UNIT_RATE="kg N/ha/a\u00f1o",UNIT_STOCK="kg N/ha",SPECIES={mpob_mix:{label:"Mezcla MPOB (PJ + CP + CC)",confidence:"Sin cifra verificada para esta mezcla",measured:null,planning:null,ndfa:null,stock:null,note:"No existe una cifra de nitr\u00f3geno verificada para esta mezcla, y el aporte en campo no es un promedio seg\u00fan la proporci\u00f3n de semillas. Introduzca la cifra anual con la que usted planifica."},mucuna_bracteata:{label:"Mucuna bracteata (MB)",confidence:"Ndfa medido; sin tasa anual",measured:null,planning:null,ndfa:{v:[67,84],basis:"diluci\u00f3n isot\u00f3pica de 15N bajo palma de aceite de tres a\u00f1os en suelo de la serie Jawa, Malasia (Cheah, Zaharah y Aminuddin 2010, Oil Palm Bulletin 60)"},stock:null,note:"No se afirma ninguna tasa anual de fijaci\u00f3n habitual \u00fanica para Mucuna bracteata. Introduzca una cifra de su agr\u00f3nomo o de los datos de su propia plantaci\u00f3n."},pueraria:{label:"Pueraria (PJ)",confidence:"Un ensayo medido",measured:{v:250,unit:UNIT_RATE,basis:"hasta 250\u00a0kg N/ha/a\u00f1o acumulados en la biomasa a\u00e9rea en un ensayo bajo caucho joven en el noreste de Tailandia, de 85 a 93\u00a0por ciento procedente de la fijaci\u00f3n (Clermont-Dauphin et al. 2016). Espere menos bajo un dosel que se cierra o en terrenos propensos a la sequ\u00eda."},planning:{v:150,unit:UNIT_RATE},ndfa:{v:[85,93],basis:"el mismo ensayo"},stock:null,note:"El valor 150 que aparece de antemano para Pueraria es un supuesto de planificaci\u00f3n, no un valor medido. Sustit\u00fayalo por su propia cifra si la tiene."},calopogonium_mucunoides:{label:"Calopogonium mucunoides (CM)",confidence:"Sin tasa anual verificada",measured:null,planning:null,ndfa:null,stock:null,note:"No existe una tasa anual de fijaci\u00f3n verificada para Calopogonium mucunoides. Introduzca una cifra de su agr\u00f3nomo o de los datos de su propia plantaci\u00f3n."},centrosema_pubescens:{label:"Centrosema pubescens (CP)",confidence:"Sin tasa anual verificada",measured:null,planning:null,ndfa:null,stock:null,note:"No existe una tasa anual de fijaci\u00f3n verificada para Centrosema pubescens. Introduzca una cifra de su agr\u00f3nomo o de los datos de su propia plantaci\u00f3n."},calopogonium_caeruleum:{label:"Calopogonium caeruleum (CC)",confidence:"Sin tasa anual verificada",measured:null,planning:null,ndfa:{v:[28,75],basis:"un estudio en plantaciones de palma de aceite de Pap\u00faa Nueva Guinea (Pipai et al. 2023, Plant and Soil 491)"},stock:null,note:"Actualmente no hay ninguna tasa anual de fijaci\u00f3n espec\u00edfica de la especie publicada con evidencia verificada. Introduzca una cifra de su agr\u00f3nomo o de los datos de su propia plantaci\u00f3n."}};function annualFrom(rec){if(!rec)return null;if(rec.unit!==UNIT_RATE)throw new Error("nfc: a "+rec.unit+" value cannot populate a field expecting "+UNIT_RATE);return rec.v}Object.keys(SPECIES).forEach(function(k){var sp=SPECIES[k];if([sp.measured,sp.planning].forEach(function(r){if(r&&r.unit!==UNIT_RATE)throw new Error("nfc: annual field of "+k+" holds "+r.unit)}),sp.stock&&sp.stock.unit!==UNIT_STOCK)throw new Error("nfc: stock field of "+k+" holds "+sp.stock.unit)});var ESTABLISHMENT={partial:.4,good:.7,full:1},EST_LABEL={partial:"Parcial o madura con sombra",good:"Buena o de edad media",full:"Completa o joven"},UREA_N=.46,SACK=50,HA_PER_ACRE=.404686,CURRENCY={MYR:{def:130},PHP:{def:1700},IDR:{def:25e4},THB:{def:800},VND:{def:6e5},INR:{def:300},SGD:{def:40},USD:{def:30},EUR:{def:28}},state={area:10,unit:"ha",crop:"oil_palm",species:"pueraria",rate:150,rateTouched:!1,est:"good",recovery:40,currency:CONFIG.defaultCurrency,price:CURRENCY[CONFIG.defaultCurrency].def,priceTouched:!1},$=function(id){return document.getElementById(id)};function nf(n,dp){return new Intl.NumberFormat(CSLOC.nl,{maximumFractionDigits:dp??0}).format(n).replace(/\./g,"\u00a0")}function money(n){var v=Math.round(n);try{return new Intl.NumberFormat(CSLOC.nl,{style:"currency",currency:state.currency,maximumFractionDigits:0}).format(v).replace(/\./g,"\u00a0")}catch{return state.currency+" "+nf(v)}}function areaHa(){var a=parseFloat(state.area);return a>0?state.unit==="ac"?a*HA_PER_ACRE:a:0}function esc(s){return String(s).replace(/[<>&"]/g,function(c){return{"<":"&lt;",">":"&gt;","&":"&amp;",'"':"&quot;"}[c]})}function recoveryLabel(v){return v<=25?"prudente":v>=55?"bien gestionado, optimista":"planificaci\u00f3n conservadora"}function cropLabel(c){var m={oil_palm:"palma de aceite",rubber:"caucho",durian:"duri\u00e1n",coconut:"cocotero",cacao:"cacao",banana:"banano",other:"cultivo tropical"};return m[c]||"cultivo"}function placeholderSvg(label){var initials=label.replace(/[^A-Za-z ]/g,"").split(/\s+/).slice(0,2).map(function(w){return w.charAt(0)}).join("").toUpperCase();return'<svg class="nfc-species-svg" viewBox="0 0 84 84" role="img" aria-label="'+esc(label)+'"><rect width="84" height="84" fill="var(--nfc-brand-dark)"/><path d="M42 20 C56 28 56 48 42 64 C28 48 28 28 42 20 Z" fill="#7ed3a6" opacity="0.9"/><line x1="42" y1="26" x2="42" y2="60" stroke="var(--nfc-brand-dark)" stroke-width="2"/><text x="42" y="79" text-anchor="middle" fill="#cdeadb" font-size="9" font-family="sans-serif">'+esc(initials)+"</text></svg>"}function renderSpeciesImage(){var sp=SPECIES[state.species],wrap=$("nfcSpeciesImgWrap"),url=CONFIG.images[state.species];if(url){var img=new Image;img.alt=sp.label+", semilla de cultivo de cobertura",img.loading="lazy",img.onerror=function(){wrap.innerHTML=placeholderSvg(sp.label)},img.src=url,wrap.innerHTML="",wrap.appendChild(img)}else wrap.innerHTML=placeholderSvg(sp.label);$("nfcSpeciesName").innerHTML=state.species==="mpob_mix"?esc(sp.label):"<em>"+esc(sp.label)+"</em>",$("nfcSpeciesConf").textContent=sp.confidence}function compute(){var ha=areaHa();if(ha<=0)return null;var sp=SPECIES[state.species],rate=parseFloat(state.rate);if(!(rate>0))return{needRate:!0};if(sp.stock&&Math.abs(rate-sp.stock.v)<.5)return{stockMisuse:!0};var estF=ESTABLISHMENT[state.est],recF=state.recovery/100,nFixed=rate*estF*ha,nCredit=nFixed*recF,ureaKg=nCredit/UREA_N,sacks=ureaKg/SACK,price=parseFloat(state.price);return price>=0||(price=0),{ha,rate,nFixed,nCredit,ureaKg,sacks,cost:sacks*price}}function computeOk(){var o=compute();return o&&!o.needRate&&!o.stockMisuse?o:null}function isPlanning(){var sp=SPECIES[state.species];return!state.rateTouched&&!!sp.planning&&parseFloat(state.rate)===annualFrom(sp.planning)}function rateLabel(){return isPlanning()?"un supuesto de planificaci\u00f3n, no una medici\u00f3n":"su cifra"}function render(){var sp=SPECIES[state.species];$("nfcRecoveryVal").textContent=state.recovery+"\u00a0por ciento ("+recoveryLabel(state.recovery)+")",$("nfcRecovery").setAttribute("aria-valuetext",state.recovery+"\u00a0por ciento, "+recoveryLabel(state.recovery)),renderSpeciesImage();var o=compute(),gross=$("nfcRGross"),gsub=$("nfcRGrossSub"),credit=$("nfcRCredit"),cost=$("nfcRCost"),viz=$("nfcViz");if(!o){gross.textContent="Introduzca una superficie mayor que cero",gsub.textContent="",credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}if(o.needRate){gross.textContent="Introduzca la cifra anual de nitr\u00f3geno con la que usted planifica",gsub.textContent=sp.note,credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}if(o.stockMisuse){gross.textContent="Esa cifra es una reserva, no una tasa anual",gsub.textContent="Unos "+sp.stock.v+" kg N/ha corresponden al nitr\u00f3geno de la biomasa indicado para esta especie. La calculadora no usa una reserva como cifra anual, as\u00ed que introduzca en su lugar una cifra anual en kg N/ha/a\u00f1o.",credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}var areaTxt=nf(state.area)+"\u00a0"+(state.unit==="ac"?"acres":"ha");gross.textContent="Unos "+nf(o.nFixed)+"\u00a0kg N aportados al a\u00f1o",gsub.textContent="en "+areaTxt+" de "+cropLabel(state.crop)+" con "+sp.label+", usando "+nf(o.rate,1)+"\u00a0kg N/ha/a\u00f1o ("+rateLabel()+")",credit.innerHTML="<strong>Cr\u00e9dito potencial equivalente en urea:</strong> unos "+nf(o.sacks,1)+"\u00a0sacos ("+nf(o.ureaKg)+"\u00a0kg de urea) al a\u00f1o, con un factor de recuperaci\u00f3n del "+state.recovery+"\u00a0por ciento.",cost.textContent="Costo de urea compensado estimado: unos "+money(o.cost)+" al a\u00f1o (a su precio)",viz.hidden=!1,$("nfcVizGrossVal").textContent=nf(o.nFixed)+"\u00a0kg N",$("nfcVizCreditVal").textContent=nf(o.nCredit)+"\u00a0kg N",$("nfcVizCreditBar").style.width=state.recovery+"%",updateWa(o),renderAssumptions()}function renderAssumptions(){var sp=SPECIES[state.species],r=parseFloat(state.rate),h=[];h.push("<div class='nfc-spec-note'><strong>"+esc(sp.label)+"</strong> &middot; <span class='nfc-conf'>"+esc(sp.confidence)+"</span></div>"),h.push("<p>Cifra anual usada: <strong>"+(r>0?nf(r,1)+"\u00a0"+UNIT_RATE:"ninguna introducida")+"</strong>"+(r>0?" ("+rateLabel()+")":"")+".</p>"),h.push("<p>Cifra anual medida: "+(sp.measured?esc(sp.measured.basis):"ninguna verificada para esta selecci\u00f3n.")+"</p>"),h.push("<p>Proporci\u00f3n del nitr\u00f3geno procedente de la fijaci\u00f3n (Ndfa, solo como contexto, no se usa en el c\u00e1lculo): "+(sp.ndfa?sp.ndfa.v[0]+" a "+sp.ndfa.v[1]+"\u00a0por ciento, "+esc(sp.ndfa.basis)+".":"no establecida.")+"</p>"),h.push("<p>Reserva de nitr\u00f3geno en la biomasa: "+(sp.stock?"unos "+sp.stock.v+" "+sp.stock.unit+", "+esc(sp.stock.basis)+". Una reserva no es una tasa anual y aqu\u00ed nunca se usa como tal.":"no establecida.")+"</p>"),h.push("<p>"+esc(sp.note)+"</p>"),h.push("<p>Factor de establecimiento aplicado: <strong>"+nf(ESTABLISHMENT[state.est],2)+"</strong> ("+EST_LABEL[state.est]+"). Factor de recuperaci\u00f3n: <strong>"+state.recovery+"\u00a0por ciento</strong> ("+recoveryLabel(state.recovery)+").</p>"),$("nfcAssumeBody").innerHTML=h.join("")}function resultLines(o){return"Cultivo: "+cropLabel(state.crop)+`
Superficie: `+nf(state.area)+" "+(state.unit==="ac"?"acres":"ha")+`
Cultivo de cobertura: `+SPECIES[state.species].label+`
Cifra anual usada: `+nf(o.rate,1)+"\u00a0kg N/ha/a\u00f1o ("+rateLabel()+`)
Establecimiento: `+EST_LABEL[state.est]+", recuperaci\u00f3n "+state.recovery+`\u00a0por ciento
Nitr\u00f3geno aportado: unos `+nf(o.nFixed)+`\u00a0kg N/a\u00f1o
Cr\u00e9dito potencial equivalente en urea: unos `+nf(o.sacks,1)+"\u00a0sacos ("+nf(o.ureaKg)+`\u00a0kg de urea)/a\u00f1o
Costo de urea compensado estimado: unos `+money(o.cost)+"/a\u00f1o"}function updateWa(o){var msg=o?"Hola "+CONFIG.brandShort+`, us\u00e9 su Calculadora de fijaci\u00f3n de nitr\u00f3geno.
`+resultLines(o)+`
Por favor, recomi\u00e9ndenme un plan de semillas de cobertura y env\u00edenme una cotizaci\u00f3n.`:"Hola "+CONFIG.brandShort+", quisiera una cotizaci\u00f3n de semillas de cobertura.";$("nfcWa").setAttribute("href","https://wa.me/"+CONFIG.wa+"?text="+encodeURIComponent(msg)+"&utm_source=tool&utm_medium=calculator&utm_campaign=nitrogen_calculator")}function copyResult(){var o=computeOk(),text=o?`Estimaci\u00f3n de fijaci\u00f3n de nitr\u00f3geno
`+resultLines(o):"Estimaci\u00f3n de fijaci\u00f3n de nitr\u00f3geno: introduzca sus datos en la calculadora.";navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(text).then(flash,fallback.bind(null,text)):fallback(text),pushEvent("tool_copy_result")}function flash(){var b=$("nfcCopy"),t=b.textContent;b.textContent="Copiado",setTimeout(function(){b.textContent=t},1400)}function fallback(text){try{var ta=document.createElement("textarea");ta.value=text,document.body.appendChild(ta),ta.select(),document.execCommand("copy"),document.body.removeChild(ta),flash()}catch{}}function leadValid(){if($("nfcLeadUrl").value)return!1;var name=$("nfcLeadName").value.trim(),email=$("nfcLeadEmail").value.trim(),phone,okEmail=/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);return name?okEmail?(phone=(function(){var el=$("nfcLeadPhone"),raw=el?el.value.trim():"",iti=el&&window.intlTelInput&&window.intlTelInput.getInstance?window.intlTelInput.getInstance(el):null,ok=null,full="",cd=null;if(iti)try{ok=iti.isValidNumber(),full=iti.getNumber()||"",cd=iti.getSelectedCountryData()}catch{}return ok!==!0&&ok!==!1&&(ok=/^[+]?[0-9][0-9 ().-]{6,18}$/.test(raw)),full||(full=(cd&&cd.dialCode&&raw.charAt(0)!=="+"?"+"+cd.dialCode+" ":"")+raw),raw&&ok?full:""})())?{name,email,phone}:(formMsg("Introduzca un n\u00famero de tel\u00e9fono v\u00e1lido y elija el c\u00f3digo de su pa\u00eds.",!0),!1):(formMsg("Introduzca una direcci\u00f3n de correo electr\u00f3nico v\u00e1lida.",!0),!1):(formMsg("Introduzca su nombre.",!0),!1)}function formMsg(t,err){var el=$("nfcFormMsg");el.textContent=t,el.className="nfc-form-msg "+(err?"err":"ok")}function leadText(lead){var o=computeOk(),s="Nombre: "+lead.name+`
Empresa: `+($("nfcLeadCompany").value.trim()||"-")+`
Correo electr\u00f3nico: `+lead.email+`
Tel\u00e9fono o WhatsApp: `+lead.phone+`
Pa\u00eds: `+($("nfcLeadCountry").value.trim()||"-")+`
Mensaje: `+($("nfcLeadMsg").value.trim()||"-")+`
`;return o&&(s+=`
Resultado de la calculadora
`+resultLines(o)),s}function leadWhatsApp(){var lead=leadValid();if(lead){var msg="Hola "+CONFIG.brandShort+`, quisiera m\u00e1s informaci\u00f3n.

`+leadText(lead);window.open("https://wa.me/"+CONFIG.wa+"?text="+encodeURIComponent(msg)+"&utm_source=tool&utm_medium=calculator&utm_campaign=nitrogen_lead","_blank","noopener"),formMsg("Abriendo WhatsApp con sus datos.",!1),pushEvent("tool_lead_whatsapp")}}function leadEmail(){var lead=leadValid();if(lead){var subject="Consulta sobre cultivos de cobertura de "+lead.name,body="Hola "+CONFIG.brandShort+`,

Quisiera m\u00e1s informaci\u00f3n.

`+leadText(lead);window.location.href="mailto:"+CONFIG.email+"?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(body),formMsg("Abriendo su aplicaci\u00f3n de correo con sus datos.",!1),pushEvent("tool_lead_email")}}var started=!1;function pushEvent(name){var payload={event:name,tool_name:"nitrogen_fixation_calculator",crop:state.crop,species:state.species,area_ha:Number(areaHa().toFixed(2)),recovery:state.recovery,rate_source:isPlanning()?"planning_assumption":"user",region:CONFIG.defaultCurrency==="PHP"?"PH":"MY"};window.dataLayer&&window.dataLayer.push&&window.dataLayer.push(payload)}function applyConfig(){for(var names=document.querySelectorAll(".nfc-brandname"),i=0;i<names.length;i++)names[i].textContent=CONFIG.brand;$("nfcCurrency").value=CONFIG.defaultCurrency,state.currency=CONFIG.defaultCurrency,state.priceTouched||(state.price=CURRENCY[CONFIG.defaultCurrency].def,$("nfcPrice").value=state.price),applyLinks()}function applyLinks(){var all=document.querySelector(".nfc-link-all");all&&all.setAttribute("href",CONFIG.base+CONFIG.links.all);var act=document.querySelector(".nfc-link-activator");act&&act.setAttribute("href",CONFIG.base+CONFIG.links.activator);var spLink=document.querySelector(".nfc-link-species");spLink&&spLink.setAttribute("href",CONFIG.base+(CONFIG.links[state.species]||CONFIG.links.all))}var timer=null;function onChange(){state.area=$("nfcArea").value,state.unit=$("nfcUnit").value,state.crop=$("nfcCrop").value,state.species!==$("nfcSpecies").value&&(state.species=$("nfcSpecies").value,state.rate=(function(p){return p??""})(annualFrom(SPECIES[state.species].planning)),state.rateTouched=!1,$("nfcRate").value=state.rate),state.recovery=parseInt($("nfcRecovery").value,10),state.currency=$("nfcCurrency").value,applyLinks(),clearTimeout(timer),timer=setTimeout(function(){render(),pushEvent("tool_calculate")},250)}$("nfcArea").addEventListener("input",onChange),$("nfcRate").addEventListener("input",function(){state.rate=$("nfcRate").value,state.rateTouched=!0,onChange()}),$("nfcUnit").addEventListener("change",onChange),$("nfcCrop").addEventListener("change",onChange),$("nfcSpecies").addEventListener("change",onChange),$("nfcRecovery").addEventListener("input",onChange),$("nfcPrice").addEventListener("input",function(){state.priceTouched=!0,state.price=$("nfcPrice").value,onChange()}),$("nfcCurrency").addEventListener("change",function(){state.currency=$("nfcCurrency").value,state.priceTouched||(state.price=CURRENCY[state.currency].def,$("nfcPrice").value=state.price),onChange()});var estBtns=$("nfcEst").querySelectorAll("button");Array.prototype.forEach.call(estBtns,function(btn){btn.addEventListener("click",function(){Array.prototype.forEach.call(estBtns,function(b){b.setAttribute("aria-pressed","false")}),btn.setAttribute("aria-pressed","true"),state.est=btn.getAttribute("data-est"),onChange()})}),$("nfcCopy").addEventListener("click",copyResult),$("nfcWa").addEventListener("click",function(){pushEvent("tool_whatsapp_click")}),$("nfcLeadWa").addEventListener("click",leadWhatsApp),$("nfcLeadEmailBtn").addEventListener("click",leadEmail),$("nfcAccProspect").addEventListener("toggle",function(){this.open&&pushEvent("tool_lead_open")}),$("nfcAccAssume").addEventListener("toggle",function(){this.open&&pushEvent("tool_assumptions_open")}),$("nfcAccMethod").addEventListener("toggle",function(){this.open&&pushEvent("tool_sources_open")}),applyConfig(),render(),pushEvent("tool_view")})()}}document.readyState!=="loading"?boot():document.addEventListener("DOMContentLoaded",boot)})():(function(){var HTML=`<div class="nfc-tool" id="nfcTool">

  <div class="nfc-card">
    <div class="nfc-field">
      <label class="nfc-label" for="nfcArea">Plantation area</label>
      <div class="nfc-row">
        <span class="nfc-grow"><input type="number" id="nfcArea" min="0" step="any" inputmode="decimal" value="10" aria-label="Plantation area value"></span>
        <span class="nfc-shrink">
          <label class="nfc-vh" for="nfcUnit">Area unit</label>
          <select id="nfcUnit"><option value="ha">hectares</option><option value="ac">acres</option></select>
        </span>
      </div>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcCrop">Main crop</label>
      <select id="nfcCrop">
        <option value="oil_palm">Oil palm</option>
        <option value="rubber">Rubber</option>
        <option value="durian">Durian</option>
        <option value="coconut">Coconut</option>
        <option value="cacao">Cacao</option>
        <option value="banana">Banana</option>
        <option value="other">Other tropical crop</option>
      </select>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcSpecies">Cover crop species or mix</label>
      <select id="nfcSpecies">
        <option value="mpob_mix">MPOB mixture (PJ + CP + CC)</option>
        <option value="mucuna_bracteata">Mucuna bracteata (MB)</option>
        <option value="pueraria" selected>Pueraria (PJ)</option>
        <option value="calopogonium_mucunoides">Calopogonium mucunoides (CM)</option>
        <option value="centrosema_pubescens">Centrosema pubescens (CP)</option>
        <option value="calopogonium_caeruleum">Calopogonium caeruleum (CC)</option>
      </select>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcRate">Annual nitrogen figure you plan with (kg N/ha/yr)</label>
      <input type="number" id="nfcRate" min="0" max="400" step="any" inputmode="decimal" value="150" aria-describedby="nfcRateHelp">
      <p class="nfc-help" id="nfcRateHelp">For Pueraria this starts at 150, a planning assumption rather than a measurement. No verified annual rate exists for the other species or the mix, so enter a figure from your agronomist or your own site data. A biomass-nitrogen stock (kg N/ha) is not an annual rate and is not accepted here.</p>
    </div>

    <div class="nfc-field">
      <span class="nfc-label" id="nfcEstLabel">Establishment and stand age</span>
      <div class="nfc-seg" role="group" aria-labelledby="nfcEstLabel" id="nfcEst">
        <button type="button" data-est="partial" aria-pressed="false">Partial or mature shaded</button>
        <button type="button" data-est="good" aria-pressed="true">Good or mid-age</button>
        <button type="button" data-est="full" aria-pressed="false">Full or immature</button>
      </div>
      <p class="nfc-help">Older, shaded stands hold less ground cover and fix less nitrogen.</p>
    </div>

    <div class="nfc-field">
      <div class="nfc-slider-head">
        <label class="nfc-label" for="nfcRecovery">Nitrogen credit captured</label>
        <span class="nfc-slider-val" id="nfcRecoveryVal">40 percent</span>
      </div>
      <input type="range" id="nfcRecovery" min="25" max="60" step="5" value="40" aria-describedby="nfcRecoveryHelp">
      <p class="nfc-help" id="nfcRecoveryHelp">The share of fixed nitrogen counted as fertiliser-replacement value. Default 40 percent is a conservative planning estimate.</p>
    </div>

    <div class="nfc-field">
      <label class="nfc-label" for="nfcPrice">Your urea price (per 50 kg sack)</label>
      <div class="nfc-row">
        <span class="nfc-shrink">
          <label class="nfc-vh" for="nfcCurrency">Currency</label>
          <select id="nfcCurrency">
            <option value="MYR">MYR (Malaysian Ringgit)</option>
            <option value="PHP">PHP (Philippine Peso)</option>
            <option value="IDR">IDR (Indonesian Rupiah)</option>
            <option value="THB">THB (Thai Baht)</option>
            <option value="VND">VND (Vietnamese Dong)</option>
            <option value="INR">INR (Indian Rupee)</option>
            <option value="SGD">SGD (Singapore Dollar)</option>
            <option value="USD">USD (US Dollar)</option>
            <option value="EUR">EUR (Euro)</option>
          </select>
        </span>
        <span class="nfc-grow"><input type="number" id="nfcPrice" min="0" step="any" inputmode="decimal" value="130" aria-label="Urea price per 50 kg sack"></span>
      </div>
      <p class="nfc-help">Enter your own urea cost. This is your input price, not a Chemiseed product price.</p>
    </div>
  </div>

  <div class="nfc-card nfc-species" id="nfcSpeciesCard">
    <div class="nfc-species-imgwrap" id="nfcSpeciesImgWrap"></div>
    <div class="nfc-species-meta">
      <h2 id="nfcSpeciesName">Pueraria (PJ)</h2>
      <span class="nfc-conf" id="nfcSpeciesConf"></span>
    </div>
  </div>

  <div class="nfc-result" id="nfcResult" aria-live="polite">
    <p class="nfc-r-amt" id="nfcRGross">Enter your details</p>
    <p class="nfc-r-sub" id="nfcRGrossSub"></p>

    <div class="nfc-viz" id="nfcViz" hidden>
      <div class="nfc-viz-row">
        <div class="nfc-viz-head"><span>Nitrogen contributed</span><span id="nfcVizGrossVal"></span></div>
        <div class="nfc-bar"><div class="nfc-bar-fill alt" id="nfcVizGrossBar" style="width:100%"></div></div>
      </div>
      <div class="nfc-viz-row">
        <div class="nfc-viz-head"><span>Counted as fertiliser credit</span><span id="nfcVizCreditVal"></span></div>
        <div class="nfc-bar"><div class="nfc-bar-fill" id="nfcVizCreditBar" style="width:40%"></div></div>
      </div>
    </div>

    <p class="nfc-r-line" id="nfcRCredit"></p>
    <p class="nfc-r-cost" id="nfcRCost"></p>
  </div>

  <div class="nfc-btnrow">
    <a class="nfc-btn nfc-btn-primary" id="nfcWa" href="#" target="_blank" rel="noopener">Get a cover crop seed quote</a>
    <button class="nfc-btn nfc-btn-secondary" id="nfcCopy" type="button">Copy this result</button>
  </div>

  <details class="nfc-acc" id="nfcAccProspect">
    <summary>Request more information from our team</summary>
    <div class="nfc-acc-body">
      <p>Send us your details with your result and we will follow up with a recommendation and quote. Your inputs above are included automatically.</p>
      <form id="nfcForm" novalidate>
        <div class="nfc-form-grid">
          <div>
            <label class="nfc-label" for="nfcLeadName">Name</label>
            <input type="text" id="nfcLeadName" autocomplete="name" required>
          </div>
          <div>
            <label class="nfc-label" for="nfcLeadCompany">Company</label>
            <input type="text" id="nfcLeadCompany" autocomplete="organization">
          </div>
          <div>
            <label class="nfc-label" for="nfcLeadEmail">Email</label>
            <input type="email" id="nfcLeadEmail" autocomplete="email" required>
          </div><div><label class="nfc-label" for="nfcLeadPhone">Phone or WhatsApp</label><input type="tel" id="nfcLeadPhone" autocomplete="tel" required></div>
          <div>
            <label class="nfc-label" for="nfcLeadCountry">Country</label>
            <input type="text" id="nfcLeadCountry" autocomplete="country-name">
          </div>
          <div class="nfc-span2">
            <label class="nfc-label" for="nfcLeadMsg">Message (optional)</label>
            <textarea id="nfcLeadMsg" placeholder="Tell us about your plantation or what you need."></textarea>
          </div>
          <div class="nfc-honey" aria-hidden="true">
            <label for="nfcLeadUrl">Do not fill this field</label>
            <input type="text" id="nfcLeadUrl" tabindex="-1" autocomplete="off">
          </div>
        </div>
        <div class="nfc-btnrow">
          <button class="nfc-btn nfc-btn-primary" type="button" id="nfcLeadWa">Send via WhatsApp</button>
          <button class="nfc-btn nfc-btn-secondary" type="button" id="nfcLeadEmailBtn">Send via email</button>
        </div>
        <p class="nfc-form-msg" id="nfcFormMsg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </details>

  <details class="nfc-acc" id="nfcAccAssume">
    <summary>Assumptions for the species you selected</summary>
    <div class="nfc-acc-body" id="nfcAssumeBody"></div>
  </details>

  <details class="nfc-acc" id="nfcAccMethod">
    <summary>How the calculation works, and the nitrogen terms behind it</summary>
    <div class="nfc-acc-body">
      <p>The calculation runs in five steps:</p>
      <ul>
        <li>Nitrogen contributed = the annual nitrogen figure you plan with (kg N/ha/yr) x establishment factor x area.</li>
        <li>Nitrogen credit = nitrogen contributed x the recovery factor you set.</li>
        <li>Urea-equivalent = nitrogen credit / 0.46 (urea is about 46 percent nitrogen).</li>
        <li>Sacks = urea-equivalent kilograms / 50 (a 50 kg sack).</li>
        <li>Cost offset = sacks x your urea price.</li>
      </ul>
      <p>Why a recovery factor: only a part of the nitrogen a legume fixes reaches the tree crop in a season. Some is held in soil organic matter, some is lost to leaching or volatilization. First-season recovery is often only 10 to 30 percent, and managed multi-season recycling sits in the 0.2 to 0.6 range, so the tool counts a conservative share rather than assuming a one-for-one urea swap.</p>
      <p>Four nitrogen terms are kept separate, because mixing them is the most common error:</p>
      <ul>
        <li>Percent Ndfa: the share of the plant's nitrogen that came from the air. A percentage, not a per-hectare amount.</li>
        <li>Annual nitrogen input by fixation: kilograms fixed per hectare per year. This is the only figure used for savings.</li>
        <li>Total biomass nitrogen: the nitrogen standing in the whole plant at one time. A stock, usually larger, and not an annual rate. The calculator never accepts a stock (kg N/ha) as the annual figure (kg N/ha/yr).</li>
        <li>Nitrogen transferred to the crop: the fraction the tree actually takes up in a season.</li>
      </ul>
      <p>Soil nitrate matters: legumes fix less on nitrogen-rich soil, because they take up cheaper soil nitrogen instead of fixing it. For context, immature oil palm typically receives about 48 to 90 kg of mineral nitrogen per hectare per year, which sets a realistic ceiling on what a cover can offset.</p>
      <p>Sources include MPOB Oil Palm Bulletin 60 (Mucuna, 15N isotope dilution), Pipai et al. 2023 (Plant and Soil), and Clermont-Dauphin et al. 2016 (Pueraria in rubber).</p>
    </div>
  </details>

  <div class="nfc-card nfc-related">
    <h2>Cover crop seeds</h2>
    <p id="nfcRelated">Browse <a class="nfc-link-all" href="#">all cover crop seeds</a> or view the <a class="nfc-link-species" href="#">species you selected</a>. For faster establishment, pair with <a class="nfc-link-activator" href="#">Seed Activator</a>.</p>
  </div>

  <div class="nfc-card nfc-faq">
    <h2>Common questions</h2>
    <h3>How much nitrogen does Mucuna bracteata fix under oil palm?</h3>
    <p>A 15N isotope-dilution study under three-year-old oil palm on Jawa Series soil in Malaysia found that Mucuna bracteata drew 67 to 84 percent of its nitrogen from the air (Cheah, Zaharah and Aminuddin, 2010). No single routine annual fixation rate is asserted for it, so the calculator asks you for the annual figure you plan with.</p>
    <h3>Can legume cover crops replace urea fertiliser?</h3>
    <p>They offset a meaningful share rather than replacing it outright. Only part of the fixed nitrogen reaches the crop in a season, which is why this tool applies a conservative recovery factor and reports a potential urea-equivalent credit, not a guaranteed replacement.</p>
    <h3>Why is biomass nitrogen different from annual nitrogen fixation?</h3>
    <p>Biomass nitrogen is the total standing in the plant at one time, built up over several seasons and including soil-derived nitrogen. Annual fixation is the new atmospheric nitrogen added each year. Only the annual figure should drive a fertiliser-savings estimate.</p>
    <h3>Which cover crop fixes the most nitrogen?</h3>
    <p>The published figures measure different things and cannot be ranked. For Pueraria, up to 250 kg N per hectare per year accumulated in above-ground biomass in one trial under young rubber in northeast Thailand (Clermont-Dauphin et al. 2016). For Mucuna bracteata, the share of its nitrogen drawn from the air, 67 to 84 percent. For Calopogonium mucunoides and Centrosema pubescens, no verified species-specific nitrogen figure is published.</p>
  </div>

  <p class="nfc-disclaimer">This calculator provides a planning estimate based on the annual nitrogen figure you enter and your own assumptions. Actual field performance depends on soil condition, rainfall, crop age, management, and establishment quality. Use it for screening and quotation guidance, not as a substitute for a site-specific agronomic recommendation.</p>

</div>`,LD=[`{
  "@context":"https://schema.org",
  "@type":"WebApplication",
  "name":"Nitrogen Fixation and Urea-Equivalent Credit Calculator",
  "applicationCategory":"BusinessApplication",
  "operatingSystem":"Web",
  "offers":{"@type":"Offer","price":"0","priceCurrency":"MYR"},
  "provider":{"@type":"Organization","name":"Chemiseed Sdn. Bhd.","url":"https://chemiseed.com"},
  "description":"Estimates the nitrogen a tropical legume cover crop could contribute from the annual figure you plan with, and a conservative urea-equivalent credit, for oil palm, rubber, and other tropical crops."
}`,`{
  "@context":"https://schema.org",
  "@type":"HowTo",
  "name":"How to estimate the urea-equivalent nitrogen credit from a legume cover crop",
  "step":[
    {"@type":"HowToStep","name":"Nitrogen contributed","text":"Multiply the annual nitrogen figure you plan with (kg N per hectare per year) by an establishment factor and by your area in hectares. A biomass-nitrogen stock is never used as the annual figure."},
    {"@type":"HowToStep","name":"Apply a recovery factor","text":"Multiply the nitrogen contributed by a conservative recovery factor, since only part of fixed nitrogen reaches the crop in a season."},
    {"@type":"HowToStep","name":"Convert to urea","text":"Divide the nitrogen credit by 0.46, the nitrogen content of urea, to get urea-equivalent kilograms, then divide by 50 for sacks."},
    {"@type":"HowToStep","name":"Convert to cost","text":"Multiply the urea-equivalent sacks by your urea price for the estimated cost offset."}
  ]
}`,`{
  "@context":"https://schema.org",
  "@type":"FAQPage",
  "mainEntity":[
    {"@type":"Question","name":"How much nitrogen does Mucuna bracteata fix under oil palm?","acceptedAnswer":{"@type":"Answer","text":"A 15N isotope-dilution study under three-year-old oil palm on Jawa Series soil in Malaysia found that Mucuna bracteata drew 67 to 84 percent of its nitrogen from the air (Cheah, Zaharah and Aminuddin, 2010). No single routine annual fixation rate is asserted for it."}},
    {"@type":"Question","name":"Can legume cover crops replace urea fertiliser?","acceptedAnswer":{"@type":"Answer","text":"They offset a meaningful share rather than replacing it outright, because only part of the fixed nitrogen reaches the crop in a season. A conservative recovery factor gives a potential urea-equivalent credit, not a guaranteed replacement."}},
    {"@type":"Question","name":"Why is biomass nitrogen different from annual nitrogen fixation?","acceptedAnswer":{"@type":"Answer","text":"Biomass nitrogen is the total standing in the plant at one time, accumulated over seasons and including soil nitrogen. Annual fixation is the new atmospheric nitrogen added each year, and only the annual figure should drive a fertiliser-savings estimate."}},
    {"@type":"Question","name":"Which cover crop fixes the most nitrogen?","acceptedAnswer":{"@type":"Answer","text":"The published figures measure different things and cannot be ranked: up to 250 kg N per hectare per year accumulated in above-ground Pueraria biomass in one trial under young rubber in northeast Thailand (Clermont-Dauphin et al. 2016); 67 to 84 percent of Mucuna bracteata nitrogen drawn from the air; for Calopogonium mucunoides and Centrosema pubescens, no verified species-specific nitrogen figure is published."}}
  ]
}`];function boot(){if(!document.getElementById("nfcTool")){var st=document.createElement("style");st.textContent=CSS,document.head.appendChild(st);var host=document.getElementById("nfc-chemiseed-root")||document.body;host.insertAdjacentHTML("beforeend",HTML),LD.forEach(function(j){var s=document.createElement("script");s.type="application/ld+json",s.textContent=j,document.head.appendChild(s)}),(function(){"use strict";var CONFIG={brand:"Chemiseed Sdn. Bhd.",brandShort:"Chemiseed",wa:CSLOC.wa,email:"info@chemiseed.com",base:CSLOC.base,defaultCurrency:"MYR",allowedHosts:["chemiseed.com","kudzuseeds.com"],links:{all:"/collections/cover-crop-seeds",activator:"/products/seed-activator",mucuna_bracteata:"/products/mucuna-bracteata-mb",pueraria:"/products/pueraria-javanica-pj",calopogonium_mucunoides:"/products/calopogonium-mucunoides-cm",centrosema_pubescens:"/products/centrosema-pubescens-cp",calopogonium_caeruleum:"/products/calopogonium-caeruleum-cc",mpob_mix:"/collections/cover-crop-seeds"},images:{mpob_mix:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-pueraria-javanica-pj-7206742.jpg?v=1752388976",mucuna_bracteata:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-mucuna-bracteata-mb-3116690.jpg?v=1752388976",pueraria:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-pueraria-javanica-pj-7206742.jpg?v=1752388976",calopogonium_mucunoides:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-calopogonium-mucunoides-cm-1387940.jpg?v=1752388976",centrosema_pubescens:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-centrosema-pubescens-cp-1400424.jpg?v=1752388977",calopogonium_caeruleum:"https://cdn.shopify.com/s/files/1/0015/5992/0727/files/cover-crop-seeds-calopogonium-caeruleum-cc-9923214.jpg?v=1752388977"}};(function(){var host2=(location.hostname||"").replace(/^www\./,"").toLowerCase(),preview=location.protocol==="file:"||host2==="localhost"||host2==="127.0.0.1"||host2==="",ok=preview||CONFIG.allowedHosts.some(function(d){return host2===d||host2.endsWith("."+d)});if(!ok){var t=document.getElementById("nfcTool");throw t&&(t.innerHTML='<div class="nfc-card"><h2>Tool unavailable</h2><p>This calculator is licensed for use on the official Chemiseed Sdn. Bhd. and Kudzu Seeds Trading websites.</p></div>'),new Error("nfc: host not permitted")}})();var UNIT_RATE="kg N/ha/yr",UNIT_STOCK="kg N/ha",SPECIES={mpob_mix:{label:"MPOB mixture (PJ + CP + CC)",confidence:"No verified figure for this mix",measured:null,planning:null,ndfa:null,stock:null,note:"No verified nitrogen figure exists for this mix, and field contribution is not a seed-ratio average. Enter the annual figure you plan with."},mucuna_bracteata:{label:"Mucuna bracteata (MB)",confidence:"Ndfa measured; no annual rate",measured:null,planning:null,ndfa:{v:[67,84],basis:"15N isotope dilution under three-year-old oil palm on Jawa Series soil, Malaysia (Cheah, Zaharah and Aminuddin 2010, Oil Palm Bulletin 60)"},stock:null,note:"No single routine annual fixation rate is asserted for Mucuna bracteata. Enter a figure from your agronomist or your own site data."},pueraria:{label:"Pueraria (PJ)",confidence:"One measured trial",measured:{v:250,unit:UNIT_RATE,basis:"up to 250 kg N/ha/yr accumulated in above-ground biomass in one trial under young rubber in northeast Thailand, 85 to 93 percent from fixation (Clermont-Dauphin et al. 2016). Expect less under a closing canopy or on drought-prone ground."},planning:{v:150,unit:UNIT_RATE},ndfa:{v:[85,93],basis:"the same trial"},stock:null,note:"The 150 pre-filled for Pueraria is a planning assumption, not a measured value. Replace it with your own figure if you have one."},calopogonium_mucunoides:{label:"Calopogonium mucunoides (CM)",confidence:"No verified annual rate",measured:null,planning:null,ndfa:null,stock:null,note:"No verified annual fixation rate exists for Calopogonium mucunoides. Enter a figure from your agronomist or your own site data."},centrosema_pubescens:{label:"Centrosema pubescens (CP)",confidence:"No verified annual rate",measured:null,planning:null,ndfa:null,stock:null,note:"No verified annual fixation rate exists for Centrosema pubescens. Enter a figure from your agronomist or your own site data."},calopogonium_caeruleum:{label:"Calopogonium caeruleum (CC)",confidence:"No verified annual rate",measured:null,planning:null,ndfa:{v:[28,75],basis:"one survey of oil palm plantations in Papua New Guinea (Pipai et al. 2023, Plant and Soil 491)"},stock:null,note:"No single species-specific annual fixation rate is currently published from verified evidence. Enter a figure from your agronomist or your own site data."}};function annualFrom(rec){if(!rec)return null;if(rec.unit!==UNIT_RATE)throw new Error("nfc: a "+rec.unit+" value cannot populate a field expecting "+UNIT_RATE);return rec.v}Object.keys(SPECIES).forEach(function(k){var sp=SPECIES[k];if([sp.measured,sp.planning].forEach(function(r){if(r&&r.unit!==UNIT_RATE)throw new Error("nfc: annual field of "+k+" holds "+r.unit)}),sp.stock&&sp.stock.unit!==UNIT_STOCK)throw new Error("nfc: stock field of "+k+" holds "+sp.stock.unit)});var ESTABLISHMENT={partial:.4,good:.7,full:1},EST_LABEL={partial:"Partial or mature shaded",good:"Good or mid-age",full:"Full or immature"},UREA_N=.46,SACK=50,HA_PER_ACRE=.404686,CURRENCY={MYR:{def:130},PHP:{def:1700},IDR:{def:25e4},THB:{def:800},VND:{def:6e5},INR:{def:300},SGD:{def:40},USD:{def:30},EUR:{def:28}},state={area:10,unit:"ha",crop:"oil_palm",species:"pueraria",rate:150,rateTouched:!1,est:"good",recovery:40,currency:CONFIG.defaultCurrency,price:CURRENCY[CONFIG.defaultCurrency].def,priceTouched:!1},$=function(id){return document.getElementById(id)};function nf(n,dp){return new Intl.NumberFormat(CSLOC.nl,{maximumFractionDigits:dp??0}).format(n)}function money(n){var v=Math.round(n);try{return new Intl.NumberFormat(CSLOC.nl,{style:"currency",currency:state.currency,maximumFractionDigits:0}).format(v)}catch{return state.currency+" "+nf(v)}}function areaHa(){var a=parseFloat(state.area);return a>0?state.unit==="ac"?a*HA_PER_ACRE:a:0}function esc(s){return String(s).replace(/[<>&"]/g,function(c){return{"<":"&lt;",">":"&gt;","&":"&amp;",'"':"&quot;"}[c]})}function recoveryLabel(v){return v<=25?"cautious":v>=55?"well-managed, optimistic":"conservative planning"}function cropLabel(c){var m={oil_palm:"oil palm",rubber:"rubber",durian:"durian",coconut:"coconut",cacao:"cacao",banana:"banana",other:"tropical crop"};return m[c]||"crop"}function placeholderSvg(label){var initials=label.replace(/[^A-Za-z ]/g,"").split(/\s+/).slice(0,2).map(function(w){return w.charAt(0)}).join("").toUpperCase();return'<svg class="nfc-species-svg" viewBox="0 0 84 84" role="img" aria-label="'+esc(label)+'"><rect width="84" height="84" fill="var(--nfc-brand-dark)"/><path d="M42 20 C56 28 56 48 42 64 C28 48 28 28 42 20 Z" fill="#7ed3a6" opacity="0.9"/><line x1="42" y1="26" x2="42" y2="60" stroke="var(--nfc-brand-dark)" stroke-width="2"/><text x="42" y="79" text-anchor="middle" fill="#cdeadb" font-size="9" font-family="sans-serif">'+esc(initials)+"</text></svg>"}function renderSpeciesImage(){var sp=SPECIES[state.species],wrap=$("nfcSpeciesImgWrap"),url=CONFIG.images[state.species];if(url){var img=new Image;img.alt=sp.label+" cover crop seed",img.loading="lazy",img.onerror=function(){wrap.innerHTML=placeholderSvg(sp.label)},img.src=url,wrap.innerHTML="",wrap.appendChild(img)}else wrap.innerHTML=placeholderSvg(sp.label);$("nfcSpeciesName").innerHTML=state.species==="mpob_mix"?esc(sp.label):"<em>"+esc(sp.label)+"</em>",$("nfcSpeciesConf").textContent=sp.confidence}function compute(){var ha=areaHa();if(ha<=0)return null;var sp=SPECIES[state.species],rate=parseFloat(state.rate);if(!(rate>0))return{needRate:!0};if(sp.stock&&Math.abs(rate-sp.stock.v)<.5)return{stockMisuse:!0};var estF=ESTABLISHMENT[state.est],recF=state.recovery/100,nFixed=rate*estF*ha,nCredit=nFixed*recF,ureaKg=nCredit/UREA_N,sacks=ureaKg/SACK,price=parseFloat(state.price);return price>=0||(price=0),{ha,rate,nFixed,nCredit,ureaKg,sacks,cost:sacks*price}}function computeOk(){var o=compute();return o&&!o.needRate&&!o.stockMisuse?o:null}function isPlanning(){var sp=SPECIES[state.species];return!state.rateTouched&&!!sp.planning&&parseFloat(state.rate)===annualFrom(sp.planning)}function rateLabel(){return isPlanning()?"a planning assumption, not a measurement":"your figure"}function render(){var sp=SPECIES[state.species];$("nfcRecoveryVal").textContent=state.recovery+" percent ("+recoveryLabel(state.recovery)+")",$("nfcRecovery").setAttribute("aria-valuetext",state.recovery+" percent, "+recoveryLabel(state.recovery)),renderSpeciesImage();var o=compute(),gross=$("nfcRGross"),gsub=$("nfcRGrossSub"),credit=$("nfcRCredit"),cost=$("nfcRCost"),viz=$("nfcViz");if(!o){gross.textContent="Enter an area above zero",gsub.textContent="",credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}if(o.needRate){gross.textContent="Enter the annual nitrogen figure you plan with",gsub.textContent=sp.note,credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}if(o.stockMisuse){gross.textContent="That figure is a stock, not an annual rate",gsub.textContent="About "+sp.stock.v+" kg N/ha is the biomass nitrogen reported for this species. The calculator does not use a stock as an annual figure, so enter an annual figure in kg N/ha/yr instead.",credit.textContent="",cost.textContent="",viz.hidden=!0,updateWa(null),renderAssumptions();return}var areaTxt=nf(state.area)+" "+(state.unit==="ac"?"acres":"ha");gross.textContent="About "+nf(o.nFixed)+" kg N per year contributed",gsub.textContent="across "+areaTxt+" of "+cropLabel(state.crop)+" with "+sp.label+", using "+nf(o.rate,1)+" kg N/ha/yr ("+rateLabel()+")",credit.innerHTML="<strong>Potential urea-equivalent credit:</strong> about "+nf(o.sacks,1)+" sacks ("+nf(o.ureaKg)+" kg urea) per year, at a "+state.recovery+" percent recovery factor.",cost.textContent="Estimated urea cost offset: about "+money(o.cost)+" per year (at your price)",viz.hidden=!1,$("nfcVizGrossVal").textContent=nf(o.nFixed)+" kg N",$("nfcVizCreditVal").textContent=nf(o.nCredit)+" kg N",$("nfcVizCreditBar").style.width=state.recovery+"%",updateWa(o),renderAssumptions()}function renderAssumptions(){var sp=SPECIES[state.species],r=parseFloat(state.rate),h=[];h.push("<div class='nfc-spec-note'><strong>"+esc(sp.label)+"</strong> &middot; <span class='nfc-conf'>"+esc(sp.confidence)+"</span></div>"),h.push("<p>Annual figure used: <strong>"+(r>0?nf(r,1)+" "+UNIT_RATE:"none entered")+"</strong>"+(r>0?" ("+rateLabel()+")":"")+".</p>"),h.push("<p>Measured annual figure: "+(sp.measured?esc(sp.measured.basis):"none verified for this selection.")+"</p>"),h.push("<p>Share of nitrogen from fixation (Ndfa, context only, not used in the calculation): "+(sp.ndfa?sp.ndfa.v[0]+" to "+sp.ndfa.v[1]+" percent, "+esc(sp.ndfa.basis)+".":"not established.")+"</p>"),h.push("<p>Biomass-nitrogen stock: "+(sp.stock?"about "+sp.stock.v+" "+sp.stock.unit+", "+esc(sp.stock.basis)+". A stock is not an annual rate and is never used as one here.":"not established.")+"</p>"),h.push("<p>"+esc(sp.note)+"</p>"),h.push("<p>Establishment factor applied: <strong>"+ESTABLISHMENT[state.est]+"</strong> ("+EST_LABEL[state.est]+"). Recovery factor: <strong>"+state.recovery+" percent</strong> ("+recoveryLabel(state.recovery)+").</p>"),$("nfcAssumeBody").innerHTML=h.join("")}function resultLines(o){return"Crop: "+cropLabel(state.crop)+`
Area: `+nf(state.area)+" "+(state.unit==="ac"?"acres":"ha")+`
Cover crop: `+SPECIES[state.species].label+`
Annual figure used: `+nf(o.rate,1)+" kg N/ha/yr ("+rateLabel()+`)
Establishment: `+EST_LABEL[state.est]+", recovery "+state.recovery+` percent
Nitrogen contributed: about `+nf(o.nFixed)+` kg N/year
Potential urea-equivalent credit: about `+nf(o.sacks,1)+" sacks ("+nf(o.ureaKg)+` kg urea)/year
Estimated urea cost offset: about `+money(o.cost)+"/year"}function updateWa(o){var msg=o?"Hi "+CONFIG.brandShort+`, I used your Nitrogen Fixation Calculator.
`+resultLines(o)+`
Please recommend a cover crop seed plan and quote.`:"Hi "+CONFIG.brandShort+", I would like a cover crop seed quote.";$("nfcWa").setAttribute("href","https://wa.me/"+CONFIG.wa+"?text="+encodeURIComponent(msg)+"&utm_source=tool&utm_medium=calculator&utm_campaign=nitrogen_calculator")}function copyResult(){var o=computeOk(),text=o?`Nitrogen fixation estimate
`+resultLines(o):"Nitrogen fixation estimate: enter your details on the calculator.";navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(text).then(flash,fallback.bind(null,text)):fallback(text),pushEvent("tool_copy_result")}function flash(){var b=$("nfcCopy"),t=b.textContent;b.textContent="Copied",setTimeout(function(){b.textContent=t},1400)}function fallback(text){try{var ta=document.createElement("textarea");ta.value=text,document.body.appendChild(ta),ta.select(),document.execCommand("copy"),document.body.removeChild(ta),flash()}catch{}}function leadValid(){if($("nfcLeadUrl").value)return!1;var name=$("nfcLeadName").value.trim(),email=$("nfcLeadEmail").value.trim(),phone,okEmail=/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);return name?okEmail?(phone=(function(){var el=$("nfcLeadPhone"),raw=el?el.value.trim():"",iti=el&&window.intlTelInput&&window.intlTelInput.getInstance?window.intlTelInput.getInstance(el):null,ok=null,full="",cd=null;if(iti)try{ok=iti.isValidNumber(),full=iti.getNumber()||"",cd=iti.getSelectedCountryData()}catch{}return ok!==!0&&ok!==!1&&(ok=/^[+]?[0-9][0-9 ().-]{6,18}$/.test(raw)),full||(full=(cd&&cd.dialCode&&raw.charAt(0)!=="+"?"+"+cd.dialCode+" ":"")+raw),raw&&ok?full:""})())?{name,email,phone}:(formMsg("Please enter a valid phone number and pick your country code.",!0),!1):(formMsg("Please enter a valid email address.",!0),!1):(formMsg("Please enter your name.",!0),!1)}function formMsg(t,err){var el=$("nfcFormMsg");el.textContent=t,el.className="nfc-form-msg "+(err?"err":"ok")}function leadText(lead){var o=computeOk(),s="Name: "+lead.name+`
Company: `+($("nfcLeadCompany").value.trim()||"-")+`
Email: `+lead.email+`
Phone or WhatsApp: `+lead.phone+`
Country: `+($("nfcLeadCountry").value.trim()||"-")+`
Message: `+($("nfcLeadMsg").value.trim()||"-")+`
`;return o&&(s+=`
Calculator result
`+resultLines(o)),s}function leadWhatsApp(){var lead=leadValid();if(lead){var msg="Hi "+CONFIG.brandShort+`, I would like more information.

`+leadText(lead);window.open("https://wa.me/"+CONFIG.wa+"?text="+encodeURIComponent(msg)+"&utm_source=tool&utm_medium=calculator&utm_campaign=nitrogen_lead","_blank","noopener"),formMsg("Opening WhatsApp with your details.",!1),pushEvent("tool_lead_whatsapp")}}function leadEmail(){var lead=leadValid();if(lead){var subject="Cover crop enquiry from "+lead.name,body="Hi "+CONFIG.brandShort+`,

I would like more information.

`+leadText(lead);window.location.href="mailto:"+CONFIG.email+"?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(body),formMsg("Opening your email app with your details.",!1),pushEvent("tool_lead_email")}}var started=!1;function pushEvent(name){var payload={event:name,tool_name:"nitrogen_fixation_calculator",crop:state.crop,species:state.species,area_ha:Number(areaHa().toFixed(2)),recovery:state.recovery,rate_source:isPlanning()?"planning_assumption":"user",region:CONFIG.defaultCurrency==="PHP"?"PH":"MY"};window.dataLayer&&window.dataLayer.push&&window.dataLayer.push(payload)}function applyConfig(){for(var names=document.querySelectorAll(".nfc-brandname"),i=0;i<names.length;i++)names[i].textContent=CONFIG.brand;$("nfcCurrency").value=CONFIG.defaultCurrency,state.currency=CONFIG.defaultCurrency,state.priceTouched||(state.price=CURRENCY[CONFIG.defaultCurrency].def,$("nfcPrice").value=state.price),applyLinks()}function applyLinks(){var all=document.querySelector(".nfc-link-all");all&&all.setAttribute("href",CONFIG.base+CONFIG.links.all);var act=document.querySelector(".nfc-link-activator");act&&act.setAttribute("href",CONFIG.base+CONFIG.links.activator);var spLink=document.querySelector(".nfc-link-species");spLink&&spLink.setAttribute("href",CONFIG.base+(CONFIG.links[state.species]||CONFIG.links.all))}var timer=null;function onChange(){state.area=$("nfcArea").value,state.unit=$("nfcUnit").value,state.crop=$("nfcCrop").value,state.species!==$("nfcSpecies").value&&(state.species=$("nfcSpecies").value,state.rate=(function(p){return p??""})(annualFrom(SPECIES[state.species].planning)),state.rateTouched=!1,$("nfcRate").value=state.rate),state.recovery=parseInt($("nfcRecovery").value,10),state.currency=$("nfcCurrency").value,applyLinks(),clearTimeout(timer),timer=setTimeout(function(){render(),pushEvent("tool_calculate")},250)}$("nfcArea").addEventListener("input",onChange),$("nfcRate").addEventListener("input",function(){state.rate=$("nfcRate").value,state.rateTouched=!0,onChange()}),$("nfcUnit").addEventListener("change",onChange),$("nfcCrop").addEventListener("change",onChange),$("nfcSpecies").addEventListener("change",onChange),$("nfcRecovery").addEventListener("input",onChange),$("nfcPrice").addEventListener("input",function(){state.priceTouched=!0,state.price=$("nfcPrice").value,onChange()}),$("nfcCurrency").addEventListener("change",function(){state.currency=$("nfcCurrency").value,state.priceTouched||(state.price=CURRENCY[state.currency].def,$("nfcPrice").value=state.price),onChange()});var estBtns=$("nfcEst").querySelectorAll("button");Array.prototype.forEach.call(estBtns,function(btn){btn.addEventListener("click",function(){Array.prototype.forEach.call(estBtns,function(b){b.setAttribute("aria-pressed","false")}),btn.setAttribute("aria-pressed","true"),state.est=btn.getAttribute("data-est"),onChange()})}),$("nfcCopy").addEventListener("click",copyResult),$("nfcWa").addEventListener("click",function(){pushEvent("tool_whatsapp_click")}),$("nfcLeadWa").addEventListener("click",leadWhatsApp),$("nfcLeadEmailBtn").addEventListener("click",leadEmail),$("nfcAccProspect").addEventListener("toggle",function(){this.open&&pushEvent("tool_lead_open")}),$("nfcAccAssume").addEventListener("toggle",function(){this.open&&pushEvent("tool_assumptions_open")}),$("nfcAccMethod").addEventListener("toggle",function(){this.open&&pushEvent("tool_sources_open")}),applyConfig(),render(),pushEvent("tool_view")})()}}document.readyState!=="loading"?boot():document.addEventListener("DOMContentLoaded",boot)})()})();
