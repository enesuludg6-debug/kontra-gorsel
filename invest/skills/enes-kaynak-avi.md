---
name: enes-kaynak-avi
description: Enes'in X hesabı için X dışındaki yeni içerik kaynakları (Reddit/StockTwits, podcast/röportaj, Bigdata.com analist notları, Polymarket/Kalshi, Google Trends Türkiye) taranıp konu adayı çıkarılırken kullanılır (kural 130).
---
# KURAL 130 — KAYNAK AVI (Enes 30.11 20:58 onay)
Her kaynak günde en çok 1 tarama, sonuç `alt_veri/kaynak_avi.md`'ye (tarih + 3 aday), aynı gün tekrar taranmaz. Aday konu_puan'a girer; rakamlar kural 78/126 ile doğrulanır.

| Kaynak | Ne zaman (TSİ) | Nasıl | Tweet açısı |
|---|---|---|---|
| 1. Reddit + StockTwits | 13:00 sonrası ilk tur | WebSearch allowed_domains ["reddit.com","stocktwits.com"]: "wallstreetbets <bugün> ticker", "stocktwits trending" | Amerikalı küçük yatırımcının bugün konuştuğu hisse + bizim veriyle doğru mu |
| 2. Podcast/röportaj | 19:00 sonrası ilk tur | WebSearch: "<CEO/fon yöneticisi> interview transcript <bu hafta>", BG2Pod, All-In, Dwarkesh, CNBC, Bloomberg TV | Haber olmamış tek rakamlı cümle, kendi sözümüzle; kim söylediyse adıyla (alıntı değil aktarma) |
| 3. Bigdata.com | 15:30-16:30 (ABD açılış öncesi) | bigdata_search "analyst upgrades downgrades price target <bugün>" + portföy/YZ hisseleri; günde ~30 kredi sınırı (bigdata_help bakiye) | Aracı kurum notu: kim, ne değişti, gerekçe rakamı. Marka: "Bigdata.com" |
| 4. Polymarket/Kalshi | Fed/olay haftası her gün, değilse Sal+Per | WebFetch polymarket.com / kalshi.com olay sayfası ya da WebSearch | "Piyasa X'e %Y ihtimal veriyor" + fiyatlanan ne; kumar/bahis tavsiyesi yok, kelime 'olasılık' |
| 5. Google Trends TR | 11:00 sonrası ilk tur | WebSearch "Google Trends Türkiye <ticker/şirket>" ya da trends.google.com WebFetch (açılmazsa atla) | Türk okurun merakı: en çok aranan ABD hissesi -> merak radarına aday |

Sınırlar: Reddit/StockTwits iddiası teyitsiz alınmaz (yalnız 'konuşuluyor' gözlemi); pompa/meme hisse önerisi yok; kripto pompası yok (konsept).

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
