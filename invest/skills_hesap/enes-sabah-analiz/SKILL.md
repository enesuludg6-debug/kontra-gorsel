---
name: enes-sabah-analiz
description: Enes'in X hesabı için her hafta içi sabah portföy hisseleri ve günün öne çıkan hisselerinde temel analiz + karanlık havuz + X'teki teknik görüşler birleştirilip Enes'e rapor verilirken ve en güçlü bulgu tweete çevrilirken kullanılır (kural 141).
---
# KURAL 141 — SABAH ANALİZİ (Enes 01.12 08:16; kural 44'teki eski 'temel analiz görevi' yerine bu biçim)
Ne zaman: HER GÜN 1 kez 10:20 TSİ (`invest/gorevler/sabahanaliz.md`), hafta sonu dahil (Enes 01.12 08:20). Hafta sonu ABD kapalı: karanlık havuz ve akış Cuma seansından, rapor "haftaya hazırlık" odaklı.

## Hisseler (her gün 5)
- PORTFÖY 3: Enes portföyü (`ENES_GORUS_PROFILI.md` 'Portföy:' satırı, güncel olan) sırayla döner: `python3 invest/sabah_analiz.py sec` bugünün 3 portföy hissesini verir (3 günde tüm portföy).
- ÖNE ÇIKAN 2: Unusual Whales `get_flow_alerts` (dünkü seans, order=premium, min_premium 500000, Common Stock) + `python3 invest/hareket_radari.py`; portföyde olmayan, konseptte (ABD YZ/çip/uzay/altyapı) en güçlü 2 hisse.

## Her hisse için (araç sırası, kredi için sınırlı)
1. TEMEL (Unusual Whales, yoksa Bigdata.com/Yahoo): `get_earnings_history` (son 4 çeyrek beklenti farkı ve bilanço sonrası hareket), `get_analyst_ratings` (son 30 gün not/hedef değişimi), `get_upcoming_earnings` (bilanço tarihi yakın mı), gerekirse `get_income_statements` (gelir büyümesi, brüt marj). Tek satır hüküm: büyüme hızlanıyor/yavaşlıyor, değerleme pahalı/makul (rakamla).
2. KARANLIK HAVUZ: `get_dark_pool_trades` (dünkü seans, en büyük bloklar: fiyat, büyüklük, prim) + `get_dark_pool_volume_price_group` varsa; bloklar hangi fiyatta yoğunlaşmış, fiyatın üstünde mi altında mı. Ek: `get_flow_per_expiry` (call/put primi ask tarafı), `get_gex_levels` (büyük gamma seviyesi).
3. X TEKNİK: WebSearch allowed_domains ["x.com"] "$T chart" ya da "$T technical" (TEK sorgu/hisse); son 48 saatin teknik görüşlerinden ortak seviyeler (destek/direnç, formasyon). Hesap adı raporda anılabilir, tweette fikir kendi sözümüzle (kural 129). Kendi seviyelerimiz `python3 invest/fiyat.py T` (50/200 gün, 52h).
4. BİRLEŞİK PUAN (1-10, enes-akis-puan mantığı): temel 0-3 + karanlık havuz/akış 0-4 + teknik 0-3. Gerekçe tek satır.

## Çıktı
- RAPOR Enes'e (SendUserMessage, en çok 12 satır): her hisse 2 satır (puan, temel hüküm, karanlık havuz bloğu, X teknik ortak seviye, bizim seviye) + 'Bugünün en güçlü bulgusu'. Al/sat tavsiyesi ve hedef fiyat sözü YOK; "izlediğim seviye" dili.
- DOSYA: `alt_veri/sabah_analiz/<YYYY-MM-DD>.md` (ham rakamlar + kaynak) ve rakamlar `alt_veri/arama_ozet.md`'ye (kural 136-A).
- TWEET: puanı ≥7 olan EN GÜÇLÜ 1 bulgu (yoksa tweet yok) tur kurallarıyla (tur_kisa.md, kapı GEÇTİ, kart zorunlu) 11:00-12:30 arasına customScheduled. Tür: karanlık havuz/akış ağırlıklıysa AKIS, teknik ağırlıklıysa TA-STIL (stil_cizim.py), temel ağırlıklıysa VERI. Portföy hissesinde "portföyümde" denmez (portföy güncellemesini Enes atar).
- Kredi: 5 hisse × (UW 3-5 çağrı + 1 web araması). UW yoksa temel için Bigdata.com, karanlık havuz için chartexchange (enes-teknik-smc).

## KURAL 143 — UNUSUAL WHALES TAM HİSSE ANALİZİ (Enes 01.12 10:08: "bunların hepsini hisse analiz yeteneğimizde kullan")
Bir hisse analiz edilirken (Enes isteği, sabah analizi, tweet öncesi araştırma) `mcp__unusual__*` araçları varsa aşağıdaki 8 katman SIRAYLA taranır; her katmandan tek satır bulgu. Araç adları ToolSearch "unusual" ile yüklenir. Kongre/Trump/seçim katmanı YOK (siyaset kuralı).
1. FİYAT VE TEKNİK: get_stock_chart / get_ticker_candles_by_range / get_ticker_ohlc_latest_or_date; get_ticker_indicator_series (RSI, MACD, ortalamalar); get_ticker_performances (1h/1a/3a/YTD); kendi seviyelerimiz fiyat.py + stil_cizim.py.
2. OPSİYON AKIŞI: get_flow_alerts (ticker_symbol, son 5 gün, order=premium); get_flow_per_expiry (vade bazında call/put primi, ask/bid tarafı); get_flow_per_strike; get_option_trades (tek vade); get_multi_trades (çok bacaklı işlemleri ayıkla); get_options_screener (o hissede en aktif kontratlar, Vol/OI); get_open_interest_changes (dünkü akış ertesi sabah teyit).
3. GAMMA VE YAPI: get_gex_levels, get_gex_heatmap, get_greek_exposure_by_strike / _by_expiry, get_greek_flow_by_ticker, get_max_pain (en yakın vade), get_implied_volatility_term_structure, get_atm_chains (beklenen hareket = ATM straddle).
4. KARANLIK HAVUZ VE BÜYÜK İŞLEM: get_dark_pool_trades (son 5 seans, büyükten küçüğe), get_dark_pool_volume_price_group (fiyat seviyesine göre yoğunluk), get_ticker_lit_flow (borsadaki büyük işlemler). Kural 142-B dikkat puanı.
5. TEMEL: get_company_info, get_income_statements, get_balance_sheets, get_cash_flows, get_fundamental_breakdown; get_earnings_history (son 8 bilanço hareketi), get_earnings_report, get_upcoming_earnings; get_analyst_ratings (30 gün).
6. SAHİPLİK VE AÇIĞA SATIŞ: get_insider_activity_by_ticker / get_insider_ticker_flow; get_institutional_ownership_by_ticker (13F); get_short_data_by_ticker, get_short_volume_ratio_by_ticker.
7. PİYASA BAĞLAMI: get_market_tide_chart, get_market_sector_tide (hissenin sektörü), get_market_etf_tide, get_correlations (SPY/QQQ/sektör ETF), get_average_return_per_month_by_ticker (bu ayın sezonsallığı).
8. SENTEZ: Birleşik puan 1-10 (temel 0-3 + akış/karanlık havuz/gamma 0-4 + teknik 0-3) + izlenecek 3 seviye (blok fiyatı, GEX/max pain, teknik destek-direnç) + yaklaşan olay. Al/sat tavsiyesi yok; "izlediğim seviye" dili.
Hız/kredi: Enes isteğinde 8 katmanın hepsi; sabah analizinde hisse başına 1, 2, 4, 5 zorunlu, diğerleri olağandışılık varsa. Hacim = yeni pozisyon denmez (OI ertesi gün). UW yoksa: Yahoo (fiyat.py), Bigdata.com, chartexchange, Alpha Vantage.

## KURAL 145 — UNUSUAL WHALES VERİMLİLİK PAKETİ (Enes 01.12 10:14 onayı; Enes'in el işi gerektirenler otomatiğe çevrildi)
1. AKIŞ KARNESİ: her akış tweeti `python3 invest/akis_karne.py ekle <T> <yukari|asagi> <kapanış> <buffer_id> "<özet>"`; Cumartesi 14:10 karne tweeti (gorevler/akiskarne.md).
2. ERTESİ SABAH OI TEYİDİ: günün ilk turunda (10:30 sonrası) dünkü akış tweetleri için get_open_interest_changes / get_flow_per_strike; açık pozisyon belirgin arttıysa o tweeti KENDİ ALINTIMIZLA "teyit geldi: OI X'ten Y'ye" (metin sonuna https://x.com/i/status/<X id> (148-4-C); X id get_post externalLink'ten). Artmadıysa tweet yok, karneye not. `uw_format.py kaydet OI-TEYIT`.
3. GEX BÜLTENİ: hafta içi 16:45 (gorevler/gexbulten.md); gece özeti tutma kontrolü.
4. BİLANÇO KARTI: portföy ve YZ hisselerinde bilanço günü 16:00-18:00 kart: beklenen hareket (get_atm_chains straddle) vs son 8 bilanço ortalaması (get_earnings_history); bilanço sonrası ertesi gün gerçekleşen hareketle alıntı. `uw_format.py kaydet BILANCO-KART`.
5. VADELİ EĞRİ: Pazar 17:10 (gorevler/vadeli.md; UW Futures bağlantıda yok, Yahoo).
6. GÜN İÇİ GEX (Periscope yerine): S&P günlük hareket ±%1,5'i aşarsa turda get_gex_levels + get_greek_flow (mag7/semi) ile "şu an ne oluyor" tweeti.
7. GÜN SONU NET AKIŞ: 22:30 sonrası ilk turda (gün başına 1) get_market_sector_tide + portföy/YZ hisselerinde get_flow_per_expiry net prim sıralaması -> "para bugün nereye girdi/çıktı". `uw_format.py kaydet NETAKIS`.
8. ALARM TARAMASI (UW alarm kurma yerine): her turun başında get_flow_alerts (newer_than son tur zamanı, min_premium 500000) portföy (ENES_GORUS_PROFILI) + izleme listesi hisselerinde; çıkan varsa turun öncelikli konusu.
10. İKİNCİ GÖRÜŞ (Trade Finder yerine): sabah analizinde get_option_stance_ranking ve get_stock_screener; bizim bulduğumuz hisse orada da öne çıkıyorsa puana +1, ters yöndeyse raporda not.
12. RİSK/OYNAKLIK KATMANI: sabah analizinde get_implied_volatility_term_structure (kısa vade IV > uzun = yaklaşan olay) ve get_atm_chains; puana yansır.
13. PANEL: akis_karne.json, gex_bulten.json panele eklenir (sabah.md panel adımı).
14. HAFTALIK ÖĞRENME: Cumartesi karnesinde tutan akış profili çıkarılır, 4 haftada kurala işlenir.
(9 ve 11 — UW takip listesi ve işlem günlüğü — bağlantıyla yapılamadı; portföy listesi ENES_GORUS_PROFILI'nden, Enes ekran görüntüsüyle güncellenir.)

## KURAL 141-B — ÜÇ AYAK + SIRALAMA ZORUNLU (Enes 01.12 10:25: "hem temelini araştıracaksın hem X'ten tekniğine bakacaksın hem Unusual'dan diğer şeylere bakacaksın ve ona göre sıralama yapacaksın")
Her hisse için üç ayağın HEPSİ dolmadan puan verilmez:
1. TEMEL (UW): get_earnings_history quarterly (son 4 çeyrek EPS sürpriz %, beat/miss), get_upcoming_earnings (sonraki tarih + beklenen hareket), get_analyst_ratings (30 gün). Varsa son bilanço gelir büyümesi/rehber (X/haber).
2. X TEKNİK + HABER: WebSearch allowed_domains ["x.com"], mode **extended**, sorgu "<Şirket adı> $T chart levels" (yalnız "$T chart" alakasız sonuç getiriyor). 48 saatlik teknik görüş yoksa son 48 saatin KATALİZÖR haberini al (ör. BE SpaceX); ikisi de yoksa raporda "X'te taze görüş yok" yaz.
3. UW DİĞER: karanlık havuz (get_dark_pool_trades, kapanış 'prior_reference_price' baskıları rutin sayılır), akış (get_flow_per_expiry: ask/bid tarafı), get_gex_levels source=oi (put wall / gamma flip / call wall = 3 seviye), gerekirse max pain/açığa satış.
PUAN: temel 0-3 + UW (akış/havuz/gamma) 0-4 + teknik/katalizör 0-3. RAPOR **puana göre büyükten küçüğe SIRALI** verilir; her satır: puan, temel (EPS sürpriz), UW bulgusu, X/katalizör, 3 seviye (put wall / flip / call wall). Tweet en yüksek puanlıdan.

## KURAL 141-C — ARAÇLARI TAM VE VERİMLİ KULLAN (Enes 01.12 10:26: "kendileri de benim dediğim şekilde yapsın, daha da geliştir, siteleri çok efektif kullan")
SIRA (her gün aynı, atlama yok; her adımın çıktısı alt_veri/sabah_analiz/<tarih>.md'ye):
0. ADAY SEÇİMİ: `sabah_analiz.py sec` (3 portföy) + öne çıkan 2: UW get_flow_alerts (dünkü seans, order=premium, min_premium 500000, Common Stock) + get_dark_pool_trades (order=prem, min_premium 5000000, hide_index_etf) ikisinde de geçen konsept hisse önce; Bigdata.com bigdata_search "unusual stock move yesterday AI semiconductor" ile haber teyidi.
1. TEMEL (hisse başı):
   - UW get_upcoming_earnings (5 hisse TEK çağrıda virgülle): sonraki tarih, implied_move, eps_mean_est, last_1d_reactions (son 4 bilanço tepkisi). Uzun EPS geçmişi gerekmez; get_earnings_history yalnız sürpriz %'si gerekiyorsa (çıktı çok uzun, ilk 4 satır kullanılır).
   - UW get_analyst_ratings (newer_than 30 gün, limit 8).
   - Bigdata.com (varsa) bigdata_company_tearsheet: gelir büyümesi, marj, değerleme çarpanı; yoksa Alpha Vantage COMPANY_OVERVIEW (F/K, ileri F/K, marj).
2. X TEKNİK + KATALİZÖR: WebSearch x.com, mode extended, "<Şirket adı> $T chart levels"; ikinci sorgu "<Şirket adı> $T" (son haber). Taze (≤48 sa) teknik yoksa: Bigdata.com bigdata_search "<şirket> news last 2 days" ya da Alpha Vantage NEWS_SENTIMENT (tickers=T, limit 5) ile katalizör + duygu skoru.
3. UW DİĞER (hisse başı en fazla 4 çağrı): get_dark_pool_trades (ticker, son 5 seans, order=prem, limit 8), get_flow_per_expiry, get_gex_levels source=oi (put wall / flip / call wall), olağandışılık varsa get_implied_volatility_term_structure veya get_short_data_by_ticker veya get_insider_ticker_flow. İkinci görüş: en yüksek 2 hissede get_option_stance_ranking (directional) — aynı yönü gösteriyorsa +1.
4. PUAN + DEFTER: her hisse `python3 invest/sabah_puan.py kaydet <T> <puan> <fiyat> "<gerekçe>"`; rapor `sabah_puan.py rapor` (sıralı + dünden değişim ▲▼). Puan farkı ≥2 artan hisse ayrıca rapora "puanı en çok yükselen" diye yazılır (tweet adayı).
5. TWEET: SIRALAMA TAMAMEN BİTMEDEN tweet kurulmaz (01.12 hatası: ilk geçişte MU kuruldu, evren taramasında BE 1. çıktı). En yüksek puan ≥7 -> 11:00-12:30 kartlı tweet (tur kuralları, saatte ≤2). İkinci ≥7 hisse varsa tur dosyasına (DONGU 'TUR ADAYI') yazılır.
6. ÖĞRENME: Cumartesi akış karnesi görevinde `sabah_puan.py karne` (puan ≥7 hisseler 1 hafta sonra yükseldi mi) -> puan ağırlıkları 4 haftada bir gözden geçirilir; sonuç DURUM.md 'SABAH PUAN KARNESİ' satırı.
KREDİ: günde ~25-30 UW çağrısı, 6-10 web araması; aynı veriyi iki araçtan çekme.

## KURAL 141-D — TÜM EVREN: YZ + YZ'Yİ İLGİLENDİREN + SİBER GÜVENLİK + UZAY (Enes 01.12 10:30: "AI, AI'ı ilgilendiren hisseler, siber güvenlik, uzay hakkında tüm hisselere yapacaksın")
Sabah analizi artık yalnız portföy + 2 değil; evrenin TAMAMI taranır, en güçlüler derin analize girer:
1. EVREN TARAMASI (kredi harcamaz): `python3 invest/evren.py tara /tmp/uw.json` — ~95 hisse (YZ çip, ekipman, ağ/optik, altyapı/bulut, enerji/güç, yazılım, uygulama/donanım, siber güvenlik, uzay). Yeni isim çıkarsa evren.py E sözlüğüne eklenir.
2. UW TOPLU VERİ (2-3 çağrı, hisse başı değil): get_flow_alerts (dünkü seans, order=premium, min_premium 500000, Common Stock, limit 40) + get_dark_pool_trades **market_times ["regular"]**, newer/older_than seans saatleri, min_premium 3000000, order=prem, limit 60 (kapanış/ay sonu endeks baskıları yanıltır; QCT/contingent işlemler hedge bağlantılı, düşük ağırlık). Evrendeki hisseler için {"T":{"akis":prim,"havuz":prim,"yon":"call|put|karisik"}} -> /tmp/uw.json -> tara.
3. DERİN ANALİZ LİSTESİ: ön puanı en yüksek 8 + portföyün o günkü 3 hissesi (sabah_analiz.py sec) + günün sektör hareketi (aynı kategoride ≥3 hisse ≥%5 ise o kategorinin lideri). Bu listeye 141-B üç ayak (temel, X teknik/katalizör, UW diğer) uygulanır; toplu çağrılar: get_upcoming_earnings 10 hisseye kadar TEK çağrı, get_gex_levels oi hisse başı.
4. BİRLEŞME/SATIN ALMA hedefi (ör. teklif fiyatına kilitli hisse) sıralamaya alınmaz, raporda not edilir.
5. RAPOR: (a) sektör özeti tek satır (hangi kategori güçlü/zayıf), (b) derin listenin puan sıralaması (sabah_puan.py rapor), (c) TÜM EVRENİN EN ZAYIF 5 hissesi (ön puan en düşük; "en kötü" denince bu liste, derin listenin sonuncusu değil), (d) portföyün kalanı tek satırlık tarama sonucu (fiyat, 1g/5g, ortalamalara göre konum). Tweet en yüksek puan; sektör hareketi varsa sektör kartı (kart4.siralama) da aday.

## KURAL 141-E — ASIL AMAÇ: UZUN VADELİ PORTFÖY POTANSİYELİ (Enes 01.12 10:37: "bu analiz portföye eklenebilecek, uzun vade için en potansiyel verenleri bulmak için; teknik, temel, sitemiz, opsiyonlar, her şeyi araştır")
Sabah analizinin ANA çıktısı **uzun vade potansiyel sıralaması**dır (100 puan, `python3 invest/uzun_vade.py`). Kısa vadeli puan (141-B, 0-10) yalnız tweet ve günlük akış içindir; Enes'e "en iyi" denen liste UZUN VADE listesidir.
VERİ (her hisse): Bigdata.com `find_securities` -> `bigdata_company_tearsheet` sections ["analyst_estimates","analyst_ratings","short_interest"] (8 çeyrek gelir/EPS/net kâr tahmini, analist hedef ve al/tut/sat, ORTEX açığa satış ve 1 aylık değişim) -> alt_veri/uzun_vade_veri.json (her kayda "g": tarih). Fiyat/200g/tepe evren_tarama.json'dan. UW akıllı para notu (uw 0-5): ≥6 ay vadeli ask tarafı call akışı, seans içi karanlık havuz birikimi, kurumsal (13F) artış; put ağırlıklıysa 0.
PUAN: büyüme 25 (2. yıl gelir artışı) + değerleme 20 (2 yıl sonrası F/K ÷ büyüme = PEG) + kârlılık 10 (2. yıl net marj) + analist 15 (ortalama hedef potansiyeli + al oranı) + akıllı para 15 (açığa satış düzeyi/yönü + UW) + uzun vade teknik 10 (200g üstü, tepeden geri çekilme, 5g yön) + tema 5. Açığa satış >%15: -3. Birleşme hedefi alınmaz.
DÖNGÜ: her sabah portföy + en yüksek 10 yeniden çekilir; ayrıca `uzun_vade.py eksik` ile evrenden verisi olmayan 10 hisse eklenir (≈10 günde tüm evren). Cumartesi: tüm liste haftalık özet + değişim.
UYARILAR (raporda her zaman): döngüsel şirketlerde (hafıza: MU, SNDK, WDC, STX) zirve kârına göre düşük F/K tuzak olabilir, not düşülür; zarar eden şirkette F/K yok sayılır; puan bilgi amaçlıdır, al/sat tavsiyesi değildir, karar Enes'in.
RAPOR SIRASI: 1) UZUN VADE İLK 10 (puan, büyüme, F/K2, PEG, hedef potansiyeli, açığa satış, en büyük risk), 2) portföydeki hisselerin uzun vade puanı ve sırası, 3) kısa vade/tweet listesi (141-B/D), 4) evrenin en zayıf 5'i.

## KURAL 141-F — UZUN VADEDE UNUSUAL WHALES'İN TÜM OPSİYON VE AKIŞ ARAÇLARI (Enes 01.12 10:41: "opsiyonlardan, özellikle Unusual Whales'in tüm çeşitlerinden yararlan")
Uzun vade puanındaki akıllı para kalemi = açığa satış 0-5 + **UW detay 0-10** (alt_veri/uzun_vade_veri.json içinde "uw_detay": {...}). Her hisse için (derin listede) sırayla:
1. leaps 0-3: get_flow_per_expiry -> ≥6 ay vadeli satırlarda ask tarafı call primi vs put primi (call ağırlıklı ve büyük = 3); get_option_stance_ranking stance "leaps" ile likit uzun vadeli kontrat var mı; get_flow_alerts (ticker, son 30 gün, min_dte 180) yeni açılış blokları.
2. oi 0-1: get_open_interest_changes -> uzun vadeli call OI artışı (hacim değil OI teyidi).
3. havuz 0-2: get_dark_pool_volume_price_group + get_dark_pool_trades (seans içi, son 20 seans; kapanış/endeks baskıları hariç) -> fiyatın altında birikim seviyesi.
4. kurum 0-2: get_institutional_ownership_by_ticker (son 13F: units_change toplamı, yeni pozisyonlar) + Bigdata fund_trends gerekirse.
5. iceriden 0-1: get_insider_ticker_flow / get_insider_activity_by_ticker (son 6 ay net yönetici alımı; satış planlı 10b5-1 ise nötr).
6. iv 0-1: get_implied_volatility_term_structure (uzun vade IV düşük/eğri normal = uzun vadeli opsiyon pahalı değil) ; get_gex_levels source=oi uzun vade call wall uzaklığı.
Ek bilgi (puan dışı, rapora): get_max_pain uzak vadeler, get_greek_exposure_by_expiry (uzak vadelerde gamma/vanna yükü), get_short_volume_ratio_by_ticker, get_average_return_per_month_by_ticker, get_earnings_history (son 8 bilanço tepkisi).
Kredi: hisse başı ~6 UW çağrısı; günde portföy + ilk 10 = ~110 çağrı aşırı ise ilk 6 + portföy her gün, kalan haftada 2 kez.

## KURAL 141-G — TEKNİK ANALİZİ KENDİMİZ YAPMIYORUZ, X'TEKİ TA HESAPLARINDAN ALIYORUZ (Enes 01.12 10:44)
Sabah analizi, uzun vade puanı ve hisse sıralamalarında teknik kısım **bizim çizimimiz/yorumumuz değildir**. Sıra:
1. ÖNCE ENES'İN TA HESAPLARI: J_TradezZ, Jake__Wujastyk, TrendSpider, spluscollective (First Fellow), Venu_7_ + kural 107 hesapları (Shay Boloor, Serenity/aleabitoreddit, Akdağ teknik paylaşırsa). Arama: WebSearch allowed_domains ["x.com"], mode extended, "<hesap adı> $T" (her hisse için en çok 2 sorgu; birden çok hesap aynı sorguda: "Jake Wujastyk OR TrendSpider $T chart").
2. YOKSA TÜM X: "<Şirket adı> $T chart levels", "$T technical analysis support resistance" — o hissedeki bütün TA tweetleri taranır.
3. SEÇİM: en beğenilen (beğeni/görüntülenme) VE en doğru bulunan seçilir. "Doğru" ölçütü: (a) son 7 gün içinde, (b) verdiği seviyeler bugünkü fiyata anlamlı yakın (fiyat.py ile kontrol), (c) en az 2 hesap aynı seviyeyi/yönü söylüyorsa ağırlık artar, (d) UW GEX put/call wall veya karanlık havuz seviyesiyle örtüşüyorsa ağırlık artar, (e) geçmişte tutmuş hesap (karne) öncelikli. Çelişen görüşler varsa ikisi de raporda, hangisinin neden daha doğru bulunduğu tek cümle.
4. KENDİ TA'MIZ YOK: fiyat.py / 50-200g ortalama yalnız VERİ olarak (kontrol ve süzgeç), yorum değildir. "Bizim seviye" yazılmaz; "@hesap: destek X, direnç Y" yazılır. stil_cizim yalnız TA-STİL tweetinde (kural 108-K: onların tezi) çizim için.
5. PUAN: uzun vade "teknik" 0-10 = seçilen X TA görüşünün yönü ve gücü (yükseliş/kırılım/birikim 7-10, nötr/yatay 4-6, düşüş/kırılma 0-3) -> uzun_vade_veri.json "xta" + "xta_kaynak" ("@hesap tarih: özet"). X'te hiç görüş yoksa puan geçici fiyat konumundan, raporda "X TA bulunamadı" notu.
6. Kısa vade puanındaki teknik 0-3 de aynı kaynaktan.
Not: Enes doğrudan "sen analiz yap / çiz" derse enes-teknik-smc yeteneği geçerlidir; bu kural sabah analizi, sıralama ve portföy potansiyeli içindir.

## KURAL 147 SABAH ANALİZİ EKLERİ (Enes 01.12 13:12 onayı)
- 147-7 VERİ YENİLEME: uzun vade verisi (Bigdata tearsheet) her hisse için 2 günde bir (Enes: "haftada 1 ile şu an yaptığımızın ortalaması"); portföy hisseleri HER GÜN. Liste: `python3 invest/uzun_vade.py yenile`. Bigdata kimlikleri alt_veri/bigdata_id.json önbelleğinden; find_securities yalnız yeni hisse için.
- 147-9 UW TARAYICI: evren taramasında Yahoo'ya ek UW get_stock_screener (sorgu dili bir kez okunur, sorgu alt_veri/uw_sorgu.txt'ye yazılır): evren tickerları için iv_rank, net premium, call/put oranı tek çağrıda -> uw.json'a eklenir.
- 147-10 OI TEYİDİ: her sabah, dün atılan AKIS/opsiyon tweetlerindeki kontratlar için get_open_interest_changes (ticker, type, min_dte) -> OI artışı hacmin ≥%50'si ise "pozisyon teyit" (OI-TEYIT, kendi tweetimizi alıntı), değilse iç not. OI bir seans gecikmeli gelir (curr_date = sonraki seans). İlk: 02.12 sabahı MU 271119C01100000 (30.11 akışı, Buffer 6b0e75ce, 14:10 tweeti).
- 147-11 LEAPS SIRALAMASI: uzun vade ilk 10'da get_option_stance_ranking stance "leaps" (limit 3) -> uw_detay.leaps puanı.

- KURAL 149 NET YÖN (Enes 01.12 14:38: 'okuyucu hiçbir şey öğrenmemiş... hazıra konuyor, bir yön istiyor, direkt görüş istiyor... onların psikolojisini bilerek hazırla'): Takipçi 'bana tek hisse söyle' diyen, hazıra konmak isteyen kitle. HER analiz/akış/veri tweeti: (1) İLK SATIR yönü söyler: hangi taraftayım (yükseliş/düşüş/bekle) ve konu ne, ör. '$MU'da büyük para 2027'ye yükseliş oynuyor, ben de aynı taraftayım.' (2) Ortada veri 1-2 cümle. (3) tek temel gerekçe, doğrudan cümleyle (giriş kalıbı YOK: 'Gerekçem basit.', 'Sebebi şu.', 'Nedeni basit.' gibi AI kalıpları yasak, Enes 01.12 14:40) (ör. yıllık kârın kaç katı, yani ...). (4) Kendi davranışım (ben düşüşte satmıyorum / ekliyorum / bekliyorum) + tezi hızlandıran ya da bozan tek seviye. YASAK: 'akış tek yönlü değil', 'sabır ister', 'iki ihtimal de var' gibi yönsüz, okuru boşlukta bırakan kapanış; veri yığıp hüküm vermemek. SINIR (değişmedi): 'alın/satın' emri, fiyat hedefi vaadi yok; yön Enes'in kendi duruşu ve davranışıyla anlatılır. Örnek: MU 01.12 14:39 (6b0eb200) eski yönsüz versiyon 6b0e75ce yerine.

- KURAL 151 GÖRSEL YÖNÜ (Enes 01.12 15:00-15:01: 'görsellerimizi hiç beğenmiyorum', seçim 'grafik ağırlıklı', örnek hesaplar Shay Boloor, Serenity (@aleabitoreddit), Wall St Engine, J_tradezZ): Hisse tweetlerinde varsayılan kart kart5.grafik: logo + $T + son fiyat/değişim, yön etiketi (kural 149), en çok 2 satır başlık, kartın yarısı gerçek mum grafiği (sağda fiyat ekseni, hacim, 200g ort., en çok 2 seviye, son fiyat etiketi), altta 3 kilit rakam kutusu. Bu hesapların ortak çizgisi: süssüz, bilgi yoğun, gerçek grafik ve tablo; dekoratif serif/editoryal kart yok. Onların görselleri KOPYALANMAZ, yalnız sadelik ve bilgi yoğunluğu örnek alınır. kart4 editoryal kartlar yalnız grafiği olmayan veri (endeks anketi vb.) için ve kart5 çizgisine taşınana kadar. Kart rakamları metinle birebir (136-B).
