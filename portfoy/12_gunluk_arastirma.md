# 12 · Günlük derin araştırma: makro → sektör → hisse (birikerek)

Enes 12.12.2026 21:02: "Düzenli makro fikirleri ve olayları X taramasında, sitelerde, kurum raporlarında araştırsın, her türlü fikri analiz edip kendi kararını versin; sonra makro görüşümüze en uyumlu sektörleri bulup çok detaylı araştırsın; sonra o sektörlerden en uygun hisseleri bulup temel analiz yapsın, bütün siteleri, yazıları, bilançoları, iyi ve kötü görüşleri okusun. 5-10 dakikalık analiz olmasın. Her gün 1 kere çalışsın, bir hisseyi ya da sektörü tek günde bitirmesin; her geçen gün daha çok araştırsın, karşılaştırsın, öğrensin."

Bu dosya `08_karar_kurallari.md` ve `06_guncelleme_protokolu.md` ile birlikte uygulanır. Görev adı: **"Portföy: günlük araştırma"**, her gün 07:43 TSİ, ayrı oturumda.

## 1. Temel ilke: birikimli araştırma

1. **Tek günde bitmez.** Makro görüş hiç bitmez, her gün güncellenir. Bir sektör en az **5 oturumda**, bir hisse en az **5 oturumda** çalışılır; konu ancak 3. bölümdeki "olgunluk" şartları dolunca "olgun" sayılır, olgunlaştıktan sonra da ayda en az 1 kez yeniden açılır.
2. **Defter (özet kartı, Ö-5 Enes 13.12).** Her defterin başında güncel ÖZET KARTI (görüş, güven %, açık sorular, okunan kaynak listesi, son güncelleme) tutulur; oturum önce özet kartını okur, eski girişleri yalnız gerektiğinde açar; 30 günden eski günlük girişler `arastirma/arsiv/<defter>_<ay>.md`'ye taşınır (silinmez). Okunan kaynak listesi özet kartında kalır, tekrar yasağı korunur.
   Önceki kural: Her konunun kalıcı defteri vardır: `arastirma/makro.md`, `arastirma/sektor/<sektor>.md`, `arastirma/hisse/<TICKER>.md`. Her oturum önce ilgili defteri baştan sona okur, sonra yalnız **yeni** bilgi ekler. Aynı bilgi ikinci kez yazılmaz; daha önce okunan kaynak yeniden özetlenmez (defterin "Okunan kaynaklar" listesi kontrol edilir).
3. **Her oturumun sonunda her defterde:** "Bugün ne öğrendim (yeni)", "Önceki görüşümle fark", "Görüşüm şimdi (güven %)", "Açık sorular → yarın ilk iş". Ertesi oturum açık sorulardan başlar.
4. **Karşılaştırma zorunlu.** Her oturumda incelenen konu en az bir başkasıyla kıyaslanır: sektör ↔ diğer sektörler, hisse ↔ aynı sektördeki en az 2 rakip ve portföydeki hisse. Kıyas tablosu defterde birikir.
5. **Derinlik ölçüsü (5-10 dakikalık analiz yasak; Enes 12.12 21:21 artırdı).** Her oturumda en az: makro bölümünde 15 kaynak, sektör bölümünde 15 kaynak, her hisse için 20 kaynak gerçekten açılıp okunur (arama özeti kaynak sayılmaz). Her bölümde X taraması yapılır ve en az şu kadar ayrı arama: makro 6 (Fed/faiz, enflasyon/istihdam, kredi/finansman, capex, jeopolitik, karşıt görüş), sektör 6 (talep, arz/fiyat, rakipler, tedarik zinciri, boğa, ayı), her hisse 8 (haber, bilanço/görüşme, yönetim sözleri, boğa, ayı, açığa satıcı, opsiyon/konumlanma, rakip kıyası). Öne çıkan paylaşımların altındaki yanıtlar ve alıntılar da okunur (itirazlar çoğu zaman orada). Oturum, asgari sayılar dolmadan ve açık sorulara cevap aranmadan bitirilmez; acele yok, süre sınırı yok. Sayılar defterin oturum satırına yazılır; eksik kalırsa nedeni yazılır.
6. **Öğrenme.** Her pazartesi oturumu bir önceki haftanın tahminlerini (`09_tahmin_karnesi.md`) ve görüş değişikliklerini kontrol eder: hangi kaynak/hesap haklı çıktı, hangisi yanıldı → `veri/x_hesap_karnesi.csv` ve kurum isabeti güncellenir; hangi yöntem işe yaradı → `11_dersler.md`.

## 2. Günlük akış (her oturum, sırayla)

**Adım 0, hazırlık.** (Ö-4, Enes 13.12: iş kuralı dosyaları 12, 13, 08 her gün tam okunur; büyük arka plan belgeleri 01, 02, 03, 04 yalnız gereken bölümüyle grep/satır aralığıyla açılır.) (Ö-2: X'te arama yapmadan önce `invest/x_api/tarama_son.json`, `gundem.json` ve son 24 saatin tweet tarafı tarama dosyaları okunur; orada olan tweet yeniden satın alınmaz, yalnız eksik açılar aranır; asgari X arama sayısı aynen, tekrar çekilenler sayıya dahil edilmez.) Kilit (AKTIF etiketi), `git pull`, `DURUM.md`, `arastirma/plan.json` (kuyruk ve sayaçlar), bugünün bölüm sırası.

**Adım 1, makro (her gün).**
- **Tahvil verisi kaynağı (Ö-19, Enes 14.12):** `kod/tahvil_panosu.py` önce FRED (fred.stlouisfed.org) ve Hazine (home.treasury.gov) CSV'lerini doğrudan çeker; erişilemezse UW get_yield_curve, sonra tek WebFetch. Aynı değer ikinci kaynakta aranmaz; tarihi yazılır.
- **Tahvil panosu (Ö-9, Enes 13.12), adımın ilk satırı:** 2y, 10y, 2y/10y, 2y/5y, HY primi (FRED BAMLH0A0HYM2), CCC primi (BAMLH0A3HYC), MOVE, 10y reel getiri, CRWV tahvili. Her biri için son değer ve 5 günlük değişim yazılır; kaynak UW getiri eğrisi + FRED (kodla çekilebiliyorsa `kod/`). Eşikler: 10y >%5,0 (çarpan baskısı, politika tepkisi ihtimali) · HY >%4,0 (mevcut 04 §5) · CCC >1.500 bp · MOVE >130 · CRWV >%20 (mevcut). Eşik aşılırsa o gün makro muhakeme kartı zorunlu ve mesajın başında yer alır. Tahvil piyasası öncü gösterge sayılır, ama hisse kararında tek başına kanıt değildir (08 §9 ölçeği).
- Son 24 saatin (pazartesi 72 saatin) olayları: Fed konuşmaları ve kararları, veri (TÜFE, ÜFE, PCE, istihdam, ISM, perakende, JOLTS, GSYH), faizler ve getiri eğrisi, dolar, petrol, kredi primleri (HY, IG, neocloud tahvilleri), jeopolitik, düzenleme, hiper ölçekli capex haberleri.
- Kaynak türleri (her gün en az 4 türden): birincil veri (Fed, BLS, BEA, Hazine, CME FedWatch), büyük banka ve kurum raporları (07 A listesi: GS, MS, JPM, BofA, Citi, UBS, Barclays, DB, BlackRock, Bernstein, Jefferies vb.; X'te ya da basında paylaşılan özetleri, kurumun kendi sayfasından teyit), haber ajansları (Reuters, Bloomberg/CNBC/FT manşetleri ve erişilebilen metinler), X taraması (makro hesaplar, ekonomistler, strateji ekipleri; yakın ve karşıt ayrı ayrı), tahmin piyasaları (yalnız olasılık verisi olarak).
- **Kurum raporu asgarisi (Enes 12.12 21:37):** her gün en az 3, hedef 4 farklı kurumun güncel makro görüşü okunur (07 A listesi; önceki günlerde okunmamış yeni rapor/yorum öncelikli, aynı kurum ancak yeni yayını varsa tekrar). Her biri: kurum, tarih, ne diyor (tek cümle), dayandığı varsayım, bizim teyidimiz, kurumun isabet ağırlığı (§9). Sektör ve hisse oturumlarının 3. gününde de en az 3-4 kurum görüşü okunur. Makro için izlenen büyük kurumların (07 A makro listesi: GS, MS, JPM, BofA, Citi, UBS, Barclays, DB, BlackRock, HSBC, Invesco vb.) sektör ve hisse notları da her sektör ve hisse oturumunda ayrıca aranır (Enes 12.12 21:46: bu kurumlar sektör ve hisse görüşü de paylaşıyor); bir kurumun makro görüşüyle sektör/hisse görüşü çelişiyorsa bu da muhakeme kartına yazılır (13 §6).
- Her fikir için: kim söylüyor, dayandığı varsayım, bunu test eden veri, bizim kararımız (katılıyorum / katılmıyorum / belirsiz + gerekçe rakamla). Kalabalık ve anlatı kanıt değildir (08 §1).
- Sonuç: `arastirma/makro.md` günlük girişi + senaryo olasılıkları (baz/boğa/ayı/kuyruk) gerekiyorsa 08 §9 ölçeğiyle güncellenir. **Makro görüş cümlesi** (3-5 cümle) her gün yeniden yazılır; değiştiyse neyin değiştirdiği yazılır.

**Adım 2, iki aşamalı sektör seçimi (her gün, kısa; Enes 13.12: "yalnız makroya uygun olmak yetmez, makroya uygun sektörlerin arasından en iyilerini seçmeliyiz").**
- **Aşama A, makro uyum filtresi:** 13 alt sektör (02) ve portföy dışı adaylar bugünkü makro görüşe göre uyum puanı (0-10) alır. Ölçütler: faiz duyarlılığı, capex döngüsüne bağımlılık, finansman ihtiyacı, makro rejimde fiyatlama gücü. Puanı ≥5 olan sektör "uyumlu" sayılır; <5 olan yalnız izlenir. 04 §1c giriş kriteri tetiklenirse bu sektör filtreden bağımsız yeniden değerlendirilir.
- **Aşama B, uyumlular arasında en iyiyi seçme (asıl sıralama):** Uyumlu sektörler sektör kalite puanıyla (/30, 02 §7B.4 yöntemi, 04 §1d tablosu) sıralanır. Kalite puanının girdileri: talep görünürlüğü (birikmiş sipariş/gelir), arz darboğazı ve fiyatlama gücü, kâr tahmini revizyon yönü (90 gün), değerleme (ileri F/K'nın tarihsel ortalamaya göre yeri), kalabalık, betaya göre göreceli güç (sepet ölçümü; 12 §12 ile aynı ilke), sektör defterinin olgun hükmü (varsa). Makro uyum puanı burada yalnız eşitlik bozucudur. Kalite puanı olmayan uyumlu sektör ilk genel ya da derin kontrolde puanlanır; o zamana kadar "puanlanmadı" diye sıranın sonunda bekler.
- **Sonuç:** sıra ve gerekçe `arastirma/plan.json`'a yazılır (`makro_uyum` + `sektor_secimi`). Sıralama değişirse nedeni defterde. Sektör kuyruğu Aşama B sırasından beslenir (en iyi ve en az çalışılmış önce); uyumsuz sektörler kuyruğun sonunda kalır. Mesajda "sektör sıralaması ilk 5" Aşama B sırasıdır.

**Adım 3, sektör derinleşme (her gün 1 sektör, kuyruktan).** Bir sektörün 5 oturumu (sırayla, her oturum öncekinin açık sorularından başlar):
1. Talep ve döngü: kim alıyor, ne kadar, kaç yıl sürer; sipariş/birikmiş sipariş, hiper ölçekli capex payı.
2. Arz, rekabet ve darboğaz: kapasite, fiyatlama gücü, Çin ve teknoloji riski; sektör araştırma kurumları (TrendForce, Dell'Oro, LightCounting, SemiAnalysis özetleri).
3. Kurum ve banka görüşleri + X taraması: sektörün boğa ve ayı tezleri yan yana, her birinin varsayımı ve kendi teyidimiz.
4. Finansal kıyas: sektördeki bütün hisselerin büyüme, marj, nakit, borç, değerleme, beta/yakalama (02 yöntemi) tablosu; makroya göre senaryo davranışı.
5. Hüküm: makro görüşle uyum, en iyi 3-5 hisse adayı (hisse kuyruğuna), sektör ağırlığı için öneri (yalnız 06/08 çerçevesiyle, karar kartıyla).

**Adım 4, hisse derinleşme (her gün 1-2 hisse, kuyruktan).** Bir hissenin 5 oturumu:
1. İş modeli ve son 8 çeyrek: gelir kalemleri, müşteri yoğunlaşması, marj, nakit akışı, borç ve seyrelme (10-K/10-Q, şirket sunumu).
2. Bilanço görüşmeleri: son 2-4 görüşme dökümü (Alpha Vantage, şirket sitesi, açık döküm kaynakları); rehber, tonun değişimi, analistlerin üstüne gittiği riskler, geçiştirilen konular.
3. Dış görüşler: hisse siteleri ve yazılar (Simply Wall St, Alpha Spread, Seeking Alpha'nın açık kısmı, Motley Fool, Morningstar özeti, Barron's/MarketWatch/Investing.com, kurum notları ve hedef fiyatları), X taraması (boğa ve ayı en güçlü 3'er görüş), açığa satıcı raporları; her iddia kendi verimizle sınanır.
4. Rakip kıyası ve değerleme: en az 2 rakip + portföydeki ilgili hisse ile tablo; değerleme bandı (08 §7-5), senaryo bazlı beklenen getiri, beta ve yakalama.
5. Hüküm: tez (3 varsayım), "yanıldım" kriterleri (önceden yazılır), olasılık, makroya uyum, portföydeki hisseyle "açıkça daha iyi mi" testi; öneri varsa karar kartı.

**Adım 4-B, muhakeme (Enes 12.12 21:39; `13_muhakeme.md`, bu dosyanın üstündedir).** Makro, sektör ve her hisse için bugünün en önemli 1-3 çelişkisi 13'teki protokolden geçer (soru, anlaşmazlık türü, ayırt edici kanıt, belirleyici değişken, uzlaşıdan fark, ters sınama) ve muhakeme kartına yazılır. Kaynak sayısı muhakemenin yerini tutmaz.

**Adım 4-C, günlük fiyat bandı (Ö-8, Enes 13.12).** `python3 kod/gunluk_bant.py` ile portföy hisselerinin güncel fiyatla baz ve ayı 12 ay getirisi ve bant konumu hesaplanır (bant 04 §1d, her derin kontrolde güncellenir). Fiyat ≥ pahalı eşiğin %95'i → "PAHALANDI", ≤ ucuz eşiğin %105'i → "UCUZLADI"; mesajda tek satır (kalan nakdin kullanımı için izleme). Tez olasılığı fiyatla değişmez (08 §1-3); değişen beklenen getiri ve gerekirse 06/08 çerçevesiyle ağırlık önerisidir.

**Adım 5, birleştirme.** Bugünkü makro, sektör ve hisse bulguları birbirine bağlanır (08 §12 büyük resim sentezi). Makro görüş bir sektörü, sektör bulgusu bir hisseyi etkiliyorsa ilgili defterlere çapraz not düşülür. Portföy hisseleri için tez olasılıkları 08 §9'a göre güncellenir.

**Adım 6, kayıt ve mesaj.** Defterler, `plan.json`, gerekiyorsa `DURUM.md`, `05_karar_gunlugu.md`, `09_tahmin_karnesi.md` (yeni ölçülebilir tahminler); yalnız `portfoy/` ve `invest/alt_veri/zamanli_isler.json` commit + push. Enes'e tek mesaj (SendUserMessage): önce makro görüş (3-5 cümle, değişti mi), sonra sektör sıralaması (ilk 5), bugün çalışılan sektör ve hisse(ler)de öğrenilen en önemli 3 şey ve oturum sayısı (ör. "VRT 3/5"), olgunlaşan konu varsa hüküm ve öneri (karar kartıyla), en sonda varsa "Tweet fikri" (en fazla 2; 06 kuralı). Sonu: "Bu bir analiz, yatırım tavsiyesi değildir."

## 3. Olgunluk şartları

- **Sektör olgun:** 5 oturum tamam; en az 30 farklı kaynak; en az 3 kurum/banka görüşü; boğa ve ayı tezlerinin her biri kendi verimizle sınanmış; sektördeki bütün hisselerin kıyas tablosu var; makro uyum hükmü yazılmış.
- **Hisse olgun:** 5 oturum tamam; en az 40 farklı kaynak; son 4 çeyrek rakamları ve en az 2 görüşme dökümü okunmuş; en az 3 kurum görüşü ve X'te en güçlü 3 boğa + 3 ayı görüşü sınanmış; en az 2 rakiple kıyas; değerleme bandı; tez, "yanıldım" kriterleri ve olasılık yazılmış.
- Olgun konu kuyruğun sonuna gider ve en geç 30 günde bir (ya da bilanço/büyük olayda hemen) yeniden açılır; her yeniden açılışta "önceki hükmüm hâlâ geçerli mi" sorusu önce cevaplanır.

## 4. Kuyruk ve öncelik (`arastirma/plan.json`)

- **Sektör kuyruğu:** Adım 2'nin Aşama B sırası (makroya uyumlular arasında kalite puanı en yüksek) ve çalışılmamış/az çalışılmış sektör önce. Portföydeki sektörler ve 04 §1c'de giriş kriterine yaklaşan portföy dışı sektörler öne alınır.
- **Hisse kuyruğu:** olgunlaşan sektörlerin en iyi adayları + portföy hisseleri (her portföy hissesi 60 günde en az bir kez tam 5 oturumluk yeniden çalışılır) + Enes'in eklediği hisseler. Bilançosu 10 gün içinde olan portföy hissesi öne alınır.
- Aynı gün 1 sektör ve 2 hisse (ikisi de tam oturum, Enes 12.12 21:26). Bir konu yarım kalırsa ertesi gün oradan sürer; sıradaki konuya atlamak yok.
- Enes bir konu isterse kuyruğun başına girer.

## 5. Sınırlar

- Portföy ağırlıkları bu görevle doğrudan değişmez: öneri yalnız 06 karar çerçevesi, 08 kuralları ve karar kartıyla gider; son karar Enes'in.
- Paralı ya da giriş isteyen sayfa dolanılmaz ("erişilemedi" yazılır). Metinler kopyalanmaz, kendi cümlemizle özetlenir; kısa alıntı gerekirse 15 kelimeyi geçmez.
- X yalnız okunur (invest/x_api twitterapi.io; anahtar yoksa Apify, o da yoksa Enes'ten anahtar istenir); hiçbir hesaba giriş yok. Kredi bütçesi tweet tarafıyla ortaktır (kural 206-C): bu görev için günde en çok ~12.000 kredi (Enes 12.12 21:26: her gün 2 TAM hisse oturumu için; önce 8.000, ondan önce 3.000). Her gün 2 hisse tam oturumla çalışılır (§2 Adım 4).
- Alpha Vantage günlük ~25 istek tweet tarafıyla ortak: önce Unusual Whales, AV yalnız eksikler için.
- **Verim (Ö-7, Enes 13.12):** X önce twitterapi.io; yoksa Apify rag-web-browser maxResults=2 ve dar sorgu (hesap adı/hisse simgesi). SEC verisi önce UW tabloları ve şirketin yatırımcı sayfası; sec.gov ilk denemede açılmazsa tekrar denenmez. Fiyat için yalnız günlük kapanış (get_ticker_close_prices / ohlc limit=1). Ajanla çalışılırsa dönüş ≤650 kelime, defteri ajan yazar. Asgari kaynak ve X arama sayıları değişmez.
- Bu görev tweet atmaz, Buffer'a dokunmaz.

## 6. İzinli hisse listesi (Enes 12.12.2026 21:10)

Enes ara sıra (yaklaşık haftada bir) "sadece bu hisseler arasından seçim yapabilirsin" diye bir liste gönderir; bu, alabileceği hisselerin listesidir.
1. Liste gelince `veri/izinli_hisseler.json`'a yazılır: `{"tarih": "...", "kaynak": "Enes", "hisseler": [...]}`; eski liste `veri/izinli_hisseler_arsiv.jsonl`'a taşınır. Her yeni liste eskisinin yerine geçer. Liste hangi sohbete gelirse gelsin (tweet sohbeti dahil) bu dosyaya yazılır, commit + push.
2. **Seçim yalnız listeden:** hisse önerisi, portföye ekleme, değişim önerisi, hisse kuyruğuna "aday" olarak girme ve "en uygun hisseler" sıralaması yalnız listedeki hisselerden yapılır. Listede olmayan hisse yalnız rakip/kıyas ya da sektör göstergesi olarak okunabilir, asla öneri olmaz.
3. Sektör araştırması sürer ama sektör hükmünde "bu sektörden listede kaç ve hangi hisse var" yazılır; listede hissesi olmayan sektöre ağırlık önerilmez.
4. Yeni liste geldiğinde o gün: portföydeki hisselerden listede olmayan varsa Enes'e tek satırla bildirilir (öneri yok, yalnız bilgi); hisse kuyruğu listeye göre yeniden kurulur (listede olmayan adaylar çıkarılır, listede olup çalışılmamış ve makroya uyumlu olanlar eklenir); `plan.json`'a liste tarihi yazılır.
5. Dosya yoksa ya da boşsa mevcut evren (03 hisse karnesi + Enes'in eklediği hisseler) geçerlidir. Liste 14 günden eskiyse Enes'e günlük mesajın sonunda bir kez "yeni liste var mı" diye hatırlatılır.

## 7. Hisse analizi geliştirmeleri (Enes 12.12.2026 21:12, hepsi onaylı)

Hisse 5 oturumunun (§2 Adım 4) içine şu parçalar eklenir; olgunluk (§3) için hepsi tamamlanmış olmalı.

1. **Ters değerleme (oturum 4).** "Bugünkü fiyat ne varsayıyor?": fiyattan geriye giderek ima edilen 5-10 yıllık gelir büyümesi ve marj bulunur; bu varsayım şirket rehberi, sektörün gerçekçi büyümesi ve tarihsel taban oranlarla kıyaslanır. Ayrıca kendi 3 senaryolu değerlememiz (baz/boğa/ayı, varsayımlar açık yazılı). Dış modeller (Alpha Spread, Simply Wall St) yalnız kıyas; tek model hüküm değildir. Kod: `kod/` altına yazılır, varsayımlar defterde.
2. **Yönetim söz karnesi (oturum 2).** Her görüşme dökümünden yönetimin verdiği ölçülebilir sözler (rehber, hedef, ürün/kapasite takvimi, marj hedefi) `veri/yonetim_soz_karnesi.csv`'ye: hisse, tarih, söz, vade, sonuç (tuttu/tutmadı/kısmen). Tutma oranı defterde; düşük tutma oranı rehbere duyulan güveni azaltır (tez olasılığında açıkça yazılır).
3. **Çapraz doğrulama (oturum 3-4).** Şirketin hikâyesi müşteri, tedarikçi ve rakip rakamlarıyla sınanır (ör. VRT siparişleri ↔ hiper ölçekli capex ve ETN siparişleri; COHR 800G ↔ NVDA/AVGO söylemi; RKLB ↔ kamu sözleşme kayıtları, fırlatma takvimi). En az 2 bağımsız çapraz kontrol; tutmayan iddia "doğrulanamadı".
4. **Şirkete özel takip göstergeleri (oturum 1'de seçilir).** Tezi taşıyan 3-5 gösterge (ör. birikmiş sipariş, işletme nakdi, fırlatma sayısı, segment geliri, brüt marj) `veri/kpi_takip.csv`'de her çeyrek işlenir. "Yanıldım/haklıydım" kriterleri bu göstergelere bağlanır.
5. **Piyasa konumlanması (oturum 3).** Unusual Whales ile: analist tahmin revizyon yönü (30/90 gün), son 8 bilançoda beklenti aşma ve sonrası fiyat tepkisi, açığa satış oranı ve ödünç maliyeti, opsiyon akışı ve put/call, kurumsal sahiplik ve 13F değişimi, içeriden alım/satım. "Herkes aynı yerde mi?" sorusu yazılır.
6. **Portföye katkı (oturum 4-5).** Portföy betası ≥ 2 şartını (README) bozan hisse ya da ağırlık önerilmez. `kod/evalp.py` ile hissenin eklendiği/arttırıldığı portföyde beta, yükseliş/β, düşüş/β, mevcut hisselerle korelasyon ve ayı senaryosu kaybı; tek başına iyi ama portföyü kötüleştiren hisse önerilmez.
7. **Hisse puan kartı (oturum 5, her yeniden açılışta güncellenir).** 10 başlık 1-10 (10. başlık betaya göre göreceli güç, 2 kat ağırlık, §12): rekabet avantajı, büyüme kalitesi, marj yapısı, nakde dönüşüm, bilanço/borç, yönetim ve sermaye tahsisi (söz karnesi dahil), değerleme (ters DCF), yakın tetikleyiciler, risk. Toplam ve gerekçeler `veri/hisse_puan.csv`'de; izinli listedeki hisseler bu puanla sıralanır.
8. **Hisse tezi ve tez kartı (oturum 5).** Her olgun hisse için tek sayfa tez kartı `arastirma/hisse/<TICKER>.md` başında: tez (3 varsayım, her biri rakamla), takip göstergeleri, değerleme aralığı (pahalı/ucuz bant), en güçlü boğa ve en güçlü ayı görüşü (kimden, varsayımı, bizim teyidimiz), "yanıldım" ve "haklıydım" kriterleri (önceden yazılır, sonradan esnetilmez), tez olasılığı (%), puan kartı toplamı, portföye katkı. Portföy hisselerinde 04 §4 ile aynı tutulur.

9. **Ters değerleme ızgarası (Ö-10, Enes 13.12; oturum 4, §7-1'i genişletir).** (a) Ana varsayımlar (iskonto oranı, uç büyüme/marj, capex yoğunluğu) en az 3x3 ızgarada değiştirilir; ima edilen büyüme/marj tek sayı değil aralık olarak yazılır. (b) İma edilen değer şirketin kendi 10-15 yıllık geçmişinde ve sektörde hangi yüzdelikte, yazılır ("son 16 yılın en üst %6'sı" gibi). (c) Döngüsel işlerde (bellek, güç ekipmanı, optik vb.) değerleme zirve kârla birlikte normalleştirilmiş (döngü ortası) marjla da yapılır. (d) Büyüme tutarlılık testi: büyüme = yeniden yatırım oranı × artımlı ROIC; fiyatın ima ettiği büyüme bunu aşıyorsa fark açıkça yazılır. Kod `kod/ters_dcf.py` (ortak).
10. **Önce aşağı yön kartı (Ö-11, Enes 13.12; oturum 1, değerlemede oturum 4).** Serbest nakit akışı negatif her hissede: (a) pist = (nakit + kullanılabilir kredi) / aylık yakım (ay); (b) yeniden finansman tarihi ve muhtemel yolu (ATM, dönüştürülebilir, borç); (c) seyrelme dahil ayı senaryosunda hisse başı değer; (d) sözleşmeli taban: bağlayıcı asgari gelir (RPO, al-ya-da-öde, ön ödeme) ve gelire oranı; manşet birikmiş sipariş ile bağlayıcı kısım ayrı yazılır. Pist <18 ay ise tez kartında "finansman riski" satırı zorunlu.
11. **Büyümenin kalitesi (Ö-12, Enes 13.12; oturum 1-2).** (a) Büyüme organik / satın alma kaynaklı ayrılır, satın almalar hariç büyüme ve marj yazılır; (b) konsolide marj ile ana iş/segment marjı ters yöne gidiyorsa kırmızı bayrak; (c) ana girdi maliyetinin gelire oranı izlenir; (d) oturum 2'de görüşmede cevapsız/geçiştirilen soru sayısı yazılır (§11 tetikleyicisi).
12. **Ayrışan görüş ve risk/getiri (Ö-13, Enes 13.12; oturum 5, tez kartı).** Tez kartına iki satır: (1) "Uzlaşı X'i fiyatlıyor; biz Y diyoruz, çünkü [ölçülebilir veri]" ya da "ayrışma yok" (13 §5-5: ayrışmak hedef değil); (2) risk/getiri = olasılık ağırlıklı yukarı getiri (boğa+baz) / ayı kaybı. Oran <1,5x ise yeni alım ya da ağırlık artırma önerilmez (mevcut pozisyon kuralları aynen).

## 8. Haber geldiğinde tez kontrolü (Enes 12.12.2026 21:12)

Her günlük oturumda (Adım 1'den hemen sonra) portföy hisseleri, izinli listedeki hisseler ve defteri açık hisseler için son 24 saatin (pazartesi 72) haberleri taranır (UW haber/uyarılar, haber ajansları, şirket açıklamaları, X).
1. **Haber bulunca araştır:** haberin birincil kaynağı bulunur (şirket açıklaması, SEC dosyası, resmi kurum); internette en az 2 bağımsız kaynakla teyit edilir; gerekiyorsa X taranır (kim söylüyor, ilk kaynak kim, karşıt görüş ne). Hiçbir habere, analiste ya da X paylaşımına körü körüne inanılmaz (08 §1): iddia, kaynağın çıkarı, varsayım ve veriyle sınanır; söylenti "iddia" olarak kalır.
2. **Teze etkisi:** haber tez kartındaki 3 varsayıma ve takip göstergelerine tek tek karşı tutulur ve hüküm verilir:
   - **Sağlam:** varsayımlara dokunmuyor ya da gürültü (fiyat hareketi tek başına kanıt değil).
   - **Sarsıldı:** bir varsayım zayıfladı ama "yanıldım" kriteri gerçekleşmedi → olasılık 08 §9 ölçeğiyle düşer, hisse "izlemede", hangi veriyle netleşeceği ve tarihi yazılır.
   - **Bozuldu:** önceden yazılmış "yanıldım" kriteri gerçekleşti ya da ana varsayım iki bağımsız birincil kaynakla çürüdü → 06 karar çerçevesi, karar kartı, Enes'e öneri.
   - Olumlu haberde de aynı: "güçlendi" ya da "haklıydım kriterine yaklaştı".
3. **Kayıt:** hissenin defterine (haber, kaynaklar, teyit, hüküm, olasılık önce → sonra), `veri/kanit_defteri.csv`'ye; aynı olaydan türeyen haberler tek kanıt (08 §12-2).
4. **Mesaj:** "sarsıldı" ya da "bozuldu" hükmü günlük mesajın en başına yazılır; "bozuldu" ise ayrıca öneri ve karar kartı. "Sağlam" hükümler mesajda tek satırda toplanır.

## 9. Kaynak ağırlığının otomatik güncellenmesi (Enes 12.12.2026 21:16)

1. Her kurum, banka, analist ve X hesabının ölçülebilir iddiası (vade ve eşikle) kaydedilir: X hesapları `veri/x_hesap_karnesi.csv`, kurum ve analistler `veri/kurum_karnesi.csv` (kaynak, tarih, iddia, vade, eşik, sonuç: tuttu/tutmadı/kısmen).
2. Vadesi gelen iddiaların sonucu her günlük oturumda işlenir; her pazartesi oturumu tüm karneyi günceller.
3. **Ağırlık:** her kaynağın isabet oranı (en az 5 sonuçlanmış iddiadan sonra; öncesinde nötr 1,0) ağırlığa çevrilir: isabet ≥%70 → 1,5 · %55-70 → 1,2 · %45-55 → 1,0 · %30-45 → 0,7 · <%30 → 0,4. Ağırlıklar `veri/kaynak_agirlik.csv`'de tutulur.
4. Kanıt tartılırken (08 §9 ve §12) kaynağın görüşü bu ağırlıkla çarpılır: isabetli kaynağın orta kanıtı güçlüye, isabetsiz kaynağın orta kanıtı zayıfa yaklaşır. Birincil veri (SEC, şirket rakamı, resmi istatistik) her zaman tam ağırlıktadır, karneye girmez.
5. Kaynağın alanı ayrı tutulur: makroda isabetli bir hesap hisse seçiminde otomatik ağırlık almaz (karne alan bazında: makro / sektör / hisse).
6. Ayda bir mesajda en isabetli ve en isabetsiz 3 kaynak tek satırla Enes'e bildirilir.

## 10. Temel analiz derinleştirme (Enes 12.12.2026 21:20: 1, 2, 3, 4 ve 7 onaylı)

Hisse 5 oturumunun 1. (rakamlar) ve 4. (kıyas/değerleme) oturumlarına eklenir; olgunluk (§3) için hepsi tamamlanır. Kaynak: SEC dosyaları (10-K, 10-Q, 8-K), şirket tabloları, Unusual Whales ve Alpha Vantage bilanço/gelir/nakit tabloları. Hesaplar `kod/` altında, sonuçlar `veri/temel_kalite.csv`'de (hisse, çeyrek, ölçü, değer) ve hisse defterinde.

1. **Kazancın kalitesi.** Faaliyet nakit akışı / net kâr (son 4 ve 8 çeyrek), tahakkuk oranı, düzeltilmiş (non-GAAP) kâr ile GAAP kâr farkı ve farkın kalemleri, her çeyrek tekrar eden "tek seferlik" giderler, hisse bazlı ödemenin gelire oranı (gerçek maliyet sayılır; serbest nakit akışı ondan sonra da hesaplanır), alacak gün sayısı (DSO) ve stok gün sayısı eğilimi (satış alacakla mı şişiyor), Piotroski F, Beneish M ve Altman Z skorları. Kırmızı bayrak: nakit/kâr < 0,8 iki çeyrek üst üste, DSO 2 çeyrekte %20+ artış, Beneish M > −1,78, Altman Z < 1,8.
2. **Sermaye getirisi.** ROIC (faaliyet kârı × (1−vergi) / yatırılan sermaye) ve sermaye maliyeti (WACC) farkı; **artımlı ROIC** (son 2-3 yılda eklenen faaliyet kârı / eklenen yatırılan sermaye) ve yeniden yatırım oranı. Sonuç tek cümle: büyüme değer yaratıyor mu, yakıyor mu.
3. **Gelirin yapısı.** Segment bazlı gelir ve marj; büyümenin fiyat × hacim ayrıştırması (açıklanan yerde); 10-K'daki %10'u aşan müşteriler ve yoğunlaşma; birikmiş sipariş / RPO kalitesi (bağlayıcı mı, iptal edilebilir mi, kaç ayda gelire dönüyor), sözleşme süreleri.
4. **Rekabet avantajının kanıtı (ölçülür, söylenmez).** Brüt marjın 5-8 yıllık istikrarı ve döngüdeki dibi, pazar payı eğilimi (sektör raporları ve rakip gelirleriyle), fiyat artışını müşteriye yansıtabilme (girdi maliyeti artarken marj korunuyor mu), müşteri kaybı/tutma göstergesi (açıklanıyorsa). Puan kartındaki "rekabet avantajı" puanı yalnız bu kanıtlarla verilir.
5. **10-K yıldan yıla fark.** Son iki 10-K (ve son 10-Q'lar) karşılaştırılır: risk faktörlerinde yeni eklenen, silinen ve ağırlaştırılan maddeler; muhasebe politikası ve gelir tanıma değişiklikleri; denetçi değişikliği ya da denetçi notu (önemli denetim konuları); dava ve düzenleme bölümleri. Yeni eklenen her risk tezin 3 varsayımına karşı tutulur (§8 hüküm dili: sağlam / sarsıldı / bozuldu).

## 11. Olgun hisseler: tez hâlâ geçerli mi, yeniden analiz gerekiyor mu? (Enes 12.12.2026 21:27)

Olgunlaşan (tez kartı yazılmış) her hisse unutulmaz; her günlük oturumda Adım 1'den sonra "tez sağlığı" kontrolünden geçer ve gerekiyorsa kendiliğinden yeniden analize alınır.

1. **Günlük hafif kontrol (her olgun hisse, kısa):** tez kartındaki 3 varsayım ve takip göstergeleri şu tetikleyicilere karşı tutulur:
   - yeni haber (§8 hükmü: sağlam / sarsıldı / bozuldu / güçlendi),
   - yeni SEC dosyası (8-K, 10-Q, 10-K, proxy), bilanço ya da rehber değişikliği,
   - takip göstergesinde beklenenden sapma (§7-4), yönetimin bir sözünü tutmaması (§7-2),
   - kazanç kalitesi kırmızı bayrağı (§10-1),
   - analist tahminlerinde 30 günde belirgin yön değişimi, büyük kurumdan yeni ayı/boğa raporu, açığa satıcı raporu,
   - hissenin sektöründen 20 işlem gününde ±%15'ten fazla ayrışması (fiyat kanıt değildir, ama "neden?" sorusu zorunlu),
   - makro rejim ya da sektör uyum sırasında hissenin sektörünü etkileyen değişiklik,
   - tez kartındaki "doğrulanma tarihi"nin gelmesi, değerleme bandının dışına çıkış (pahalı/ucuz).
   - raporlama kırmızı bayrakları (Ö-12): 10-Q/10-K'nın her zamankinden geç dosyalanması ya da NT 10-Q, denetçi ya da finans direktörü değişikliği, görüşmede geçiştirilen soru sayısında artış, satın alma hariç büyümenin belirgin yavaşlaması.
2. **Karar (her tetikleyici için yazılır):**
   - **Gerek yok:** tetikleyici tezin varsayımlarına dokunmuyor; defterde tek satır.
   - **Kısmi yeniden analiz (1-2 oturum):** bir varsayım ya da gösterge etkilendi; yalnız o kısım derinlemesine yeniden çalışılır (kaynak ve X taraması asgarileri aynen), tez kartı güncellenir.
   - **Tam yeniden analiz (5 oturum):** tez "sarsıldı" ya da "bozuldu", bilanço/rehber tezi değiştirecek ölçüde farklı, iki varsayım birden etkilendi ya da son tam analizden bu yana 90 gün geçti. Hisse kuyruğun başına alınır; önceki tez kartı silinmez, yeni analiz onunla kıyaslanır ("ne değişti, neden").
3. Portföy hisselerinde ayrıca 60 günde bir tam yenileme kuralı (§4) aynen geçerli; bilanço sonrası ilk oturumda en az kısmi yeniden analiz zorunlu.
4. **Kayıt:** `arastirma/plan.json` → `durum.<TICKER>`: `tez_sagligi` (sağlam / izlemede / sarsıldı / bozuldu), son tam analiz tarihi, son kontrol, bekleyen yeniden analiz türü. Hisse defterinde her kontrol tek satır.
5. **Mesaj:** "sarsıldı/bozuldu" ve başlatılan tam yeniden analizler günlük mesajın en başında; kısmi analizler ve "gerek yok" sonuçları tek satırda özet.

## 12. Betaya göre göreceli güç: seçimin ana ölçütü (Enes 12.12.2026 21:44)

Enes için en önemli hisse özelliği: **düşüşte betasının ima ettiğinden az düşen, yükselişte betasının ima ettiğinden fazla yükselen** ve bunu **aynı betaya sahip hisselerden daha iyi** yapan hisseler. Bu, portföyün ana hedefinin (README sabit ilke) hisse düzeyindeki karşılığıdır.

1. **Ölçüm (her hisse, haftalık güncellenir; `kod/goreceli_guc.py`, sonuç `veri/goreceli_guc.csv`):** SPY'ye karşı beta (63, 126, 252 işlem günü); haftalık yukarı yakalama / beta ve aşağı yakalama / beta (02'deki yöntem); son düşüş ve yükseliş bacaklarında beklenen (beta × SPY) ile gerçekleşen getiri farkı (fazla getiri); en sert düşüş ve toparlanma süresi.
2. **Aynı beta grubuyla kıyas:** hisse yalnız SPY'yle değil, betası kendisine yakın (±0,3) hisselerle kıyaslanır (evren: izinli liste + 03 + rakipler). Grup içinde sıra (yüzdelik) yazılır: "beta 2,5 grubunda düşüşte en az düşen %20'de".
3. **Ağırlık:** puan kartına (§7-7) 10. başlık olarak "betaya göre göreceli güç" eklenir ve **en yüksek ağırlıkla (2 kat)** sayılır. Hisse kuyruğu ve izinli listenin sıralaması bu ölçüyle başlar; temel analiz zayıf bir hisseyi yalnız göreceli güçle öneriye taşımaz, ama iki benzer temel arasında göreceli güç belirleyicidir.
4. **Tez sağlığı (§11):** göreceli güçte belirgin bozulma (aşağı yakalama/beta 1'in üstüne çıkması ya da grup sırasında 25 yüzdelik puan düşüş) tetikleyicidir; "neden?" sorusu cevaplanır (şirkete özgü mü, sektör mü, akış mı).
5. **Muhakeme (13):** fiyat tek başına kanıt değildir; göreceli güç temel analizin yerine geçmez, ama temel hikâyenin fiyatta doğrulanıp doğrulanmadığını gösteren ayrı bir kanıttır ve kartta ayrı satırda yazılır.
6. **Mesaj:** haftada bir (pazartesi) izinli listedeki ve portföydeki hisselerin göreceli güç sıralaması, en iyi ve en kötü 5 tek satırla.

## 13. Her analizde öğren, kural öner (Enes 12.12.2026 22:37)

1. Her günlük oturum (ve her portföy görevi) sonunda kendine iki soru sorar: (a) **Bugün analiz kalitesini artıracak ne öğrendim?** (makro, sektör ya da hisse; yöntem, kaynak, muhakeme hatası, işe yarayan/yaramayan gösterge) (b) **Aynı işi hiç aksatmadan daha az kredi/kullanımla nasıl yapabilirdim?** (X kredisi ve Claude kullanımı: tekrar okunan kaynak, gereksiz arama, ortak önbellek, daha dar sorgu, sıralama değişikliği).
2. Gerçek bir öğrenme varsa `veri/kural_onerileri.md`'ye yazılır: tarih, tür (KALİTE / VERİM), katman, gözlem (somut olay ve rakamla), önerilen kural metni, beklenen fayda, olası yan etki/risk, durum (öneri / Enes onayladı / reddetti). Zorla öneri üretilmez; öğrenme yoksa "yok" yazılır.
3. Enes'e günlük mesajın sonunda "Kural önerisi" başlığıyla en çok 2 öneri (kalite ve verim ayrı); her biri 2-3 satır, gerekçesi rakamla.
4. **Kural Enes onaylamadan değişmez.** Onaylanan öneri ilgili dosyaya (12, 13, 08, 06) işlenir ve önerinin durumu güncellenir; reddedilen öneri aynı gerekçeyle tekrar önerilmez.
6. **Verimde öncelik Claude kullanımıdır (Enes 12.12 22:39):** verim önerilerinin ana hedefi Claude kullanım hakkını (token, 5 saatlik ve haftalık sınır) azaltmaktır; X kredisi ikincildir. Bakılacaklar: tekrar okunan büyük dosyalar (tamamı yerine özet/ilgili bölüm), defterlerin büyümesi (özet başlık + eski girişlerin arşivi), gereksiz araç çağrıları, aynı sayfanın ikinci kez açılması, uzun çıktıların bağlama dökülmesi, birleştirilebilecek adımlar. İŞ ASLA AKSAMAZ: hiçbir verim önerisi asgari kaynak/arama sayısını, muhakeme ve olgunluk şartlarını, günlük akışın adımlarını ya da mesajı azaltamaz.
5. Verim önerileri asla kaliteyi düşürmez: asgari kaynak sayıları, X arama sayıları, muhakeme ve olgunluk şartları verim gerekçesiyle azaltılamaz; yalnız aynı bilgiye daha ucuz yoldan ulaşma önerilir.

## 14. Analiz altyapısı ve yöntem ekleri (Enes 13.12, Ö-14..Ö-17 onaylı; ayrıntı ve gerekçe `veri/kural_onerileri.md`)

1. **Önce kod, yorum için model (Ö-14).** Sayıya dayalı her ölçü (beklenen getiri ve bant, tahvil panosu, revizyonlar, temel kalite oranları, beta ve yakalama, makro uyum ve sektör kalite puanları) `kod/` altındaki bir betikle hesaplanır, `veri/`ye yazılır. Oturum yalnız çıktıyı okur ve yorumlar; model sayıyı elle yeniden hesaplamaz. Makro uyum ve kalite puanlarının girdileri kaynaklı tablo olarak tutulur (ölçüt × sektör). Oturum başında `kod/ic_baglam.py` çıktısı okunur: pozisyonlar ve sapmalar, açık karar kartları, son 30 günün muhakeme hataları, kaynak isabet ağırlıkları. Her yeni betik ilk çalıştırmada elle bir kez doğrulanır.
2. **İddia denetimi (Ö-15).** Her katmanda (makro, sektör, hisse) ayda en az bir kez ve her büyük kararda, en güçlü karşı tez metni en çok 15-20 tek iddiaya bölünür. Her iddia birincil kaynakla puanlanır: sağlam / yarı doğru / yanlış / yanlışlanamaz. Sağlam iddialar tez kartına ve kanıt defterine "açık risk" olarak girer. **Simetri:** aynı ay kendi en güçlü boğa tezimiz de aynı denetimden geçer; sağlam oranı bizde düşükse muhakeme kartı zorunludur. Kayıt: `arastirma/muhakeme/<tarih>_<konu>_iddia_denetimi.md`. İlk denetimler: makroda "yapay zekâ yatırımı finansman balonu" tezi, hissede COHR ve RKLB ayı tezleri.
3. **Aylık öncü gösterge sepeti (Ö-16).** `veri/oncu_aylik.csv` + `kod/oncu.py`. Her ayın 10-15'i arası günlük araştırma sepeti günceller. Sepet: Tayvan/Kore tedarikçilerinin aylık geliri (optik: InP epitaksi ve lazer, ör. LandMark, VPEC; güç/soğutma: Delta, AVC/Auras; sunucu: Wiwynn, Quanta, Foxconn), TSMC aylık geliri, Kore yarı iletken ihracatı (10 günlük/aylık), ERCOT/PJM büyük yük verisi (çeyreklik). Her gösterge için yıllık değişim, 3 aylık eğilim ve bizim hissenin rehberiyle uyum yazılır (§7-3). Sapma ±%15'i aşarsa §11 tetikleyicisi olur. Bir gösterge önce 4-8 çeyreklik geçmişle sınanır; ilişkisi zayıfsa sepetten çıkar. Erişilemeyen kaynak "erişilemedi" diye yazılır.
4. **Beklenti evresi (Ö-17).** Her hisse ve sektör tez kartında evre satırı tutulur. Ölçüler kodla hesaplanır: analist al oranı, geçmiş/ileri F/K, 90 günlük revizyon, fiyatın 52 haftalık aralıktaki yeri, konumlanma (Ö-1 sınırıyla).
   - **Evre 1, şüphe:** bilanço ve rehber sürprizi en ayırt edici kanıttır.
   - **Evre 2, kabul:** normal ağırlıklar.
   - **Evre 3, coşku** (al oranı >%85, geçmiş/ileri F/K >2): bilanço aşımı bir kademe zayıf sayılır; yönetimin iyimser sözü söz karnesiyle indirimlenir; arz, verimlilik ve rakip haberlerindeki ilk halka "açık risk" yazılır.
   - Aynı mantık makroda (endeks, faiz; fon yöneticisi konumlanması) ve sektörde ("kalabalık" girdisi) uygulanır.
   - **İlk 3 ay (13.03.2027'ye kadar) yalnız etiket yazılır.** Ağırlık düzeltmesi ancak 09/10 karnesiyle sınandıktan sonra ve Enes onayıyla açılır.
