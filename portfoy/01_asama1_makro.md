# Portföy komutu — Aşama 1: Makro

Dec 11, 2026 · @enes

## Başlangıç: tarih, araçlar, hedef ve plan

Çalıştırma tarihi 11 Aralık 2026 Cuma (İstanbul 01:26). ABD'de son kapanış 10 Aralık Perşembe; "en son" verilerin hepsi bu tarihe göre aranıyor.

| Araç | Ne için | Sınır |
| --- | --- | --- |
| Web araması | Haber, kurum raporu, veri sayfası bulmak | Arama özeti kaynak sayılmıyor, sayfanın kendisi açılıyor |
| Sayfa ve PDF okuma | Kurum raporları, BLS, Fed, SEC | Çok büyük PDF kısmen okunabilir; giriş isteyen sayfa açılmaz |
| Kod çalıştırma (Python) | Hesaplar, beta, yakalama oranları, 2 × 200.000 portföy simülasyonu | Çalışma alanı dış sitelere doğrudan bağlanamıyor; veri bağlı uygulamalardan geliyor |
| Unusual Whales (bağlı) | Fiyat geçmişi, getiri eğrisi, bilanço tabloları, opsiyon akışı, içeriden işlem, açığa satış | Endeks verisine erişim kısıtlı olabilir |
| Alpha Vantage (bağlı) | Şirket özeti, tahminler, gelir ve nakit tabloları, CPI, Hazine getirileri, petrol, endeksler | Günlük çağrı sınırı var |
| Chrome (senin tarayıcın) | Giriş isteyen sitelerde yalnız okuma | Bilgisayarın kapalıysa kullanılamaz; X hesabına hiç girilmez |

Elimde olmayanlar: Koyfin, TIKR ve Seeking Alpha abonelik içeriği, Bloomberg ve FactSet. Bu sitelerdeki veriyi açık kaynaklardan eşleştiriyorum; açamadığımı ayrıca yazıyorum.

**ANA HEDEF (kendi cümlemle):** Endeks yükselirken betasının ima ettiğinden fazla kazanan, düşerken betasının ima ettiğinden az kaybeden, ortanca betası en az 3 olan bir portföy. Biri diğeri için feda edilmiyor.

**Dürüst uyarı:** Beta 3'lük bir portföy, endeks %10 düştüğünde ortalama %30 civarı düşer; endeks −%20'de bu kabaca −%60 demek. "Az düşmek" betaya göre az düşmek; mutlak kayıp her tabloda yanında yazılacak.

**Erken uyarı:** Kaldıraçsız, uzun yönlü ve %0-10 nakitli bir portföyde ortanca beta 3,0 çok yüksek bir çıta. Evrendeki dev şirketler ($AMZN, $META, $AVGO) bu çıtayı aşağı çeker. Aşama 2-3'te altı dönemli betayı ölçüp bu şartın korelasyon sınırıyla birlikte sağlanıp sağlanamayacağını rakamla söyleyeceğim.

| Aşama | Ne yapacağım | Kaynaklar | Nerede zorlanmayı bekliyorum |
| --- | --- | --- | --- |
| 1. Makro | 2027 kurum görüşleri matrisi, 2026 isabet testi, son CPI/PCE/PPI, son FOMC ve başkanın basın toplantısı, piyasa fiyatlaması, AI finansmanı; senin ve X'in görüşlerinin testi; baz/boğa/ayı senaryoları | Kurum PDF'leri, BLS, federalreserve.gov, FRED, Hazine verisi, haber ajansları | Bazı PDF'ler çok büyük ya da giriş istiyor; BLS otomatik erişimi engelleyebilir; FedWatch sayfası kodla çiziliyor |
| 2. Sektör | 13 alt sektörün makro duyarlılığı, talep, arz, döngü, değerleme, kalabalık; övülen sektörlere karşıt görüş; ETF/sepet ile yakalama oranları; sektör puanı ve ağırlık aralıkları | Sektör raporları, şirket sunumları, açığa satış raporları, fiyat verisi | Sektörlerin 5-10 yıllık çarpan geçmişi ücretsiz kaynaklarda sınırlı |
| 3. Hisse | 36 hisseye hızlı eleme; kalanlara SEC dosyası, son bilanço konferansı ve 2 veri sitesi; Z skoru, vade duvarı, stres, kırmızı bayraklar; doğru kalite kartı ve fiyat puanı; 6 dönemli beta, haftalık yakalama oranları | SEC EDGAR, yatırımcı ilişkileri, transkriptler, stockanalysis, Macrotrends, Finviz | Derin analiz tek cevaba sığmaz, 3 grupta yapılacak; kısa geçmişli halka arzlar ($CBRS, $SPCX, $DATA) |
| 4. Portföy | İki versiyon (kitaba uygun ve beta ≥ 3); 2 × 200.000 simülasyon; aşırı uyum testi; senaryo, risk katkısı, korelasyon, likidite; pre-mortem; şeytanın avukatı; alım planı | Aşama 1-3 çıktıları, günlük kapanışlar | 10 aylık veriyle aşırı uyum riski; beta 3 ile korelasyon sınırı çatışabilir |

## Enflasyon: Kasım CPI beklentiyle aynı, çekirdek dört ay sonra ilk kez yavaşladı

**Hedef hatırlatması:** Yükselişte betasından fazla kazanan, düşüşte betasından az kaybeden portföy. Enflasyon Fed'in ne zaman duracağını, o da yüksek betalı hisselerin çarpanını belirliyor.

Kasım CPI 10 Aralık'ta açıklandı: manşet aylık −%0,1, yıllık %3,7; çekirdek aylık %0,2, yıllık %2,9. FactSet konsensüsü bu rakamların aynısını bekliyordu; WSJ anketi çekirdekte %0,3 bekliyordu. Çekirdek, üç ay üst üste %0,3'ten sonra ilk kez %0,2'ye indi.

| Kalem | Eylül (aylık %) | Ekim | Kasım | 12 ay (%) | Kaynak |
| --- | --- | --- | --- | --- | --- |
| Manşet CPI | 0,6 | 0,4 | −0,1 | 3,7 | [BLS](https://www.bls.gov/news.release/cpi.nr0.htm) |
| Çekirdek CPI | 0,3 | 0,3 | 0,2 | 2,9 | BLS |
| Enerji | 5,2 | 0,7 | −4,6 | 13,9 | BLS |
| Benzin | 9,1 | 1,0 | −8,6 | 22,2 | BLS |
| Barınma | 0,4 | 0,3 | 0,4 | 3,7 | BLS |
| Hizmetler (enerji hariç) | 0,4 | 0,3 | 0,3 | 3,6 | BLS |
| Mallar (gıda ve enerji hariç) | 0,3 | 0,2 | −0,1 | 0,7 | BLS |
| Elektrik | 0,2 | 0,9 | 0,7 | 3,7 | BLS |
| Uçak bileti | – | – | 0,0 | 29,7 | BLS |

Barınma hariç hizmetler (süper çekirdek) bültende ayrı verilmiyor; doğrulanamadı. Beklentiler: [Kiplinger](https://kiplinger.com/investing/economy/november-cpi-report-what-the-inflation-data-is-expected-to-show), [Morningstar](https://morningstar.com/economy/falling-gas-prices-seen-driving-november-cpi-down-core-inflation-remains-elevated), [Dow Jones veri haftası](https://www.morningstar.com/news/dow-jones/202612046105/consumer-price-index-seen-down-01-over-month-data-week-ahead).

**PCE (Ekim, 25 Kasım):** manşet aylık %0,3, yıllık %3,8; çekirdek aylık %0,3, yıllık %3,3 (beklenti %3,2). Kasım PCE 23 Aralık'ta. [BEA](https://bea.gov/news/2026/personal-income-and-outlays-october-2026), [TheStreet](https://pro.thestreet.com/market-commentary/core-pce-inflation-climbs-to-highest-since-2023-as-real-spending-slips)

**PPI (Ekim, 13 Kasım):** nihai talep aylık %0,3, yıllık %6,5; mallar %10,2, enerji %37,0, hizmetler %5,0. Kasım PPI 15 Aralık'ta. [BLS](https://www.bls.gov/opub/ted/2026/producer-price-index-up-6-5-percent-for-the-year-ended-october-2026.htm), [takvim](https://www.bls.gov/schedule/news_release/ppi.htm)

**Piyasa tepkisi (10 Aralık kapanışı):** $SPY −%2,9, $QQQ −%3,2, $SMH −%5,1, $IWM −%3,1 (Unusual Whales). CPI beklentiyle aynı geldiği halde satış yarı iletkende yoğunlaştı; günün nedenini doğrulayamadım. 10 Aralık'ın 2 ve 10 yıllık getiri, dolar ve Nasdaq vadeli kapanışları henüz yayımlanmadı.

**Ne anlama geliyor:** Manşetteki düşüş benzinden geliyor. Barınma (%0,4) ve enerji hariç hizmetler (%0,3) yapışkan, mallar ise enerji geçişinin bittiğini gösteriyor. Bu tablo "1-2 artış daha, sonra uzun duraklama" senaryosunu destekliyor; uzun bir artış döngüsünü desteklemiyor.

## Fed: 9 Aralık'ta 25 bp artış, medyan nokta 2027 için iki artış daha gösteriyor

Fed 9 Aralık'ta politika faizini %4,00-4,25'e çıkardı; oy 12-0 ([açıklama](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)). Bu, 16 Eylül'deki üç yılın ilk artışından sonra yılın ikinci artışı; 28 Ekim'de faiz sabit kalmış, iki üye artış istemişti ([CME Lite özeti](https://www.cmelitegroup.com/?p=35553)). Sonraki toplantı 26-27 Ocak 2027 ([takvim](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)).

| Projeksiyon (medyan, parantezde Eylül) | 2026 | 2027 | 2028 | Uzun dönem | Kaynak |
| --- | --- | --- | --- | --- | --- |
| Reel GSYH büyümesi (%) | 2,9 (2,3) | 2,5 (2,4) | 2,2 (2,2) | 2,2 (2,0) | [SEP](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm) |
| İşsizlik (%) | 4,1 (4,1) | 4,2 (4,1) | 4,2 (4,1) | 4,2 (4,2) | SEP |
| PCE enflasyonu (%) | 3,7 (3,7) | 2,4 (2,3) | 2,2 (2,1) | 2,0 | SEP |
| Çekirdek PCE (%) | 3,3 (3,4) | 2,7 (2,5) | 2,3 (2,2) | – | SEP |
| Politika faizi (%) | 4,1 (4,1) | 4,6 (4,1) | 4,1 (3,9) | 3,4 (3,2) | SEP |

Nokta grafiğinde 2027 sonu için 18 üyeden 17'si bugünden yüksek faiz görüyor: 8 üye %4,875, 9 üye %4,625. Tek üye %3,625'e indirim görüyor. 18 üyeden 17'si enflasyon riskini yukarı yönlü buluyor.

**Metindeki değişiklikler:** Ekonomi güçlü büyüyor, iç harcama dirençli, verimlilik güçlü, sermaye yatırımı sağlam. İstihdam artışı iş gücüyle aynı hızda, işsizlik az değişti. Enflasyon yüksek ve Komite fiyat istikrarını sağlayacağını yazıyor. Belirsizlik kısmen jeopolitik nedenle yüksek. Metinde yapay zeka ve finansal koşullar geçmiyor.

**Başkan Kevin Warsh'ın basın toplantısı** ([transkript](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261209.pdf)); Warsh Mayıs 2026'dan beri başkan ([AP](https://www.adn.com/business-economy/2026/09/16/federal-reserve-hikes-key-rate-for-1st-time-in-3-years-defying-trump-demands-for-a-cut/)):

- **Faiz patikası:** Kendi tahminini vermedi, nokta da sunmadı. Ocak'ta altta yatan enflasyonun hedefe net ve yeterli hızda ilerlemesini şart koşan "Jackson Hole standardı"nı uygulayacaklarını söyledi.
- **Enflasyon:** 12 aylık PCE %3,8, çekirdek %3,3. 199 PCE kaleminin %52'si yıllık %3'ün üstünde; pandemi öncesi 20 yılda bu oran %32'ydi.
- **İş gücü:** Tam istihdama yakın, işsizlik \~%4. Haftalık işsizlik başvurularını kuşaklardır görülmemiş güçte buluyor.
- **Finansal koşullar:** Bazı şirketler için, özellikle sermayesi zayıf olanlar için sıkılaştı. Dolar Eylül'den beri ticaret ağırlıklı \~%5 değer kazandı. Genel koşulları "sıkı" bulmuyor; hisse piyasasına özellikle odaklı değil.
- **Kredi:** "Spreads on the lowest-rated corporate bonds have increased rather considerably" dedi; veri merkezi inşasının küçük bir bölümünde koşulların sıkılaştığını ekledi.
- **Yapay zeka:** Teknoloji öncülüğünde iş yatırımı çok hızlı büyüyor. Verimlilik artışını potansiyel büyümeyi yükselten olumlu bir arz şoku olarak görüyor.

9 Aralık'tan sonra başkanın ayrı bir konuşmasını bulamadım.

**Ne anlama geliyor:** Fed hâlâ sıkılaştırıyor ama agresif değil; medyan 2027 için iki artış daha diyor. Ocak'ta duraklama yüksek betalı portföy için yükseliş tetikleyicisi olur. Mart'a kadar iki artış çarpan baskısını uzatır ve en zayıf borçluları vurur.

## Piyasa fiyatlaması: eğri yassılaştı, Ocak'ta bir artış daha ağırlıklı fiyatlıydı

2 yıllık getiri yıl başından beri 131 bp, 10 yıllık 74 bp yükseldi; 2-10 farkı +71 bp'den +14 bp'ye indi. 30 Kasım'da vadeli piyasa Ocak için %68 artış olasılığı veriyordu. Fed ve CPI sonrası güncel FedWatch oranını doğrulayamadım: sayfa kodla çiziliyor.

| Gösterge | Son değer | Karşılaştırma | Kaynak |
| --- | --- | --- | --- |
| 27 Ocak 2027 toplantısı | %67,7 olasılıkla %4,25-4,50 (30 Kas) | Kalshi: %55 (29 Kas) | [247 Wall St](https://247wallst.com/investing/2026/12/01/traders-now-see-the-fed-hiking-rates-in-december-and-again-in-january/), [FourWeekMBA](https://fourweekmba.com/ai-kalshi-puts-dec-9-fed-hike-at-94-january-only-55/) |
| 2027 toplam artış | En az 3 artış olasılığı %42,4 (7 Ara) | 4 Ara: piyasa 2-3 artış fiyatlıyordu | [Mitrade](https://www.mitrade.com/insights/news/live-news/article-8-2299771-20261207), [Greenleaf](https://greenleaftrust.com/news/november-jobs-job-growth-stalls-unemployment-falls/) |
| 2 yıllık getiri | %4,78 (9 Ara) | %3,47 (31 Ara 2025); 2026 zirvesi %4,92 (28 Eyl) | Hazine serisi: Alpha Vantage, Unusual Whales |
| 10 yıllık getiri | %4,92 (9 Ara) | %4,18; 2026 zirvesi %5,31 (5 Eki) | aynı |
| 30 yıllık getiri | %5,31 (9 Ara) | – | Unusual Whales |
| 2-10 farkı | +14 bp | +71 bp | hesapladım |
| Yüksek getirili kredi primi (BAMLH0A0HYM2) | %3,60 (8 Ara) | %3,48 (2-3 Ara) | [FRED](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) |
| VIX | 23,26 (7 Ara) | 52 hafta kapanış zirvesi 35,89 (20 Kas) | [Journalarta](https://journalarta.com/en/2026/12/08/vix-surges-7-34-to-23-26-pressing-against-its-20-day-average/), [Cboe](https://www.cboe.com/insights/posts/week-of-12-7-2026-hedging-demand-picks-up-ahead-of-fed-decision/) |
| Dolar endeksi (DXY) | 104,67 (8 Ara) | Zirve 105,04; Mart 2025'ten beri en yüksek | [Journalarta](https://journalarta.com/en/2026/12/08/brent-crude-slips-toward-90-fed-decision-december-8-2026/), [FXEmpire](https://fxempire.com/forecasts/article/brent-oil-slips-as-supply-builds-eur-usd-and-metals-weaken-on-strong-dollar-1648814) |
| Brent petrol | 89,89 $ (7 Ara) | Ekim'de 115 $ üstü | [Nation Thailand / Reuters](https://www.nationthailand.com/news/world/40074378), FXEmpire |
| S&P 500 | \~7.048 (10 Ara) | 2025 sonu 6.845,50; rekor 7.818,93 (6 Eki), zirveden −%9,9 | hesapladım; [AP](https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-tuesday-1282026-nid08122026/), [Coinpedia](https://coinpedia.org/news/bank-of-america-sees-sp-500-hitting-7800-by-end-of-2027/) |
| İleri F/K (S&P 500) | \~16,9x (10 Ara) | Mart'ta 21,2x; 5 Kasım'da 17,7x (3 yılın en düşüğü); 5 yıl ort. 19,8x, 10 yıl 19,1x | hesapladım; [FactSet](https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_110626.pdf) |

Hesap notları: S&P seviyesi = $SPY'ın 10 Aralık kapanışı 703,50 ÷ 8 Aralık $SPY/S&P oranı (724,36 ÷ 7.257,08). İleri F/K = 7.048 ÷ FactSet'in 5 Kasım ileri 12 ay EPS'i 415,82 $. 2025 sonu, AP'nin 8 Aralık kapanışı ve yıl başından beri puan artışından çıkarıldı.

**2026 sektör karnesi** (ETF fiyat getirisi, yıl başı → 10 Aralık; Unusual Whales): enerji +%38, sağlık +%16, temel tüketim +%16, yarı iletken +%15 (son 3 ayda −%26), eşit ağırlıklı S&P +%11, küçük şirketler +%7, S&P 500 +%3, finans 0, yazılım −%7,5, iletişim −%7. Bu liste Aşama 2'nin girdisi.

**Ne anlama geliyor:** Getiri eğrisi kısa uçtan yükseldi; uzun uç Ekim zirvesinden 39 bp geriledi. Kredi primi açılıyor ama genel endekste sınırlı; stres yapay zekanın en zayıf borçlularında. VIX 22-23'te, ama bir aylık gerçekleşen oynaklık \~%31-32: opsiyon piyasası riski ucuz fiyatlıyor ([StockWireX](https://stockwirex.com/analysis/vix-volatility-risk-premium-negative-december-2026/)). Beta-3 portföy için bu, düşüş korumasının henüz pahalı olmadığı anlamına geliyor.

## Yapay zeka finansmanı: hiper ölçekliler para buluyor, teminatsız neocloud borcu kapandı

Son dört haftada yapay zeka borçlanması ikiye ayrıldı. Hiper ölçekliler rekor tahvil sattı ve primleri üç ayda yalnızca 15 bp açıldı. CoreWeave'in teminatsız tahvillerinde prim 557 bp açıldı; müşteri sözleşmesine bağlı teminatlı krediler ise hâlâ açılıyor.

| Gelişme | Tarih | Rakam | Kaynak |
| --- | --- | --- | --- |
| ABD yatırım yapılabilir notlu tahvil ihracı rekor | 4 Kas'a kadar | 1,88 trilyon $; hiper ölçekliler 370,7 milyar $ üstü (\~1/5) | [Reuters/LSEG özeti](https://tech-insider.org/?p=54154) |
| Beş hiper ölçekli ihracı | 29 Eki-4 Kas | \~67 milyar $; 2046 vadeli kuponlar Microsoft %6,15, Meta %7,35, Oracle %8,65; Oracle ayrıca \~10 milyar $ hisse sattı | [SEC şartnameleri özeti](https://fourweekmba.com/ai-five-hyperscaler-bond-deals-raise-66-9b-oracle-pays-8-65/), [Bloomberg Government](https://news.bgov.com/capital-markets/oracle-kicks-off-20-billion-capital-raise-to-fund-ai-spending) |
| Prim ayrışması (3 ay) | 2 Ara | CoreWeave teminatsız +557 bp (getiri \~%17,5); Alphabet, Amazon, Meta, Microsoft +15 bp; veri merkezi proje tahvilleri +118 bp | [Reuters/LSEG özeti](https://fourweekmba.com/ai-coreweave-spreads-widened-37x-big-techs-as-ai-debt-splits/) |
| CoreWeave teminatlı kredi | 3 Ara | 4,35 milyar $, 6 yıl, SOFR+300 bp; Meta'ya kurulu çiplerle teminatlı; talep 10 milyar $ üstü | [Bloomberg haberi](https://finance.technews.tw/2026/12/04/coreweave-speeds-4-3-billion-loan-sale-as-orders-top-8-billion/) |
| Nebius | Ekim-Kasım | CEO bazı sermaye kaynaklarının geçici olarak kapandığını söyledi; Citi'den 40 milyar $ sözleşmeyle desteklenen 3,5 milyar $ 364 günlük kredi | [TechJack](https://techjacksolutions.com/?p=103878), [FourWeekMBA](https://fourweekmba.com/?p=300617) |
| Birincil piyasa | Kasım-Aralık | IFR: birkaç veri merkezi finansmanı beklemede; CoreWeave, Nebius ve Nscale tahvil piyasasından fiilen dışlanmış durumda | [Dealroom](https://dealroom.co/news/168716-coreweave-nebius-and-nscale-effectively-shut-out-of-the-bond-market-as-a/) |
| Talep tarafı | 4 Ara | WSJ: OpenAI 4. çeyrek iç gelir hedeflerinin gerisinde; Oracle −%9,5 ile 3 yılın dibinde; CoreWeave, Nebius, IREN −%11 üstü | [Reuters özeti](https://www.thestandard.com.hk/finance/article/350520/Wall-Street-records-sharp-drop-as-Nvidia-sparks-fresh-AI-worries) |
| Nvidia | Kasım-Aralık | Huang Kasım'da istifa etti, ay sonunda geri döndü; 10-Q gecikti, finansal raporlamada önemli kontrol zayıflıkları açıklandı; hisse Kasım'da −%25 | [AP](https://www.wfsb.com/2026/11/17/another-wipeout-hits-wall-street-nvidia-other-jittery-ai-stocks-swing-lower/?outputType=amp), [24/7 Wall St](https://247wallst.com/investing/2026/12/05/nvidia-delays-its-10-q-and-says-past-internal-control-sign-offs-should-no-longer-be-relied-upon/), [CoinCentral](https://coincentral.com/nvidia-nvda-stock-slides-8-as-board-probe-delays-quarterly-filing/) |
| Yatırım rehberi | Kasım | Hiper ölçekli capex büyümesi 2026 %93 → 2027 %44 (JPMAM); hiper ölçekli ve ilişkili capex 2027 1,7 trilyon $, 2028 1,8 trilyon $ (Morgan Stanley); AI yatırımı 2027 1,4, 2028 1,5 trilyon $ (UBS) | Kurum raporları (Kaynaklar) |
| 2027 borç ihtiyacı | Kasım | AI ile ilgili kamu borcu 2026 \~530, 2027 \~575 milyar $ (GSAM) | GSAM 2027 görünümü |

**Ne anlama geliyor:** Piyasa artık "parayı kim ödüyor" diye soruyor. Hiper ölçekli müşterisi ve al-ya-da-öde sözleşmesi olan varlık finansman buluyor; spekülatif, teminatsız büyüme bulamıyor. İki bulaşma kanalı var. Birincisi, bir neocloud temerrüdü ikinci el GPU fiyatlarını ve donanım siparişlerini vurur. İkincisi, hiper ölçeklilerin capex'i işletme nakdinin \~%115'ine çıktı (GSAM); tahvil arzı arttıkça uzun vadeli faiz yükselir ve yüksek çarpanlı hisseleri bastırır.

## Kurum görüşleri 2027: yatırım sürüyor ama hız yarıya iniyor, en büyük risk AI kredisi

**Hedef hatırlatması:** Yükselişte betasından fazla, düşüşte betasından az. Kurumların hangi alt sektörü sevdiği bize yükseliş motorunu, hangi riski işaret ettiği düşüşte nereden kaçacağımızı söylüyor.

19 kurum raporundan 13'ünü aslından açtım (kurumun kendi PDF'i, sayfası ya da bülteni). GS Research, DWS ve ING'i haber özetiyle, Barclays ve Columbia Threadneedle'ı yalnız ikincil özetle okudum; Invesco'ya hiç ulaşamadım. Ortak paydaş: 2027'de yapay zeka yatırımı büyümeye devam ediyor ama hız yarıya iniyor, Fed 1-2 artışla bitiriyor, en büyük risk AI kredisi ve tahvil arzı.

| Kurum | Kaynak | AI döngüsü | Sevdiği → kaçındığı | Finansman riski | Fed ve 10Y | S&P 2027 | Güvenilirlik |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GSAM | Aslı (PDF) | Zirve değil, karakter değiştirdi; küresel AI yatırımı 1,1 → 1,8 trilyon $; 2028'de yavaşlar | Güç ve şebeke ekipmanı, optik ağ, soğutma, Asya donanımı → bellek (azaltıldı), grup olarak yazılım, CCC kredi, sözleşmesiz kapasite | Teminatsız neocloud tahvillerine temkinli; ortak müşteri üzerinden toplu temerrüt riski | Sığ artış döngüsü; 10Y 2027 sonu %4,6 | Hedef yok; S&P EPS 2027 +%11 | Yüksek |
| Goldman Sachs Research | Özet (aslı giriş istedi) | Global büyüme %2,8; AI capex'in erken zirve yapması üç aşağı riskten biri | AI liderliği kullanıcılara geçer | Tahvil piyasası çalkantısı riski | İlk indirim Aralık 2027; 10Y %4,6; Brent 78 $ | 8.700 (EPS +%11) | Orta |
| JPM Private Bank | Aslı (PDF) | Baz senaryo yavaşlayan capex; 2022'den beri 2 trilyon $ üstü | Hiper ölçekliler en iyi risk/getiri → veri merkezi altyapısı (yarı iletken) beklentiyi aşmakta zorlanır; bozulmaya açık yazılım | Neocloud 1 $ gelire \~3 $ capex; CoreWeave teminatsız primi 1.000 bp üstü; Oracle aykırı | Fed talebi ezmek için değil ayar için artırıyor; 10Y \~%5 | Hedef yok | Yüksek |
| JPMAM | Aslı (PDF) | Hiper ölçekli capex büyümesi %93 → %44; yukarı revizyon olası, 2028'de yavaşlama | Yarı iletken, elektrik ekipmanı, ağ; benimseyiciler (kurumsal yazılım, siber, veri) → ABD mega teknolojiye aşırı maruziyet | Teknoloji primleri açıldı; yazılım kredisine maruz özel kredi fonlarında itfa talebi | Aralık artışı, Mart riski, sonra uzun duraklama; 10Y %4,75-5,25 | Hedef yok; konsensüs EPS +%16 | Yüksek |
| PGIM | Aslı (PDF) | Temel yatırım döngüsü; veri merkezi capex 2027'de 1 trilyon $ üstü | Yarı iletken (merkezde), bellek, bulut, güç ekipmanı, şebeke, siber → uzun vade tahvil, CMBS | CCC'ler kötü; dijital altyapı kredisi seçici | \~100 bp daha, terminal %5 | Hedef yok | Yüksek (aykırı şahin) |
| EFG | Aslı (PDF) | Hiper ölçekli capex 2026 1,45, 2027 2,61 trilyon $ | AI altyapısı, siber, şebeke, trafo, kablo, depolama → uzun vadeli tahvil, tek hisse öncü AI bahsi | Capex işletme nakdini aşıyor; IG ihracı 2027'de 220-420 milyar $ | 1-2 artış, sonra duraklama | Hedef yok; ABD'de hafif fazla ağırlık | Orta (capex rakamı diğerlerinden çok yüksek) |
| HSBC | Aslı (PDF) | Erken benimseme; 2027'de hiper ölçekli satış büyümesi capex büyümesini geçer | Teknoloji fazla ağırlık (bulut, benimseyiciler, seçici SaaS, siber), enerji → açık kaçınma yok | AI tahvil arzı getirileri yukarı itiyor | Piyasa HSBC'den fazla artış fiyatlıyor | Hedef yok | Orta |
| Santander | Aslı (PDF) | İnşa evresi; hiper ölçekli capex 2026'da 700 milyar $ üstü | Belirtilmedi | Borçlanmaya kayış, uzun vade getirileri | 2027'de artış daha az olası; CPI 2027 %2,5 | Hedef yok | Orta |
| Morgan Stanley | Aslı (sayfa) | Hiper ölçekli ve ilişkili capex 2027 1,7, 2028 1,8 trilyon $ | Yüksek kaliteli hiper ölçekliler; hissede maksimum fazla ağırlık → emtia ve nakit | Borçlu ihraçılar refinansmanda zorlanabilir; IG > HY | 2027 başına kadar artış, indirim 2028 | 8.700 | Orta-yüksek |
| UBS GWM (CIO) | Aslı (PDF) | AI yatırımı 1,0 → 1,4 → 1,5 trilyon $ (2026-28; konsensüs 1,6 ve 1,8); 2027 harcamasının \~%80'i beş şirketten | Güçlü bilançolu hiper ölçekliler, hesaplama/döküm/ekipman liderleri, altyapı yazılımı; Euro bölgesi, sanayi, sağlık → ABD hisseleri nötre indi; düşük kaliteli AI tedarikçileri, kaldıraçlı kapasite sağlayıcıları, fiyat artışına bağımlı darboğaz kazananları | Neocloud borçlanma maliyeti yükseliyor; karmaşık finansman ilişkileri gerçek talebi gizleyebilir | Üst sınır %4,50 (Haziran ve Aralık 2027); 10Y %4,75 | 8.200 baz (%50); 9.500 (%20); 7.000 faiz şoku (%10); 5.500 AI çöküşü (%20) | Yüksek |
| DWS | Özet | Altyapıdan uygulamaya geçiş; yarı iletken endeksleri Haziran zirvesinden %20 üstü düştü | Bulut, yazılım, siber; uzay ve savunma → konvansiyonel ofis | Kamu borcu ve vade primi | "Ucuz paranın sonu" | Hedef yok | Orta |
| BlackRock BII | Aslı (sayfa) | Hiper ölçekli 2030'a kadar harcama planları bir yılda 2 → \~6 trilyon $ | Benimseyiciler > inşa edenler; ABD hisse taktik fazla ağırlık → Euro bölgesi tahvilleri | Seçili IG ihraçıları tercih ediyor | Piyasanın beklediğinden az sıkılaştırma; kısa vade hazine | Hedef yok | Orta |
| BofA Global Research | Aslı (bülten) | Capex desteği sürüyor; "AI kaynaklı geri çekilme" risk | Avrupa hisselerinde az ağırlık | AI borcunu değer fırsatı görüyor | 3 artış daha (Ara, Oca, Mar) → %4,50-4,75; 10Y %4,75 | 7.800 (EPS +%14); Hartnett 6.666/7.777/8.888 | Yüksek |
| ING | Özet | AI, 2026 ABD büyümesinin \~1/3'ü; yavaşlar | – | %30 AI düzeltmesi \~24,5 trilyon $ servet kaybı | Aralık artışı, 2027 sonu %4,0; 10Y önce %5,25-5,50 sonra %4,50-4,75; kötü senaryo %6 | – | Orta |
| ABN AMRO | Aslı (sayfa) | AI capex büyümesi \~%70 → \~%35; 2027'de 1,3 trilyon $ | Savunma capex'i AI yavaşlamasını dengeler | Veri merkezi tahvil satışları erken uyarı; AI çöküşü ana risk | İlımlı artışlar, 2027 sonunda indirim kapısı | – | Orta |
| Neuberger Berman | Aslı (sayfa) | Verimlilik "altın çağı"; odak çip ve veri merkezinden kullanıma kayıyor | Benimseyiciler > etkinleştiriciler; altyapı, sanayi, savunma → faize, enerjiye duyarlı ve ince marjlı sektörler; mega şirket ve yarı iletken/bellek yoğunlaşmasının çözülmesini bekliyor | Capex serbest nakdi eziyor, amortisman kârı bastırıyor; zayıf özel kredi borçluları zorlanır | Ekonomi birkaç artışı kaldırır; asıl risk daha büyük hamle ve uzun ucun çapasını kaybetmesi | Hedef yok | Orta-yüksek |

Tabloda olmayanlar: Barclays 2027 için 8.700 hedefliyor, gücü ve ABD'yi seviyor; Columbia Threadneedle enflasyonun yapışkan kalacağını ve tahvillerin koruma sağlamayabileceğini söylüyor (ikincil özet). UBS'in yatırım bankası kolu 8.900 hedefliyor; tablodaki UBS satırı servet yönetimi kolunun raporu. Ek kaynaklar: [UBS Year Ahead 2027 PDF](https://www.ubs.com/us/en/wealth-management/insights/market-news/article/_jcr_content.503631324.file/PS9jb250ZW50L2RhbS9pbXBvcnRlZC9jaW9yZXNlYXJjaC9wZGYvNDAvMjUvMjcvNS80MDI1Mjc1L2VuLzQwMjUyNzUucGRm/4025275.pdf), [Neuberger Solving for 2027](https://www.nb.com/en/global/solving), [Barclays hedefi](https://fourweekmba.com/ai-goldmans-2027-sp-8700-ties-two-rivals-17-over-the-close/).

Kaynaklar tablodaki sırayla: [GSAM](https://am.gs.com/cms-assets/gsam-app/documents/insights/en/evergreen/am-2027-outlook.pdf), [GS Macro Outlook özeti](https://theideafarm.com/?p=15605), [GS ABD hisse görünümü özeti](https://techflowpost.com/en-US/article/35481), [JPM Private Bank](https://www.jpmorgan.com/content/dam/jpmorgan/documents/wealth-management/outlook-2027.pdf), [JPMAM](https://cdn.jpmorganfunds.com/content/dam/jpm-am-aem/americas/us/en/insights/market-insights/investment-outlooks/2027/2027%20Year-Ahead%20Investment%20Outlook.pdf), [PGIM](https://www.pgim.com/content/dam/pgim/us/en/pgim-center/active/documents/campaigns/PGIM_2027%20Global%20Market%20Outlook.pdf), [EFG](https://www.efginternational.com/doc/jcr:de3129b7-c06c-4c00-88ec-b5fe2c46ecd3/EFG_Outlook_2027_TC.pdf/lang:en/EFG_Outlook_2027_EN.pdf), [HSBC](https://www.hsbc.com.my/content/dam/hsbc/en/docs/wealth-insights/market-outlook/investment-outlook/think-future-2027.pdf), [Santander](https://santander.com/content/dam/santander-com/es/contenido-paginas/sala-de-comunicacion/the-year-ahead-2027/the-year-ahead-2027-report.pdf), [Morgan Stanley](https://www.morganstanley.com/insights/articles/stock-market-investment-outlook-2027), [UBS özeti](https://www.jerseyfinance.com/insights/ubs-year-ahead-2027-sustaining-resilience/), [DWS özeti](https://www.wealthbriefing.com/html/article.php/dws-outlines-10-investment-themes-for-2027), [BlackRock](https://www.blackrock.com/za/professionals/insights/blackrock-investment-institute/publications/outlook), [BofA bülteni](https://finviz.com/news/428689/bofa-global-research-sees-steady-global-economic-growth-in-2027-boosted-by-continued-strong-ai-capex), [ING özeti](https://www.finews.com/news/english-news/74488-geopolitical-tensions-high-energy-prices-growing-doubts-about-the-ai-boom-major-bank-ing-expects-a-stable-global-economy-in-2027-and-predicts-slower-growth-for-switzerland), [ABN AMRO](https://www.abnamro.com/research/en/our-research/global-outlook-how-resilient-is-resilience), [17 kurum karşılaştırması](https://cryptocrow.substack.com/p/i-read-17-wall-street-outlooks-for), [S&P hedefleri](https://ca.finance.yahoo.com/news/2027-stock-market-predictions-wall-100002242.html).

Güvenilirlik notu: "Yüksek" = rakam, senaryo ve kaynak veriyor. "Orta" = az rakam ya da yalnız özet okundu. "Düşük" = yalnız ikincil özet. EFG'nin hiper ölçekli capex rakamları (2027'de 2,61 trilyon $) diğer kurumların 1,3-1,8 trilyon $ aralığıyla tutmuyor; tanım farkı olabilir, bu yüzden EFG'nin capex rakamını kullanmadım.

## Uzlaşı haritası: AI ve Fed'de anlaşıyorlar, değer zinciri ve endeks hedefinde bölünüyorlar

**Çoğunluğun aynı fikirde olduğu konular**

- **AI yatırımı 2027'de büyür ama yavaşlar:** 2027 büyüme tahminleri %35 (ABN AMRO) ile %64 (GSAM) arasında; UBS %40, JPMAM %44 diyor; UBS ve Morgan Stanley 2028 için yalnız %6-7 büyüme görüyor. Zirve ve çöküş kimsenin baz senaryosunda yok.
- **Fed 1-2 artışla bitirir:** JPMAM, EFG, ING, Santander, Morgan Stanley ve UBS bu çizgide; BofA üç artışla %4,50-4,75 diyor. İndirimler 2027 sonu ile 2028'e kalıyor.
- **10 yıllık getiri yüksek kalır:** 2027 sonu için %4,6 (GSAM) ile %4,75 (BofA, UBS) arası tahminler; JPMAM %4,75-5,25 aralığı veriyor.
- **AI kredisi ve tahvil arzı en büyük risk:** GSAM, JPM Private Bank, PGIM, Morgan Stanley, UBS, ABN AMRO ve ING teminatsız, kaldıraçlı AI borçlusunu işaret ediyor.
- **Güç ve şebeke AI'nin kazananı:** GSAM, JPMAM, PGIM, EFG, Neuberger ve Barclays; 17 raporun \~8-9'unda geçiyor ([karşılaştırma](https://cryptocrow.substack.com/p/i-read-17-wall-street-outlooks-for)).

**Bölündükleri konular**

| Konu | Bir taraf | Diğer taraf |
| --- | --- | --- |
| İnşa edenler mi, kullananlar mı | Yarı iletken ve hesaplama merkezde: PGIM, UBS (seçici liderler), JPMAM | Benimseyiciler kazanır: BlackRock, Neuberger, DWS, HSBC, GS Research |
| Hiper ölçekliler | En iyi risk/getiri: JPM Private Bank, UBS, Morgan Stanley | Nakit akışı capex'e gidiyor, "daha karmaşık": JPMAM, GSAM (tahvillerinde seçici) |
| Bellek | Seviyor: PGIM | Azalttı: GSAM; yoğunlaşmanın çözülmesini bekliyor: Neuberger |
| Darboğaz kazananları | Seviyor: GSAM, EFG, BlackRock (Çeyrek 4 görünümü) | Fiyat artışına bağımlı darboğazlara temkinli: UBS; altyapı beklentiyi aşamaz: JPM Private Bank |
| ABD mi, dünya mı | ABD fazla ağırlık: Morgan Stanley, BlackRock, EFG, HSBC | Avrupa/Japonya/değer: UBS (ABD nötr), JPMAM |
| Petrol | 75-80 $: GS, ING, BofA, Morgan Stanley, UBS | 90-120 $: PGIM |
| S&P 2027 hedefi | 8.700-9.000: Deutsche Bank, UBS IB, GS, Morgan Stanley, Barclays | 7.800-8.200: BofA, JPMorgan, UBS GWM |

**Aykırı görüşler:** PGIM (Fed terminal %5, petrol 90-120 $), BofA (en düşük hedef ve üç artış), JPM Private Bank (altyapı hisseleri hayal kırıklığı yaratır), UBS GWM (AI çöküşüne %20 olasılık ve 5.500).

**Uzlaşıya karşı en güçlü argüman (kural 5):** Uzlaşı "capex yavaşlar ama sürer, EPS +%11-16, çarpan sabit, endeks +%15-25" diyor. Zayıf halkası çarpan, EPS değil. 2026'daki \~%36 EPS artışının yaklaşık yarısı AI altyapısı kazananlarından geldi ([Goldman Sachs](https://www.goldmansachs.com/insights/articles/s-and-p-500-forecast-to-climb-as-earnings-growth-powers-stocks-higher)). 2028 capex büyümesi %6-7'ye inerse bu kârın büyümesi durur ve piyasa bunu 2027'de fiyatlar. FactSet'e göre analistler yıl başı EPS tahminini ortalama %5,9 fazla yapıyor ([FactSet](https://insight.factset.com/are-industry-analysts-overestimating-sp-500-eps-for-2027)). İleri F/K \~16,9x ile 3 yılın dibinde ama hâlâ 20-25 yıllık ortalamanın (16,4-16,5x) üstünde.

**Bu argümanın testi:** EPS revizyonları hâlâ yukarı; 2026 EPS tahmini 30 Eylül-30 Kasım arasında %1,5 arttı ([FactSet](https://insight.factset.com/analysts-continue-to-increase-eps-estimates-for-sp-500-companies-for-q4)). Yani ayı senaryosu yakın değil ama olasılığı normalden yüksek. Kararım: uzlaşıyı baz senaryo olarak tutuyorum, endeks seviyesini uzlaşının altına çekiyorum ve ayıya %30 veriyorum. Kararı değiştirecek veri: 4. çeyrek bilançolarında hiper ölçeklilerin 2027-28 capex rehberi.

## Geçmiş isabet testi: 2026'da hiçbir kurum Fed'in faiz artıracağını görmedi

2026 tahminlerinde en isabetlisi JPMorgan'ın araştırma kolu oldu: indirim beklemedi, 10 yıllık getiri için en yüksek tahmini verdi. Hiçbir kurum Fed'in faiz artıracağını öngörmedi ve S&P hedeflerinin hepsi bugünkü \~7.048'in üstünde kaldı.

&#91;embedded content: 2026 hedefleri: Reuters ve BNN Bloomberg tabloları (Aralık 2025); 2027 hedefleri: Business Insider/Yahoo, UBS Year Ahead 2027, FourWeekMBA (Barclays); bugünkü seviye $SPY'dan hesaplandı\]

Ekim'deki 7.819 zirvesinde Morgan Stanley'nin 7.800 hedefi neredeyse tam tutuyordu; ölçüm yıl sonuna üç hafta kala yapıldı, yani isabet yola bağlı.

| Kurum | 2026 S&P hedefi | Hata | 2026 sonu Fed tahmini | Hata | 2026 sonu 10Y tahmini | Hata | Skor (0 en iyi) | 2027 ağırlığı |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| JPMorgan (araştırma) | 7.500 | +%6,4 | İndirim yok (Ocak 2026 revizyonu; Aralık 2025'te 1 indirim) | −50 bp | %4,35 | −57 bp | 0,21 | 1,5x |
| HSBC | 7.500 | +%6,4 | İndirim yok | −50 bp | – | – | 0,25 | 1,5x |
| Barclays | 7.400 | +%5,0 | 2 indirim | −100 bp | – | – | 0,35 | 1,5x |
| BofA | 7.100 | +%0,7 | 2 indirim | −100 bp | %4,25 | −67 bp | 0,36 | 1,5x |
| SocGen | 7.300 | +%3,6 | – | – | – | – | 0,10 (tek ölçü) | 1,0x |
| Goldman Sachs | 7.600 | +%7,8 | 2 indirim | −100 bp | %4,40 (Ocak 2026) | −52 bp | 0,40 | 1,0x |
| UBS (yatırım bankası) | 7.500 | +%6,4 | – | – | – | – | 0,50 (tek ölçü) | 1,0x |
| UBS GWM | 7.700 | +%9,2 | \~%3,33 | −80 bp | – | – | 0,50 | 1,0x |
| Deutsche Bank | 8.000 | +%13,5 | 1 indirim | −75 bp | – | – | 0,60 | 0,75x |
| Morgan Stanley | 7.800 | +%10,7 | 2 indirim | −100 bp | – | – | 0,80 | 0,75x |
| Citi | 7.700 | +%9,2 | 3 indirim | −125 bp | – | – | 0,85 | 0,75x |
| JPMAM | – | – | 2 indirim | −100 bp | %3,75-4,25 | −92 bp | 0,90 | 0,5x |
| ABN AMRO | – | – | %2,75-3,00'a indirim | −125 bp | – | – | 1,00 | 0,5x |
| GSAM, JPM Private Bank, PGIM, EFG, Santander, BlackRock, DWS, ING, Neuberger, Columbia, Invesco | İsabet bilinmiyor | – | – | – | – | – | – | 1,0x |

Yöntem: S&P hatası = hedef ÷ 7.048 − 1. Fed hatası = tahmin edilen 2026 sonu faiz orta noktası − gerçekleşen %4,125. 10Y hatası = tahmin − %4,92 (9 Aralık). Skor, mevcut ölçülerde mutlak hata sırasının ortalaması. Ağırlık: skor 0,36 ve altı ile en az iki ölçü 1,5x; tek ölçülüler ve orta skor 1,0x; 0,6-0,85 arası 0,75x; 0,9 üstü 0,5x. Tek yıllık isabet şans olabilir; ağırlık farkını bu yüzden 0,5x-1,5x ile sınırladım. GSAM ve JPM Private Bank'ın kendi 2026 çağrılarını bulamadım; kardeş kurumun isabetini onlara aktarmadım.

İsabet ağırlıklı 2027 S&P ortalaması \~8.460 (+%20); ağırlıksız \~8.520 (hesapladım, hedefi olan 9 kurum).

**Sektör çağrıları:** 2026 görünümleri çoğunlukla AI liderliği ve faiz indirimine dayanıyordu ([QZ](https://qz.com/how-wall-streets-biggest-banks-see-stocks-in-2026), [FinancialContent](https://markets.financialcontent.com/stocks/article/marketminute-2025-12-31-wall-streets-2026-vision-s-and-p-500-targets-rise-as-ai-maturity-and-rate-cuts-take-center-stage)). Yıl enerji (+%38), sağlık ve temel tüketimle (+%16) bitiyor. Citi'nin etkinleştiricilerden benimseyicilere geçiş çağrısı ([MarketWatch](https://www.morningstar.com/news/marketwatch/2025121518/the-last-major-wall-street-bank-to-set-its-2026-target-forecasts-double-digit-gains-for-the-sp-500)) yazılımın −%7,5'i ile tutmadı. Kurum bazında sektör isabetini sistematik puanlamadım.

Kaynaklar: Fed tahminleri [Reuters tablosu](https://www.bnnbloomberg.ca/business/2026/02/06/wall-street-brokerages-pencil-in-mid2026-fed-rate-cuts/), [BoK New York özeti](https://www.asiae.co.kr/en/article/2025122100280665834); S&P hedefleri [Reuters factbox](https://finance.yahoo.com/news/factbox-trend-mainstay-ai-cement-135340837.html), [BNN Bloomberg](https://www.bnnbloomberg.ca/business/2026/02/06/what-to-expect-in-2026-brokerage-forecasts-for-sp-500-global-gdp/), [Goldman 7.600](https://invezz.com/news/2025/12/12/goldman-sachs-sees-sp-500-to-jump-10-in-2026-powered-by-ai/); 10Y [BNN Bloomberg](https://www.bnnbloomberg.ca/business/2025/12/30/us-bonds-shined-in-2025-but-returns-could-lose-altitude-next-year/), [investingLive](https://investinglive.com/news/goldman-sachs-sees-10-year-treasury-yields-rising-despite-fed-rate-cut-odds-20260112), [JPMAM](https://am.jpmorgan.com/ie/institutional/library/global-fixed-income-views); [UBS Year Ahead 2026 tahminleri](https://www.ubs.com/us/en/wealth-management/year-ahead/forecasts.html); [ABN AMRO 2026](https://www.abnamro.com/research/en/our-research/key-views-global-outlook-2026).

## Son veriler hangi görüşleri güçlendiriyor, hangilerini zayıflatıyor

Son veriler en çok iki görüşü güçlendiriyor: "Fed 1-2 artışla biter" ve "teminatsız AI borcu riskli". En çok zayıflattıkları PGIM'in %5 terminal faizi ve 8.900-9.000'lik iyimser endeks hedefleri.

| Görüş | Kimin | Son veri | Sonuç |
| --- | --- | --- | --- |
| Fed 1-2 artış daha, sonra duraklama | JPMAM, EFG, ING, Santander, Morgan Stanley, UBS; BofA (3 artış) | SEP medyanı 2027 için iki artış; çekirdek CPI %0,2'ye indi; Kasım istihdamı −6 bin | Güçlendi |
| Fed terminal %5 | PGIM | SEP %4,6; çekirdek yavaşlıyor; Brent 115 $'dan 90 $'a indi | Zayıfladı |
| Piyasa fazla artış fiyatlıyor | HSBC, BlackRock | 30 Kasım'da Ocak artışı %68 fiyatlıydı; SEP iki artış diyor; istihdam zayıf | Kısmen güçlendi |
| Petrol 75-80 $'a iner | GS, ING, BofA, Morgan Stanley, UBS | Brent Ekim'de 115 $ üstü, 7 Aralık'ta 89,89 $; ABD ham petrol üretimi \~14 milyon varil/günle rekora yakın ([FXEmpire](https://fxempire.com/forecasts/article/brent-oil-slips-as-supply-builds-eur-usd-and-metals-weaken-on-strong-dollar-1648814)) | Güçlendi; 7 Aralık'ta Fujairah açıklarındaki tanker saldırıları risk olarak duruyor |
| Teminatsız neocloud ve HY AI borcu riskli | GSAM, JPM Private Bank, Morgan Stanley, UBS, PGIM; senin görüşün | CoreWeave +557 bp; Nebius CEO'su bazı kaynakların kapandığını söyledi; Warsh en düşük notlularda primin belirgin açıldığını söyledi | Güçlü biçimde güçlendi |
| Hiper ölçekliler en iyi risk/getiri | JPM Private Bank, UBS, Morgan Stanley | Kredi primleri 3 ayda yalnız +15 bp; ama $META yıl başından −%1,6, Oracle 3 yılın dibinde | Karışık: kredisi sağlam, hissesi zayıf |
| Altyapı hisseleri beklentiyi aşamaz | JPM Private Bank | $SMH 3 ayda −%26; Nvidia Ekim'den bu yana \~−%40 | Güçlendi (Nvidia'nın düşüşünün bir kısmı şirkete özgü yönetim krizi) |
| Yarı iletken merkezde, bellek olumlu | PGIM, UBS (seçici liderler) | Aynı veri; KOSPI'de SK hynix ve Samsung'un %10'u aşan günlük düşüşleri (tarihi doğrulanamadı) | Kısa vadede zayıfladı |
| Liderlik benimseyicilere ve yazılıma geçer | BlackRock, Neuberger, DWS, HSBC, GS Research | $IGV yıl başından −%7,5; 4 Aralık'ta yazılım yarı iletkeni 3,4 puan geçti | Henüz kanıt yok |
| Kâr güçlü, çarpan sıkışıyor | GS, BofA; X'teki C1 tezi | FactSet: 2026 EPS tahmini 30 Eylül-30 Kasım arasında +%1,5; ileri F/K 3 yılın dibinde | Güçlendi |
| 8.900-9.000'lik endeks hedefleri | Deutsche Bank, UBS IB, Yardeni, Fundstrat | +%26-28 için çarpan genişlemesi gerekiyor; Fed hâlâ artırıyor | Zayıfladı |
| Aşırı ısınan ekonomi | PGIM | 3. çeyrek GSYH yıllık %4 üstü (Warsh); ama Kasım istihdamı −6 bin, Ekim reel tüketimi yatay | Karışık |

Veri kaynakları önceki bölümlerde; KOSPI düşüşü için [Barchart](https://www.barchart.com/story/news/3105515/applied-materials-semtech-and-nova-stocks-trade-down-what-you-need-to-know), yazılım-yarı iletken farkı için [Longbridge](https://longbridge.com/news/307794818), Nvidia'nın Ekim'den beri düşüşü için [NewsBytes](https://www.newsbytesapp.com/news/business/nvidia-sinks-9-after-sec-filing-delay-what-s-going-on/story), Ekim reel tüketimi için [BEA](https://www.bea.gov/index.ph%70/news/2026/personal-income-and-outlays-october-2026).

## Senin görüşün (Girdi B): finansman uyarın en güçlü, "bağımsız uzay" iddian en zayıf

Altı iddianın ikisine katılıyorum, üçüne kısmen, birine katılmıyorum. Veriyle en güçlü desteklenen dış finansman uyarın; en zayıfı $RKLB'nin yapay zekadan bağımsız olduğu iddiası.

| İddia | Dayandığı varsayım | Veri testi | Karar |
| --- | --- | --- | --- |
| AI teması güçlü kalacak | Yatırım ve kârlar büyümeyi sürdürür | 2027 AI yatırımı +%35-64 (kurumlar), 2027 S&P EPS beklentisi +%11-16. Ama $SMH 3 ayda −%26, Nvidia Ekim'den \~−%40: piyasa 2028 yavaşlamasını fiyatlamaya başladı | **Kısmen.** Tema güçlü, temanın hisseleri değil; 2027'de ikisi ayrışabilir |
| Dış finansmana bağlı şirketler riskli; $NBIS'i bu yüzden sattın | Neocloud'lar ve borçla büyüyenler sermaye bulamazsa ilk onlar zarar görür | CoreWeave teminatsız primi 3 ayda +557 bp; Nebius'un CEO'su bazı kaynakların kapandığını söyledi; $NBIS 3 ayda −%60, 10 Aralık'ta −%9,9. Hiper ölçekli sözleşmesine dayanan teminatlı krediler ise hâlâ açılıyor | **Katılıyorum.** İnce ayar: risk "neocloud" etiketi değil, sözleşmesiz ve teminatsız büyüme. Tutarsızlık: portföyündeki $DOCN aynı alt sektörde ve 3 ayda −%42. $DOCN, $CBRS ve $BE'nin finansman bağımlılığını Aşama 3'te ölçeceğim |
| Darboğazları seviyorsun: enerji, elektrik ekipmanı, soğutma, optik, bellek | Arz kıtlığı fiyat gücü verir ve capex sürdükçe sürer | Güç ve şebeke en kalabalık kurum teması (17 raporun \~8-9'u). UBS fiyat artışına bağımlı darboğaz kazananlarına temkinli; GSAM 2027 için belleği arz artışı gerekçesiyle azalttı; JPM Private Bank altyapının beklentiyi aşamayacağını söylüyor. 2028 capex büyümesi %6-7 olursa (UBS, MS) darboğaz çözülür. $VRT 3 ayda −%31, $SITM −%32 | **Kısmen.** 2027'de capex sürdüğü için darboğazlar değerini korur; ama tema kalabalık ve 2028 kapasite riski fiyatlanmaya başladı. Bellek ayrı değerlendirilmeli: döngü zirvesi riski en yüksek darboğaz |
| $RKLB AI'dan bağımsız ayrı bir hikâye | Uzay talebi AI capex'ine bağlı değil | Son 3 ayda günlük getirilerde $RKLB ile $SMH arasındaki korelasyon 0,80, $SPY'a göre beta 3,0. $SPY'ın %1'den fazla düştüğü 11 günde $RKLB ortalama −%6,8, $SMH −%5,6 (hesapladım; Unusual Whales verisi, 64 gün) | **Katılmıyorum** (piyasa davranışı açısından). İş modeli ayrı olabilir ama hisse yüksek betalı AI sepetiyle birlikte hareket ediyor. Beta kaynağı olarak işe yarar, çeşitlendirici olarak yaramıyor |
| Dip arıyorsun, yükseliş başladıktan sonra kovalamıyorsun | Dipten alım daha iyi risk/getiri verir | ANA HEDEF yükselişte önden gitmeyi istiyor; kitap kuralı da grafiğin yalnız boyutu ve zamanı değiştirdiğini söylüyor. $NBIS'in 3 ayda −%60'ı düşen bıçak riskini gösteriyor | **Kısmen.** Dip arama seçim ölçütü değil, boyut ve zamanlama disiplini olarak kalmalı. Kitaptaki üç parçalı alım bu ikisini birleştiriyor |
| Bilinçli olarak yüksek risk taşıyorsun | Yüksek beta uzun vadede daha çok kazandırır | Son 3 ayda $SPY −%7,2 iken $DOCN −%42 (5,9 kat), $SITM −%32 (4,5 kat), $VRT −%31 (4,4 kat), $NBIS −%60 (8,4 kat); $RKLB −%8,5 (6 ayda −%46) | **Katılıyorum,** ama rakamlar düşüşte yakalama oranının 3'ün çok üstüne çıkabildiğini gösteriyor. Mevcut isimler ANA HEDEF'in "düşüşte betadan az kayıp" ayağını son 3 ayda sağlamadı |

Fiyat verisi: Unusual Whales, 10 Aralık kapanışı; oranları hesapladım (hisse getirisi bölü endeks getirisi). $CBRS, $BE ve $COHR'un 3 aylık verisini Aşama 3'te alacağım. Finansman verileri için AI finansmanı bölümündeki kaynaklar geçerli.

## X yatırımcıları (C1-C4): Family Portfolio'nun makro tezi tutuyor, kendi hisseleri tezle çelişiyor

C1'in makro tezi veriyle büyük ölçüde destekleniyor: 2028 capex büyümesi %6-7'ye inerken kâr tahminleri artıyor ve çarpan sıkışıyor. Ama yazarın kendi portföyünün %35'i tam da capex'e bağımlı isimlerde; $NET ve $PLTR ise tezin öngördüğü çarpan normalleşmesine en açık iki hisse.

### Üç portföyün kıyası

| Portföy | Yıl başından getiri | Nakit | Öne çıkan ağırlıklar | Tez (tek cümle) | Kaynak |
| --- | --- | --- | --- | --- | --- |
| C2 Kaya Finance | +%41,67 (9 Ara) | %21,3 | $AVGO, $META, $RKLB, $AXON, $AMZN (ağırlık sırasına yakın) | AI liderleri, bağlantı çipleri, platformlar, uzay ve güvenlik; yüksek nakitle | X paylaşımı; bağımsız doğrulanamadı |
| C3 Portföyüm 2026 | +%18,51 (9 Ara) | Yok | $BE %17,9, SK hynix %10,3, $DELL %9,2, $CRDO %8,0 | AI altyapı darboğazları: bellek, ağ, enerji, yarı iletken; ağırlığın %14,9'u ABD dışı | X paylaşımı |
| C4 Family Portfolio | Verilmedi | Verilmedi | $AXON %11, $RKLB %10, $PLTR %9, $DOCN %8, $SITM %8 | Dağıtım gücü, güvenlik ve AI uygulamaları, uzay; capex sürprizine bağlı olmayanlar | X paylaşımı |
| Kıyas: S&P 500 | +%6,1 (9 Ara); +%3,0 (10 Ara) | – | – | – | hesapladım |

**Ortak hisseler:** Üç portföyde de yalnız $RKLB var; üç yazar da uzayı AI dışı ikinci ayak olarak taşıyor. C2 ile C4'ün ortakları $ALAB, $AMZN, $AXON, $CBRS, $CRWD, $META, $NET, $SPCX (platform, güvenlik, uzay). C2 ile C3'ün ortakları $BE, $CRDO, $FPS, $MU (enerji ve bağlantı darboğazı). C3 ile C4'ün ortakları $SITM ve $VRT. Senin yedi hissenin hepsi en az bir portföyde var; portföyün C3'ün altyapı tezi ile C4'ün karışımı.

### C1 tezinin testi

| Varsayım | Veri | Sonuç |
| --- | --- | --- |
| Capex büyümesi 2027'de \~%40, 2028'de \~%15 | UBS: AI yatırımı 2027 +%40, 2028 +%7; Morgan Stanley: 1,7 → 1,8 trilyon $ (+%6); JPMAM: 2027 +%44 | Destekleniyor; 2028 yavaşlaması %15'ten de sert olabilir |
| Kazanç tahminleri düşmüyor | FactSet: 2026 EPS tahmini 30 Eylül-30 Kasım +%1,5; 2027 tahmini 427,70 $ | Destekleniyor; FactSet'in ortalama %5,9 fazla tahmin uyarısı geçerli |
| Yalnız çarpanlar normalleşiyor | İleri F/K Mart'ta 21,2x, 5 Kasım'da 17,7x, bugün \~16,9x | Destekleniyor; 2026 bunu zaten yaşadı |
| Piyasa 2028'e bakar | 3. çeyrekte S&P şirketlerinin %85'i EPS beklentisini aştı ([FactSet](https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_120426.pdf)), ama $SMH 3 ayda −%26 | Destekleniyor |
| Dağıtım gücü olanlar korur | Yıl başından $AMZN +%8, $META −%2, $MELI −%30, $AXON −%32 (Unusual Whales) | 2026'da desteklenmedi; tez 2027 için, henüz sınanmadı |

Karar: Makro tezine **katılıyorum**. Tezin hisse seçimine uygulanışına **kısmen** katılıyorum: C4'ün %35'i ($NBIS %6, $DOCN %8, $SITM %8, $VRT %7, $CBRS %4, $ALAB %2) büyümesi doğrudan capex'e bağlı isimler. Yazar kendi testini kendi portföyüne uygulamamış.

### Sıfır çarpan genişlemesi testi: $NET ve $PLTR

Test kelimesi kelimesine uygulanırsa (çarpan bugünkü seviyede kalsın) iki hisse de geçer, çünkü getiri büyümeye eşit olur. Yazarın tezi ise çarpanların normalleşeceğini söylüyor; asıl soru bu.

- **$PLTR:** 3. çeyrekte gelir +%96, düzeltilmiş faaliyet marjı %62, serbest nakit akışı marjı %53; 2026 gelir rehberi 8,53 milyar $ ([SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm), [Earnings Whispers](https://www.earningswhispers.com/article/PLTR/2611026214)). Piyasa değeri 434,6 milyar $, nakit 10,4 milyar $; firma değeri/2026 satış 49,7x (hesapladım).
- **$NET:** 3. çeyrekte gelir +%39, serbest nakit akışı marjı %10, GAAP faaliyet zararı (−%9); 2026 gelir rehberi 2,96 milyar $ ([SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001477333/000147733326000060/q326exhibit991.htm), [Nasdaq transkript özeti](https://www.nasdaq.com/articles/cloudflare-net-q3-2026-earnings-call-transcript)). Piyasa değeri 113,7 milyar $; fiyat/2026 satış 38,4x (hesapladım, borç dahil değil).

3 yıllık yıllık getiri = (1 + büyüme) × (çıkış çarpanı ÷ bugünkü çarpan)^(1/3) − 1; seyrelme ve temettü yok.

| $PLTR, yıllık gelir büyümesi | Çıkış 15x | 25x | 35x | 49,7x (sabit) |
| --- | --- | --- | --- | --- |
| %30 | −%12,8 | +%3,4 | +%15,6 | +%30,0 |
| %45 | −%2,7 | +%15,3 | +%29,0 | +%45,0 |
| %60 | +%7,3 | +%27,2 | +%42,3 | +%60,0 |

| $NET, yıllık gelir büyümesi | Çıkış 10x | 15x | 25x | 38,4x (sabit) |
| --- | --- | --- | --- | --- |
| %25 | −%20,1 | −%8,6 | +%8,4 | +%25,1 |
| %35 | −%13,8 | −%1,3 | +%17,1 | +%35,1 |
| %45 | −%7,4 | +%6,0 | +%25,7 | +%45,1 |

Sonuç: Çarpan yarıya inse bile $PLTR yıllık %45 büyümeyi 3 yıl sürdürürse yılda \~%15 kazandırır. $NET yıllık %35 büyüyüp çarpanı 15x'e inerse yılda \~−%1 getirir. Yani $NET tezin normalleşme versiyonunu geçemiyor; $PLTR ancak %40 üstü büyüme 3 yıl sürerse geçiyor. Çıkış çarpanları benim senaryo varsayımım, sektör ortalaması değil; Aşama 3'te emsal çarpanlarla değiştireceğim.

### Görüşlerin kararı

- **C1, Family Portfolio tezi:** Makro kısmına katılıyorum; hisse uygulamasına kısmen.
- **C2, Kaya Finance:** Tez (portföyden çıkardım): AI liderleri, platformlar, uzay ve güvenlik, %21 nakit tamponuyla. Varsayım: liderler ve nakit hem yükselişi hem düşüşü yönetir. Veri: +%41,67 ile S&P'yi \~35 puan geçti; %21 nakit betayı düşürür. **Kısmen**: getiri tezi destekliyor ama bağımsız doğrulanamadı; yüksek nakit bizim beta ≥ 3 şartımızla çelişir.
- **C3, Portföyüm 2026:** Tez: AI altyapı darboğazları. Varsayım: capex sürer, darboğaz fiyat gücü kalır. Veri: 2027 capex büyümesi sürüyor ama $SMH 3 ayda −%26 ve 2028 büyümesi %6-7; ağırlığın %14,9'u bizim evrene giremeyen ABD dışı hisseler. **Kısmen**: 2027'nin ilk yarısı için savunulabilir, 2028 yavaşlamasına en açık portföy.
- **C1 ile C3 çelişkisi:** (a) C1 capex'in 2028'de yavaşlayacağını ve altyapı hisselerinin 2027'de yatay kalacağını; C3 capex'in süreceğini ve darboğazların kazanacağını varsayıyor. (b) Veri: 2027 capex +%35-64, 2028 +%6-7; altyapı hisseleri son 3 ayda −%26 ile −%42 arası. (c) Karar: piyasa C1'i fiyatlamaya başladı; altyapıda yalnız değerlemesi yavaşlamayı zaten iskonto eden ve sözleşmeli talebi olan isimler. (d) Kararı değiştirecek veri: Ocak sonu-Şubat başındaki 4. çeyrek bilançolarında hiper ölçeklilerin 2027-28 capex rehberi. 2028 için %15 üstü rehber C3'ü haklı çıkarır.

## 2027 makro senaryoları: baz %50, boğa %20, ayı %30

**Hedef hatırlatması:** Yükselişte betasından fazla, düşüşte betasından az. Senaryolar beta-3 portföyün her durumda mutlak olarak ne yaşayacağını gösteriyor.

Baz senaryoda AI döngüsü yavaşlayarak sürüyor, Fed Ocak-Mart'ta 1-2 artışla duruyor ve S&P 2027 sonunda \~8.060'ta. Boğa \~9.450, ayı \~5.700; olasılık ağırlıklı beklenti \~7.630 (+%8).

| Senaryo | Olasılık | Fed ve faiz | Enflasyon ve petrol | AI capex ve kredi | S&P 2027 sonu | Beta-3 portföy (kaba) | Kim kazanır |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Baz: yavaşlayan ama süren döngü | %50 | Ocak/Mart'ta 1-2 artış (üst sınır %4,50-4,75), sonra bekleme; 10Y %4,6-5,0 | Çekirdek PCE 2027 sonu \~%2,6-2,8; Brent 80-90 $ | 2027 capex +%35-45, 2028 için yavaşlama rehberi; stres neocloud ve HY ile sınırlı | \~8.060 (+%14) | \~+%43 | Sözleşmeli darboğazlar, platformlar, nakit üreten altyapı; teminatsız neocloud değil |
| Boğa: Fed erken durur, AI getirisi kanıtlanır | %20 | Ocak'ta duraklama, 2027'de 1-2 indirim; 10Y %4,3-4,6 | Çekirdek PCE %2,5 altı; Brent 75-80 $ | Capex yukarı revize, 2028 rehberi +%15-20; kredi primleri daralır | \~9.450 (+%34) | \~+%100 | Tüm yüksek betalı AI altyapısı, bellek, neocloud dahil |
| Ayı: AI kredi kazası ve aşırı sıkılaştırma | %30 | Üç ve üstü artış (PGIM'in %5'i) ya da artış sonrası resesyon; 10Y %5,25-6 (ING kötü senaryo) | Yapışkan çekirdek ya da yeni enerji şoku (Hürmüz) | Neocloud temerrüdü, hiper ölçekliler 2028 capex'ini keser, AI donanım kârı düşer | \~5.700 (−%19) | \~−%58 | Nakit ve kısa vade tahvil; beta-3 portföy için en kötü durum |

**Endeks hesabı** (hesapladım; ileri 12 ay EPS × ileri F/K): Baz, 2027 EPS \~415 $ ve 2028'de +%11 ile \~461 $ × 17,5x. Boğa \~484 $ × 19,5x. Ayı, 2026 EPS'inin (\~367 $) %3 altında \~356 $ × 16,0x. EPS tabanı FactSet: 2026 için 367,20 $, 2027 için 427,70 $; ortalama fazla tahmin düzeltmesiyle 403-425 $. F/K seçimi: baz 15 yıllık ortalamaya (17,6x) yakın, boğa 10 yıllık ortalamaya (19,1x) yakın, ayı 25 yıllık ortalamanın (16,4x) altında.

**Kurumlarla kıyas:** İsabet ağırlıklı kurum ortalaması \~8.460; UBS GWM'nin kendi olasılık ağırlıklı değeri 7.800 (dört senaryo üzerinden hesapladım). Baz senaryom kurum ortalamasının altında, çünkü çarpan sıkışması sürüyor ve Fed hâlâ artırıyor.

**Neden ayıya %30:** Fed artırıyor ve noktalar iki artış daha diyor; AI kredisinde stres başladı; Nvidia'da yönetim krizi sürüyor. UBS GWM AI çöküşüne %20, faiz şokuna %10 veriyor (toplam %30 aşağı senaryo); PGIM resesyon olasılığının \~%25'e yükseldiğini söylüyor. **Neden boğaya %20:** Kazanç revizyonları yukarı, petrol 115 $'dan 90 $'a indi, F/K 3 yılın dibinde; UBS da yukarı senaryoya %20 veriyor.

**Beta-3 uyarısı:** Hesap kaba (endeks değişimi × 3). Gerçekte yüksek betalı hisselerde düşüşteki beta yükseliştekinden büyük olabiliyor: son 3 ayda $SMH endeksin 3,7 katı, $DOCN 5,9 katı düştü. Endeks −%20'de beta-3 portföy tahminen −%60; endeks +%14'te +%43.

**Olasılıkları değiştirecek tetikleyiciler:**

- 15 Aralık Kasım PPI, 23 Aralık Kasım PCE, 13 Ocak 2027 Aralık CPI.
- 26-27 Ocak 2027 FOMC: duraklama boğaya, 50 bp artış ayıya kaydırır.
- Ocak sonu-Şubat başı hiper ölçekli bilançoları: 2028 capex rehberi.
- CoreWeave tahvil getirisinin %20'yi ya da HY priminin %4'ü aşması ayıya kaydırır.
- Brent'in 100 $'ı aşması (Hürmüz) enerji şokunu geri getirir.
- Nvidia 10-Q'su ve yönetim kurulu soruşturmasının sonucu.

## Öz denetim: en zayıf varsayımım kredi stresinin neocloud'larla sınırlı kalması

**Hedef hatırlatması:** Yükselişte betasından fazla, düşüşte betasından az. Bu varsayım yanlışsa "düşüşte az kayıp" ayağı bütün AI altyapısında aynı anda çöker.

Bu aşamadaki en zayıf varsayımım, 2027'de AI capex'in büyümeyi sürdürmesi ve kredi stresinin teminatsız neocloud'larla sınırlı kalması.

- **Neden zayıf:** Hiper ölçeklilerin capex'i işletme nakdinin \~%115'i (GSAM) ve 2027'de \~575 milyar $ AI borcu gerekiyor. OpenAI'ın gelir hedeflerinin gerisinde kaldığı haberi, talep zincirinin en uç müşterisinde sorun olabileceğini gösteriyor. GSAM aynı müşteriye bağlı borçluların birlikte temerrüde düşebileceğini yazıyor.
- **Yanlışsa ne olur:** Ayı olasılığı %50'nin üstüne çıkar. Aşama 2'de AI altyapısının bütün alt sektörleri (çip, bağlantı, bellek, güç, optik) düşüş direnci puanında sert ceza alır. Beta-3 portföy endeks −%20'de −%60'ın da altına inebilir.
- **Nasıl izlerim:** CoreWeave tahvil getirileri, HY primi (BAMLH0A0HYM2), veri merkezi proje tahvili primleri, hiper ölçeklilerin 4. çeyrek capex rehberi.
- **İkinci zayıf varsayım:** Kurum isabet ağırlıkları tek yıla dayanıyor ve şans payı büyük; ağırlık farkını bu yüzden küçük tuttum.
- **Üçüncü:** S&P seviyesini $SPY'dan türettim (\~±10 puan hata payı); kesin kapanış yayımlanınca güncellenmeli.

## Doğrulama döngüsü: 5/5 rakam doğrulandı, biri tek birincil kaynağa dayanıyor

| Rakam | İlk kaynak | Yeniden kontrol | Sonuç |
| --- | --- | --- | --- |
| Kasım CPI: manşet −%0,1 ve yıllık %3,7; çekirdek %0,2 ve %2,9 | BLS bülteni | BLS bülteni ikinci kez okundu, rakamlar metinden alındı; açıklama öncesi FactSet konsensüsü aynı rakamları bekliyordu. Açıklama sonrası bağımsız haber henüz indekslenmedi | Doğrulandı (tek birincil kaynak) |
| Fed faiz aralığı %4,00-4,25, oy 12-0 | Fed açıklaması | Warsh'ın basın toplantısı transkripti; ABN AMRO'nun FOMC notu | Doğrulandı |
| SEP 2027 medyan faizi %4,6 | SEP tablosu | Warsh'ın açılış konuşması; ABN AMRO'nun "2027'de 50 bp daha" notu | Doğrulandı |
| 10 yıllık getiri %4,92 (9 Ara) | Unusual Whales getiri eğrisi | Alpha Vantage'taki Hazine sabit vade serisi | Doğrulandı |
| FactSet 2027 EPS tahmini 427,70 $ | FactSet Earnings Insight (arama) | FactSet Insight makalesi yeniden okundu | Doğrulandı |

Ek tutarlılık kontrolleri: 2025 sonu S&P kapanışı (6.845,50) AP'nin 2 ve 8 Aralık haberlerinden ayrı ayrı hesaplandığında aynı çıktı. $SPY/S&P oranı 3 ve 8 Aralık'ta 0,0998 ile tutarlı. $PLTR'ın 3. çeyrek geliri (2,313 milyar $) SEC 8-K, Earnings Whispers ve SiliconANGLE'da aynı.

## Eksikler

Atladığım, kısaltığım ya da doğrulayamadığım her şey:

- **Kurum raporları:** GS Research 2027 raporu giriş istedi; GS görüşleri haber özetlerinden ve GSAM PDF'inden. DWS ve ING'in aslı açılmadı (haber özeti), Barclays ve Columbia Threadneedle yalnız ikincil özet, Invesco'ya hiç ulaşılamadı.
- **Kısmi okuma:** GSAM, EFG, Santander ve UBS PDF'leri sayfa okuma aracının sınırı yüzünden kısmen okundu; ilgili bölümler kapsandı ama kalan sayfalarda ek bilgi olabilir.
- **Piyasa verisi:** FedWatch'ın Fed ve CPI sonrası olasılıkları doğrulanamadı (son veri 30 Kasım). 10 Aralık'ın 2Y, 10Y, dolar, Nasdaq vadeli ve VIX kapanışları ile günün satışının nedeni doğrulanamadı. HY priminin 1 yıllık aralığı yok.
- **Enflasyon:** Kasım CPI için açıklama sonrası ikinci bağımsız kaynak yok; süper çekirdek bültende yok.
- **Fed:** 9 Aralık sonrası başkanın ayrı bir konuşması bulunamadı.
- **İsabet testi:** S&P, Fed ve 10Y ile sınırlı; kurum bazında sektör çağrıları puanlanmadı. Bazı Fed tahminleri Aralık 2025 yerine Ocak-Şubat 2026 tablosundan. GSAM ve JPM Private Bank'ın kendi 2026 çağrıları bulunamadı.
- **X portföyleri:** C2 ve C3 getirileri X paylaşımından, bağımsız doğrulanamadı; C4'ün getirisi verilmemiş.
- **$NET ve $PLTR testi:** 2027 konsensüs büyümesi alınmadı, senaryo ızgarası kullanıldı; $NET'in borcu firma değerine eklenmedi.
- **Korelasyon:** $RKLB testi yalnız 3 aylık günlük veriyle (64 gözlem); 10 aylık ölçüm Aşama 2-3'te. $CBRS, $BE ve $COHR'un düşüş verisi alınmadı.
- **Araçlar:** Kitabın PDF'i ekli değil, kurallar komuttaki haliyle uygulanacak. Chrome kullanılmadı; Koyfin, TIKR ve Seeking Alpha abonelik içeriğine erişim yok. Alpha Vantage'ın şirket özeti ve endeks verisi ücretli planda; şirket verileri Aşama 3'te Unusual Whales ve SEC'ten alınacak.

## Aşama 2'ye devir özeti

Baz senaryoda (%50) AI yatırımı 2027'de %35-64 büyüyor ama 2028'de %6-7'ye iniyor; Fed Ocak-Mart'ta 1-2 artışla %4,50-4,75'te duruyor, 10Y %4,6-5,0, S&P 2027 sonu \~8.060. Boğa %20 (\~9.450), ayı %30 (\~5.700). Kurum uzlaşısı güç/şebeke ve benimseyicileri seviyor, teminatsız AI borcundan ve belleğin döngü zirvesinden kaçınıyor; son veriler en çok "Fed 1-2 artışla biter" ve "teminatsız AI borcu riskli" görüşlerini güçlendiriyor. Sektör aşamasında altı şeyi test edeceğim: (1) neocloud ve dış finansmana muhtaç alt sektörler ($NBIS, $DOCN) ayıda en çok kaybeden ve son 3 ayda aşağı yakalaması en yüksek grup, baştan düşük ağırlık tavanı alacak; (2) güç, soğutma ve optik darboğazları kurumların en kalabalık teması ve 3 ayda %30-40 düştü, sipariş, teslim süresi ve değerleme verisiyle "fiyatlanmış mı" sorusunu cevaplayacağım; (3) bellek döngü zirvesi testine girecek; (4) yazılım ve güvenlik kurumlarca seviliyor ama çarpan normalleşmesine en açık grup; (5) uzay temelde ayrı ama son 3 ayda AI sepetiyle 0,80 korelasyonlu, yani çeşitlendirici değil beta kaynağı; (6) platformlar ($AMZN, $META, $MELI) düşüşte az kayıp ayağının adayı ama beta ≥ 3 şartını zorlaştırıyor. Beta ≥ 3 ile "düşüşte betadan az kayıp" arasında doğal bir gerilim var; Aşama 2'de her alt sektör için ETF ya da eşit ağırlıklı sepetle haftalık yukarı/aşağı yakalama oranlarını ölçüp bu gerilimi en iyi yöneten sektör karışımını ve ağırlık aralıklarını çıkaracağım.

## Kaynaklar

**Resmi veri:** [BLS Kasım CPI bülteni](https://www.bls.gov/news.release/cpi.nr0.htm) · [BLS CPI sayfası](https://www.bls.gov/cpi/) · [BLS Ekim PPI](https://www.bls.gov/opub/ted/2026/producer-price-index-up-6-5-percent-for-the-year-ended-october-2026.htm) · [BLS PPI takvimi](https://www.bls.gov/schedule/news_release/ppi.htm) · [BEA Ekim PCE](https://bea.gov/news/2026/personal-income-and-outlays-october-2026) · [Fed 9 Aralık açıklaması](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm) · [Fed projeksiyonları](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm) · [Warsh basın toplantısı transkripti](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261209.pdf) · [FOMC takvimi](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) · [FRED HY primi](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)

**Kurum raporları (aslı):** [GSAM](https://am.gs.com/cms-assets/gsam-app/documents/insights/en/evergreen/am-2027-outlook.pdf) · [JPM Private Bank](https://www.jpmorgan.com/content/dam/jpmorgan/documents/wealth-management/outlook-2027.pdf) · [JPMAM](https://cdn.jpmorganfunds.com/content/dam/jpm-am-aem/americas/us/en/insights/market-insights/investment-outlooks/2027/2027%20Year-Ahead%20Investment%20Outlook.pdf) · [PGIM](https://www.pgim.com/content/dam/pgim/us/en/pgim-center/active/documents/campaigns/PGIM_2027%20Global%20Market%20Outlook.pdf) · [EFG](https://www.efginternational.com/doc/jcr:de3129b7-c06c-4c00-88ec-b5fe2c46ecd3/EFG_Outlook_2027_TC.pdf/lang:en/EFG_Outlook_2027_EN.pdf) · [HSBC](https://www.hsbc.com.my/content/dam/hsbc/en/docs/wealth-insights/market-outlook/investment-outlook/think-future-2027.pdf) · [Santander](https://santander.com/content/dam/santander-com/es/contenido-paginas/sala-de-comunicacion/the-year-ahead-2027/the-year-ahead-2027-report.pdf) · [Morgan Stanley](https://www.morganstanley.com/insights/articles/stock-market-investment-outlook-2027) · [UBS GWM](https://www.ubs.com/us/en/wealth-management/insights/market-news/article/_jcr_content.503631324.file/PS9jb250ZW50L2RhbS9pbXBvcnRlZC9jaW9yZXNlYXJjaC9wZGYvNDAvMjUvMjcvNS80MDI1Mjc1L2VuLzQwMjUyNzUucGRm/4025275.pdf) · [Neuberger](https://www.nb.com/en/global/solving) · [BlackRock BII](https://www.blackrock.com/za/professionals/insights/blackrock-investment-institute/publications/outlook) · [BofA bülteni](https://finviz.com/news/428689/bofa-global-research-sees-steady-global-economic-growth-in-2027-boosted-by-continued-strong-ai-capex) · [ABN AMRO](https://www.abnamro.com/research/en/our-research/global-outlook-how-resilient-is-resilience)

**Kurum özetleri ve hedefler:** [GS Macro Outlook özeti](https://theideafarm.com/?p=15605) · [GS hisse görünümü özeti](https://techflowpost.com/en-US/article/35481) · [GS 2026 hedef revizyonu](https://www.goldmansachs.com/insights/articles/s-and-p-500-forecast-to-climb-as-earnings-growth-powers-stocks-higher) · [DWS](https://www.wealthbriefing.com/html/article.php/dws-outlines-10-investment-themes-for-2027) · [ING](https://www.finews.com/news/english-news/74488-geopolitical-tensions-high-energy-prices-growing-doubts-about-the-ai-boom-major-bank-ing-expects-a-stable-global-economy-in-2027-and-predicts-slower-growth-for-switzerland) · [UBS (Jersey Finance)](https://www.jerseyfinance.com/insights/ubs-year-ahead-2027-sustaining-resilience/) · [17 kurum karşılaştırması](https://cryptocrow.substack.com/p/i-read-17-wall-street-outlooks-for) · [2027 S&P hedefleri (BI/Yahoo)](https://ca.finance.yahoo.com/news/2027-stock-market-predictions-wall-100002242.html) · [Barclays ve GS hedefleri](https://fourweekmba.com/ai-goldmans-2027-sp-8700-ties-two-rivals-17-over-the-close/) · [BofA ve S&P rekoru](https://coinpedia.org/news/bank-of-america-sees-sp-500-hitting-7800-by-end-of-2027/)

**İsabet testi:** [Reuters 2026 hedefleri](https://finance.yahoo.com/news/factbox-trend-mainstay-ai-cement-135340837.html) · [BNN Bloomberg hedefler](https://www.bnnbloomberg.ca/business/2026/02/06/what-to-expect-in-2026-brokerage-forecasts-for-sp-500-global-gdp/) · [Reuters Fed tablosu](https://www.bnnbloomberg.ca/business/2026/02/06/wall-street-brokerages-pencil-in-mid2026-fed-rate-cuts/) · [BoK New York özeti](https://www.asiae.co.kr/en/article/2025122100280665834) · [10Y tahminleri](https://www.bnnbloomberg.ca/business/2025/12/30/us-bonds-shined-in-2025-but-returns-could-lose-altitude-next-year/) · [GS 10Y](https://investinglive.com/news/goldman-sachs-sees-10-year-treasury-yields-rising-despite-fed-rate-cut-odds-20260112) · [JPMAM 2026](https://am.jpmorgan.com/ie/institutional/library/global-fixed-income-views) · [UBS 2026 tahminleri](https://www.ubs.com/us/en/wealth-management/year-ahead/forecasts.html) · [ABN AMRO 2026](https://www.abnamro.com/research/en/our-research/key-views-global-outlook-2026) · [GS 7.600](https://invezz.com/news/2025/12/12/goldman-sachs-sees-sp-500-to-jump-10-in-2026-powered-by-ai/) · [Citi 7.700](https://www.morningstar.com/news/marketwatch/2025121518/the-last-major-wall-street-bank-to-set-its-2026-target-forecasts-double-digit-gains-for-the-sp-500) · [QZ](https://qz.com/how-wall-streets-biggest-banks-see-stocks-in-2026) · [FinancialContent](https://markets.financialcontent.com/stocks/article/marketminute-2025-12-31-wall-streets-2026-vision-s-and-p-500-targets-rise-as-ai-maturity-and-rate-cuts-take-center-stage)

**Piyasa, istihdam ve kazanç:** [AP endeks kapanışları](https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-tuesday-1282026-nid08122026/) · [FactSet F/K](https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_110626.pdf) · [FactSet 2027 EPS](https://insight.factset.com/are-industry-analysts-overestimating-sp-500-eps-for-2027) · [FactSet revizyonlar](https://insight.factset.com/analysts-continue-to-increase-eps-estimates-for-sp-500-companies-for-q4) · [FactSet 4 Aralık](https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_120426.pdf) · [FedWatch Ocak](https://247wallst.com/investing/2026/12/01/traders-now-see-the-fed-hiking-rates-in-december-and-again-in-january/) · [Kalshi](https://fourweekmba.com/ai-kalshi-puts-dec-9-fed-hike-at-94-january-only-55/) · [Mitrade](https://www.mitrade.com/insights/news/live-news/article-8-2299771-20261207) · [Greenleaf](https://greenleaftrust.com/news/november-jobs-job-growth-stalls-unemployment-falls/) · [Kasım istihdamı](https://stockanalysis.com/news/us-jobs-report-november-2026/) · [Fox Business istihdam](https://foxbusiness.com/economy/us-jobs-report-november-2026) · [VIX](https://journalarta.com/en/2026/12/08/vix-surges-7-34-to-23-26-pressing-against-its-20-day-average/) · [Cboe](https://www.cboe.com/insights/posts/week-of-12-7-2026-hedging-demand-picks-up-ahead-of-fed-decision/) · [StockWireX](https://stockwirex.com/analysis/vix-volatility-risk-premium-negative-december-2026/) · [DXY ve Brent](https://journalarta.com/en/2026/12/08/brent-crude-slips-toward-90-fed-decision-december-8-2026/) · [FXEmpire](https://fxempire.com/forecasts/article/brent-oil-slips-as-supply-builds-eur-usd-and-metals-weaken-on-strong-dollar-1648814) · [Brent 7 Aralık](https://www.nationthailand.com/news/world/40074378) · [CPI beklentisi: Kiplinger](https://kiplinger.com/investing/economy/november-cpi-report-what-the-inflation-data-is-expected-to-show) · [Morningstar](https://morningstar.com/economy/falling-gas-prices-seen-driving-november-cpi-down-core-inflation-remains-elevated) · [Dow Jones](https://www.morningstar.com/news/dow-jones/202612046105/consumer-price-index-seen-down-01-over-month-data-week-ahead) · [TheStreet PCE](https://pro.thestreet.com/market-commentary/core-pce-inflation-climbs-to-highest-since-2023-as-real-spending-slips)

**AI finansmanı ve Nvidia:** [Tahvil ihracı rekoru](https://tech-insider.org/?p=54154) · [Hiper ölçekli ihraçları](https://fourweekmba.com/ai-five-hyperscaler-bond-deals-raise-66-9b-oracle-pays-8-65/) · [Oracle sermaye artırımı](https://news.bgov.com/capital-markets/oracle-kicks-off-20-billion-capital-raise-to-fund-ai-spending) · [CoreWeave primleri](https://fourweekmba.com/ai-coreweave-spreads-widened-37x-big-techs-as-ai-debt-splits/) · [CoreWeave kredisi](https://finance.technews.tw/2026/12/04/coreweave-speeds-4-3-billion-loan-sale-as-orders-top-8-billion/) · [Nebius](https://techjacksolutions.com/?p=103878) · [Neocloud borçlanması](https://fourweekmba.com/?p=300617) · [Dealroom/IFR](https://dealroom.co/news/168716-coreweave-nebius-and-nscale-effectively-shut-out-of-the-bond-market-as-a/) · [4 Aralık satışı](https://www.thestandard.com.hk/finance/article/350520/Wall-Street-records-sharp-drop-as-Nvidia-sparks-fresh-AI-worries) · [Huang istifası](https://www.wfsb.com/2026/11/17/another-wipeout-hits-wall-street-nvidia-other-jittery-ai-stocks-swing-lower/?outputType=amp) · [Nvidia 10-Q](https://247wallst.com/investing/2026/12/05/nvidia-delays-its-10-q-and-says-past-internal-control-sign-offs-should-no-longer-be-relied-upon/) · [Nvidia Kasım](https://coincentral.com/nvidia-nvda-stock-slides-8-as-board-probe-delays-quarterly-filing/) · [Nvidia Ekim'den beri](https://www.newsbytesapp.com/news/business/nvidia-sinks-9-after-sec-filing-delay-what-s-going-on/story) · [KOSPI](https://www.barchart.com/story/news/3105515/applied-materials-semtech-and-nova-stocks-trade-down-what-you-need-to-know) · [Yazılım-yarı iletken](https://longbridge.com/news/307794818)

**Şirketler:** [Palantir 3. çeyrek 8-K](https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm) · [Palantir (Earnings Whispers)](https://www.earningswhispers.com/article/PLTR/2611026214) · [Cloudflare 3. çeyrek 8-K](https://www.sec.gov/Archives/edgar/data/0001477333/000147733326000060/q326exhibit991.htm) · [Cloudflare transkript özeti](https://www.nasdaq.com/articles/cloudflare-net-q3-2026-earnings-call-transcript)

**Veri araçları ve kullanıcı girdisi:** Unusual Whales (fiyat geçmişi, ETF ve hisse performansı, getiri eğrisi), Alpha Vantage (Hazine 2 ve 10 yıllık serileri). C2, C3 ve C4 portföyleri ile senin portföyün komuttaki X paylaşımlarından.

Sonraki aşama: Aşama 2: Sektör
