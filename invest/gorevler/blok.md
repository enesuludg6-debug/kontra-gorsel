# BLOK — GÜNÜN TEK ZİNCİRİ (KURAL 187, 03.12 13:36'dan [189]; Enes 03.12 13:24 "haftalık kredi en az 4-5 gün yetsin, ama en iyi sistem")
Neden: her uyanış bu sohbetin bütün bağlamını soğuk önbellekle baştan okutur (en pahalı kalem). Eskiden günde ~30 uyanış vardı (13 zincir + 8-10 tur + 4 nöbetçi + işler). Şimdi günde 7 blok + yalnız bilanço gecesi işleri. Her blok o saatin işlerini TOPLU yapar; tweetler Buffer'da önümüzdeki saatlere customScheduled ile yayılır, akış kesilmez.

BAŞLA: bağlantı kontrolü (SADE 18, kural 192: Buffer/Apify/UW; eksikse bağlan kartı Enes'e) -> `cd invest && BLOK=1 bash tur_basi.sh <HESAP>` (SADE.md + DONGU özeti basar). Sonra saatin bölümünü yap. Bitince `python3 invest/olcum.py ozet` (yalnız 10:00 ve 00:30), commit + push. SONRAKİ BLOK: `python3 invest/sonraki.py blok` -> send_later (aynı ad + bu mesajın aynısı) + `python3 invest/devir.py kaydet`.
Kurallar: SADE.md. Yayın yolu: kapı KUTU'su (OTOMATIK/KANIT/KUCUK Buffer, ENES Enes'e + stok).

## 10:00 SABAH
- Sabah kontrolü (gorevler/sabah.md adımları; DONGU'da bugün 'SABAH' satırı varsa atla) + olcum.py ozet/seri/stok/fikir + sektor_akis.py kontrol.
- Hafta içi: "Bugünün önemli olayları (TSİ)" tweeti hazırla -> Buffer customScheduled 10:30 (günün ilk tweeti, 166).
- Sal-Cmt: korku endeksi (kart_gosterge) -> Buffer customScheduled 10:40 (yalnız bölge değişimi ya da uç değerde metin uzar; her gün kısa tweet).
- Sabah analizi (gorevler/sabahanaliz.md, 141): rapor Enes'e ~10:20.
- Enes'e 1 satır: plan + pano.
- 11.12 (bir kez, 186/187/188): `olcum.py geri 8` + `olcum.py seri` ile 27.11-02.12 (Opus, eski sistem) ve 04-10.12 (Sonnet + sade) kıyası: Enes düzeltme/gün, sistem tweeti medyan görüntülenme. Enes'e 2-3 satır: sade sistem kalıcı mı, Sonnet kalıcı mı; Ayarlar > Kullanım ekran görüntüsü iste.

## 12:10 VERİ + TUR
- VADELİLER TWEETİ (Enes 04.12 11:44 'hergün atılsın', kural 195): hafta içi HER GÜN ilk iş; `python3 invest/vadeli_panel.py g/vadeli_<GGAA>_<SSDD>.jpg` (kural 168, görsel tweetten en çok 10 dk önce) + vadeli yönü sebebi 1 haber kaynağıyla; metin kısa, rakamlar panel çıktısıyla aynı, Enes sesi, kapıdan geçir, Buffer shareNow. Hafta sonu yok. O ANIN VERİSİ (Enes 04.12 11:46): panel ve metin atmadan hemen önce alınır, tweet rakamları panel stdout ile aynı; panel 1 dk son fiyat kullanır (Yahoo gecikmesi ~10 dk kalır, görsel saati gerçek saatten geri olabilir).
- gorevler/veri.md (günün veri işleri, yalnız uç değer, ≤2 tweet).
- Tur (gorevler/tur_kisa.md = sade tur, 2-5 arası): son dakika + öncelikli türler; 2-3 tweet, 12:30-14:20 arasına yay.

## 14:30 TUR
- FİKİR TURU (193, 16:45/19:30/22:00/00:30; 12:10 ve 14:30 yok; çoğu açılıştan sonra): X_TAKIP.md tüm hesaplar haiku alt ajanla, en iyi 1 temel + 1 teknik -> kendi tweetimiz (SADE 19-21).
- Tur: 2-3 tweet, 14:45-16:30 arasına yay. Opsiyon akışı (≥1/gün) burada ya da 19:30'da.

## 16:45 GEX + TUR
- Hafta içi GEX bülteni (gorevler/gexbulten.md). Cuma: vade sonu (max pain + GEX) dahil.
- Tur: ABD açılışı 17:30 sonrası için 2-3 tweet, 17:40-19:15 arasına yay.

## 19:30 SEKTÖR + TUR
- İşlem günü: sektör akışı (182, UW get_market_sector_tide tüm sektörler, en dikkat çekeni 1 tweet; `sektor_akis.py kaydet`).
- Tur: 2-3 tweet, 19:45-21:45 arasına yay. Cumartesi: "Ne demiştik, ne oldu" (gorevler/karne.md). Pazar: vadeli eğri (vadeli.md) + haftalık takvim (takvim.md).

## 22:00 TUR
- Tur: 2-3 tweet (uzun analiz / tez çözümü için en iyi saat), 22:15-00:15 arasına yay. Pazar: performans raporu (performans.md) + Enes'e X analytics CSV hatırlatması.

## 00:30 GECE
- Son dakika varsa 1-2 tweet. Gece özeti (gorevler/gece.md): DONGU'ya + Enes'e en çok 2 satır, olcum.py ozet. Ertesi günün bilanço işleri `isler.py durum` ile kurulu mu kontrol (kurulu değilse kur). `devir.py kontrol`.

## Bilanço gecesi
Bilanço işleri (isler.py) ayrı send_later olarak kalır; acil tweetler arasız (174). Blok o saate denk gelirse bilanço önce.


## 03.12 (189-B)
İstisna kalktı (Enes 14:01): normal KUTU yolu, Buffer'dan at, yalnız ENES kutusu Enes'e.
