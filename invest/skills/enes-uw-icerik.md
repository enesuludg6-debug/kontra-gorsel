---
name: enes-uw-icerik
description: Enes'in X hesabında Unusual Whales bağlayıcısı verisinden (karanlık havuz, GEX, piyasa akışı, max pain, bilanço beklenen hareket, içeriden işlem, açığa satış, sezonsallık, analist notu) tweet içeriği üretilirken kullanılır (kural 142).
---
# KURAL 142 — UNUSUAL WHALES İÇERİK PAKETİ (Enes 01.12 08:33)
Günde EN AZ 2 UW içerik tweeti (biri karanlık havuz), üst sınır yok; AKIS (opsiyon akışı) bunlardan ayrı sayılır. Her biri kart ZORUNLU (kart4, tema_sec), rakamlar arama_ozet.md'ye, kaynak satırı "Unusual Whales verisi". Saatte en çok 2 tweet (139). Hacim = yeni pozisyon DENMEZ (OI ertesi gün teyit).

| # | Format | Araç | Ne zaman (TSİ) | Tweet açısı |
|---|---|---|---|---|
| 1 | KARANLIK HAVUZ BLOĞU (her gün) | get_dark_pool_trades (+ volume_price_group) | 11:00-13:00 (dünkü seans) ya da 23:00 sonrası (bugün) | Hangi hissede, hangi fiyattan, kaç milyon dolarlık blok; fiyat şimdi bloğun üstünde mi altında; blok fiyatı destek/direnç olarak izlenir |
| 2 | GAMMA SEVİYELERİ SPY/QQQ (hafta içi) | get_gex_levels, get_gex_heatmap | 16:30-17:15 (açılış öncesi) | Bugün fiyatı çeken/iten seviye; pozitif gamma = dar bant, negatif = sert hareket |
| 3 | PİYASA AKIŞI (hafta içi) | get_market_tide_chart, get_market_sector_tide | 20:00-21:30 (seans ortası) | Call ve put primi gün içinde hangi yöne akıyor; endeks fiyatıyla uyumlu mu ayrışıyor mu |
| 4 | MAX PAIN (Perşembe/Cuma) | get_max_pain | Perşembe 22:00 / Cuma 16:30 | Haftalık vade için max pain seviyesi ve fiyata uzaklığı (SPY, QQQ, NVDA, TSLA) |
| 5 | BİLANÇO BEKLENTİ vs GEÇMİŞ (bilanço olan gün) | get_atm_chains / get_implied_volatility_term_structure + get_earnings_history | bilanço günü 16:00-18:00 | Opsiyon %X hareket fiyatlıyor, son 8 bilançoda ortalama hareket %Y; fark ne söylüyor |
| 6 | İÇERİDEN İŞLEM (haftada 2) | get_insider_transactions, get_insider_ticker_flow | Salı/Cuma 13:00 | YZ/çip hissesinde yönetici alımı/satışı, büyüklük, fiyat |
| 7 | AÇIĞA SATIŞ (haftada 1) | get_short_screener, get_short_data_by_ticker | Çarşamba 14:00 | Açığa satış oranı en yüksek/en hızlı artan YZ hisseleri |
| 8 | SEZONSALLIK (ay başı + ilk hafta) | get_market_seasonality, get_average_return_per_month_by_ticker | ayın 1-3'ü 11:00 | Bu ay tarihsel olarak endeks/hisse nasıl gidiyor (kaç yılda kaç pozitif) |
| 9 | ANALİST NOTU (günde 0-1) | get_analyst_ratings | 15:00-16:30 | Bugünün önemli not/hedef değişikliği + bizim veriyle doğru mu |
| 10 | OI DEĞİŞİMİ (ertesi sabah teyit) | get_open_interest_changes | 10:30-12:00 | Dünkü büyük akış ertesi sabah açık pozisyona dönüştü mü (önceki AKIS tweetine alıntı adayı) |
| 11 | SEKTÖR/ETF AKIŞI (haftada 2) | get_market_etf_tide, get_market_sector_etfs | Pazartesi/Perşembe 21:00 | Para hangi sektör ETF'ine giriyor/çıkıyor |
| 12 | TAHMİN PİYASASI (Fed/olay haftası) | get_prediction_market | olay öncesi 1-2 gün | "Piyasa X'e %Y olasılık veriyor"; bahis/kumar dili yok |

## KURAL 142-B KARANLIK HAVUZ: YALNIZ EN DİKKAT ÇEKEN BLOK (Enes 01.12 08:35)
Sıradan blok ATILMAZ. Aday bloklar `get_dark_pool_trades` (dünkü/bugünkü seans, min_premium ile büyükten küçüğe) ile toplanır, her biri 0-10 DİKKAT PUANI alır, en yüksek olan (≥6) tweet olur; ≥6 yoksa o gün karanlık havuz tweeti yok, yerine başka UW formatı.
- Büyüklük (0-3): prim ≥ 1 mr $ = 3, ≥ 250 mn $ = 2, ≥ 50 mn $ = 1.
- Hisseye göre olağandışılık (0-3): blok hacmi o hissenin günlük ortalama hacminin ≥ %10'u = 3, ≥ %5 = 2, ≥ %2 = 1 (ortalama hacim fiyat.py/Yahoo).
- Fiyat ayrışması (0-2): blok fiyatı son fiyattan ≥ %2 uzakta (üstünde ya da altında) ya da 50/200 gün ortalamasına, 52h dibine/tepesine %1 içinde = 2; kendi destek/direnç seviyemizle çakışıyor = 1.
- Tekrar ve tanınırlık (0-2): aynı fiyata 3+ blok (kümelenme) = 1; okurun bildiği YZ/çip/uzay hissesi ya da o gün haberi olan hisse = 1.
- Endeks ETF'leri (SPY/QQQ/IWM) yalnız ≥ 2 mr $ ve olağandışı fiyattaysa; rutin ETF blokları elenir.
- Tweet ilk satırı en çarpıcı rakamla başlar (ör. "$NVDA'da tek seferde 1,2 milyar dolarlık blok"), sonra fiyat seviyesi ve bizim yorum. Kart: blok fiyatı fiyat grafiği üstünde yatay çizgi (stil_cizim.py --seviye) ya da kart4 kiyas.
- Aynı mantık diğer formatlara da uygulanır: o formatın EN olağandışı tek bulgusu, sıradan veri tweet olmaz.

HARİÇ (DEĞİŞMEZ kural, siyaset yok): get_politics_flow, get_recent_congress_trades, get_trump_activity, get_midterms_ratings -> tweet konusu YAPILMAZ.
Seçim: o gün hangi formatta en olağandışı rakam varsa o (ör. blok prim > 50 mn $, GEX seviyesi fiyata %1 içinde). Zayıfsa atma. Aynı format 48 saatte en çok 2 (konu yorgunluğu).
UW yoksa: format 1 chartexchange, 6 openinsider/Bigdata.com, diğerleri atlanır.
