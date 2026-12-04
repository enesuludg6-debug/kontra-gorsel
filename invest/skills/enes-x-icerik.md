---
name: enes-x-icerik
description: Enes'in X hesabında başkalarının tweetlerinden yeni içerik üretilirken kullanılır: büyük isimler ne diyor haritası (kural 131) ve başkasının temel grafik fikrini kendi verimizle çizme (kural 132).
---
# X'TEN İÇERİK ÜRETİMİ (Enes 30.11 21:02 onay)

## KURAL 131 — BÜYÜK İSİMLER NE DİYOR HARİTASI
- Ne: bir hissede (o hafta gündemde olan, YZ/çip/portföy) tanınmış fon yöneticisi, analist ve büyük hesapların son 7 günde X'te ne dediği: kim boğa, kim ayı, tek satır gerekçe.
- Sıklık: haftada 2 (Salı ve Perşembe akşamı önerilir), gündem hissesinde ekstra.
- Tarama: WebSearch allowed_domains ["x.com","twitter.com"], 2-3 sorgu ("$TICKER bull case", "$TICKER bear", "<isim> $TICKER"); X_NABIZ takip listesi ve kural 107 hesapları önce. Yalnız kamuya açık ve son 7 günün tweetleri; tarihi görünmeyen alınmaz.
- Kart: kart4 'kiyas' (boğa vs ayı sayısı) ya da 'siralama' (isim, taraf, gerekçe kısa); başlık düz (kural 128).
- Tweet: isimler bu formatta içeriğin kendisi, anılabilir; görüşler KENDİ cümlemizle aktarılır, birebir alıntı yok. Rakamlı iddialar bizim kaynağımızdan doğrulanır, doğrulanamayan rakam yazılmaz. Sonda bizim tek cümlelik hükmümüz (kural 125/127/128 yasakları aynen).
- Konu etiketi [HARITA].

## KURAL 132 — BAŞKASININ GRAFİK FİKRİ, BİZİM TEMEL VERİMİZ
- Ne: İngilizce hesapların paylaştığı temel analiz grafiği (gelir, marj, capex, sipariş, değerleme çarpanı, pay, büyüme) fikrini kendi verimizle, kendi kartımızla Türkçe çizmek. Teknikte kural 108 neyse temelde bu.
- Sıklık: günde 1 (kaynak taramasında iyi aday varsa), üst sınır yok.
- Bulma: fikir taraması (kural 129) ve X nabzı sırasında "chart" içeren yüksek etkileşimli temel tweetler; aday DONGU'ya 'GRAFIK-FIKIR: <hesap> <ne gösteriyor>'.
- Veri: şirket bülteni/10-Q, Yahoo, Bigdata.com; her seri 2 kaynak ya da kendi hesabımız. Onların grafiği kopyalanmaz, ekran görüntüsü kullanılmaz; seri, dönem ve tasarım bizim (kart4 cizgi/sutun/kiyas).
- Tweet: grafiğin gösterdiği tek bulgu + neden önemli; hesap adı anılmaz (fikir alınır).
- Konu etiketi [GRAFIK-FIKIR].

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
- KURAL 215 (04.12, bütün hesaplar): başkasının TA grafiği birebir çizilmez; zaman dilimi (haftalık<->günlük) ya da yakınlık (3 ay<->9 ay) ve tercihen göstergeler değişir, metin kendi gözlemimiz. ta_kaynak.jsonl: kaynak_cerceve + bizim_cerceve zorunlu.
