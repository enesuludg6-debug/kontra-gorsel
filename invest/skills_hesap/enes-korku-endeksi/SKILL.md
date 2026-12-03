
# KURAL 90 — Korku-Açgözlülük endeksi günlük kısa tweet (Enes 26.11.2026 08:40)

Enes: "her gün bununla ilgili haber tweeti paylaş, şu seviyeye düştü ya da şuraya çıktı gibi kısa".
Repo `/home/claude/kontra-gorsel/invest`; ayrıntı `gorevler/korku.md` (çelişirse dosya geçerli). Türkçe.

## Ne zaman
- Salı-Cumartesi 10:40 TSİ, sabit zincir `korku` (`python3 invest/sonraki.py korku` ile bir sonrakini send_later kur). Bir önceki ABD seansının kapanış değeri paylaşılır.
- Yeni veri yoksa (ABD tatili, aynı değer zaten paylaşıldı) TWEET YOK; `korku.py ozet` bunu söyler.
- Sistem tweeti sayılır (kural 86 günlük sınırına dahil).

## Adımlar
1. WebFetch `https://production.dataviz.cnn.io/index/fearandgreed/graphdata`; istem: "fear_and_greed_historical'dan son 10 günü 'YYYY-MM-DD,skor' CSV ver (ms -> UTC tarih, 1 ondalık), eskiden yeniye; ayrıca güncel skor ve zaman damgası; yorum yok" → `python3 invest/korku.py ekle` (stdin).
2. `python3 invest/korku.py ozet` → son değer, bölge (0-24 aşırı korku, 25-44 korku, 45-55 nötr, 56-75 açgözlülük, 76-100 aşırı açgözlülük), önceki gün/hafta/ay, 3 ay dip-zirve. "BÖLGE DEĞİŞTİ" ya da "3 AYIN DİBİ" varsa tweetin ana konusu odur.
3. Tweet KıSA: ilk satır ≤12 kelime (örn. "Korku-Açgözlülük endeksi 17'ye indi, aşırı korku bölgesinde."); ikinci paragraf 1-2 cümle: önceki hafta/gün kıyası + kural 65 ikinci katman (kendi taramam: `teknik_ust.py genislik`, ya da `nabiz.py oku` CBOE put/call / AAII) + kural 89 tek fon yöneticisi cümlesi. En çok 3 farklı rakam, en çok 2 paragraf.
4. Çeşitlilik (89-B): fiil (indi/çıktı/geriledi/toparlandı/yerinde saydı) ve kapanış türü (eşik, kıyas, düz olgu, ikinci derece etki) her gün değişir. Kalıp B (önceki/bugün), C (eşik, -sa/-se) ya da F (olağan).
5. Kart: `python3 invest/korku.py kart g/YYYYMMDD_1040_korku.jpg` (kart3 cizgi_pro, 70 gün, 25/75 sınırları) → `bash invest/yayinla_gorsel.sh` → Buffer shareNow, tür KORKU.
6. Kontroller: `yasak.py`, `kalite.py kontrol --tur KORKU --kalip X`, `gorus.py kontrol`. Kayıt: `kayit.py --tur KORKU`, kalite/gorus kaydet, `korku.py tweetlendi <veri_tarihi> <değer> <buffer_id>`, commit/push.

## Kurallar
- Kaynak: CNN Business Fear & Greed Index (endeksin sahibi, birincil kaynak).
- Al/sat, hedef fiyat, emoji, hashtag, link, soru yok; 54-F dramatik kalıplar yok; Anthropic adı geçmez.
- Endeks tek başına yön sinyali değildir; "dip geldi" denmez, bağlam olarak yazılır.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
- KURAL 181 KORKU-AÇGÖZLÜLÜK GÖRSELİ = YARIM DAİRE GÖSTERGE (Enes 03.12 11:07, kendi attığı tweetin ekran görüntüsü ornek_stil/enes_korku_gosterge_0312.png): çizgi grafikli koyu kart (korku.py kart) yerine açık zeminli yarım daire ibreli gösterge: 5 dilim (aşırı korku / korku / nötr / açgözlülük / aşırı açgözlülük), değerin dilimi turuncu-pembe vurgulu, siyah ibre, ortada büyük sayı, 0-25-50-75-100 ölçek, başka yazı yok. Üretim: python3 invest/kart_gosterge.py <değer> g/YYYYMMDD_1040_korku.jpg (kendi çizimimiz; CNN'in görseli kopyalanmaz). Aynı tweette metin düzeltmesi de vardı: 'bana alan bırakıyor' -> 'bana hareket için alan bırakıyor': soyut 'alan/fırsat/yer' kelimesi neyin alanı olduğu söylenmeden bırakılmaz.
- KURAL 181-B KESİN (Enes 03.12 11:11 'tamam, artık böyle atılacak, bu seride görsel böyle olacak'): Korku-Açgözlülük endeksiyle ilgili TÜM tweetlerde (10:40 günlük seri, bölge değişimi, 3 ayın dibi/zirvesi, haftalık özet ve endeksten bahseden her tweet) görsel YALNIZ kart_gosterge.py yarım daire göstergesi; onaylı örnek g/korku_gosterge_ornek.jpg. Eski koyu çizgi kart (korku.py kart) bu seride YASAK. Başka türle karışık tweette (ör. haftalık özet) endeks ana konu değilse gösterge zorunlu değil.
