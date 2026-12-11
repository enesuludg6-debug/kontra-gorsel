# Portföy görevleri (zamanlanmış kontroller)

Enes 11.12.2026 15:51: portföy kontrolleri de Twitter devir sistemine bağlı. Hesap ya da sohbet devrinde (`invest/devir.py hazirla`) bu görevler, `invest/alt_veri/zamanli_isler.json`'a kayıtlı oldukları için otomatik olarak yeni hesaba/sohbete taşınır. Her görev kurulduktan sonra `python3 invest/devir.py kaydet "<ad>" "<at>" "<mesaj>"` ile kaydedilir.

## Kilit

Görev en başta `invest/AKTIF_HESAP.md` içindeki `AKTIF:` satırına bakar; mesajdaki `HESAP=` etiketiyle aynı değilse hiçbir şey yapmaz ve kendini kapatır. Portföy görevlerinde kural 146 oturum kilidi uygulanmaz (görevler tweet zincirinden ayrı bir sohbette çalışabilir); yalnız AKTIF etiketi kontrol edilir.

## Ortak gövde (her görev mesajında aynen)

> Kilit: invest/AKTIF_HESAP.md içindeki AKTIF satırı bu mesajdaki HESAP etiketiyle aynı değilse hiçbir şey yapma ve görevi kapat (portföy görevlerinde kural 146 oturum kilidi uygulanmaz). git -C /home/claude/kontra-gorsel pull (depo yoksa add_repo enesuludg6-debug/kontra-gorsel push erişimi ve klon). portfoy/README.md, portfoy/04_portfoy_ve_tezler.md, portfoy/05_karar_gunlugu.md (son kayıtlar) ve portfoy/06_guncelleme_protokolu.md oku. Veriyi birincil kaynaktan doğrula; ilgili makro, sektör ve hisse tezlerini 06'daki karar çerçevesiyle değerlendir (destekliyor / nötr / zayıflatıyor / bozuyor). 04'teki tez durum panosunu ve 05 karar günlüğünü güncelle; değişiklik gerekiyorsa "ben olsam" önerisi yaz ve portfoy/kod/evalp.py ile önce/sonra ölçülerini ver. Yalnız portfoy/ klasörünü commit + push et. Enes'e tek kısa mesaj (SendUserMessage): ne geldi, hangi tez ne oldu, öneri var mı. Sonu: "Bu bir analiz, yatırım tavsiyesi değildir."

## Haftalık kontrol listesi (Cumartesi görevi bunu eksiksiz uygular)

1. Bir sonraki Cumartesi görevini kur ve `devir.py kaydet` ile kaydet.
2. Kurumsal raporlar: son haftada çıkan makro, sektör ve hisse notları (07 A), portföy hisselerinin ve rakiplerinin analist not/hedef değişiklikleri.
3. Sektör rakipleri: haftanın bilançoları, rehberleri, sipariş ve capex haberleri (07 B).
4. X taraması: yakın görüşler ve karşıt görüşler ayrı ayrı, her portföy hissesi ve sektör için (07 C).
5. Makro: haftanın verileri, Fed konuşmaları, piyasa fiyatlaması, kredi primleri.
6. Ölçüler: fiyatları güncelle, beta, yükseliş/düşüş ÷ beta, ayı kaybı (`kod/evalp.py`).
6b. Konsensüs revizyonları (30/90 gün) portföy hisseleri ve rakipler için `veri/revizyon.csv`'ye; içeriden işlemler (yönetici alış/satış); değerleme bandı (08 §7-5) ve yeniden dengeleme alarmı.
6c. Ayın ilk Cumartesi: aylık şeytanın avukatı turu, tahmin karnesinin aylık isabet hesabı (09) ve 13 alt sektörün hepsinin yeniden puanlanması (08 §8; portföy dışındakiler dahil, 04 bölüm 1c giriş/çıkış kriterleri). Bilanço sezonu sonrası ilk Cumartesi: Aşama 2 tam yenileme.
7. Hepsini makro, sektör ve hisse tezlerine karşı yeniden değerlendir (06 karar çerçevesi + 08 karar kuralları: yanıldım kriterleri, sahip çıkma testi, önyargı listesi, en az dört senaryo), tez panosunu, günlüğü ve tahmin karnesini güncelle, gerekiyorsa "ben olsam" önerisi (güven yüzdesiyle).
8. Gelecek haftanın olayları; yeni bilanço tarihleri için görev gerekiyorsa kur ve kaydet.
9. Enes'e tek mesaj: haftanın özeti, değişen tezler, yakın ve karşıt en güçlü görüş, öneri.

## Görev listesi (11.12.2026'da kuruldu)

| Ad | Zaman (TSİ) | Özel iş |
|---|---|---|
| Portföy: haftalık kontrol | Her Cumartesi 12:47 (zincir) | Önce bir sonraki Cumartesi için aynı görevi kur ve kaydet. Haftanın fiyatları, portföy hisselerinin haberleri ve rehber değişiklikleri; ölçüler (beta, yükseliş/düşüş ÷ beta, ayı kaybı); gelecek haftanın olayları |
| Portföy: Kasım ÜFE | 15.12.2026 17:15 | Kasım ÜFE (BLS) → enflasyon ve Fed tezi |
| Portföy: Kasım PCE | 23.12.2026 17:15 | Kasım PCE (BEA) → çekirdek PCE, Fed tezi |
| Portföy: Aralık TÜFE | 13.01.2027 17:15 | Aralık TÜFE (BLS) → Ocak FOMC olasılığı |
| Portföy: FOMC ve META/CLS | 28.01.2027 09:35 | FOMC kararı ve Warsh; META 2028 capex rehberi; CLS |
| Portföy: COHR, SITM, AMZN | 05.02.2027 09:35 | COHR işletme nakdi; SITM entegrasyon; AMZN 2028 capex rehberi ve AWS |
| Portföy: NVT, ALAB, VRT | 11.02.2027 09:35 | Elektrik/soğutma siparişleri; ALAB rehberi |
| Portföy: DELL | 26.02.2027 09:35 | AI siparişleri, birikmiş sipariş, müşteri finansmanı |
| Portföy: CRDO ve AVGO | 04.03.2027 09:35 | Bağlantı ve özel çip; AVGO 2027 AI gelir hedefi |
| Portföy: 13F dosyaları | 17.02.2027 10:35 | 4. çeyrek 13F: büyük fonların portföy hisselerimizde ve rakiplerde pozisyon değişiklikleri |

Bilanço tarihlerinin çoğu tahmini. Görev çalıştığında bilanço henüz açıklanmamışsa, gerçek tarihin ertesi sabahına yeniden kurulur ve kaydedilir. Yeni portföy hissesi eklenirse bilanço görevi de bu tabloya ve sisteme eklenir.
