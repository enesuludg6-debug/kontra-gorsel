# Makro defteri (birikimli; 12_gunluk_arastirma.md)

## ÖZET KARTI (her oturum günceller; önce bu okunur)
- **Görüş (13.12):** Fed, küresel eşzamanlı bir sıkılaşmanın içinde 2 artış daha yapıp (Ocak + Mart, %4,50-4,75) uzun süre bekleme yoluna en yakın. 3. artış (%4,75-5,00) gerçek bir kuyruk: 18 noktanın 8'i orada, MS de oraya geçti. Enerji fiyatı (vadeli Brent haftada ~-%7,6) ve Kasım çekirdek PCE izlemesi (%0,18-0,21) Ocak'ı zorunlu kılmıyor. Ancak fiyatlara yayılma bozuluyor (>%3 artan TÜFE kalemi %54,8) ve fiziki Brent hâlâ ~100 $. Kredi tarafında BIS'in gösterdiği ayrışma (ceza yalnız negatif nakitli borçlu hiper ölçeklilerde; ekipman üreticileri etkilenmedi) portföy için olumlu. Buna karşılık HY temerrütlerinin yıllık %40 artması ve CCC'nin genişlemesi stresin yalnız neocloud'da kalmadığını gösteriyor.
- **Güven %:** Fed 1-2 artışla durur **67** (önce 70) · Kredi stresi neocloud'la sınırlı **52** (önce 55) · Senaryo önerisi baz 46 / boğa 19 / ayı 31 / kuyruk 4
- **Açık sorular:** (1) ORCL 14.12: finansman yapısı (bilanço dışı çip kiralama, Apollo/GS), RPO içindeki OpenAI payı, serbest nakit. (2) 15.12 ÜFE (Ekim yıllık %6,5; çekirdek aylık %0,3): mallarda yeniden hızlanma var mı? (3) 23.12 Kasım çekirdek PCE: ≥0,25 mi (MS'nin 3 artış yolu), ≤0,21 mi (2 artış)? (4) HY OAS 11.12 değeri (FRED'e erişilemedi), CCC ve kaldıraçlı kredi fiyatları. (5) Brent tetiği vadeli mi, fiziki mi? EIA fiziki Brent 8.12'de 101,36 $ ile 100 $ eşiğinin üstünde, vadeli ~85-90 $. (6) 14.12 Beyaz Saray'ın Lisa Cook soruşturma toplantısı: Fed bağımsızlığı riski. (7) 15.12 Trump-Xi akşam yemeği: Kongre'nin çip ihracat kısıtı tasarısı.
- **Son güncelleme:** 13.12.2026 · oturum 1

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
