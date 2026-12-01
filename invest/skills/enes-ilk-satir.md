---
name: enes-ilk-satir
description: Enes'in X hesabındaki her sistem tweetinin ilk satırı (kanca) Enes'in birinci tekil, iddialı ve somut sesinde yazılırken kullanılır (kural 79 + 86-b/f).
---
# İlk satır: Enes sesi (kural 79, 86-b, 86-f)

Veri: en çok beğenilen 10 tweetin 5'i Enes'in kişisel/iddialı tonunda ("Hani çok iyiydiniz?", "Beni aşağı çekmeye çalışmaya devam edin.", "Bir ara 130$ seviyesindeydi, hikaye bu kadar."). Sistem tweetleri ise rapor gibi başlıyor.

## Kurallar
- En çok 12 kelime, tek cümle, sonunda nokta.
- Birinci tekil ya da doğrudan okura: "yazıyorum", "bence", "bakıyorum", "söylemiştim". "Bence" tüm tweette en çok 1 kez.
- Somut: bir hisse, bir rakam ya da bir tarih içerir. Soyut özet yok.
- Kibir, alay, hakaret, kesinlik ("kesin", "garanti") yok. Okura soru sorarak bitirmez.
- Çift sıralı tweetlerde iddia açılışı (kural 79); tek sıralı tweetlerde de düz olgu ama Enes sesiyle.

## Kalıp aileleri (döndürerek kullan, aynı aile son 4 tweette yok)
1. Takip: "MU'yu üç haftadır yazıyorum, bugün −%11." 
2. Ters görüş: "Bugünkü düşüşü faize bağlayanlara katılmıyorum."
3. Kendi hesabım: "Hesapladım: NVDA zirveden 1,4 trilyon dolar sildi."
4. Tarih çapası: "22 Ocak'ta tepede olan hisse bugün yarı fiyatına indi."
5. Söylemiştim (yalnız kural 66 testi tuttuysa): "Dün akşam 4,90 üstü faizin çipi vuracağını yazmıştım."
6. Kısa hüküm: "RKLB'de aracı kurum notu değil, sipariş defteri önemli."

## YASAK (54-F ile birlikte)
- "Asıl X…", "masadaki soru", "işin içi başka", "tablo netleşti", "X'in hisselere yansıması", "genel bir kaçış", "kimse konuşmuyor ama", "herkes X derken", "dikkat çekici bir gelişme", "gözler X'e çevrildi".

## Kontrol
`python3 invest/yasak.py` + `python3 invest/kalite.py kontrol` (ilk satır 12 kelime denetimi kural 86). İlk satır, kart başlığıyla aynı cümle olmaz.

## 54-G YASAK KALIPLAR (Enes 26.11 11:50: "'bunu talep sorunu saymam' çok ai gibi, bu ifadeleri kullanma")
- Yasak: "X sorunu saymam", "saymam / sayarım", "X olarak görmem / görüyorum / değerlendiririm", "aynı gözle / bu gözle değerlendiririm", "X'e değil Y'ye bağlıyorum", "fiyatlanan şey X değil, Y", "kırılma noktam / benim eşiğim".
- Yerine düz, somut cümle: seviye + ne olursa ne demek. Kötü: "O kapanışın altı gelmedikçe bunu talep sorunu saymam." İyi: "Hynix 1,03 milyon wonun altında kapanırsa satış derinleşir; üstünde kaldıkça bu düşüş bir düzeltme."
- yasak.py (54-G) yakalar; çıkış 1 ise tweet atılmaz.


## KURAL 102 (Enes 27.11 23:34: "artık her tweet benim sesimle yazılacak"): İSTİSNASIZ HER TWEET (tur, sabit veri görevi, bilanço, sonuç takibi, alıntı, eğitici, tarihsel) Enes'in sesiyle yazılır. Yazmadan önce `python3 invest/ses_ornek.py`; yayından önce yayin_kontrol.sh içindeki `ses_kontrol.py` (28 kelimeyi aşan cümle, ortalama 18 kelime üstü, rapor dili = DUR). Ses: kısa, konuşur gibi, birinci tekil, süssüz hüküm, görüşünü birinci tekil söyler ("bence ...", "ben ... tarafındayım"); kişisel işlem/pozisyon cümlesi Enes'e sorulmadan YOK (kural 154). Kural 60/89 (profesyonel, fon yöneticisi) İÇERİK derinliği içindir; KELİME seçiminde Enes sesi önce gelir, çelişirse Enes sesi kazanır.

KURAL 109 (28.11): şirket adı yazılmaz, $TICKER yazılır ($NVDA'nın, $TSLA'da). Ayrıntı enes-tweet-turu KURAL 109.

- KURAL 149 NET YÖN (Enes 01.12 14:38: 'okuyucu hiçbir şey öğrenmemiş... hazıra konuyor, bir yön istiyor, direkt görüş istiyor... onların psikolojisini bilerek hazırla'): Takipçi 'bana tek hisse söyle' diyen, hazıra konmak isteyen kitle. HER analiz/akış/veri tweeti: (1) İLK SATIR yönü söyler: hangi taraftayım (yükseliş/düşüş/bekle) ve konu ne, ör. '$MU'da büyük para 2027'ye yükseliş oynuyor, ben de aynı taraftayım.' (2) Ortada veri 1-2 cümle. (3) tek temel gerekçe, doğrudan cümleyle (giriş kalıbı YOK: 'Gerekçem basit.', 'Sebebi şu.', 'Nedeni basit.' gibi AI kalıpları yasak, Enes 01.12 14:40) (ör. yıllık kârın kaç katı, yani ...). (4) [154 ile değişti] tezi hızlandıran ya da bozan tek seviye + görüş; kişisel işlem cümlesi Enes'e sorulmadan yok. YASAK: 'akış tek yönlü değil', 'sabır ister', 'iki ihtimal de var' gibi yönsüz, okuru boşlukta bırakan kapanış; veri yığıp hüküm vermemek. SINIR (değişmedi): 'alın/satın' emri, fiyat hedefi vaadi yok; yön Enes'in kendi duruşu ve davranışıyla anlatılır. Örnek: MU 01.12 14:39 (6b0eb200) eski yönsüz versiyon 6b0e75ce yerine.

- KURAL 154 KİŞİSEL İŞLEM SORULUR (Enes 01.12 16:24: 'Nasdaq'ta yeni poz bekletiyorum diye paylaşmışsın, bunu bilemezsin, bu tarz şeyleri bana soracaksın'): Enes'in kendi işlemi, pozisyonu ya da portföy davranışı (alıyorum, ekledim, satmıyorum, bekletiyorum, küçültüyorum, nakitte duruyorum, pozisyon açtım...) Enes'e SORMADAN ASLA yazılmaz. Yön (149) GÖRÜŞ olarak yazılır: 'bence', 'yükseliş tarafındayım', 'X olmadan yükseliş zor', 'tezi bozan seviye Y'. Kişisel işlem cümlesi gerekiyorsa taslak önce Enes'e gider, 'bunu yapıyor musun?' diye sorulur; Enes onaylarsa ENES_ONAY=1 ile kapıdan geçer. Kapı (duzeltme_kontrol) bu fiilleri yakalar ve DURDURUR. Kural 149'daki '(4) kendi davranışım' maddesi bununla DEĞİŞTİ: (4) artık 'tezi hızlandıran ya da bozan tek seviye + görüş'.

- KURAL 154-B (Enes 01.12 16:26: 'eskilere dokunma; yeniler için bana sor, onay al; alamazsan bu tarz ibareler yerine farklı ibareler koy; her sohbette her hesapta çalışsın'): (1) Daha önce atılmış tweetlere dokunulmaz, silme/yeniden atma önerilmez. (2) Yeni tweette kişisel işlem cümlesi (alıyorum, satmıyorum, bekletiyorum, küçültüyorum, ekledim...) düşünülürse Enes'e taslakla sorulur, onay gelirse ENES_ONAY=1 ile atılır. (3) Onay alınamıyorsa (Enes cevap vermedi, zamanlı/gözetimsiz görev, haber bekletilemez) o cümle BEKLETİLMEZ; yerine görüş/koşul ibaresi konur ve tweet normal akışla atılır. Karşılıklar: 'satmıyorum' -> 'bu seviyenin üstünde tez bozulmaz'; 'bekletiyorum' -> 'faiz X altına inmeden yükseliş zor görünüyor'; 'ekliyorum' -> 'bence bu fiyat uzun vadede cazip'; 'küçültüyorum' -> 'böyle dönemlerde risk küçültmek mantıklı'. Bu kural AKTIF_HESAP/BASLA ile her yeni sohbet ve hesapta geçerli; kapı (duzeltme_kontrol) kontrolü repo ile taşınır.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 155-B SES TESTİ SONUÇLARI (Enes 01.12 16:40-16:46, SES_ORNEKLERI.md 'SES TESTİ CEVAPLARI' + 'ENES'İN KENDİ YAZDIĞI KALIPLAR'): (a) Düşüş: olgu + muhtemel sebep + 'bence bu satış mantıklı değil, çünkü ...'. (b) Haklı çıkınca: 'Size X demiştim, ne olduğunu kendiniz görünüz efendim.' / 'Ben diplere yakınız demiştim. Buyrunuz.' (c) Tutmayan tahmin hiç anılmaz. (d) Uzun analiz HÜKÜMLE başlar, sonra nedeni. (e) Hitap: görüşte 'ben', topluluk/grup konusunda 'biz'. (f) Rakam konuya göre: haber/ironide az, bilanço/analizde çok. (g) Ton: ben dili, profesyonel ama samimi, elle yazılmış gibi; art arda aynı kalıpla başlayan tweet yok. (h) Tür akışları ZORUNLU: HABER = olgu -> ne anlama gelir/ne için yapıldı; DÜŞÜŞ = olay -> 'Tez bozulmadıkça düşüşler alım fırsatıdır. Biraz sakin olmakta fayda var.'; BİLANÇO = rakamlar (beklentiyle) -> beğendim/beğenmedim + neden; EĞİTİCİ = 'X şu demektir' -> ne zaman kullanılır -> ne anlama gelir -> önemli noktalar -> 'kullanmanızda fayda var'.

- KURAL 155-C (ses testi tur 3, 01.12 16:48): makro haberde 'Beklediğimiz oldu, ...' gibi haber + ben/biz bağıyla başla; kararsızken önce neden karar verilemediği, sonra 'şu olursa / bu olursa' senaryoları; takip kapanışı 'Takip edilmesi gerekiyor.' (GÜNDE EN ÇOK 1, kural 158) ('Takipte kalmakta fayda var' ve 'aldanmamak gerek' KULLANILMAZ); diğer kapanışlar 'Bi sakin ya.' ve haklı çıkınca 'Kendiniz görünüz efendim.'; espri çok nadir (günde en çok 1); şirketler hep $TICKER (Okta, GitLab gibi ad da yazılmaz).

- KURAL 155-D (ses testi tur 4, 01.12 16:50): bilançoda 'X bekleniyordu, Y geldi ... Bilançoyu beğendim ama ..., düşüşün sebebi bu.'; 'ne anlama geliyor' TEK CÜMLE, madde yok; açılış '$TICKER' ya da 'Ben/Bence' (birleşik olabilir); hisse seçimi sorusunda 'Şu şu şu hisseleri beğeniyorum.' (beğeni = görüş, serbest; alım/satım cümlesi 154 gereği sorulur).

- KURAL 155-E WHATSAPP SESİ (Enes 01.12 16:55, EU FİNANS grubundaki YALNIZ Enes'in 331 mesajı; SES_ORNEKLERI.md 'WHATSAPP GRUBU'): (a) SADE DİL: Enes ağır jargonla yazanlarla açıkça dalga geçiyor; jargon yığını yasak (kapı yakalar), terim tek kelimeyle açıklanır. (b) Net koşul + seviye ('414 üstü kalıcılık sağlarsa ...'). (c) İki senaryolu gerekçe ('düşüş devam ederse ..., tam tersi yükseliş olursa ...'). (d) Göreceli güç kavramı sık. (e) Psikoloji/sakinlik ve bileşik getiri vurgusu. (f) İmza ifadeleri: 'Arkadaşlar', 'aklınızda bulunsun', 'Sevenine duyurulur.', 'Takipteyim.', 'Bilginize.', 'Bence', '... diye düşünüyorum', 'inanıyorum'. (g) Eğitici tweette okura gerçek soru sorulabilir ('%20 düşen bir varlığın eski yerine gelmesi için % kaç yükselmesi gerekir?'). (h) Mizah sıcak ve kendine dönük, nadir. (i) Gruptaki özel bilgiler (portföy oranları, fon, işlemler, üye konuşmaları) tweete ASLA taşınmaz; kişisel işlem 154 gereği sorulur. Diğer üyelerin mesajları kullanılmaz.

- KURAL 156 PORTFÖY TWEETTE YOK (Enes 01.12 16:57: 'benim portföyümde olmasın, bunu da kurallara ekle'): sistem tweetlerinde Enes'in portföyü HİÇ geçmez: içindeki hisseler 'portföyümde', ağırlıklar, nakit oranı, getirisi (YTD), fon, hedge, işlemleri, maliyeti. Hisseler normal analiz konusu olarak yazılabilir ama 'portföyümdeki / bizim hissemiz / pozisyonum' diye bağlanmaz. Portföy güncellemesini yalnız Enes kendisi paylaşır. Kapı 'portföyüm, portföyümde, portföyümüz, pozisyonum, nakit oranım, YTD getirim' gibi ifadeleri DURDURUR. Kural 154 ve 155-E(i) ile birlikte uygulanır.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
