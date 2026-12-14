# 07 · İzleme listesi: kurumlar, rakip hisseler, X hesapları

Enes 11.12.2026 16:09: yalnız portföy hisselerine değil, aynı sektördeki diğer hisselere, kurumsal raporlara ve X'teki yakın ve karşıt görüşlere de bakılır. Bu liste veriyle büyür; yeni bir isim eklendiğinde günlüğe yazılır.

## A. Kurumsal raporlar

**Makro ve strateji (Aşama 1 matrisi):** GSAM, Goldman Sachs Research, JPM Private Bank, JPMAM, PGIM, EFG, HSBC, Santander, Morgan Stanley, UBS GWM ve UBS IB, DWS, BlackRock BII, BofA (Hartnett dahil), ING, ABN AMRO, Neuberger Berman, Barclays, Deutsche Bank, Columbia Threadneedle, Invesco, Citi, FactSet Earnings Insight.

**Sektör ve hisse notları** (yukarıdaki makro kurumların sektör ve hisse yayınları da dahil, Enes 12.12 21:46): Portföy hisseleri ve aşağıdaki rakipler için analist not ve hedef fiyat değişiklikleri (Unusual Whales `get_analyst_ratings`, haber ajansları, şirket konferansları), açığa satıcı raporları, sektör araştırması (TrendForce, Dell'Oro, LightCounting, SemiAnalysis özetleri, S&P Global, BofA fon yöneticisi anketi).

Her rapor için: ne diyor (tek cümle) → hangi tezimizle ilgili → destekliyor / karşı → kurumun 2026 isabeti (01'deki isabet tablosu) → karar.

## B. Sektör rakipleri ve talep göstergeleri

| Sektör (bizim hisse) | Rakip / emsal hisseler | Neden izlenir |
|---|---|---|
| Bağlantı (SITM, ALAB) | CRDO, MRVL, SMTC, AVGO (ağ çipleri) | Bilançoları sektör talebini ve fiyatlama gücünü erkenden gösterir |
| Optik (COHR, CIEN) | LITE, AAOI, FN, MRVL (DSP), Innolight, Eoptolink | 800G/1.6T talebi, InP kapasitesi, CPO geçişi |
| Elektrik/soğutma (VRT, NVT) | ETN, GEV, PWR, BE, FPS, VICR, MOD, Schneider, ABB | Siparişler, birikmiş sipariş, izin siyaseti, fazla kapasite uyarısı |
| AI hesaplama (AVGO) | NVDA, AMD, CBRS, MRVL (özel çip), GOOGL (TPU), TSM | Özel çip ile GPU payı, TSMC aylık satışları |
| Sunucu (DELL) | SMCI, HPE, CLS, PENG, Foxconn, Quanta | AI sunucu marjı, müşteri finansmanı |
| Platform (AMZN) | MSFT, GOOGL, META, ORCL, MELI | Capex rehberi = bütün portföyün talep kaynağı |
| Uzay (RKLB) | SPCX, ASTS, PL | Fırlatma takvimi, finansman |
| Kredi göstergesi | CoreWeave (CRWV) tahvilleri, NBIS, HY primi (BAMLH0A0HYM2) | Ayı senaryosunun erken uyarısı |

Rakip bir hisse bizimkinden açıkça daha iyi görünürse (senaryo uygunluk + temel + asimetri) değişim önerisi yapılır; kural: aday mevcut hisseden açıkça daha iyi değilse öneri yok.

## C. X hesapları ve arama (10 günde bir)

**Yakın görüş / temel analiz:** StockSavvyShay, aleabitoreddit, Venu_7_, DSAkdag, wallstengine, zephyr_z9 (invest/X_TAKIP.md listesi).

**Karşıt görüş:** her portföy hissesi için `$TICKER` aramasında ayı tezleri, açığa satıcı paylaşımları, "overvalued", "short", "bubble", "capex cut" gibi ifadeler; görüntülenmesi takipçisine göre yüksek olanlar öncelikli.

**Kapsam (Enes 11.12 16:48):** makro, kurumlar, sektörler (portföy içi ve dışı), hisseler ve rakipler, yeni fırsatlar, erken uyarılar; ayrıntılı liste `gorevler.md` "X taraması listesi". Hesapların isabeti `veri/x_hesap_karnesi.csv`'de tutulur; liste isabete göre büyür ya da küçülür.

**Araç:** önce `invest/x_api` (twitterapi.io, kural 196), yoksa Apify (kural 192). Kredi bütçesine uyulur (kural 206-C). Hiçbir X hesabına giriş yapılmaz.

## D. Kör nokta kaynakları (sistem v2, 20 §8; işe yarayan yeni kaynak türleri buraya eklenir)
- Asya: DigiTimes, TrendForce, Nikkei Asia, Kore ekonomi basını (İngilizce), Çin sektör yayınları (çeviri)
- Resmî kayıtlar: FERC, eyalet enerji komisyonları, ERCOT/PJM, FCC, USAspending, ABD ithalat/ihracat, imar/izin kayıtları
- İş ilanları: şirket kariyer sayfaları
