# 06 · Güncelleme protokolü

> Her kontrolde ve her öneriden önce `08_karar_kurallari.md` uygulanır (körü körüne inanmama, her ihtimal, fikir değiştirme ve sahip çıkma ölçütleri, önyargı listesi). Ölçülebilir her yeni tahmin `09_tahmin_karnesi.md`'ye yazılır, vadesi gelenlerin sonucu işlenir. Her öneri için karar kartı açılır (`kararlar/SABLON.md`), alternatifi gölge portföy olarak izlenir (`10_karar_karnesi.md`); tez olasılıkları 08 §9'a göre güncellenir; büyük kararda ajansız bağımsız hakem katmanları (08 §10). Her kontrolde yeniden dengeleme alarmı (ağırlık hedeften >3 puan sapma ya da portföy zirveden −%15) kontrol edilir.

## Ne zaman bakılır

- **Olay bazlı (zorunlu):** `04_portfoy_ve_tezler.md` bölüm 5'teki her tarih (ÜFE, PCE, TÜFE, FOMC, portföy hisselerinin bilançosu), CoreWeave/HY primi eşikleri, Brent 100 $.
- **Genel kontrol (5 günde bir) ve X taraması (10 günde bir):** ayrıntı `gorevler.md`.
- **Aylık:** senaryo olasılıkları ve kurum görüşleri gözden geçirilir; yeni kurum notları `01` dosyasına değil, günlüğe özet olarak eklenir.
- **Enes istediğinde:** her zaman.

## Gerçek portföy ağırlıkları (Enes 11.12 16:19)

Enes portföy görseli hazırlatmak için ekran görüntüsü attığında, görüntüdeki gerçek hisse ağırlıkları okunur ve `veri/gercek_agirliklar.csv`'ye tarihle yazılır (hisse, gerçek ağırlık, 04'teki hedef ağırlık, sapma). Hedeften 3 puandan fazla sapan hisse ya da hedefte olmayan bir hisse varsa yeniden dengeleme alarmı çalışır: Enes'e görselle birlikte ayrıca kısa not ("ben olsam ...") ve günlüğe kayıt. Alım planı parçaları (04 bölüm 6) nedeniyle beklenen sapmalar ayrıca belirtilir. Zamanlanmış kontroller sapma için önce bu dosyadaki en son kaydı kullanır; kayıt eskiyse fiyat hareketiyle tahmin eder ve bunu belirtir.

## Bilgi kaynakları (Enes 11.12 16:09) — her kontrolde

1. **Kurumsal raporlar:** Makro görünüm, sektör notları, portföy hisseleri ve aynı sektördeki diğer hisseler hakkındaki notlar, hepsi okunur (liste: `07_izleme_listesi.md` A). Son kontrolden bu yana çıkanlar özetlenir; kurumun 2026 isabetine göre ağırlıklandırılır.
2. **Sektör rakipleri:** Yalnız bizim hisseler değil, aynı sektördeki diğer hisselerin bilançoları, rehberleri ve haberleri de tezlere girdi olur (07 B). Bir rakip bizim hisseden açıkça daha iyiyse değişim önerilir.
3. **X taraması (10 günde bir, ayrı görev; Enes 11.12 16:15):** Görüşümüze yakın ve karşıt görüşler ayrı ayrı toplanır (07 C). Her biri için dayandığı varsayım → onu test eden veri → karar (Aşama 1'deki çelişki protokolü). X'teki iddia tek başına karar sebebi değildir, birincil kaynakla doğrulanır.
4. **Her şey yeniden tartılır:** Yeni bilgi makro, sektör ve hisse tezlerinin hepsine karşı değerlendirilir; yalnız ilgili tek tez değil.

## Karar çerçevesi: veri tezi destekliyor mu?

Her yeni veri (makro veri, Fed, bilanço, rehber, haber, Enes'in gönderdiği bir şey) için:

1. **Hangi tezle ilgili?** Makro (senaryo, Fed, kredi), sektör (darboğaz, talep, fiyatlama gücü) ya da hisse (bölüm 4'teki tez).
2. **Tezi ne yapıyor?** Destekliyor / nötr / zayıflatıyor / bozuyor. Gerekçesi bir cümleyle, rakamla yazılır.
3. **Aksiyon (seviyeye göre):**

| Sonuç | Makro | Sektör | Hisse |
|---|---|---|---|
| Destekliyor | Olasılıklar korunur ya da ilgili senaryo ↑ | Ağırlık korunur, gerekirse ↑ önerisi | Devam; alım planının sıradaki parçası |
| Nötr | Değişiklik yok, günlüğe not | Değişiklik yok | Değişiklik yok |
| Zayıflatıyor | Olasılık ayarı (en fazla ±10 puan) | Ağırlık ↓ önerisi, "İzlemede" | Senaryo puanı en fazla −2, ağırlık ↓ önerisi, "İzlemede" |
| Bozuyor | Senaryo yeniden kurulur, sektör ağırlıkları yeniden hesaplanır | Sektör çıkarılır ya da yeni sektör eklenir | Hisse çıkarılır; yerine önce mevcut hisseler, sonra aday evreninden en uygun hisse önerilir |

4. **Zincir etkisi:** Makro değişirse sektörlere, sektör değişirse hisselere bakılır (Aşama 1 → 2 → 3 → 4 mantığı). Büyük değişiklikte `kod/sim.py` ile simülasyon yeniden çalıştırılır.
5. **Tez durum panosu** (`04` bölüm 1b) ve günlük güncellenir.

Hiçbir tercih kalıcı değil: bugün dışarıda tutulan bir sektör ya da hisse, onu dışarıda tutan gerekçe veriyle ortadan kalkarsa yeniden değerlendirilir.

## Nasıl bakılır (sıra)

1. **Makro:** Yeni veri hangi senaryoyu güçlendiriyor? Baz/boğa/ayı olasılıkları değişmeli mi? (en fazla ±10 puan bir seferde, gerekçeli)
2. **Sektör:** Sektör ağırlıklarını değiştirecek kadar güçlü bir kanıt var mı? (ör. 2028 capex rehberi, sipariş verisi, kredi primi)
3. **Hisse:** Her hissenin "tezi bozacak gelişme" satırını kontrol et. Senaryo puanı en fazla ±2 değişir, eski ve yeni puan + kanıt yazılır.
4. **Portföy:** Gerekirse yalnız mevcut hisselerle ağırlık önerisi; `kod/evalp.py` ile önce/sonra ölçüleri tablo halinde.
5. **Kayıt:** `05_karar_gunlugu.md`'ye tarihli satır, sonra `04` güncellenir. Enes onaylamadığı öneri portföye işlenmez, günlükte "öneri" diye kalır.

## Commit

```bash
cd /home/claude/kontra-gorsel
git add portfoy/
git -c user.name="Portfoy bot" -c user.email="noreply@anthropic.com" commit -m "portfoy: <kısa açıklama>"
git -c push.negotiate=true push -q origin main
```

Push öncesi `git pull --rebase` (başka hesaplar da aynı depoya yazıyor). Yalnızca `portfoy/` klasörü eklenir.
