# X TAKIBI (KURAL 192, Enes 04.12 10:31 "Use Apify for this")
Enes'in X hesabina ve hicbir X hesabina giris YOK. Okuma Apify bulut tarayicisiyla, girissiz.
Arac: mcp__Apify__apify--rag-web-browser, path "/search", query {"query": "https://x.com/<KULLANICI>", "maxResults": 1}
Doner: profilin son ~4-5 gonderisi (sure "6h", metin, begeni, goruntulenme), status linkleri.
Sinirlar: abonelere ozel gonderiler kilitli; uzun metin "Show more" ile kesik -> tam metin icin https://x.com/<K>/status/<ID> ayni aracla.
Maliyet: Apify ucretsiz plan aylik 5$ kredi; her cagri ucretli olay. Ayda 5$ icinde kal: blok basina en cok 4-6 hesap.
Hesaplar (oncelik): StockSavvyShay, aleabitoreddit, Venu_7_, DSAkdag (favori 4, kural 107); sonra akis hesaplari.
Kullanim: her blokta (12:10, 14:30, 16:45, 19:30, 22:00) 2-4 hesap sirayla; yeni gonderi -> fikir kendi cumlemizle, 2 kaynak, hesap adi anilmaz (153). Gorulen son status ID alt_veri/x_takip.json.
Ilk test 04.12 10:32: 4 hesap da calisti.

## Hesap listesi ve dönüş (Enes 04.12 10:40, günde ~21 tarama)
TEMEL (fikir -> kendi cümlemiz, 2 kaynak, KUTU yolu): StockSavvyShay, aleabitoreddit, Venu_7_, DSAkdag, wallstengine, zephyr_z9 (YZ ve çip, 176 bin takipçi, Enes 04.12 10:41)
TEKNİK (yalnız Enes'e taslak + grafik; kural 153/171, Buffer'dan TA atılmaz): J_tradezZ, Jake__Wujastyk, TrendSpider, spluscollective, MarketMaestro1 (önce temel sonra teknik, 50 bin takipçi, Enes 04.12 10:42) (+ Venu_7_ grafikleri)
Dönüş: 12:10 Shay+Serenity+Wall St Engine | 14:30 Venu+Akdağ+J_tradezZ+MarketMaestro | 16:45 Jake+TrendSpider+Zephyr | 19:30 Serenity+spluscollective+Venu | 22:00 Shay+Serenity+Akdağ+MarketMaestro | 00:30 Wall St Engine+J_tradezZ+Zephyr | 10:00 sabah: dün gece yeni gönderisi olan 2 hesap

## 193 GÜNLÜK FİKİR TURU (Enes 04.12 10:44) — yukarıdaki "Dönüş" satırının yerine geçer
Günde 4 tur (Enes 04.12 10:47; 11:04 güncelleme): 16:45, 19:30, 22:00, 00:30. Taramaların çoğu ABD açılışından (17:30 TSİ) sonra; 12:10 turu yok. Her turda TÜM hesaplar (temel 6 + teknik 5 = 11), son 4 gönderi.
Tarama: Agent (model haiku) -> her hesap için rag-web-browser; çıktı yalnız: hesap | süre | görüntülenme | tek satır fikir | status linki. Ham sayfa ana oturuma gelmez.
Seçim: 1 temel + 1 teknik (görüntülenme/takipçi oranı, tazelik <12 saat, konu alanı). Daha önce kullanılan status ID tekrar seçilmez (alt_veri/x_takip.json).
Maliyet: 11 x 4 = 44 tarama/gün x ~0,003$ ≈ ayda 4$ (ücretsiz 5$ içinde). Sayaç 1.400/ay'ı geçerse o ay yalnız favori 4 hesap. Kredi biterse Apify durur, para çekilmez (kart yok).
Kopya yok + kendi görselimiz: SADE 20-21, benzerlik.py.
