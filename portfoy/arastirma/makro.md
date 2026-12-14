# Makro defteri (birikimli; 12_gunluk_arastirma.md)

## ÖZET KARTI (her oturum günceller; önce bu okunur)
- **Tahvil panosu (11.12 kapanış; `kod/tahvil_panosu.py` → `veri/tahvil_panosu.csv`):** 2y 4,74 (5g −12 bp) · 10y 4,88 (−19 bp; 4.12'de 5,07 ile eşik üstündeydi) · 2y/10y +14 bp · 2y/5y −1 bp (ters) · HY 3,76 (10.12; +21 bp) · CCC 1.381 bp (+23 bp) · MOVE erişilemedi (son 104, 15.10) · reel 10y 2,80 (−10 bp) · CRWV 2031 ~%17,9 (25.11, Aralık verisi yok). **Eşik aşımı yok.**
- **Görüş (14.12):** Fed 2 artış daha yapıp (Ocak + Mart, %4,50-4,75) bekleme yoluna en yakın; 3. artış kuyruk. Cuma uzun uç Fed'e itiraz etti: 10y 5,07'den 4,88'e, 2y/5y ters döndü, Brent ~83 $; tahvil piyasası "tepe faiz ve büyüme yavaşlaması" fiyatlıyor, kurumlar da ikiye ayrıldı (HSBC/Citi/Yardeni ≤1 artış; PGIM %5,00; BII 10y >%5 kalır). Kredide ceza borçlu halkada (CRWV, IREN, DELL'in bölgesel bulut müşterileri) yoğunlaşıyor, ekipman/çip tarafı toparlanıyor; ama HY 5 günde +21 bp ve CCC 1.381 ile genel stres de sürüyor. İlk test bu akşam ORCL (bilanço günü ima ~±%10,5), sonra 15.12 ÜFE.
- **Güven %:** Fed 1-2 artışla durur **67** (değişmedi) · Kredi stresi neocloud'la sınırlı **52** (değişmedi) · Senaryo önerisi baz 46 / boğa 19 / ayı 31 / kuyruk 4 (değişmedi)
- **Açık sorular:** (1) ORCL 14.12 sonuçları: RPO, 12 aylık pay, capex ve serbest nakit, bilanço dışı kiralama; 09 #12 (≥90 mr $ FY27 gelir tabanı) 15.12'de işlenecek. (2) 15.12 ÜFE (beklenti manşet −%0,2, çekirdek +%0,2) + Bowman Senato ifadesi; 16.12 perakende (0,0) ve PMI. (3) 23.12 Kasım çekirdek PCE ≥0,25 / ≤0,21. (4) HY OAS 11.12 ve 14.12 değerleri; MOVE için erişilebilir kaynak; CRWV tahvil fiyatı Aralık. (5) Trump-Xi (15.12 yemek) sonucu: ateşkes uzatma süresi; NDAA çip kısıtları (AI Overwatch / Chip Security / Match) oylaması. (6) Cook duruşması (14.12, Cook katılmıyor) sonrası görevden alma girişimi var mı? (7) 17.12 ECB (%2,75) / BoE, 18.12 BoJ (%1,5): yen 160-162, müdahale riski. (8) DrJStrategy'nin "SF Fed talep kaynaklı çekirdek PCE %1,27" iddiası birincilden teyit.
- **Son güncelleme:** 14.12.2026 · oturum 2

Başlangıç: 01_asama1_makro.md (11.12.2026) ve DURUM.md. Fed artırım döngüsünde (09.12 25 bp, %4,00-4,25); senaryolar baz %48 · boğa %19 · ayı %33 (12.12 itibarıyla 46/19/35).

## Okunan kaynaklar (tekrar okunmaz)
**Birincil veri**
- Hazine getiri eğrisi (UW get_yield_curve) · 10.12.2026 · 1a %4,29, 3a %4,36, 2y %4,78, 5y %4,78, 10y %4,93, 30y %5,30
- FRED BAMLH0A0HYM2 grafik sayfası · 10.12.2026 · https://fred.stlouisfed.org/graph/?g=NLM8 (CSV indirme izni zaman aşımına uğradı: https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A0HYM2 erişilemedi)
- BLS Kasım TÜFE bülteni · 10.12.2026 · https://www.bls.gov/news.release/archives/cpi_12102026.pdf
- EIA Brent fiziki günlük (Alpha Vantage BRENT) · 08.12.2026'ya kadar · AV
- UW fiyat serileri SPY / HYG / UUP / BNO (3 ay) · 11.12.2026 · UW get_ticker_close_prices
- UW ekonomik takvim 11-19.12 · UW get_market_events
- UW analist notları (11.12 20:00 UTC sonrası, tüm piyasa) · UW get_analyst_ratings
**Tahmin piyasası**
- Kalshi KXFEDDECISION-27JAN · 12.12.2026 · https://kalshi.com/markets/kxfeddecision/fed-meeting/kxfeddecision-27jan
- Unusual Whales: Kalshi Ocak "sabit" olasılığı düşüşü · 10.12.2026 · https://unusualwhales.com/news/fed-january-hold-odds-fall-kalshi-2026-12-10
**Kurum**
- BIS Quarterly Review Aralık 2026, "Rising financing costs bite markets" · 2026-12 · https://www.bis.org/publications/qr-202612/rising-financing-costs-bite-markets
- BIS QR özeti (investinglive) · 07.12.2026 · https://investinglive.com/stocks/bis-says-ai-selloff-is-orderly-as-weaker-firms-default-costs-jump-64bp/
- JPM Feroli: üç ardışık artış · 19.11.2026 · https://investinglive.com/central-banks/j-p-morgan-now-sees-three-straight-fed-hikes-dropping-its-december-and-done-call/
- JPM S&P 8.200 hedefi · 24.11.2026 · https://investinglive.com/stock-market-update/jpmorgan-s-8-200-s-p-500-target-for-2027-sits-below-peers-as-fed-risk-tempers-ai-upside/
- BofA S&P 7.800 · 25.11.2026 · https://investinglive.com/stock-market-update/bofa-sees-s-p-500-at-7-800-by-end-2027-a-target-that-only-takes-it-back-to-october/
- GSAM/GS Research: sığ döngü, 10y %4,6 · 09.12.2026 · https://investinglive.com/central-banks/goldman-sachs-sees-a-shallow-fed-hiking-cycle-and-10-year-treasuries-easing-to-4-6-by-end-2027
- GS: Fed dönüşü 2027'de hisseleri taşıyabilir · 07.12.2026 · https://stocktwits.com/news-articles/markets/equity/fed-pivot-could-lift-stocks-in-2027-even-without-ai-optimism-rebound-says-goldman-sachs/cN5WKd3R9MQ
- UBS: Ocak ve 1Y27 artış riski · 10.12.2026 · https://cryptobriefing.com/ubs-sees-higher-risk-of-fed-rate-hikes-in-january-first-half-of-2027/
- Barclays/MS/UBS en az 2 artış · 10.12.2026 · https://finimize.com/content/barclays-sees-the-fed-adding-a-march-rate-hike
- Banka Fed tahminleri özeti (MS, WFII, BofA, DB, JPM, Nomura, UBS, Barclays, GS, Citi) · 01.12.2026 · https://finimize.com/content/wall-street-sees-the-fed-back-in-hike-mode-in-2027
**Haber ajansı / basın**
- Taipei Times (Bloomberg): MS 3 artış, UBS/Barclays Ocak+Mart · 11.12.2026 · https://www.taipeitimes.com/News/biz/archives/2026/12/11/2003869247
- The Standard (Reuters): büyük merkez bankaları artırmaya devam · 10.12.2026 · https://www.thestandard.com.hk/finance/article/351048/Major-central-banks-keep-hiking-rates-but-next-year-could-see-some-cuts
- 247wallst: nokta grafiği dağılımı · 10.12.2026 · https://247wallst.com/investing/2026/12/10/8-fed-officials-now-see-3-more-rate-hikes-in-2027-the-new-dot-plot-shows/
- TheStreet Pro: "Core CPI fails Warsh's test" · 10.12.2026 · https://pro.thestreet.com/market-commentary/core-cpi-fails-warshs-test
- Reuters Morning Bid (SRN): "Final hurdles of wild 2026" · 01.12.2026 · https://srnnews.com/morning-bid-final-hurdles-of-wild-2026/
- SCMP: Trump ateşkesi uzatacak · 10.12.2026 · https://www.scmp.com/news/us/economy-trade-business/article/3377639/trump-says-us-will-extend-china-trade-truce-ahead-g20-meeting-xi-miami
- Schaeffer's/Finviz: haftalık takvim 14-18.12 · 10.12.2026 · https://finviz.com/news/432447/the-week-ahead-inflation-data-final-triple-witching-of-2026
- Stocktwits: Hazine/dolar haftalık · 04.12.2026 · https://stocktwits.com/news/markets/equity/the-weekly-spread-what-shaped-us-treasury-yields-and-the-dollar-this-week-3/cN5JmuXR9sn
- La Nación (AP): 10.12 endeks kapanışları · 10.12.2026 · https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-thursday-12102026-nid10122026/
- Nation Thailand: Brent 9.12 · 10.12.2026 · https://www.nationthailand.com/news/world/40074465
- Bloomberg Gov: Cook "aciliyet" · 20.11.2026 · https://news.bgov.com/banking-law/feds-cook-sees-growing-urgency-to-tackle-broadening-inflation
- FourWeekMBA (ZeroHedge/TRACE): CRWV tahvilleri 74 sent · 26.11.2026 · https://fourweekmba.com/ai-coreweave-notes-fall-to-74-cents-as-data-center-bonds-slide/
- Bloomberg Credit Weekly: CRWV yapay zekâ junk piyasası · 17.10.2026 · https://news.bgov.com/bankruptcy-law/coreweave-woes-risk-shutting-down-ai-junk-market-credit-weekly
- ValueAdd: ORCL 2Ç FY27 önizleme · 07.12.2026 · https://valueaddvc.com/blog/oracle-earnings-december-14-2026-q2-fy27-preview-rpo-openai
- WSJ özeti (investinglive): Broadcom OpenAI için 50+ mr $ finansman; Oracle/SpaceX çip borcu · ~10.2026 · https://investinglive.com/stocks/wsj-broadcom-seeks-over-50-billion-for-openai-chips-as-oracle-spacex-chase-ai-debt-deals/
**Haber kontrolü (12 §8)**
- TIKR: AVGO −%9 (WSJ OpenAI) · 04.12.2026 · https://www.tikr.com/blog/broadcom-sinks-9-as-report-says-openais-revenue-stalled-at-50-billion
- Stocktwits: AVGO 50 mr $ kira garantisi · 09.12.2026 · https://stocktwits.com/news-articles/markets/equity/absolutely-crushes-it-analysts-laud-broadcom-s-beat-and-raise-quarter-50-b-compute-lease-guarantees-draw-attention/cN5ZnoeR9DL
- TrendForce: AVGO FY27 YZ 125 mr $ · 10.12.2026 · https://www.trendforce.com/news/2026/12/10/news-broadcom-lifts-fy2027-ai-revenue-outlook-to-125b-eyes-5-xpus-for-four-customers-in-fy2028/
- FourWeekMBA: CIEN −%9,4 / AVGO +%4,4 · 10.12.2026 · https://fourweekmba.com/ai-ciena-falls-9-4-as-broadcom-rises-4-4-a-13-8-point-gap/
- Kalkine: COHR 10.12 +%3,84 · 11.12.2026 · https://kalkine.com.au/news/technology/what-explains-coherent-nysecohr-gaining-384-on-thursday-after-fridays-sharp-slide
- Rocket Lab: Lockheed için HASTE görevi · 10.12.2026 · https://investors.rocketlabcorp.com/news-releases/news-release-details/rocket-lab-launch-haste-mission-lockheed-martin-demonstration
- Rocket Lab: Iridium satın alması ilerleme · 13.08.2026 · https://investors.rocketlabcorp.com/news-releases/news-release-details/rocket-lab-corporation-announces-progress-iridium-acquisition
**X (Apify, 7 arama)**
- @upstox nokta grafiği + FedWatch %74,6 · 10.12 · https://x.com/upstox/status/2130881087908044888
- @DeItaone (MNI önizleme) · 08.12 · https://x.com/DeItaone/status/2130262714442289495
- @federalreserve (11.12 akışı: Cook finansal istikrar, Waller ödemeler) · https://x.com/federalreserve
- @borjaneira_ BIS QR notları · 07.12 · https://x.com/borjaneira_/status/2130067335444906149
- @tradingawayJBA kredi tablosu (HY +28 bp → 376, CCC 1.381) · 11.12 · https://x.com/tradingawayJBA
- @FedPrimeRate (JOLTS Ekim 7,739 mn; dayanıklı mal +%11,1; 3Ç GSYH +%4,3) · https://x.com/FedPrimeRate
- @Cryptic_Web3 Aralık takvimi (ECB/BoE 17.12, BoJ 18.12) · 01.12 · https://x.com/Cryptic_Web3/status/2127822042854506836
- @Merkle3sCapital "3 trilyon $ testi" (banka hedefleri, JPMAM capex konsensüsü) · 11.12 · https://x.com/Merkle3sCapital/status/2131271764135313462
- @WilliamYang120 (Crisis Group) Trump-Xi · 12.12 · https://x.com/WilliamYang120/status/2131840225148354905
- @FirstSquawk Trump-Xi Doral yemeği (Salı 15.12) · 12.12 · https://x.com/FirstSquawk/status/2131771371864920561
- @JPLindsley Xi-Trump, Kongre çip kısıtı · 11.12 · https://x.com/JPLindsley/status/2131426284702212305
- @retail_mourinho (karşıt: ayı piyasası H2 2027'ye kadar) · 25.11 · https://x.com/retail_mourinho/status/2125548297267904757
- @TheNavroopSingh "Silicon Subprime" (karşıt kredi) · 25.11 · https://x.com/TheNavroopSingh/status/2125529742401217008
**14.12 oturum 2 eklemeleri**
- Birincil/veri: UW getiri eğrisi 11.12 (2y 4,74 · 5y 4,73 · 10y 4,88 · 30y 5,26) · FRED BAMLH0A3HYC seri sayfası (10.12: 13,81) · FRED DFII10 seri sayfası (10.12: 2,80) · marketxls HY OAS geçmişi (27.11-10.12) · UW ORCL IV vade yapısı 11.12 · UW ORCL/HYG/BNO kapanış 3A · Coherent 8-K Item 5.02 (07.12, sec.gov) · AdvisorPerspectives Hazine özeti 11.12 · briefs.co Hazine 04.12 · NY Fed RMP duyurusu (SRN/AP 11.12) https://srnnews.com/ny-fed-to-restart-reserve-management-purchases/
- Kurum: BlackRock BII 2027 Outlook (~01.12) https://www.blackrock.com/corporate/insights/blackrock-investment-institute/outlook · Citi (Stocktwits 02.12) https://stocktwits.com/news-articles/markets/equity/citi-expects-back-to-back-fed-rate-hikes-warns-higher-borrowing-costs-could-slow-ai-spending/cN5T8hLR9pu · Deutsche Bank (FXStreet 30.11) https://www.fxstreet.com/news/federal-reserve-three-further-hikes-expected-deutsche-bank-202611301351 · HSBC (10.12) https://www.hsbc.co.uk/wealth/insights/market-outlook/special-coverage/fed-signals-a-higher-rate-path-for-2027/ · PGIM Year Ahead 2027 (Kasım) https://www.pgim.com/us/en/individual/exp/2027-year-ahead · Invesco (Levitt, 04.12) https://www.advisorperspectives.com/commentaries/2026/12/04/2027-investment-outlook-concentration · MUFG Avrupa makro 11.12 https://www.mufgresearch.com/macro/european-macro-11-december-2026/ · Deloitte TMT 2027 bellek (03.12) https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2027/ai-memory-chip-crunch.html · Reuters BoJ anketi (investinglive 09.12) · Fidelity (Chisholm) kazanç düşüşleri · Investing.com (Gilmartin) EPS ve tepe/dip zamanlaması
- Basın: cryptobriefing ORCL %15 (09.12) · tradestie ORCL önizleme · TIKR CRWV %17 (07.11) · investinglive CRWV %18-19 (26.11) · BGov Cook duruşması (10.12) · BGov Nscale halka arz ertelendi (03.12) · BGov Kongre çip kısıtları NDAA'da (09.12) · FXStreet ECB/BoE/BoJ haftası (11.12) · Al Jazeera ateşkes (10.12) · anews Çin DB açıklaması (11.12) · Finviz AI donanım haftası (11.12) · Nasdaq AVGO (11.12) · aktiencheck COHR (11.12) · TIKR DELL −%9 (11.12) · SCMP Nvidia Vera Rubin kiralama (11.12) · UW haber DELL (11.12)
- X (twitterapi, 8 arama + 4 tam metin + 2 yanıt): @DrJStrategy (karşıt Fed) 2131502917815284177 · @HabeshaTechBro (RMP + 2y/5y) 2131887102883209281 · @GlobalMktObserv (CCC 1.139) 2131449567216300340 · @DeItaone (Yardeni kapitülasyon) 2131362145203847465 · @Moelis_Capital (yığın ayrışması) · @pequityresearch (JPM AVGO-xAI, ikinci görülüş) · @Kalshi_Finance (MS RKLB Neutron) · @wallstreetbets (DELL −16 mr $) · @Polymarket (ORCL beat %66) · @KobeissiLetter/@DustyBC (haftalık takvim) · @GuntherEagleman/@bennyjohnson (Xi Miami'de)
- Açıldı ama eski/ilgisiz, sayılmadı: thenextweb (Haziran 2026), BGov MOVE (Eylül), convextrade MOVE (Ocak-Nisan), Yahoo ^MOVE (15.10 önbellek), investing MOVE (30.09), ING FX Daily (Aralık 2025), stockmarketwatch (30.11). Erişilemedi: FRED BAMLH0A0HYM2 seri sayfası ve tüm FRED/Hazine CSV (proxy 403), Treasury TextView (izin zaman aşımı), fourweekmba CRWV.
- Açıldı ama yanlış yıl/ilgisiz olduğu için sayılmadı: bondbuyer Goolsbee/Schmid (2025), inkl "Nasdaq leads" (2025), Yahoo/AP oil (2025), StreetInsider "Oil posts weekly loss" (2025), Börse Express RKLB (01.2026), @AhmedShaaban3m (04.2026)

## Günlük girişler

### 13.12.2026 · oturum 1 · Makro: Fed yolu, kredi ayrışması, küresel sıkılaşma, petrol; haber kontrolü (10 portföy hissesi)
**Sayılar:** Okunan kaynak 52 (birincil 7, tahmin piyasası 2, kurum 11, basın/ajans 18, haber kontrolü 7, X sayfası 13; açılıp sayılmayan 6) · X araması 7 (Fed/faiz, kredi, enflasyon/istihdam, capex, jeopolitik, karşıt Fed, karşıt kredi) · Kurum 7 (JPM, MS, UBS, Barclays, GS, BofA, BIS) · Tür 5 (birincil, kurum, ajans, X, tahmin piyasası). Tweet tarafı önbelleği (Citi, BofA Ara/Oca/Mar, SPX kırmızı aylar, VIX, Kasım açığı, Çin fazlası, Vance, Jefferies SPCX) yeniden çekilmedi.

**Birincil veri (kendi kontrolüm):**
| Gösterge | Değer | Tarih | Not |
|---|---|---|---|
| HY OAS (BAMLH0A0HYM2) | %3,76 (9.12 3,65; 4.12 3,55; 28.09 3,02) | 10.12 | 11.12 değeri alınamadı; HYG 11.12'de +%0,2 → küçük daralma olası. Tetik %4'e 24 bp |
| CCC spread | 1.381 bp (+31 bp hafta) | 11.12 haftası | @tradingawayJBA (ICE) |
| 2y / 5y / 10y / 30y | 4,78 / 4,78 / 4,93 / 5,30 | 10.12 | 11.12: 2y 4,76 > 5y 4,75 (Kobeissi, önbellek). 10y haftada −15 bp. 3a bono %4,36 > politika üst bandı 4,25 → Ocak fiyatlı |
| Dolar (UUP) | 30,17 (52 hafta zirvesi 30,27, 10.12) | 11.12 | 3 ayda +%7,5; DXY ~105 (4.12) |
| Brent vadeli (BNO ile) | ~84-85 $ (9.12'de 89,70) | 11.12 | Hafta −%7,6, Cuma −%5,6 |
| Brent fiziki (EIA) | 101,36 $ | 8.12 | Vadeliye ~10 $ prim. 4.12 96,89 · 1.12 98,28 |
| FedWatch Ocak +25 | %74,6 (10.12) → TÜFE sonrası %80 | 10.12 | Kalshi 12.12: +25 %76 · sabit %25 · >25 %2-3 (hacim 2,5 mn $) |
| Kasım TÜFE | manşet −%0,1 a/a, %3,7 y/y; çekirdek %0,2 (0,245), %2,9 y/y; barınma +%0,4; enerji −%4,6 | 10.12 | süper çekirdek %0,44; çekirdek 3 ay yıllıklandırılmış %3,56 |
| SPY | 705,37 (+%0,28 Cuma) | 11.12 | 10.12'de S&P −%2,9 (7.046) |

**Yeni öğrendiklerim:**
1. **Nokta grafiğinin dağılımı ikiye bölünmüş:** 9 üye 2 artış daha (%4,625), 8 üye 3 artış daha (%4,875), 1 üye indirim. Oy 12-0 çıktı ve Başkan Warsh nokta vermedi. SEP: 2026 PCE %3,7 / çekirdek %3,3, 2027 çekirdek %2,7, uzun dönem faiz %3,4 (önce 3,2). DURUM'daki "medyan 2" doğru ama kuyruk kalın: 3. artış uzak bir ihtimal değil.
2. **Kurumlar FOMC sonrası şahinleşti ama yine "2 artış sonra uzun bekleme"de kümelendi:** UBS ve Barclays artık Ocak + Mart diyor (önce Ocak son artıştı); indirim 2028. MS her toplantıda bir artışa (3 artış) geçti. JPM/BofA/DB Mart'ta %4,50-4,75 diyor. GS Ocak yerine Mart bekliyor (Kasım çekirdek PCE izlemesi %0,18; BofA %0,21; MS'nin Ocak eşiği 0,25).
3. **BIS kredi ayrışmasını ölçtü:** 5 yıllık CDS 1.06-21.10 arasında hiper ölçeklilerde +36 bp, çipçilerde +64 bp, YZ dışı teknolojide +8 bp arttı. Ceza yalnız negatif serbest nakitli ve dış finansmana dayanan hiper ölçeklilere gitti (CRWV >600 bp, ardından ORCL). **Veri merkezi ekipman üreticilerinde spread neredeyse hiç kıpırdamadı** (VRT/NVT tezi için olumlu). Öte yandan ABD ve euro HY'de temerrüt ve not indirimi yıllık +%40; kaldıraçlı kredi, özel kredi ve CLO üretimi geriledi. Reel getiriler Temmuz 2007 zirvesinin üstünde.
4. **Küresel eşzamanlı sıkılaşma:** BoC (%2,75) ve RBNZ (%3,0) 9-10.12'de artırdı. ECB 17.12'de %2,75'e artış tam fiyatlı (Mart'ta bir artış daha %65), BoE 17.12'de ikinci artışa, BoJ 18.12'de %1,5'e gidiyor. Warsh "ABD yalnız değil" dedi. Bu, dolar gücünü (UUP 52 hafta zirvesi) ve küresel finansman maliyetini birlikte yukarı itiyor.
5. **Petrolde iki fiyat var:** Vadeli Brent ~85 $ ile 90 $ altında; EIA fiziki Brent ise 8.12'de 101 $. BIS'e göre benzin ve dizel TÜFE'yi ham petrolden sert vurdu. 04 §5'teki "Brent >100 $" tetiği fiziki seriyle bakılırsa 8.12'de aşıldı, vadeliyle aşılmadı. Tanımı netleştirilmeli.
6. **Takvim (birincil):** 14.12 ORCL, 15.12 ÜFE (Ekim y/y %6,5, çekirdek a/a %0,3) + Empire, 16.12 perakende/sanayi/PMI, 17.12 ECB, BoE, ithalat fiyatları, Philly Fed, 18.12 BoJ, Michigan, üçlü vade sonu. G20 Doral'da 14-15.12, Trump-Xi yemeği 15.12 Salı. 14.12'de Beyaz Saray'ın Lisa Cook soruşturma toplantısı var (Fed bağımsızlığı).
7. **Capex:** JPMAM konsensüsü (X aktarımı, birincilden teyit edilmedi) hiper ölçekli capex büyümesini 2026'da ~%93, 2027'de ~%44 gösteriyor: yavaşlıyor ama hâlâ yüksek. BIS'e göre hiper ölçeklilerin uzun vadeli tahvil ihracı 2026'da 160 mr $'ı aştı (2023'ün 8 katı).

**Fikirler tablosu (kim → varsayım → teyit → kararımız):**
| Kim (tarih) | Ne diyor | Dayandığı varsayım | Bizim teyidimiz (rakamla) | Kararımız | İsabet ağırlığı (§9) |
|---|---|---|---|---|---|
| Morgan Stanley (11.12) | Sonraki 3 toplantıda 25'er bp (≈%4,75-5,00) | Güçlü büyüme, gerisinde kalmamak için ardışık artış; 3. artış arz şokunun sönmesine bağlı | 3Ç GSYH +%4,3, 8/18 nokta %4,875. Ama Kasım çekirdek PCE izlemesi 0,18-0,21 (MS'nin kendi eşiği 0,25'in altında), vadeli Brent haftada −%7,6 | **Katılmıyorum** (3. artış %30-35 kuyruk) | 1,0 (sonuçlanmış iddia <5) |
| UBS + Barclays (11.12) | Ocak + Mart, sonra uzun bekleme; indirim 2028 | Enflasyon 5 yıldır hedef üstü; sıkı koşullar işin bir kısmını yapıyor | Kalshi Ocak %76, 9/18 nokta %4,625; 2y≈5y (eğri düz) bekleme beklentisiyle uyumlu | **Katılıyorum** (en olası yol) | 1,0 |
| JPM Feroli (19.11) + JPM strateji (24.11) | Mart'ta %4,50-4,75; S&P 2027 sonu 8.200; en büyük risk Fed | Enflasyon talep kaynaklı, işgücü kaynak değil; YZ döngüsü sağlam | Kasım istihdam −6 bin, işsizlik %4,0 (işgücü gevşek ama talep güçlü); TÜFE kalem yayılımı %54,8 → talep kaynaklı enflasyon savıyla uyumlu | **Katılıyorum** (Fed yolu); S&P hedefi belirsiz | 1,0 |
| Goldman Sachs (9-10.12) | Ocak değil Mart; sığ döngü; 10y 2027 sonu %4,6 | Tarife ve enerji etkisi 2027'de söner | Çekirdek PCE izlemesi %0,18; vadeli Brent ~85 $. Ama fiziki Brent ~100 $, süper çekirdek %0,44 | **Belirsiz**: yol makul, Ocak'ı atlamak piyasayla (%76-80) çelişiyor | 1,0 |
| BofA (25.11; 10.12 izleme) | S&P 7.800 (ayı 6.600); Kasım çekirdek PCE %0,21; ardışık 3 artış (Ara/Oca/Mar) | Hisse arzı artıyor, geri alımlar zayıflıyor, YZ getirisi kanıtlanmadı | BIS: YZ şirketleri 1Y26'da ~300 mr $ tahvil sattı; 2026-30'da 1,2-2,1 tn $ bekleniyor → arz baskısı savı veriyle uyumlu | **Katılıyorum** (arz riski); hedef yorumu belirsiz | 1,0 |
| BIS QR (Aralık) | YZ satışı düzenli, seçici yeniden fiyatlama; HY temerrüt +%40 | Kredi piyasası nakit akışına göre ayrıştırıyor | HY OAS 3,02 → 3,76 (+74 bp, 28.09-10.12); CCC 1.381; CRWV 2031 tahvili ~74 sent (~%18) | **Katılıyorum**: ayrışma gerçek ama genel HY de bozuluyor | birincile yakın, tam ağırlık |
| MNI (8.12, X) | Aylık enflasyon ~0,3 kalırsa Ocak'ta ardışık artış | Ekim çekirdek PCE %3,26 y/y | Kasım çekirdek TÜFE 0,245 (0,3 değil) → koşul tam karşılanmadı | **Belirsiz** | 1,0 |
| William Yang (Crisis Group, 12.12, X) | G20'den somut sonuç çıkmaz; ateşkes uzatması kısa | Kongre'nin çip kısıtı tasarısı Pekin'i sıkıştırıyor | Trump uzatmayı açıkladı ama yeni Çin tavizi yok (SCMP, 10.12) | **Katılıyorum** (düşük etki, AVGO/çip için kuyruk) | 1,0 |
| Karşıt: @TheNavroopSingh (25.11, X) | YZ kredi balonu küresel resesyona yol açar | ORCL, CRWV, SoftBank borçla çöker | BIS: equipment ve kamu hizmetleri etkilenmedi; IG ihracı güçlü; HYG Cuma toparladı | **Katılmıyorum** (şimdilik; ORCL 14.12 test) | 0,4-0,7 (doğrulanmamış hesap; nötr 1,0 kural gereği) |
| Karşıt: @retail_mourinho (25.11, X) | Ayı piyasası H2 2027'de Fed durana kadar sürer | Fed artırdıkça çarpan sıkışır | S&P 10.12 7.046, Ekim zirvesi ~7.840'tan −%10; BIS reel getiri 2007 üstü | **Belirsiz**: ayı senaryomuzla örtüşüyor, zamanlama kanıtsız | 1,0 |

**Kıyas tablosu (zorunlu): bugünkü makro ↔ 01/04'teki önceki görüş ve ↔ diğer bölgeler**
| Ölçüt | 12.12 (DURUM/04) | 13.12 (bugün) | ECB / BoE / BoJ |
|---|---|---|---|
| Politika yolu | 2027 medyan 2 artış, Ocak ~%74-76 | Aynı medyan, ama 8/18 nokta 3 artış; Ocak %76 (TÜFE sonrası %80'e değdi) | ECB 17.12 → %2,75; BoE 17.12 ikinci artış; BoJ 18.12 → %1,5 |
| Enflasyon | Kasım çekirdek TÜFE %0,2 | 0,245; süper çekirdek 0,44; yayılım %54,8 ↑ | Euro bölgesi Kasım enflasyonu yumuşak (Reuters 1.12) |
| Kredi | HY 3,76, tetik 4 | HY 3,76 (+28 bp hafta), CCC 1.381; BIS: HY temerrüt +%40; ekipman spread'i sabit | BIS: Euro HY küçük toparlanma, IG zayıf |
| Petrol | Brent <90 | Vadeli ~85 (hafta −%7,6); fiziki 101 (8.12) | — |
| Dolar | — | UUP 52 hafta zirvesinde; DXY ~105 | Yen ve İsviçre frangı karşısında güçlü |

**Çelişkiler (13 §protokol, kısa):**
1. *Fed 2 artış mı, 3 artış mı?* Ölçülebilir soru: Fed fon üst bandı 30.04.2027'de 4,75 mi, 5,00 mı? A (2 artış): UBS, Barclays, JPM, 9 nokta. B (3 artış): MS, 8 nokta. Ayrışma sebebi varsayım: enerji ve tarife şokunun sönme hızı ve enflasyonun talep kaynaklı olup olmadığı. A doğruysa çekirdek PCE aylık ≤0,21 ve kalem yayılımında düşüş görmeliyiz; B doğruysa ≥0,25 ve yayılım >%55. Görülen: PCE izlemesi 0,18-0,21 (A), yayılım %54,8 ↑ (B). Ön hüküm A %65. Belirleyici: 23.12 PCE, 13.01 TÜFE, 27.01 FOMC metni. Zincir: enerji ↓ → manşet ↓ → beklentiler → Fed Mart'ta durur → 10y %4,6'ya (GS) → çarpan genişler.
2. *Kredi stresi sınırlı mı, yayılıyor mu?* Ölçülebilir soru: HY OAS 31.01.2027'den önce %4'ü aşar mı, CCC 1.500 bp'yi geçer mi? A (sınırlı): BIS'in ayrışma bulgusu, PIMCO (önbellek). B (yayılıyor): BIS'in HY temerrüt verisi, Navroop. Ayrışma sebebi aynı verinin farklı yorumu ve zaman ufku. A doğruysa ekipman ve IG spread'leri sabit kalır, sorun yalnız CRWV/ORCL'de olurdu; B doğruysa YZ dışı kaldıraçlı kredi de bozulurdu. Görülen ikisi birden: ekipman spread'i sabit (A), ama YZ dışı temerrütler ve CCC de bozuluyor (Revlon ve ConnectWise yüksek faizle yeniden finansman; B). Ön hüküm A %52. Belirleyici: ORCL 14.12 finansmanı ve haftalık HY/CCC. Zincir: Fed artışı → değişken faizli kaldıraçlı kredi baskısı → CCC temerrüt → HY fonlarından çıkış → borçla capex yapanların finansmanı (ORCL, neocloud) → GPU ve sunucu siparişleri (DELL, COHR).

**Önceki görüşle fark:** Fed tezi 70 → **67** (zayıf −3). 8/18 noktanın 3 artışta olması ve MS'nin oraya geçmesi yeni bilgi; PCE izlemesi ve petrol düşüşü kısmen dengeliyor. Kredi tezi 55 → **52** (zayıf −3). BIS'in HY temerrüt +%40 ve CCC +31 bp verisi stresin neocloud dışına da yayıldığını gösteriyor. Ekipman spread'inin sabit kalması bunu kısmen dengeliyor; eşik (HY %4, CRWV %20) aşılmadı. İkisi de 50-80 "tut" bandında.

**Senaryo önerisi (toplam 100):** baz **46** · boğa **19** · ayı **31** · kuyruk **4** (önce 46/19/35, kuyruk ayrı değildi).
- Toplam aşağı yön (ayı + kuyruk) 35'te kaldı. Olumsuz yeni kanıtlar (3 artış kuyruğu, HY temerrütleri, küresel eşzamanlı sıkılaşma, reel getiri 2007 üstü) olumlu kanıtlarla (vadeli Brent −%7,6, PCE izlemesi 0,18-0,21, ateşkes uzatması, Cuma toparlanması) yaklaşık dengelendi; net değişiklik önermiyorum.
- **Kuyruk %4** ayrıştırıldı: Fed resesyona doğru 3+ artış yapar ve HY >%5'e çıkar ya da Hürmüz yeniden kapanır (fiziki Brent >120 $), hisse ve tahvil birlikte düşer (GSAM'ın 120 $ senaryosu). Ayı (%31) ise mevcut tanımında kalır: borçlu halkada bozulma ve capex kesintisi.
- Değişiklik eşiği: ORCL 14.12'de finansman sorunu ve 15.12 ÜFE'de mallarda yeniden hızlanma olursa ayı +3; 23.12 çekirdek PCE ≤0,21 ve HY %3,6 altına inerse boğa +3.

**MAKRO GÖRÜŞ CÜMLESİ (13.12):** Fed küresel eşzamanlı bir sıkılaşmanın içinde. En olası yol Ocak ve Mart'ta birer artışla %4,50-4,75'te uzun süre beklemek; 3. artış 18 noktanın 8'inin işaret ettiği gerçek bir kuyruk riski. Enflasyonun hızı yavaşlıyor (Kasım çekirdek PCE izlemesi %0,18-0,21, vadeli Brent haftada −%7,6) ama yayılımı bozuluyor ve fiziki petrol hâlâ ~100 $. Kredi piyasası YZ'yi nakit akışına göre ayırıyor: ceza borçla harcayan negatif nakitli halkada (CRWV, ORCL), ekipman üreticileri etkilenmiyor. Ancak HY temerrütlerinin yıllık %40 artması stresin yalnız neocloud'la sınırlı kalmadığını gösteriyor. Değişen tek şey 3. artış ve genel kredi riskinin biraz büyümesi (Fed 70→67, kredi 55→52). Senaryo toplamı değişmiyor; ilk test 14.12 ORCL ve 15.12 ÜFE.

**Haber kontrolü (12 §8; 12.12 akşamından 13.12 sabahına; UW analist notları: 11.12 21:16 UTC'den sonra hiçbir portföy hissesine not yok)**
| Hisse | Haber (12.12 akşamı sonrası) | Birincil kaynak / teyit | Tez varsayımına etkisi | Hüküm | Olasılık |
|---|---|---|---|---|---|
| AMZN | Yeni şirket haberi yok. Makro bağ: OpenAI'a 50 mr $ yatırım (Şub. 2026) OpenAI gelir duraklamasına açıklık yaratıyor; DURUM'da işli | — | Dokunmuyor | Sağlam | 70 → 70 |
| AVGO | İddia: JPM notu, xAI/SPCX NVLink-Fusion eğitim ASIC projesini Broadcom'un aldığını yazmış (X @pequityresearch, ~13.12). 50 mr $ hesaplama kira garantisi (9.12) bilançoyla aynı kökten, yeni değil | Birincil yok; tek kaynak, 2 bağımsız teyit yok → "iddia" | Doğrulanırsa müşteri çeşitliliği varsayımına olumlu. Kira garantisi koşullu yükümlülük ve kredi tezine bağ, 03.03'te sorulacak | Sağlam (iddia teyit edilirse güçlendi) | 75 → 75 |
| COHR | Yeni haber yok (10.12 +%3,84 gürültü) | Kalkine 11.12: 6-10.12 arası şirket duyurusu yok | — | Sağlam | 58 → 58 |
| CIEN | Yeni haber yok (10.12 bilanço günü −%9,4 DURUM'da işli; 2 müşteri gelirin %42'si) | FourWeekMBA 10.12 | — | Sağlam | 75 → 75 |
| VRT | Yeni haber yok. Makro: BIS'e göre veri merkezi ekipman üreticilerinin kredi spread'i neredeyse sabit | BIS QR | Finansman riski varsayımına hafif olumlu (makro kanıt, hisse olasılığına ayrıca işlenmedi) | Sağlam | 62 → 62 |
| DELL | Yeni haber yok | UW not yok | — | Sağlam | 54 → 54 |
| RKLB | Lockheed için HASTE füze savunma görevi, Şubat 2027, Wallops (10.12, pencere öncesi). X: Iridium genişbant dosyası (uydu başına 48 → 1.000+ demet), tarih ve kaynak doğrulanmadı | Rocket Lab IR 10.12 (birincil); Iridium dosyası doğrulanmadı | Neutron takvimine dokunmuyor | Sağlam | 50 → 50 |
| SITM | Yeni haber yok | — | — | Sağlam | 60 → 60 |
| ALAB | Yeni haber yok | — | — | Sağlam | 64 → 64 |
| NVT | Yeni haber yok (BIS ekipman bulgusu VRT ile aynı) | — | — | Sağlam | 65 → 65 |

**Açık sorular → yarın ilk iş:**
1. ORCL 14.12 (16:00 CT'den sonra): RPO (Ağustos 664 mr $), 12 aylık pay, bilanço dışı çip kiralama yapısı, serbest nakit (Ağustos −5,4 mr $), müşteri yoğunlaşması → kredi tezi.
2. FRED HY OAS 11.12 ve 14.12 değerleri; CCC; CRWV 2031 tahvil fiyatı (son ~74 sent, 25.11).
3. 15.12 ÜFE: mal fiyatları ve çekirdek; FedWatch ve Kalshi Ocak olasılığı değişimi.
4. Brent tetiği tanımı: vadeli (ICE ön ay) mi, fiziki (EIA dated) mi? 04 §5'e not önerisi.
5. Lisa Cook soruşturması (14.12) ve Trump-Xi (15.12): sonuç; Kongre'nin çip kısıtı tasarısının takvimi.
6. AVGO-xAI ASIC iddiası için birincil ya da 2 bağımsız teyit.
7. JPMAM 2027 capex konsensüsü (~%44 büyüme) birincil kaynaktan teyit.


### 13.12 ek · X taraması twitterapi.io ile (anahtar ~09:15 geldi; 6 arama, son 72 saat, ~1.785 kredi)
Sabah X Apify/Google üzerinden okunmuştu; bu tur doğrudan X araması (en çok etkileşim). Yeni ya da teyit edilenler:
- **Waller (11.12, @DeItaone, @amitisinvesting):** "birkaç artış daha, gerekirse daha fazlası; çekirdek TÜFE ~%3'te ilerleme yok". Şahin; B (3+ artış) tarafı. **Kararı değiştirmedi:** noktalardaki 8/18 şahin grupla aynı kök (Waller muhtemelen o grupta), çifte sayılmadı. Fed kartı A %65 aynen.
- **Kasım TÜFE (10.12):** manşet yıllık %3,7, çekirdek %2,9 (beklentiyle aynı; Mayıs'tan beri en yüksek). Zaten DURUM'da (çekirdek aylık %0,2); yeni değil.
- **DXY 21 ayın zirvesi, Ocak artışı fiyatlaması ~%80 (@BullTheoryio 10.12).** Kalshi %76 ile uyumlu.
- **Trump-Xi:** Xi 13-16.12 Miami G20'de; Trump 10.01'de biten ticaret ateşkesini uzatmak istediğini söyledi, Pekin teyit etmedi (@TruthTrumpPost; birincil teyit yok → iddia). Kuyruk senaryosunda tarife şoku riskini hafif azaltır; olasılığa işlenmedi.
- **Karşıt görüşler:** (1) Deloitte: belleğin hiper ölçekli capex içindeki payı 2027'de ~%30'dan %36'ya → aynı bütçede GPU/ASIC/veri merkezine daha az pay (@AkaBull_; Deloitte birincil teyit yok). Bu yeni bir mekanizma: capex toplamı artsa bile bellek fiyatı payı yiyebilir → sektör ve hisse defterlerine çapraz not. (2) NewEdge (C. Dawson): "kimse 2027 kâr tahminlerini kesmiyor, dip ancak kesintiyle gelir" — bizim "revizyonlar yukarı = destek" okumamızın tersi; 13 §2 türü: aynı veri, farklı yorum (revizyonlar gecikmeli gösterge mi?). Açık soru. (3) RH CEO: "resesyonda olmamamızın tek nedeni AI harcaması"; marj borcu 2022/2000 hızında düşüyor (@GlobalMktObserv); Chanos özel sermaye firmalarına açığa satış (@BloombergTV); Fitch subprime oto gecikmesi (@rdd147, birincil teyit yok). Kredi stresinin AI dışına yayıldığı (kart B) yönünde ama sabah BIS temerrüt verisiyle aynı yön; ek puan verilmedi (zayıf, kısmen aynı tema).
- Sonuç: makro görüş ve olasılıklar değişmedi (Fed 67, kredi 52). X arama sayısı bugün toplam 7 (Apify) + 6 (twitterapi) = 13.

### 14.12.2026 · oturum 2 · Pazartesi (72 saat: 11.12 akşamından beri) · Tahvil panosu, kurum ayrışması, ORCL öncesi, haber kontrolü
**Sayılar:** Okunan kaynak 38 (birincil/veri 10, kurum 11, basın/ajans 17) + X 14 okuma (8 arama, 4 tam metin, 2 yanıt dizisi); açılıp sayılmayan 7, erişilemeyen 4 · X araması 8 (Fed/faiz, enflasyon/istihdam, kredi, capex/ORCL, jeopolitik, karşıt; + 2 haber kontrolü) · Yeni kurum 7 (BII, Citi, DB, HSBC, PGIM, Invesco, MUFG) + araştırma 3 (Deloitte, Fidelity, Yardeni) · Tür 5 (birincil, kurum, basın, X, tahmin piyasası: Polymarket ORCL %66 aşma). Dünkü X'te görülenler (Waller, DXY 21 ay, Deloitte %36 aktarımı, NewEdge, RH, Chanos) yeniden aranmadı.

**Tahvil panosu (Ö-9, ilk tam uygulama; `kod/tahvil_panosu.py`, girdi `veri/tahvil_girdi.csv`, çıktı `veri/tahvil_panosu.csv`).** FRED ve Hazine CSV'leri proxy'de 403; değerler UW + FRED seri sayfası önbelleği + basından elle girildi, betik 5 günlük farkı ve eşikleri hesapladı.
| Gösterge | Son | 5 gün | Eşik | Not |
|---|---|---|---|---|
| 2y | 4,74 (11.12) | −12 bp | — | 4.12 gün içi değeriyle (4,86) |
| 10y | 4,88 (11.12) | −19 bp | 5,0 → hayır | 4.12'de 5,07 (eşik üstü); haftada geri döndü |
| 2y/10y | +14 bp | −6 bp | — | düzleşme |
| 2y/5y | −1 bp | — | — | ~2 yıl sonra ilk ters dönüş (11.12) |
| HY OAS | 3,76 (10.12) | +21 bp | 4,0 → hayır | 11.12 yok; HYG +%0,22 → ~3,70-3,75 tahmini |
| CCC OAS | 1.381 bp (10.12) | +23 bp | 1.500 → hayır | @GlobalMktObserv'ün 1.139'u farklı endeks; FRED hakem |
| MOVE | erişilemedi | — | 130 | son görülen 104 (15.10), kullanılmadı |
| Reel 10y | 2,80 (10.12) | −10 bp | — | nominal düşüşün yarısı reel → başabaş da düştü |
| CRWV 2031 | ~%17,9 (25.11) | — | %20 → hayır | Aralık fiyatı bulunamadı; 11.12 hisse −%7 |

**Yeni öğrendiklerim:**
1. **Uzun uç Fed'e itiraz ediyor ama eşik dışında:** 10y 4.12'deki 5,07'den 11.12'de 4,88'e indi (−19 bp), 2y yalnız −12 bp; 2y/5y −1 bp ile ters döndü. Brent (BNO) haftada −%7,6, 11.12'de tek günde −%5,6 (~83 $). Reel 10y −10 bp: düşüşün yarısı büyüme/reel faiz beklentisinden. Bu, Mart sonrası bekleme yolunu (A) destekliyor; ama "büyüme korkusu" mu "dezenflasyon" mu ayrımı henüz yok (2y/10y hâlâ +14 bp, derin ters dönüş yok).
2. **NY Fed 4 ay aradan sonra rezerv yönetimi alımına döndü** (14.12-14.01 ~10 mr $ bono + 12,4 mr $ yeniden yatırım; 11.12 duyurusu). Politika duruşu değil, tesisat: yıl sonu repo baskısını gideriyor. Çıkarım (X @HabeshaTechBro, katılıyorum): Ocak artışının önündeki fonlama kazası riskini azaltıyor, yani Ocak artışını kolaylaştırır; 3. artış kuyruğunu desteklemez.
3. **Kurumlar ikiye bölündü (yeni 7 kurum):** HSBC (10.12) yalnız Mart'ta 1 artış (%4,25-4,50) ve "piyasanın fiyatladığından güvercin"; Citi (02.12) Ocak artışı, sonra Haziran/Eylül/Kasım 2027 indirimi; DB (30.11) Aralık + 2027 başında 2 artış (%4,50-4,75); Yardeni (11.12) 1 artış, 10.12 satışı kapitülasyon olabilir; PGIM (Kasım) 12 ayda ~100 bp ile %5,00, riskler yukarı; BII (Aralık) 10y'nin %5'in üstünde kalacağını, kısa-orta vadeli tahvili tercih ettiğini ve ABD hisselerinde "YZ benimseyenler" ağırlığını yazıyor; Invesco orta ölçekli ve YZ dışı geride kalanları tercih ediyor, düşük notlu şirketlerin ucuz sermayeye erişimini kaybettiğini söylüyor. 30.04.2027'de üst bant ≤4,75 diyenler: HSBC, Citi, DB, Yardeni (+ dünkü UBS/Barclays/JPM/GS); ≥5,00: PGIM, MS. Medyan kurum A'da; yeni bilgi dağılımı genişletti ama merkezi kaydırmadı.
4. **Yapay zekâ yığınında ayrışma fiyatta görüldü (11.12):** SOX +%4,2, AVGO +%8,7 (FY27 YZ 125 mr $), COHR +%7,0; buna karşılık DELL −%8,85, CRWV −%7, IREN −%12, NBIS −%6,6. Neden: Huang'ın Kongre ifadesi, Nvidia Vera Rubin sistemlerini "bölgesel bulut"lara satmayıp ömür boyu kendi mülkiyetinde kiralayacak (yürürlük derhal, ABD büyükleri muaf, amaç Çin'e sızıntı). Kredi tezimiz (A: ceza borçlu ara halkada) fiyatta destek buldu; tek kök, birincil (Huang metni SCMP/WSJ/The Information) → zayıf +.
5. **Deloitte birincil kaynak (açık soru kapandı):** TMT Predictions 2027 (03.12) belleğin hiper ölçekli capex payını 2025'te "düşük onlu yüzdeler"den 2026'da >1/3'e, 2027'de >1/2'ye çıkarıyor (TrendForce, SemiAnalysis, UBS, Nomura tahminleri + Ağustos kontrat fiyatları). X'teki "%30→%36" aktarımı yanlış ve iddiayı küçültüyor. Birincil iddia çok daha uç: doğruysa aynı bütçede GPU/ASIC/optik/güç payı daralır. Ama bu bir fiyat tahmini (bellek kontrat fiyatı × hacim), ölçülmüş bir pay değil. AVGO'nun FY27 YZ rehberini 125 mr $'a yükseltmesi, en azından 2027'de ASIC payının yenmediğini gösteriyor. Sektör defterine çapraz not: "capex payı" kanalı açık risk, olasılığa işlenmedi (kurum tahmini, kendi teyidimiz yok).
6. **NewEdge "revizyonlar gecikmeli" sorusu, ayırt edici tarihsel kanıt:** 2007-09'da S&P Ekim 2007'de zirve yaptı, ileri 4 çeyrek EPS tahmini 9-10 ay sonra (Temmuz 2008) zirve yaptı. Fiyat 9.3.2009'da dip yaptı, tahmin 2-3 ay sonra döndü. 2020'de tahmin zirvesi fiyatla aşağı yukarı eşzamanlı (Ocak/Şubat), yeni tahmin zirvesi fiyattan 8 ay sonra geldi. Fidelity (1962'den beri): piyasa kazançlardan ortalama 2-3 çeyrek önce toparlanıyor. **Hüküm:** revizyonlar dönüm noktalarında fiyatla eşzamanlı ya da ondan sonra geliyor, yani NewEdge'in "gecikmeli gösterge" savı veriyle uyumlu. "Revizyon yukarı = destek" okumamız öncü sinyal sayılmamalı (ağırlık: zayıf, eşzamanlı). Ama NewEdge'in "dip ancak kesintiyle gelir" sonucu tam doğru değil: 2009'da kesintiler dipten sonra da sürdü; dip kesintinin bitmesini beklemedi. 13 §2 türü: aynı veri, farklı yorum; ön hüküm NewEdge'in gecikme savı %70 doğru, "kesinti şart" savı %45.

**Fikirler tablosu (yeni):**
| Kim (tarih) | Ne diyor | Varsayım | Teyidimiz (rakamla) | Kararımız | Ağırlık (§9) |
|---|---|---|---|---|---|
| HSBC (10.12) | Mart'ta 1 artış, sonra bekleme; hisse ağırlık fazla | Çekirdek enflasyon yavaş düşer | Kasım çekirdek PCE izlemesi 0,18-0,21; ama Ocak fiyatlaması ~%76-80 (Kalshi/vadeliler) | **Belirsiz**: yol makul, Ocak'ı atlaması piyasayla çelişiyor (GS gibi) | 1,0 |
| Citi (02.12) | Ocak artışı, sonra 2027'de 3 indirim; yüksek sermaye maliyeti YZ altyapı finansmanını yavaşlatabilir | YZ dışı ekonomi aşırı ısınmıyor | Kasım istihdam −6 bin, işsizlik %4,0; perakende beklentisi 0,0 | **Kısmen katılıyorum** (finansman kanalı CRWV/DELL ayrışmasıyla uyumlu); indirim takvimi erken | 1,0 |
| Deutsche Bank (30.11) | Aralık + 2027 başında 2 artış | Ekim çekirdek PCE %3,3, GSYH %4,3 | 9/18 nokta %4,625 ile aynı | **Katılıyorum** (A) | 1,0 |
| PGIM (Kasım) | 12 ayda ~100 bp ek, %5,00; riskler yukarı | Enerji/ticaret/arz şokları kalıcı | Vadeli Brent ~83 $ (haftada −%7,6), 10y 5,07 → 4,88 | **Katılmıyorum** (B kuyruğu %30-35 içinde kalır) | 1,0 |
| BlackRock BII (Aralık) | 10y %5'in üstünde kalır; kısa/orta vade tahvil; ABD hisse ağırlık fazla | Yüksek borç arzı + vade primi | 10y 4.12'de 5,07, 11.12'de 4,88; GS'nin 2027 sonu %4,6'sıyla 40+ bp ayrışma | **Belirsiz**: vade primi savı güçlü (BIS ihraç verisi), ama son hafta tersine | 1,0 |
| Yardeni (11.12, X @DeItaone) | 10.12 kapitülasyon; 20.11 dipleri korunur; 1 artış | Yaygın ayı duygusu (Korku-Açgözlülük <10, 10 gün) dip işareti | S&P 10.12'de 7.046 (Ekim zirvesinden ~−%10); karşıt duygu tek başına kanıt değil (08 §1) | **Belirsiz** | 1,0 |
| Karşıt @DrJStrategy (11.12) | Fed arz şokuna artırıyor, politika hatası; baharda geri adım | SF Fed: talep kaynaklı çekirdek PCE %1,27; kırılma marjları Ekim'den −%43; barınma dışı hizmetler 0,42 → 0,23 | Kasım barınma dışı süper çekirdek bizim ölçümümüzde 0,44 (BLS) → iddiayla çelişiyor; SF Fed rakamı teyit edilmedi | **Katılmıyorum** (şimdilik; açık soru 8) | 0,4-1,0 (n<5 → 1,0) |
| @GlobalMktObserv (11.12) | CCC 1.139 bp, 2020'den beri en geniş; CCC'de faiz karşılama 0,8x | Zayıf borçlular refinansmanda sıkışıyor | FRED CCC 1.381 (farklı endeks, yön aynı); HY BB'de sakin | **Katılıyorum** (yön), seviye yanlış endeks | 1,0 |

**Kıyas tablosu (büyüyen):**
| Ölçüt | 12.12 | 13.12 | 14.12 | ECB / BoE / BoJ (14.12) |
|---|---|---|---|---|
| Politika yolu | medyan 2 artış, Ocak ~%74-76 | 8/18 nokta 3 artış | Kurumlar ≤1 (HSBC, Citi, Yardeni) ile %5,00 (PGIM) arasında; medyan aynı | ECB 17.12 %2,75 (Reuters anketi oybirliği), Mart %3,00 (MUFG); BoJ 18.12 %1,5 (70/70 ekonomist), 2027 sonu medyan %2 |
| Uzun uç | 10y 4,93 | 4,93 | 4,88 (5g −19 bp), reel 2,80 | USD/JPY ~162, DXY >105, EUR/USD ~1,075 (8 hafta üst üste düşüş) |
| Kredi | HY 3,52-3,76 | 3,76, CCC 1.381 | 3,76 (+21 bp 5g); fiyatta DELL/CRWV/IREN −%7-12, çipler +%4 | — |
| Petrol | <90 | vadeli ~85 | ~83 (BNO haftada −%7,6) | TTF gaz −%10 (MUFG) |
| Para piyasası | — | — | NY Fed RMP 10 mr $ yeniden başladı | — |

**Takvim ve 72 saat olayları:** ORCL 14.12 kapanış sonrası (açıklanmadı; konsensüs gelir ~21,3 mr $ +%33, EPS 1,89 (−%16 y/y); hisse 3 ayda −%35 (150 → 97); 18.12 vadeli ATM straddle %12,6 → bilanço günü beklenen mutlak hareket ~%10,5 (kendi hesap; manşet "%15" Cboe/CNBC ölçüsü daha geniş; tradestie'nin %6,7'si çelişkili, kullanılmadı); Polymarket aşma olasılığı %66). Musalem CNBC 14.12. 15.12 ÜFE (manşet beklenti −%0,2, çekirdek +%0,2; önceki yıllık %6,5) + Empire (10,5) + Bowman Senato. 16.12 perakende (0,0), sanayi üretimi, öncü PMI (imalat 54, hizmet 54,5). 17.12 ithalat fiyatları (−%0,8), Philly Fed, konut başlangıcı, ECB, BoE, Lutnick Senato. 18.12 BoJ, Michigan, öncü göstergeler, üçlü vade sonu. G20 Doral 14-15.12: Xi 13.12'de Miami'ye indi (CGTN: "Trump'ın daveti üzerine"), yemek 15.12. Çin DB sözcüsü ateşkes uzatmasını "yetkili makamlara" havale etti (teyit yok); Kasım'da Çin'e +%20 ek tarife açıklanmıştı (Al Jazeera). Kongre: AI Overwatch, Chip Security ve Match yasaları NDAA'nın iki meclis metninde, kabul "günler içinde" (BGov 09.12) → AVGO/çip için kuyruk; G20'den somut çip tavizi beklemiyorum. Lisa Cook: Beyaz Saray duruşması 14.12'de Cook'suz sürüyor (Hassett: "tamamen adil"; heyet Sonderling ve Lucas) → Fed bağımsızlığı kuyruğu; sonuç yarın.

**Çelişki (13 §protokol, kısa): Uzun uçtaki düşüş dezenflasyon mu, büyüme korkusu mu?**
- Ölçülebilir soru: 31.01.2027'de 10y <4,75 ve 2y/10y >+10 bp mi (dezenflasyon, A), yoksa 10y <4,75 ve 2y/10y ≤0 mı (büyüme korkusu, B)?
- A savunucusu: GS (10y 2027 sonu %4,6), @HabeshaTechBro ("tepe faiz sinyali"). B savunucusu: @DrJStrategy (resesyona artırım), Citi (finansman kanalı), PGIM (tersine: 10y tepe yapmadı). Tür: aynı veri, farklı yorum.
- Ayırt edici: A doğruysa başabaş enflasyon düşer, reel faiz yavaş düşer, HY sabit/daralır. B doğruysa reel faiz hızlı düşer, HY genişler, 2y/10y düzleşir. **Görülen:** reel −10 bp / nominal −19 bp (başabaş ~−9 bp: A); HY +21 bp ve 2y/10y −6 bp (B). Karışık.
- Ham veriden ön hüküm A %55. Belirleyici: 15.12 ÜFE, 16.12 perakende, 23.12 PCE, haftalık HY. Mekanizma: Brent ↓ (doğrulandı) → başabaş ↓ (kısmen) → Fed Mart sonrası bekler (doğrulanamadı) → 10y ↓ → çarpan genişler. B halkası: Fed artışı → kredi primi ↑ (doğrulandı: HY +21 bp) → borçlu halka capex ↓ (doğrulanamadı; ORCL bu akşam).
- Tez etkisi: yok (dün kartı "Fed tavanı" ile aynı sonuç değişkenine bağlı; çifte sayım önlendi).

**Önceki görüşle fark:** Değişmedi. Fed 67 (A lehine yeni: HSBC, Yardeni, uzun uç; B lehine yeni: PGIM; RMP nötr) ve kredi 52 (A lehine: çip/ekipman toparlandı, borçlu halka cezalandı; B lehine: HY +21 bp, CCC +23 bp) olumlu ve olumsuz kanıtlar dengelendi. Bugünkü piyasa hareketlerinin çoğu (Brent, 2y/5y) dünkü girişte vardı; çifte sayılmadı.

**Senaryo önerisi:** baz **46** · boğa **19** · ayı **31** · kuyruk **4** (değişmedi). Değişiklik eşiği: ORCL bu akşam finansman sorunu (serbest nakit derin negatif + yeni bilanço dışı yükümlülük) ve 15.12 ÜFE'de mallarda yeniden hızlanma → ayı +3; HY 11-14.12'de 3,6 altı + ÜFE yumuşak → boğa +3.

**MAKRO GÖRÜŞ CÜMLESİ (14.12):** Fed küresel eşzamanlı bir sıkılaşmanın içinde. En olası yol Ocak ve Mart'ta birer artışla %4,50-4,75'te uzun süre beklemek; 3. artış hâlâ kuyruk. Tahvil piyasası Cuma Fed'e itiraz etti: 10y bir haftada 5,07'den 4,88'e indi, 2y/5y ters döndü, Brent ~83 $'a geriledi; NY Fed'in bono alımı yıl sonu fonlama kazası riskini azaltıyor. Kurumlar 1 artıştan (HSBC, Yardeni) %5,00'e (PGIM) kadar ayrıştı ama medyan bizim yolumuzda. Kredi piyasası ve hisse fiyatları cezayı borçla büyüyen ara halkaya (CRWV, IREN, DELL'in bölgesel bulut müşterileri) veriyor, çip ve ekipman toparlanıyor; ama HY 5 günde +21 bp, CCC 1.381 ile genel stres sürüyor. Görüş ve olasılıklar değişmedi; bu akşam ORCL, yarın ÜFE ilk testler.

**Haber kontrolü (12 §8; 11.12 akşamından 14.12 sabahına; UW analist notları 11.12 20:00 UTC sonrası portföy hissesine yok; UW verisi 2 seans gecikmeli olabilir):**
| Hisse | Haber (72 saat) | Birincil / teyit | Tez varsayımına etkisi | Hüküm | Olasılık |
|---|---|---|---|---|---|
| AMZN | NYC teslimat yasası çıkarsa NYC dağıtımından çekilme uyarısı (X @InTheAssembly 11.12) | Tek kaynak, birincil yok | AWS/YZ tezine dokunmuyor | Sağlam | 70 → 70 |
| AVGO | 11.12 +%8,7 (bilanço kökü, DURUM'da işli); JPM'in xAI ASIC notu 12.12'de yeniden dolaştı (@pequityresearch) | JPM notu tek kaynak, birincil yok → iddia | Müşteri çeşitliliğine olumlu, teyitsiz. NDAA çip kısıtı kuyruğu (Çin geliri) | Sağlam | 75 → 75 |
| COHR | **CAO Ilaria Mocciaro istifa etti** (8-K Item 5.02, 07.12; yürürlük 11.12; 01.03.2027'ye kadar danışman; "anlaşmazlık yok"; CFO Sherri Luther muhasebe sorumluluğunu da üstlendi). 11.12 +%7,0 (AVGO kökü) | sec.gov 8-K (birincil) + aktiencheck | §11 raporlama tetikleyicisi (finans yönetiminde değişiklik); varsayımlara doğrudan dokunmuyor; 03.02 10-Q'nun zamanında dosyalanması ve denetçi notu izlenecek | Sağlam (izlemede; raporlama bayrağı, kısmi analiz gerekmez) | 58 → 58 |
| CIEN | 11.12 +%4,0 (FY27 rehber 8,6 mr $ ±0,2, 5 mr $ geri alım; bilanço kökü) | Finviz | — | Sağlam | 75 → 75 |
| VRT | Yeni haber yok | — | BIS ekipman bulgusu + çip toparlanması hafif olumlu (makro, olasılığa işlenmedi) | Sağlam | 62 → 62 |
| DELL | Nvidia Vera Rubin sistemlerini bölgesel bulutlara satmayıp kiralayacak (Huang Kongre metni 11.12); DELL −%8,85 (330 → ~301) | SCMP + WSJ (UW) + TIKR/The Information (2+ bağımsız aktarım, birincil Huang metni) | "Sunucu talebinin genişliği" varsayımı zayıfladı: "bölgesel" tanımı belirsiz, ABD büyükleri muaf; 132,3 mr $ YZ birikmiş siparişi iptal haberi yok → yanıldım kriteri gerçekleşmedi. **11.12 19:50'de işlendi (60 → 57), tekrar sayılmadı** | Sarsıldı (önceden işlendi; netleşme: Nvidia'nın "bölgesel" tanımı, 25.02 bilanço birikmiş siparişi) | 54 → 54 |
| RKLB | MS, Neutron'un 2027'de 2 fırlatmayla başlayıp 2030'da 10'a çıkacağını modelliyor (X @Kalshi_Finance 13.12); MS hedefi 103 $ defterde | MS notu ikinci el | 09 #17 (30.06.2027'ye kadar ilk uçuş, %38) için zayıf destek; zamanlama 2027 içinde, ilk yarı değil | Sağlam | 47 → 47 |
| SITM | 11.12 +%8,7 (şirket haberi yok; AVGO/çip toparlanması) | — | — | Sağlam | 60 → 60 |
| ALAB | 11.12 +%4,2 (haber yok) | — | — | Sağlam | 64 → 64 |
| NVT | Yeni haber yok | — | — | Sağlam | 65 → 65 |

**Pazartesi öğrenmesi (12 §1-6):** 09 tahmin karnesinde vadesi gelen tahmin **yok** (ilk vade #12 ORCL 15.12, sonra #7 PCE 23.12); kurum ve X karnesinde sonuçlanan iddia yok, Brier hesaplanamadı. Geçen haftanın görüş değişiklikleri (Fed 70→67, kredi 55→52, ayı 35→31+4 kuyruk, DELL 60→54, VRT 65→62, ALAB 70→64) fiyat değil kanıt kökenliydi. Ama DELL'in iki adımı (11.12 Nvidia mülkiyet modeli 60→57, 12.12 "neocloud kümesi" 57→54) aynı olaya çok yakın, çifte sayım riski taşıyor. Sonraki derin kontrolde DELL'in 54'ünün kökleri ayrıştırılmalı (öneri, karar değil).

**Açık sorular → yarın ilk iş:**
1. ORCL sonuçları (14.12 akşamı): RPO ve 12 aylık pay, capex rehberi, serbest nakit, bilanço dışı kiralama/çip finansmanı, OpenAI payı; hisse tepkisi ±%10,5 imaya göre. 09 #12'yi 15.12'de işle.
2. 15.12 ÜFE (mallar, çekirdek), Empire, Bowman ifadesi; Kalshi/FedWatch Ocak olasılığı değişimi.
3. HY OAS 11.12 ve 14.12; MOVE için erişilebilir kaynak (FRED/Hazine proxy 403: Enes'e alan izni sorulabilir); CRWV 2031 tahvil Aralık fiyatı.
4. Trump-Xi (15.12) sonucu ve ateşkes süresi; NDAA çip kısıtları oylama tarihi.
5. Cook duruşmasının sonucu (görevden alma girişimi?).
6. @DrJStrategy'nin "SF Fed talep kaynaklı çekirdek PCE %1,27" iddiası: SF Fed arz/talep ayrıştırması birincil.
7. JPMAM 2027 capex konsensüsü (~%44) birincil teyit (dünden devam).
