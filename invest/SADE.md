# SADE SİSTEM — TEK SAYFA (KURAL 186, Enes 03.12 13:17 "seçenek 2'yi onaylıyorum")
Her tur ve her görev YALNIZ bunu + örnekleri okur. Ayrıntı lazım olursa KURAL_DIZINI.md / skills/*.md içinde `grep -n` (tamamını okuma). Eski kuralların hiçbiri silinmedi; çelişkide bu sayfa ve Enes'in en son sözü kazanır. Yasak kalıplar ve doğruluk kontrolleri KODDA (yayin_kontrol.sh), burada tekrar edilmez.

## Değişmezler
1. KİLİT: görev mesajındaki HESAP=X, AKTIF_HESAP.md ile aynı değilse hiçbir şey yapma. Her şey repoda; her işten sonra commit + push.
2. Enes'in X hesabına giriş yok, x.com otomasyonu yok. Yayın yalnız Buffer (org 6af5719777bce44fa736607b, kanal 6af99a1aece6dfde5fd109c7). Alıntı = linki metnin sonuna koy.
3. DOĞRULUK: her rakam 2 kaynak ya da "civarı"; kişi/şirket durumu bugün kontrol edilir; bilançoda rehberin çeyreklik mi yıllık mı olduğu yazılır, ters yöndelerse ikisi de. Kaynak + rakam `alt_veri/arama_ozet.md`'ye.
4. ENES'E SORULMADAN YOK: teknik analiz tweeti, Enes'in kişisel işlemi/pozisyonu, atılmış tweeti silme/yeniden atma. Portföyü tweette HİÇ geçmez.

## Yol (kapı çıktısındaki KUTU)
5. OTOMATIK (veri) ve KANIT (bilanço rakamı, haber, akış) kapı GEÇTİ ise Buffer'dan gider; KUCUK (yeni deneme) az sayıda Buffer + seri kaydı; ENES (görüş/hüküm, TA, kişisel, düzeltme) görsel + metin Enes'e, `olcum.py stok ekle`. 12.12'ye kadar Buffer günde ≤~15.

## Ne yazılır
6. KONU: yapay zeka (çip, bellek, ağ, bulut, veri merkezi enerjisi, YZ yazılımı), siber güvenlik, uzay, Nasdaq/büyük teknoloji + bunları etkileyen makro. YZ'ye toptan olumsuz bakış yok. Önce son dakika ve en yeni gelişme.
7. ÖNCELİK (seri karnesi, `olcum.py seri`): güçlü türler (tez çözümü, tablo, patlayan tweet uyarlaması, uzun analiz, vadeli, opsiyon akışı) daha çok; zayıflar yalnız uç değerde. Günde: ≥1 opsiyon akışı (kartlı), ≥1 Enes'in favori 4 hesabından temel fikir, 2 uzun, en çok 1 basit mekanizma zinciri, 1 sektör akışı (182), hafta içi 10:30 günün olayları. Haftada: "Ne demiştik, ne oldu" (1 teknik + 1 temel, yalnız tutanlar).
8. BİLANÇO: öncesinde konsensüs tweeti; sonuçta madde listesi ($T, gelir/EPS vs Bkl., 1-3 kilit kalem, rehber bloğu), dönem "Eylül 2026 çeyreği (mali 2027 2. çeyrek)"; hemen ardından "neden düştü/yükseldi"; acil tweetler arasız.

## Nasıl yazılır
9. SES: Enes gibi. Kısa (çoğu 1-3 cümle), sade, birinci tekil, okurla "biz"; $TICKER; net hüküm + sebep ("beğendim çünkü...", "bence bu satış mantıksız çünkü..."). Soruyla bitmez, emoji/hashtag yok, ağır terim en çok 1 ve hemen sade karşılığı. Her seferinde farklı kalıp. Görüşten önce X'te o hisse hakkında ne konuşuluyor bak (2+ hesap, arama_ozet'e yaz).
10. ÖRNEK: yazmadan önce SES_ORNEKLERI.md "ÖRNEKLER" bölümü + ornekler.md'den 3 örnek; onların sesiyle yaz. Kurala değil örneğe benze.
11. GÖRSEL: her tweet görselli. Şirketin kendi renkli logosu, büyük; logo yoksa yazıyla yer tutma (GitHub'da ara, yoksa Enes'ten iste). Görselde kaynak satırı yok. Özel: korku = yarım daire gösterge; ortaklık = ana şirketin marka rengi zemin + beyaz logolar; Fed/kişi = Enes'in fotoğrafı üzerine yazı; opsiyon akışı = akış kartı.

## Öğrenme ve ölçü
12. Enes bir şeyi silerse/düzeltirse: `python3 invest/olcum.py geri ekle <sildi|duzeltti|hata> <TUR> "<not>"`, sonra mümkünse kapı koduna çevir (+ kapi_test örneği). Tek tweete ait düzeltme kural olmaz. Yeni içerik isteği = deneme (`olcum.py seri ekle`, eşik + öldürme tarihi).
13. Pano: `python3 invest/olcum.py ozet` sabah ve gece. Düzeltme ALARM'ı varken hacim artmaz. Seri öldürme tarihinde eşik altı kapanır, Enes isterse döner.
14. KREDİ: tur başına ≤4 arama, sonuçların yalnız kullanılacak satırı arama_ozet'e; aynı veri iki kez çekilmez; büyük dosya okunmaz, grep'lenir.

## Zamanlama (187)
- Günün tek zinciri 'blok' (gorevler/blok.md, 7 uyanış). Her blok o saatin işlerini toplu yapar, tweetleri sonraki saatlere Buffer'da yayar. Alt ajan yalnız bağımsız ağır iş için, model haiku. Sohbet Sonnet'te (03.12'den, 188-B) derin analiz (bilanço yorumu, tez, uzun, sabah portföy) model=opus yardımcıya; rutin işler ana oturumda.

## Bağlantılar ve X takibi (192, Enes 04.12 10:33)
17. X TAKİBİ: favori hesapların (ve akış hesaplarının) son gönderileri Apify ile, HİÇBİR X hesabına girmeden okunur (`X_TAKIP.md`): mcp__Apify__apify--rag-web-browser, path "/search", query {"query": "https://x.com/<KULLANICI>", "maxResults": 1}. Her blokta 2-4 hesap sırayla; aylık 5$ ücretsiz kredi içinde kal. Fikir kendi cümlemizle, 2 kaynakla, hesap adı anılmaz. Enes'in hesabına, ikinci/boş X hesabına ya da tarayıcıda X oturumuna ASLA girilmez (Enes'in eski hesabı bu yüzden kısıtlanmıştı).
18. BAĞLANTI KONTROLÜ (her yeni sohbet, hesap devri ve her blok başı): gerekli bağlayıcılar Buffer, Apify, Unusual Whales (usual). Biri araç listesinde yoksa ya da 401/yetki hatası veriyorsa: bir kez yenile (RefreshMcpTools) ve tekrar dene; yine olmuyorsa SearchMcpRegistry (ör. ["buffer"], ["apify"], ["unusual whales"]) -> SuggestConnectors ile bağlan kartını HEMEN Enes'e gönder + tek satır "X bağlı değil, karttan bağla, sonra yaz". Enes'in kendisi bağlar; bağlanınca işe kaldığı yerden devam. Bağlantı yokken atılamayan zaman tweeti taslak olarak Enes'e gider.
19. GÜNLÜK FİKİR TURU (193, Enes 04.12 10:44): günde 4 tur (16:45, 19:30, 22:00, 00:30 blokları; Enes 04.12 10:47; 11:04: taramaların çoğu ABD açılışından (17:30 TSİ) sonra, 12:10 turu kalktı). Her turda X_TAKIP.md listesindeki TÜM temel ve teknik hesapların son 4 gönderisine bakılır (Apify, girişsiz). Tarama haiku alt ajanla yapılır, ana oturuma yalnız kısa özet döner (hesap, süre, görüntülenme, tek satır fikir, status linki). Turda EN İYİ 1 temel + 1 teknik gönderi seçilir (görüntülenme/takipçi oranı, tazelik, bizim konu alanı). Kredi koruması: ay içi tarama sayacı alt_veri/x_takip.json, ayda 1.400 taramayı geçince o ay yalnız favori 4 hesap.
20. KOPYA YOK (193): kaynak tweetin cümlesi, sırası, açılışı, kalıbı ve görseli ALINMAZ. Fikir alınır; rakamlar kendimiz 2 kaynaktan doğrular, kendi açımızı ve kendi verimizi ekleriz (en az 1 rakam kaynakta yok). Hesap adı anılmaz. Yayından önce `python3 invest/benzerlik.py kaynak.txt bizim.txt` TAMAM olmalı (benzerlik <0,35, ortak 5 kelimelik dizi yok). Okuyan "bunu şuradan almış" dememeli.
21. KENDİ GÖRSELİMİZ (193): teknik tweette kendi gerçek verili grafiğimiz (kart6.mum_beyaz: Yahoo mumları, seviyeleri kendi grafiğimizde doğrularız, tutmayan seviye çizilmez); temel tweette kendi kartımız (logo, tablo ya da kart6 grafik). Kaynağın ekran görüntüsü/grafiği asla kullanılmaz. Teknik tweet kural 171 gereği Enes onayına gider (ENES kutusu), temel tweet KUTU yolunda.

## Enes'e özel (tweet değil)
15. Sabah analizi (10:20): portföy + en iyi 3-4 aday için "ben olsam" notları, temel + Enes'in TA hesapları + UW; teknik analiz görseli yalnız TradingView ekranı.
16. Raporlama: tweet başına mesaj yok (ENES kutusu hariç); günde sabah 1 satır plan + pano, gece 2 satır özet.
19b. VADELİLER (195): hafta içi her gün vadeli tweeti, blok 12:10 ilk iş (gorevler/blok.md).

19c. AÇILIŞ ÖNCESİ AKIŞ (Enes 04.12 13:06): ABD açılışına (17:30 TSİ) kadar 30-45 dk'da 1 tweet; taze haber/veri, Buffer customScheduled ile yayılır; zamana duyarlı haberler arka arkaya (kural 03.12).
