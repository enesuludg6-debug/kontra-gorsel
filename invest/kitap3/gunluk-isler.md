# gunluk-isler
Ne zaman: Takvimdeki rutin işleri (sabah dörtlüsü, vadeli, GEX, sektör, haftalık seriler) yaparken.

## BÖLÜM 5 — İÇERİK TÜRLERİ VE GÜNLÜK AKIŞ (taslak sunuldu 22:27; Enes yorum yapmadan geçti, taslak aynen geçerli, değiştirmek isterse söyler)
5.1 Her gün (hafta sonu dahil): 10:05 Günaydın (görselsiz; kapı türü `GUNAYDIN`, yalnız kısa selam, en çok 12 kelime, rakam/$TICKER/link yok — Enes 05.12 10:36), 10:30 Günün önemli olayları (sabit görsel), 10:40 Korku-Açgözlülük, 10:50 VIX.
5.2 Hafta içi 12:10 vadeliler (o anın verisi). 5.3 ~17:00 GEX + max pain. 5.4 Seans içi 1 sektör akışı; 2 hafta sonra ETF ortalama iyi 2 haftalık kazancı geçtiyse "ben demiştim" alıntısı, geçmediyse hiçbir şey.
5.5 Günde en az 1 opsiyon akışı (kontrat UW'dan doğrulanır). 5.6 En az 1 favori analist fikri (Shay, Serenity, Venu, Akdağ). 5.7 En çok 1 basit sebep-sonuç tweeti. 5.8 Günde 2 çok uzun tweet (tez çözümü / uzun analiz).
5.9 Cumartesi "Ne demiştik, ne oldu" (1 teknik + 1 temel, yalnız tutanlar; ilk satır aynen). 5.10 Pazar önümüzdeki haftanın takvimi.
5.11 Senaryo/seviye tweetinin ertesi günü yalnız tutan maddeler için takip; takip edilecekler acik_isler.md'ye.
5.12 Bilanço öncesi beklenti tweeti. 5.13 Açıklanınca +1/+6/+30 dk X taraması; ilk tweet madde listesi ("$TICKER <dönem>", "kalem: gerçek / Beklenti: X", 2-3 özel kalem, rehber), hemen "neden düştü/yükseldi", 15 dk sonra analiz + beğendim/beğenmedim.
5.14 Günde 30-50 sistem tweeti; sayı için zayıf tweet yok. 5.15 Öncelik son dakika. 5.16 Zamana duyarlı arka arkaya, diğerleri 10-20 dk arayla. 5.17 X taraması açılış öncesi 2 saatte bir, sonra her saat, 01:00'e kadar. 5.18 Biçimler karışık: kısa tek cümle, tartışma açan görüş, açıklayıcı (tek kavramla haber), tarihsel istatistik.

## BRİF SCRİPTLERİ (KITAP3)
Rutin işte önce varsa brif scriptini çalıştır (veriyi çeker, süzer, 15 satır verir); modele ham veri yüklenmez. Script yoksa bu işi ilk yaptığında yaz: invest/brif/<is>.py. Sıra: sabah_dortlu, gex, vadeli, sektor.
