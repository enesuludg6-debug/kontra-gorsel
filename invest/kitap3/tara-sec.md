# tara-sec
TR gündemi yalnız ABD yatırımcısını doğrudan ilgilendiriyorsa (Enes 05.12 18:01). Alıntı/flood/hızlı tarama: kitap3/gelistirme.md.
Ne zaman: X taraması, konu seçimi, kaynak ve kredi kuralları.

## BÖLÜM 7 — X TARAMASI VE KAYNAKLAR
7.1 X yalnız twitterapi.io ile okunur (x_api/). İzlenen liste ~50 hesap (x_api/liste50.json): şirket/bot/marka hesabı yok; en az 15'i yüksek değerli finans hesabı (kevinxu haritasının üst yarısı); favori 4 (Shay, Serenity, Venu, Akdağ) her zaman listede.
7.2-A HIZ: yaş < 1 saat + çoklu sinyal >= 3 -> beklemeden yaz, shareNow (NABIZ 6-A; tara.py 'HEMEN' satırı).
7.2 Seçim puanı: hız (hesabın medyanının ≥2 katı), tazelik (≤3 saat), aynı hissede ≥2 hesap, doğrulanabilir rakam/belge, konu uygunluğu (Bölüm 1.2), Türk X'inde konuşulmayan konu ek puan, son 24 saatte aynı $TICKER + aynı rakam yok, net görüş eklenebilir.
7.3 Liste yenileme (Pazar): son 7 günde <5 tweet ya da medyan görüntülenme <1.500 ya da 2 hafta sinyal yok -> çıkar, yerine yedek havuzdan gir; Enes'e tek satır (çıkan -> giren).
7.4 Opsiyon akışı kaynakları (FL0WG0D vb.) listede; kontrat her zaman UW get_flow_alerts ile doğrulanır.
7.5 Ekler (her taramanın sonunda): @eufinans'a gelen yanıtlar -> anlamlı sorulara yanıt taslağı Enes'e; Türk finans X'i -> "Türkçe boşluk" ölçüsü; 12:00 ve 22:00 kendi tweet performansı + ogren.py topla/analiz (kapi-kayit 8.4-B); aynı nabızda Buffer sent listesiyle alt_veri/buffer_kaynak.jsonl güncellenir.
7.6 KREDİ: kural 2 ay. Günlük bütçe = bakiye / (son yükleme + 60 gün'e kalan gün), xapi.gunluk_butce(); açılış öncesi 2 saatte bir tarama; görüş öncesi arama önce tarama verisinden. Pazartesi kredi raporu; Enes yükleme yapınca HEDEF_BITIS güncellenir.
7.7 Haber kaynakları: X (tek kaynak yeter, Bölüm 2), gerektiğinde WebSearch/WebFetch (Reuters, CNBC, şirket IR, SEC). Unusual Whales: GEX, akış, sektör, ETF. Yahoo: fiyat. Apify yalnız WebFetch'in açamadığı sayfa için.
