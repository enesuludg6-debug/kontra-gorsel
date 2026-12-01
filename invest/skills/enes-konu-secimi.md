---
name: enes-konu-secimi
description: Enes'in X hesabında her paylaşım turunda konu adaylarını beğeni verisine göre puanlayıp (konu_puan.py) atılacak tweeti seçerken ve zayıf konuyu elerken kullanılır (kural 87).
---
# Konu seçimi puanı (kural 87)

Amaç: hafta içi 18-26 tweet sınırında her tweet güçlü olsun. Sayı doldurmak için zayıf konu atılmaz; konu hisle değil veriyle seçilir.

## Adımlar (her turda, yazmadan önce)
1. 2-4 konu adayı çıkar (son dakika taraması, tur mesajındaki adaylar, portföy hisselerinin günlük hareketi, `ayrisma.py` sinyali).
2. Her aday için:
   `python3 invest/konu_puan.py --tur <TÜR> --saat <SS> --portfoy 0/1 --kaynak <n> --taze 0/1 --tekrar 0/1`
   - tür: HABER, PORTFOY, EGITICI, MAKRO, BILANCO, TEKNIK, BAGLAM-GORUS…
   - portföy: Enes'in portföy/ilgi listesi (DURUM.md, enes-portfoy-analiz).
   - tekrar: son 7 günde aynı konu (`grep` performans_veri.csv + DONGU).
3. En yüksek puanlıyı yaz. 60 ve üstü: at. 50-59: ancak günün 18 alt sınırına yetişmek gerekiyorsa ve saat 23'ten sonraysa. 50 altı: atma.
4. DONGU satırına tüm adayların puanını yaz: `KONU-PUAN: NBIS düşüş=88, PCE eğitici=74, RKLB Mizuho=41 (tek kaynak)`.

## Puan neye bakar
- Tür (25): o türün geçmiş beğeni ortalaması / hesap ortalaması (portföy ve eğitici en yüksek).
- Saat (20): o saatin geçmiş beğeni ortalaması (13, 17, 20-23 güçlü).
- Portföy bağı (20), kaynak sayısı (2+ = 20, 1 = 8), tazelik (son 2 saat = 15), tekrar cezası (−30).

## Önceliği artıranlar (puan eşitse)
- Kural 66 testinin sonucu çıktıysa (tutan yorum).
- `ayrisma.py` SİNYAL verdiyse ve bugün kullanılmadıysa.
- Günün portföy dosyası (86-c) ya da akşam eğiticisi (86-d) eksikse.

## Haftalık ayar
- Pazar performans raporunda `konu_puan.py` ağırlıkları gözden geçirilir: puanı 70+ olup 2'den az beğeni alan tweetler listelenir, nedeni DERSLER.md'ye yazılır.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.

- KURAL 159 UW MENÜSÜNÜN TAMAMI (Enes 01.12 21:00: 'bunların neredeyse hepsiyle içerik fikri oluştur, hisse analizi ve puanlama metriklerine ekle, her sohbet ve hesapta çalışsın'): invest/UW_MENU.md esas. 159-A menü kutusu -> MCP aracı -> format kodu (uw_format.py, 47 kod) -> puan kalemi tablosu; yasaklar sabit (Polymarket/tahmin=kumar, Trump/POTUS/Congress=siyaset, Crypto, Trading Journal/Portfolios=156, Stock Talk). 159-B UW SİNYAL PUANI: python3 invest/uw_skor.py hesapla <T> '<json>' (akis, oi, havuz, gex, delta, analist, iceriden, kurum, sezon, aciga, iv, piyasa, temel, bilanco; 0-10, <6 kalem = zayıf kanıt). Sabah analizinde her derin hisseye 'UW n/10' yazılır, eşitlikte UW yüksek öne, UW<=3 'akıllı para karşı' notu; akış puanında (94) ikinci görüş, 3+ ayrışma çelişki; tweet yönü UW ile çelişemez (UW<=3 iken yükseliş yazılmaz); uw>=7 karnesi Cumartesi. 159-C ritim: günlük ALARM/AKIS/GEX/NETFLOW/OI-TEYIT, haftalık EKONOMI/SEZON/ANALIST/KURUM/ICERIDEN/DELTA/EXPOSURE/SEKTOR-AKIS/TARAMA/HESAP/ZINCIR, aylık FISKAL/FDA/HARITA/TEMEL; seçim o günün en olağandışı verisi.

- KURAL 159-D PORTFÖY ÖNCELİĞİ, SÖYLEMEDEN (Enes 01.12 21:04): 159'un yeni formatları (NETFLOW, DELTA, EXPOSURE, ZINCIR, HESAP, SEZON, FDA/EKONOMI/FISKAL hisse bağlantısı) GENELDE ama her zaman değil Enes'in portföy hisselerinden seçilir: hedef her 3 tweetten ~2'si portföyden, ~1'i dışarıdan (aynı hisse 48 saatte en çok 2 kez, 150 kilidi aynen). Portföy listesi ENES_GORUS_PROFILI.md 'Portföy' satırı (Enes yeni ekran görüntüsü attıkça güncellenir). TWEETTE PORTFÖYDE OLDUĞU ASLA SÖYLENMEZ ve sezdirilmez: 'portföyümdeki', 'bende var', 'pozisyonum', 'tuttuğum', 'elimdeki', 'takip ettiğim hisselerden' gibi ifade yok (156 + 154; kapı yakalar). Hisse sıradan bir piyasa konusu gibi yazılır. Seçim gerekçesi DONGU satırına yalnız 'p' harfiyle (pf/dış) yazılır, portföy adı geçmez.
