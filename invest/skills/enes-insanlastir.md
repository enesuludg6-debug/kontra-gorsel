---
name: enes-insanlastir
description: Enes'in X hesabı için hazırlanan her tweet metni, Enes'e gönderilmeden önce yapay zekâ yazımını tespit edip insanlaştıran sitelerden geçirilip Claude'un kontrolüyle onaylanırken kullanılır (kural 123).
---
# KURAL 123 — İNSANLAŞTIRMA HATTI (Enes 29.11 10:29)
Enes: "metni yapay zeka yazımlarını tespit edip değiştiren sitelere atacaksın, daha insan gibi yazanlara; o istediği gibi değiştirecek, sonrasında senin de onayından geçerse atacaksın. Her siteye ulaşmana izin veriyorum."

## Sıra (her tweet)
1. Taslağı yaz -> `yayin_kontrol.sh` GEÇTİ (kural 113-122).
2. Tarayıcıyla (Claude in Chrome ya da yerleşik tarayıcı; hangisi bağlıysa) insanlaştırıcı siteye git, metni yapıştır, çıktıyı al. Türkçe destekleyen siteler öncelikli; sırayla dene:
   - QuillBot Paraphraser (Türkçe destekli; "Fluency/Standard" modu) — quillbot.com/paraphrasing-tool
   - Humanizer siteleri: undetectable.ai, stealthwriter.ai, humanizeai.pro, writehuman.ai, bypassgpt.ai (çoğu İngilizce ağırlıklı; Türkçe çıktıyı bozuyorsa kullanma)
   - Tespit (isteğe bağlı ölçüm): gptzero.me, zerogpt.com — önce/sonra yapay zekâ puanını not et.
   Giriş/kayıt/ödeme isteyen site atlanır (hesap açma, kart girme YOK). Ücretsiz kotası biten site o gün atlanır.
3. Claude ONAYI (zorunlu, hepsi sağlanmazsa çıktı reddedilir, orijinal taslak kalır):
   - Bütün rakamlar, tarihler, $TICKER'lar, yüzdeler birebir aynı (`python3 invest/insan_kontrol.py taslak.txt cikti.txt`).
   - Anlam ve görüş değişmemiş (AI-pozitif çizgi, hüküm aynı yönde).
   - Türkçe dilbilgisi doğal; çeviri kokusu yok.
   - `yayin_kontrol.sh` yine GEÇTİ.
   - Siteden gelen metin Enes'in diline uymuyorsa (kural 122: "biz", kısa paragraf, "yapay zeka") Claude son düzeltmeyi yapar.
4. Onaylanan metin görseliyle Enes'e gönderilir (Buffer kapalıyken) ya da Buffer'a (Enes "Buffer" deyince).
5. DONGU'ya: "- SS:DD INSANLASTIR <site> önce/sonra tespit %, onay: evet/hayır".

## Tarayıcı yoksa
Mobilden yazılırken Chrome bağlı değilse adım 2 atlanır; tweet yalnız Claude'un kural 122 kontrolüyle gider ve Enes'e "insanlaştırma yapılamadı (tarayıcı kapalı)" notu düşülür. Bilgisayarda Chrome açılınca hat yeniden devreye girer.

## Sınırlar
- Siteye yalnız tweet metni gider; Enes'in kişisel bilgisi, hesap bilgisi, portföy tutarları gitmez.
- Site metne link/emoji/hashtag eklerse temizlenir.
- 7 gün sonra ölç: insanlaştırılmış tweetlerin medyan görüntülenmesi diğerlerinden iyi değilse Enes'e rakamla raporla.

## KURAL 123-B — TARAYICISIZ İÇ İNSANLAŞTIRMA (Enes 29.11 10:32: "pc'de açamam, buna bir çözüm bul")
Bu ortamdan insanlaştırıcı sitelere bağlantı yok (ağ engeli), Enes telefondan yazıyor ve bilgisayar açamıyor. Bu yüzden insanlaştırma içeride yapılır:
- `python3 invest/insan_puan.py < metin`: taslağı Enes'in gerçek tweetlerinin (SES_ORNEKLERI.md) biçem ölçüleriyle kıyaslar (ortalama cümle boyu, boy çeşitliliği, 22+ kelimelik cümle, '-ması/-mesi' yoğunluğu, parantez, noktalı virgül, iki nokta sunumu, okurla bağ). 70 altı = YENİDEN YAZ. yayin_kontrol.sh içinde zorunlu adım.
- Yeniden yazarken kural 122 dersleri: kısa cümle, bir kısa vurucu cümle, fiille kur, 'biz/gördük/bence', parantez en çok 1-2.
- İlk ölçüm (29.11): eski GPU taslağı 66 (Enes düzeltmesine benzer hali 100), Fed uzun tweeti 68. Ölçü Enes'in elle yaptığı düzeltmelerle aynı yönde çalışıyor.
- Tarayıcı bağlıysa (bilgisayarda Chrome açık) dış site adımı (123) bunun üstüne eklenir.

- KURAL 150 YENİDEN ATMA KİLİDİ (Enes 01.12 14:58: 'daha önce onla alakalı bir şey atmıştın, bana sil demedin, sildiğime bakmadın; emin olmadan yapmayacaksın'): Enes bir tweeti düzelttirdiğinde ya da 'yeniden yaz' dediğinde: (1) yeni metni ÖNCE sohbete TASLAK olarak gönder, (2) 'eskisini sil, sildim de, sonra atarım' de, (3) Enes 'sildim' / 'sil sen gönder' / 'at' demeden Buffer'a GÖNDERME. X'i biz göremiyoruz, silinip silinmediğini ancak Enes'in sözüyle biliriz; emin değilsen atma. Kapı: tekrar_kontrol.py son 24 saatte aynı $TICKER + 2 ortak rakam görürse DUR; yalnız Enes 'sildim' dediyse ESKI_SILINDI=1 ile geçilir. AYRICA: Enes bir ifadeyi 'AI ibaresi' diye işaretlediyse o ifade içeren metin artık hiçbir yerde gönderilmez; kapıya eklenmeden ve taslak yeniden kontrol edilmeden yeni tweet yok.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
- KURAL 180 ENES EL DÜZELTMELERİ 03.12 (Enes 11:04 'yazıları değiştirdim, daha insan gibi yapmaya çalıştım, kurallara ekle'; Buffer via=network ile görülen farklar): (a) İki nokta üst üste ile etiket kurma YOK, cümle virgülle akar: 'en çok dikkatimi çeken rakam: ...' -> 'en çok dikkatimi çeken kısım, ...' ('rakam' yerine günlük 'kısım'). (b) Geçiş için konmuş kısa sahne cümleleri SİLİNİR: 'Bedeli de var.', 'İşin öbür tarafı var.', 'Bir de şu var.' gibi tek başına duran bağlayıcılar yazılmaz; bilgi doğrudan söylenir ('Yapay zeka iş yükleri daha düşük marjlı, ...'). (c) Haber/görüşme aktarımında resmi 'netleşti / ortaya çıktı' yerine konuşma dili duyulan geçmiş: 'düşüşün asıl sebebi şuymuş.' ('-mış' ile aktarım, 'şu' ile ileriyi işaret). (d) İsim cümlesi yerine fiil: 'geri dönüş yok' -> 'geri dönmüyor'; '... yok' ile biten soyut isim kalıpları yerine ne olduğunu fiille söyle. (e) Korku-Açgözlülük görseli de Enes tarafından değiştirildi; yeni görselin ne olduğu Enes'ten öğrenilince buraya eklenecek (kart tasarımı 03.12'de bekliyor).
- KURAL 180-C DÜZELTME (Enes 11:07 'hep -mış'lı olmasın, arada bir uygun yerde'): '-mış' aktarımı ZORUNLU DEĞİL, varsayılan da değil. Yalnız uygun yerde arada bir: görüşmeden/haberden duyduğumuz bir şeyi ilk kez aktarırken ('sebebi şuymuş'), günde en çok 2-3 tweette, aynı tweette en çok 1 kez. Kendi gördüğümüz rakam, kesin bilgi ve görüş cümleleri düz geçmiş/şimdiki zamanla yazılır. ses_kontrol 'netleşti' uyarısı yalnız öneri; '-mış' yazmaya zorlamaz. Genel ilke: Enes'in tek bir el düzeltmesi her tweete kalıp olarak uygulanmaz, çeşitlilik korunur.
