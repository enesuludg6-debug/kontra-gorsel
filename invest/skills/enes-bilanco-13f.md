---
name: "enes-bilanco-13f"
description: "Enes'in X hesabı için bilanço önizleme, bilanço rakam tweeti, 15 dk sonraki bilanço analizi ve çeyreklik 13F yatırımcı serisi hazırlanırken kullanılır."
---

> **KURALLAR (23.11 20:50, kredi tasarrufu):** Bu dosyanın başındaki "!!!" kural blokları kelimesi kelimesine `invest/KURALLAR_TAM.md`'ye taşındı (hiçbiri silinmedi). Güncel kısa liste `invest/KURAL_DIZINI.md` (tur_basi.sh basar). Ayrıntı gerekince ilgili kural grep ile açılır.

> **KURAL 61 (23.11, ÖNCE BUNU UYGULA):** Bu skill ile yazılan her içerik ayrıca `enes-analiz-kalitesi` skill'ine (yoksa `invest/skills/enes-analiz-kalitesi.md`) uyar: konuya özgü mercek, veri kartı, tarihsel karşılaştırma ve senaryo disiplini, zorla bağlantı ve terim yığını yok, uzunluk tavanı. Yayından önce `python3 invest/kalite.py kontrol --tur <TUR>` (1 = atma), atınca `kalite.py kaydet --tur <TUR>`. Bu dosyadaki daha uzun/esnek uzunluk ifadeleri kural 61 tavanlarıyla sınırlıdır.

# Bilanço ve 13F tweetleri

Genel tur kuralları (kontrol, kaynak, yazım, kart, paylaşım, kayıt) için `enes-tweet-turu` skill'i geçerlidir; bu skill onun üstüne bilanço ve 13F'e özel kuralları ekler. Repo `/home/claude/kontra-gorsel/invest`; ayrıntı `DEVIR_TAM.md` (bölüm 4, kesin kural 7 ve 10), kalıplar `ORNEKLER.md`.

## A. Bilanço döngüsü

- KONU FİLTRESİ (kural 46): yalnız yapay zekâ, uzay, Nasdaq/büyük teknoloji şirketleri. Perakende/tüketim/banka/sanayi bilançoları için görev kurulmaz, tweet atılmaz.

Portföy (DOCN RKLB SITM AXON CBRS VRT AVGO) ve ilgi listesi (ON AAOI HOOD TEM CRDO PLTR ISRG ASTS MU + büyük yapay zekâ/yarı iletken/bulut/uzay: NVDA AMD AVGO TSM MSFT GOOGL AMZN META ORCL CRWV SNOW vb.) şirketlerinde öncesi ve sonrası KESİN atılır.

### 0. Konsensüs beklenti tweeti (kural 49)
KURAL 49 (Enes 18.11 22:16: 'bizim yatırımcılık tarzımıza uyan tüm hisseler için bilanço açıklanmadan önce konsensüs beklentilerini tweet at bu şekilde kısaca'): kural 46 alanındaki (yapay zekâ / uzay / Nasdaq teknoloji + portföy, ilgi listesi, büyük takip; WMT 19.11 istisnası dahil) HER bilançodan önce AYRI, KISA bir konsensüs tweeti. Zaman: HAZIRLIK görevi içinde, açıklamadan 30-60 dk önce (önizleme tweeti olsa da ayrıca atılır; 3 saat ticker kuralına takılmaz, Enes'in açık isteği). Kart: kart2.beklenti(ticker, şirket adı, 'Mali YYYY • N. çeyrek', 'GG Ay, açılış öncesi/kapanış sonrası (TSİ ~SS:DD)', [(metrik, konsensüs, alt not)], kaynak, out) — büyük logo + Metrik/Konsensüs tablosu; satırlar gelir + hisse başı kâr (+ şirkete özgü 1-2 KPI ya da şirket rehberi). Metin 2-4 kısa satır, yorumsuz: '$T bu gece/yarın sabah ... bilançosunu açıklıyor. Piyasa beklentisi gelirde X, hisse başı kârda Y.' + varsa şirket rehberi ve opsiyon hareketi tek cümle. Her rakam 2 kaynak. DONGU '- BEKLENTI: T'.

### 1. Önizleme (1 gün önce akşam ya da bilanço günü sabah)
Enes'in 17.11 NVDA isteği bu formatın örneğidir: "çok profesyonel, bilanço tahmincisi gibi, benim aklıma gelmeyen metrikleri de araştır". Tek uzun tweet (Enes flood istemezse). İçerik sırası, başlıksız akan paragraflar:
1. Bağlam cümlesi: ne zaman, neden önemli, hisse son dönemde ne yaptı.
2. Geçen çeyrek: gelir, ana segment, marj, HBK; şirketin kendi rehberini ne kadar aştı. Kaynak: şirketin 8-K/10-Q'su (SEC) + IR.
3. Bu çeyreğin şirket rehberi ve piyasa beklentisi (gelir, HBK, ana segment; Visible Alpha, LSEG, FactSet, Earnings Whispers, Zacks; en az 2 kaynak).
4. BENİM BEKLENTİM: aralıklı rakamlarla (gelir, segment, marj, HBK, sonraki çeyrek rehberi) ve dayanağı (geçmiş rehber aşım büyüklüğü, müşterilerin harcama planları, sektör verisi). Tahmin olduğu açık olsun.
5. Yönü belirleyecek eşikler: "X'in üstü güçlü mesaj, Y'nin altı yavaşlama diye okunur".
6. Çoğu kişinin bakmadığı metrikler (şirkete göre seç): müşteri dağılımı ve yoğunlaşması, alacak ve stokların gelire göre büyümesi (DSO/DIO), faaliyet gideri rehberi, yeni ürün geçişi, bölge/Çin payı ve ihracat kuralı, tedarik taahhütleri, serbest nakit ve geri alım, yönetim değişikliği ve tonu, sektöre özel KPI (bulutta backlog/RPO/güç MW, yazılımda ARR/NRR, perakendede aynı mağaza satışı ve sepet, bankada net faiz marjı).
7. Fiyatlama: hisse ne kadar düştü/yükseldi, son bilanço tepkisi, opsiyonların fiyatladığı hareket (yalnız 2 kaynak tutarlıysa).
8. Görüş cümlesi ("Bence ..." en fazla bir kez) + "rakamlar açıklandığında yayınlayacağım". Soruyla bitmez, al/sat yok.
Kart: `bento` (büyük rakam = gelir tahminim, kutular = segment/marj/HBK tahmin vs piyasa, seri = son çeyrek gelirleri + tahmin).
Tahminleri DONGU'ya yaz; tahmin tuttuysa analizde söylenebilir; tutmadıysa tweette hiç anılmaz (kural 23, yalnız doğru çıkanlar).

### 2. Rakam tweeti (açıklanır açıklanmaz, YORUMSUZ)
Enes'in $CRWV formatı (kesin kural 7):
```
$TICKER 3. ÇEYREK BİLANÇOSU
• Gelir: 3,66 Mr $ / Beklenti: 3,54 Mr $
• Hisse başı kâr: -1,24 $ / Beklenti: -1,55 $
• Düzeltilmiş faaliyet kârı: 379 Mn $ / Beklenti: 246 Mn $
• (şirkete özgü 2-3 metrik)

2026 TAHMİNİ   (ya da "4. ÇEYREK TAHMİNİ")
• Gelir: 13,2 Mr $ / Beklenti: 12,5 Mr $
• Yatırım harcaması: 38 Mr $ / Beklenti: 36 Mr $
```
- Her satır "metrik: gerçek / Beklenti: X". Terimler Türkçe ve sade.
- KAYNAK İSTİSNASI (ONAYLANDI, Enes 17.11 12:58): bilanço RAKAM tweetinde şirketin kendi resmi bülteni (IR sayfası, GlobeNewswire/Business Wire/PR Newswire, SEC 8-K) tek başına yeterli kaynaktır; ikinci kaynak beklenmez. Beklenti rakamları önceden 2 kaynakla doğrulanmış olur. Yayından sonra 10 dk içinde ikinci kaynakla (Reuters/CNBC/Benzinga) teyit; fark varsa Enes'e hemen söyle, gerekirse düzeltme tweeti. Bu istisna YALNIZ bilanço rakam tweeti içindir; analiz ve diğer tüm tweetlerde 2 kaynak kuralı aynen geçerli.
- Kart `skor(ticker, etiket, baslik, [(metrik, beklenti, gerçek, ok)], sonuc, kaynak, out)` ya da `terminal`.
- Açıklama saatini önceden bil; gece 01:00-09:00 arasına düşen bilinen açıklama için ayrı tek seferlik tur kurulur (gece istisnası).
- Mali yıl takvim yılından farklı olabilir (NVDA, TSN): çeyrek adını şirketin mali yılına göre yaz ve kontrol et.

### 3. Kapsamlı analiz (rakam tweetinden 15 dk sonra)
- Sayfanın stiline uyan hisselerde (portföy, ilgi listesi, yapay zekâ/yarı iletken/bulut/uzay/büyük teknoloji) rakam tweetinin hemen ardından `send_later` ile 15 dk sonrasına tek seferlik tur kur; bu otomatik zinciri değiştirmez.
- İçerik: ne iyi, ne kötü, rehber neden önemli, okuyucunun aklındaki soruya cevap ("organik mi, tek seferlik mi, düzeltince ne kalıyor": ne kadar olduğunu 2 kaynakla bul), önizlemedeki tahminlerle kıyas, hisse tepkisi, net görüş. Kart: bento/uclu/panel.
- Bilanço açıklayan portföy hissesinin temel karnesi aynı gün yenilenir (`enes-portfoy-analiz`).

### 4. Takvim ve HIZ PROTOKOLÜ (kesin kural 16, 17.11; Enes: "bulamadın, sonra açıklandı, sonraki tur 5 dk sonra, geç paylaşırız, tweetin değeri kaybolur, bizden önce başkaları paylaşır")
- `invest/takvim.md`: her Pazar 20:00 (sabit görev) gelecek 7 gün, her gün 09:05 ve 10:30 key levels tweetinde güncellenir. Kapsam: portföy, ilgi listesi, büyük yapay zekâ/yarı iletken/bulut/uzay/büyük teknoloji ve piyasayı oynatacak diğerleri (HD, WMT, TGT, DIS, büyük bankalar) + Fed kararı, TÜFE, istihdam, perakende satışlar, FOMC notları, büyük konuşmalar. Her satır: tarih, AÇIKLAMA SAATİ TSİ (IR duyurusu ya da önceki çeyreklerin dakikası; belirsizse "tahmini"), beklenti (2 kaynak), bülten kaynağı URL'si. ABD kış saatinde TSİ = ET + 8 saat.
- Takvime yazılan HER olay için iki tek seferlik görev hemen kurulur (gece 01:00-09:00 dahil):
  a) HAZIRLIK, T-45/60 dk: beklentileri son kez 2 kaynakla doğrula; tweet iskeletini (CRWV formatı, gerçek rakam alanları boş) ve skor kartı kodunu `/tmp/hazir_<ticker>.py` olarak hazır yaz; bülten URL'lerini hazırla; DONGU'ya `HAZIR: <ticker>`.
  b) YAYIN, T-2 dk: en çok 30 dk boyunca 45-60 sn arayla bülten kaynaklarını kontrol et (WebFetch şirket IR haber sayfası / GlobeNewswire / Business Wire / PR Newswire şirket sayfası; WebSearch "<şirket> reports third quarter results"; Yahoo chart `includePrePost=true` ile mesai dışı fiyatta ani sıçrama = açıklama işareti). Bülten bulununca rakamları BÜLTENDEN al (tek kaynak yeterli, yukarıdaki istisna), hazır karta gir, Read ile tek bakış, push, raw URL 200, Buffer shareNow. HEDEF: bülten çıktıktan sonra 3-5 dk içinde yayında. Sonra 10 dk içinde ikinci kaynak teyidi ve 15 dk sonrasına analiz turu.
- Yayın turu otomatik zincirden bağımsızdır, 20 dk kuralına takılmaz; bekleyen otomatik tur yayına ±15 dk denk geliyorsa `update_trigger` ile yayından 20+ dk sonraya kaydırılır.
- Bilanço ve saati belli veri başlıklarında `enes-tweet-turu` bölüm 9'daki "+3 dk tek seferlik tur" yerine bu protokol uygulanır.
- Konferans görüşmesinde rehber değişikliği ya da önemli söz çıkarsa ayrı kısa tweet.

## KURAL 70 — Bilanço hak dağılımı veriyle (F-002, Enes 24.11 09:53 kabul)
- Bilanço tweetleri performans_veri.csv `tur` alanına şu etiketlerle yazılır: BILANCO-BEKLENTI, BILANCO-RAKAM, BILANCO-ANALIZ, BILANCO-DETAY, BILANCO-CAGRI, BILANCO-HAREKET (kayit.py --tur ile).
- perfogren her gün `python3 invest/bilanco_perf.py --gun 30` çalıştırır; her türde en az 3 olgun tweet olunca zayıf türün 1 hakkı güçlü türe kaydırılır. BEKLENTI, RAKAM, ANALIZ en az 1 kalır; kaydırılan hak güçlü türün ikinci tweeti olur (ör. ikinci analiz). Dağılım DURUM.md İÇERİK AYARI 'BILANCO DAGILIM' satırında; bilanço görevleri oradan okur. Toplam yine en fazla 6 (kural 67).

## KURAL 71 — Beklenti tweetinde belirleyici kalem (F-003, Enes 24.11 09:53 kabul)
- Kural 49 beklenti tweeti rakamlardan sonra TEK cümleyle o çeyreği belirleyecek kalemi ve eşiğini ya da iki dalını yazar. Örnek: "Bu çeyrekte belirleyici kalem brüt marj: gelir beklentiyi geçip marj gerilerse sipariş defteri kâra aynı oranda dönmüyor demektir."
- Kalem 2 kaynaklı veriye ve şirket rehberine dayanır; mecaz yok, yasak.py temiz. Beklenti tweetinin geri kalanı yorumsuz kalır.
- Aynı anda kural 66 kaydı: `isler.py ekle TEST-<T>-<GGAA> ... --tur sonuctakip` ve o bilançonun ANALİZ görevine test eklenir; analiz tweeti bu testle açılır.

## KURAL 67 — Bilanço başına tweet tavanı (Enes 24.11 09:47: "bilanço başına en fazla 6 twit hakkın olsun")
- Bir bilanço için toplam EN FAZLA 6 tweet: beklenti, opsiyon, rakam, analiz, detay, görüşme (çağrı), beklenen hareket hepsi bu 6'ya dahil. Eski "en çok 2 tweet + beklenti" sınırı geçersiz.
- 6 tavandır, hedef değil: detay ve çağrı tweetleri yalnız gerçekten yeni bilgi varsa atılır (kural 57 performans verisi). Sayaç: DONGU'daki o tickerın bilanço satırları.

## KURAL 66 — Sonuç takibi (Enes 24.11 09:44)
- Olaydan önce ölçülebilir yorum içeren tweet atıldığı an `isler.py ekle TEST-<T>-<GGAA> ... --tur sonuctakip`; olay açıklanınca o yorumu sınayan analiz tweeti. Bilançoda ANALİZ tweeti testin kalemleriyle açılır (ayrı tweet değil). Ayrıntı: `invest/skills/enes-sonuc-takibi.md` (skill enes-sonuc-takibi).

## B. 13F serisi (kesin kural 10)

- KURAL 46 (Enes 18.11 17:12): 13F tweetinde yalnız fonun yapay zekâ / uzay / teknoloji hamleleri; bu alanda anlamlı hamlesi olmayan fon atlanır. Bilanço önizleme/rakam/analiz de yalnız bu alandaki şirketler için (perakende, banka, sanayi vb. yok).

- Ne zaman: her çeyreğin 13F son gününden sonraki ilk turlarda Enes'e SORMADAN başlar: yaklaşık 14-17 Şubat, 15-18 Mayıs, 14-17 Ağustos, 14-17 Kasım (tatil/hafta sonu ise sonraki iş günü).
- Her otomatik turda 1 kişi, her kişi ayrı tweet; seri o günlerde öncelikli konu, son dakika ve bilanço araya girer.
- Liste (öncelik: en çok merak edilen ve en büyük değişiklik önce): Berkshire Hathaway (Greg Abel), Pershing Square (Bill Ackman), Duquesne (Stanley Druckenmiller), Appaloosa (David Tepper), Soros Fund Management, Third Point (Dan Loeb), Greenlight (David Einhorn), Coatue, Tiger Global, Baupost (Seth Klarman), Himalaya (Li Lu), Pabrai, Icahn, Bridgewater, Lone Pine, Viking + gündemdeki diğerleri. Scion/Michael Burry 10.11.2025'te SEC kaydını sildi, 13F vermiyor: listeden çıkarıldı.
- İçerik: yeni pozisyonlar, tamamen çıkılanlar, en büyük artırma ve azaltmalar (hisse adedi, değer, portföy payı), portföy değeri. Tablo değil düz metin + kart.
- Görüş zorunlu, etiketsiz ("Benim okumam:" yok): hareketin olası mantığı, kişinin bilinen tarzı, piyasa bağlamı, önceki 13F'lerle ortak tema (17.11 serisi temaları: bellek/depolama, Nvidia'da ayrışma, 13F gecikmesi). Gerekirse etiketsiz tek cümle: "Tablo 30 Eylül itibarıyla, sonrasındaki işlemler dosyada yok." 13F yalnız ABD uzun pozisyonlarını gösterir; açığa satış ve yabancı hisseler yok, opsiyonlar dayanak değeriyle görünür.
- "X aldı, siz de alın" dili yok.
- Doğrulama: EDGAR 13F-HR (birincil; sec.gov izin isterse 13f.info EDGAR aynası) + en az 1 haber/izleme kaynağı (mlq.ai, FourWeekMBA, GuruFocus, StockHub, 24/7 Wall St, CNBC, Reuters, Bloomberg, WhaleWisdom, Dataroma, HedgeFollow, Fintel, Valuesider). Aynı yazının başka sitedeki kopyası ikinci kaynak sayılmaz. Tek kaynaklı rakam ve isim atılmaz (rakamsız yön verilebilir), Enes'e "Ne anlama geliyor?"da söylenir. Çeyrek/yıl kontrolü şart (geçen yılın aynı çeyreği sık karışır). Pozisyon değerleri çeyrek sonu fiyatıyladır.
- Kart: panel, bento, uclu, dortlu, ilerleme, editoryal, siralama (son 3'ü tekrar etme).
- Enes'in portföy hisselerinde büyük yatırımcı hareketi varsa (tek kaynaklı bile olsa) Enes'e ayrıca not: ne oldu, doğrulandı mı, "ben olsam" etkisi.
- DONGU: `- 13F SERİSİ: <isim> atıldı / sıradaki: <isim>`. Seri bitince Enes'e kısa özet: kim ne yaptı, ortak temalar.
- `ORNEKLER.md` bölüm 19 kalıbı: [fon + çeyrek] → [en dikkat çekici hareket, rakamla] → [diğer 1-3 hareket] → [görüş: tarz ve piyasayla bağ] → [gerekirse 13F sınırı].
## Kural 22 eklemeleri (17.11 14:35)

- Önizleme tweetine opsiyon piyasasının beklediği hareket (±%X; Barchart / Market Chameleon / OptionCharts + haber, 2 kaynak). Ertesi gün açılıştan sonraki ilk turda "beklenen ±%X, gerçekleşen %Y" (BEKLENEN-HAREKET, şablon 5).
- Portföy ve ilgi listesi bilançolarında analiz tweeti ya da sonraki tur en yakın rakiple panel/dortlu kart (RAKIP, şablon 6; büyüme, brüt marj, ileri F/K, tahmin).
- Bilanço sezonu karnesi: Pazar 14:25 sabit görev; raporlayan oran ilk kez %50 ve %90'ı geçince (SEZON-KARNESI, şablon 19).
- 13F serisi bitince sonraki turda 13F-OZET (şablon 20): en az 3 yatırımcının ortak aldığı/sattığı hisseler.
- Yalnız doğru çıkanlar (kural 23); yanlış rakamda kural 21 düzeltme.

- PERİYOT DEFTERİ (kural 24): 13F çeyrek özeti, sezon karnesi eşikleri `python3 periyot.py kontrol 13f_ozet|sezon_karnesi_50|sezon_karnesi_90`; yapılınca `yap`.

## Kural 25 ve 36 eklemeleri (17.11)
- Rakam tweeti yorumsuz kalır; 15 dk sonraki ANALİZ kural 25'e göre şu soruları cevaplar: ne demek (sade), büyük resim (sektör/yapay zekâ zinciri), faiz/Fed bağlamı gerekiyorsa, piyasaya ve ilgili hisselere etkisi, net düşüncemiz. Etiketli giriş ve paragraf başında "X şu:" yok.
- YAYIN ÖNCELİĞİ (kural 36d): tek oturum sırayla çalışır; bilanço/veri yayını 60 dk içindeyse ağır görevler (teknik analiz, karne, uzun yazı) yayından 15 dk önce bitecek şekilde kısaltılır. Hazırlık/yayın/analiz görevleri bu sohbette send_later (kural 29).
- Bugünlük adet kuralı varsa kayit.py `--hak ayrilan` ile sayaç düşer; blok yalnız kendi tarihinde geçerli (paylaşım günü 01:00'de biter).

## Opsiyon beklenen hareket güvencesi (kesin kural 39)
OPSİYON BEKLENEN HAREKET GÜVENCESİ (kural 22n eki, Enes 17.11 23:47: "opsiyon piyasası tahminleri vardı, Nvidia için paylaştın mı, paylaşmadıysan neden, sistemdeki sıkıntıyı çöz").
- Sorun: 22n kuralı 14:35'te geldi, NVDA önizlemesi 12:22'de çıkmıştı; opsiyon verisi ancak 21:07 bağlam tweetinde girdi. Kural "önizlemeye ekle" diyordu ama önizleme zaten çıktıysa ne olacağı ve kontrol eden bir adım yoktu; ertesi gün kıyas görevi de yalnız yayın görevinin içinde kurulacaktı (yayın aksarsa kaybolur).
- Çözüm: (a) Takvimdeki her bilanço (portföy, ilgi listesi, büyük isimler, piyasayı oynatan TGT/WMT/HD vb.) için açıklamadan ÖNCE en az bir tweette opsiyonların fiyatladığı hareket (±% ve mümkünse dolar karşılığı, 2 kaynak) yer alır: önizleme varsa onda; önizleme önceden çıktıysa ya da yoksa günün başlıkları (10:30) / bağlam tweeti / ayrı kısa tweette. Atılınca DONGU'ya "- OPSIYON: <T> ±%X (kaynaklar)" satırı. (b) `tur_basi.sh` bugün ve yarın bilançosu olup DONGU'da OPSIYON satırı olmayanları "EKSİK OPSİYON" diye yazar; ilk uygun tur onu tamamlar. (c) Hazırlık görevi (T-60) OPSIYON satırını kontrol eder; yoksa veriyi bulur, Enes'e yazar ve yayından önce kalan tur/tweet ile atılmasını sağlar. (d) Ertesi gün "Beklenen hareket: <T>" kıyas görevi HAZIRLIK görevinde kurulur (yayın görevine bırakılmaz); kıyasta yalnız gerçek hareket ile opsiyon fiyatlaması karşılaştırılır (kural 23: kendi tutmayan tahminlerimiz anılmaz).

## Bilanço görüşmesi tweetleri (kesin kural 40)
BİLANÇO GÖRÜŞMESİ (KAZANÇ ÇAĞRISI) TWEETLERİ (kesin kural 40, Enes 18.11 00:31: "bilanço açılış öncesi açıklandıysa aynı gün, kapanışta açıklandıysa bir sonraki gün bilançonun kazanç çağrılarını dinleyeceksin ya da transkriptine ulaşacaksın ve onunla alakalı önemli yerleri tweet atacaksın; birkaç önemli yer varsa hepsini ayrı ayrı tweetlere böl, tek tweete hepsini atma").
- Kapsam: bilanço döngüsündeki bütün şirketler (portföy, ilgi listesi, büyük yapay zekâ/yarı iletken/bulut/uzay/teknoloji, piyasayı oynatan perakende/banka vb.).
- Zaman: açılış öncesi açıklanan bilançoda AYNI GÜN (görüşme bitip transkript çıkınca, genelde görüşmeden 1-3 saat sonra); kapanış sonrası açıklananda ERTESİ GÜN (sabah 11:00-12:30 arası, transkript hazır olur).
- Kaynak: transkript (şirket IR webcast/transkript, Motley Fool, Seeking Alpha, Investing, Yahoo, Quartr) + en az 1 haber (Reuters, CNBC, Bloomberg, Barron's). Her rakam ve iddia 2 kaynak; tek kaynaktaki söz tweete girmez, Enes'e not.
- İçerik: görüşmenin rakam tweetinde OLMAYAN önemli yerleri: rehberin dayanağı, talep/sipariş/backlog yorumu, marj açıklaması, yeni ürün/geçiş takvimi, müşteri yoğunlaşması, Çin/ihracat, sermaye harcaması ve geri alım, yönetim değişikliği, analist sorularında öne çıkan konu. Her önemli konu AYRI TWEET (2-4 tweet; tek konu varsa tek tweet). Her tweet: ne dendi (yönetimin sözünü kendi cümlemizle aktar; doğrudan alıntı en çok 1 kısa ifade, 15 kelimeden az) + ne demek + etkisi + net düşüncemiz (kural 25). Etiketli giriş, "X şu:", deyim yok.
- Sıra ve aralık: en önemli konu ilk; tweetler arasında 20-30 dk (send_later zinciri, aynı görev adı + sıra no). Bu tweetler Enes isteğidir, günlük tweet sınırına takılmaz.
- NETLEŞTİRME (Enes 18.11 01:05): "ertesi gün" = TSİ ile bilançonun açıklandığı gecenin SABAHI. Ör. Nvidia 00:10-00:20 TSİ açıkladı, görüşme 01:00 → görüşme tweetleri aynı sabah (09:30-12:00 arası; transkript hazır olunca). Açılış öncesi bilançoda görüşme tweetleri aynı gün, görüşmeden sonra.
- Kurulum: bilançonun YAYIN görevi (rakam tweetinden sonra) ya da 10:30 günün başlıkları görevi "Çağrı: <T>" send_later görevini kurar (aynı ad varsa kurma). DONGU'ya her tweet için "- CAGRI: <T> <konu>"; `tur_basi.sh` dün/bugün bilançosu olup CAGRI satırı olmayanları "EKSİK CAGRI" diye yazar.

## Bilanço detay tweetleri (kesin kural 41)
BİLANÇO DETAY TWEETLERİ (kesin kural 41, Enes 18.11 00:57: "insanlar bilançolardan sonra bilançonun detaylarıyla ilgili böyle şeyler paylaşıyor, senin de benzerlerini her bilançodan sonra paylaşmanı istiyorum; en az iki, en fazla yedi, ne kadar önemli şey bulursan o kadar; illa bu örnekler gibi olmak zorunda değil, farklı şeyler bulup farklı şekillerde de yapabilirsin").
- NE: rakam tweetinin (yorumsuz) ve 15 dk sonraki analizin ÖTESİNDE, bilançonun içinden çıkan, çoğu kişinin bakmadığı somut detaylar. Kaynak belgeler: basın bülteninin tabloları, CFO yorumu (CFO commentary), 10-Q/10-K, yatırımcı sunumu slaytları, segment tabloları, nakit akış tablosu, bilanço (varlık/borç), taahhütler dipnotu, müşteri yoğunlaşması notu, rehber dipnotları.
- ÖRNEK TÜRLER (17.11 Nvidia örnekleri + daha fazlası; her bilançoda şirkete göre seç, hep aynı türleri kullanma): (1) taahhütler/sipariş defteri değişimi (Nvidia: tedarik taahhütleri 279 → 390 Mr $, toplam 366 → 518 Mr $, çoğu çok yıllık bellek alımı); (2) serbest nakit akışı ve nakit dönüşümü (çeyreklik sıçrama, analist yıllık tahmin serisi); (3) müşteri grubu/segment kırılımı ve yıllık değişim (Nvidia slaytı: büyük bulut 35,1 → 60,1; yapay zekâ bulutları, sanayi ve kurumsal 16,1 → 47,5 Mr $); (4) koşullu/riskli anlaşmalar (Nvidia: neo-bulut koşullu anlaşmaları 36 → 32 Mr $); (5) yeni ürün geçiş hızı ve yönetimin yazılı ifadesi; (6) marj köprüsü (neden düştü/arttı), faaliyet gideri rehberi; (7) alacak, stok, tedarik günleri; (8) geri alım, temettü, nakit/borç; (9) coğrafya/Çin payı; (10) en büyük müşteri payları (%10 üstü müşteriler); (11) rehberin içindeki takvim etkisi (ekstra hafta gibi); (12) önceki çeyrek rehberine göre aşım geçmişi; (13) hisse bazlı ödeme ve seyrelme; (14) şirkete özgü KPI tablosu (backlog, RPO, ARR, NRR, aynı mağaza satışı, sepet, trafik vb.).
- KAÇ TANE: en az 2, en çok 7; sayıyı önem belirler (az ama güçlü olan iyi). Her detay AYRI TWEET. Kural 40 görüşme tweetleriyle aynı konuyu tekrar etme (detaylar belgeden, görüşme tweetleri yönetimin sözlerinden).
- NASIL: her tweet kendi kartıyla (rakamı gösteren grafik: iki dönem çubuk, seri, kırılım; slayt/tablo görüntüsü KOPYALANMAZ, kendi kartımız çizilir) + kural 25 (ne demek, neden önemli, büyük resim, hisselere/zincire etkisi, net düşünce). İlk satır durdurmalı (rakam ya da tezat). Etiketli giriş, "X şu:", deyim, emoji, hashtag yok; X'teki başka hesapların tweeti kopyalanmaz/çevrilmez, kendi cümlemizle ve kendi açımızla.
- KAYNAK: şirketin kendi resmi belgesinden (bülten, CFO yorumu, 10-Q, sunum, SEC) doğrudan okunan rakam tek başına yeterli (kural 16 gibi; belge adı kartın kaynak satırında). Belgeye ulaşılamaz ve rakam yalnız ikinci elden (X görüntüsü, haber) geliyorsa en az 2 bağımsız kaynak. Enes'in ilettiği belge görüntüsü belge sayılır ama yine bir haber/ikinci platformla teyit edilir. Analist tahmini serileri (ör. Fiscal.ai FCF tahminleri) tahmin olduğu açıkça yazılarak ve 2 kaynakla.
- ZAMAN: rakam ve analiz tweetlerinden hemen sonra, belgeler ulaşılabilir olduğu anda (gece de dahil, bekleme yok).
- NETLEŞTİRME (Enes 18.11 01:05): detay tweetleri için BEKLEME YOK. Bilanço ne zaman açıklanırsa açıklansın, belgeler (bülten, CFO yorumu, sunum, 10-Q) ulaşılabilir olduğu anda analiz tweetinden sonra başlar; gece bilançolarında da 01:00-09:00 paylaşım yasağı bu tweetler için UYGULANMAZ (kural 16 gece istisnası gibi). Tweetler arası aralık serbest (kural 42). Ertesi sabaha bırakılmaz. Tweetler arası aralık serbest (kural 42); 18:00-21:00 dilimine düşen 21:00 sonrasına kayar; görüşme tweetleriyle (kural 40) sırayla ve iç içe değil.
- KURULUM: bilançonun YAYIN görevi (ya da 10:30 günün başlıkları görevi) "Detay: <T>" send_later görevini kurar (aynı ad varsa kurma); görev ilk tweeti atar, kalanları "Detay: <T> (2)" ... zinciriyle kurar ve her mesaja taslak + kaynak yazar. DONGU'ya her tweet için "- DETAY: <T> <konu>"; `tur_basi.sh` dün/bugün bilançosu olup DETAY satırı 2'den az olanları "EKSİK DETAY" diye yazar. Bu tweetler Enes isteğidir; günlük tweet sınırına takılmaz.

## İş defteri ve sohbet devri (kesin kural 43)
İŞ DEFTERİ VE SOHBET DEVRİ GÜVENCESİ (kesin kural 43, Enes 18.11 01:29: "başka sohbete geçince bazı şeyler o tarafa geçmedi çünkü o sohbette hiç NVDA bilançosunu konuşmamıştık; sorunu tamamen anla ve çöz, bundan sonraki sohbet değişikliklerinde de hallolsun").
- SORUNUN KÖKÜ (18.11 tespiti): (1) devam eden işlerin durumu (ne yapıldı, ne bekliyor, ne iptal) yalnız sohbet geçmişinde ve görev mesajlarındaydı; yeni sohbet bunları göremez. (2) Elle yazılmış "bekleyen görevler" listesi eksik/yanlış kaldı. (3) Enes'in bir cümlesi fazla geniş yorumlandı ("bu bilanço için atman gereken bir şey kalmadı" = yalnız DETAY tweetleri; görüşme tweetleri de yanlışlıkla iptal edildi) ve bu yanlış karar kayda geçtiği için yeni sohbet de aynen uyguladı.
- ÇÖZÜM 1 — İŞ DEFTERİ: zamanı belli her tek seferlik iş invest/is_defteri.json'da durur (python3 invest/isler.py). Bilanço takvime girer girmez `python3 invest/isler.py bilanco <T> <YYYY-MM-DDTHH:MM> <acilis_oncesi|kapanis_sonrasi> [görüşme HH:MM]` ile 7 adım eklenir: opsiyon (39), hazırlık, yayın, analiz, detay (41), çağrı (40), beklenen hareket (22n). Veri yayınları ve Enes'in istediği zamanlı işler `isler.py ekle` ile. send_later kurulunca `isler.py durum <id> kuruldu --trigger <trig>`, iş bitince `durum <id> yapildi --not "saat, Buffer id"`.
- ÇÖZÜM 2 — İPTAL KURALI: Enes bir şeyi iptal ettiğinde YALNIZ açıkça söylediği kapsam iptal edilir; birden fazla işi kapsayabilecek cümlede EN DAR yorum alınır. İptal `isler.py durum <id> iptal --soz "Enes'in aynen sözü"` ile yazılır (söz olmadan iptal kaydı reddedilir). İptal edilen her iş Enes'e tek satırda adıyla söylenir; emin olunmayan kısım iptal edilmez ve "X devam ediyor" denir.
- ÇÖZÜM 3 — DEVİR: yeni sohbet (HESAP_DEVRI.md "SOHBET DEVRİ") açık işleri hafızadan değil `python3 invest/isler.py devir` çıktısından kurar; list_triggers ile karşılaştırır, eksikleri kurar; sonra Enes'e açık işleri tek tek (saat + ad) listeler. Eski sohbet "dur" denince görevlerini kapatır ama defter aynen kalır.
- ÇÖZÜM 4 — GÜNLÜK KONTROL: tur_basi.sh her turda `isler.py kontrol` çalıştırır; zamanı geçip yapılmamış iş "EKSIK IS" diye çıkar ve o tur önce onu tamamlar ya da Enes'e yazar. Sabah 09:00 kontrolü `isler.py devir` ile list_triggers'ı karşılaştırır.
- ÇÖZÜM 5 — KONUŞMADAKİ KARARLAR: Enes'in sohbette verdiği her karar (tek bilanço, tek hisse, tek gün için olanlar dahil) ilgili defter satırının "not" alanına ve DONGU'ya aynen yazılır; kalıcı kural ise DEVIR_TAM'a. "Bu sohbette konuşuldu, kayda gerek yok" diye bir şey yoktur.

## Detaylı analiz yazısı (kesin kural 45, Enes 18.11 07:40: "hisse analizi veya bilanço sonrası analiz yazılarımız çok çok daha detaylı olmalı ... çok detaylı çok kaynaklı")
KAPSAM: bilanço sonrası ANALİZ tweeti ve bir hisse üzerine her analiz/uzun görüş yazısı. (Yorumsuz rakam tweeti, detay ve görüşme tweetleri kendi kurallarıyla kalır.)
- UZUNLUK: tek uzun tweet, 10-15 kısa paragraf (yaklaşık 2000-4000 karakter). Kısa, yüzeysel analiz atılmaz; veri toplanamadıysa analiz 15 dk yerine en geç 45 dk'ya kayar, aceleye getirilmez.
- KAYNAK: en az 6 bağımsız kaynak, en az 4 farklı türden: (1) şirket belgesi (bülten tabloları, 8-K/10-Q, yatırımcı sunumu, CFO yorumu), (2) görüşme transkripti ya da canlı özeti (görüşme bitmediyse atlanır), (3) en az 2 haber kuruluşu (Reuters, CNBC, Bloomberg, AP, WSJ, FT, Barron's), (4) analist tepkisi (en az 2 kurumun not/hedef değişikliği: TheFly, StreetInsider, MarketBeat, Benzinga, TipRanks), (5) konsensüs/veri sitesi (LSEG, Zacks, FactSet, StockAnalysis, Yahoo), (6) gerekiyorsa sektör/rakip kaynağı. Her rakam yine 2 kaynak (kural 3); tek kaynak tweete girmez. DONGU satırına kaynakların tamamı yazılır; Enes'e mesajda kaynak listesi (link) verilir.
- İÇERİK (KONTROL LİSTESİ, SABİT SIRA DEĞİL; Enes 18.11 07:44: "yapısını sürekli kopyalama"): her analiz kendi konusuna göre farklı akışla kurulur; tek ana tezle aç, rakamları düşüncenin kanıtı olarak cümlelere yerleştir, olayları rakiplere/zincire bağla, iki tarafı dürüstçe tart, akılda kalan net bir hükümle kapat (ruh örneği ORNEKLER.md 22). Aşağıdaki başlıklar yazıda bulunmalı ama sırası, paragraf sayısı, açılış ve kapanış her seferinde değişir (etiketsiz düz paragraflar; veri yoksa atlanır, uydurma yok):
  1. Açılış: tek cümlelik net tespit (rakam ya da tezat).
  2. Beklenti ve gerçek: gelir, hisse başı kâr ve şirkete özgü 2-3 ana KPI; önceki çeyrek ve geçen yılın aynı çeyreğiyle.
  3. Büyümenin kaynağı: segment/ürün/coğrafya kırılımı, organik ve satın alma payı, fiyat ve hacim, tek seferlik kalemler, düzeltilmiş ile GAAP farkı.
  4. Marjlar: brüt ve faaliyet marjı, neden değişti (maliyet kalemleri, karışım, ölçek).
  5. Nakit ve bilanço: serbest nakit akışı, yatırım harcaması, nakit/borç, geri alım ve temettü, stok ve alacak değişimi.
  6. Rehber: şirketin tahmini ile beklenti, ima ettiği büyüme ve marj, değişikliğin sebebi.
  7. Yönetimin sözü: bülten ve (bittiyse) görüşmeden en önemli 2-3 nokta; görüşme tweetleriyle aynı cümleyi tekrar etmez.
  8. Analist tepkisi: kaç kurum hedef/not değiştirdi, yön ve ortalama, öne çıkan gerekçe.
  9. Hisse tepkisi: ilk tepki, opsiyonların fiyatladığı hareketle kıyas, son 4 çeyreğin bilanço tepkileri.
  10. Değerleme: ileri F/K ya da EV/satış (şirkete uygun olan), kendi 3-5 yıllık geçmişine ve 2-3 rakibe göre ("kendi geçmişine göre yüksek/düşük"; ucuz/pahalı ve hedef fiyat yok).
  11. Rakip ve zincir etkisi: rakipler, tedarikçiler, müşteriler, sektör için ne söylüyor.
  12. Riskler ve izlenecekler: sonraki çeyrekte bakılacak 2-3 somut KPI/eşik.
  13. Net görüş (kural 25): ne demek, büyük resim, gerekiyorsa faiz/Fed, piyasaya etkisi, bizim düşüncemiz.
- BİLANÇO DIŞI HİSSE ANALİZİ: aynı derinlik; 2-3. maddelerin yerine iş modeli + son 4-8 çeyrek trendi, ayrıca içeriden alım/satım ve kurumsal sahiplik (13F) ve katalizör takvimi.
- GÖNDERMEDEN ÖNCE `python3 invest/yasak.py` (kural 11-B, Enes 18.11 14:55; 'Benim görüşüm:' ve 'Not:' yasak).
- GÖNDERMEDEN ÖNCE KONTROL: 13 maddeden en az 10'u var mı, kaynak ≥6 ve tür ≥4 mü, her rakam 2 kaynaklı mı, yasak kalıp (etiketli giriş, al/sat, emoji, soru ile bitiş) var mı. Eksikse tamamla, sonra at.
- Kart: panel/bento/uclu (son 3 düzen kuralı); kartta en önemli 3-4 rakam.

## Hesap kopyasından birleştirilen satırlar (29.11 senkron; repo esas)
> **23.11.2026 GÜNCELLEMESİ (ÖNCE BUNU UYGULA):** Bu skill ile yazılan her içerik `enes-analiz-kalitesi` skill'ine (kural 61-65) ve `invest/KURAL_DIZINI.md`'ye uyar. Bilanço için uygun kalıplar: G beklenti farkı (beklenen ve gelen rakam yan yana; hisse rakama değil beklentiye tepki verir), I nakit ve sermaye izi (serbest nakit, yatırım harcaması/gelir, seyrelme), M sonraki tarih, D/K değer hesabı ve tersine hesap; birleşme/satın almada D birleşme farkı (teklif oranı × alıcının fiyatı ile hedefin fiyatı arasındaki fark). Bilanço RAKAM tweeti (BILANCO-RAKAM) kalıp zorunluluğundan muaftır ve hızlı moddadır; derinlik 15 dk sonraki BILANCO-ANALIZ tweetine (tavan 1.200 karakter, en az bir ikinci katman veri, kural 65). Kapanış "bilançoda ilk bakacağım satır" gibi rapor diliyle ya da her seferinde "takip edeceğim" ile kurulmaz (64, 64-B); verinin vardığı sonuçla biter. Bir turda 2 bilanço tweeti varsa ikincisi Buffer'da ~12 dk sonraya zamanlanır.
- KONU FİLTRESİ (kesin kural 46, Enes 18.11 17:12): bilanço önizleme, rakam, analiz, detay ve görüşme tweetleri yalnız yapay zekâ, uzay ve Nasdaq/büyük teknoloji şirketleri için. Perakende/tüketim, banka, sanayi, ilaç bilançoları için görev kurulmaz, tweet atılmaz.
- DERİNLİK VE KAYNAK: analiz kesin kural 45'e göre ÇOK DETAYLI ve ÇOK KAYNAKLI yazılır (10-15 paragraf, en az 6 kaynak / 4 tür, 13 maddelik sıra); ayrıntı bu skill'in sonundaki "Detaylı analiz yazısı" bölümünde. Veri toplanamadıysa analiz en geç 45 dk'ya kayar.
- 6 tavandır, hedef değil: detay ve çağrı tweetleri yalnız gerçekten yeni bilgi varsa atılır. Sayaç: DONGU'daki o tickerın bilanço satırları.
- perfogren her gün `python3 invest/bilanco_perf.py --gun 30` çalıştırır; her türde en az 3 olgun tweet olunca zayıf türün 1 hakkı güçlü türe kaydırılır. BEKLENTI, RAKAM, ANALIZ en az 1 kalır; kaydırılan hak güçlü türün ikinci tweeti olur. Dağılım DURUM.md İÇERİK AYARI 'BILANCO DAGILIM' satırında; bilanço görevleri oradan okur. Toplam yine en fazla 6.
- Aynı anda kural 66 kaydı (skill enes-sonuc-takibi): `isler.py ekle TEST-<T>-<GGAA> ... --tur sonuctakip` ve o bilançonun ANALİZ görevine test eklenir; analiz tweeti bu testle açılır.
- KURAL 46: 13F tweetinde yalnız fonun yapay zekâ / uzay / teknoloji hamleleri anlatılır; bu alanda anlamlı hamlesi olmayan fon (ör. Baupost, Pabrai, Icahn) atlanır.
## C. Kural 22 eklemeleri (17.11 14:35)
- Önizleme tweetine opsiyon piyasasının beklediği hareket (±%X; Barchart / Market Chameleon / OptionCharts + haber, 2 kaynak). Ertesi gün açılıştan sonraki ilk turda "beklenen ±%X, gerçekleşen %Y" (BEKLENEN-HAREKET, `invest/sablonlar.md` şablon 5).
- PERİYOT DEFTERİ (kural 24): 13F çeyrek özeti ve bilanço sezonu %50/%90 eşik tweetleri `python3 invest/periyot.py kontrol 13f_ozet|sezon_karnesi_50|sezon_karnesi_90` ile kontrol edilir; yapılınca `yap`.
## Bilanço sonrası seri: zamanlama (kural 40-41, Enes 18.11 00:57 + 01:05)
- DETAY TWEETLERİ (belgeden: bülten tabloları, CFO yorumu, 10-Q, sunum): BEKLEME YOK. Bilanço ne zaman açıklanırsa açıklansın, belgeler ulaşılabilir olduğu anda analiz tweetinden sonra başlar; gece bilançolarında 01:00-09:00 paylaşım yasağı bu tweetlere uygulanmaz. En az 2, en çok 7; her detay ayrı tweet; arası 15-25 dk. Taslaklar tek dosyada (invest/taslak/<ticker>_detay_<tarih>.md) hazırlanır, "Detay: <T>" zinciri atılmamış ilk bölümü atar. CFO yorumu SEC'de: sec.gov/Archives/edgar/data/0001045810/<accession>/q3fy27cfocommentary.htm gibi; arama sonuçlarında "CFO commentary" ile bulunur.
- Tür örnekleri: taahhütler/sipariş defteri; serbest nakit ve geri alım; müşteri/segment kırılımı; garantiler ve koşullu anlaşmalar; alacak/stok/tahsil süresi; Çin/coğrafya; marj köprüsü ve gider rehberi; rehberdeki takvim etkisi; seyrelme; şirkete özgü KPI. Her tweet kendi kartımızla (slayt kopyalanmaz) + kural 25 yorum. Şirket belgesinden doğrudan okunan rakam tek başına yeterli.
- GÖRÜŞME TWEETLERİ (yönetimin sözleri, transkript): açılış öncesi bilançoda AYNI GÜN görüşmeden sonra; kapanış sonrası (TSİ gece) bilançoda o gecenin SABAHI 09:30-12:00 (ör. Nvidia 00:20 açıkladı, görüşme 01:00 → aynı sabah). Her önemli konu ayrı tweet, 2-4 tane, detay tweetleriyle aynı konu tekrar edilmez.
## Bilanço detay tweetleri (kesin kural 41, Enes 18.11 00:57)
- Her bilançodan sonra rakam tweeti ve analizin ÖTESİNDE, bilançonun içinden çıkan ve çoğu kişinin bakmadığı somut detaylar: EN AZ 2, EN ÇOK 7, sayıyı önem belirler; HER DETAY AYRI TWEET.
- Kaynak belgeler: bülten tabloları, CFO yorumu, 10-Q/10-K, yatırımcı sunumu, segment/nakit akış/bilanço tabloları, taahhütler dipnotu, müşteri yoğunlaşması notu.
- Tür örnekleri (hep aynıları değil, şirkete göre): taahhütler/sipariş defteri değişimi; serbest nakit akışı sıçraması; müşteri grubu/segment kırılımı ve yıllık değişim; koşullu/riskli anlaşmalar; yeni ürün geçiş hızı; marj köprüsü ve gider rehberi; alacak/stok; geri alım ve nakit/borç; coğrafya/Çin; %10 üstü müşteriler; rehberdeki takvim etkisi (ekstra hafta); aşım geçmişi; seyrelme; şirkete özgü KPI tablosu.
- Her tweet kendi kartıyla (sayfa/slayt kopyalanmaz, kendi grafiğimiz) + kural 25 yorum (ne demek, neden önemli, zincire/hisselere etkisi, net düşünce). İlk satır durdurmalı; etiketli giriş, deyim, emoji yok; X'teki tweetler kopyalanmaz, kendi açımızla yazılır.
- Kaynak: şirketin kendi resmi belgesinden doğrudan okunan rakam tek başına yeterli (belge adı kartın kaynak satırında); yalnız ikinci elden gelen rakam 2 bağımsız kaynakla. Analist tahmin serileri "tahmin" diye ve 2 kaynakla.
- Zaman: gece bilançolarında ertesi sabah 09:30'dan, gün içinde analizden 30 dk sonra; tweetler arası 20-30 dk; 18-21 dilimine düşen 21:00 sonrasına kayar; görüşme tweetleriyle (kural 40) aynı konu tekrar edilmez.
- Kurulum: yayın ya da 10:30 görevi "Detay: <T>" send_later görevini kurar; ilk tweet atılır, kalanlar "Detay: <T> (2)"... zinciriyle. DONGU'ya "- DETAY: <T> <konu>"; `tur_basi.sh` "EKSİK DETAY" uyarır. Bu tweetler günlük tweet sınırına takılmaz.
## Bilanço görüşmesi tweetleri (kesin kural 40, Enes 18.11 00:31)
- Açılış öncesi açıklanan bilançoda AYNI GÜN (görüşmeden 1-3 saat sonra), kapanış sonrası açıklananda ERTESİ GÜN (11:00-12:30) kazanç çağrısı transkripti (Motley Fool, Seeking Alpha, Investing, Yahoo, Quartr, şirket IR) + en az 1 haber okunur.
- Rakam tweetinde olmayan önemli yerler (rehberin dayanağı, talep/backlog, marj, yeni ürün takvimi, müşteri yoğunlaşması, Çin, sermaye dağıtımı, yönetim, analist sorularında öne çıkan konu) HER KONU AYRI TWEET (2-4; en önemlisi ilk, kalanlar 20-30 dk arayla send_later). Tek tweete hepsi konmaz.
- Her tweet kural 25 (ne dendi kendi cümlemizle, ne demek, etkisi, net düşünce), 2 kaynak, doğrudan alıntı en çok 1 kısa ifade, etiketli giriş ve deyim yok.
- Yayın görevi ya da 10:30 görevi "Çağrı: <T>" görevini kurar; DONGU'ya "- CAGRI: <T> <konu>"; `tur_basi.sh` "EKSİK CAGRI" uyarır.
## Rakam tweeti formatı (O-011, Enes 18.11 00:24)
- Bilanço rakam tweeti CRWV formatından asla eksik çıkmaz (gelir, HBK, şirkete özgü 2-3 metrik, "X. ÇEYREK TAHMİNİ"). Bülten açılamazsa ilk bakılacak yer Yahoo Finance canlı blogu ve CNBC; tek kaynakta kalan satır 2-3 dk içinde teyit edilip tam format atılır, yerine başka satır konmaz.
## Opsiyon beklenen hareket güvencesi (kesin kural 39, Enes 17.11 23:47)
- Takvimdeki her bilanço için açıklamadan ÖNCE en az bir tweette opsiyonların fiyatladığı hareket (±%, mümkünse dolar karşılığı, 2 kaynak) yer alır: önizlemede; önizleme önceden çıktıysa ya da yoksa günün başlıkları (10:30), bağlam tweeti ya da ayrı kısa tweet. Atılınca DONGU'ya "- OPSIYON: <T> ±%X (kaynaklar)".
- `tur_basi.sh` bugün/yarın bilançosu olup OPSIYON satırı olmayanları "EKSİK OPSİYON" diye yazar; ilk uygun tur tamamlar.
- HAZIRLIK görevi (T-60) OPSIYON satırını kontrol eder ve ertesi gün 17:45 "Beklenen hareket: <T>" kıyas görevini kurar (yayın görevine bırakılmaz; aynı ad varsa kurulmaz). Kıyasta gerçek hareket opsiyon fiyatlamasıyla karşılaştırılır; kendi tutmayan tahminlerimiz anılmaz (kural 23).
## Kural 25, 29 ve 36 eklemeleri (17.11)
- Rakam tweeti yorumsuz kalır; 15 dk sonraki ANALİZ kural 25'e göre şu soruları cevaplar: ne demek (sade), büyük resim (sektör/yapay zekâ zinciri), faiz/Fed bağlamı gerekiyorsa, piyasaya ve ilgili hisselere etkisi, net düşüncemiz. Etiketli giriş, paragraf başında "X şu:" ve deyim yok.
- Hazırlık, yayın, analiz ve beklenen hareket görevleri bu sohbette send_later (kural 29); mesaj "HESAP=A ..." ile başlar.
- YAYIN ÖNCELİĞİ (kural 36): tek oturum sırayla çalışır; yayın 60 dk içindeyse ağır görevler yayından 15 dk önce bitecek şekilde kısaltılır.
- Kayıt `CS=<oturum> python3 invest/kayit.py ... --hak ayrilan`; bugünlük adet bloğu yalnız kendi tarihinde geçerli (paylaşım günü 01:00'de biter).
- KAYNAK: en az 6 bağımsız kaynak, en az 4 farklı türden: (1) şirket belgesi (bülten tabloları, 8-K/10-Q, yatırımcı sunumu, CFO yorumu), (2) görüşme transkripti ya da canlı özeti (görüşme bitmediyse atlanır), (3) en az 2 haber kuruluşu (Reuters, CNBC, Bloomberg, AP, WSJ, FT, Barron's), (4) analist tepkisi (en az 2 kurumun not/hedef değişikliği: TheFly, StreetInsider, MarketBeat, Benzinga, TipRanks), (5) konsensüs/veri sitesi (LSEG, Zacks, FactSet, StockAnalysis, Yahoo), (6) gerekiyorsa sektör/rakip kaynağı. Her rakam yine 2 kaynak; tek kaynak tweete girmez. DONGU satırına kaynakların tamamı yazılır; Enes'e mesajda kaynak listesi (link) verilir.
- İÇERİK SIRASI (etiketsiz, düz paragraflar; veri yoksa o paragraf atlanır, uydurma yok):
- BİLANÇO DIŞI HİSSE ANALİZİ: aynı derinlik; 2-3. maddelerin yerine iş modeli + son 4-8 çeyrek trendi, ayrıca içeriden alım/satım, kurumsal sahiplik (13F) ve katalizör takvimi.

## KURAL 148-2 BİLANÇODA HIZ (Enes 01.12 onayı)
Her büyük bilanço için T-45/60 dk HAZIRLIK görevi: konsensüs (2 kaynak), izlenecek 2 kalem, kart4 beklenti kartı ve rakamları boş tweet şablonu alt_veri/bilanco_hazir/<T>.json; kart önceden yayinla_gorsel.sh ile yayınlanır. YAYIN görevi açıklamadan 1 dk sonra kurulur, bülten yoksa 3 dk arayla en çok 5 kez bakar; hedef bültenden sonra ≤3 dk içinde tweet. Ölçüt: DONGU'ya "hız: bülten SS:DD -> tweet SS:DD".

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 155-B SES TESTİ SONUÇLARI (Enes 01.12 16:40-16:46, SES_ORNEKLERI.md 'SES TESTİ CEVAPLARI' + 'ENES'İN KENDİ YAZDIĞI KALIPLAR'): (a) Düşüş: olgu + muhtemel sebep + 'bence bu satış mantıklı değil, çünkü ...'. (b) Haklı çıkınca: 'Size X demiştim, ne olduğunu kendiniz görünüz efendim.' / 'Ben diplere yakınız demiştim. Buyrunuz.' (c) Tutmayan tahmin hiç anılmaz. (d) Uzun analiz HÜKÜMLE başlar, sonra nedeni. (e) Hitap: görüşte 'ben', topluluk/grup konusunda 'biz'. (f) Rakam konuya göre: haber/ironide az, bilanço/analizde çok. (g) Ton: ben dili, profesyonel ama samimi, elle yazılmış gibi; art arda aynı kalıpla başlayan tweet yok. (h) Tür akışları ZORUNLU: HABER = olgu -> ne anlama gelir/ne için yapıldı; DÜŞÜŞ = olay -> 'Tez bozulmadıkça düşüşler alım fırsatıdır. Biraz sakin olmakta fayda var.'; BİLANÇO = rakamlar (beklentiyle) -> beğendim/beğenmedim + neden; EĞİTİCİ = 'X şu demektir' -> ne zaman kullanılır -> ne anlama gelir -> önemli noktalar -> 'kullanmanızda fayda var'.

- KURAL 155-D (ses testi tur 4, 01.12 16:50): bilançoda 'X bekleniyordu, Y geldi ... Bilançoyu beğendim ama ..., düşüşün sebebi bu.'; 'ne anlama geliyor' TEK CÜMLE, madde yok; açılış '$TICKER' ya da 'Ben/Bence' (birleşik olabilir); hisse seçimi sorusunda 'Şu şu şu hisseleri beğeniyorum.' (beğeni = görüş, serbest; alım/satım cümlesi 154 gereği sorulur).

- KURAL 155-E WHATSAPP SESİ (Enes 01.12 16:55, EU FİNANS grubundaki YALNIZ Enes'in 331 mesajı; SES_ORNEKLERI.md 'WHATSAPP GRUBU'): (a) SADE DİL: Enes ağır jargonla yazanlarla açıkça dalga geçiyor; jargon yığını yasak (kapı yakalar), terim tek kelimeyle açıklanır. (b) Net koşul + seviye ('414 üstü kalıcılık sağlarsa ...'). (c) İki senaryolu gerekçe ('düşüş devam ederse ..., tam tersi yükseliş olursa ...'). (d) Göreceli güç kavramı sık. (e) Psikoloji/sakinlik ve bileşik getiri vurgusu. (f) İmza ifadeleri: 'Arkadaşlar', 'aklınızda bulunsun', 'Sevenine duyurulur.', 'Takipteyim.', 'Bilginize.', 'Bence', '... diye düşünüyorum', 'inanıyorum'. (g) Eğitici tweette okura gerçek soru sorulabilir ('%20 düşen bir varlığın eski yerine gelmesi için % kaç yükselmesi gerekir?'). (h) Mizah sıcak ve kendine dönük, nadir. (i) Gruptaki özel bilgiler (portföy oranları, fon, işlemler, üye konuşmaları) tweete ASLA taşınmaz; kişisel işlem 154 gereği sorulur. Diğer üyelerin mesajları kullanılmaz.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.

- KURAL 160 BİLANÇO SONUÇ FORMATI = SHAY BOLOOR TARZI (Enes 01.12 22:43: 'Shay Boloor'un bilanço tweetlerine bak, o şekilde yaz'; 22:43 'CRDO'yu da unutma'): sonuç tweeti madde listesi, Türkçe:
  '$T <n>. ÇEYREK BİLANÇOSU' (ilk satır; çok güçlü/zayıfsa '$T BEKLENTİLERİ EZDİ' / '$T BEKLENTİNİN ALTINDA KALDI' gibi tek ifade)
  '• Gelir <X> vs Bkl. <Y>' / '• Hisse başı kâr <X> vs Bkl. <Y>' / 1-3 kilit kalem satırı (veri merkezi, ARR, brüt marj, RPO, müşteri sayısı; yıllık büyüme parantezde '(yıllık +%46)', beklentisi varsa 'vs Bkl.')
  boş satır, '<n>. Çeyrek Rehberi' (ya da 'Yıllık Rehber'), '• Gelir <X> vs Bkl. <Y>', '• Hisse başı kâr <X> vs Bkl. <Y>'
  en sonda en çok 1-2 kısa cümle: yönetimden tek somut not ya da Enes görüşü (149, 158). Emoji yok (155). Beklenti 2 kaynaktan (arama_ozet), gerçekleşen şirket bülteninden; rehber beklentisi bilinmiyorsa 'vs Bkl.' yazılmaz. Para birimi 'milyar $' / 'milyon $'. Kapı: 'vs Bkl.' içeren metinde madde satırları kelime/rakam sınırına sayılmaz (ses_kontrol, kalite 86 muaf), diğer bütün kontroller aynen. DÜŞÜNCE tweeti (15-25 dk sonra) ayrı ve normal Enes sesiyle (155): seans sonrası tepki + 'bilançoyu beğendim/beğenmedim çünkü'. Bütün bilançolarda (MRVL, CRDO, OKTA, MDB, GTLB ve sonrakiler) geçerli.

- KURAL 160-B BÜTÜN BİLANÇO TWEETLERİ AYNI MADDE HATTINDA (Enes 01.12 22:45: 'bu metin hattını tüm bilanço tweetleri için yap'): (a) BEKLENTİ/ÖNİZLEME: '$T BİLANÇO BEKLENTİSİ (bu gece|yarın|<gün>)' + '• Gelir Bkl. <X> (yıllık +%..)' + '• Hisse başı kâr Bkl. <Y>' + '• Opsiyonlar ±%Z hareket fiyatlıyor' (+ izlenecek kalem satırı) + boş satır + '<n>. Çeyrek Rehberi' '• Gelir Bkl. ~<R>' (biliniyorsa) + sonda 1-2 kısa cümle görüş. (b) TOPLU BEKLENTİ: 'BU GECE <ALAN>DA N BİLANÇO' + her şirket tek satır '• $T gelir Bkl. X | hisse başı kâr Bkl. Y | opsiyon ±%Z' + 1-2 cümle görüş. (c) SONUÇ: kural 160 ('$T <n>. ÇEYREK BİLANÇOSU' + '• Gelir X vs Bkl. Y' ... + rehber bloğu). (d) TOPLU SONUÇ: 'BU GECENİN BİLANÇOLARI' + '• $T gelir X vs Bkl. Y | rehber ... | seans sonrası ±%..'. (e) DÜŞÜNCE / ertesi gün tepki / çağrı notu: Enes'in normal kısa sesi (155), madde yok; gerekirse 2-3 madde '• ...' ile kilit rakam. Kart (kart5.tablo) metinle aynı rakamlar (136-B). Kapı: '•' ile başlayıp 'Bkl.' içeren satırlar kelime/rakam sınırına sayılmaz. Henüz ATILMAMIŞ zamanlı bir postu yeni formata çevirmek tekrar sayılmaz (ESKI_SILINDI=1 yalnız bu durumda, Buffer edit_post ile aynı post düzenlenir); atılmış tweet için kural 150 aynen. 01.12 23:00 MRVL ve 23:30 OKTA/MDB/GTLB beklenti tweetleri bu formata çevrildi (Buffer 6b0f230b, 6b0f230c).

- KURAL 40-B (Enes 01.12 22:47 hatırlatması 'bilanço sonrası earnings call kurallarımız yok muydu'): Bilanço gecesi görevi rakam tweetlerinden sonra O GECE açıklayan HER şirket için 'Çağrı: <T>' görevini kurar (yalnız birkaçı değil; 01.12'de MRVL/CRDO'ya ek OKTA/MDB/GTLB unutulmuştu). Gece açıklananlar için ertesi gün 11:00-13:00 arası 25 dk arayla. Çağrı tweetleri 160-B (e): normal Enes sesi, her konu ayrı tweet, bir bilanço toplam en çok 6 tweet.

- KURAL 161 GÖRSEL ÇEŞİTLİLİĞİ: BAZEN SADECE LOGO (Enes 01.12 23:46: 'görsel olarak sürekli grafikler yapmışsın, tamam onları yap ama bazen de sadece logo vs koyabilirsin'): grafik/tablo kartları (kart6.app_grafik, mum_beyaz, kart5.tablo, akış kartı) VARSAYILAN kalır; ama kartlı tweetlerin yaklaşık 4'te 1'i SADECE LOGO görseli olur: tek şirket kart6.logo_tek(t, out) (koyu düz zemin, şirketin kendi logosu + adı, başka yazı/rakam yok), iki şirket kart6.logo_yan([t1,t2], out). Logo için uygun tweetler: haber/son dakika, görüş tweeti, bilanço DÜŞÜNCE tweeti, ortaklık/satın alma, kısa yorum; rakam karşılaştırması olan tweet (bilanço sonucu, akış, teknik) grafik/tabloda kalır. Art arda 3 kartlı tweet aynı görsel türünde olmaz (gun_ozet 'son 3 düzen'). Logo yoksa (logo_hq eksik: SNDK ONTO FN RBRK IRDM KRMN FLY CBRS) logo görseli yapılmaz, grafik kullanılır. kayit.py --duzen logo-tek | logo-yan.

- KURAL 160-D BİLANÇO SONUÇ TWEETİ GÖRSELSİZ ATILMAZ (Enes 02.12 00:25: 'neden görsel koymadın'): 01-02.12 gecesi 5 sonuç tweeti hız için kartsız atıldı, bu HATAYDI. Sonuç tweeti her zaman beklenti | gerçekleşen kartıyla (python3 invest/bilanco_kart.py <T> '<satırlar>', 1 dakikada çizilir; hazırlık görevi şablonu önceden hazırlar) ya da kart çizilemiyorsa en azından kart6.logo_tek. Bülten gelir gelmez: rakam -> kart -> git push -> raw URL 200 kontrolü -> tweet; bu sıra 3 dakikayı geçmez. Düşünce tweetleri logo ya da kart taşır (161). Toplu gece sonucu (160-B d) kart5.tablo ile.
