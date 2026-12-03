---
name: enes-egitici
description: Enes'in X hesabında akşam 20-23 arası günde 1 atılan eğitici 'X nedir, neden önemli, bugün nerede' tweeti hazırlanırken kullanılır (kural 86-d).
---
# Akşam eğitici tweet (kural 86-d)

Veri: EGITICI tweetler ort. 5,8 beğeni (sistem ort. 2,3); "DRAM ve NAND ayrımı" 3.986 gösterim. Okur öğrenince kaydeder ve beğenir.

## Ne zaman
- Hafta içi her akşam 20:00-23:00 arasında 1 tane (hafta sonu isteğe bağlı, 10 tavanına dahil).
- Konu O GÜNÜN olayından çıkar: bugün PCE geldiyse "çekirdek PCE nedir", bellek hisseleri düştüyse "HBM nedir", tahvil oynadıysa "2 yıllık faiz neden Fed'i izler".
- Aynı kavram 30 gün içinde tekrar edilmez (`grep -i kavram performans_veri.csv DONGU.md`).

## Yapı (3 paragraf, kalıp E)
1. İlk satır (en çok 12 kelime): kavramın adı + okurun neden umursaması gerektiği, Enes'in birinci tekil sesiyle. Ör. "Yapay zekâ şirketlerinin borç riskine tek bir ölçüyle bakıyorum." ("kısaca", "okuyorum" gibi kalıplar yasak.py'ye takılır; kavram adı tekrarı kural 62 'aile' sınırına girer, eş anlamlı kullan)
2. Tanım: tek cümle, gündelik Türkçe, İngilizce terim parantezde en çok bir kez. Ardından tek somut örnek (bir şirket ya da bir hane).
3. Bugün nerede: tek güncel rakam (2 kaynak) + bu rakamın piyasada neyi değiştirdiği, tek cümle.
- En çok 3 farklı rakam; tanım cümlesinde rakam yok.

## Yasaklar
- 54-F dramatik/soyut kalıplar; "basitçe söylemek gerekirse", "kısaca özetlersek" gibi ders kitabı girişleri.
- Liste emojisi, "1/", "🧵", soru ile bitirme.
- Al/sat, hedef fiyat.

## Kart
- kart3 `haber_dosya` (3 madde: tanım rakamı / bugünkü değer / önceki değer) ya da `cizgi_pro` (kavramın son 2-5 yıllık gerçek serisi, `kart3.dogrula`).
- Kicker "NEDİR?" + kavram adı.

## Kayıt
- Tür EGITICI, kalıp E. `kayit.py --tur EGITICI`; ölçüm performans_veri.csv'de EGITICI ortalaması 5,8'in üstünde kalıyor mu.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 155-B SES TESTİ SONUÇLARI (Enes 01.12 16:40-16:46, SES_ORNEKLERI.md 'SES TESTİ CEVAPLARI' + 'ENES'İN KENDİ YAZDIĞI KALIPLAR'): (a) Düşüş: olgu + muhtemel sebep + 'bence bu satış mantıklı değil, çünkü ...'. (b) Haklı çıkınca: 'Size X demiştim, ne olduğunu kendiniz görünüz efendim.' / 'Ben diplere yakınız demiştim. Buyrunuz.' (c) Tutmayan tahmin hiç anılmaz. (d) Uzun analiz HÜKÜMLE başlar, sonra nedeni. (e) Hitap: görüşte 'ben', topluluk/grup konusunda 'biz'. (f) Rakam konuya göre: haber/ironide az, bilanço/analizde çok. (g) Ton: ben dili, profesyonel ama samimi, elle yazılmış gibi; art arda aynı kalıpla başlayan tweet yok. (h) Tür akışları ZORUNLU: HABER = olgu -> ne anlama gelir/ne için yapıldı; DÜŞÜŞ = olay -> 'Tez bozulmadıkça düşüşler alım fırsatıdır. Biraz sakin olmakta fayda var.'; BİLANÇO = rakamlar (beklentiyle) -> beğendim/beğenmedim + neden; EĞİTİCİ = 'X şu demektir' -> ne zaman kullanılır -> ne anlama gelir -> önemli noktalar -> 'kullanmanızda fayda var'.

- KURAL 155-E WHATSAPP SESİ (Enes 01.12 16:55, EU FİNANS grubundaki YALNIZ Enes'in 331 mesajı; SES_ORNEKLERI.md 'WHATSAPP GRUBU'): (a) SADE DİL: Enes ağır jargonla yazanlarla açıkça dalga geçiyor; jargon yığını yasak (kapı yakalar), terim tek kelimeyle açıklanır. (b) Net koşul + seviye ('414 üstü kalıcılık sağlarsa ...'). (c) İki senaryolu gerekçe ('düşüş devam ederse ..., tam tersi yükseliş olursa ...'). (d) Göreceli güç kavramı sık. (e) Psikoloji/sakinlik ve bileşik getiri vurgusu. (f) İmza ifadeleri: 'Arkadaşlar', 'aklınızda bulunsun', 'Sevenine duyurulur.', 'Takipteyim.', 'Bilginize.', 'Bence', '... diye düşünüyorum', 'inanıyorum'. (g) Eğitici tweette okura gerçek soru sorulabilir ('%20 düşen bir varlığın eski yerine gelmesi için % kaç yükselmesi gerekir?'). (h) Mizah sıcak ve kendine dönük, nadir. (i) Gruptaki özel bilgiler (portföy oranları, fon, işlemler, üye konuşmaları) tweete ASLA taşınmaz; kişisel işlem 154 gereği sorulur. Diğer üyelerin mesajları kullanılmaz.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
- KURAL 183 BASİT MEKANİZMA CÜMLESİ (Enes 03.12 12:22 'böyle bağdaştırmalar, basit mekanizmalar çok işe yarıyor, sıklaştıralım'; örnek $SNDK 02.12 6,7 bin: 'Bellekte fiyatı her döngüde yeni kapasite bozar. Kâr artar, herkes fabrika kurar, fiyat çöker.'): Haber, bilanço, alıntı, akış ve açıklayıcı tweetlerin ÇOĞUNDA (günde en az 5 tweette) olayın arkasındaki ekonomik/sektörel mekanizma 3-4 kelimelik zincir halinde tek cümleyle verilir: sebep -> sonuç -> sonuç ('Faiz düşer, borçlanma ucuzlar, veri merkezi yatırımı hızlanır.', 'Sözleşme uzar, gelir görünürlüğü artar, çarpan genişler.', 'Bellek ucuzlar, PC maliyeti düşer, marj toparlanır.'). Kurallar: (a) virgülle ayrılmış kısa fiil cümleleri, her halka 2-4 kelime, en çok 4 halka; (b) mekanizma ardından olayı ona bağlar ('Yeni oyuncu yoksa döngünün bu yarısı kalkıyor.'); (c) her tweette farklı mekanizma, aynı zincir aynı hafta tekrar edilmez (tekrar_kontrol); (d) mecaz ve süs yok, düz ekonomi; (e) doğru olmalı: mekanizma tartışmalıysa yazma. Kaydı: kalite.py kaydet sonrası DONGU satırına 'MEKANIZMA' etiketi; perfogren mekanizmalı/mekanizmasız görüntülenmeyi kıyaslar.
