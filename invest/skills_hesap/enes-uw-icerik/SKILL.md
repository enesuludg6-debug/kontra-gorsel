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

## KURAL 144 — HER ÖZELLİKTEN TWEET (Enes 01.12 10:08: "her özelliğinden tweet çıkartmamız lazım")
Yukarıdaki 12 formata ek formatlar; amaç sitenin HER bölümünün düzenli olarak içeriğe dönmesi. `python3 invest/uw_format.py oner` en uzun süredir kullanılmayan 3 formatı verir; tweet atılınca `python3 invest/uw_format.py kaydet <kod>`. Hedef: her format en az 14 günde 1 kez (olağandışı veri varsa daha sık). Hepsi kartlı, kaynak "Unusual Whales verisi".
| Kod | Format | Araç | Tweet açısı |
|---|---|---|---|
| INTERVAL | Kontrat bazlı ani hacim (Interval/Contract) | get_options_screener (order=volume_oi_ratio), get_option_trades | Bir hissede son saatlerde tek kontratta Vol/OI 5+ ve hacmin %90'ı bu aralıkta: ne, hangi vade, hisse ne yaptı |
| 0DTE | Günün vadesi | get_flow_per_expiry (SPY/QQQ bugün), get_greek_flow_by_expiry | Bugün sona eren opsiyonlarda call/put primi ve gamma seviyeleri; gün içi fiyat davranışı |
| MULTI | Çok bacaklı işlemler | get_multi_trades | Büyük spread/collar/risk reversal: tek bacak olarak görünen işlemin gerçek anlamı (eğitici) |
| SICAK | En aktif kontratlar | get_options_screener | Günün en çok işlem gören 5 kontratı ve ortak tema |
| LIT | Borsadaki büyük hisse işlemleri | get_ticker_lit_flow | Borsada (karanlık havuz değil) gün içi en büyük hisse işlemi ve saati |
| GREEK | Delta/vega akışı | get_greek_flow (semi, mag7, technology) | Yarı iletken ya da Mag7 grubunda gün içi delta akışı yön değiştirdi mi |
| IV | Oynaklık vade yapısı | get_implied_volatility_term_structure | Bir hissede kısa vadeli IV uzun vadeliden yüksek: yaklaşan olay fiyatlanıyor |
| PC | Put/call oranları | get_option_stance_ranking, akış primleri | Call ağırlıklı ve put ağırlıklı en uç 5 hisse |
| HARITA | Piyasa haritası ve aylık liderler | get_market_map_chart, get_month_performers | Ayın en çok yükselen/düşen YZ hisseleri |
| KORELASYON | Korelasyon | get_correlations | İki hissenin ilişkisi koptu/güçlendi (ör. NVDA ile bellek hisseleri) |
| TEMEL | Finansal tarama | get_income_statement_screener, get_cash_flow_screener, get_balance_sheet_screener | "Son çeyrekte serbest nakit akışı en hızlı büyüyen 5 YZ şirketi" gibi sıralama |
| KURUM | Kurumsal sahiplik | get_institutional_ownership_by_ticker, get_institutions | Büyük fonların bir hissede son çeyrekte artırdığı/azalttığı pay |
| GECMIS-BILANCO | Bilanço geçmişi | get_earnings_history | Bir hissenin son 8 bilançodaki ortalama hareketi ve yönü |
| PERFORMANS | Hisse performansı | get_ticker_performances | YTD liderleri ve dibe yakınlar |
| SEKTOR-ETF | Sektör ETF akışı | get_market_sector_etfs, get_market_etf_tide | (formatlar 11 ile birlikte dönüşümlü) |
Format seçimi her turda: o gün en olağandışı veri hangisindeyse; yoksa uw_format.py oner listesinden. Aynı format 48 saatte en çok 2.

HARİÇ (DEĞİŞMEZ kural, siyaset yok): get_politics_flow, get_politics_overview, get_recent_congress_trades, get_trump_activity, get_midterms_ratings -> tweet konusu YAPILMAZ. Kripto araçları (get_recent_crypto_whale_trades, crypto_*) konsept dışı -> YAPILMAZ.
Seçim: o gün hangi formatta en olağandışı rakam varsa o (ör. blok prim > 50 mn $, GEX seviyesi fiyata %1 içinde). Zayıfsa atma. Aynı format 48 saatte en çok 2 (konu yorgunluğu).
UW yoksa: format 1 chartexchange, 6 openinsider/Bigdata.com, diğerleri atlanır.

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

- KURAL 141-F: uzun vade potansiyel analizinde UW uzun vadeli opsiyon/akış araçları (leaps akışı, OI teyidi, karanlık havuz birikimi, 13F, içeriden işlem, IV vade yapısı) uw_detay olarak puana girer; ayrıntı enes-sabah-analiz.

- KURAL 148-4-B (148-4-C ile güncellendi: retweet metadata hiç kullanılmaz) ALINTI + GÖRSEL BİRLİKTE OLMAZ (01.12 13:32 Enes: 'alıntılamamışsın'): Buffer'da metadata.twitter.retweet.id ile birlikte görsel (assets) gönderilince X'te tweet ALINTI OLMADAN, normal kartlı tweet olarak çıkıyor (NVDA cevap tweeti 6b0ea1ff). Kural: alıntı tweetlerinde assets BOŞ (kart yok; alıntılanan tweetin kartı görünür). Kart şartsa alıntı yerine kartlı tweet at ve metinde 'dünkü tweetimde' gibi bağ kur. Hikâye zinciri, 48 saat kendi alıntı, OI teyidi, karne alıntıları buna uyar.

- KURAL 148-4-C ALINTI = METNİN SONUNA LİNK (01.12 13:34 Enes: 'yine alıntılayamamışsın'): X API'de quote_tweet_id yalnız Enterprise planında çalışıyor; Buffer metadata.twitter.retweet.id ile atılan tweet görselli de görselsiz de ALINTI OLMADAN çıkıyor (6b0ea1ff, 6b0ea274). Kural: alıntı tweetlerinde metadata.twitter.retweet KULLANILMAZ; metnin en sonuna boş satırdan sonra 'https://x.com/i/status/<ID>' yazılır, X bunu alıntı olarak gösterir. Assets boş kalır (link + görsel olursa alıntı kartı çıkmaz). Kural 80, 86-h, 148-4-B ve tüm alıntı görevleri buna uyar. DOĞRULANDI (01.12 13:36 Enes: 'şimdi oldu'): link yöntemi X'te alıntı olarak görünüyor. KESİN: Buffer'da metadata.twitter.retweet ASLA kullanılmaz (ne alıntı ne retweet için).

- KURAL 149 NET YÖN (Enes 01.12 14:38: 'okuyucu hiçbir şey öğrenmemiş... hazıra konuyor, bir yön istiyor, direkt görüş istiyor... onların psikolojisini bilerek hazırla'): Takipçi 'bana tek hisse söyle' diyen, hazıra konmak isteyen kitle. HER analiz/akış/veri tweeti: (1) İLK SATIR yönü söyler: hangi taraftayım (yükseliş/düşüş/bekle) ve konu ne, ör. '$MU'da büyük para 2027'ye yükseliş oynuyor, ben de aynı taraftayım.' (2) Ortada veri 1-2 cümle. (3) tek temel gerekçe, doğrudan cümleyle (giriş kalıbı YOK: 'Gerekçem basit.', 'Sebebi şu.', 'Nedeni basit.' gibi AI kalıpları yasak, Enes 01.12 14:40) (ör. yıllık kârın kaç katı, yani ...). (4) [154 ile değişti] tezi hızlandıran ya da bozan tek seviye + görüş; kişisel işlem cümlesi Enes'e sorulmadan yok. YASAK: 'akış tek yönlü değil', 'sabır ister', 'iki ihtimal de var' gibi yönsüz, okuru boşlukta bırakan kapanış; veri yığıp hüküm vermemek. SINIR (değişmedi): 'alın/satın' emri, fiyat hedefi vaadi yok; yön Enes'in kendi duruşu ve davranışıyla anlatılır. Örnek: MU 01.12 14:39 (6b0eb200) eski yönsüz versiyon 6b0e75ce yerine.

- KURAL 151 GÖRSEL YÖNÜ (Enes 01.12 15:00-15:01: 'görsellerimizi hiç beğenmiyorum', seçim 'grafik ağırlıklı', örnek hesaplar Shay Boloor, Serenity (@aleabitoreddit), Wall St Engine, J_tradezZ): Hisse tweetlerinde varsayılan kart kart5.grafik: logo + $T + son fiyat/değişim, yön etiketi (kural 149), en çok 2 satır başlık, kartın yarısı gerçek mum grafiği (sağda fiyat ekseni, hacim, 200g ort., en çok 2 seviye, son fiyat etiketi), altta 3 kilit rakam kutusu. Bu hesapların ortak çizgisi: süssüz, bilgi yoğun, gerçek grafik ve tablo; dekoratif serif/editoryal kart yok. Onların görselleri KOPYALANMAZ, yalnız sadelik ve bilgi yoğunluğu örnek alınır. kart4 editoryal kartlar yalnız grafiği olmayan veri (endeks anketi vb.) için ve kart5 çizgisine taşınana kadar. Kart rakamları metinle birebir (136-B).

- KURAL 151-C GÖRSEL SİSTEMİ ONAYLI (Enes 01.12 15:21: 'bunları beğendim'): 151-B geçerli ve VARSAYILAN. (a) LOGO: her şirketin KENDİ logosu `logo_hq.py` ile (sıra: simple-icons resmi vektör + marka rengi -> nvstly ticker PNG -> eski logo/). Evrenin 94 hissesi + portföy indirildi; eksik: SNDK ONTO FN RBRK IRDM KRMN FLY CBRS (Enes dosya atarsa logo_hq/<T>.png). Uydurma/çizilmiş logo yok; logo yoksa logo karosu kullanılmaz. (b) FİYAT GRAFİĞİ: kart6.app_grafik, gerçek Yahoo verisiyle birebir; atmadan önce son fiyat ikinci kaynakla (UW ohlc ya da haber) kontrol, tutmazsa atma. (c) TEKNİK ANALİZ TWEETİ (141-G ile): teknik yorum YALNIZ Enes'in TA hesaplarından / X'teki en çok beğenilen ve en doğru TA tweetlerinden alınır; o tweetteki çizimin AYNISI ya da çok benzeri (aynı seviyeler, aynı trend çizgisinin başlangıç-bitiş noktaları, aynı formasyon) bizim gerçek verili beyaz mum grafiğimize (kart6.mum_beyaz seviyeler/trend) çizilir. Onların görseli kopyalanmaz ve hesap adı anılmaz (rakip büyütülmez); seviyeler kendi grafiğimizde veriyle doğrulanır, tutmayan seviye çizilmez. Kaynak tweet bulunamazsa TA tweeti atılmaz. (d) HABER/ORTAKLIK: kart6.logo_cift resmi logolarla. (e) BİLANÇO KIYASI: kart5.tablo. (f) KİŞİ FOTOĞRAFI KULLANILMAZ (gerçek kişi fotoğrafı indirilip görsele konmaz, ünlü olsa da); kişi haberinde şirket logosu + sözü metinde. (g) Görselde yorum/başlık cümlesi yok; yön ve yorum metinde (149). kart4/kart5.grafik editoryal kartlar emekli.

- KURAL 154 KİŞİSEL İŞLEM SORULUR (Enes 01.12 16:24: 'Nasdaq'ta yeni poz bekletiyorum diye paylaşmışsın, bunu bilemezsin, bu tarz şeyleri bana soracaksın'): Enes'in kendi işlemi, pozisyonu ya da portföy davranışı (alıyorum, ekledim, satmıyorum, bekletiyorum, küçültüyorum, nakitte duruyorum, pozisyon açtım...) Enes'e SORMADAN ASLA yazılmaz. Yön (149) GÖRÜŞ olarak yazılır: 'bence', 'yükseliş tarafındayım', 'X olmadan yükseliş zor', 'tezi bozan seviye Y'. Kişisel işlem cümlesi gerekiyorsa taslak önce Enes'e gider, 'bunu yapıyor musun?' diye sorulur; Enes onaylarsa ENES_ONAY=1 ile kapıdan geçer. Kapı (duzeltme_kontrol) bu fiilleri yakalar ve DURDURUR. Kural 149'daki '(4) kendi davranışım' maddesi bununla DEĞİŞTİ: (4) artık 'tezi hızlandıran ya da bozan tek seviye + görüş'.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 155-B SES TESTİ SONUÇLARI (Enes 01.12 16:40-16:46, SES_ORNEKLERI.md 'SES TESTİ CEVAPLARI' + 'ENES'İN KENDİ YAZDIĞI KALIPLAR'): (a) Düşüş: olgu + muhtemel sebep + 'bence bu satış mantıklı değil, çünkü ...'. (b) Haklı çıkınca: 'Size X demiştim, ne olduğunu kendiniz görünüz efendim.' / 'Ben diplere yakınız demiştim. Buyrunuz.' (c) Tutmayan tahmin hiç anılmaz. (d) Uzun analiz HÜKÜMLE başlar, sonra nedeni. (e) Hitap: görüşte 'ben', topluluk/grup konusunda 'biz'. (f) Rakam konuya göre: haber/ironide az, bilanço/analizde çok. (g) Ton: ben dili, profesyonel ama samimi, elle yazılmış gibi; art arda aynı kalıpla başlayan tweet yok. (h) Tür akışları ZORUNLU: HABER = olgu -> ne anlama gelir/ne için yapıldı; DÜŞÜŞ = olay -> 'Tez bozulmadıkça düşüşler alım fırsatıdır. Biraz sakin olmakta fayda var.'; BİLANÇO = rakamlar (beklentiyle) -> beğendim/beğenmedim + neden; EĞİTİCİ = 'X şu demektir' -> ne zaman kullanılır -> ne anlama gelir -> önemli noktalar -> 'kullanmanızda fayda var'.
