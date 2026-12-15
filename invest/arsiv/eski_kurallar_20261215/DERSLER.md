# DERSLER (kesin kural 26) — ölç, ders al, uygula
Her tur konu seçmeden ve yazmadan önce "AKTİF DERSLER"i okur ve uygular. Dersler kuralları değiştirmez; konu, saat, biçim, adet tercihlerini değiştirir.

## DERS SİSTEMİ PROTOKOLÜ (kesin kural 26, Enes 17.11 17:24: "görüntülenmelerden ders çıkaracaksın; nasıl ekleyeceksin, yeni ders eskiyle çakışırsa ne yapacaksın, hepsini düşün")

A) VERİ
- Her tweet `invest/performans_veri.csv`'de bir satır: tarih, saat, kaynak (sistem | enes), tür, görüş (evet/hayır), konu, düzen, Buffer id, görüntülenme, beğeni, yanıt, repost, etkileşim %, ölçüm zamanı. Tweet atan tur satırı metrik boş olarak hemen ekler; sabah 09:00 görevi Buffer `list_posts includeMetrics` ile 12+ saati dolan tweetlerin metriklerini doldurur (ilk 24 saatte erken okunanları ertesi gün günceller).
- Enes'in elle attığı tweetler `kaynak=enes`: sistemin derslerine karışmaz (ayrı bakılır), ama "Enes'in tarzında ne tutuyor" gözlemi için kullanılabilir.
- Tür sonundaki `*` = tahmini tür (güven düşük); yeni satırlarda tür DONGU'daki kesin türdür.

B) ÖLÇÜ (elle "bence iyi gitti" yok; tek yol `python3 ders_analiz.py`)
- GÖRELİ SKOR = görüntülenme / önceki 7 günün medyanı. Hesap büyüdükçe ham sayı artar; göreli skor büyümeyi ve günün piyasa havasını temizler. Gruplar MEDYAN ile karşılaştırılır (tek viral tweet grubu taşımasın). Etkileşim % ikinci ölçü.
- Boyutlar: tür, saat dilimi (3 saatlik), görüş var/yok, kart düzeni, uzunluk, ticker türü (portföy/ilgi/büyük teknoloji), gün.
- Karıştırıcı kontrolü: tür karşılaştırması aynı saat diliminde de yapılır (`--test "tur:13F"` çıktısındaki "aynı dilimde" satırları). Büyük piyasa günü (S&P ±%1,5) ayrıca not edilir.

C) DERS EŞİĞİ VE SEVİYELER
- GÖZLEM: herhangi bir dikkat çeken fark (DERSLER.md "Gözlemler", tarih + rakam).
- 02.12: 7 gün 135 olgun tweet medyan 492. 21-24 bandı medyan 627 (12-15: 440). Veri tweetleri (faktör/kalabalık/kuyruk/vix/genişlik) medyan ~300, ortalamanın altında; uzun/tez/tablo/açıklayıcı 1.100+. Enes elle 584 vs sistem 473. 01.12 en iyi: espri 'Sevgili Market Maker' 2.068, NBIS %67 düşüş görüşü 1.223.
- ADAY DERS: ≥ 8 tweet, ≥ 2 farklı hafta, medyan farkı ≥ %25 (≥1,25x ya da ≤0,80x) ve iki haftada da aynı yön (`ders_analiz.py` "DERS ADAYI"). Pazar raporunda Enes'e bildirilir.
- AKTİF DERS: aday + bir sonraki hafta da aynı yönde (toplam 3 hafta) → turlar uygular. Adet/karışım/sabit seri değiştiren dersler Enes "onay" deyince aktif olur; saat, kart, uzunluk, ifade gibi küçük dersler otomatik aktif olur ve Pazar raporunda bildirilir.
- SAĞLAM DERS: 6+ hafta tutarlı.
- Her ders kaydı: ID (D-001), ifade (yap/yapma, ölçülebilir), kapsam (hangi tür/saat/sezon), kanıt (n, göreli medyan, haftalar, karşılaştırma grubu), seviye, eklenme tarihi, son test tarihi, yerine geçtiği ders.

D) ÇAKIŞMA KURALLARI
1. Hiyerarşi: Enes'in açık talimatı > kesin kurallar (al/sat yok, 2 kaynak, kural 23, 25 vb.) > Enes onaylı dersler > otomatik aktif dersler > adaylar > gözlemler. Ders hiçbir zaman kesin kuralı değiştiremez; çelişen ders yazılmaz.
2. Yeni bulgu aktif bir dersle çelişirse eski ders HEMEN SİLİNMEZ: ikisi "ÇELİŞKİ" diye işaretlenir, 1-2 haftalık A/B DENEY kurulur (aynı türde tweetlerin yarısı eski kurala, yarısı yeni bulguya göre; deney DERSLER.md "Deneyler"de: başlangıç, bitiş, ölçü). Bitince kanıtı güçlü olan kalır.
3. Kapsam farkı çatışma değildir: farklı bağlamda (bilanço sezonu / dışı, 13F haftası, büyük düşüş günü, hafta sonu) iki ders birlikte geçerlidir ve kapsam yazılır ("sezonda X, dışında Y"). Daha dar kapsamlı ders genel dersi o kapsamda geçersiz kılar.
4. Eşit kanıtta daha yeni veri öncelikli (hesap ve kitle değişir); ama yeni veri en az eski dersin örneklemi kadar olmalı.
5. Kazanan yeni bulgu: yeni ID ile eklenir ("D-007, D-003'ün yerine"); eski "Silinen dersler"e tarih ve gerekçeyle taşınır (geçmiş silinmez). Enes onaylı bir dersin yerine geçecekse Enes'e sorulur. [İPTAL 18.11 01:18 — Enes: 18-21 sınırı kaldırıldı]
6. Aynı tur içinde iki ders çakışırsa seviyesi yüksek olan, eşitse kapsamı dar olan uygulanır.

E) YAŞAM DÖNGÜSÜ
- Her aktif ders 4 haftada bir yeniden test edilir (Pazar raporu, `ders_analiz.py --test`). Tutmadıysa ADAY'a iner; arka arkaya 2 test tutmazsa silinir.
- En çok 15 aktif ders; fazlası birleştirilir ya da en zayıfı düşer. Gözlemler 6 hafta içinde adaya dönüşmezse silinir.
- KEŞİF: tweetlerin yaklaşık %10-15'i bilerek yeni tür/saat/biçim dener (derslere kilitlenip yeni şeyi hiç ölçmemek yok); keşif tweeti DONGU'da "(keşif)" diye işaretlenir.
- Yanılgı korumaları: tek viral tweet ders değildir; kendi tweetimi övmek yok, yalnız rakam; Buffer metrikleri gecikmeli, 12 saatten taze tweet ölçüme girmez; tahmini türlü (*) eski veriyle çıkan ders en çok ADAY olur.

F) TAKVİM
- Her gün 09:00: metrikleri doldur + `python3 ders_analiz.py --gun 7` → 1-2 gözlem.
- Pazar 21:30: `python3 ders_analiz.py` (28 gün) → adayları ve aktifleri güncelle, çelişki/deney kararları, Enes'e "bu hafta öğrendiklerim" (3-5 madde, rakamlı, eklenen/silinen/çatışan ders).
- 3 haftada bir (periyot.py karisim_onerisi): karışım önerisi.
- OPERASYON DERSLERİ (hatalardan) ayrı bölümdür: metrikle değil hata günlüğüyle eklenir, süresi dolmaz, ancak süreç değişince güncellenir.

## AKTİF DERSLER
Durum notu (17.11 17:35): aşağıdaki D-001..D-005 Enes ONAYLI DENEME olarak uygulanıyor. ders_analiz.py ile ilk ölçümde (120 tweet, 1,5 hafta) hiçbiri eşiği henüz geçmedi (saat dilimleri: 21-24 1,21x, 12-15 1,20x, 18-21 0,98x; tür farkları < %25). Bu yüzden seviye = ONAYLI DENEME; 01.12 ve 13.12 raporlarında eşiğe göre AKTİF'e çıkar ya da silinir.
D-001 Fikir kazanır: görüş/duruş içeren tweetler (YTD, RKLB grafik görüşü, NBIS, "tepeden almanızı") 1.200-3.300 görüntülenme; düz haber/bilanço medyanı ~340-370. Her tweette net düşünce (kural 25).
D-002 Adet değil kalite: 16.11'de 78 tweet, tweet başı görüntülenme artmadı. Günde toplam 12-15 tweet hedefi.
D-003 Saat: 12-15 (~633) ve 21-24 (~602) en iyi; görüşlü analizleri 12-15 ve 21-24'e koy. [18-21 'en çok 2 tweet' kısmı GEÇERSİZ: Enes 18.11 01:18 kaldırdı, 19.11 20:20 tekrar: 'iki saat arası tweet sınırı olmasın'. Saat dilimine göre tweet sınırı YOK.]
D-004 13F ve eğitici en düşük etkileşim (%1,2-1,4): 13F sezonda günde en çok 2; eğitici haftada 3 (alt sınır) ve 21-24'te dene.
D-005 Günlük karışım: görüşlü hisse/tema analizi 4-5 | bilanço 2-4 (bilanço günü, büyük isimler) | son dakika 1-2 (yorumlu) | vadeli + key levels + kapanış 3 | makro veri günü 1 (yorumlu) | analist notu 0-1 | 13F en çok 2.

## OPERASYON DERSLERİ (17.11 hatalarından; her tur uygular)
O-001 Açıklama saatini tahmin etme: önceki 2 çeyreğin bülten zaman damgasıyla doğrula; yayın turu T-5 dk başlasın (DIS 6:30 vs 6:40 → 14 dk gecikme).
O-002 Hazır kartta etiket ve kaynak satırı her zaman parametre; GAAP/düzeltilmiş ve kaynak adı gerçekte okunandan (HD, DIS).
O-003 Göndermeden önce satır başı "kelime + iki nokta" taraması (key levels "Takvim (TSİ):").
O-004 Makro veri tweeti tek tweet bile olsa yorumlu (kural 25); Fed beklentisini (artırım mı indirim mi) o an 2 kaynakla kontrol et, varsayma.
O-005 Census sayfası Chrome'da metin vermiyor: doğrudan `census.gov/retail/marts/www/marts_current.pdf` aç, ekran görüntüsünden oku; kontrol grubu 4. sayfa tablosunda (hız için hazırlıkta sayfa koordinatını bul).
O-006 Yayından sonra 10 dk içinde ikinci kaynak: arama indeksi ~10-15 dk geride; Chrome ile Reuters/CNBC canlı sayfası daha hızlı.
O-007 skor ve bento 1.8 logoyu taşımıyor (17.11 21:55: isi ve siralama kodda düzeltildi): bilanço rakamı uclu, analiz ilerleme/dortlu; logo rakama yakınsa başlığı tek satıra indir.
O-008 WebFetch "PROVENANCE_REQUIRED" cevapsız kalıyor: tekrar deneme, WebSearch ya da Chrome get_page_text.
O-009 60 dk ara kuralı varken zinciri yayın saatine göre kur (perakende 16:31 → sonraki tur 17:35).
O-010 Buffer'da sistem dışı gönderiler olabilir (Enes elle atıyor): tekrar kontrolünde onları da konu tekrarı sayarak bak.
O-011 (18.11 00:24, Enes) Bilanço rakam tweeti CRWV formatından ASLA eksik çıkmaz (gelir, HBK, şirkete özgü 2-3 metrik, 'X. ÇEYREK TAHMİNİ' bölümü). Bülten açılamazsa ilk bakılacak yer Yahoo Finance canlı blogu (finance.yahoo.com/technology/live/...; aramada başlık 'Nvidia earnings live' gibi) ve CNBC; rakamlar orada dakikalar içinde çıkıyor. Bir satır tek kaynaktaysa o satır 2-3 dk içinde teyit edilip tam format atılır; formatı bozan 'yıllık büyüme' gibi yedek satır konmaz.
O-012 (24.11 20:30) Tekrar kontrolü yalnız DONGU'ya değil performans_veri.csv 'konu' alanına da yapılır (DONGU 7 günde arşive gidiyor): `grep -i '<anahtar>' invest/performans_veri.csv invest/arsiv/*`. 24.11 20:21 RKLB Neutron 55->70 tweeti 19.11 13:38'deki tweetin aynısıydı, kontrol DONGU'da kaldığı için kaçtı.

## Gözlemler (doğrulanmayı bekleyen, tarih + kanıt)
- 27.11 (perf-öğren): 25.11 olgun 32 tweet, toplam 19.604, medyan 445. En iyi: sistem 'Nasdaq 100 ayı çizgisi 24.980' eşik tweeti 2.621; Enes'in kısa dip tweetleri 1.940 ve 1.335 → endeks seviyesi + net iddia akşam 20-23 en çok okunan kalıp. 26.11 (Şükran Günü) erken ölçüm medyan 330 (12 olgun), tatil günü düşük. 7 gün: Enes medyan 537 vs sistem 384; EGITICI 448, HABER 458, BILANCO-ANALIZ 315 ve DETAY en zayıf.
- 25.11 PERF-OGREN (7 gün, 221 olgun, medyan 343): 18-21 dilimi med 443 > 21-24 med 380 > 00-03 med 293 — 'görüşlü analizi 21-01'e koy' DENE'si 00-03 tarafında tutmuyor; 18-24 arası en iyi blok. Enes elle med 514 vs sistem 330. Portföy evet 443 / hayır 336 (sürüyor). Haber 476 / son-dakika 359-459 / eğitici 432 bilanço türlerinin (221-337) üstünde. bilanco_perf 30 gün: DETAY 0,80 en zayıf (n=19), ANALIZ 0,98; öneri: DETAY hakkı BEKLENTI'ye.
- 25.11 (sabah, ders_analiz 7 gün): en iyi 5'in ikisi 23.11 akşamı eğitici/portföy (Bellek DRAM-NAND 11,6x, AVGO TPU 9,2x); en kötü 5'in tamamı yine bilanço DETAY (0,54-0,59) -> 21-24 diliminde eğitici + portföy, detay tweeti açma kararı sürsün.
- 24.11 PERF-OGREN (C2): 7 gün 204 olgun, medyan 332. Enes elle n=38 med 551 vs sistem n=166 med 321 (F-001 taslak kuralı bu farka dayanıyor). Tür: kapanış 594, teknik 568 (Enes), haber 498, eğitici 432, portföy 410 üstte; bilanço-detay 221, detay 243, çağrı 257, bilanço-rakam 260 altta. 23.11 Enes'in kısa duygu tweetleri iyi: 'Vadeliler artıda...' 1.176, 'Keyifler yerine geldi biraz.' 867. Kural 60 (20.11 22:07 sonrası) sistem medyanı 334 vs önce 321: n=10, karar için erken.
- 24.11 (C2 sabah): 7 gün ders_analiz — bilanço DETAY tweetleri yine en kötü 5'in tamamı (göreli 0,54-0,59; PANW, WMT, TGT, P); en iyi 5'in 3'ü portföy (RKLB grafik 7,45, NBIS bilanço 5,75, RKLB Neutron 3,47). 57 içerik ayarı (detayı analize göm, portföy önce) teyit ediliyor. 23.11 akşam tweetleri henüz olgunlaşmadı (ilk olgunlaşma 24.11 08:25).
- 21.11 perfogren (7 gün, 300 olgun, med 342): 20.11 medyan 387 (19.11 284). Tür: portfoy n=9 med 1223; vadeli 494; haber 397; teknik 393; bilanco 336; çağrı 257; detay 243; bilanco-detay 221. Enes elle med 604 vs sistem 330. Düzenlerde fark eşiği geçen yok (hepsi 1 hafta).
- 21.11 sabah (7 gün): en iyi skorlar RKLB grafik/haber (7.45, 4.19) ve NBIS/NVDA bilanço tweetleri; en kötüler bilanço DETAY tweetleri (PANW, WMT, TGT 0.5-0.6). Detay tweetlerini azalt, portföy hissesi grafik/haberine ağırlık ver.
- 19.11: 18.11'de 46 tweet, ort. 113 görüntülenme (16.11 78 tweette de düşük); en iyiler kapanış özeti (818) ve büyük isim analizi (NVDA 563). Gece detay tweetleri henüz ölçülmedi.
- 18.11 (ders_analiz --gun 7): 'görüş: evet' işaretli 9 tweet göreli 0,77 (genel 1,00) ve ER 1,57 vs 1,82; analiz 'DERS ADAYI' dedi ama 9 tweetin çoğu 17.11 gece (az ölçüm) — 3. hafta ve 12+ saat ölçümüyle yeniden bakılacak, görüşlü tweet kuralı (25) değişmez.
- 18.11: en iyi 5'in 4'ü 16.11 13:20-14:57 arası (RKLB, NBIS, NVDA önizleme, vadeli); öğlen dilimi (12-15) güçlü görünüyor, tek günden ders yok. 17.11 16:31/17:36/19:32 tweetlerinde Buffer metrikleri hep 0 geldi (ölçüm gecikmesi olabilir), boş bırakıldı, yarın tekrar ölçülecek.
- 17.11: Buffer metrikleri ~24 saat gecikmeli; aynı günün tweetleri ertesi sabah ölçülür.
- 17.11 (ders_analiz, 120 tweet, 15-17.11, türler tahmini*): saat 21-24 göreli 1,21 (n=27), 12-15 1,20 (n=15, tek hafta), 18-21 0,98 (n=36), 09-12 0,88; tür farkları < %25 (13F 0,83 n=8). Enes'in kendi tweetleri göreli 1,37 (n=15, haftalar çelişkili). En yüksek tekil tweetler hepsi görüş/duruş içeriyor (YTD 9,35x, RKLB grafik görüşü 4,19x, NBIS 4,16x).

- 26.11 (perfogren): 25.11 olgun 17 tweet, toplam 8.084, medyan 432 (7 gün genel 374). En iyi: 12:54 BAGLAM-GORUS YZ çipleri 52 hafta sıralaması 879; Enes elle PCE 738.
- 26.11: 7 gün saat dilimi 18-21 medyan 484 en yüksek, 00-03 275 en düşük (n=27); Enes elle medyan 532 vs sistem 347 sürüyor. Eşik geçen ders yok (ders_analiz 14 gün).
- 26.11: bilanco_perf 30 gün DETAY 0,80 en zayıf, BEKLENTI en güçlü; mevcut BILANCO DAGILIM (DETAY 1, ANALIZ 2) teyit, değişiklik yok.
## Deneyler
- (yok)

## Silinen dersler
- (yok)

- 20.11 (perf_isle --ozet 7 gün, 184 olgun tweet): saat medyanları 21-24 416, 00-03 376, 12-15 364, 18-21 337, 15-18 322, 09-12 303. Enes elle (n=17) 472 vs sistem 327. 13F 247 (D-004 ile uyumlu). En iyiler portföy hissesi grafik/teknik (RKLB 2.243). ders_analiz eşiği henüz geçmedi (tek hafta) → DURUM İÇERİK AYARI "DENE" satırları.

- 20.11 gözlem (248 olgun, 15-19.11): detay/bilanço-detay med 212-226 en zayıf; son-dakika 497, vadeli 497, kapanış 534, haber 382; portföy evet 400 vs hayır 318; Enes elle 486 vs sistem 318. 19.11: 59 tweet, toplam 22.679 gösterim, medyan 261.
- 27.11 19:30 Enes: 18:14 VIX tweetindeki 'Oran normale dönene kadar risk masada kalır.' yapay zekâ gibi -> kural 54-H. Aynı gün 18:52 'bu tabloyu bozar' da aynı tür; yasak.py artık ikisini de durduruyor.
- 28.11 sabah gözlem (ders_analiz 7 gün): en iyi skorlar EĞİTİCİ (bellek DRAM/NAND 11,7) ve PORTFÖY tweetleri (AVGO 9,2); en zayıflar 27.11 AÇIKLAYICI Brent (0,67) ve AAII (0,72). Açıklayıcı tweet konusu portföye/YZ'ye yakın olmalı; makro/petrol açıklayıcıları zayıf.
- 28.11 teknik günlük karnesi: 25.11 iki senaryo (NDX aşağı, AVGO yukarı) ikisi de STOP (isabet 0/2). Kısa vadeli senaryolarda 4h FVG/OB tabanlı girişler bu oynaklıkta stop yedi; analizlerde 'kanıt yok' çıkan SMC araçları dayanak yapılmamalı (kural zaten var, uygulamada vurgula).
- 28.11 perfogren (7 gün, 133 olgun): Enes elle med 498 vs sistem 394 (fark sürüyor, kural 98/102 ses değişikliğinin etkisi 04.12'de ölçülecek). En iyi saat 09-12 (446) ve 15-21 (432), en zayıf 21-24 (387). Tür: haber 442 (n=41), görüş 430, eğitici 432, sondakika 588 (n=2), tarihsel 555 (n=1) -> az veri, DENE: tarihsel/sondakika fırsat çıkınca öncelikli.

- 28.11 TA-STİL: Yahoo haftalık seride son gün ayrı mum olarak geliyor (mum kayması). Haftalık çizimde ISO hafta tekilleştir; trend çizgisini gerçek fitil uçlarından çiz, gövde ihlali 0 olsun.
- 28.11 akran kıyası: 3,1K takipçili @Umitkirmizialan ortanca ~%95 görüntülenme/takipçi, biz %17-25. Fark: kışkırtıcı uyarı/tartışma tweetleri ve İngilizce büyük hesapları Türkçe alıntılama. Sistem tweetlerinde tartışma görüşü payı artmalı (gun_ozet 'tartışma görüşü' 2/gün hedefi doldurulsun).

## 28.11 Kıyas: GayeSamaner (Enes'in ekran kaydı, 21:53)
- 3,6B görüntülenme / 30 beğeni: $CRWV borç farkı (2031 tahvil getirisi %18 vs Meta GPU teminatlı kredi %7-7,5, Bloomberg 4,5 mlr $ kredi satışı) + dengeli hüküm ('CoreWeave para buldu, borç sorunu çözüldü sonucu fazla iyimser olur'). = bizim TEZ formatı.
- 2,3B / 33 beğeni: sabah 'Günaydın herkese' piyasa açılış notu, kişisel ve esprili.
- 1,3B / 21 beğeni: Fed Bej Kitap, birincil kaynak.
- 498 / 5 beğeni: 'terimler sözlüğü, bookmark yapın' notu (en zayıf).
- Beğeni/görüntülenme %0,8-1,6; bizim ~%1,1 (4,5/411). Fark kalitede değil ERİŞİMDE: o topluluk dili, yanıtlar, alıntılar ve ağ (@ulkser = Serkan Ülker, @BSZRESEARCH, @TradersPub) ile büyüyor.
- Ders: (1) TEZ/sayılı dengeli hüküm tweeti tutuyor, sürdür; (2) sabah açılış notu kişisel/samimi bir tweet dene (emoji yine yasak); (3) sözlük/kaydet tweetleri zayıf.
- 29.11 (perf-öğren) Buffer vs elle (28.11 akşamı, aynı ölçüm anı 00:42): UZUN $MRVL Buffer 892 / UZUN Fed elle 509; AKIS $SPY Buffer 316 / TA $MSFT elle 328 (+111 ikinci kopya). Elle atmak tek başına erişimi artırmadı. Son 7 gün: medyan 431, enes 486 vs sistem 415; en iyiler 'sondakika' 776, 'vadeli' 740, 'sonuc' 596, 'tarihsel' 559; 23.11 eğitici 'DRAM ve NAND ayrımı' 4.008 rekor.

- 01.12 (perfogren): 144 olgun tweet medyan 448. Uzun ve analitik formatlar öne çıkıyor: AKIS n2 med 1513, UZUN n2 1347, TABLO 1322, ACIKLAYICI 1321, TEZ 2241. Haftalık veri paketleri (VERI-VIX 339, KUYRUK 300, FAKTOR 292, KALABALIK 291) ve BILANCO-DETAY (~0,55x) en zayıf. Enes kendi tweetleri med 526 vs sistem 436.
- 03.12 (perf, DÜZELTME 12:22 Enes: rakamlar YANLIŞ, Buffer metrikleri 10:15'te olgunlaşmamıştı; SNDK 6,7 bin iken Buffer en iyiyi 1.573 gösterdi) ~~02.12 49 tweet, ~20,6 bin görüntülenme, medyan 348.~~ En iyiler gece bilanço tepkileri: $CRDO düşüş açıklaması 1573, $MRVL 'rakam iyi hisse eksi' 1100. 7 günlük: açıklayıcı 1321, tez 2262, uzun 1197, son dakika 935 medyan; bilanço-düşünce 385 ve bilanço-neden 340 zayıf (görüş tweetleri rakam tekrarı olunca düşüyor).
- 03.12 (perf): 21-24 saat medyan 690 en güçlü dilim; 12-15 en zayıf (428).
- 03.12 (Enes paylaştı): 02.12 21:07 $SNDK CEO alıntı tweeti 6,7 bin görüntülenme, 46 beğeni, 9 kayıt; günün medyanı 348'in ~19 katı. Formül: CEO'nun birebir İngilizce alıntısı beyaz alıntı kartında (kırmızı vurgulu ilk cümle) + 1 cümle Türkçe özet + sektör mekanizması tek cümlede ('kâr artar, herkes fabrika kurar, fiyat çöker') + net kendi yorumu. ÇOĞALT: büyük şirket CEO/CFO alıntısı + mekanizma + yorum, haftada 3-4. Not: kartta logo yerine 'SNDK' yazısı vardı, artık 179 gereği gerçek logo.

- 03.12 KURAL: günlük performans en erken ertesi gün 20:00 sonrası yorumlanır; sabah 10:15 Buffer metrikleri taslak (12-24 saat gecikme). Doğru kaynak Enes'in X analytics ekranı.
- 03.12 X ANALYTICS (Enes ekran görüntüsü, ornek_stil/x_analytics_0312.png, doğru kaynak): 7 günlük görüntülenme 27-30 Kas ~9-10 bin/gün, 1 Ara ~39,5 bin, 2 Ara 34.692, 3 Ara (yarım gün) ~8 bin. 1-2 Aralık gün başına ~3,5-4 kat sıçrama (bilanço gecesi + SNDK alıntı 6,7 bin + MRVL/CRDO). Takip artışı en yüksek 2 Ara (~33 net, 1 Ara'nın da üstünde). Buffer aynı günü ~11,6 bin gösterdi: Buffer metriği X'in yaklaşık üçte biri, sıralama için kullanılabilir, mutlak rakam için kullanılamaz. 2 Ara tweet başına ~700 (34.692 / ~50 tweet), 348 değil.
