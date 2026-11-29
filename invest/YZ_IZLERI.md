# YAPAY ZEKÂ YAZIM İZLERİ — KURAL 114 (Enes 28.11 19:45)
Enes: "tezi bozar, risk masada, ben acele etmiyorum vb. tüm ifadeleri araştır, çok kapsamlı yapay zekâ yazımlarını araştır, bunları kullanma."
Denetim: yasak.py 'YZ114' listesi (yayin_kontrol.sh içinde, HATA = atma). Bu dosya gerekçe ve yerine ne yazılacağıdır.

## Araştırma kaynakları (28.11)
- Pangram, "Verilerle desteklenen YZ metninin 9 belirtisi": markdown (12x), YZ ifadeleri (12x), uzun tire (10x), madde yığını (9x), üçlüler (4x), "sadece X değil, Y de" (3x), olağandışı unicode, sohbet botu açılışı ("Elbette! İşte..."), ✅✔️❌🚀 emojileri.
- Decrypt / NCC Group / Fast Company / Miessler: "X değil, Y" negatif paralellik (en güçlü yapısal iz), aşırı düzenli ritim, dengeli-temkinli cümleler, üçlü sıfat yığını, "delve / at its core / crucial / it's worth noting" sözlüğü.
- Gazete Oksijen / Pangram TR: "yalnızca... değil, ayrıca..." Türkçede de en belirgin iz.
- Kendi geçmişimiz: Enes'in 'çok AI' dediği her ifade (54-B/C/E/F/G/H, 109, 113 sonrası şablonlar).

## Yapısal izler (kelimeden daha güvenilir)
| İz | Örnek | Yerine |
|---|---|---|
| X değil, Y | "Bu bir satış değil, bir fırsat." | Neyse onu söyle: "Satış 3 günde bitti." |
| Sadece X değil, Y de | "Sadece çip değil, yazılım da" | "Yazılım da yükseldi." |
| Üçlü yığın | "güçlü, dengeli ve sürdürülebilir" | Tek kelime, tercihen rakam |
| Uzun tire | "kâr — beklentinin üstünde" | Virgül ya da nokta |
| Retorik soru-cevap | "Peki bu ne demek? ..." | Doğrudan cevabı yaz |
| Sohbet botu açılışı | "İşte..., Elbette..." | Olguyla başla |
| Hazır açılış | "Garip bir durum var", "İlginç bir çelişki var" | "$NVDA düşüyor ama tahminler yükseliyor." |
| Aynı kapanış şablonu | "X üstü teyit, Y altı tezi bozar" | Kendi hareketin: "165'i geçerse büyütürüm, 124,5 kırılırsa kenara çekilirim." |

## Yasak ifade aileleri
- Tez/teyit şablonu: tezi bozar, tezim bozulur, teyit eder, teyit sayarım, onaylar.
- Duygu/tavır klişesi: ben acele etmiyorum, sabırla bekliyorum, panik yapmıyorum, sakin kalıyorum, daha rahat ederim, içim rahat, yanıldığımı kabul ederim.
- Masa/mecaz: risk masada, masaya geldi, denklem, terazi, ibre, pusula, yol haritası, fırtına, rüzgar, dalga, dümen, perde aralandı, kartlar yeniden dağıtıldı.
- Şablon fon dili: risk/ödül alım tarafında, benim ayrıştığım yer, asimetrik yukarı yönlü.
- YZ sözlüğü: derinlemesine, kritik öneme sahip, kilit rol, hayati önem, vazgeçilmez, çığır açan, dönüştürücü, oyun değiştirici, paradigma, yeni bir dönemin kapısı, kayda değer, dikkat çekici, çarpıcı, göze çarpıyor.
- Sunucu dili: gözler X'te, mercek altında, zaman gösterecek, bekleyip göreceğiz, yatırımcılar için ne anlama geliyor, büyük resim, işin özü, asıl mesele, madalyonun öbür yüzü.
- Özet bağlaçları: sonuç olarak, özetle, kısacası, günün sonunda, nihayetinde.
- Yorum kalıbı: işaret ediyor, sinyal veriyor, bu da gösteriyor ki (rakamla söyle).
- Dengeli temkin: temkinli iyimserim, dengeli bir yaklaşım, bir yandan... diğer yandan.
- 'Şunu belirtmek gerekir', 'altını çizmek isterim', 'unutmamak gerekir', 'göz ardı edilmemeli'.

## İnsan gibi yazmanın kuralları
- Olguyla başla, hazır giriş cümlesi kurma.
- Kapanışta şablon değil kendi hareketin: "eklerim / büyütürüm / beklerim / kenara çekilirim", seviyeyle. Her tweette farklı fiil.
- Cümle uzunluğu karışık olsun: biri 4 kelime, biri 15 kelime. Hepsi aynı ritimde olmasın.
- Rakam konuşsun, sıfat değil.
- Aynı yapıyı aynı gün iki kez kullanma (açılış, kapanış, bağlaç).

## Örnek (114'e uygun)
"$NVDA düşüyor ama analistler kâr tahminlerini yukarı çekiyor. / Ağustos sonunda hisse, gelecek yıl beklenen kârının 24 katı civarından işlem görüyordu (ileri F/K). Şimdi 12,5. Yani aynı kâr için neredeyse yarı fiyat ödüyorsun. Endeksin ortalaması 18,3. / Bence piyasa YZ harcamalarında yavaşlamayı fazla fiyatlıyor, tahmin revizyonları tersini söylüyor. 165'in üstünde haftalık kapanış gelirse pozisyonu büyütürüm, 124,5'teki yılın dibi kırılırsa kenara çekilirim."

## KURAL 114-B — EK YASAKLAR + AYNI GÜN TEKRAR YASAĞI (Enes 28.11 20:22 'hepsini yasakla, yeteneklere ekle')
yasak.py (YZ114 ek liste) ve kalite.py (aynı gün tekrar) HATA verir.
1. Bizim tekrarladıklarımız: 'tek başına sinyal değil', 'Benim gördüğüm risk / baktığım yer', '... ancak X yapar' vecizesi, 'bu kalem taşınabilir', 'fazla karamsar', 'aşırı tepki', 'kendi ölçeğimde' (kaynak satırında kalır).
2. Borsa gazetesi klişeleri: yön arayışı, soluklanma, nefes alma, yatay seyir, satıcılı/alıcılı seyir, risk iştahı, pozitif/negatif ayrışma, tepki alımı, kâr satışı geldi, 'güne yükselişle başladı'.
3. Boş güçlendiriciler: tamamen, kesinlikle, açıkça, son derece, oldukça, bir hayli, net bir şekilde, ciddi düşüş/alım, güçlü sinyal, önemli gelişme, dikkat çeken. Yerine rakam.
4. Bağlaç: dolayısıyla, bu nedenle, bu yüzden, öte yandan, buna karşın, ayrıca, üstelik, bununla birlikte; tweet başına en çok 1.
5. Sahte samimiyet: dürüst olmak gerekirse, açık konuşayım, açıkçası, itiraf etmeliyim, şunu söyleyeyim. 'yani' tweet başına en çok 1.
6. Belirsiz zaman/miktar: son dönemde, kısa vadede, önümüzdeki süreçte, uzun zamandır, bir süredir, yakın zamanda. Yerine tarih/rakam ('3 haftadır', 'Aralık'ta').
7. AYNI GÜN TEKRAR YASAĞI (kalite.py, kaydedilen metinlerle): aynı ilk 3 kelime, aynı kapanış fiili, aynı hüküm kelimesi (aşırı, gerçek, güçlü, zayıf, net, ciddi, karamsar, iyimser, temkinli, ucuz, pahalı, sağlam, abartılı, fazla) aynı gün ikinci tweette kullanılmaz. kalite.py kaydet artık metni de saklar.

## KURAL 114-C — ART ARDA AYNI KALIP YASAĞI (Enes 28.11 20:39 'ikisi de aynı kalıpta, bu tarz şeyleri engelleyecek yetenekler koy')
Örnek hata: 20:47 'Aschenbrenner'ın fonu ... Bellekte ben de aynı yerdeyim. $NVDA'da ayrılıyorum ... görüşümü değiştiririm.' ve 21:08 'Aschenbrenner'ın mektubunda ... fonla aynı yerdeyim, $ASML'de ayrılıyorum ... görüşümü değiştiririm.' -> aynı iskelet.
kalite.py ZORUNLU, son 3 tweete karşı (kaydedilen metinlerle):
- Yapı benzerliği: ticker ve rakamlar soyutlanınca kelime dizisi benzerliği ≥%45 ise HATA.
- İlk kelime aynıysa HATA (ör. iki tweet de 'Aschenbrenner'ın' ile başlıyor).
- Son 3 kelime (kapanış) aynıysa HATA.
- Kalıp ifade son 3 tweette tekrar ederse HATA: 'görüşümü değiştir', 'fikrim değiş', 'aynı yerdeyim', 'ayrılıyorum', 'en zayıf', 'uzak duruyor'.
- 114-B (aynı gün kapanış fiili, açılış, hüküm kelimesi) aynen.
- Buffer'da düzenlenen tweetin metni kalite_defteri.json'da da güncellenir (yoksa sonraki kontrol eski metne bakar).
- Aynı konuda (ör. aynı mektup) art arda iki tweet atılacaksa ikincisi farklı biçimle (113-F: makas, o zaman/şimdi, senaryo, akran, tersine hesap, takvim) ve farklı açılış özne/fiiliyle kurulur.

## KURAL 118 — TETİKLEYİCİ + HÜKÜM KAPANIŞI KONUŞUR GİBİ, TEK AKIŞTA (Enes 28.11 21:12)
Enes 21:08 ASML tweetinin kapanışına baktı: "Sipariş defteri gerilerse fikrim değişir. Şimdilik bu iskontoyu haksız buluyorum." → "şöyle yazabilirdin: sipariş defteri gerilerse fikrim değişebilir ama şu an böyle bir şey gözükmüyor, o yüzden bu fiyatlamayı mantıksız buluyorum. Ben böyle söylerdim."
- Kapanış üç parçayı TEK CÜMLEDE, konuşma bağlaçlarıyla bağlar: (1) tetikleyici + "fikrim değişebilir", (2) "ama şu an böyle bir şey gözükmüyor" (bugünkü durum), (3) "o yüzden bu fiyatlamayı mantıksız buluyorum" (hüküm). Gerekçe zinciri görünür olur.
- YASAK: kesik iki cümle ("... fikrim değişir. Şimdilik ...") ve yazı dili hüküm ("Şimdilik bu iskontoyu haksız buluyorum"). yasak.py 118 bunu yakalar.
- Kelime seçimi Enes'in ağzından: "değişebilir", "gözükmüyor", "mantıksız buluyorum", "o yüzden". "haksız/yersiz bulmak", "şimdilik" yazı dili.
- Her tweette aynı kalıp tekrar edilmez (114-C): parçaların sırası ve kelimeleri değişir, ör. "Talep zayıflarsa görüşüm değişebilir ama sipariş tarafında öyle bir işaret yok, o yüzden bu kadar ucuz kalmasını anlamıyorum."
- Bu kural "olabilir/değişebilir" yasağına (113-B hedge) istisnadır: koşullu tetikleyici cümlesinde "değişebilir" serbest; hüküm kısmı yine kesin.

## KURAL 118-B — "FİKRİM/GÖRÜŞÜM DEĞİŞEBİLİR" AİLESİ YASAK (Enes 28.11 22:23: "sürekli görüşüm değişir ifadesini kullanıyorsun, bunu düzenle")
- 118'deki örnek kalıp ("... gerilerse fikrim değişebilir ama ...") her tweette tekrarlanınca yapay durdu. "fikrim/görüşüm/bakışım değişebilir", "görüşümü değiştiririm" ve türevleri artık YASAK (yasak.py 118-B).
- Tetikleyici yine yazılır ama düz ve her seferinde farklı:
  - "445'in altında günlük kapanış gelmedikçe trendde bir bozulma yok."
  - "Sipariş defteri gerilemedikçe bu iskontoyu mantıksız buluyorum."
  - "Rehber düşmedikçe bu düşüşün temelde bir karşılığı yok."
  - "Çekirdek enflasyon %3,3'ün üstüne çıkarsa iş değişir, şu an orada değiliz."
- 118'in tek akış kuralı (kesik kapanış yok, gerekçe zinciri görünür) aynen geçerli; sadece "fikrim değişir" ifadesi çıkarıldı. Tetikleyici her tweette zorunlu değil; kısa tweetlerde hüküm tek başına yeterli.

## KURAL 122 — ENES'İN ELLE DÜZELTMELERİNDEN KONUŞMA DİLİ (Enes 29.11 10:24: "yapay zeka gibi geldi, bazı kelimeleri çıkarttım, yerine ekledim, konuşma dilini analiz et")
Taslak -> Enes'in attığı:
- "Bu beklentiyi doğuran veriler hafta içinde geldi." -> "Bu beklentiyi doğuran verileri bu hafta içinde görmüştük."
- "Bizim için en büyük değişiklik şu, ..." -> "Bizi ilgilendiren en büyük ..."
- "Piyasa bu satışta bütün yapay zekâ grubunu aynı sepette fiyatladı, ben ayrışmayı daha önemli buluyorum." -> "Bu seferki düşüşte tüm yapay zeka hisselerini temelinden bağımsız şekilde ..."
- "$NVDA son 10 günde 200 günlüğünün %39 altına indi." -> SİLDİ (ikinci kıyas rakamı, odağı dağıtıyor).
- "6 Aralık'tan itibaren ABD borsası günde 23 saat açık olacak." -> SİLDİ (görselin başlığı zaten söylüyor; metin görseli tekrar etmez).
- Paragraflar: neredeyse her cümle ayrı paragraf (kısa nefes).
Çıkarımlar (her tweette uygula):
1. Okurla ortak "biz": "görmüştük", "bizi ilgilendiren", "bu hafta gördük". Veri/piyasa özne olmaz ("veriler geldi", "piyasa söylüyor" YOK); özne insan (biz/ben/yatırımcılar).
2. Sunum kalıbı yok: "X şu," / "mesele şu" / "en büyük değişiklik şu". Doğrudan söyle.
3. Kitabi mecaz yerine düz kelime: "aynı sepette fiyatladı" -> "temelinden bağımsız şekilde sattı". "Bu seferki", "tüm", "şekilde" gibi gündelik kelimeler serbest.
4. Tek fikir, tek kıyas rakamı: ikinci kıyas rakamı odağı dağıtıyorsa at.
5. Görsel varsa metin görselin başlığını tekrar etmez; metin görselin söylemediğini söyler.
6. Kısa paragraf: 1-2 cümle; uzun bloklar yok.
7. "yapay zeka" düz yazılır (şapkasız), Enes böyle yazıyor.
(yasak.py 122: sunum kalıbı, veriyi özne yapma, 'aynı sepet'.)


## KURAL 122-B (Enes 29.11 11:21: "1000 kere mi söyleyeceğim sana böyle ibareler kullanma")
YASAK: "Piyasa bunu X diye fiyatlıyor. Ben aynı fikirde değilim." ve aynı ailenin her biçimi: "ben aynı fikirde değilim", "farklı düşünüyorum", "benim ayrıştığım yer", "piyasa/konsensüs şöyle diyor. ben değil" iki cümlelik karşıtlık kurgusu.
Neden: okura yapay, ezber bir karşıtlık gibi geliyor; 113-D farklı görüş uyarısını kapatmak için kurulan kalıp buydu.
Yerine: görüşü gerekçesiyle TEK düz cümlede söyle. Örnek: "Hiper ölçekleyiciler capex rehberini kesmedikçe bu düşüşün temelde bir karşılığı yok." / "Tahminlerde indirim yok ama hisse %26 düştü, bu bana pozisyon boşaltması gibi geliyor."
113-D/113 bölümlerindeki "Piyasa ... fiyatlıyor, konsensüs ..., benim ayrıştığım yer" örnekleri bu kuralla GEÇERSİZ; içerik (rakam, kıyas, tetik) sürer, kalıp kullanılmaz.
Kontrol: yasak.py 122-B satırları engeller; kalite.py uyarısı bu kalıpla kapatılamaz.
DERS (süreç): kalite uyarısını kapatmak için metne kalıp cümle EKLEME; uyarı olgu ya da gerekçeyle karşılanmıyorsa uyarıyı bırak, tweet yine GEÇTİ ise atılır.
