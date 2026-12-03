# VERİ TURU 12:10 HER GÜN (KURAL 186 SADE, Enes 03.12 13:17)
30 ayrı veri zincirinin yerine tek görev. Amaç: aynı içerik, çok daha az kredi; tweet yalnız UÇ DEĞER varsa.

1. Bugünün listesinden (aşağıda) sırayla her işin görev dosyasındaki VERİ adımını çalıştır (gorevler/<ad>.md içinde `python3 invest/...` komutu; dosyanın tamamını okuma, `grep -n "python3" gorevler/<ad>.md`).
2. Her sonuç için tek soru: tarihsel olarak uç mu (son 1-5 yılın en düşük/yüksek %10'u, bölge değişimi, yılın en yükseği/düşüğü)? Değilse tweet YOK, DONGU'ya tek satır.
3. Uç olanlardan en güçlü EN ÇOK 2'si tweet olur (KUTU=OTOMATIK -> kapı GEÇTİ -> Buffer; 03.12 bugünlük kuralı yalnız 03.12). Görsel: o işin mevcut kartı; korku ise kart_gosterge (181).
4. `python3 invest/olcum.py seri` kaydında ilgili seri adıyla kayıt (kayit.py --tur VERI-<AD>).

## Günlere göre liste (eski zincirlerin günleri)
- Pazartesi: aciga, faiz (çift hafta), revizyon, + radar/iceriden yönetici alımları
- Salı: aaii2 (perspektif), fedwatch, bakir_altin (tek hafta)
- Çarşamba: kredi, korelasyon (tek hafta)
- Perşembe: aaii (yeni hafta, 18:40'tan sonra çıkıyor -> veri turu Perşembe ertesi gün Cuma'da kullanır), iceriden, kuyruk
- Cuma: fed, vix, faktor, vadesonu (max pain + GEX; 16:20 önemliyse tur içinde)
- Cumartesi: genislik, putcall, kalabalik, akiskarne, haftalikozet, ilgisira
- Pazar: rotasyon, analist, sezon, dortgrafik
- Ayın ilk 7 günü: ayinozeti. Her gün: keylevels/sektör ısı haritası yalnız büyük hareketde (hareket_radari.py).

Geri açma: bir seri 17.12 seri karnesinde güçlü çıkarsa ya da Enes isterse alt_veri/kapali.json listesinden çıkarılır, kendi zinciri geri gelir.
