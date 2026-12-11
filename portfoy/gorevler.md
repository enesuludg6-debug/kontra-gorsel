# Portföy görevleri (zamanlanmış kontroller)

Enes 11.12.2026 15:51: portföy kontrolleri de Twitter devir sistemine bağlı. Hesap ya da sohbet devrinde (`invest/devir.py hazirla`) bu görevler, `invest/alt_veri/zamanli_isler.json`'a kayıtlı oldukları için otomatik olarak yeni hesaba/sohbete taşınır. Her görev kurulduktan sonra `python3 invest/devir.py kaydet "<ad>" "<at>" "<mesaj>"` ile kaydedilir.

## Kilit

Görev en başta `invest/AKTIF_HESAP.md` içindeki `AKTIF:` satırına bakar; mesajdaki `HESAP=` etiketiyle aynı değilse hiçbir şey yapmaz ve kendini kapatır. Portföy görevlerinde kural 146 oturum kilidi uygulanmaz (görevler tweet zincirinden ayrı bir sohbette çalışabilir); yalnız AKTIF etiketi kontrol edilir.

## Ortak gövde (her görev mesajında aynen)

> Kilit: invest/AKTIF_HESAP.md içindeki AKTIF satırı bu mesajdaki HESAP etiketiyle aynı değilse hiçbir şey yapma ve görevi kapat (portföy görevlerinde kural 146 oturum kilidi uygulanmaz). git -C /home/claude/kontra-gorsel pull (depo yoksa add_repo enesuludg6-debug/kontra-gorsel push erişimi ve klon). portfoy/README.md, portfoy/04_portfoy_ve_tezler.md, portfoy/05_karar_gunlugu.md (son kayıtlar) ve portfoy/06_guncelleme_protokolu.md oku. Veriyi birincil kaynaktan doğrula; ilgili makro, sektör ve hisse tezlerini 06'daki karar çerçevesiyle değerlendir (destekliyor / nötr / zayıflatıyor / bozuyor). 04'teki tez durum panosunu ve 05 karar günlüğünü güncelle; değişiklik gerekiyorsa "ben olsam" önerisi yaz ve portfoy/kod/evalp.py ile önce/sonra ölçülerini ver. Yalnız portfoy/ klasörünü commit + push et. Enes'e tek kısa mesaj (SendUserMessage): ne geldi, hangi tez ne oldu, öneri var mı. Sonu: "Bu bir analiz, yatırım tavsiyesi değildir."

## Genel kontrol listesi (5 günde bir, "Portföy: genel kontrol" görevi bunu eksiksiz uygular; Enes 11.12 16:15)

1. 5 gün sonrası için aynı görevi kur ve `devir.py kaydet` ile kaydet.
2. Kurumsal raporlar: son haftada çıkan makro, sektör ve hisse notları (07 A), portföy hisselerinin ve rakiplerinin analist not/hedef değişiklikleri.
3. Sektör rakipleri: dönemin bilançoları, rehberleri, sipariş ve capex haberleri (07 B); her rakip bilançosundan bizim hisselere pay çıkar (06 "Rakip bilançoları"); önümüzdeki 10 günün rakip bilançoları için tek seferlik görev kur ve kaydet.
5. Makro: haftanın verileri, Fed konuşmaları, piyasa fiyatlaması, kredi primleri.
6. Ölçüler: fiyatları güncelle, beta, yükseliş/düşüş ÷ beta, ayı kaybı (`kod/evalp.py`).
6b. Konsensüs revizyonları (30/90 gün) portföy hisseleri ve rakipler için `veri/revizyon.csv`'ye; içeriden işlemler (yönetici alış/satış); değerleme bandı (08 §7-5) ve yeniden dengeleme alarmı.
6c. Ayın ilk genel kontrolünde: aylık şeytanın avukatı turu, tahmin karnesinin aylık isabet hesabı (09) ve 13 alt sektörün hepsinin yeniden puanlanması (08 §8; portföy dışındakiler dahil, 04 bölüm 1c giriş/çıkış kriterleri). Bilanço sezonu sonrası ilk genel kontrol: Aşama 2 tam yenileme.
7. Hepsini makro, sektör ve hisse tezlerine karşı yeniden değerlendir (06 karar çerçevesi + 08 karar kuralları: yanıldım kriterleri, sahip çıkma testi, önyargı listesi, en az dört senaryo), tez panosunu, günlüğü ve tahmin karnesini güncelle, gerekiyorsa "ben olsam" önerisi (güven yüzdesiyle).
7b. Karar karnesi: `python3 portfoy/kod/golge.py` ile gölge portföyleri güncelle (10), vadesi gelen karar kartlarının (1/3/6 ay) sonuç bölümünü doldur; tez olasılıklarını 08 §9'a göre güncelle; büyük karar önerisi varsa önce ajansız hakem katmanları: kriterler, kör ters analiz, karşıt görüşler (08 §10); her öneri için karar kartı aç (kararlar/SABLON.md).
8. Gelecek haftanın olayları; yeni bilanço tarihleri için görev gerekiyorsa kur ve kaydet.
9. Enes'e tek mesaj: dönemin özeti, değişen tezler, öneri; çok önemli tweet fikri varsa sonda "Tweet fikri" (06, en fazla 2; ayrıca invest/fikir_havuzu.md).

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
- Karar: hangi taraf veriyle daha güçlü, hangi tezimizi nasıl etkiliyor (olasılık ±, 08 §9), aksiyon gerekiyor mu.
- Kayıt: ölçülebilir tahmin içeren önemli görüşler `veri/x_hesap_karnesi.csv`'ye yazılır (hesap, tarih, iddia, vade); vadesi gelince sonucu işlenir.

**Enes'e mesaj:** çok önemli tweet fikri varsa sonda "Tweet fikri" (06; ayrıca invest/fikir_havuzu.md). Makro, kurumlar, sektörler, hisseler ve yeni fırsatlar için en güçlü yakın ve en güçlü karşıt görüş; hangisine neden hak verdik; tez olasılıklarında değişiklik; öneri var mı.

## Görev listesi (11.12.2026'da kuruldu)

| Ad | Zaman (TSİ) | Özel iş |
|---|---|---|
| Portföy: genel kontrol | 5 günde bir 12:47 (zincir; ilki 12.12.2026) | Genel kontrol listesi |
| Portföy: X taraması | 10 günde bir 15:47 (zincir; ilki 12.12.2026) | X taraması listesi |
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
