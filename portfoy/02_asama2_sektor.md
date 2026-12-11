# Aşama 2: Sektör analizi

Dec 11, 2026

> **Revizyon, 11 Aralık 13:44.** Enes iki değişiklik istedi: beta ≥3 şartı komuttan kaldırıldı ve yazılım ile bellek hisseleri portföye alınmayacak. 7B.4 ve devir özeti buna göre yeniden yazıldı. Ölçümler ve sektör analizleri değişmedi; bellek ve yazılım yalnız sektör sinyali olarak izleniyor.

## Başlangıç

**Hedef hatırlatması.** Portföy yükselen piyasada betasının ima ettiğinden fazla yükselecek, düşen piyasada betasının ima ettiğinden az düşecek. İkisinden biri ötekine feda edilmeyecek. Beta için artık alt ya da üst sınır yok (11 Aralık revizyonu); medyan beta ölçülüp raporlanıyor. Haftalık yukarı yakalama, aşağı yakalamanın belirgin üstünde olacak. Mutlak kaybı da hep yazıyoruz: beta 3 ile endeks %10 düşerse portföy kabaca %30 düşer.

**Aşama 1'den gelenler.** Fed faizi 4,00–4,25%'e çıkardı ve 2027 için iki artış daha işaret ediyor. 10 yıllık getiri 4,92%. HY kredi primi 3,60%. S&P 500 6 Ekim zirvesinden %9,7 aşağıda. Senaryo ağırlıkları baz %50, boğa %20, ayı %30. AI finansmanında neocloud tarafı sıkıştı, hiper ölçekliler nakit akışı yerine borçla harcıyor. Aşama 1 bu aşamaya beş soru bıraktı: neocloud'a düşük tavan, güç/soğutma/optik %30-40 düştükten sonra fiyatlandı mı, bellekte döngü zirvesi testi, yazılımda çarpan normalleşmesi, uzayın çeşitlendirici değil beta kaynağı olması.

**Yöntem.**

- Veri: Unusual Whales günlük kapanışları, 2 Ekim 2025 – 10 Aralık 2026 (300 işlem günü). Bölünmeler düzeltilmiş görünüyor; tek günde −%45 altı ya da +%90 üstü hareket yok.
- Sepet: her alt sektör için eşit ağırlıklı günlük getiri. Kısa geçmişli hisseler (CBRS 14 Mayıs, FPS 5 Şubat, SPCX 12 Haziran 2026'dan beri işlem görüyor) listelendikleri günden itibaren sepete giriyor.
- Beta: SPY'ye karşı, 21-42-63-105-147-210 işlem günlük pencerelerde (1-2-3-5-7-10 ay). Kontrol için haftalık beta da hesaplandı.
- Yakalama: haftalık (Cuma kapanışı). SPY'nin yükseldiği haftalarda sepetin ortalama getirisi ÷ SPY'nin ortalama getirisi = yukarı yakalama; düştüğü haftalarda aynı oran = aşağı yakalama. Hedefe göre okumak için ikisini de medyan betaya böldük. Yukarı/beta 1'in üstündeyse sepet betasının ima ettiğinden fazla yükselmiş, aşağı/beta 1'in altındaysa ima ettiğinden az düşmüş demek.
- İki bacak testi: SPY'nin 30 Mart – 6 Ekim yükselişi (+%23,3) ve 6 Ekim – 10 Aralık düşüşü (−%9,7). Her bacakta sepet getirisi eksi beta × SPY getirisi = fazla getiri.
- Evren dışı kalanlar: HPSA, Hammond Power Solutions'ın Toronto hissesi (HPS.A). Unusual Whales'te ABD kotasyonu bulunamadı, kuraldaki gibi dışarıda. DATA kodu Unusual Whales'te karşılıksız döndü ve hangi şirket olduğu doğrulanamadı; ölçüme girmedi, Aşama 3'te Enes'e soru olarak duruyor.

## 7B.1 Sektör haritası

36 hisse 13 alt sektöre ayrıldı. Enes'in yedi hissesinin ikisi aynı alt sektörde (VRT ve BE, elektrik/soğutma), yani bugünkü eşit ağırlıklı portföyün %28,6'sı tek alt sektörde.

| Alt sektör | Hisseler | Ölçüme giren | Enes'te | Not | Kaynak |
| --- | --- | --- | --- | --- | --- |
| AI hesaplama ve özel çip | AVGO, CBRS | 2 | CBRS | CBRS 14 Mayıs 2026'dan beri işlem görüyor | Komut 7B.1; UW |
| Bağlantı çipleri | ALAB, CRDO, SITM, SMTC | 4 | SITM | SITM 7 Aralık'ta 3'e 1 bölündü, veri düzeltilmiş | Komut; UW; SiTime çağrısı |
| Bellek ve depolama | MU, SNDK, SIMO | 3 | — | SNDK 20 Kasım'da 8'e 1 bölündü, veri düzeltilmiş | Komut; UW; Motley Fool |
| Yarı iletken ekipman ve paketleme | ASML, AMKR | 2 | — | — | Komut; UW |
| Optik ağ | COHR, CIEN | 2 | COHR | — | Komut; UW |
| Elektrik, enerji, soğutma | VRT, BE, FPS, VICR, NVT, HPSA | 5 | VRT, BE | HPSA dışarıda (ABD kotasyonu yok), FPS 5 Şubat 2026'dan beri | Komut; UW |
| Sunucu ve üretim hizmeti | DELL, CLS, PENG | 3 | — | — | Komut; UW |
| Neocloud | NBIS, DOCN | 2 | DOCN | — | Komut; UW |
| Büyük platformlar | AMZN, META, MELI | 3 | — | — | Komut; UW |
| Yazılım, veri, siber | PLTR, NET, CRWD, DATA | 3 | — | DATA doğrulanamadı | Komut; UW |
| Sağlıkta AI | TEM | 1 | — | Tek hisse, sepet değil | Komut; UW |
| Savunma ve kamu güvenliği | AXON | 1 | — | Tek hisse, sepet değil | Komut; UW |
| Uzay | RKLB, ASTS, SPCX | 3 | RKLB | SPCX 12 Haziran 2026'dan beri | Komut; UW |

Karşılaştırma için üç ETF de ölçüldü: SMH (yarı iletken), IGV (yazılım), QQQ (Nasdaq 100).

## Sepet ölçümleri: beta, yakalama, iki bacak testi

&#91;embedded content: Unusual Whales günlük kapanışları, 2 Ekim 2025 – 10 Aralık 2026; eşit ağırlıklı sepetler; 10 ay = 210, 3 ay = 63 işlem günü; kendi hesabımız\]

Altı sepet beta kapısını rahat geçiyor: neocloud, bağlantı çipleri, bellek, optik, sunucu ve elektrik/soğutma. Altısında da medyan beta altı pencerenin altısında 3,0'ın üstünde. Ama aynı altı sepet son düzeltmede hedefin ikinci yarısını kaçırdı: 6 Ekim'den bu yana hiçbiri betasının ima ettiğinden az kaybetmedi.

| Alt sektör | Beta ≥3 olan pencere | 10 ay yukarı/beta | 10 ay aşağı/beta | 3 ay yukarı/beta | 3 ay aşağı/beta | Yükseliş bacağı fazla getiri | Düşüş bacağı fazla getiri | 10 ayda en sert düşüş | Kaynak |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Neocloud | 6/6 | 0,81 | 0,59 | 0,35 | 1,01 | +36 puan | −14 puan | −%65 | UW, hesap |
| Bağlantı çipleri | 6/6 | 1,08 | 0,95 | 0,75 | 1,08 | +110 puan | −14 puan | −%56 | UW, hesap |
| Bellek ve depolama | 6/6 | 1,17 | 0,81 | 0,39 | 1,05 | +131 puan | −12 puan | −%61 | UW, hesap |
| Optik ağ | 6/6 | 0,54 | 0,46 | 0,82 | 0,86 | −39 puan | −5 puan | −%61 | UW, hesap |
| Sunucu ve üretim hizmeti | 6/6 | 1,20 | 0,72 | 0,86 | 1,07 | +116 puan | −10 puan | −%50 | UW, hesap |
| Elektrik, enerji, soğutma | 6/6 | 0,84 | 0,83 | 0,63 | 0,96 | +2 puan | −11 puan | −%58 | UW, hesap |
| Uzay | 1/6 | 0,98 | 1,21 | 0,61 | 0,93 | −37 puan | −10 puan | −%68 | UW, hesap |
| AI hesaplama ve özel çip | 0/6 | 0,95 | 1,24 | 1,11 | 1,29 | −49 puan\* | −3 puan | −%55 | UW, hesap |
| Yarı iletken ekipman ve paketleme | 0/6 | 0,70 | 0,91 | 0,49 | 1,07 | −18 puan | −13 puan | −%53 | UW, hesap |
| Sağlıkta AI (TEM) | 0/6 | 0,63 | 0,25 | −0,02 | 0,64 | +15 puan | −1 puan | −%36 | UW, hesap |
| Yazılım ve siber | 0/6 | 1,36 | 0,29 | 1,53 | 0,63 | +64 puan | +8 puan | −%26 | UW, hesap |
| Savunma (AXON) | 0/6 | 0,86 | 0,67 | 1,73 | 1,31 | −30 puan | +5 puan | −%55 | UW, hesap |
| Büyük platformlar | 0/6 | 1,36 | 1,44 | 1,56 | 1,25 | +2 puan | −1 puan | −%20 | UW, hesap |
| SMH | 0/6 | 0,83 | 0,83 | 0,58 | 0,94 | +12 puan | −9 puan | −%40 | UW, hesap |
| IGV | 0/6 | 1,25 | 0,86 | 1,16 | 0,92 | +16 puan | −1 puan | −%21 | UW, hesap |
| QQQ | 0/6 | 0,98 | 0,95 | 0,89 | 0,97 | +1 puan | −2 puan | −%20 | UW, hesap |

\* CBRS 14 Mayıs'ta halka arzın hemen ardından sepete girip düştüğü için bu değer çarpık.

**Ne gördük.**

- **10 ayda asimetri vardı, son 3 ayda yok.** 10 ayda sunucu (yukarıda betanın 1,20 katı, aşağıda 0,72 katı), bellek (1,17 / 0,81) ve bağlantı çipleri (1,08 / 0,95) hedefin iki yarısını da tutturuyordu. Son 3 ayda altı yüksek betalı sepetin aşağı/beta oranı 0,86 ile 1,08 arasında, yukarı/beta oranı 0,35 ile 0,86 arasında. Yani son 3 ayda yükseliş haftalarında betalarının ima ettiğinden az kazandılar; düşüş haftalarında optik (0,86) ve elektrik (0,96) dışında en az betaları kadar kaybettiler.
- **İki bacak aynı hikâyeyi anlatıyor.** 30 Mart – 6 Ekim yükselişinde (SPY +%23,3) bellek, sunucu ve bağlantı çipleri betanın ima ettiğinden 110-131 puan fazla getirdi. 6 Ekim – 10 Aralık düşüşünde (SPY −%9,7) altı yüksek betalı sepet betanın ima ettiğinden 5-14 puan fazla kaybetti. En az kaybeden optik (−5 puan).
- **Mutlak kayıp.** 6 Ekim'den bu yana SPY %9,7 düştü. Aynı sürede neocloud sepeti %53,5, bağlantı çipleri %51,6, bellek %47,0, elektrik/soğutma %43,3, sunucu %42,8, optik %38,5 düştü. Beta 3,5 olan bir sepetin hesabı kabaca −%34 ederdi; gerçekleşen bunun da altında.
- **Yazılım tek gerçek dengeleyici.** Düşüş bacağında betanın ima ettiğinden 8 puan iyi gitti, 10 ayda aşağı yakalaması betanın 0,29 katı. Ama medyan betası 1,69. Beta ≥3 portföyde ağırlığı sınırlı kalmak zorunda.
- **Optikte günlük ve haftalık beta ayrışıyor.** Günlük beta 3,43, haftalık beta 2,38. Fark büyük: optiğin yüksek betasının bir kısmı gün içi gürültü olabilir. Optikte beta ≥3 iddiası diğer beşinden zayıf.
- **10 Aralık satışı.** SPY −%2,93 iken neocloud −%8,0, elektrik/soğutma −%6,6, optik −%6,1, bellek −%6,0, bağlantı −%5,8, sunucu −%4,6 düştü. AI hesaplama sepeti yalnız −%1,5 (Broadcom 9 Aralık'ta bilanço açıkladı). TEM −%12,4.

**Korelasyon (haftalık, 10 ay).** AI altyapı sepetleri birbirine çok bağlı: sekiz altyapı sepetinin ikili korelasyon ortalaması 0,68. Bağlantı–sunucu 0,81 ve bağlantı–yarı iletken ekipman 0,81 ile 0,8 sınırını aşıyor. Altyapı içinde en ayrışan optik (bellekle 0,54). Yazılımın altyapı sepetleriyle korelasyonu 0,10-0,43; gerçek çeşitlendirme burada. A4'teki "tek tema en fazla %40" kuralı açısından önemli: beş yüksek betalı altyapı sepeti fiilen tek tema gibi hareket ediyor.

**Kısa geçmiş.** 12 Haziran'dan bu yana ortak pencerede beta: CBRS 3,42, FPS 3,60, SPCX 2,05 (126 işlem günü, yaklaşık 6 ay). A4'teki 6 aylık ortak pencere şartını ancak sınırda karşılıyorlar.

## 7B.2 Alt sektör analizi

**Özet tablo.** 90 günlük revizyon yönü, konsensüs verisine erişemediğimiz için şirketlerin son üç ayda verdiği rehber değişikliklerinden türetildi. Değerleme sütunundaki F/K'lar 10 Aralık kapanışı ÷ şirketin kendi rehberi ile bizim hesabımız. Sektörün kendi 5-10 yıllık ortalamasıyla kıyas bulunamadı (Eksikler).

| Alt sektör | Döngü | Arz tarafı | 90 gün rehber yönü | Değerleme notu | Kalabalık | Kaynak |
| --- | --- | --- | --- | --- | --- | --- |
| Bağlantı çipleri | Erken-orta | Darboğaz (wafer kısıtı 2027'ye kadar) | Yukarı | Kârlı, yüksek marj; çarpan A3'te | Yarı iletken kalabalığının parçası | Şirket açıklamaları, Zacks |
| Sunucu ve üretim hizmeti | Orta | Talep arzı aşıyor (Dell) | Yukarı | DELL \~11,1x FY27, CLS \~9,2x 2027 | Veri yok | Dell 8-K, Celestica 8-K |
| Optik ağ | Orta (800G'den 1.6T'ye) | Darboğaz (InP kapasitesi) | Yukarı | Veri yok | Yarı iletken kalabalığının parçası | Ciena, Coherent çağrısı |
| Elektrik, enerji, soğutma | Orta | Siparişler hızlı, siyasi risk yeni | Yukarı | VRT \~23,8x 2026, NVT \~20,3x, BE \~55,5x | Veri yok | Vertiv, Bloom, Forgent, nVent |
| Bellek ve depolama | Geç | DRAM sıkı, NAND 2027'de fazla arza dönüyor | DRAM yukarı, NAND aşağı | MU \~4,7x yıllıklanmış; zirve marjda düşük F/K | Yarı iletken en kalabalık işlem | Micron, TrendForce |
| Neocloud | Orta, finansman stresli | Kapasite borçla kuruluyor | Doğrulanamadı | Veri yok | Kredi olayı endişesi yüksek | Stocktwits, BofA FMS |
| AI hesaplama ve özel çip | Orta | AVGO 2027 tedarikini güvenceye aldı | Yukarı | Veri yok | Yarı iletken kalabalığının parçası | Broadcom 8-K, Cerebras |
| Yarı iletken ekipman ve paketleme | Orta | ASML 2027-28 arzı talebin altında | Karışık (ASML yukarı, AMKR aşağı) | Veri yok | Yarı iletken kalabalığının parçası | ASML 6-K, Amkor |
| Büyük platformlar | Yatırım zirvesi | Capex nakit akışını aşıyor | Gelir yukarı, EPS karışık | Veri yok | Mag 7 artık en kalabalık değil | Amazon, Meta, S&P Global |
| Yazılım ve siber | AI benimseme erken, çarpan zirvede | Kısıt yok | Yukarı | PLTR EV/S \~49,7x, NET F/S \~38,4x (A1) | Veri yok | Şirket açıklamaları |
| Sağlıkta AI | Erken | Kısıt yok | Hafif yukarı | Veri yok | Veri yok | Tempus |
| Savunma ve kamu güvenliği | Orta | Federal teslimat gecikmesi | Aşağı | Veri yok | Veri yok | Axon |
| Uzay | Erken (ürün öncesi) | Fırlatma takvimi kayıyor | Karışık | SPCX \~1,9 trilyon $ | Veri yok | Rocket Lab, AST, Dealroom |

**Ortak makro mekanizma.** Beş yüksek betalı altyapı sepetinin hepsi aynı musluktan beslenir: hiper ölçeklilerin ve AI laboratuvarlarının sermaye harcaması. Stifel dört büyük hiper ölçeklinin 2027 harcamasını $1,1 trilyon, Goldman Sachs $1,2 trilyon bekliyor; 2026 için tahmin $730-800 milyar ([Crypto Briefing](https://cryptobriefing.com/stifel-hyperscaler-capex-1-1-trillion-2027/)). Aynı kaynak bellek ve hesaplama donanımının 2027'de harcamanın %40-48'ini alacağını yazıyor. Para artık nakit akışından değil borca kayıyor: S&P Global 2027'de yalnız Microsoft'un pozitif serbest nakit akışı üreteceğini modelliyor ([Webull/Motley Fool](https://www.webull.com/news/15531008397992960)). Fed'in faiz artırımı bu yüzden önce neocloud'u, sonra borçla harcayan hiper ölçeklilerin tedarikçilerini vurur.

### Bağlantı çipleri (ALAB, CRDO, SITM, SMTC)

- **Talep ve finansman.** Alıcılar hiper ölçekliler ve AI laboratuvarları; finansmanı onların capex bütçesi. Astera Labs Q3'te $584,9 milyon gelir açıkladı, yıllık %154 artış ([Finviz](https://finviz.com/news/414695/astera-labs-reports-third-quarter-2026-financial-results)); Q4 rehberi $730-750 milyon ([FourWeekMBA](https://fourweekmba.com/ai-astera-labs-outlook-points-to-a-2b-year-2-4x-2025-sales/)). Credo'nun mali 2027 2. çeyrek geliri $540,2 milyon (+%101,5), sonraki çeyrek rehberi $645-655 milyon ([Finviz](https://finviz.com/news/428808/credo-technology-group-holding-ltd-reports-second-quarter-of-fiscal-year-2027-financial-results)). SiTime'ın çekirdek veri merkezi geliri %202 büyüdü ([Zacks](https://www.zacks.com/stock/news/3024815/)).
- **Arz.** SiTime wafer kısıtının 2027 boyunca süreceğini söylüyor. Bu bir darboğaz işareti: fiyatlama gücü üreticide.
- **Döngü.** Erken-orta. Credo 1.6T geçişinin mali 2027 sonunda başlayıp 2028'de hızlanacağını söylüyor ([Zacks](https://www.zacks.com/stock/news/3038397/credo-q2-earnings-beat-estimates-on-ai-connectivity-demand)).
- **Karşıt görüş.** Credo'da tek müşteri gelirin yaklaşık yarısı ([Webull/Motley Fool](https://www.webull.com/news/16027404275770368)) ve brüt marj %67,6'dan %66 rehberine geriliyor. Sepetin üstünde tek müşteri riski var. Sunucu sepetiyle korelasyonu 0,81.

### Sunucu ve üretim hizmeti (DELL, CLS, PENG)

- **Talep ve finansman.** Dell üçüncü mali çeyrekte $60,2 milyar AI siparişi aldı, AI birikmiş siparişi $132,3 milyara çıktı ve mali 2027 gelir rehberini $202 milyara yükseltti ([Dell 8-K](https://www.sec.gov/Archives/edgar/data/0001571996/000157199626000050/exhibit991earnings8kq3fy27.htm); [Constellation Research](https://www.constellationr.com/insights/news/dell-delivers-blowout-q3-gains-operating-leverage)). Dell siparişleri müşterinin sermayeye, araziye ve elektriğe erişimine göre süzdüğünü söylüyor; finansman riski açıkça kabul ediliyor. Celestica 2027 için $40 milyar gelir ve $21,50 hisse başı kâr hedefliyor ([Celestica 8-K](https://www.sec.gov/Archives/edgar/data/0001030894/000103089426000049/cls-20260930prcondensedfs.htm); [Zacks](https://www.zacks.com/stock/news/3016291/)).
- **Arz.** Dell, AI sunucu talebinin 2027'de arzı daha da aşacağını söylüyor ([Crypto Briefing](https://cryptobriefing.com/dell-traditional-servers-235-growth-ai-demand/)).
- **Değerleme.** Sektörün en ucuz görünen sepeti: DELL \~11,1x, CLS \~9,2x (bizim hesap, rehbere göre). Düşük marjlı donanım işi olduğu için tarihsel olarak da düşük çarpan taşır.
- **Karşıt görüş.** Celestica 2026 serbest nakit akışı beklentisini $460 milyona indirdi ve iyi sonuca rağmen hisse düşmeye devam etti ([Finimize](https://finimize.com/content/cls-asset-snapshot)). Dell sonuç gününden önce %11,8 düşmüştü ([FourWeekMBA](https://fourweekmba.com/ai-dells-ai-backlog-hits-132-3b-revenue-beats-guide-by-12/)). PENG için bu aşamada ayrı kaynak açılmadı.

### Optik ağ (COHR, CIEN)

- **Talep ve finansman.** Ciena mali 2027'de en az %30 büyüme ve en az $8,3 milyar gelir bekliyor ([Fierce Network](https://www.fierce-network.com/broadband/cienas-biggest-problem-keeping-demand-its-optical-products)). Coherent'in mali 2027 ilk çeyrek geliri $2,37 milyar, yıllık %49,9 artış ([24/7 Wall St.](https://247wallst.com/investing/2026/11/27/coherent-jumps-12-as-optical-stocks-rebound-from-wednesdays-ai-selloff/)).
- **Arz.** İndiyum fosfit (InP) kapasitesi darboğaz. Coherent 6 inç InP kapasitesini iki katına çıkarmayı bir çeyrek öne çekti; CEO sipariş takviminin 2028'e uzandığını söyledi ([Wallstreetcn](https://wallstreetcn.com/articles/3771713)).
- **Döngü.** Orta: 800G ana ürün, 1.6T beklenenden hızlı büyüyor.
- **Karşıt görüş.** Optik hisseler 2026 boyunca tekrar tekrar %8-17'lik tek günlük düşüşler yaşadı. Lumentum bir ayda %38 düştü ve Marvell tarafından satın alınıyor ([24/7 Wall St.](https://247wallst.com/investing/2026/11/27/coherent-jumps-12-as-optical-stocks-rebound-from-wednesdays-ai-selloff/)). Ortak paketli optik (CPO) geçişinin kimin payını alacağı belirsiz.

### Elektrik, enerji, soğutma (VRT, BE, FPS, VICR, NVT)

- **Talep ve finansman.** Vertiv Q3'te organik siparişlerini yıllık %100'ün üzerinde artırdı, satışı $4,31 milyar ([Benzinga](https://www.benzinga.com/node/62664061)); 2026 rehberi $14,65 milyar ([FourWeekMBA](https://fourweekmba.com/ai-vertiv-lifts-2026-sales-guide-by-650m-as-its-orders-double/)). Bloom Energy'nin geliri %138 arttı ama çeyrekte serbest nakit akışı yaklaşık −$181 milyon ([Crypto Briefing](https://cryptobriefing.com/bloom-energy-revenue-soars-cash-flow-dips/)). Forgent'in siparişleri %308 artarak $867 milyona, birikmiş siparişi $1,98 milyara çıktı ([BriefGlance](https://briefglance.com/companies/forgent-power-solutions-inc/pulses/30057)).
- **Arz.** Siparişler hâlâ hızlanıyor, ama öncü göstergeler karışık: nVent'te organik sipariş artışı iki çeyrektir düşük çift hanede, satışlar %44 büyürken ([Finviz/Earnings Whispers](https://finviz.com/news/412747/nvent-beats-and-raises-again-but-lagging-orders-and-a-q4-slowdown-keep-the-bulls-on-the-defensive)). Vertiv sipariş verisini artık paylaşmayacağını duyurdu ([Singju Post](https://singjupost.com/?p=64906)); bundan sonra öncü gösterge görünürlüğü azalıyor.
- **Makro ve siyasi.** Bu sepete özgü yeni risk elektrik faturası siyaseti. Texas'ın seçilmiş valisi yeni veri merkezi izinlerini durdurma sözü verdi; SoftBank fazla gaz türbini rezervasyonlarını iptal edip $3,7 milyar zarar yazdı ([TIKR](https://www.tikr.com/blog/ge-vernova-just-dropped-18-in-a-month-on-data-center-fears-is-it-time-to-sell-or-load-up)).
- **Değerleme.** VRT \~23,8x 2026 rehberi, NVT \~20,3x, BE \~55,5x (bizim hesap). Kasım ortasında VRT için ileri F/K yaklaşık 35x olarak anılıyordu ([Webull/Motley Fool](https://www.webull.com/news/15900376123819008)); o tarihten beri fiyat düştü.
- **Karşıt görüş.** Boğa tarafı: düşüşün hiçbiri şirketlerin sipariş kaybından gelmedi, siyasi ve müşteri kaynaklı ([Trefis](https://www.trefis.com/articles/623883/vertiv-stock-at-200-is-the-power-trade-back/2026-11-10)). Ayı tarafı: 2026 ortasından beri 2027 için güç ve soğutma kapasitesinde fazla arz uyarısı var ([Motley Fool](https://fool.com/investing/2026/05/22/ai-data-center-stock-buy-oversupply-vrt/)).

### Bellek ve depolama (MU, SNDK, SIMO)

- **Talep ve finansman.** Micron mali 2026 4. çeyrekte $54,23 milyar gelir açıkladı, sonraki çeyrek rehberi $61,5 milyar ve yaklaşık %86 brüt marj ([Micron/Finviz](https://finviz.com/news/397277/micron-technology-inc-reports-record-fiscal-fourth-quarter-and-full-year-2026-results); [Zacks](https://www.zacks.com/stock/news/2998700/)). Mali 2027 sevkiyatlarının %75'inden fazlası taahhütlü ([AlphaSense](https://www.alpha-sense.com/earnings/mu/)).
- **Arz.** DRAM ve NAND ayrışıyor. TrendForce NAND kontrat fiyatlarının 2027 ilk çeyreğinden itibaren düşeceğini ve 2027'de bit çıktısının %25-30 artacağını öngörüyor; Çinli bulut şirketleri kurumsal SSD siparişlerini kesti ([The Register](https://www.theregister.com/a/5311116)). DRAM'de Kasım PC kontrat artışı daralıyor ([TrendForce](https://www.trendforce.com/research/download/RP261130EV)) ve TrendForce DRAM kontrat fiyatlarının 2027'nin son çeyreğinde düşmeye başlayacağını yazıyor ([HWBusters](https://hwbusters.com/?p=125392)).
- **Döngü.** Geç. %86 brüt marj ve \~4,7x yıllıklanmış F/K, klasik zirve-döngü görüntüsü: döngüsel hissede en düşük F/K çoğu zaman en yüksek kârla gelir.
- **Karşıt görüş.** Boğa tarafı: HBM'nin 2027'si büyük ölçüde 2026'dan yüksek fiyatlarla satıldı ([Herald](https://biz.heraldcorp.com/article/10890119)). Ayı tarafı: NAND fiyatları dönüyor ve SNDK Kasım başından bu yana yarıya indi ([Motley Fool](https://www.fool.com/investing/2026/11/25/why-sandisk-stock-just-dropped-again/)). Micron 17 Aralık'ta açıklama yapacak ([TIKR](https://www.tikr.com/blog/sandisks-ceo-calls-entering-nand-relatively-impossible-thats-his-answer-to-cracking-spot-prices)); sepetin en yakın olay riski bu.

### Neocloud (NBIS, DOCN)

- **Talep ve finansman.** İş modeli sözleşmeyi teminat gösterip borçla veri merkezi kurmak. Nebius CEO'su varlık teminatlı finansmanın ve borç piyasalarının geçici olarak kuruduğunu kabul etti, ama planlanan kapasite için yeterli fonları olduğunu söyledi ([Stocktwits](https://stocktwits.com/news-articles/markets/equity/nebius-ceo-admits-neocloud-financing-has-tightened-says-company-has-enough-to-build-its-gigawatt/cZUd80tRByG)).
- **Makro.** Faize en duyarlı sepet. Fed artırıyor; BofA Kasım anketinde yöneticilerin %38'i AI hiper ölçekli tahvillerini en olası kredi olayı kaynağı görüyor ([Paperjam](https://en.paperjam.lu/article/investors-cool-on-ai-but-keep-an-overall-faith-in-equities)). CoreWeave'in bazı tahvilleri Ekim ortasında %15-16 getiriyle işlem gördü ([RoboForex](https://roboforex.com/blog/analysis/neocloud-stocks-coreweave-debt/)).
- **Karşıt görüş.** Aralık'ta CoreWeave'in yeni borç ihracına güçlü talep geldi ve neocloud hisseleri bir haftada %20'den fazla toparlandı ([Stocktwits](https://stocktwits.com/news-articles/markets/equity/neocloud-stocks-emerge-from-bloodbath-in-december-have-ai-cloud-fears-eased/cN54ponR9rl)). Finansman kapısı kapanmadı, pahalılandı. DOCN için bu aşamada ayrı kaynak açılmadı.

### AI hesaplama ve özel çip (AVGO, CBRS)

- **Talep ve finansman.** Broadcom 9 Aralık'ta mali 2026 son çeyrek AI yarı iletken gelirini $22,3 milyar (+%245) açıkladı, sonraki çeyrek için $26,0 milyar bekliyor; yıllık serbest nakit akışı $45,3 milyar ([Broadcom 8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm)). Eylül'de mali 2027 için yaklaşık $115 milyarlık AI gelirinin tedarikini güvenceye aldığını söylemişti ([Zacks](https://www.zacks.com/stock/news/2984418/)). Cerebras Q3'te $210,8 milyon gelir (+%55), $26,1 milyar kalan performans yükümlülüğü ve 2027'de geliri üçe katlama hedefi açıkladı ([Finviz](https://finviz.com/news/422151/cerebras-systems-delivers-record-revenue-in-third-quarter-2026-raises-full-year-outlook); [Kalkine](https://kalkine.com.au/news/technology/how-did-cerebras-systems-nasdaqcbrs-lift-third-quarter-revenue-to-2108-million)).
- **Beta.** Sepet medyan betası 2,58, hiçbir pencerede 3'ü geçmiyor. AVGO tek başına 1,93.
- **Karşıt görüş.** Cerebras'ın Q3 serbest nakit çıkışı $839 milyon ve müşteri yoğunlaşması yüksek ([Finsee](https://finsee.ai/earnings/cbrs/2026/q3/en/)). Broadcom'da ise risk tersine: kalite yüksek ama beta hedefi için yetersiz.

### Yarı iletken ekipman ve paketleme (ASML, AMKR)

- **Talep ve arz.** ASML Q3'te €11,7 milyar rekor satış açıkladı ve 2027-2028 için planlanan arzın talebi tam karşılamayacağını söyledi; bazı müşteriler 2029-2030 siparişi vermek istiyor ([ASML 6-K](https://www.sec.gov/Archives/edgar/data/0000937966/000162828026065813/pressreleasefinancialresul.htm)). Amkor'un Q3 satışı yıllık düz kaldı ($1,99 milyar), Q4 rehberi beklentinin %2,8 altında ([StockStory](https://stockstory.org/stocks/nasdaq/amkr?partner=cloudquote)).
- **Beta.** 2,55, kapıdan geçmiyor. Bağlantı çipleriyle korelasyonu 0,81: çeşitlendirme de sağlamıyor.
- **Karşıt görüş.** ASML hikayesi güçlü ama hisse Q3 sonrası Nasdaq'ta düştü; iyi haberin fiyatta olduğu yorumu yapıldı ([investingLive](https://investinglive.com/stocks/asml-says-2027-and-2028-supply-will-fall-short-of-demand-as-q3-sales-hit-a-record/)).

### Büyük platformlar (AMZN, META, MELI)

- **Talep ve finansman.** AWS Q3'te %39 büyüdü, sözleşmeli birikmiş geliri $578 milyar; Amazon 2027'de 2026'daki \~$220 milyardan anlamlı ölçüde fazla harcayacak ([GeekWire](https://geekwire.com/2026/aws-growth-hits-39-its-fastest-in-nearly-five-years-as-amazon-misses-on-earnings/)). Amazon'un son 12 ay serbest nakit akışı −$42,4 milyar ([Constellation Research](https://www.constellationr.com/insights/news/aws-q3-revenue-growth-surges-39-capex-stings-amazons-cash-flow)). Meta Q3'te 2012'den beri ilk kez negatif serbest nakit akışı (−$2,1 milyar) açıkladı, faaliyet marjı %40'tan %20'ye indi ([Motley Fool](https://fool.com/investing/2026/10/28/mark-zuckerberg-meta-platforms-negative-fcf)). MercadoLibre geliri %45 büyüttü ama faaliyet marjı yıllık 350 baz puan düşerek %6,3'e indi ([Quartr](https://quartr.com/events/mercadolibre-inc-meli-q3-2026_3ePJ0Q3l)).
- **Beta.** 1,18. Bu sepet beta ≥3 portföyün betasını düşürür; düşüş bacağında betaya yakın gitti (−1 puan), üstün bir koruma sağlamadı.
- **Karşıt görüş.** Boğa: AWS 2027 ve 2028'de %40'ın üzerinde büyüme bekliyor. Ayı: S&P Global'e göre 2027'de Alphabet, Amazon ve Meta'nın serbest nakit akışı negatif kalacak.

### Yazılım ve siber (PLTR, NET, CRWD)

- **Talep.** Palantir Q3 geliri $2,313 milyar (+%96), ABD ticari geliri ilk kez kamu gelirini geçti ([GuruFocus](https://www.gurufocus.com/news/9164063)). Cloudflare %39 ile yaklaşık dört yılın en hızlı büyümesini açıkladı ([Cloudflare 8-K](https://www.sec.gov/Archives/edgar/data/0001477333/000147733326000060/q326exhibit991.htm)). CrowdStrike'ın ARR'ı %27 büyüdü, beşinci çeyrek üst üste hızlanma ([CrowdStrike 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000035/crwd-20261123xex991.htm)).
- **Makro.** Uzun vadeli nakit akışına dayanan yüksek çarpanlı hisseler faiz artışına duyarlı. Ama talep hiper ölçekli capex'ine bağlı değil; korelasyonun düşük olmasının nedeni bu.
- **Karşıt görüş.** S&P yazılım ve hizmetler endeksi 2026'da bir ara %25,5 geriledi, AI'ın yazılımı yiyeceği korkusuyla ([Market Traders Daily](https://markettradersdaily.substack.com/p/ai-disruption-jitters-return)). Bu üç hisse o korkudan ayrıştı ama çarpanları en yüksek seviyede (A1). CrowdStrike, Zscaler'ı yaklaşık $43,9 milyarlık hisse takasıyla alıyor; sulanma ve entegrasyon riski ekleniyor ([Quiver Quant](https://www.quiverquant.com/news/CrowdStrike+Reports+%241.58+Billion+Revenue+and+Agreement+to+Acquire+Zscaler)). Cloudflare'in GAAP brüt marjı %74,0'dan %71,2'ye indi ([TIKR](https://www.tikr.com/blog/cloudflare-ceo-sees-an-even-higher-gear-after-q3-revenue-jumps-39)).

### Sağlıkta AI (TEM)

Tempus Q3'te $411,5 milyon gelir (+%23) açıkladı ve 2026 rehberini $1,60-1,605 milyara yükseltti ([Quartr](https://quartr.com/events/tempus-ai-inc-tem-q3-2026_F3j4EVuw)). Veri gelirinin $22,1 milyonu ilişkili taraf Pathos AI'dan geliyor ([FourWeekMBA](https://fourweekmba.com/ai-tempus-lifts-2026-revenue-guide-to-1-6b-data-unit-up-33/)). Tek hisse olduğu için sektör ölçümü aslında hisse ölçümü. 10 Aralık'taki %12,4'lük düşüşün nedeni doğrulanamadı. Beta 2,38, kapıdan geçmiyor.

### Savunma ve kamu güvenliği (AXON)

Axon Q3'te $908,6 milyon gelir (+%27,8) ile beklentinin altında kaldı, 2026 rehberini federal drone teslimatlarındaki yaklaşık $130 milyonluk gecikme nedeniyle düşürdü ve hisse %18,4 düştü ([StockStory](https://stockstory.org/us/stocks/nasdaq/axon/news/earnings/axon-nasdaqaxon-reports-sales-below-analyst-estimates-in-q3-2026-earnings-stock-drops-184percent)). Yazılım ve hizmet geliri %43 büyüdü; sözleşmeli gelecek rezervasyonlar $15,8 milyar ([Quartr](https://quartr.com/events/axon-enterprise-inc-axon-q3-2026_3sK5dz5W)). Beta 1,31. Hedefe beta katkısı yok, çeşitlendirme katkısı var.

### Uzay (RKLB, ASTS, SPCX)

- **Talep ve finansman.** Rocket Lab Q3 geliri $267,8 milyon (+%73), birikmiş siparişi $3,57 milyar ([Pulse 2.0](https://pulse2.com/rocket-lab-record-q3-revenue-reaches-268-million-and-backlog-grows-to-3-57-billion/)). AST SpaceMobile'ın $3,2 milyar nakdi var ama 45 uydu hedefi 2026 sonundan 2027 ortasına kaydı ([Light Reading](https://lightreading.com/satellite/ast-spacemobile-d2d-satellite-launch-target-slips-again)). SpaceX 11 Kasım'da yaklaşık $1,90 trilyon değerle işlem gördü ([Dealroom](https://dealroom.co/charts/spacex-ipo)); S&P Global 2027'de $114,4 milyar negatif serbest nakit akışı modelliyor.
- **Takvim riski.** Neutron'un ilk uçuşu 2027'ye kaydı; bir kaynak Ekim 2027 diyor ([Advanced Television](https://www.advanced-television.com/2026/11/10/rocket-lab-posts-upbeat-q3-numbers/)).
- **Beta ve davranış.** Medyan beta 2,70 (yalnız bir pencerede 3'ü geçiyor). 10 ayda aşağı/beta 1,21: betasının ima ettiğinden fazla düşmüş. 10 ayda en sert düşüş %68. Aşama 1'in tespitini doğruluyor: uzay çeşitlendirici değil, beta kaynağı; üstelik bu beta asimetrik değil.

## 7B.3 Kurumların övdüğü ve kaçındığı sektörlerin testi

Kurum görüşleri A1'deki kurum matrisinden (GSAM, JPM Private Bank, PGIM, Neuberger Berman, UBS GWM ve diğerleri). "Fiyatlandı mı" sütunu sepetin 6 Ekim'den bu yana getirisini ve betanın ima ettiğine göre farkını gösteriyor.

| Sektör | Kim ne diyor | Hak ediyor mu (veri) | Karşıt görüş | Fiyatlandı mı | Karar | Kaynak |
| --- | --- | --- | --- | --- | --- | --- |
| Elektrik, şebeke, soğutma | GSAM seviyor; JPM Private Bank altyapı isimlerinin hayal kırıklığı yaratacağını düşünüyor | Evet: Vertiv siparişi %100+, Forgent siparişi %308+, rehberler yukarı | Siyasi izin riski, Vertiv sipariş verisini kesti, nVent siparişi satışın gerisinde, Bloom nakit yakıyor | Kısmen fiyattan çıktı: −%43,3, betaya göre −11 puan; VRT \~23,8x | Seçildi, orta tavan | A1 matrisi; 7B.2 kaynakları |
| Optik | GSAM seviyor | Evet: Ciena 2027 ≥%30, Coherent +%50, InP darboğazı | CPO geçişi, aşırı oynaklık, Lumentum bir ayda −%38 | Kısmen: −%38,5, betaya göre −5 puan (altyapıda en iyi) | Seçildi; altyapı içinde en düşük korelasyon | A1; Ciena, Coherent |
| Hiper ölçekliler / platformlar | Kurumların çoğu AI kazananı olarak görüyor | Gelirde evet (AWS +%39), nakitte hayır (Meta ve Amazon negatif serbest nakit akışı) | S&P Global 2027'de yalnız Microsoft'u pozitif nakitte görüyor; FMS'te hiper ölçekli tahvili kredi riski | Az: −%12,6, betaya göre −1 puan | Beta ≥3 portföyde seçilmedi; kitap uyumlu portföyde çapa olabilir | A1; Amazon, Meta, S&P Global |
| AI benimseyenler (yazılım) | Neuberger seviyor | Evet: PLTR +%96, NET hızlanıyor, CRWD ARR hızlanıyor | Çarpan zirvede, yazılımı AI'ın yiyeceği korkusu, CRWD–Zscaler sulanması | Büyük ölçüde fiyatta: 10 ayda +%87, 6 Ekim'den −%8 | Seçildi, ama asimetri dengeleyicisi olarak düşük tavan | A1; şirket açıklamaları |
| Bellek | PGIM seviyor; GSAM azalttı; UBS GWM fiyat artışına bağlı darboğaz kazananlarına temkinli; Neuberger yoğunlaşmanın çözüleceğini bekliyor | DRAM/HBM için bugün evet; NAND için hayır | NAND fiyatları 2027 Q1'den düşüyor; DRAM zirvesi 2027; zirve marj | Fiyattan çıkıyor: −%47,0, betaya göre −12 puan; SNDK Kasım'dan beri yarıya indi | DRAM/HBM ağırlıklı küçük tavan; NAND en fazla %5 | A1; Micron, TrendForce |
| Kaçınılan: neocloud ve kaldıraçlı kapasite | UBS GWM kaçınıyor | Kaçınmak haklı: Nebius borç piyasasının kuruduğunu kabul etti, Fed artırıyor | CoreWeave'in son borç ihracına güçlü talep, Aralık'ta %20+ toparlanma | −%53,5, betaya göre −14 puan | Seçilmedi; yalnız Güçlü aday | A1; Stocktwits |
| Kaçınılan: yarı iletken yoğunlaşması | Neuberger çözülme bekliyor; BofA: en kalabalık işlem Temmuz'da %82'den Kasım'da %39'a indi, teknoloji fazla ağırlığı %37'den %12'ye | Çözülme başladı | Kalabalığın boşalması bir sonraki yükselişin yakıtı da olabilir (bizim yorum) | SMH 6 Ekim'den −%34,6 | Altyapı sepetlerine tema tavanı şart | A1; [Benzinga](https://www.benzinga.com/node/63390257), [Crypto Briefing](https://cryptobriefing.com/bofa-fund-managers-cut-tech-allocation/) |

**Sonuç.** Kurumların övdüğü beş sektörün üçü (güç, optik, yazılım) veride hak ediyor. Bellekte övgü DRAM için geçerli, NAND için değil. Hiper ölçeklilerde övgü gelire bakıyor, nakde bakmıyor. Kaçınılan neocloud'da kurumlar haklı. En önemli tespit kalabalık tarafında: yarı iletken kalabalığı çözülüyor. Bu, altyapı sepetlerinin son 3 ayda betalarının ima ettiğinden fazla kaybetmesini açıklıyor ve henüz bittiğine dair kanıt yok.

## 7B.4 Sıralama ve hedef ağırlıklar (revize)

Enes aralık yerine tek ağırlık istedi. Ağırlıklar Aşama 1'deki ortak görüşlerimize bağlandı: darboğaz ve fiyatlama gücü kanıtı olan halka ağırlık kazanır, dış finansmana ya da müşterisinin borcuna bağımlı halka ağırlık kaybeder, platformlar düşüş dengeleyicisi olarak küçük tutulur. Yazılım ve bellek Enes'in kararıyla portföy dışında.

**Yöntem.** Ağırlık = 7B puanı × görüş katsayısı; sonra 100'e oranlanıp tam sayıya yuvarlandı. Puanlar betaya dayanmadığı için ilk sürümle aynı.

| Alt sektör | Puan /30 | Görüş katsayısı | Katsayının gerekçesi | Hedef ağırlık | Kaynak |
| --- | --- | --- | --- | --- | --- |
| Bağlantı çipleri | 21 | ×1,25 | Darboğaz: SiTime wafer kısıtının 2027 boyunca süreceğini söylüyor; şirketlerin kendi nakdi güçlü | **%20** | [Zacks](https://www.zacks.com/stock/news/3024815/); 7B.2 |
| Optik ağ | 21 | ×1,25 | Darboğaz: Ciena'da talep arzı belirgin aşıyor, birikmiş sipariş $8,5 milyar; Coherent'te InP kapasitesi kısıtlı | **%20** | [Nasdaq/MarketBeat](https://www.nasdaq.com/articles/3-ai-optical-networking-stocks-positioned-data-center-buildout); 7B.2 |
| Elektrik, enerji, soğutma | 18 | ×1,25 | Darboğaz: veri merkezi kurucuları için baskın sorun güce erişim; Vertiv kapasiteyi büyütüyor (BAE tesisi, 8 Aralık) | **%18** | [Nasdaq/Motley Fool](https://nasdaq.com/articles/vertiv-just-made-26-billion-bet-solve-ai-data-centers-biggest-bottleneck), [Finviz](https://finviz.com/news/431171/vertiv-expands-uae-power-manufacturing-capacity-to-support-growing-ai-and-digital-infrastructure-demand) |
| AI hesaplama ve özel çip | 20 | ×1,0 | AVGO büyümeyi kendi nakdiyle finanse ediyor (yıllık $45,3 milyar serbest nakit, yeni $20 milyar geri alım), ama üretimi dışarıda, darboğazın sahibi değil. CBRS'in finansmanı zayıf: sepet AVGO ağırlıklı | **%16** | [Broadcom 8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm), [24/7 Wall St.](https://247wallst.com/cards/broadcom-q4-2026-earnings-avgo-01m9eatbdnfhg3p5wkzy45xhkr) |
| Sunucu ve üretim hizmeti | 23 | ×0,85 | Puanı en yüksek ama montajcı: ince marj, fiyatlama gücü bileşen üreticisinde. Finansman riski müşteride (Dell siparişleri sermayeye erişime göre süzüyor); Celestica nakit akışı beklentisini düşürdü | **%15** | 7B.2 (Dell 8-K, Finimize) |
| Büyük platformlar | 17 | ×0,8 | A1'in düşüş ayağı adayı, altyapıyla korelasyonu 0,18–0,59. Ama AI harcamasını borçla yapıyorlar, nakit akışı negatife döndü | **%11** | 7B.2 (Amazon, Meta, S&P Global) |
| **Toplam** |  |  |  | **%100** | hesap |

**Seçilmeyenler.** Hedef ağırlık sıfır. Bir hisse A3'te "Güçlü aday" çıkarsa girebileceği en yüksek ağırlık: yarı iletken ekipman %5 (ASML darboğazı tezimize uyuyor ama bağlantı çipleriyle korelasyonu 0,81), uzay %5 (A1: çeşitlendirici değil, beta kaynağı), savunma %3, sağlıkta AI %3, neocloud %0 (A1 ve Enes'in NBIS satışıyla aynı gerekçe: dış finansman). Yazılım ve bellek %0 (Enes kararı). Böyle bir hisse girerse payı seçili altı sektörden oranlı olarak düşülür.

**Bu karışımın ölçümü (sepetlerle, kendi hesabımız).**

| Ölçü | Hedef karışım | İlk sürüm (yazılım + bellek dahil) | Kaynak |
| --- | --- | --- | --- |
| Medyan beta (6 pencere) | 3,14 (5/6 pencerede ≥3) | 3,40 | UW, hesap |
| 10 ay yukarı/beta · aşağı/beta · asimetri | 0,93 · 0,83 · 1,12 | 1,01 · 0,74 · 1,36 | UW, hesap |
| 3 ay asimetri | 0,82 | 0,78 | UW, hesap |
| Yükseliş bacağı (30 Mart – 6 Ekim) | +%90,8; betaya göre +17,7 puan | +%150,2; +71 puan | UW, hesap |
| Düşüş bacağı (6 Ekim – 10 Aralık) | −%38,3; betaya göre −7,8 puan | −%41,8; −8,8 puan | UW, hesap |
| 10 ayda en sert düşüş | −%45,9 | −%47,0 | UW, hesap |

Yazılım ve belleği çıkarmanın bedeli açık: 10 aylık asimetri 1,36'dan 1,12'ye, yükseliş bacağındaki fazla getiri +71 puandan +18 puana iniyor. Karşılığında döngü zirvesi ve çarpan normalleşmesi riskleri çıkıyor, düşüş bacağı bir puan iyileşiyor. Beta sınırı olmasa da bu karışımda beta kendiliğinden 3 civarında.

**Mutlak kayıp.** Beta 3,14 ile endeks %10 düşerse portföy kabaca %31 düşer. A1'in ayı senaryosunda (S&P \~5.700, yaklaşık −%19) beta hesabı yaklaşık −%60 eder.

**A4'te nasıl kullanılacak.** Bu ağırlıklar sektör hedefi olarak sabit tutulacak; simülasyon yalnız sektör içindeki hisse ağırlıklarını değiştirecek. Tema alt sektör olarak tanımlandı (Enes onayladı). Bağlantı ile sunucu birlikte %35 ve sepet korelasyonları 0,81; A4'teki korelasyon kuralı hisse çiftleri düzeyinde uygulanacak, gerekirse bu iki sektörde birbirine en az bağlı hisseler seçilecek.

## Öz denetim

**En zayıf varsayım: 10 aylık asimetrinin tekrarlanacağı.** Sepet seçimi büyük ölçüde 10 aylık pencereye dayanıyor ve bu pencerenin çoğu AI altyapısı için boğa piyasası. Son 3 ayda aynı sepetlerde asimetri tersine döndü. Hangisinin kalıcı rejim olduğunu bilmiyoruz. Karşı argüman: yarı iletken kalabalığı %82'den %39'a inerken yaşanan zorunlu çıkış, 3 aylık veriyi aşırı kötü gösteriyor olabilir; kalabalık boşaldıkça 10 aylık davranış geri gelebilir. Bunu test edecek veri henüz yok.

**Diğer zayıf noktalar.**

- **Küçük sepetler.** 2-5 hisselik eşit ağırlıklı sepetler sektörü değil, o hisseleri ölçüyor. TEM ve AXON tek hisse.
- **Haftalık örnek kısa.** 10 ay yaklaşık 42 hafta, 3 ay 13 hafta. 3 aylık yakalama oranları gürültülü.
- **Günlük ve haftalık beta farkı.** Optikte 3,43'e karşı 2,38, elektrikte 3,32'ye karşı 2,53, bağlantıda 3,92'ye karşı 3,53. Beta ≥3 iddiası günlük veride daha güçlü. A4'te haftalık beta da ayrı şart olarak izlenmeli.
- **Değerleme çapısız.** Alt sektörlerin kendi 5-10 yıllık ortalamalarıyla kıyas yapılamadı; F/K'lar şirket rehberinden bizim hesabımız. Bellekte düşük F/K'nın zirve kârdan geldiği ayrıca uyarı gerektiriyor.
- **Revizyon yönü dolaylı.** Konsensüs tahmin revizyonu yerine şirket rehberi değişikliği kullanıldı.
- **Puanlar yargı.** Sıralama tablosundaki puanlar veriden türetilmiş yargılar; başka bir analist aynı veriden farklı puan verebilir. Toplamlar arası 1-2 puanlık farklar anlamlı değil.
- **Kurum görüşleri A1'den.** Bu aşamada kurum raporları yeniden açılmadı.

**Karşı argüman testi (uzlaşıya karşı).** Uzlaşı: "AI altyapısı talebi 2027'de de sürecek, düşüş alım fırsatı." Karşı argüman: talep sürse bile finansmanı nakitten borca kayıyor ve Fed artırıyor; bu durumda talep değil, talebi ödeyecek paranın maliyeti fiyatlanır. Test: S&P Global'in 2027 negatif nakit akışı tahmini, Meta'nın ilk negatif çeyreği, Nebius'un borç piyasası itirafı karşı argümanı destekliyor; Dell, Vertiv, Ciena, Micron rehberleri ise talebin sürdüğünü destekliyor. Sonuç: iki taraf da veride karşılık buluyor. Bu yüzden seçimde finansman sağlamlığı ayrı ölçüt olarak ağır bastı ve neocloud dışarıda kaldı.

## Doğrulama döngüsü: 5 rakam

| # | Rakam | Birinci kaynak | İkinci kaynak | Durum |
| --- | --- | --- | --- | --- |
| 1 | Dell AI birikmiş siparişi $132,3 milyar, çeyrek siparişi $60,2 milyar | [Dell 8-K](https://www.sec.gov/Archives/edgar/data/0001571996/000157199626000050/exhibit991earnings8kq3fy27.htm) | [Constellation Research](https://www.constellationr.com/insights/news/dell-delivers-blowout-q3-gains-operating-leverage), [Next Platform](https://www.nextplatform.com/a/5312184) | Doğrulandı |
| 2 | Broadcom son çeyrek AI geliri $22,3 milyar, sonraki çeyrek rehberi $26,0 milyar | [Broadcom 8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm) | Bulunamadı (açıklama 9 Aralık) | Tek birincil kaynak (SEC); ikinci bağımsız kaynak yok |
| 3 | BofA Kasım anketi: yarı iletken en kalabalık işlem %39 (Temmuz %82), teknoloji fazla ağırlığı %12 (Ekim %37) | [Benzinga](https://www.benzinga.com/node/63390257) | [Crypto Briefing](https://cryptobriefing.com/bofa-fund-managers-cut-tech-allocation/) | Doğrulandı (anketin kendisi açılmadı) |
| 4 | Vertiv Q3 satış $4,313 milyar, organik sipariş %100+ | [Benzinga](https://www.benzinga.com/node/62664061) | [24/7 Wall St.](https://247wallst.com/cards/vertiv-q3-2026-earnings-vrt-01m60zybj74azc2wscfpvp2ym4), [Singju Post çağrı metni](https://singjupost.com/?p=64906) | Doğrulandı |
| 5 | Elektrik/soğutma sepeti 6 Ekim – 10 Aralık −%43,3, SPY −%9,7 | UW kapanışlarından sepet hesabı | Bağımsız yeniden hesap: SPY 779,09 → 703,50 = −%9,70; beş hissenin al-tut getirilerinin ortalaması −%43,4 (VRT −32,7, BE −39,0, FPS −49,1, VICR −58,9, NVT −37,2) | Doğrulandı (0,1 puan fark günlük yeniden dengelemeden) |

## Eksikler

- **Değerleme tarihçesi.** Alt sektörlerin kendi 5-10 yıllık F/K ya da EV/satış ortalamaları bulunamadı. Elimizde yalnız üst düzey veri var: S&P 500 yarı iletken endeksinin ileri F/K'sı 30 Ekim'de 14,7x'e inmişti, bir yıl önce yaklaşık 33x ([Benzinga](https://www.benzinga.com/node/62779160)); bilgi teknolojisi sektörünün ileri F/K'sı 5 Kasım'da 17,3x ile Mart 2020'den beri en düşük, 25 yıllık ortalama 20,0x ([FactSet](https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_110626.pdf)).
- **Konsensüs revizyonları.** Hisse ve alt sektör bazında 90 günlük EPS revizyonu (FactSet, LSEG) erişilemedi; yön şirket rehberinden türetildi. FactSet sektör düzeyinde 2027 revizyonlarını yalnız grafikte veriyor.
- **Kalabalık.** Yalnız yarı iletken ve teknoloji için BofA verisi var. Güç, optik, yazılım için konumlanma verisi yok. Aralık anketi henüz yayımlanmadı.
- **DATA.** Kod Unusual Whales'te karşılıksız; şirket doğrulanamadı.
- **HPSA.** Hammond Power Solutions, Toronto'da işlem görüyor; Unusual Whales'te ABD kotasyonu yok. Dışarıda.
- **Hisse bazında kaynak açılmayanlar.** PENG, DOCN, NBIS (son çeyrek), VICR, SIMO, SMTC (son çeyrek) bu aşamada ayrıca araştırılmadı; A3'te açılacak.
- **10 Aralık satışının nedeni** doğrulanamadı (A1'den devreden eksik). TEM'in aynı günkü −%12,4'ünün nedeni de belirsiz.
- **Likidite.** Unusual Whales günlük verisinde hisse işlem hacmi yok; ortalama günlük dolar hacmi A3'te ayrı çekilecek.
- **Olay takvimi.** Micron 17 Aralık'ta açıklayacak; bellek sepetinin puanı bu sonuçla değişebilir.

## Aşama 3'e devir özeti

Revize A2 altı alt sektörün hedef ağırlığını koydu: bağlantı çipleri %20, optik %20, elektrik/soğutma %18, AI hesaplama %16 (AVGO ağırlıklı), sunucu ve üretim hizmeti %15, büyük platformlar %11. Beta şartı yok; yazılım ve bellek portföy dışı. Seçilmeyen sektörden hisse yalnız Güçlü aday olarak ve tek sayılık tavanla girebilir: ekipman %5, uzay %5, savunma %3, sağlıkta AI %3, neocloud %0. Bu, Enes'in RKLB ve DOCN'unu doğrudan ilgilendiriyor; CBRS seçili sektörde ama finansmanı zayıf. A3'te derin analiz 19 hisseye yapılacak: DELL, CLS, PENG, ALAB, CRDO, SITM, SMTC, COHR, CIEN, AVGO, CBRS, VRT, BE, FPS, VICR, NVT, AMZN, META, MELI; ayrıca Güçlü aday kontrolü için ASML, AXON, RKLB ve DOCN hızlı karnesi. A3'te test edilecek üç şey: son 3 aydaki aşağı/beta oranı, finansman (müşteri yoğunlaşması, negatif serbest nakit akışı, borç vadesi) ve hayatta kalma testi.

## Kaynaklar

Veri: Unusual Whales (günlük kapanışlar, 2 Ekim 2025 – 10 Aralık 2026; şirket kaydı: FPS, SPCX, CBRS). Hesaplar kendi Python kodumuzla.

**Şirket başvuruları ve açıklamaları**

- [Broadcom 8-K, mali 2026 4. çeyrek](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm)
- [Dell 8-K, mali 2027 3. çeyrek](https://www.sec.gov/Archives/edgar/data/0001571996/000157199626000050/exhibit991earnings8kq3fy27.htm)
- [Celestica 8-K, Q3 2026](https://www.sec.gov/Archives/edgar/data/0001030894/000103089426000049/cls-20260930prcondensedfs.htm)
- [ASML 6-K, Q3 2026](https://www.sec.gov/Archives/edgar/data/0000937966/000162828026065813/pressreleasefinancialresul.htm)
- [CrowdStrike 8-K, mali 2027 3. çeyrek](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000035/crwd-20261123xex991.htm)
- [Cloudflare 8-K, Q3 2026](https://www.sec.gov/Archives/edgar/data/0001477333/000147733326000060/q326exhibit991.htm)
- [Credo, mali 2027 2. çeyrek](https://finviz.com/news/428808/credo-technology-group-holding-ltd-reports-second-quarter-of-fiscal-year-2027-financial-results)
- [Astera Labs, Q3 2026](https://finviz.com/news/414695/astera-labs-reports-third-quarter-2026-financial-results)
- [Micron, mali 2026 4. çeyrek](https://finviz.com/news/397277/micron-technology-inc-reports-record-fiscal-fourth-quarter-and-full-year-2026-results)
- [Cerebras, Q3 2026](https://finviz.com/news/422151/cerebras-systems-delivers-record-revenue-in-third-quarter-2026-raises-full-year-outlook)
- [Tempus, Q3 2026](https://quartr.com/events/tempus-ai-inc-tem-q3-2026_F3j4EVuw) · [Axon, Q3 2026](https://quartr.com/events/axon-enterprise-inc-axon-q3-2026_3sK5dz5W) · [MercadoLibre, Q3 2026](https://quartr.com/events/mercadolibre-inc-meli-q3-2026_3ePJ0Q3l)

**Piyasa ve sektör verisi**

- [FactSet Earnings Insight, 4 Aralık 2026](https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_120426.pdf) ve [6 Kasım 2026](https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_110626.pdf)
- BofA Kasım fon yöneticisi anketi: [Benzinga](https://www.benzinga.com/node/63390257), [Crypto Briefing](https://cryptobriefing.com/bofa-fund-managers-cut-tech-allocation/), [Paperjam](https://en.paperjam.lu/article/investors-cool-on-ai-but-keep-an-overall-faith-in-equities)
- TrendForce: [DRAM kontrat fiyatı, Kasım 2026](https://www.trendforce.com/research/download/RP261130EV); NAND 2027 görünümü: [The Register](https://www.theregister.com/a/5311116), [iConnect007](https://iconnect007.com/article/152454/nand-flash-prices-to-fall-in-2027-on-chinese-csp-order-cuts/152451/aep)
- Hiper ölçekli capex: [Crypto Briefing / Stifel](https://cryptobriefing.com/stifel-hyperscaler-capex-1-1-trillion-2027/); S&P Global 2027 nakit akışı tablosu: [Webull / Motley Fool](https://www.webull.com/news/15531008397992960)
- Güç sektörü siyasi risk: [TIKR](https://www.tikr.com/blog/ge-vernova-just-dropped-18-in-a-month-on-data-center-fears-is-it-time-to-sell-or-load-up), [Trefis](https://www.trefis.com/articles/623883/vertiv-stock-at-200-is-the-power-trade-back/2026-11-10)
- Neocloud finansmanı: [Stocktwits, Nebius](https://stocktwits.com/news-articles/markets/equity/nebius-ceo-admits-neocloud-financing-has-tightened-says-company-has-enough-to-build-its-gigawatt/cZUd80tRByG), [Stocktwits, Aralık toparlanması](https://stocktwits.com/news-articles/markets/equity/neocloud-stocks-emerge-from-bloodbath-in-december-have-ai-cloud-fears-eased/cN54ponR9rl), [RoboForex](https://roboforex.com/blog/analysis/neocloud-stocks-coreweave-debt/)
- Uzay: [Dealroom](https://dealroom.co/charts/spacex-ipo), [Light Reading](https://lightreading.com/satellite/ast-spacemobile-d2d-satellite-launch-target-slips-again), [Pulse 2.0](https://pulse2.com/rocket-lab-record-q3-revenue-reaches-268-million-and-backlog-grows-to-3-57-billion/)

Alt sektör bölümlerindeki diğer bağlantılar (Zacks, Motley Fool, 24/7 Wall St., Quartr, FourWeekMBA ve diğerleri) metin içinde verildi. Kurum görüşlerinin kaynakları A1 sekmesinde.
