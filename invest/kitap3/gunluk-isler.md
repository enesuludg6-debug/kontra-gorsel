# gunluk-isler
Ne zaman: Takvimdeki rutin işleri (sabah dörtlüsü, vadeli, GEX, sektör, haftalık seriler) yaparken.

## BÖLÜM 5 — İÇERİK TÜRLERİ VE GÜNLÜK AKIŞ (taslak sunuldu 22:27; Enes yorum yapmadan geçti, taslak aynen geçerli, değiştirmek isterse söyler)
5.1 Her gün (hafta sonu dahil): 10:05 Günaydın (görselsiz; kapı türü `GUNAYDIN`, yalnız kısa selam, en çok 12 kelime, rakam/$TICKER/link yok — Enes 05.12 10:36), 10:30 Günün önemli olayları (sabit görsel), 10:40 Korku-Açgözlülük, 10:50 VIX. HAFTA SONU (Enes 05.12 18:25): borsa kapalıyken VIX ve korku-açgözlülük değişmez, aynı rakam tekrar atılmaz -> Cumartesi/Pazar 10:40 korku endeksi yerine haftalık değişim tek tweet (önceki Cuma -> bu Cuma, ör. 45 -> 28), 10:50 VIX yerine kripto korku-açgözlülük endeksi (7/24 değişen tek gösterge; alternative.me), kart_gosterge.py.
5.2 Hafta içi 12:10 vadeliler (o anın verisi). 5.3 ~17:00 GEX + max pain. 5.4 Seans içi 1 sektör akışı; 2 hafta sonra ETF ortalama iyi 2 haftalık kazancı geçtiyse "ben demiştim" alıntısı, geçmediyse hiçbir şey.
5.5 Günde en az 1 opsiyon akışı (kontrat UW'dan doğrulanır). 5.6 En az 1 favori analist fikri (Shay, Serenity, Venu, Akdağ). 5.7 NEDEN→SONUÇ ZİNCİR CÜMLESİ GÜNDE EN ÇOK 1 (Enes 05.12 18:32): "Kâr artar, herkes fabrika kurar, fiyat çöker" tarzı kısa zincir cümleler iyi işliyor ama tekrar edince kalıplaşıyor; gün içindeki tüm tweetlerde toplam en çok 1 kez kullanılır (yazmadan önce bugünün tweetlerine bakılır). 5.8 Günde 2 çok uzun tweet (tez çözümü / uzun analiz).
5.9 Cumartesi tutan tespitlerin takibi (1 teknik + 1 temel, yalnız tutanlar; eski tweetin ilk satırı alıntılanabilir ama başlık yazılmaz). 5.10 Pazar önümüzdeki haftanın takvimi.
5.11 Senaryo/seviye tweetinin ertesi günü yalnız tutan maddeler için takip; takip edilecekler acik_isler.md'ye.
5.12 Bilanço öncesi beklenti tweeti. U5 (Enes 05.12): opsiyonların fiyatladığı hareket + son 8 bilançodaki ortalama gerçek hareket (UW get_earnings_history) yan yana. 5.13 Açıklanınca +1/+6/+30 dk X taraması; ilk tweet madde listesi ("$TICKER <dönem>", "kalem: gerçek / Beklenti: X", 2-3 özel kalem, rehber), hemen "neden düştü/yükseldi", 15 dk sonra analiz + beğendim/beğenmedim.
5.14 Günde 30-50 sistem tweeti; sayı için zayıf tweet yok. 5.15 Öncelik son dakika. 5.16 Zamana duyarlı arka arkaya, diğerleri 10-20 dk arayla. 5.17 X taraması açılış öncesi 2 saatte bir, sonra her saat, 01:00'e kadar. 5.18 Biçimler karışık: kısa tek cümle, tartışma açan görüş, açıklayıcı (tek kavramla haber), tarihsel istatistik.

## SERİLER (Enes 05.12 15:15 onay; takvimde seri_* işleri, açıklama takvim.json'da)
- SERİ BAŞLIĞI YOK (Enes 15:45): seri adları yalnız iç takvim adıdır. Tweette 'Günün balinası:', 'Ne demiştik', 'Kongre ne aldı' gibi başlık/etiket yazılmaz; tweet doğrudan konunun kendisiyle başlar (kapı yasak.py'de durdurur). 5.9'daki 'ilk satır aynen' alıntısı da başlıksız yapılır.
- Günlük: 19:00 Günün balinası (en büyük opsiyon işlemi, kart) · Hafta içi 21:00 '1 dakikada 1 kavram' (sade, örnekli; kavramlar alt_veri/kavramlar.md, tekrar yok) · Hafta içi 23:30 Karanlık havuzun en büyüğü (blok kart).
- Haftalık: Pzt 19:00 Kongre ne aldı · Salı 19:00 İçeriden alım · Çarşamba 19:00 Bellek ve çip nabzı · Perşembe 19:00 Açığa satış listesi · Cuma 23:30 Haftanın kazanan ve kaybedenleri · Cmt 20:00 Haftanın yanlışı · Pazar 20:00 Bir tez (uzun).
- Ek (Enes 15:44): Salı 21:30 Analist ne dedi? · Çarşamba 21:30 Fon ne aldı? (13F, 45 gün gecikme notu) · Cuma 13:30 Hafta sonu öncesi pozisyon (vade, max pain, GEX).
- Aylık: ayın ilk Pazar'ı 20:30 Sezon karnesi.
- Seri tweetleri de kapı, doğrulama, görsel kurallarına tabi; veri yoksa o gün atlanır, takvim.py bitti + DONGU notu. Aynı gün aynı ticker en çok 2 tweet (seri dahil).
- Pazar 19:00 haftalık takvim tweeti, Cumartesi 'gelecek hafta bilançolar' atıldıysa ekonomik veri/Fed takvimi açısından yapılır.

## BRİF SCRİPTLERİ (KITAP3)
Rutin işte önce varsa brif scriptini çalıştır (veriyi çeker, süzer, 15 satır verir); modele ham veri yüklenmez. Script yoksa bu işi ilk yaptığında yaz: invest/brif/<is>.py. Sıra: sabah_dortlu, gex, vadeli, sektor. SABAH (Enes 05.12 18:34): sabah_dortlu işi önce `python3 invest/brif/sabah.py [--korku X] [--kripto Y]` çalıştırır (günaydın, olaylar, korku-açgözlülük, VIX, BTC; en çok 15 satır). CNN ve kripto korku endeksi kabuktan açılmaz: önce WebFetch ile değeri al, argümanla ver.
