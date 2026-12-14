> **ARŞİV (v1, 14.12.2026'ya kadar geçerliydi).** Uygulanmaz. Güncel sistem: `portfoy/sistem/`; bu dosyanın her kuralının v2'deki yeri `portfoy/sistem/ESLEME.md`.

# Portföy görevleri (zamanlanmış kontroller)

Enes 11.12.2026 15:51: portföy kontrolleri de Twitter devir sistemine bağlı. Hesap ya da sohbet devrinde (`invest/devir.py hazirla`) bu görevler, `invest/alt_veri/zamanli_isler.json`'a kayıtlı oldukları için otomatik olarak yeni hesaba/sohbete taşınır. Her görev kurulduktan sonra `python3 invest/devir.py kaydet "<ad>" "<at>" "<mesaj>"` ile kaydedilir.

## Ayrı sohbet (Enes 11.12 16:53)

Portföy görevleri ve mesajları tweet sohbetinden **ayrı** bir sohbette çalışır; tweet sohbetine portföy mesajı gelmez. Şu an görevler 11.12.2026'da açılan portföy sohbetinde. Hesap/sohbet devrinde `devir.py hazirla` listesindeki "Portföy:" satırları tweet sohbetinde send_later ile kurulmaz; `create_trigger` ile (run_once_at = listedeki zaman, prompt = listedeki mesaj) kurulur ve her biri tweet sohbetinden bağımsız bir oturumda çalışır. Zincir görevler (genel, derin, X, çeyreklik) bir sonrakini kendi oturumlarında `send_later` ile kurar. Enes yeni hesapta ayrı bir portföy sohbeti açıp "portföy görevlerini kur" derse görevler o sohbette send_later ile kurulur.

## PORTFÖY SOHBETİ DEVRİ (Enes 12.12.2026 21:24; "Ayrı sohbet" bölümünün önündedir)

Portföy işleri, devralan (AKTİF) hesabın **tek bir ayrı portföy sohbetinde** yürür; bütün portföy mesajları o sohbetten gelir. Tweet sohbetine portföy mesajı gelmez. Ayrı oturumlarda (create_trigger) çalıştırma yalnız portföy sohbeti yokken geçici çözümdür.

Enes yeni hesapta (ya da aynı hesapta) yeni bir sohbet açıp şunu yazar: "Bu portföy sohbeti, devral" (+ twitterapi.io anahtarı). Portföy sohbeti sırayla, soru sormadan:
1. add_repo enesuludg6-debug/kontra-gorsel (push), klon, register_repo_root. Anahtar verildiyse `~/.gizli/twitterapi_key` (dosyaya, repoya asla), `python3 invest/x_api/xapi.py test`.
2. `invest/AKTIF_HESAP.md` AKTIF etiketini okur (değiştirmez; tweet devri ayrı iştir). Portföy görevlerindeki `HESAP=` bu etiket olur.
3. `list_triggers` (bütün sayfalar): adı "Portföy:" ile başlayan, etkin ve başka oturuma bağlı ya da ayrı oturumda çalışan (create_trigger) her görev için aynı ad, aynı zaman, aynı mesajla (HESAP etiketi güncel) **bu sohbette send_later** kurulur, sonra eski görev `delete_trigger` ile silinir (çift çalışma olmasın). Kayıtlı ama hiç kurulmamış görevler için `invest/alt_veri/zamanli_isler.json` "Portföy:" satırları da kontrol edilir; zamanı geçmiş zincir görevi (genel/derin/X/günlük araştırma) bugün uygun saate kurulur.
4. Her kurulumdan sonra `python3 invest/devir.py kaydet "<ad>" "<at>" "<mesaj>"`; commit + push (yalnız portfoy/ ve zamanli_isler.json).
5. Enes'e tek mesaj: "Portföy sohbeti devraldı: <n> görev, sıradaki <ad> <saat>."
Bundan sonra Enes portföy sorularını bu sohbete sorar; bu sohbet portföy dışı (tweet) işi yapmaz.

## Kilit

Görev en başta `invest/AKTIF_HESAP.md` içindeki `AKTIF:` satırına bakar; mesajdaki `HESAP=` etiketiyle aynı değilse hiçbir şey yapmaz ve kendini kapatır. Portföy görevlerinde kural 146 oturum kilidi uygulanmaz (görevler tweet zincirinden ayrı bir sohbette çalışabilir); yalnız AKTIF etiketi kontrol edilir.

## Ortak gövde (her görev mesajında aynen)

> Kilit: invest/AKTIF_HESAP.md içindeki AKTIF satırı bu mesajdaki HESAP etiketiyle aynı değilse hiçbir şey yapma ve görevi kapat (portföy görevlerinde kural 146 oturum kilidi uygulanmaz). git -C /home/claude/kontra-gorsel pull (depo yoksa add_repo enesuludg6-debug/kontra-gorsel push erişimi ve klon). portfoy/README.md, portfoy/04_portfoy_ve_tezler.md, portfoy/05_karar_gunlugu.md (son kayıtlar) ve portfoy/06_guncelleme_protokolu.md oku. Veriyi birincil kaynaktan doğrula; ilgili makro, sektör ve hisse tezlerini 06'daki karar çerçevesiyle değerlendir (destekliyor / nötr / zayıflatıyor / bozuyor). 04'teki tez durum panosunu ve 05 karar günlüğünü güncelle; değişiklik gerekiyorsa "ben olsam" önerisi yaz ve portfoy/kod/evalp.py ile önce/sonra ölçülerini ver. Yalnız portfoy/ klasörünü commit + push et. Enes'e tek kısa mesaj (SendUserMessage): ne geldi, hangi tez ne oldu, öneri var mı. Sonu: "Bu bir analiz, yatırım tavsiyesi değildir."

## Genel kontrol listesi (5 günde bir, hafif; "Portföy: genel kontrol"; Enes 11.12 16:52)

Soru: son kontrolden bu yana ne değişti, bir tetikleyici çalıştı mı? Önce yalnız `DURUM.md` okunur; diğer dosyalara yalnız gerekince bakılır.

1. 5 gün sonrası için aynı görevi kur ve `devir.py kaydet` ile kaydet.
2. Fiyatları güncelle (Unusual Whales kapanışları → veri/closes.csv), ölçüler (`kod/evalp.py`), gölge portföyler (`kod/golge.py`), yeniden dengeleme alarmı (son gerçek ağırlık kaydı ve işlem günlüğüyle).
3. Son 5 günün önemli gelişmeleri: makro veriler, Fed, portföy hisseleri ve rakiplerin haberleri/bilançoları (pay çıkar), yeni kurum notları. Yalnız tezleri etkileyenler.
4. Tetikleyiciler: "yanıldım/haklıydım" kriterleri (04 §4), sektör giriş/çıkış kriterleri (04 §1c), kredi primi, Brent. Çalışan varsa 06 karar çerçevesi + 08 karar kuralları.
5. Büyük resim sentezi (08 §12): kanıt defteri, çifte sayım temizliği, belirleyici değişken, tezlere göre net etki; sonra tez olasılıklarını güncelle (08 §9); vadesi gelen karar kartlarını doldur.
6. Önümüzdeki 10 günün rakip bilançoları için tek seferlik görev kur ve kaydet.
7. `DURUM.md`'yi güncelle (özellikle "Son kontrolden bu yana değişenler"), 05 günlüğe kısa kayıt, gerekiyorsa 04 panosu.
8. Enes'e tek kısa mesaj: önce büyük resim hükmü (08 §12-10), sonra ne değişti, tetikleyici var mı, öneri (karar kartıyla), varsa "Tweet fikri" (en fazla 2).

## Derin kontrol listesi (15 günde bir; "Portföy: derin kontrol"; Enes 11.12 16:52)

1. 15 gün sonrası için aynı görevi kur ve `devir.py kaydet` ile kaydet.
2. Kurumsal raporlar: son 15 günün makro, sektör, portföy hisseleri ve rakipler hakkındaki notları (07 A), isabete göre ağırlıklı.
3. Konsensüs revizyonları (30/90 gün) portföy hisseleri ve rakipler → `veri/revizyon.csv`. Önce Unusual Whales; Alpha Vantage yalnız eksikler için (günlük 25 istek tweet tarafıyla ortak).
4. İçeriden işlemler (yönetici alış/satış) ve kurumsal sahiplik değişimi.
5. Değerleme bandı (08 §7-5): her hisse için pahalı/ucuz fiyat seviyesi.
6. 13 alt sektörün hepsinin yeniden puanlanması (08 §8; portföy dışındakiler dahil), giriş/çıkış kriterleri (04 §1c).
7. Şeytanın avukatı turu (08 §7-6) ve tahmin karnesi isabeti (09).
8. Büyük resim sentezi (08 §12) ve hüküm; sonra 06 + 08 ile tezlere karşı değerlendir; tez panosu, DURUM.md, günlük, karar kartları; gerekiyorsa "ben olsam" önerisi (büyük kararda 08 §10 ajansız hakem).
9. Bilanço sezonu sonrası ilk derin kontrol: Aşama 2 tam yenileme (sektör hedef ağırlıkları).
10. Enes'e tek mesaj: özet, sektör sıralamasındaki değişim, en güçlü karşıt argümanlar, öneri, varsa "Tweet fikri".

## X taraması listesi (10 günde bir, "Portföy: X taraması" görevi; Enes 11.12 16:48 genişletildi)

1. 10 gün sonrası için aynı görevi kur ve `devir.py kaydet` ile kaydet. Kredi: kural 206-C bütçesi; bütçe dar ise sıra 3 → 4 → 5 → 2 → 6 → 7.
2. **Makro:** Fed, enflasyon, istihdam, faiz, dolar, petrol, kredi primleri hakkında son 10 günün en iyi yazıları (kaliteli makro hesaplar, ekonomistler, strateji ekipleri). Senaryo olasılıklarımızı destekleyen ve zayıflatan görüşler ayrı ayrı.
3. **Kurumlar:** X'te paylaşılan kurum notları, strateji özetleri, fon mektupları, hedef fiyat değişiklikleri (makro + sektör + portföy hisseleri + rakipler). Her biri mümkünse kurumun kendi kaynağından teyit edilir; teyit edilemeyen "doğrulanamadı" olur.
4. **Sektörler:** Her portföy sektörü ve portföy dışı sektörler (rotasyon, 08 §8) için olumlu ve olumsuz en güçlü yazılar yan yana: tedarik zinciri kontrolleri (Asya tedarikçi yorumları), sipariş ve fiyat söylentileri, kapasite haberleri, kalabalık/konumlanma yorumları.
5. **Hisseler:** Her portföy hissesi ve 07 B rakipleri için iyi ve kötü yazılar yan yana: boğa tezleri, ayı tezleri, açığa satıcı raporları, yönetimin konferans/röportaj sözleri, bilanço önizlemeleri, opsiyon akışı ve olağandışı pozisyon yorumları.
6. **Yeni fırsatlar:** Görüşümüze uyan ama evrenimizde olmayan hisseler ya da portföy dışı bir sektörde giriş kriterine (04 bölüm 1c) yaklaşan gelişmeler. Yalnız aday listesine girer; öneri için Aşama 3 analizi gerekir.
7. **Erken uyarı ve aşırılık:** "Yanıldım" kriterlerine (04 bölüm 4) yaklaşan haberler; herkesin aynı yönde olduğu aşırı iyimserlik ya da aşırı kötümserlik (karşıt sinyal olarak not edilir, tek başına karar değildir); söylentiler (iddia olarak işaretlenir, birincil kaynakla teyit edilmeden kullanılmaz).

**Her konuda muhakeme adımları (08'in tamamı uygulanır):**
- Karşılaştırma: aynı konuda en güçlü olumlu ve en güçlü olumsuz görüş yan yana; her birinin dayandığı varsayım tek cümle.
- Kendi teyidimiz: varsayımı test eden veri birincil kaynaktan (SEC, şirket, BLS/BEA/Fed, kurumun kendi raporu) bulunur. X iddiası tek başına karar sebebi değildir.
- Kaynak değerlendirmesi: hesabın çıkarı (pozisyonu, ürünü), uzmanlık alanı ve geçmiş isabeti (`veri/x_hesap_karnesi.csv`); isabetli hesapların görüşü daha ağır basar.
- Sentez (08 §12): kanıtlar kanıt defterine; aynı olaydan türeyen paylaşımlar tek kanıt; belirleyici değişken; tez başına net etki.
- Karar: hangi taraf veriyle daha güçlü, hangi tezimizi nasıl etkiliyor (olasılık ±, 08 §9), aksiyon gerekiyor mu.
- Kayıt: ölçülebilir tahmin içeren önemli görüşler `veri/x_hesap_karnesi.csv`'ye yazılır (hesap, tarih, iddia, vade); vadesi gelince sonucu işlenir.

**Enes'e mesaj:** çok önemli tweet fikri varsa sonda "Tweet fikri" (06; ayrıca invest/fikir_havuzu.md). Makro, kurumlar, sektörler, hisseler ve yeni fırsatlar için en güçlü yakın ve en güçlü karşıt görüş; hangisine neden hak verdik; tez olasılıklarında değişiklik; öneri var mı.

## Görev listesi (11.12.2026'da kuruldu)

| Ad | Zaman (TSİ) | Özel iş |
|---|---|---|
| Portföy: günlük araştırma | Her gün 07:43 (zincir; ilki 13.12.2026) | 12_gunluk_arastirma.md: makro → sektör uyumu → 1 sektör + 1-2 hisse derinleşme, birikimli defterler |
| Portföy: genel kontrol | 5 günde bir 12:47 (zincir; ilki 12.12.2026) | Genel kontrol listesi (hafif) |
| Portföy: derin kontrol | 15 günde bir 18:17 (zincir; ilki 12.12.2026) | Derin kontrol listesi |
| Portföy: X taraması | 10 günde bir 15:47 (zincir; ilki 12.12.2026) | X taraması listesi |
| Portföy: rakip bilanço ORCL | 15.12.2026 10:35 (send_later, portföy oturumu) | ORCL RPO, capex finansmanı, CDS → platform ve kredi tezi |
| Portföy: rakip bilanço MU ve JBL | 18.12.2026 10:35 (send_later, portföy oturumu) | MU HBM/bellek döngüsü (bellek giriş kriteri), JBL AI geliri → DELL/sunucu |
| Portföy: Kasım ÜFE | 15.12.2026 17:15 | Kasım ÜFE (BLS) → enflasyon ve Fed tezi |
| Portföy: Kasım PCE | 23.12.2026 17:15 | Kasım PCE (BEA) → çekirdek PCE, Fed tezi |
| Portföy: Aralık TÜFE | 13.01.2027 17:15 | Aralık TÜFE (BLS) → Ocak FOMC olasılığı |
| Portföy: FOMC ve META/CLS | 28.01.2027 09:35 | FOMC kararı ve Warsh; META 2028 capex rehberi; CLS |
| Portföy: COHR, SITM, AMZN | 05.02.2027 09:35 | COHR işletme nakdi; SITM entegrasyon; AMZN 2028 capex rehberi ve AWS |
| Portföy: NVT, ALAB, VRT | 11.02.2027 09:35 | Elektrik/soğutma siparişleri; ALAB rehberi |
| Portföy: DELL | 26.02.2027 09:35 | AI siparişleri, birikmiş sipariş, müşteri finansmanı |
| Portföy: CRDO ve AVGO | 04.03.2027 09:35 | Bağlantı ve özel çip; AVGO 2027 AI gelir hedefi |
| Portföy: çeyreklik inceleme | 08.03.2027 10:35, sonra her 3 ayda bir (zincir) | 08 §11: en iyi/en kötü 3 karar, dersler (11), karne ve eşik ayarı (10), Aşama 2 tam yenileme |
| Portföy: 13F dosyaları | 17.02.2027 10:35 | 4. çeyrek 13F: büyük fonların portföy hisselerimizde ve rakiplerde pozisyon değişiklikleri |

Bilanço tarihlerinin çoğu tahmini. Görev çalıştığında bilanço henüz açıklanmamışsa, gerçek tarihin ertesi sabahına yeniden kurulur ve kaydedilir. Yeni portföy hissesi eklenirse bilanço görevi de bu tabloya ve sisteme eklenir.
