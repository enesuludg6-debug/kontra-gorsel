# Portföy görevleri (zamanlanmış kontroller)

Enes 11.12.2026 15:51: portföy kontrolleri de Twitter devir sistemine bağlı. Hesap ya da sohbet devrinde (`invest/devir.py hazirla`) bu görevler, `invest/alt_veri/zamanli_isler.json`'a kayıtlı oldukları için otomatik olarak yeni hesaba/sohbete taşınır. Her görev kurulduktan sonra `python3 invest/devir.py kaydet "<ad>" "<at>" "<mesaj>"` ile kaydedilir.

## Kilit

Görev en başta `invest/AKTIF_HESAP.md` içindeki `AKTIF:` satırına bakar; mesajdaki `HESAP=` etiketiyle aynı değilse hiçbir şey yapmaz ve kendini kapatır. Portföy görevlerinde kural 146 oturum kilidi uygulanmaz (görevler tweet zincirinden ayrı bir sohbette çalışabilir); yalnız AKTIF etiketi kontrol edilir.

## Ortak gövde (her görev mesajında aynen)

> Kilit: invest/AKTIF_HESAP.md içindeki AKTIF satırı bu mesajdaki HESAP etiketiyle aynı değilse hiçbir şey yapma ve görevi kapat (portföy görevlerinde kural 146 oturum kilidi uygulanmaz). git -C /home/claude/kontra-gorsel pull (depo yoksa add_repo enesuludg6-debug/kontra-gorsel push erişimi ve klon). portfoy/README.md, portfoy/04_portfoy_ve_tezler.md, portfoy/05_karar_gunlugu.md (son kayıtlar) ve portfoy/06_guncelleme_protokolu.md oku. Veriyi birincil kaynaktan doğrula; ilgili makro, sektör ve hisse tezlerini 06'daki karar çerçevesiyle değerlendir (destekliyor / nötr / zayıflatıyor / bozuyor). 04'teki tez durum panosunu ve 05 karar günlüğünü güncelle; değişiklik gerekiyorsa "ben olsam" önerisi yaz ve portfoy/kod/evalp.py ile önce/sonra ölçülerini ver. Yalnız portfoy/ klasörünü commit + push et. Enes'e tek kısa mesaj (SendUserMessage): ne geldi, hangi tez ne oldu, öneri var mı. Sonu: "Bu bir analiz, yatırım tavsiyesi değildir."

## Genel kontrol listesi (5 günde bir, "Portföy: genel kontrol" görevi bunu eksiksiz uygular; Enes 11.12 16:15)

1. 5 gün sonrası için aynı görevi kur ve `devir.py kaydet` ile kaydet.
2. Kurumsal raporlar: son haftada çıkan makro, sektör ve hisse notları (07 A), portföy hisselerinin ve rakiplerinin analist not/hedef değişiklikleri.
3. Sektör rakipleri: haftanın bilançoları, rehberleri, sipariş ve capex haberleri (07 B).
5. Makro: haftanın verileri, Fed konuşmaları, piyasa fiyatlaması, kredi primleri.
6. Ölçüler: fiyatları güncelle, beta, yükseliş/düşüş ÷ beta, ayı kaybı (`kod/evalp.py`).
6b. Konsensüs revizyonları (30/90 gün) portföy hisseleri ve rakipler için `veri/revizyon.csv`'ye; içeriden işlemler (yönetici alış/satış); değerleme bandı (08 §7-5) ve yeniden dengeleme alarmı.
6c. Ayın ilk genel kontrolünde: aylık şeytanın avukatı turu, tahmin karnesinin aylık isabet hesabı (09) ve 13 alt sektörün hepsinin yeniden puanlanması (08 §8; portföy dışındakiler dahil, 04 bölüm 1c giriş/çıkış kriterleri). Bilanço sezonu sonrası ilk genel kontrol: Aşama 2 tam yenileme.
7. Hepsini makro, sektör ve hisse tezlerine karşı yeniden değerlendir (06 karar çerçevesi + 08 karar kuralları: yanıldım kriterleri, sahip çıkma testi, önyargı listesi, en az dört senaryo), tez panosunu, günlüğü ve tahmin karnesini güncelle, gerekiyorsa "ben olsam" önerisi (güven yüzdesiyle).
7b. Karar karnesi: `python3 portfoy/kod/golge.py` ile gölge portföyleri güncelle (10), vadesi gelen karar kartlarının (1/3/6 ay) sonuç bölümünü doldur; tez olasılıklarını 08 §9'a göre güncelle; büyük karar önerisi varsa önce ajansız hakem katmanları: kriterler, kör ters analiz, karşıt görüşler (08 §10); her öneri için karar kartı aç (kararlar/SABLON.md).
8. Gelecek haftanın olayları; yeni bilanço tarihleri için görev gerekiyorsa kur ve kaydet.
9. Enes'e tek mesaj: dönemin özeti, değişen tezler, öneri.

## X taraması listesi (10 günde bir, "Portföy: X taraması" görevi)

1. 10 gün sonrası için aynı görevi kur ve `devir.py kaydet` ile kaydet.
2. Her portföy hissesi, sektörü ve makro tezimiz için görüşümüze yakın ve karşıt görüşleri ayrı ayrı topla (07 C).
3. Her görüş: dayandığı varsayım → test eden veri (birincil kaynak) → karar. X iddiası tek başına karar sebebi değil.
4. 08 karar kurallarıyla tezlere karşı değerlendir; tez panosu ve günlük.
5. Enes'e tek mesaj: en güçlü yakın ve en güçlü karşıt görüş, hangi tezi nasıl etkiledi, öneri.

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
