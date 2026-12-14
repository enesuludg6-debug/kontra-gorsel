> **ARŞİV (v1, 14.12.2026'ya kadar geçerliydi).** Uygulanmaz. Güncel sistem: `portfoy/sistem/`; bu dosyanın her kuralının v2'deki yeri `portfoy/sistem/ESLEME.md`.

# 06 · Güncelleme protokolü

> Her kontrolde karardan önce büyük resim sentezi yapılır (08 §12: kanıt defteri, çifte sayım, belirleyici değişken, net etki, hüküm). Her kontrolde ve her öneriden önce `08_karar_kurallari.md` uygulanır (körü körüne inanmama, her ihtimal, fikir değiştirme ve sahip çıkma ölçütleri, önyargı listesi). Ölçülebilir her yeni tahmin `09_tahmin_karnesi.md`'ye yazılır, vadesi gelenlerin sonucu işlenir. Her öneri için karar kartı açılır (`kararlar/SABLON.md`), alternatifi gölge portföy olarak izlenir (`10_karar_karnesi.md`); tez olasılıkları 08 §9'a göre güncellenir; büyük kararda ajansız bağımsız hakem katmanları (08 §10). Her kontrolde yeniden dengeleme alarmı (ağırlık hedeften >3 puan sapma ya da portföy zirveden −%15) kontrol edilir.

## Ne zaman bakılır

- **Olay bazlı (zorunlu):** `04_portfoy_ve_tezler.md` bölüm 5'teki her tarih (ÜFE, PCE, TÜFE, FOMC, portföy hisselerinin bilançosu), CoreWeave/HY primi eşikleri, Brent 100 $.
- **Genel kontrol (5 günde bir, hafif), derin kontrol (15 günde bir), X taraması (10 günde bir):** ayrıntı `gorevler.md`. Görevler önce `DURUM.md` okur.
- **Aylık:** senaryo olasılıkları ve kurum görüşleri gözden geçirilir; yeni kurum notları `01` dosyasına değil, günlüğe özet olarak eklenir.
- **Enes istediğinde:** her zaman.

## İşlem günlüğü (Enes 11.12 16:52)

Enes bir alım ya da satış yaptığını söylediğinde `veri/islem_gunlugu.csv`'ye yazılır (tarih, hisse, işlem, adet, fiyat, tutar, alım planının hangi parçası). Karar karnesi "önerilen" ile "yapılanı" bu kayıtla ayırır; DURUM.md'deki alım planı durumu güncellenir.

## Gerçek portföy ağırlıkları (Enes 11.12 16:19)

Enes portföy görseli hazırlatmak için ekran görüntüsü attığında, görüntüdeki gerçek hisse ağırlıkları okunur ve `veri/gercek_agirliklar.csv`'ye tarihle yazılır (hisse, gerçek ağırlık, 04'teki hedef ağırlık, sapma). Hedeften 3 puandan fazla sapan hisse ya da hedefte olmayan bir hisse varsa yeniden dengeleme alarmı çalışır: Enes'e görselle birlikte ayrıca kısa not ("ben olsam ...") ve günlüğe kayıt. Alım planı parçaları (04 bölüm 6) nedeniyle beklenen sapmalar ayrıca belirtilir. Zamanlanmış kontroller sapma için önce bu dosyadaki en son kaydı kullanır; kayıt eskiyse fiyat hareketiyle tahmin eder ve bunu belirtir.

## Bilgi kaynakları (Enes 11.12 16:09) — her kontrolde

1. **Kurumsal raporlar:** Makro görünüm, sektör notları, portföy hisseleri ve aynı sektördeki diğer hisseler hakkındaki notlar, hepsi okunur (liste: `07_izleme_listesi.md` A). Son kontrolden bu yana çıkanlar özetlenir; kurumun 2026 isabetine göre ağırlıklandırılır.
2. **Sektör rakipleri:** Yalnız bizim hisseler değil, aynı sektördeki diğer hisselerin bilançoları, rehberleri ve haberleri de tezlere girdi olur (07 B). Bir rakip bizim hisseden açıkça daha iyiyse değişim önerilir.
3. **X taraması (10 günde bir, ayrı görev; Enes 11.12 16:15):** Görüşümüze yakın ve karşıt görüşler ayrı ayrı toplanır (07 C). Her biri için dayandığı varsayım → onu test eden veri → karar (Aşama 1'deki çelişki protokolü). X'teki iddia tek başına karar sebebi değildir, birincil kaynakla doğrulanır.
4. **Her şey yeniden tartılır:** Yeni bilgi makro, sektör ve hisse tezlerinin hepsine karşı değerlendirilir; yalnız ilgili tek tez değil.

## Rakip bilançoları (Enes 11.12 16:48)

1. Bilançolarda yalnız portföy hisselerine bakılmaz. 07 B'deki rakiplerin ve talep göstergelerinin (hiper ölçekliler, TSMC, NVDA, MU vb.) bilançoları da okunur ve **bizim hisselere pay çıkarılır**: talep, fiyatlama, sipariş/birikmiş sipariş, marj, kapasite, müşteri yorumları, rehber. Her rakip bilançosu için tek satır: "<rakip> şunu söyledi → <bizim hisse> için anlamı → tez olasılığı ±".
2. Her genel kontrolde önümüzdeki 10 günün rakip bilançoları (Unusual Whales `get_upcoming_earnings`) listelenir; tezimizi etkileyecek olanlar için açıklamanın ertesi sabahına tek seferlik "Portföy: rakip bilanço <TICKER>" görevi kurulur ve `devir.py kaydet` ile kaydedilir (aynı adlı varsa kurulmaz). Birkaç rakip aynı güne düşerse tek görevde birleştirilir.
3. Portföy hissesinin bilanço görevinde, aynı hafta açıklayan rakipler de birlikte değerlendirilir.
4. **Bilanço görüşmesi dökümleri (Enes 11.12 16:51):** Portföy hisselerinin ve önemli rakiplerin bilanço görüşmesi dökümleri de okunur (Alpha Vantage EARNINGS_CALL_TRANSCRIPT, şirket yatırımcı ilişkileri webcast/döküm, Motley Fool, Quartr, Investing.com dökümleri; erişilemeyen "erişilemedi" yazılır, dolanılmaz). Bakılacaklar: rehberin ayrıntısı ve varsayımları, yönetimin tonu ve önceki çeyrekle farkı, soru-cevapta analistlerin üstüne gittiği riskler, müşteri ve sipariş yorumları, kapasite/arz ve fiyat sözleri, capex ve finansman planları, söylenmeyen ya da geçiştirilen konular. Önemli sözler kısa ve kendi cümlemizle karar kartına ve tez panosuna kanıt olarak girer (08 §9 kanıt gücü).

## Tweet fikri sunma (Enes 11.12 16:48)

Portföy taramalarında (genel kontrol, X taraması, bilanço görevleri) çok önemli bir tweet fikri görülürse:
1. `invest/fikir_havuzu.md`'ye o dosyanın biçimiyle bir satır eklenir: kaynak "portföy taraması", kendi cümlemizle fikir, ilgili ticker, durum "yeni".
2. Enes'e giden mesajın sonuna "Tweet fikri" başlığıyla en fazla 2 fikir: tek cümle konu, neden şimdi, hangi veriyle (2 bağımsız kaynakla doğrulanmış).
3. Tweet tarafının kuralları aynen geçerlidir: seçim filtresi (yapay zekayı toptan kötüleyen tez yok, Enes'in görüş profili), rakamlar 2 kaynak, metin kopyalanmaz. Portföy görevleri tweet atmaz, taslak yayınlamaz, Buffer'a dokunmaz; yalnız fikir sunar. **Son kararı tweet tarafı (tweet kuralları ve Enes) verir:** fikir kullanılabilir de elenebilir de; portföy tarafı ısrar etmez, sonucu takip etmez.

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

- Portföy görseli (Enes 11.12 18:12): aynı fon raporu tasarımı, nakit satırıyla: `python3 portfoy/kod/portfoy_rapor_nakit.py veri.json cikti.png` (endeks rakamları Unusual Whales SPY/QQQ'dan elle; Yahoo erişimi gerekmez). Nakit her görselde ayrı satır ve dağılımda yer alır. Görselde hiçbir para tutarı yazılmaz, yalnız yüzdeler (Enes 11.12 18:15). Görsel yalnız Enes'e gider.
