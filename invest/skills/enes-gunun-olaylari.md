---
name: enes-gunun-olaylari
description: Enes'in X hesabında ABD borsasının açık olduğu her gün 11:00 günün başlıkları tweetinden ~12 dk sonra atılan 'Bugünün önemli olayları (TSİ)' saat sıralı takvim listesi hazırlanırken kullanılır (kural 83).
---
Tam metin propose_skills ile önerilen SKILL.md ile aynıdır; kural metni KURAL_DIZINI.md kural 83 ve gorevler/keylevels.md (9). Özet: borsa açık her gün 11:00 başlıklardan ~12 dk sonra customScheduled; 'Bugünün önemli olayları (TSİ) • GG Ay' + 'SS:DD olay' satırları (iki nokta/emoji yok; TSİ = ET+8 kış, ET+7 yaz) + açılış öncesi/kapanış sonrası bilanço blokları (yalnız kural 46/73 evreni) + tek cümle günün belirleyicisi; saatler 2 kaynak (Enes listesi bir kaynak); kart terminal/takvim, logo kural 77; tür GUNUN-OLAYLARI (kalite.py kalıp muaf, tavan 700).

## Hesap kopyasından birleştirilen satırlar (29.11 senkron; repo esas)
# Günün olayları listesi (KURAL 83, Enes 25.11.2026 11:11)
Repo kopyası: `invest/KURAL_DIZINI.md` kural 83 + `invest/gorevler/keylevels.md` adım (9). Çelişkide repo kopyası geçerli.
## Ne zaman
- ABD borsasının açık olduğu her gün, 11:00 "günün başlıkları" (keylevels) görevinin İKİNCİ tweeti.
- Buffer `customScheduled`, ilk tweetten ~12 dk sonra. Sonraki tur bu saatten en az 10 dk sonra.
- Borsa kapalıysa atılmaz. Yarım günde kapanış saati satırı eklenir (ör. "21:00 Erken kapanış").
- İki tweet birbirini tekrar etmez: başlıklar tweeti = vadeliler + gece haberi + yorum; liste tweeti = saat saat takvim.
## Biçim
```
Bugünün önemli olayları (TSİ) • GG Ay
SS:DD olay
SS:DD olay
...
Açılış öncesi bilanço
SS:DD $TICKER (ne iş yaptığı, 2-4 kelime)
Kapanış sonrası bilanço
SS:DD $TICKER (...)
<tek cümle: günün belirleyicisi ve neden, birinci tekil görüş>
```
- Saatler TSİ: kış (Kasım başı - Mart başı) ET+8, yaz ET+7.
- Satır başında "kelime + iki nokta" YOK ("16:30: PCE" değil "16:30 Ekim çekirdek PCE"). Emoji, hashtag, link yok.
- Sondaki cümle gelecek için kesinlik içermez ("kesinleştirir" değil "güçlendirir").
## İçerik
- ABD verileri: PCE, TÜFE, ÜFE, GDP, istihdam, işsizlik başvuruları, dayanıklı mallar, konut, ISM/PMI, tüketici güveni, perakende satışlar.
- Fed konuşmacıları, FOMC tutanakları, Bej Kitap, önemli tahvil ihaleleri.
- Bilançolar: YALNIZ kural 46/73 evrenindeki şirketler (yapay zekâ, çip, bellek, ağ, bulut/neocloud, veri merkezi enerjisi, YZ yazılımı/siber güvenlik, uzay, Nasdaq büyük teknoloji, portföy ve ilgi listesi). Perakende, enerji/emtia, sanayi, otomotiv, banka, ilaç yazılmaz; evrende şirket yoksa blok yazılmaz.
- Enerji verileri (Baker Hughes sondaj sayımı vb.) yazılmaz.
## Doğrulama
- Her saat 2 kaynak: resmi takvim (BEA, BLS, Census, federalreserve.gov, şirket bülteni / SEC 6-K/8-K) + bir takvim sitesi (FinanceCalendar, Investing, Earnings Whispers). Enes'in gönderdiği liste bir kaynak sayılır.
- Tek kaynaklı saat DONGU kaydına not düşülür.
## Kart ve kayıt
- `kart2.terminal('ABD', 'Bugünün önemli olayları (TSİ)', [(saat, olay) x en çok 7], kaynak, out, etiket='TAKVİM')` ya da `kart2.takvim(...)`; son 3 düzen kuralı geçerli.
- Logo yalnız `logo/DOGRULANDI.txt` içindeyse; doğrulanmamış logo çıkarsa kart Read ile kontrol edilir, yanlışsa logo silinip ticker'sız çizilir (kural 77).
- `yasak.py`, `kalite.py kontrol --tur GUNUN-OLAYLARI` (kalıp muaf, tavan 700), `gorus.py kontrol`.
- Kayıt: `kayit.py --tur GUNUN-OLAYLARI`, `kalite.py kaydet`, `gorus.py kaydet`; Enes'e tweet metni + kısa "Ne anlama geliyor?".

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
- KURAL 165 GÖRÜŞME ALINTI KARTI (Enes 02.12 10:27 örneği): bilanço görüşmesi (earnings call) tweetlerinde görsel ya şirketin orijinal logosu ya da alıntı kartıdır (ya da ikisi). `python3 invest/alinti_kart.py <T> <out> '<ad>' '<unvan>' '<tarih>' '<kırmızı kısım>' ['<siyah devam>']`: solda şirket logosu (kişi fotoğrafı YOK, 151-C f), ad + unvan · şirket, tarih; alıntının en önemli cümlesi kırmızı, devamı siyah. Alıntı BİREBİR olmalı (transkript, şirket açıklaması ya da iki haber kaynağında aynı kelimeler); uydurma/yeniden kurulmuş alıntı yok. Tweet metninde alıntı Türkçe kendi cümlemizle + ne demek + bence. Etiketli giriş ('Ne demek:') yasak, 'Yani ...' ile bağla.
- KURAL 166 GÜNÜN OLAYLARI HER GÜN BAŞINDA (Enes 02.12 10:32): ABD borsasının açık olduğu her hafta içi gün 10:30'da ilk tweet 'Bugünün önemli olayları (TSİ)' listesi (sabit zincir 'olaylar', gorevler/olaylar.md). Kendi önceliğimize göre seçilir (makro veri + YZ/çip/siber/uzay/yazılım bilançoları), saatler TSİ, yalnız $TICKER, sonda 'Bence gecenin ana olayı ...'. Görsel logo_sira. Kural 83'ün 11:12 listesi bunun yerine geçer (aynı gün ikinci liste yok).
