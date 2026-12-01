# KURAL 94 — Kurumsal ayak izi + teknik uyum puanı (Enes 26.11 10:16)

Enes: "ekran görüntülerini attığım zaman onları olduğu gibi yorumlamayacaksın, aynı zamanda kendi teknik analizini yapacaksın ve bizim teknik düşüncemize en çok uyanları daha çok beğendiğini söyleyeceksin, 1'le 10 üzerinden sıralarsın."

Kaynak: arkadaşının Unusual Whales Retail Pro hesabı; listeler "Enes" (portföy 8) ve "Enes Takip" (ilgi listesi 23). Görüntüler TSİ sabah gelir.

## Akış
1. Her görüntüyü Read ile aç. Her hisse için yalnız GÖRÜNEN değerleri /tmp/akis.json'a yaz (`python3 invest/akis_puan.py sablon` biçimi): call_prim / put_prim (M$), sweep_call / sweep_put (ask tarafı sweep sayısı), uzun_vade (büyük işlemler >= 30 gün), dp [[fiyat, milyon adet]], not (en büyük 1-2 işlem: vade, kullanım fiyatı, prim). Görünmeyen alan boş; tahmin yok. Okunamayan görüntü varsa Enes'e hangisi olduğunu tek cümleyle söyle.
2. `python3 invest/akis_puan.py puan /tmp/akis.json --kart` çalıştır. Gerekirse puanı yükselten/düşüren unsuru smc_ek.py, formasyon.py, raindrop.py ile kontrol et (skill enes-teknik-smc kanıt kuralı: taban oran + Wilson).
3. Enes'e SendUserMessage:
   - Başlık: "Kurumsal ayak izi + teknik uyum — GG.AA"
   - En çok beğendiklerim (puan >= 7): sıra, puan, 2 satır neden (akış ne diyor + teknik ne diyor + çakışma).
   - Orta (4-6): tek satır.
   - Beğenmediklerim (1-3): tek satır, neden (ör. "call alımı var ama fiyat EMA200 altında ve haftalık trend aşağı; bizim tarz değil").
   - Çelişkiler: akış güçlü ama teknik zayıf (ya da tersi) olanları ayrıca belirt.
   - Kart: SendUserFile g/akis_puan_<tarih>.png.
4. DONGU: "- SS:DD (GG.AA) AKIS-PUAN: <ilk 3 hisse ve puanları>".

## Puan (10)
TEKNİK 6 = T1 dip bölgesi 2 + T2 kanıtlı kalıp 2 (yalnız tarama_kanit ÜSTÜN: dip_avcisi, derin_dip; kanıtsız dip kalıbı 1) + T3 dönüş izi 1 + T4 büyük trend 1.
AKIŞ 4 = A1 call primi payı (>=%65: 2, >=%55: 1) + A2 uzun vade ve call sweep ağırlığı 1 + A3 karanlık havuz bloğu fiyatın 1 ATR içinde 1.
CEZA: bilanço <= 7 gün -1, destek kırılımı -1, aşırı uzama -1. Sonuç 1-10.
Ağırlıklar sabit; ölçüm (`akis_puan.py olc`, 20 işlem günü ve n>=10 sonra) puan>=7'nin <7'den iyi gitmediğini gösterirse Enes'e ağırlık değişikliği öner.

## Yasaklar
- "Al", "sat", hedef fiyat yok; "bizim yaklaşımımıza uyum" dili.
- Otomatik tweet yok. Gruba ham veri / UW ekran görüntüsü gitmez; yalnız bizim yorum ve kartımız.
- Karttaki tek imza "ENES ULUDAĞ" sağ alt.

## Hesap kopyasından birleştirilen satırlar (29.11 senkron; repo esas)
Repo `/home/claude/kontra-gorsel/invest`. Her zaman Türkçe. Repodaki `invest/skills/enes-akis-puan.md` kopyasıyla çelişirse kopya geçerli.
Enes: ekran görüntülerini olduğu gibi yorumlama; kendi teknik analizini yap, bizim teknik düşüncemize en çok uyanları daha çok beğendiğini söyle, 1-10 puanla ve sırala.
1. Her görüntüyü Read ile aç. Her hisse için yalnız GÖRÜNEN değerleri /tmp/akis.json'a yaz (`python3 invest/akis_puan.py sablon` biçimi): call_prim / put_prim (M$), sweep_call / sweep_put, uzun_vade (büyük işlemler >= 30 gün), dp [[fiyat, milyon adet]], not (en büyük 1-2 işlem). Görünmeyen alan boş; tahmin yok. Okunamayan görüntüyü Enes'e tek cümleyle söyle.
2. `python3 invest/akis_puan.py puan /tmp/akis.json --kart`. Gerekirse smc_ek.py, formasyon.py, raindrop.py ile kontrol (enes-teknik-smc kanıt kuralı: taban oran + Wilson).
3. Enes'e SendUserMessage: "Kurumsal ayak izi + teknik uyum — GG.AA"; en çok beğendiklerim (>=7) sıra + puan + 2 satır neden (akış + teknik + çakışma); orta (4-6) tek satır; beğenmediklerim (1-3) tek satır neden; çelişkiler ayrı. Kart SendUserFile g/akis_puan_<tarih>.png.
TEKNİK 6 = T1 dip bölgesi 2 (aşırı satım 1 + destek yakını 1) + T2 kanıtlı kalıp 2 (yalnız tarama_kanit ÜSTÜN: dip_avcisi, derin_dip; kanıtsız dip kalıbı 1) + T3 dönüş izi 1 + T4 büyük trend 1 (EMA200 üstü ya da haftalık supertrend yukarı).
Ölçüm: `akis_puan.py olc` (20 işlem günü, n>=10); puan>=7 <7'den iyi gitmiyorsa Enes'e ağırlık değişikliği öner.
- Al, sat, hedef fiyat yok; "bizim yaklaşımımıza uyum" dili.
- Otomatik tweet yok. Gruba ham veri ya da UW ekran görüntüsü gitmez; yalnız bizim yorum ve kartımız.

## KURAL 143 (01.12)
Enes ekran görüntüsü atmasa da Unusual Whales bağlıysa akış puanı doğrudan araçlarla hesaplanır (enes-teknik-smc KURAL 143 katman 2-4); ekran görüntüsü gelirse sütunlar: %OTM, %Total Vol (o aralıktaki pay), Sweep, Floor, Interval Vol, Vol/OI (>1 yeni pozisyon olabilir, ertesi gün OI ile teyit).

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.

- KURAL 159 UW MENÜSÜNÜN TAMAMI (Enes 01.12 21:00: 'bunların neredeyse hepsiyle içerik fikri oluştur, hisse analizi ve puanlama metriklerine ekle, her sohbet ve hesapta çalışsın'): invest/UW_MENU.md esas. 159-A menü kutusu -> MCP aracı -> format kodu (uw_format.py, 47 kod) -> puan kalemi tablosu; yasaklar sabit (Polymarket/tahmin=kumar, Trump/POTUS/Congress=siyaset, Crypto, Trading Journal/Portfolios=156, Stock Talk). 159-B UW SİNYAL PUANI: python3 invest/uw_skor.py hesapla <T> '<json>' (akis, oi, havuz, gex, delta, analist, iceriden, kurum, sezon, aciga, iv, piyasa, temel, bilanco; 0-10, <6 kalem = zayıf kanıt). Sabah analizinde her derin hisseye 'UW n/10' yazılır, eşitlikte UW yüksek öne, UW<=3 'akıllı para karşı' notu; akış puanında (94) ikinci görüş, 3+ ayrışma çelişki; tweet yönü UW ile çelişemez (UW<=3 iken yükseliş yazılmaz); uw>=7 karnesi Cumartesi. 159-C ritim: günlük ALARM/AKIS/GEX/NETFLOW/OI-TEYIT, haftalık EKONOMI/SEZON/ANALIST/KURUM/ICERIDEN/DELTA/EXPOSURE/SEKTOR-AKIS/TARAMA/HESAP/ZINCIR, aylık FISKAL/FDA/HARITA/TEMEL; seçim o günün en olağandışı verisi.
