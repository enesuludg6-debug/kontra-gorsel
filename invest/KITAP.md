> ARŞİV (04.12.2026 22:41, Enes onayı): bu dosya artık kural kaynağı DEĞİL. Geçerli kurallar invest/kitap3/BASLA.md. Kodlar geçiş için okuyabilir.

# ENESINVESTUS KURAL KİTABI (TASLAK v1, 04.12.2026 22:05)

Bu kitap onaylanınca sistemin TEK kural kaynağı olur. KURAL_DIZINI, SADE, TERCIHLER, YONETICI, DEVIR notları ve eski görev dosyaları silinir (Enes 04.12 22:00 "tamamen silinsin"). Çelişkide Enes'in sohbetteki en son sözü kazanır, sonra bu kitap güncellenir.
`[KARAR]` işaretli yerler Enes'in onayını bekliyor.

---

## 1. Hesap ve sınırlar
1. Hesap: X'te EnesInvestUS (@eufinans). Türkçe, ABD borsası. Ana alan: yapay zeka (çip, bellek, ağ, bulut, veri merkezi, enerji, yazılım), siber güvenlik, kuantum, uzay, Nasdaq ve büyük teknoloji, bunları etkileyen makro.
2. Enes'in X hesabına hiçbir şekilde girilmez, X'te tıklanmaz, beğeni/yanıt/takip otomasyonu yapılmaz. X yalnız twitterapi.io ile okunur.
3. Yayın yalnız Buffer: org `6af5719777bce44fa736607b`, X kanalı `6af99a1aece6dfde5fd109c7`. LinkedIn kanalı `6b1165f28541f09ecb2f4045`'e asla yazılmaz. Yanıtlar Buffer'dan atılamaz, yanıt taslağını Enes kendisi atar.
4. Enes'in portföyü, ağırlıkları, alım-satımı tweette hiç geçmez. Portföy tweetlerini Enes kendisi atar.
5. Okura al/sat tavsiyesi yok. Seviyede işlem fiili yok ("eklerim", "çıkarırım", "alıcı olurum").
6. Enes'in sildiği tweet o "sildim" demeden yeniden atılmaz. Atılmış tweet sorulmadan silinmez.
7. Model: bütün işler Opus.

## 2. Doğruluk
8. Her rakam bir kaynaktan doğrulanır. İzlenen listedeki ya da güvenilir haber hesabındaki bir X gönderisinde açıkça yazıyorsa tek kaynak yeter. Söylenti dili ("reportedly", "sources say" kaynaksız) ya da çelişki varsa 2 kaynak, çelişkide rakam yazılmaz.
9. Kaynak ve rakam her tweetten önce `alt_veri/arama_ozet.md`'ye yazılır. Kapı burada olmayan rakamı durdurur.
10. Kişi ve şirket durumu (kim CEO, anlaşma imzalandı mı) bugün kontrol edilir, bellekten yazılmaz.
11. Tutarlılık: yazmadan önce konunun son 7 gününe bakılır (DONGU, arama_ozet, baglam.json). Kalıcı gerçekler `baglam.json`'da (ör. Fed artırım döngüsünde). Fed/faiz yazan tweet için bugün tarihli FED-YON satırı şart. Enes bir şeyi düzeltince baglam.json'a eklenir.
12. Görüş/hüküm içeren her tweetten önce X'te o hisse için ne denildiğine bakılır (en az 2 hesap, iyimser + kötümser), arama_ozet'e X-GORUS bloğu yazılır.
13. Enes'in yapıştırdığı haber ya da tweet başkasınındır: rakamlar kendimiz doğrulanır, kendi cümlemizle yazılır, hesap adı anılmaz.

## 3. Ses (nasıl yazılır)
14. Enes'in sesi: kısa, sade, birinci tekil, okurla "biz". Çoğu tweet 1-3 kısa paragraf, paragraf 1-2 cümle. Günde 2 tweet çok uzun olabilir.
15. Profesyonel ama anlaşılır: ağır terim en çok 1 tane, yanında sade karşılığı.
16. Net görüş ve sebebi: "beğendim çünkü", "bana göre bu satış fazla sert çünkü". Yapay zekaya toptan olumsuz bakış yok; olumsuz habere katılmadığımızı söylemek serbest.
17. Şirket adı her zaman $TICKER. "yapay zeka" şapkasız.
18. Yasak: soruyla bitirmek, emoji, hashtag, "kritik nokta", "vb.", "okuma/okuyorum" çerçevesi, "... saymam" sınıflandırması, "Bu bir X değil, Y" kalıbı, "Piyasa X fiyatlıyor, ben aynı fikirde değilim" sahnesi, iki nokta ile etiket kurmak ("dikkatimi çeken rakam: ..."), tek başına köprü cümle ("Bedeli de var."), süslü/kehanet kapanışı ("risk masada", "kalabalık henüz inanmadı"), "fikrim değişebilir", "ciddiye alıyorum", "katalizör/asimetri" jargonu, heyecan kelimeleri ("uçtu", "çakıldı").
19. Koşul kapanışı tek akıcı cümle: "445'in altında kapanış gelmedikçe trendde bozulma yok."
20. "-mış" aktarımı ara sıra, tweet başına en çok bir kez. "bence" günde en çok 3 tweet, ardışık 3 tweette değil.
21. Aynı görüş kalıbı ve aynı tweet yapısı arka arkaya tekrar etmez.
22. Bilanço tweetinde dönem: "Eylül 2026 çeyreği (mali 2027 2. çeyrek)". Rehber çeyreklik mi yıllık mı yazılır, ters yöndelerse ikisi de.
23. Teknik öğeler (ortalama, destek/direnç, kırılım, kapanış seviyesi) yalnız teknik analiz tweetinde. Diğer tweetlerde temel tetikleyici kullanılır.

## 4. Görsel
24. Her tweet görselli (kartsız kısa tweetler hariç, günde birkaç). Görsel yalnız dört türden biri:
   - LOGO: şirketin gerçek logosu, büyük. Ortaklıkta ana şirketin marka rengi zemin + iki beyaz logo + ince ayırıcı.
   - KİŞİ: olayla ilgili kişinin fotoğrafı (Fed/kişi tweetinde Enes'in verdiği foto üstüne yazı).
   - FİYAT: `tv_grafik.py` ile TradingView görünümlü grafik.
   - HABER: haberin kendi görüntüsü ya da olay fotoğrafı.
25. Kendi yazı/rakam kartımız yok. İstisna: bilanço beklenti tablosu ve Korku-Açgözlülük yarım daire göstergesi.
26. Logo yoksa yazıyla logo çizilmez. Sıra: logo_hq, simple-icons, şirketin resmi X profil fotoğrafı, yoksa Enes'ten iste.
27. Yükleme: `GORSEL_TUR=LOGO|KISI|FIYAT|HABER bash yayinla_gorsel.sh <dosya>`.

## 5. Teknik analiz
28. Teknik analiz fikrini Enes gönderir, sistem kendisi aramaz.
29. Seviyeler gerçek veride kontrol edilir (tutmayan seviye çizilmez). Grafik `tv_grafik.py` ile ve kaynağınkinden farklı çerçevede çizilir (zaman dilimi ya da yakınlık, tercihen göstergeler de değişir). Metin kendi gözlemimiz (hacim, kapanış, geri test).
30. Kayıt `x_api/ta_kaynak.jsonl` (kaynak_cerceve + bizim_cerceve zorunlu), kapı `TA_TARAMA=<id>` ile geçer. Enes gönderdiği için onay beklenmez, Buffer'dan atılır.
31. [KARAR] Enes'in kendi TradingView ekran görüntüsüyle kendisinin attığı TA tweetleri (eski kural): devam mı, yoksa hepsi bu yoldan mı?

## 6. Her gün kesin
32. Her gün, hafta sonu dahil: 10:05 "Herkese günaydın", 10:30 günün önemli olayları (TSİ, saat sıralı), 10:40 Korku-Açgözlülük (yarım daire gösterge), 10:50 VIX (tv_grafik ^VIX). Veri yoksa son değer saatiyle yazılır, atlanmaz.
33. Hafta içi: 12:10 vadeliler (vadeli_panel.py, o anın verisi), ~17:00 GEX ve max pain seviyeleri (UW, sistem kendisi atar), seans içinde 1 sektör akışı (UW tüm sektörler, en dikkat çekeni; 2 hafta sonra ETF ortalama iyi 2 haftalık kazancı geçtiyse "ben demiştim" alıntısı, geçmediyse hiçbir şey).
34. Her gün en az: 1 opsiyon akışı (büyük put/call bahsi, kontrat UW'dan doğrulanır), 1 favori analist fikri (Shay, Serenity, Venu, Akdağ), en çok 1 basit sebep-sonuç zinciri tweeti.
35. Haftada: Cumartesi "Ne demiştik, ne oldu" (1 teknik + 1 temel, yalnız tutan ve bilmesi zor olanlar; ilk satır aynen "Ne demiştik, ne oldu", sonra "Bildiğiniz üzere <tarih>'da ... demiştik").
36. Senaryo/seviye tweetinden sonraki gün yalnız tutan maddeler için takip tweeti; tutmayanlardan hiç bahsedilmez.

## 7. Bilanço
37. Sayfaya uyan her bilançodan önce konsensüs tweeti (gelir, hisse başı kâr; beklenti tablosu kartı).
38. Açıklanınca +1, +6 ve +30 dakikada `bilanco_tara.py`. İlk tweet madde listesi: "$TICKER <dönem>", her satır "kalem: gerçek / Beklenti: X", 2-3 şirkete özel kalem, rehber bloğu. Hemen ardından "neden düştü/yükseldi". 15 dakika sonra kapsamlı analiz: "beğendim/beğenmedim" ve sebebi.
39. Zamana duyarlı tweetler (bilanço, son dakika) arka arkaya, beklemeden atılır.

## 8. Akış ve hacim
40. Günde toplam 30-50 sistem tweeti. Ayrıca Enes'e hafta içi 6 kısa taslak (kendisi atar). Sayı için zayıf tweet atılmaz.
41. Öncelik: son dakika ve en yeni gelişme. Eski konu yalnız taze bir şey yoksa.
42. Zamanlama: saatlik X taraması 10:00-01:00 (her saat :35), blok zinciri 10:00 / 12:10 / 14:30 / 16:45 / 19:30 / 22:00 / 00:30. Tweetler Buffer customScheduled ile 10-20 dk arayla yayılır; acil olan hemen.
43. Tarama seçimi: hız (hesabın medyanının 2 katı), tazelik (≤3 saat), aynı hissede çoklu sinyal, doğrulanabilirlik, konu uygunluğu (kripto/memecoin/siyaset elenir; BTC gibi büyük piyasa olayı istisna), Türk X'inde konuşulmayan konu ek puan, son 24 saatte tekrar yok.
44. İzlenen liste ~50 hesap (x_api/liste50.json): şirket/bot/marka hesabı yok, en az 15'i yüksek değerli finans hesabı, zayıf hesap çıkar yerine yenisi girer, değişiklik haftalık Enes'e.
45. Kredi: twitterapi.io günlük tavan 30.000. Bakiye 90 günün altındaysa haftalık "kaç gün kaldı" notu.

## 9. Kapı ve kayıt
46. Her tweet `bash yayin_kontrol.sh <TUR> <KALIP>` GEÇTİ olmadan atılmaz. Uyarılar DONGU'ya tek cümle gerekçeyle atılabilir.
47. Her işten sonra DONGU.md'ye tek satır, commit + push. Hata HATA_GUNLUGU.md'ye.
48. Enes bir tweeti silerse/düzeltirse: `olcum.py geri ekle`, mümkünse kapı koduna çevrilir. Tek tweete özel düzeltme genel kural olmaz.
49. [KARAR] Kapıdaki eski ölçüler (kural 63 kalıp harfleri A-N, 65 "ikinci katman veri", 86 rakam sınırı, 89 "fon yöneticisi dili") çok sık takılıyor ve bazıları Enes'in kurallarıyla çelişiyor (89 "katalizör yaz" vs yasak). Önerim: 63/65/89 uyarıya insin ya da kalksın; yasak kelimeler, ses, rakam doğruluğu, tutarlılık, görsel türü katı kalsın.

## 10. Enes'e (tweet değil)
50. Hafta içi açılış+30 dk ve kapanış-30 dk: portföy + en iyi 3-4 aday için "ben olsam" notları (temel + teknik, profesyonel analist derinliğinde, seviyelerin nedeni). Swap yalnız aday açıkça daha iyiyse.
51. Rapor: tweet başına mesaj yok. Tarama/blok sonunda 1-2 satır, gece 2 satır özet.
52. [KARAR] Sabah analizi (10:20) ve "ben olsam" notlarında grafik: eskiden yalnız TradingView ekranıydı, artık tv_grafik mi?

## 11. Hesap ve süreklilik
53. Kilit: görev mesajındaki HESAP=X, AKTIF_HESAP.md ile aynı değilse hiçbir şey yapılmaz. Oturum kilidi `oturum.py kontrol`.
54. Yeni sohbet: BASLA.md. Yeni hesap: HAZIRLIK.md (yedek), devralma YONETICI §5 yerine bu kitaptaki 55. madde.
55. Devralma (yeni hesap "devral" deyince): `oturum.py al`, `devir.py hazirla <etiket> --kilit`, zincirleri kur, eski hesabın görevleri kendini kapatır.
56. Bağlayıcılar: Buffer, Unusual Whales, Apify, GitHub zorunlu; Alpha Vantage, Claude in Chrome isteğe bağlı. Ağ izinleri: api.twitterapi.io, pbs.twimg.com, query1.finance.yahoo.com. twitterapi anahtarı `~/.gizli/twitterapi_key`, repoya asla yazılmaz.

---
## Kaldırılacak/çelişen eski kurallar (onayınla silinecek)
- "TA tweeti Enes'e sorulmadan atılmaz" (171): 216 ile çelişiyor, kalkıyor.
- "Buffer günde ≤~15 (12.12'ye kadar)": 30-50 hedefiyle çelişiyor, kalkıyor.
- "Teknik tweette kart6.mum_beyaz / temel tweette kendi kartımız" (193-21): 213-214 ile çelişiyor, kalkıyor.
- "Opsiyon akışı = akış kartı": 213 ile çelişiyor; akış tweetinde fiyat grafiği ya da logo.
- Apify ile günlük 4 fikir turu (193): twitterapi saatlik tarama aynı işi yapıyor. [KARAR] kalksın mı?
- Günde ≥4 TA, TA taraması (201, 205): 216 ile kalktı.
- Sonnet/Opus planı (188): 212 ile kalktı.
- KUTU sistemi (OTOMATIK/KANIT/KUCUK/ENES): Enes'in genel yetkisiyle fiilen hep "at". [KARAR] tamamen kalksın mı?
