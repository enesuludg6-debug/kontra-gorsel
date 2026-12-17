# 90 · Veri, kod, kaynaklar, devir

> UNUSUAL WHALES YOK KURALI (Enes 16.12): UW araçları yoksa/hata veriyorsa ya da invest/uw_kapali.txt 'evet' ise invest/UW_YOK.md bu dosyadaki her UW maddesinden önceliklidir; görev durmaz, UW eksik uyarısı yazılmaz.


## 1. Tek doğru kaynak dosyaları
| Bilgi | Dosya |
|---|---|
| Tez olasılıkları ve durumları | `veri/tezler.csv` |
| Hedef ağırlıklar, yanıldım/haklıydım kriterleri, sektör giriş/çıkış kriterleri | `04` §1, §4, §1c |
| Senaryolar | `veri/tezler.csv` (katman = senaryo) |
| Bekleyen kararlar / bilanço soruları / bilanço takvimi | `veri/bekleyen_kararlar.csv`, `veri/bilanco_sorulari.csv`, `veri/bilanco_takvimi.csv` |
| Makro ve dönemsel takvim | `veri/takvim.csv` |
| Tahminler | `09_tahmin_karnesi.md` |
| Kanıtlar | `veri/kanit_defteri.csv` |
| Kuyruklar, oturum sayıları, günün işi, modül tarihleri | `arastirma/plan.json` |
| Havuz | `veri/izinli_hisseler.json` (yoksa portföy hisseleri) |
| İşlemler ve gerçek ağırlıklar | `veri/islem_gunlugu.csv`, `veri/gercek_agirliklar.csv` |
| Fiyatlar | `veri/closes.csv` |

`PANO.md` ile DURUM'un rakam bölümleri `kod/pano.py` tarafından üretilir; elle düzenlenmez.

## 2. Programlar (sayıyı model değil kod hesaplar)
- `pano.py`: PANO.md ve DURUM rakamları
- `ic_baglam.py`: sabah iç bağlam
- `gunun_isi.py`: bugünün modülleri ve bilginin değerine göre iş sırası
- `kurulum_kontrol.py`
- `tahvil_panosu.py`
- `gunluk_bant.py`
- `begeni.py`: beğeni sırası (tez olasılığı + bugünkü fiyatın verdiği pay); oturum özetinin kaynağı
- `goreceli_guc.py`
- `evalp.py`, `golge.py`, `sim.py`
- `karne.py`: Brier
- hisseye özel betikler: `*_kalite.py`, `*_asagi_yon.py`
- `sektor_arz_olcu.py`
- `ters_dcf.py`: ilk kullanımda yazılır

Her yeni betik ilk çalıştırmada elle bir kez doğrulanır.

- `kod/telafi.py`: yarım iş kaydı (ac/kapat/deneme) ve motor eksik kontrolü (10 §8), `veri/yarim_isler.csv`.
- `kod/korelasyon.py`: portföy hisselerinin 20/60/250 gün ortalama ikili korelasyonu → `veri/korelasyon.csv` (80 §8).

## 3. Kaynak kuralları
- **X:** önce twitterapi.io (`invest/x_api`; anahtar `~/.gizli/twitterapi_key`, depoya yazılmaz). Dar sorgu. Yanıtlar ve uzun metinler okunur. Apify yalnız yedektir (maxResults 2). Günde en çok ~12.000 kredi; kredi kaydı `invest/x_api/kredi_log.txt`.
- **Piyasa verisi:** §3-b sırası (Enes 16.12: UW kapanıyor; UW yalnız son yedek). Fiyat yalnız günlük kapanış; 10 dakikalık mum çekilmez. Alpha Vantage tweet tarafıyla ortak, günde ~25 istek; yalnız eksikler ve görüşme dökümleri için.
- **Makro:** FRED ve Hazine CSV'leri önce.
- **SEC:** sec.gov ilk denemede açılmazsa tekrar denenmez. Şirket yatırımcı ilişkileri sayfası, `kod/sec_tablo.py` (data.sec.gov izinliyse), AV tabloları, sec-api ya da last10k özetleri kullanılır.
- **Web:** WebSearch "standard", aramalar aynı turda. Paralı ya da girişli sayfa dolanılmaz.

## 3-b. Unusual Whales yokken (Enes 16.12: "üyeliği bitireceğim, işler ona bağlı olmadan sorunsuz gitsin")
Genel kural ve tweet tarafı: `invest/UW_YOK.md` (tweet sohbeti, 16.12 19:54; ikisi tutarlı, AV bölüşümü portföy 10 / tweet 10). Bu bölüm portföyün ayrıntılı sırasıdır. UW bağlayıcısı ToolSearch'te çıkmazsa ya da hata verirse iş DURMAZ, "Kurulum eksik" sayılmaz; aşağıdaki sıra kullanılır. UW varken de bu sıra geçerlidir (UW yalnız son yedek). Asgariler (kaynak, X araması, kart, oturum) değişmez. Bir veri hiçbir yoldan gelmezse "veri yok (UW kapalı)" yazılır: olumsuz puan değildir, yalnız kanıt sağlamlığını düşürür (60 §9).

**Alpha Vantage bütçesi:** ücretsiz plan, günde 25 istek, tweet tarafıyla ortak. Portföy en çok **10/gün** kullanır (sabah motoru 6, hisse hattı 4); toplu fiyat (REALTIME_BULK_QUOTES) paralı, kullanılmaz. Kullanılan istek sayısı `05`'teki günlük satıra yazılır.

| Veri | 1. yol | 2. yol | 3. yol |
|---|---|---|---|
| Günlük kapanış (`veri/closes.csv`) | `kod/fiyat.py` (Yahoo chart v8; seans sürerken o günün fiyatını yazmaz) | AV TIME_SERIES_DAILY compact: önce 10 portföy hissesi + SPY, günde en çok 6; gelen değer `fiyat.py --elle` | AV GLOBAL_QUOTE ya da WebFetch (şirket/borsa sayfası) → `--elle`. Gelmeyen hisse o gün fiyat ölçüsünde "veri yok" |
| Beta, göreceli güç, korelasyon | `closes.csv`'den kendi hesabımız (değişmez) | — | — |
| Çeyreklik mali tablolar (kalite.py girdisi) | `kod/sec_tablo.py <T>` (SEC XBRL, birincil; 16.12 DELL ile sınandı: UW ile aynı, Beneish artık tam; CIK `veri/cik.json`, yoksa WebSearch ile eklenir) | AV INCOME_STATEMENT + BALANCE_SHEET + CASH_FLOW (3 istek, yalnız hissenin 1. oturumunda) | Şirket bültenleri + 10-Q'ya bölüme özgü WebFetch, rakamlar elle JSON'a |
| Konsensüs, revizyon (80 §2) | AV EARNINGS_ESTIMATES (1 istek; 7/30/60/90 gün revizyonları içinde) | WebSearch kurum notu haberleri | — |
| Kurum notları ve hedefler | WebSearch + haber sayfası (TipRanks/MarketBeat özetleri ikincil sayılır) | AV EARNINGS_ESTIMATES analist sayısı | — |
| İçeriden işlemler (Form 4) | AV INSIDER_TRANSACTIONS (1 istek) | EDGAR Form 4 (sec.gov izinliyse) | openinsider WebFetch |
| Kurumsal sahiplik / 13F | AV INSTITUTIONAL_HOLDINGS (1 istek) | EDGAR 13F | WebSearch |
| Açığa satış | Nasdaq/FINRA ayda iki yayımlanan short interest (WebFetch) | X/haber (iddia olarak) | Ödünç ücreti ve kullanım oranı bulunamazsa "veri yok"; sektör tablosunda "veri yok" |
| Opsiyon akışı, put/call (Ö-1 zayıf kanıt) | AV HISTORICAL_OPTIONS (dünkü zincir: OI, IV, greek; 1 istek) | X'teki akış hesapları (iddia) | Atlanır, "veri yok" |
| SPY IV vade yapısı, GEX (20 §9) | VIX: FRED `VIXCLS`, VIX3M: FRED `VXVCLS` | AV HISTORICAL_OPTIONS SPY (haftalık 1 istek): ATM IV'ler ve OI×gamma kendi hesabımız | Atlanır, vol panosunda "veri yok" |
| Getiri eğrisi, kredi primi | FRED / Hazine CSV (değişmez) | — | — |
| Bilanço takvimi | AV EARNINGS_CALENDAR (haftada 1 istek, 3 ay, bütün hisseler) | Şirket IR sayfası | — |
| Sektör ETF getirileri | `closes.csv` (SMH, IGV, QQQ, SPY sütunları) | — | — |
| Karanlık havuz, piyasa/sektör "tide", sektör akışı | Yok: kullanılmaz, yerine fiyat ve ETF getirisi | — | — |

**İzinler (16.12 durum):** `query1.finance.yahoo.com` ve `data.sec.gov` çalışıyor. `stooq.com` tarayıcı doğrulaması istiyor, kullanılmaz (doğrulama dolanılmaz). `www.sec.gov` (Form 4, 13F, CIK listesi) e-postalı kimlik ister; SEC_UA verilene kadar AV ve WebSearch yolu. `kurulum_kontrol.py` her gün durumu yazar.

## 4. Öncü gösterge sepeti (aylık, her ayın 10-15'i)
`veri/oncu_aylik.csv` ve `kod/oncu.py`. İçerik:
- Tayvan ve Kore tedarikçilerinin aylık gelirleri:
  - optik: InP epitaksi ve lazer (LandMark, VPEC)
  - güç/soğutma: Delta, AVC/Auras
  - sunucu: Wiwynn, Quanta, Foxconn
- TSMC aylık geliri
- Kore yarı iletken ihracatı
- ERCOT/PJM büyük yük verileri

Her gösterge için yıllık değişim, 3 aylık eğilim ve rehberle uyum yazılır. ±%15 sapma haber kartı (25) ve sektör oturumu tetikleyicisidir. Gösterge önce 4-8 çeyreklik geçmişle sınanır; ilişkisi zayıfsa sepetten çıkarılır.

## 5. Devir (yeni hesap ya da sohbet)
`README.md` "Devir kontrol listesi" eksiksiz uygulanır:
- `kod/ic_baglam.py` ve `kod/kurulum_kontrol.py` çalıştırılır.
- Defterlerin özet kartları ve `plan.json` okunur.
- Bilanço soruları, bekleyen kararlar ve kural önerileri okunur.
- **Hesaba özel ayarlar:** izinli alan adları (api.twitterapi.io, fred.stlouisfed.org, home.treasury.gov ve `invest/YENI_HESAP_KURULUM.md` listesi), X anahtarı, bağlayıcılar (UW, AV, Apify), görevler.
- **Görevler:** "Portföy: motor" (yeni oturumlu sabit görev, 07:43), takvimdeki olay görevleri ve tekrarlayan "Portföy: telafi nöbetçisi" (10 §8; tekrarlayan olduğu için devir.py taşımaz, yeni hesapta elle kurulur). Ayrıntı `gorevler.md`.

Eksikler Enes'e tek mesajda sorulur; giderilene kadar günlük mesajda hatırlatılır.


## 3-c. X taraması verimi (Enes 17.12 10:50: "X taramasını daha verimli hale getirmemiz gerek")
Ölçüm (14-17.12): portföy tarafı günde 6.600-25.000 kredi; kredi dönen tweet başına ~15 ve bir aramada 15-20 tweet dönüyor ama 8'i okunuyor; yanıt çağrıları bir günde 2.000 krediye çıktı; etiketsiz aramalar ("ara") ölçülemiyordu; tweet tarafının sabah taraması (148 tweet, ~2.250 kredi) portföyde kullanılmadan aynı konular yeniden aranıyordu.
- **X1 Önce önbellek:** `xara.py` aramadan önce tweet tarafının taramasına (`invest/x_api/tarama_son.json`) ve kendi önbelleğimize (`veri/x_onbellek.jsonl`) bakar; pencere içinde ≥5 eşleşme varsa API'ye gitmez. Önbellekten gelen arama asgari sayıya girer (kaynak aynı kalite: aynı tweetler, aynı tam metin). Aynı gün aynı sorgu ikinci kez API'ye gitmez.
- **X2 Uyarlamalı eşik:** min_faves 'auto': önce 80 (az ve güçlü sonuç = az kredi), <4 sonuçta bir kez 25. Elle min_faves yalnız dar konu için.
- **X3 Pencere:** makro/haber etiketi 24 saat (pazartesi 72), sektör 72 saat. Gereksiz uzun pencere = gereksiz dönen tweet.
- **X4 Kaliteli hesap grupları:** `veri/x_hesaplar.json` (analist, yarı iletken, piyasa, türev). `--hesap <grup> "<konu>"` bir aramada grubun tamamını tarar; 6 zorunlu aramadan en az biri hesap grubuyla yapılır (yüksek sinyal, az gürültü).
- **X5 Tam metin ve yanıt:** `--tweet` önbellekte tam metni olanlar için kredi harcamaz; `--yanit` en çok 10 yanıt yazdırır ve yalnız tartışmalı/çelişkili paylaşımda çağrılır (günde en çok 3).
- **X6 Etiket zorunlu:** her arama etiketle (mak, haber, sek_<sektör>, kurum, olay); etiketsiz arama ölçülemez.
- **X7 Verim karnesi:** deftere kaynak olarak giren tweetler `--kullan <id,id>` ile işaretlenir; `--rapor` günlük kredi, API/önbellek oranı, dönen/kullanılan tweet sayısını verir. Haftalık modülde (80 §2) kullanım oranı <%15 olan sorgu kalıpları ve hesaplar listeden çıkarılır, verimliler sabitlenir.
- **X8 Bütçe kesici:** sabah motoru ~12.000, sektör hattı ~7.000 kredi; %80'de uyarı, bütçe dolunca API yalnız `--taze` ve deftere yazılan gerekçeyle. Asgari arama sayıları önbellek ve hesap grupları sayesinde bütçe içinde kalır; kalmıyorsa düşük puanlı iş ertesi güne (10 §5).
- **X9 Kesilen çıktı:** kredi ve önbellek kaydı çıktıdan ÖNCE yazılır (`| head` ile kesilen çıktıda harcama kaybolmaz).
- **X10 @jukan05 her taramada (Enes 17.12 10:56):** sabah motoru, sektör hattı, olay görevleri ve Enes'in istediği her oturumda X taramasının İLK adımı `xara.py --jukan`: son kontrolden bu yana (en çok 72 saat) bütün paylaşımları, beğeni eşiği olmadan, tarih sırasıyla okunur. Yalnız yeni paylaşımlar döndüğü için ucuzdur. Bu arama 6 zorunlu aramaya sayılmaz; ilgili paylaşım haber kartına (25) ve konunun defterine işlenir, içerik kendi cümlemizle.
