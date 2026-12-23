# CLAUDE.md — piyasam (ekonomi ve finans paneli) + BIST100 Teknik Sinyal Botu

Bu dosya, projeye Claude Code ile devam ederken bağlam sağlamak içindir.
Kullanıcıyla iletişim, arayüz metinleri ve kod yorumları **Türkçe**dir.

## Proje özeti
Borsa İstanbul'un en büyük 100 hissesi (işlem hacmine göre, "BIST100 benzeri"; 17 Kasım 2026'ya kadar 50) için günlük veriyle teknik analiz yapan, her hisseye −100…+100 arası
skor verip **AL / TUT / SAT** sinyali üreten, geriye dönük test (backtest) raporu çıkaran
ve sonuçları statik bir web sayfasında gösteren bir bot. Şu an **Aşama 1** tamamlandı.

## Son durum (23 Aralık 2026) — canlı denetim + sade panel
- **Denetim** (`python3 denetim.py`, hiçbir dosyayı değiştirmez): 6 Kasım – 22 Aralık kayıtlarında 5 gün yarım mumla yazılmış
  (19 ve 26 Kasım; 2, 11 ve 15 Aralık), 3 gün hiç yazılmamış (1, 10, 14 Aralık). Sebep: gecikip seans içinde çalışan GitHub görevi bugünün
  yarım mumunu kapanış sanıyor, akşamki çalıştırma "veri zaten var" diye atlanıyordu. Bu eski kayıtlar düzeltilmedi, isabet hesabında bunu unutma.
- **Düzeltme**: `drop_unfinished()` (18:30 TR öncesi bugünün mumu atılır); workflow'da 06:15/07:15/08:15 yedekleri ve panel görevinden
  eksik gün telafisi (`catchup`, en az 4 saat arayla). Bültende olmayan hisse artık uyarı değil, bilgi notu (ör. TERA).
- `history.json` hisse kaydı artık `[sinyal, puan, kapanış, güçlü(0/1)]`; 23 Aralık öncesi kayıtlarda 4. alan yok.
- **Canlı sonuç**: model +%3,60 (tamamı faiz, 0 işlem), BIST30 −%3,81. Faiz filtresi kapalı olsaydı −%0,77. AL sinyalleri 10 günde
  ortalamanın 2 puan gerisinde (21 gün, örtüşen gözlem, küçük örneklem): canlıda avantaj kanıtı yok, zarar kanıtı da sayılmaz.
- "Büyük 100 al-bekle" 2026'da −%47,6: veri hatası DEĞİL (RALYH 265→4, ODINE 634→48; resmî bültenle doğrulandı).
- Test dönemi tam örneklem dışı değil: filtreler seçilirken 2021–26 sonuçlarına da bakıldı. Siteye "bakılmadan seçildi" yazma.
- **Panel sadeleşti** (aşağıdaki eski sayfa/menü tariflerinin yerine geçer): üst menü 4 sekme (Ana sayfa, Sinyaller, Piyasalar, Takvim), diğerleri
  yalnızca altbilgide (`NAV` 4. alan `"alt"`). Ana sayfa: model durumu, güçlü AL, 5 piyasa, 3 tarih. `sinyal.html`: 3 alt sekme; tablo AL ile açılır,
  RSI/zarar-kes/hedef hisse ayrıntısında; geçmiş, yıllık tablo, isabet kapalı bölümlerde. `sinyal.html#THYAO` hisseyi açar.
- **Sakin tema** (`app.css` sonundaki "TASARIM 5", önceki tasarımları geçersiz kılar): koyu bant, gölge, simge ve mini grafik yok; kırmızı/yeşil yalnızca günlük
  değişimde, özet getiride ve AL/SAT etiketinde. Yeni bölüm eklerken aynı kural: tek kutu, az kalın yazı, ayrıntı `details.more` içinde.
  Piyasalar tek seferde tek grup (`#gtabs`), halka arz ve günün hisseleri kapalı; Takvim "Faiz ve enflasyon" ile açılır; Haberler 25'er 25'er; Sözlük açılır liste.
  Ortak durum metni `core.js` → `modelStatus()`, gecikme uyarısı `isLate()`.

## Panel (11 Kasım 2026'dan) — site artık bir ekonomi/finans paneli, sinyal botu onun bir bölümü
- Ad: **piyasam** (11 Kasım 2026, kullanıcı seçti; küçük harf, logoda "piyasa" + gradyanlı "m"). "finansal.org" başkasına ait — KULLANMA.
  Ad `assets/core.js` → `SITE.name` (`.wm`), sayfa `<title>`/og etiketleri ve `img/og.png` paylaşım görselinde.
- Çok sayfalı statik site: `index.html` (panel ana sayfası; eski `#sinyaller`, `#takvim`, `#s-…` bağlantılarını yeni sayfalara yönlendirir),
  `piyasalar.html`, `takvim.html`, `sinyal.html` (eski tek sayfa: Bugün/Sinyaller/Performans/Değerleme/Nasıl çalışır+SSS, `#subnav` alt menü,
  `route()`), `sozluk.html`, `iletisim.html`. Ortak tasarım `assets/app.css`, ortak kod `assets/core.js` (`chrome(aktif)` menü+altbilgi, `NAV`,
  biçim yardımcıları, `sparkSvg`, `areaChart`, `mkVal/mkChg`, `loadJSON`, `reveal`). Kütüphane yok.
- `panel.py` → `markets.json` (Yahoo: `GROUPS` — BIST100/30/Banka/Sınai, döviz, gram altın (GC=F×USDTRY÷31,1035), ons altın/gümüş, emtia,
  dünya borsaları, ABD 10Y (`kind:"bp"` puan farkı), VIX, kripto; son/gün/1h/1a/yıl başı/1y, 66 günlük `spark`, 1y günlük `hist`,
  5y haftalık `long` (tarihler 2000-01-01'den gün sayısı); `bist`: Borsa İstanbul bülteninden tüm hisseler — yükselen/düşen sayısı, hacim,
  ilk 10 yükselen/düşen (5 mn ₺ altı hacim hariç) ve en çok işlem görenler). Kompakt JSON (~200 KB).
- Workflow: seans boyunca `15,45 6-15 * * 1-5` ve hafta sonu `20 9 * * 0,6` yalnızca panel (`check.outputs.panel`), akşam bot çalışmasında
  da `panel.py` koşar (hata botu durdurmaz). Site paketi `*.html assets fonts img` + üretilen JSON'lar.
- **Haberler** (`haberler.html`, `news.json`): `panel.fetch_news()` — RSS `NEWS_FEEDS` (Habertürk, Bloomberg HT, AA, TRT Haber,
  Dünya Gazetesi, Ekonomim; NTV akışı bayat olduğu için çıkarıldı, CNN Türk piyango vb. yüzünden alınmadı). Yalnızca başlık + saat +
  bağlantı (metin kopyalanmaz, telif). Son 48 saat, başlığa göre tekrar silme, `NEWS_SKIP` gürültü süzgeci, `NEWS_CATS` konu etiketi
  (kelime başı eşleşme; "=" tam kelime; "çin" ≠ "için"). Her panel çalıştırmasında (yarım saatte bir).
- **Halka arz** (12 Kasım 2026'dan Piyasalar sayfasının en altında `#halkaarz` bölümü; üst menüde ayrı sekme yok, eski `halkaarz.html` oraya yönlendirir; `ipos.json`, kalıcı durum `ipo_state.json` — commit edilir): Borsa İstanbul bülteninde ilk kez görünen
  `.E` kodları (`update_ipo_state`: ilk kurulumda son 2 yıl ikili aramayla, `_codes_only` hafif okuma; sonra her gün yalnızca yeni kodlar).
  Halka arz fiyatı bültende YOK (ilk gün önceki kapanış boş) → getiri **ilk işlem günü açılışına** göre (sitede açıkça yazıyor);
  tavan serisi (ilk gün kapanış ≥ açılış×1.095 ve sonraki günler ≥ %9.5), BIST100 farkı, zirve/zirveden, Yahoo fiyatı ilk gün kapanışına
  ölçeklenir. Pazar/kod değiştiren birkaç hisse de girebilir. Yaklaşan halka arzlar: güvenilir ücretsiz kaynak bulunamadı
  (SPK bülteni PDF'i seyrek ve kişisel veri içeriyor — KULLANMA; KAP'ta yalnızca tahvil/kira sertifikası izahnameleri çıkıyor).
- **Ekonomi** (`ekonomi.html`, `economy.json`): `panel.economy_data()` — `bot.fetch_macro()` (TCMB canlı) + Yahoo aylık; 2005'ten aylık
  politika faizi, yıllık/aylık TÜFE, TÜFE endeksi, reel faiz, dolar, euro, gram altın, BIST100 (TL ve dolar); son 24 faiz kararı.
  Sayfada özet kartları, `lineChart` (core.js, çok çizgili, log seçeneği) grafikler, enflasyon hesaplayıcı (enflasyon / dolar / euro /
  altın / BIST100 temettüsüz / politika faizi aylık bileşik). Menü: 9 sekme (Ana sayfa, Piyasalar, Ekonomi, Haberler, Takvim, BIST100 Sinyal, SPL Hazırlık, Sözlük, İletişim), kutusuz düz yazı (seçili sekmede alt çizgi); NAV 4. alan "alt" verilirse yalnızca alt bilgi/mobil menüde görünür (şu an kullanılmıyor). Sinyal botunun adı **BIST100 Sinyal** (17 Kasım 2026'ya kadar BIST50 Sinyal; Telegram mesajlarıyla aynı); menüde `"vurgu"` ile çerçeveli öne çıkan sekme (`a.hl`). Yanında yine çerçeveli **SPL Hazırlık** (kullanıcının SPL sınav çalışma sitesi https://emrcnkkl.github.io/spl-calisma/, yeni sekmede açılır; `http` ile başlayan NAV adresleri `target="_blank"`). Masaüstü menü 1120px altında mobil menüye geçer, 1240px altında sekme boşluğu 9px (sekme eklersen taşmayı dene).
- **Fonlar yapılamadı**: TEFAS eski API'leri (`/api/DB/BindHistoryInfo`, `BindComparisonFundReturns`) "Method not found or disabled"
  döndürüyor, site F5 bot koruması (TSPD JS testi) arkasında — korumayı aşmaya çalışma. Başka ücretsiz kaynak bulunursa eklenir.
- Önbellek: workflow site paketinde `assets/*.css|js` adreslerine içerik özetinden `?v=` ekler (eski menü sorunu).
- Fazlar: 1 iskelet + ana sayfa + piyasalar (**yapıldı**) · 2 Haberler + Halka arz (**yapıldı**) · 3 Ekonomi (**yapıldı**; Fonlar kaynak yok) ·
  3 Fonlar (TEFAS) + Ekonomi göstergeleri · 4 eski fikir listesi (piyasa hava durumu, konuşan Telegram botu, strateji laboratuvarı…).

## Durum (10 Kasım 2026)
- Bot gerçek veriyle çalışıyor: GitHub Actions hafta içi 18:40 (+ yedek 19:25, 21:10) çalışıyor; GitHub Pages
  (https://emrcnkkl.github.io/quant-bot/) **Actions'tan yayınlanır** (Source: GitHub Actions, `upload-pages-artifact` + `deploy-pages`).
  Depo şişmesin diye her gün yeniden üretilen `signals.json, backtest.json, valuation.json, stocks/` commit edilmez (.gitignore);
  workflow önce bunları yayındaki siteden indirir (eski veri koruması için), bot çalışır, yalnızca küçük kalıcı kayıtlar
  (`history.json, live.json, notify.json, names.json, fundamentals.json, valuation_history.csv`) commit edilir, site paketi
  (`index.html fonts img` + üretilenler + live.json) yayınlanır. `index.html/fonts/img` push'unda bot çalışmadan yeniden yayınlanır.
  Deploy işi, depoda kalmış eski üretilen dosyaları bir kez `git rm --cached` ile çıkarır. Repo: Emrcnkkl/quant-bot, ana dal `claude/laughing-dijkstra-j1eqmj`.
- Cloud oturumları için `quant-bot` ortamı Yahoo Finance ve www.tcmb.gov.tr'ye izinli → `python3 bot.py` oturumdan da çalışır (~1 dk).
- **Otomatik aday listesi + kâr büyümesi** (17 Kasım 2026, kullanıcı isteği): Eski 156'lık elle yazılmış aday listesi, son 12 ayın hacmine
  göre ilk 100'ün 44'ünü kaçırıyordu. Artık `candidates.json` (DEPODA, workflow commit eder): `update_candidates()` her çalıştırmada
  bültenlerden günün TL hacmine göre ilk 200'ü kaydeder (son 63 gün), son 63 günün ≥20'sinde ilk 150'de olan hisse kalıcı aday olur
  (`load_candidates()` = `CANDIDATES` ∪ otomatik; ilk kurulumda 134 hisse eklendi → ~290 aday, indirme ~291 seri). Kâr büyümesi:
  `isy_financials` → `net_dq` (son çeyrek net kâr − geçen yılın aynı çeyreği), bugünkü sıra `growth_history()` (dq / piyasa değeri,
  evrende, bankalar ayrı); geçmiş `value_hist.npz` içinde `g` dizisi (arşivden sonra 70 iş günü taşınır). `CFG["growth_filter"]=0.5`:
  GÜÇLÜ AL = AL & ucuzluk ≥ 50 & büyüme ≥ 50 (veri yoksa şart yok); `signals[]` `growth_score`. Bot sonucu (17 Kasım): yıllık %31,6,
  düşüş −%16,6, Sharpe 1,19, reel +%10,6; altın %31,2 (−%34). value_hist.npz `RESEARCH_WIDE=.cache/wide_bot.pkl python3 research_value.py --arsiv`.
- **17 Kasım 2026'da 50 → 100 hisseye geçildi** (kullanıcı kararı; sinyal tablosu 100 hissenin hepsini gösterir, bot adı BIST100 Sinyal).
  Temel pozisyon payı 1/50 kaldı (`CFG["base_n"]`). `value_hist.npz` 100'lük evrenle yeniden üretildi (155 hisse). Sonuç: yıllık %30,6,
  düşüş −%20,9, Sharpe 0,99, enflasyondan arındırılmış +%9,7 · büyük 100 al-bekle %24,2 (−%63) · altın %31,2 (−%34). Temel veri
  (`fetch_fundamentals`, limit 120) 100 hisse için Actions'ta ~8 dk sürer (haftada bir). live.json'a not düşüldü.
- **10 Kasım 2026'da 30 → 50 hisseye geçildi.** Evren = her çeyrek son 12 ayın (252 gün) TL hacmine göre en büyük 50 hisse
  (`universe_size=50`, `universe_window=252`); sinyaller bugünkü üyeler için, liste otomatik — elle BIST listesi tutulmuyor.
  Kıyas endeksi XU030 kalır (Yahoo'da XU050 geçmişi yok). Şirket adları `NAMES`, yoksa Yahoo → `names.json`.
- **Portföy testi (sitedeki rakamlar)**: 2006'dan, noktasal evren, oynaklık ayarlı pozisyon, reel faiz filtresi (+5).
  Sonuç (6 bileşenli puanla, 10 Kasım 2026): model %23.6/yıl, düşüş −%16.7, Sharpe 0.71 · XU030 %17.7, −%64 · büyük 50 al-bekle
  %20.3, −%67 · faiz %15.5. **Enflasyondan arındırılmış**: model +%3.9/yıl, büyük 50 al-bekle +%1.0, XU030 −%1.2, faiz −%3.0.
- Veri koruması: Yahoo'dan gelen en yeni veri yayındakinden eskiyse bot hiçbir dosyayı değiştirmeden hata koduyla durur.
  `data_quality()`: eksik son gün, fiyat sınırını aşan hareket, geride kalan endeks, TCMB/kur alınamaması → signals.json `quality`,
  uyarı Telegram'a (`TELEGRAM_ADMIN_CHAT_ID` varsa oraya, yoksa kanala); evrenin %25'inden fazlası eksikse durur.
  Workflow: önce `tests/` (unittest), son deneme (21:10) ya da elle çalıştırma başarısızsa Telegram'a arıza uyarısı.
- Kıyaslar: XU030, büyük 50 al-bekle, faiz, **gram altın** (GC=F × USD/TRY ÷ 31,1035) ve **dolar**. 2006'dan altın TL'de %31.6/yıl
  ile modeli (%23.6) geçiyor (düşüşü −%34); sitede ve SSS'de açıkça gösteriliyor.
- **Sinyal isabeti** (`signal_accuracy`, signals.json `accuracy`): AL'dan 1 ay sonra ort. +%2.3 vs herhangi bir gün +%1.8;
  SAT +%0.9. Son 3 yılda fark ~0. Sinyallerin tek tek tahmin gücü zayıf; modelin değeri risk kontrolü.
- Paylaşım: og:image `img/og.png` (1200×630), ikonlar `img/`.
- **Veri kaynakları (10 Kasım 2026)**: geçmiş fiyat Yahoo (düzeltilmiş). Son günler `official_fill()` ile **Borsa İstanbul
  resmî günlük bülteni** (`thbYYYYMMDD1.zip`, ~18:25'te yayımlanır, `fetch_bulletin`) ile tamamlanır/kontrol edilir: Yahoo'da
  olmayan ya da saatlikten tahmin edilen (`PATCHED`) gün → resmî OHLCV; Yahoo son günü %0,5'ten farklıysa resmî değer (`MISMATCH`,
  6+ hissede uyarı). Son gün henüz düzeltilmediği için düzeltilmiş = ham fiyat. Bülten yoksa yedek `isy_fill()` (İş Yatırım
  `HisseTekil`; açılış yok, 18:30 öncesi bugünü kullanmaz). Endeks (XU030) bültende yok → saatlik tamamlama kalır.
  İş Yatırım/Borsa İstanbul resmî API değil; adresler değişirse bot Yahoo ile devam eder (hata durdurmaz).
  `quant-bot` cloud ortamında www.isyatirim.com.tr, www.borsaistanbul.com, www.kap.org.tr, haber siteleri ve spk.gov.tr izinli.
- **Değerleme kaydı** (`append_valuation_history` → `valuation_history.csv`, 9 Kasım 2026'dan): her veri günü hisse başına
  close, eps, book (TL), pe, pb, div_yield, roe, mcap_bn, sector, score, signal, fund_date. Yalnızca eklenir (aynı/eski gün yazılmaz).
  Amaç: birkaç yıl sonra ucuzluk puanını noktasal veriyle test etmek (Yahoo geçmiş F/K vermiyor).
- **Ucuzluk endeksi** (bilgi amaçlı, modelden bağımsız, test edilmedi): asıl kaynak **İş Yatırım mali tabloları**
  (`isy_financials`: `MaliTablo`, exchange=TRY; grup XI_29 sanayi / UFRS_K banka+sigorta / UFRS; son 12 ay net kâr = son çeyrek +
  önceki yıl sonu − önceki yıl aynı çeyrek; net kâr 3Z ya da bankada 3ZA; özkaynak 2O) + hisse sayısı `isy_shares` (İş Yatırım
  piyasa değeri / kapanış, her gün). Haftada bir `fetch_fundamentals` → `fundamentals.json` (Yahoo .info da alınır: sektör,
  temettü verimi; ve İş Yatırım verisi yoksa yedek). `valuation()` → `valuation.json` (`source`: isyatirim|yahoo, `period`).
  Yahoo yedeğinde yabancı para raporlayanlar için çevrilmiş/çevrilmemiş PD/DD'den 0,1–15 aralığında olan seçilir. F/K>100 gösterilmez. Puan 0–100 = sektör içi (≥4 hisse, yoksa tümü) F/K ve PD/DD sıralaması ort.
- Workflow zamanlama: GitHub görevleri saatlerce geciktirebiliyor. "Beklenen veri günü" 18:00 (TR) öncesi bir önceki iş günü;
  Yahoo eski veri verirse bot hata vermeden çıkar; son denemede (21:10) veri hâlâ yoksa Telegram'a bilgi mesajı.
- Modelin değeri getiri değil **düşüş koruması** (2008: endeks −%50, model +%7). Teknik göstergelerle al-bekle'yi getiride
  belirgin geçmek gerçekçi testte mümkün olmadı; aşağıdaki "Araştırma bulguları"na bakmadan yeni kural ekleme.
- **GÜÇLÜ AL / ucuzluk** (17 Kasım 2026): `signals[]` alanları `value_score` (0–100) ve `strong` (AL ve ucuzluk ≥ 50); `counts.GUCLU`.
  Model portföy (backtest + canlı) yalnızca güçlü AL'lara girer (`sized_portfolio(entry_ok=…)`, hisse bazında `backtest(entry_mask=…)`),
  pay × (0,5 + ucuzluk) × (puan/40, 0,75–1,5) (`tilt`). Ucuzluk puanı `rank_value()`: o günün evreninde kazanç verimi (son 12 ay net kâr /
  piyasa değeri) ve defter/piyasa sıralamalarının ortalaması; banka/sigorta (`fin_group` ≠ XI_29) ayrı. Geçmiş: `value_hist.npz` (DEPODA,
  2008-06 – 2026-11-09, uint8 0–100, 255 = yok; `research_value.py --arsiv` ile üretilir, hisse kodları str dtype — allow_pickle=False),
  sonrası `valuation_history.csv` (eps, book, close), bugün `value_today()` (fundamentals.json + `isy_shares`). Karar dünkü puanla
  (`shift(1)`). Temel veri artık sinyallerden önce alınır. Veri yoksa filtre uygulanmaz (NaN → izinli, çarpan 1). Telegram'da ⭐.
  Sitede ★ GÜÇLÜ AL etiketi, süzgeç, AL kutusunda sayı, SSS `#sss-guclu`. Backtest: yıllık %25,9, düşüş −%15,0, Sharpe 0,91.
- **Canlı model portföy** (`live.json`): 9 Kasım 2026'da 100.000 ₺ ile başladı; her çalıştırmada yalnızca yeni günler eklenir,
  geçmiş kayıtlar ASLA yeniden yazılmaz (`update_live`). Model mantığı değişirse eski kayıtlar olduğu gibi kalır.
- **Telegram**: AL'a giren/çıkan hisseler ve model alım/satımları (`notify`, durum `notify.json`). Token/kanal ID GitHub
  Secrets'ta (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`) — depoya ya da sohbete yazılmaz. Elle deneme: Actions → Run workflow →
  "telegram_test" kutusu, ya da `python3 bot.py --telegram-test`.
- Site: koyu premium tema, genel kitleye sade dil. **Sekmeli** (tek index.html, `#…` ile yönlendirme: `route()`, `PAGES`,
  aynı anda tek sekme görünür; `#ucuzluk`/`#sss` gibi eski bağlantılar `ALIAS` ile çalışır, iç bağlantılar (#gecmis) ilgili sekmeyi açar):
  Bugün (özet kartı, AL/TUT/SAT, faiz ortamı, canlı portföy) · Sinyaller (tablo, hisse grafiği, son sinyal değişiklikleri, faiz
  filtresi uyarısı) · Performans (TL / enflasyondan arındırılmış / dolar anahtarı, yıl yıl tablo) · Değerleme · **Takvim** (`calendar.json`: `build_calendar()` — TCMB PPK karar günleri `fetch_ppk_dates` (tcmb.gov.tr PPK/<yıl> sayfası, yedek `PPK_DATES`), TÜFE günü kuralı `cpi_release_dates` (ayın 3'ü, hafta sonu → pazartesi), KAP `kap_disclosures` (POST `api/disclosure/members/byCriteria`, 3 günlük parçalar, evrendeki hisseler, `KAP_KINDS` türleri; günlük geri alım raporları hariç) ve `kap_expected` (POST `api/expected-disclosure-inquiry/company`, yalnızca henüz gönderilmemiş finansal raporların yasal son günü; hisse kodu yoksa şirket adıyla eşlenir); son 30 gün + 150 gün ileri; resmî API değil, hata botu durdurmaz) · Nasıl çalışır + SSS · **Sözlük** (`GL.T` terim listesi, kategoriler + arama, örnek grafikler tohumlu sentetik seriyle gerçek EMA/RSI/MACD formülleriyle çizilir; kartlar `#s-<id>` ile bağlanabilir) ·
  **İletişim** (form → FormSubmit AJAX `formsubmit.co/ajax/<FORM_KEY>`; FORM_KEY FormSubmit'in rastgele anahtarı, form
  etkinleştirildi, e-posta adresi sayfada yazmaz; başarısızsa "tekrar deneyin" mesajı). Grafikler sekme açılınca yeniden çizilir (`redraw`).
  Telegram kanalı davet bağlantısı (herkese açık, t.me/+…) menüde, Bugün kartında, İletişim'de ve altbilgide. Tasarım referansı kullanıcının diğer projesi (emrcnkkl.github.io/anlik_bot).

### Araştırma bulguları (ayrıntı `docs/`)
| Konu | Sonuç | Karar |
|---|---|---|
| Nakit faizi | Boştaki para politika faizi kazanmalı | eklendi |
| Parametre duyarlılığı (`sensitivity.py`) | sonuç ayarlara duyarsız; ayar oynamak işe yaramıyor | ayarlar sabit |
| Çıkış kuralları (`experiments.py`) | hiçbir kural iki dönemi birden iyileştirmedi | değişmedi |
| Bugünkü listeyle test | ~15 puan/yıl şişirme (hayatta kalma yanlılığı) | noktasal evren |
| Momentum rotasyonu | avantajı yanlılıktı; doğru evrende al-bekle kadar, düşüş −%50+ | eklenmedi |
| Oynaklığa göre pozisyon | iki dönemde de risk başına getiri arttı | **eklendi** (`vol_sizing`) |
| Payı büyütmek (1.5×+) | testte daha kötü | eklenmedi |
| Reel faiz filtresi 20 yıl (`research.py --faiz`) | +2.5…+7.5 arası eşikler iyileştiriyor; +5 iki dönemde de | **eklendi** (`real_rate_max=5`) |
| 30 → 50 hisse | Sharpe 0.34→0.54 (2006–20), 0.73→0.90 (2021–26); 31–50. sıradakilerde de çalışıyor | **eklendi** |
| Hacim penceresi 3 ay → 12 ay | aynı performans, liste çeyrekte 6.7 yerine 2.9 hisse değişiyor | **12 ay** |
| Bileşen testi (`research.py --bilesen`) | ema_cross ve relative çıkınca iki dönemde de iyileşiyor; macd, rsi, adx, breakout, volume gerekli; ema200 sınırda | **ema_cross + relative çıkarıldı** (`ACTIVE`) |
| Ağırlık yöntemleri (`research.py --agirlik`) | puana göre eğim: Sharpe 0.53→0.58 / 1.00→1.13 ama düşüş −16.7→−18.9 (2 puan sınırını az aştı); diğerleri fark yok/kötü | 17 Kasım'da ucuzlukla birlikte **eklendi** (`score_tilt`) |
| Getiri artırma (`research.py --getiri`, 16 Kasım) | daha büyük pay (1/25, 1/20), tam yatırım, en iyi 10/15, faiz filtresi kapalı: hepsi getiriyi **düşürdü**, riski artırdı (yüksek faizde hisse payı = getiri değil); yalnız puana göre ağırlık +1,2/+5,5 | kullanıcı hedefi getiri, düşüş sınırı −%35 |
| Evren × faiz filtresi (`research_value.py --genis`, 17 Kasım, temel pay 1/50, güncel model) | 50: %25,9 · **75: %28,9** (+2,5/+4,5, −%18,7, Sharpe 0,96) · **100: %30,2** (+5,2/+1,0, −%20,8, 0,97). Yüksek reel faizde güçlü AL'a izin: her evrende 2. dönem kötüleşti | faiz filtresi kalsın; **100 hisse** (kullanıcı seçti) |
| Sinyal gecikmesi (`research_lag.py`, 17 Kasım) | AL'dan önceki 20 günde hisse ort. +%5 yükselmiş (trend takibinin doğası); sinyal günü kapanışı → ertesi açılış ort. +%0,32. Ertesi açılışta alım %30,2 · 1 gün geç %27,4 · 2 gün geç %26,3 · sinyal günü kapanışında (teorik, kapanış seansı) %33,0 · eşik 35/30 ile erken giriş fark yok | kural aynı; SSS `#sss-zaman`: ertesi sabah açılışta al. Kapanış seansında işlem +2,8 puan ama sinyal 18:00'den önce gerekir (GitHub zamanlaması güvenilmez) |
| Kâr büyümesi (`research_growth.py`, 17 Kasım) | çeyreklik büyüme beşte birlik dilimleri 21 günde %2,0 → %3,3 (tekdüze). "Ucuz VE büyüyen" (çeyrek): %30,2→%31,9 (+0,1/+7,0), düşüş −20,8→−17,2, Sharpe 0,97→1,20; yıllık büyüme ve "ya da" türleri daha zayıf | **eklendi** (`growth_filter`) |
| Aday listesi (`research_auto.py`, 17 Kasım) | eski 156: model %30,2, evren al-bekle %24,1 · +bugünkü ilk 200: %29,8 / %21,1 · tüm hisseler (bültendeki ~630, en dürüstü): %29,1 / %15,6 (eski listenin al-bekle'si hayatta kalma yanlılığıyla şişikti). Kâr büyümesi her sette iyileştiriyor (tümünde %31,0, −%18,5) | **otomatik aday listesi** |
| **Ucuzluk** (`research_value.py`, 2008'den noktasal F/K–PD/DD, İş Yatırım, tüm işlem maliyetleri) | AL + ucuz yarı + ucuza/puana pay: yıllık %23,5→%25,9 (iki dönem +2,4/+2,8), düşüş −16,7→−15,0, Sharpe 0,69→0,91, reel %3,9→%5,8. Saf ucuzluk %27,7 ama −%57; ucuzluk+trend %26,4, −%27 (2. dönem +1,2). Ucuzluk + trend testinde ileriye bakma hatası bulunup düzeltildi | **eklendi** (17 Kasım): `value_filter=0.5`, `value_tilt`, `score_tilt`; GÜÇLÜ AL |

## Dosya yapısı
```
YENİ PROJE/
├── CLAUDE.md          # bu dosya
├── README.md          # kullanıcıya yönelik kurulum/çalıştırma
├── bot.py             # tüm mantık: veri, indikatörler, skor, backtest, JSON yazımı (tek dosya)
├── index.html, piyasalar.html, takvim.html, sinyal.html, sozluk.html, iletisim.html  # panel sayfaları (sayfa JS'i içinde)
├── assets/app.css, assets/core.js  # ortak tasarım ve kod
├── panel.py           # piyasa verisi → markets.json, haberler → news.json, halka arzlar → ipos.json (depoda değil) + ipo_state.json (depoda)
├── haberler.html, halkaarz.html, ekonomi.html
├── fonts/             # Inter değişken yazı tipi (woff2, latin + latin-ext; OFL lisansı OFL-Inter.txt)
├── requirements.txt   # yfinance, pandas, numpy
├── .github/workflows/bot.yml  # GitHub Actions workflow
├── signals.json       # güncel sinyaller (bot üretir; depoda değil, Pages'e yüklenir)
├── backtest.json      # backtest raporu (bot üretir; depoda değil)
├── stocks/TICKER.json # hisse detay grafiği verisi, son 500 gün (bot üretir; depoda değil)
├── valuation_history.csv # günlük değerleme kaydı (yalnızca eklenir)
├── live.json          # canlı model portföy kaydı (yalnızca eklenir, geçmişi değişmez)
├── notify.json        # son Telegram bildirimi tarihi
├── names.json         # Yahoo'dan alınmış şirket adı önbelleği (NAMES'te olmayanlar için)
├── valuation.json     # ucuzluk endeksi (her gün) · fundamentals.json: temel veri önbelleği (haftalık)
├── tests/test_bot.py  # birim testler (python3 -m unittest discover -s tests); workflow her çalıştırmada koşar
├── img/               # og.png paylaşım görseli, ikonlar
├── sensitivity.py     # parametre duyarlılık analizi (bot.py fonksiyonlarını kullanır, veriyi .cache/ altına kaydeder)
├── sensitivity.json   # analiz çıktısı
├── experiments.py     # giriş/çıkış kuralı deneyleri (al-bekle'yi geçen hisse sayısı), çıktı experiments.json
├── research.py        # 2005–bugün uzun dönem testi, momentum rotasyonu, kayan pencereli seçim; veri .cache/long.pkl, çıktı research.json
│                      # --pit noktasal evren · --sizing pozisyon büyüklüğü · --faiz reel faiz filtresi (research_*.json)
├── research_value.py  # ucuzluk testi, --arsiv (value_hist.npz), --genis (evren 50/75/100)
├── research_growth.py # kâr büyümesi testi · research_lag.py: sinyal gecikmesi · research_auto.py: aday listesi (RESEARCH_WIDE ile aday seti)
├── candidates.json    # otomatik aday hisseler + son 63 günün hacim sıralaması (depoda, workflow commit eder)
└── history.json       # günlük sinyal geçmişi (yalnızca gerçek veriyle çalışınca oluşur/eklenir, son 500 gün)
```

## Çalıştırma
```bash
python3 -m pip install -r requirements.txt
python3 bot.py           # gerçek veri (yfinance, internet gerekir)
python3 bot.py --demo    # sentetik veri, internetsiz test (history.json'a yazmaz)
python3 -m http.server   # http://localhost:8000 — index.html file:// ile açılınca JSON okuyamaz
```

## Verilen kararlar
| Konu | Karar |
|---|---|
| Zaman dilimi | Günlük mumlar |
| Veri kaynağı | yfinance (son gün Borsa İstanbul bülteniyle kontrol, yedek İş Yatırım; bilanço İş Yatırım), semboller `XXXXX.IS`, `auto_adjust=True`, 2004'ten (2005 öncesi atılır, `fix_jumps`); benchmark `XU030.IS`; ~157 seri, Actions'ta ~1–2 dk |
| Strateji tipi | Çoklu indikatör birleşik skoru (tek strateji, parametre optimizasyonu YOK — aşırı uyumdan kaçınmak için) |
| Yön | Sadece long (açığa satış yok). SAT = çık / uzak dur anlamında |
| Çıktılar | Python bot + signals.json, backtest raporu, basit web sayfası |
| Otomasyon | GitHub Actions, hafta içi 18:40 TR (`40 15 * * 1-5` UTC) + yedek 19:25 ve 21:10; o günün verisi varsa yedekler atlanır. Kalıcı kayıtları commit eder (push öncesi `pull --rebase --autostash`), siteyi Pages'e yükler |
| Hukuki | Her çıktıda "yatırım tavsiyesi değildir" uyarısı (SPK); disclaimer metni `bot.py` → `meta["disclaimer"]` |

### İsim kaynağı — `BIST30` sözlüğü (artık evreni belirlemiyor, yalnızca şirket adları için; Ekim–Aralık 2026 listesi)
AEFES AKBNK ASELS ASTOR BIMAS EKGYO ENKAI EREGL FROTO GARAN GUBRF ISCTR KCHOL KRDMD MGROS
PETKM PGSUS SAHOL SASA SISE TAVHL TCELL THYAO TOASO TRALT TRMET TTKOM TUPRS VAKBN YKBNK
Evren `pit_membership` ile otomatik belirlenir; `CANDIDATES` (156 aday) ara ara yeni büyük hisselerle genişletilmeli.

### Skor (−100…+100) — `score_frame()`, ağırlıklar `W`, puana girenler `ACTIVE` (kalanlar ×100/75 ölçeklenir)
| Bileşen | Puan | Kural |
|---|---|---|
| ema200 | ±15 | Kapanış EMA200 üstü/altı |
| ema_cross | (±15) | EMA20 > / < EMA50 — **puanda değil** (yalnızca gerekçe metni) |
| adx | ±10 | DI+/DI− yönü × ADX gücü (ADX 15→0, 30+→tam) |
| rsi | +15/0/−15/−5/+5 | 55–78 / 45–55 / 25–45 / >78 aşırı alım / <25 aşırı satım |
| macd | ±15 | Histogram işareti ±10, eğimi ±5 |
| volume | ±10 | Hacim > 1.5× 20g ort. ise günün yönünde |
| breakout | ±10 | Dünkü 20g zirve üstü / dip altı kapanış |
| relative | (±10) | 63g getiri − XU030 63g getirisi — **puanda değil** |

Sinyal: skor ≥ +40 → AL, ≤ −40 → SAT, arası TUT (`CFG["buy_threshold"]`, `CFG["sell_threshold"]`).
Bilgi amaçlı stop = kapanış − 2.5×ATR, hedef = kapanış + 4×ATR. Pozisyondaysa iz süren stop gösterilir.

### Backtest kuralları — `backtest()`
- Sinyal t günü kapanışında; işlem **t+1 açılışında** (ileriye bakma yanlılığı yok).
- Giriş: skor ≥ 40. Çıkış: skor < 0 (ertesi açılış) **veya** 2.5×ATR iz süren stop gün içinde (fiyat = min(açılış, stop)).
- Maliyet tek yön %0.10 komisyon + %0.05 kayma.
- İlk 210 gün ısınma (EMA200). Son %30 örneklem dışı (OOS) ayrı raporlanır.
- Portföy (`sized_portfolio`): 2006'dan, noktasal evren (her çeyrek son 12 ayın TL hacmine göre ilk 50, `pit_membership`); temel pay 1/50,
  oynaklık ayarlı (× medyan ATR% / hisse ATR%, 1/3–2), toplam ≤ %100; hisseye yalnızca evrendeyken girilir. Sinyal yokken pay nakitte ve **TCMB politika faizi** kazanır (`POLICY_RATES` tablosu, `cash_returns()`, takvim günü bazında bileşik). Verisi kısa olan hissenin payı da o günlerde nakitte. XU030 al-tut ve saf nakit ile kıyaslanır.
- Sharpe, nakit getirisinin üzerindeki fazla getiriyle hesaplanır (`metrics(..., rf=cash)`); nakdin kendi Sharpe'ı `None`.
- `state` alanı backtest durum makinesinden gelir: `POZİSYONDA`, `GİRİŞ` (yarın al), `ÇIKIŞ` (yarın sat), `BEKLE`.

### Tüm ayarlar
`bot.py` başındaki `CFG` sözlüğü: warmup_days, buy/sell_threshold, exit_score,
stop_atr, target_atr, commission, slippage, oos_fraction, min_bars, cash_rate_factor (0 = faiz yok), changes_days (30),
history_start, backtest_start (2006), universe_size (100), base_n (50: temel pay 1/50, evrenden bağımsız), universe_window (252), vol_sizing (True), vol_cap (2), jump_limit (0.25),
real_rate_max (5.0; None = kapalı; reel faiz bunun üstündeyse yeni alım yok — `entry_allowed()`, `macro_frame()`),
value_filter (0.5; None = kapalı), growth_filter (0.5; None = kapalı), value_tilt (True), score_tilt (True),
exit_rule ("score" varsayılan | ema50 | cross | ema200 | regime), entry_rule ("score" | ema200), stop_atr=None → stop yok.

`POLICY_RATES` (2010-05 öncesi `POLICY_RATES_PRE2010` = gecelik borç alma, sonrası 1 hafta repo; 2003'ten) ve `CPI_YOY` (yıllık TÜFE, 2005'ten) yerleşik tablolar; gerçek çalıştırmada
`fetch_macro()` ikisini de tcmb.gov.tr'den canlı çekip günceller (urllib + regex, ek bağımlılık yok). Başarısızsa yerleşik tablo kalır,
`regime.source` bunu gösterir. Yerleşik tabloları ara ara canlı veriyle eşitle.

## JSON şemaları (index.html bunlara bağımlı — alan adı değiştirirken sayfayı da güncelle)
**signals.json**: `generated_at, data_date, demo, universe, thresholds{buy,sell}, disclaimer, quality{ok,warnings[],notes[],checked}, accuracy{since,recent_since,horizons,all|recent{AL,SAT,TUM}{5,21,63}{n,avg,median,pos},by_ticker{T:{n,avg21,pos21}}}, regime{policy_rate,cpi_yoy,real_rate,policy_date,cpi_month,source,filter_max,blocking}, counts{AL,TUT,SAT}, signals[], changes_days, changes_dates[], changes[]`
- `changes[]`: `date, ticker, name, from, to, score, close, since_pct` (yeniden eskiye)
- `signals[]`: `ticker, name, date, close, change_pct, score, signal, state, score_5d_ago, components{ema200,...}, rsi, adx, atr_pct, stop, target, position{entry_date,entry_price,last_price,stop,pnl_pct,days}|null, reasons[]`

**backtest.json**: meta alanları + `backtest_universe, avg_exposure_pct, fx_start, units{real,usd}{strategy,benchmark,universe,cash}{full,oos}, settings, period{start,end,oos_start}, portfolio{full,oos,benchmark_full,benchmark_oos,cash_full,cash_oos}, portfolio{...,universe_full,universe_oos,gold_full,gold_oos,dollar_full,dollar_oos}, equity_curve[{date,strategy,benchmark,cash,universe,cpi,usd,gold}] (haftalık), yearly[{year,from,to,partial,strategy,benchmark,cash,universe,cpi_pct,usd_pct,gold_pct}], stocks[{ticker,name,strategy,oos,buy_hold_pct}], recent_trades[]`
- metrik alanları (`metrics()`): `total_return_pct, cagr_pct, sharpe, max_drawdown_pct, exposure_pct` (+ işlem listesi verilirse `trades, win_rate_pct, avg_trade_pct, profit_factor, avg_days`)

**live.json**: `start_date, start_value, start_bench, points[{date,value,bench,stock_pct}], events[{date,ticker,name,type}], holdings[{ticker,name,weight_pct}], notes[{date,text}], updated`

**history.json**: `[{date, signals: {TICKER: [signal, score, close]}}]`

**stocks/TICKER.json**: `ticker, name, dates[], close[], ema20[], ema50[], ema200[], score[], trades[], open` (kompakt JSON)

## Kod kuralları
- `bot.py` tek dosya kalsın, ta ki belirgin şekilde büyüyene kadar; Python 3.10 uyumlu olmalı (kullanıcının makinesi 3.10).
- JSON `allow_nan=False` ile yazılır → NaN değerleri `r2()` ile `None`'a çevir.
- Sayfalar dışa bağımlılık içermez (yazı tipi `fonts/`, CSS'te `../fonts/`); koyu tema `:root`'ta; açık tema cihaz tercihine göre (`@media (prefers-color-scheme:light){:root:not([data-theme=dark])}`) ya da menüdeki tema düğmesiyle (`html[data-theme]`, localStorage "tema"; her sayfanın başında ilk boyamadan önce uygulayan küçük betik). Üst menüde Telegram düğmesi yok (alt bilgide var). Yeni sayfa: başlığı diğer sayfalardan kopyala, `<nav id="top">` + `<footer id="foot">`, `assets/core.js`, `chrome("anahtar")`, `NAV`'a ekle. Saatleri `timeZone: "Europe/Istanbul"` ile göster.
- **Tasarım 2 — "profesyonel terminal"** (17 Kasım 2026, kullanıcı "yapay ve ucuz" buldu): `assets/app.css` sonundaki katman eski "premium"
  kuralların üzerine yazar — düz yüzeyler, 1px çizgi, 6–8px köşe, tek vurgu rengi (koyu #4a86ff / açık #1f5bd8), sakin yeşil/kırmızı;
  arka plan ışığı/ızgarası, renk geçişli yazı (`.gtext` düz renk), parlama, gölge, ping animasyonu, `.kicker` bölüm etiketleri YOK; menü 56px,
  sıkı tablolar, sade hisse simgeleri (`.av` tonlu düz kutu). Yeni bileşen eklerken bu dili koru (gradyan/glow ekleme).
- **Tasarım 4 — karışık tema** (17 Kasım 2026; renkli "Tasarım 3" beğenilmedi, kaldırıldı): `app.css` en sondaki katman. Menü,
  sayfa başlığı (`.ph.band`), ana sayfa şeridi, sinyal alt menüsü (`.subnav.band`) ve alt bilgi **koyu lacivert bant** (#0b1324,
  tam genişlik: `box-shadow 100vmax` + `clip-path`); içerik **açık** (#f3f5f9 zemin, beyaz kart, 12px köşe, yumuşak gölge, tek vurgu
  #2563eb). Son bant öğesi `.ov` ise hemen altındaki `.lift` öğesi banda biner. Varsayılan budur (cihaz ayarına bakılmaz); menüdeki
  düğme `html[data-theme=dark]` ile yalnızca içeriği koyu yapar. Yeni sayfada başlığı `<div class="ph band">` olarak yaz.
- **Az yazı, açıklamalar ?'de** (17 Kasım, kullanıcı isteği): `core.js` `helpify()` (her `reveal()`'da ve sinyal sayfasında veri yüklenince)
  `p.lead`, `.card > p.st`, `.legend-sig`, `[data-help]` (gizli span; başlık yoksa düğme ebeveynin sonuna) ve 90+ karakterlik ya da id'li
  `p.muted.small` notları sayfadan kaldırıp en yakın başlığın yanındaki **?** (`.qm`) düğmesinin açılır kutusuna (`.qbody`, body'ye eklenir,
  id korunur → sayfa kodu içeriği güncellemeye devam eder) taşır. Yeni açıklama yazarken uzun paragraf koyma; `data-help` kullan.
- Mobilde (≤520px) sinyal tablosunda simge ve puan çubuğu gizlenir, şirket adı kısaltılır — tablo 360px'e sığmalı.
- Sayfa metinleri teknik bilgisi olmayan okura göre yazılır; jargon gerekiyorsa `title` ipucu ya da SSS ile açıklanır.
- Sayılar `tr-TR` formatında gösterilir.

## Bilinen sınırlamalar
- Hayatta kalma yanlılığı büyük ölçüde giderildi (noktasal evren); borsadan çıkmış hisselerin Yahoo verisi yok → hafif iyimserlik kalabilir.
- Hisse bazında tablo (`stocks[]`) ve son işlemler bugünkü 50 hisse için (2005'ten, noktasal değil).
- Nakit getirisi politika faizi kabul ediliyor; gerçekte para piyasası fonu getirisi vergi/masraf nedeniyle biraz düşük olabilir (`cash_rate_factor` ile ayarlanır).
- Portföy `exposure_pct` metriği anlamlı değil (günlük ortalama getiri ≠ 0 olduğu sürece ~%100 çıkar); sayfada gösterilmiyor.
- Aynı gün stop olunca o günün kapanışındaki yeni giriş sinyali atlanıyor (küçük etki).
- yfinance BIST verisinde zaman zaman eksik gün/bölünme hatası olabilir; gerçek veride kontrol edilmeli.
- Demo veri rastgeledir; demo backtest sonuçları hiçbir şey ifade etmez.

## Sıradaki adımlar
1. ~~Telegram~~ — çalışıyor (9 Kasım 2026 deneme mesajı gönderildi; kullanıcının eski QuantBIST projesiyle aynı bot ve kanal).
2. `CANDIDATES`'e yeni halka arz olmuş büyük hisseleri ara ara ekle (evren otomatik; elle BIST listesi tutulmuyor).
3. Fikirler: puan bileşenlerini tek tek sınamak (eğitim/test ayrımıyla), endeks EMA200 rejim filtresi (20 yıl testi),
   değerleme verisi (F/K) — veri kaynağı gerekli. Canlı portföy birkaç ay biriktikten sonra geriye dönük testle kıyasla.
