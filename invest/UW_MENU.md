# KURAL 159 — UNUSUAL WHALES MENÜSÜNÜN TAMAMI: İÇERİK + ANALİZ + PUAN (Enes 01.12 21:00)

> F hesabı (02.12): UW araç öneki mcp__usual__* (eski hesaplarda mcp__unusual__*). Araç adları aynı.

> Enes: "BUNLARIN NERDEYSE HEPSİYLE İÇERİK FİKRİ OLUŞTUR VE TÜM İŞİMİZE YARAYACAKLARI HİSSE ANALİZİ VE PUANLAMA METRİKLERİNE EKLE, HEPSİ İÇİN KURALLAR YAZ, HER SOHBET VE HESAPTA ÇALIŞSIN."
> Bu dosya her sohbette ve her hesapta (HESAP=E ve diğerleri) geçerlidir. Kural 142/144/145/141-F'nin üst haritasıdır; çelişkide bu dosya.

## 159-A MENÜ HARİTASI (menü kutusu → MCP aracı → tweet formatı kodu → puan kalemi)

Format kodu `python3 invest/uw_format.py kaydet <KOD>` ile kaydedilir; `oner` en uzun süredir kullanılmayanı verir. Her format en az 14 günde 1 kez, aynı format 48 saatte en çok 2. Zayıf veride tweet yok.

| Menü kutusu | MCP aracı | Format kodu | Tweet fikri (Enes sesiyle, 155/149/158) | Puan kalemi (uw_skor) |
|---|---|---|---|---|
| **AI · Mr. Whale** | (bağlantıda yok) | — | Kullanılmaz; analiz bizim. | — |
| **AI · Automations** | get_flow_alerts (her tur başı, 145-8) | ALARM | Portföy/izleme listesinde 500 bin $ üstü yeni akış → turun ilk konusu. | akis |
| **AI · Trade Finder** | get_option_stance_ranking, get_stock_screener | IKINCI-GORUS | "Bizim listenin başındaki hisse, sitenin taramasında da ilk 5'te." | analist yanında +not |
| **Flow Feed** | get_option_trades, get_flow_alerts | AKIS | Günün tek en dikkat çekici işlemi, akış kartı (151-E). | akis |
| **Options Screener** | get_options_screener | SICAK | Günün en çok işlem gören 5 kontratı ve ortak tema. | akis |
| **Flow Alerts** | get_flow_alerts | AKIS | Ask tarafı, OTM, önceki OI'nin çok üstünde blok (AMD 580C örneği). | akis |
| **OI Explorer** | get_open_interest_changes | OI / OI-TEYIT | Ertesi sabah: "dünkü akış yeni pozisyonmuş, OI 305'ten 1.042'ye çıktı" (alıntı, 148-4-C). | oi |
| **Contract Look-Up** | search_option_contracts, get_option_trades | KONTRAT | Tek kontratın hikâyesi: kim, ne zaman, kaç kez ekledi. | oi |
| **Net Flow** | get_flow_per_expiry, get_greek_flow_by_ticker | NETFLOW | "$NVDA'da bugün call tarafına net 180 milyon $ girdi, put'a 40." Gün sonu sıralama (145-7). | akis |
| **Interval Flow** | get_options_screener (volume_oi_ratio), get_option_trades | INTERVAL | Son 1 saatte tek kontratta ani patlama. | akis |
| **0DTE Flow** | get_flow_per_expiry (bugün), get_greek_flow_by_expiry | 0DTE | SPY/QQQ aynı gün vadeli call/put dengesi; günün mıknatıs seviyesi. | piyasa |
| **Multi-Leg Flow** | get_multi_trades | MULTI | "Bu call alımı aslında spread; gerçek bahis şu." (eğitici). | akis (tek bacak sayılmaz) |
| **Market Overview** | get_market_state, get_ticker_performances | GUN-OZET | Kapanış özeti tek kart. | — |
| **Market Tide** | get_market_tide_chart | TIDE | "Piyasa genelinde call primi öğleden sonra put'u geçti." | piyasa |
| **Institutions** | get_institutions, get_institution_holdings, get_institutional_ownership_by_ticker | KURUM | Büyük fonun son 13F'te bir YZ hissesinde payını ikiye katlaması. | kurum |
| **News Feed** | (bağlantıda yok; WebSearch) | — | Haber kaynağı; tweet konusu değil, gerekçe. | — |
| **Sector Flow** | get_market_sector_tide, get_market_sector_etfs | SEKTOR-AKIS | "Para bugün yarı iletkenden çıkıp enerjiye girdi." | piyasa |
| **Heatmaps** | get_market_map_chart, get_month_performers | HARITA | Ayın/haftanın YZ ısı haritası (kart). | — |
| **ETF Overview** | get_market_etf_tide, get_market_sector_etfs | SEKTOR-ETF | QQQ/SMH/ARKK akış yönü. | piyasa |
| **Analyst Ratings** | get_analyst_ratings | ANALIST | Bir haftada aynı hisseye 3+ hedef yükseltmesi; ya da tek büyük düşürme ve gerekçesi. | analist |
| **Futures/Indices** | (UW'de yok; Yahoo) | VADELI | Pazar 17:10 vadeli eğri (145-5). | — |
| **Fiscal Overview** | (UW'de yok; fiscaldata.treasury.gov WebSearch) | FISKAL | Hazine nakdi (TGA) ve likidite: "Hazine bu hafta piyasadan X milyar çekti." Ayda 1. | piyasa (makro not) |
| **Market Stats** | get_option_stance_ranking, get_market_state | PC | Put/call uçları, toplam opsiyon hacmi rekoru. | piyasa |
| **Stock Talk** | — | — | Kullanılmaz (kullanıcı yorumu, veri değil). | — |
| **Dark Pool Feed** | get_dark_pool_trades, get_dark_pool_volume_price_group | KARANLIK | Yalnız günün en dikkat çekici bloğu (142-B). | havuz |
| **Insider Trades** | get_insider_transactions, get_insider_ticker_flow, get_insider_sector_flow | ICERIDEN | Plansız yönetici alımı; sektör bazında içeriden alım dalgası. | iceriden |
| **Unusual Predictions (Polymarket)** | get_prediction_* | — | YASAK: bahis/kumar + çoğu siyaset (kural sabit). Puanda da kullanılmaz. | — |
| **Periscope · Market Exposure** | get_gex_levels, get_greek_exposure_by_strike, get_gex_heatmap | GEX | QQQ/SPY flip ve duvarlar (16:45 bülteni); tek hisse "fiyat 450 call duvarına dayandı". | gex |
| **Periscope · Delta Flow** | get_greek_flow, get_greek_flow_by_ticker | DELTA | "Piyasa yapıcılar bugün $NVDA'da net delta alıcısı; düşüşte destek." | delta |
| **Periscope · Exposure Table** | get_greek_exposure_by_strike_expiry, get_greek_exposure_by_expiry | EXPOSURE | Hangi vadede gamma yığılması var: vade sonrası serbest kalma (OPEX) tweeti. | gex |
| **Earnings Calendar** | get_upcoming_earnings, get_earnings_history, get_atm_chains | BILANCO-BEKLENTI / BILANCO-KART | Beklenen hareket vs son 8 ortalama (kart5.tablo). | iv, bilanco |
| **Trump Tracker / POTUS Schedule** | get_trump_activity | — | YASAK (siyaset). | — |
| **FDA Calendar** | get_market_events (FDA olayı varsa) / WebSearch | FDA | Biyoteknoloji: yaklaşan onay tarihi + opsiyonun fiyatladığı hareket. Ayda 1-2. | iv, bilanco |
| **Economic Calendar** | get_market_events | EKONOMI | Haftalık makro takvim kartı (Pazartesi), veri günü öncesi beklenti. | piyasa |
| **Stock Screener** | get_stock_screener, stock_screener_query_language | TARAMA | "IV'si en düşük, call akışı en yüksek 5 YZ hissesi." | — |
| **Stock / Options Watchlists** | (bağlantıda yok) | — | İzleme listemiz ENES_GORUS_PROFILI + evren.py. | — |
| **Custom Alerts** | get_flow_alert_rules | ALARM | 145-8 tarama ile aynı. | akis |
| **Options Chain** | get_options_chain, get_chains_for_expiry | ZINCIR | "En kalabalık strike 500; vade sonu fiyat oraya çekiliyor" (max pain ile). | gex |
| **Financials** | get_income_statements, get_balance_sheets, get_cash_flows, get_fundamental_breakdown | TEMEL | Serbest nakit akışı en hızlı büyüyen 5 YZ şirketi; bilanço kalemi grafiği. | temel |
| **Seasonality** | get_average_return_per_month_by_ticker, get_market_seasonality, get_price_change_per_month_per_year | SEZON | "$NVDA son 10 yılın 8'inde Aralık'ı artıda kapattı." (ay başı). | sezon |
| **Options Calculator** | get_options_chain + kendi hesap (Python) | HESAP | Eğitici: "Bu 580C hisse 600'e çıkarsa kaç kat eder" senaryo tablosu (al/sat yok, 156/157). | — |
| **Trading Journal / Portfolios** | — | — | Tweet YOK (156: Enes'in portföyü/işlemleri). | — |
| **Congress / Political Trading** | get_politics_*, get_recent_congress_trades | — | YASAK (siyaset). | — |
| **Crypto** | crypto_* | — | YASAK (konsept dışı). | — |
| **Short (hisse verisi)** | get_short_data_by_ticker, get_short_screener, get_short_volume_ratio_by_ticker | ACIGA | Açığa satış %15 üstü + call akışı = sıkışma adayı. | aciga |
| **IV / Oynaklık** | get_implied_volatility_term_structure, get_atm_chains | IV | Kısa vade IV uzun vadenin üstünde: yaklaşan olay fiyatlanıyor. | iv |
| **Korelasyon** | get_correlations | KORELASYON | İki hissenin bağı koptu. | — |

Kullanılmayanlar (bilinçli): Mr. Whale, Stock Talk, News Feed (yalnız kaynak), Watchlists, Trading Journal, Portfolios, Polymarket, Trump/POTUS, Congress/Political, Crypto.

## 159-B UW SİNYAL PUANI (her hisse analizine ve puanlamaya girer)

`python3 invest/uw_skor.py hesapla <T> '<json>'` → 0-10. Kalemler ve eşikler script başlığında. Veri yukarıdaki araçlarla toplanır; bilinmeyen kalem boş bırakılır, puan dolu kalemlerin azamisine oranlanır. 6'dan az kalem doluysa puan "zayıf kanıt" ve tweette tek başına kullanılmaz.

Nereye girer:
1. **Sabah analizi (141):** her derin listedeki hisse için uw_skor hesaplanır. Uzun vade puanındaki "akıllı para 15" kalemi = açığa satış 0-5 + UW detay 0-10 (141-F) KALIR; ek olarak raporda her hissenin yanında "UW n/10" yazılır ve sıralama eşitliğinde UW yüksek olan öne geçer. UW ≤3 olan hisse "akıllı para karşı" notu alır.
2. **Akış puanı (94, Enes ekran görüntüsü):** akis_puan.py sonucuna uw_skor ikinci görüş olarak eklenir; ikisi 3+ puan ayrışırsa raporda "çelişki" başlığına yazılır.
3. **Tweet (149 net yön):** hisse tweetinde yön cümlesi UW puanıyla çelişemez (UW ≤3 iken "yükseliş tarafındayım" yazılmaz; önce Enes'e sorulur). Puanın kendisi tweette yazılmaz, kalemlerin en güçlü 1-2'si somut rakamla yazılır.
4. **Karne:** sabah_puan.py karne ile aynı mantıkla uw_skor ≥7 hisselerin 5 seans sonraki getirisi ölçülür (Cumartesi akış karnesine satır). 20 kayıttan sonra eşikler veriye göre ayarlanır, Enes'e öneri.

## 159-C İÇERİK RİTMİ (günlük/haftalık)

- Her gün: ALARM (tur başı), AKIS (≥1), GEX (16:45), NETFLOW gün sonu (145-7), OI-TEYIT (sabah).
- Haftalık: EKONOMI (Pazartesi takvim), SEZON (ay başı + ayın 2. haftası), ANALIST, KURUM, ICERIDEN, DELTA, EXPOSURE (OPEX haftası Çarşamba), SEKTOR-AKIS, TARAMA, HESAP (eğitici, Pazar), ZINCIR (Cuma vade sonu).
- Aylık: FISKAL, FDA, HARITA (ay sonu), TEMEL (bilanço sezonu sonrası).
- Seçim yine o günün en olağandışı verisine göre; `uw_format.py oner` yalnız boşluk doldurur. Bütün tweetler kural 155 ses, 158 kalıp sınırı, 157 kaynaksız görsel, 154/156 kişisel bilgi yasağına uyar.

- KURAL 159-D PORTFÖY ÖNCELİĞİ, SÖYLEMEDEN (Enes 01.12 21:04): 159'un yeni formatları (NETFLOW, DELTA, EXPOSURE, ZINCIR, HESAP, SEZON, FDA/EKONOMI/FISKAL hisse bağlantısı) GENELDE ama her zaman değil Enes'in portföy hisselerinden seçilir: hedef her 3 tweetten ~2'si portföyden, ~1'i dışarıdan (aynı hisse 48 saatte en çok 2 kez, 150 kilidi aynen). Portföy listesi ENES_GORUS_PROFILI.md 'Portföy' satırı (Enes yeni ekran görüntüsü attıkça güncellenir). TWEETTE PORTFÖYDE OLDUĞU ASLA SÖYLENMEZ ve sezdirilmez: 'portföyümdeki', 'bende var', 'pozisyonum', 'tuttuğum', 'elimdeki', 'takip ettiğim hisselerden' gibi ifade yok (156 + 154; kapı yakalar). Hisse sıradan bir piyasa konusu gibi yazılır. Seçim gerekçesi DONGU satırına yalnız 'p' harfiyle (pf/dış) yazılır, portföy adı geçmez.
