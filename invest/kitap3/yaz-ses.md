# yaz-ses
Ne zaman: Tweet metni yazarken: Enes'in sesi, yasaklar, tekrar kapısı, örnekler.

## BÖLÜM 3 — SES (Enes 04.12 22:17: "hiç karışmıcam, en iyi şekilde sen düzenle"; AMAÇ: hiç yapay zeka yazmış gibi durmamalı, aynı cümle/kelime tekrar edilmemeli, yasak kelimeler asla kullanılmamalı)
3.1 Enes'in sesi: kısa, sade, birinci tekil, okurla "biz". Ölçü: yazmadan önce SES_ORNEKLERI.md'den 3 gerçek Enes tweeti okunur, kurala değil örneğe benzenir.
3.1-A ÖRNEK HAVUZU (Enes 05.12 18:39): ayda bir (takvim ornek_havuzu) Buffer metriklerinden (list_posts includeMetrics, son 30 gün, yalnız sistem tweetleri) en çok görüntülenen 10 tweet SES_ORNEKLERI.md '## AYLIK EN İYİLER <ay>' bölümüne TÜRÜYLE (haber, bilanço, opsiyon, TA, eğitici, makro, kripto, analiz) ve görüntülenmesiyle eklenir. Her tweet yazılırken AYNI TÜRDEN en iyi 3 örnek okunur (3.1'deki genel 3 Enes örneğine ek); örneğe benzenir, kopyalanmaz.
3.1-B AÇILIŞ (Enes 05.12 18:39): her tweet için önce 3 farklı ilk cümle yazılır, en somutu seçilir: rakamla ya da $TICKER ile başlayan, girizgâhsız ("Bugün ilginç bir gelişme var", "Şuna bakalım" gibi giriş yok), tek başına okunduğunda haberi veren. Üçü de girizgâhlıysa yeniden yazılır. Seçilmeyen ikisi DONGU'ya yazılmaz (gereksiz yük).
3.2 Profesyonel ama anlaşılır: üst düzey trader gibi bilgili; ağır terim en çok 1 ve hemen sade karşılığı.
3.3 Her tweette net görüş + sebep. Bilançoda açık "beğendim/beğenmedim". Yapay zekaya toptan olumsuz bakış yok.
3.4 Biçim: paragraf 1-2 cümle; toplam kelime sınırı YOK (Enes 05.12 13:00, eski 60 kelime kaldırıldı). $TICKER her zaman; "yapay zeka" şapkasız; görsel başlığı metinde tekrarlanmaz; tek karşılaştırma rakamı.
3.5 Bilanço dönemi "Eylül 2026 çeyreği (mali 2027 2. çeyrek)"; rehber çeyreklik/yıllık belirtilir, ters yöndeyse ikisi.
3.6 Teknik öğeler (ortalama, destek/direnç, kırılım, kapanış seviyesi) yalnız TA tweetinde.
3.7 YASAK (kapı kodda, asla geçmez): soruyla bitirme, emoji, hashtag, "kritik nokta", "vb.", "okuma/okuyorum" çerçevesi, "... saymam", "Bu bir X değil, Y", "Piyasa X fiyatlıyor, ben aynı fikirde değilim", iki nokta ile etiket, tek başına köprü cümle, süslü/kehanet kapanışı, "fikrim/görüşüm değişebilir", "ciddiye alıyorum", "katalizör/asimetri", heyecan kelimeleri ("uçtu", "çakıldı"), "ilginç olan şu", "mesaj net" ve kapıdaki yasak listesinin tamamı. Enes yeni bir yasak söylerse önce kapı listesine eklenir.
3.8 TEKRAR KAPISI (kalip_siklik.py, kodda): (a) görüş işareti ("bence", "bana göre", "düşünüyorum", "kanımca") tweet başına en çok 1, aynısı son 3 tweette varsa DUR (günlük tavan yok; asıl biçim işaretsiz doğrudan hüküm); (b) ilk 3 kelime son 20 tweetten biriyle aynıysa DUR; (c) aynı 4 kelimelik dizi son 20 tweetin 2+'sinde geçtiyse DUR; (d) kalıp kapanışlar günde 1.
3.9 Koşul cümlesi tek akıcı cümle: "445'in altında kapanış gelmedikçe trendde bozulma yok."
3.10 "-mış" aktarımı ara sıra, tweet başına en çok 1. İsim yerine fiil ("geri dönmüyor"). Soyut kelime neyi kastediyorsa onu söyler.
3.11 İnsanlık ölçüsü: insan_puan.py (cümle boyu çeşitliliği, kısa vurucu cümle, okurla bağ); 70 altı yeniden yazılır. Dış "insanlaştırma" siteleri kullanılmaz (kaldırıldı).
3.12 Enes bir tweeti elle düzeltirse farkı SES_ORNEKLERI'ne örnek olarak eklenir; tek düzeltme şablon olmaz.
