# Kural önerileri (12 §13) · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul') / onaylandı / reddedildi

## 12.12.2026 · ilk tur (kurulum günü, SNDK hakem testi ve kredi hesabından)

### Ö-1 · KALİTE · hisse/sektör · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: SNDK hakem testinde (12.12) üç hakem de opsiyon akışını "yeni pozisyon kanıtlandı ama yönlü/bilgili para kanıtlanmadı" diye değerlendirdi (A %33). Aynı gün bu akış tweette "yükseliş bahsi gibi duruyor" diye yazıldı; 02.12'deki benzer SNDK birikiminden sonra hisse düştü.
- Önerilen kural: opsiyon akışı (balina, OI birikimi) tez kanıtı olarak en çok "zayıf" (08 §9: ±3) sayılır. Ertesi gün OI teyidi + sonraki 10 işlem gününde fiyatın akış yönünde davranmasıyla "orta"ya çıkabilir; tek başına hiçbir zaman "güçlü" olamaz.
- Fayda: akış gürültüsüyle tez olasılığının şişmesini önler. Risk: gerçekten bilgili akışın ağırlığı geç artar.

### Ö-2 · VERİM · makro/hisse · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: tweet tarafının saatlik taraması (`invest/x_api/tarama_son.json`, `gundem.json`) zaten repoya işleniyor; aynı hesapların aynı tweetleri portföy araştırmasında yeniden çekilirse iki kez kredi ödenir (tweet başı 15 kredi, arama başı ~300).
- Önerilen kural: portföy oturumu X'te arama yapmadan önce son 24 saatlik tarama dosyalarını okur; aynı konu/hesap orada varsa yeniden çekilmez, yalnız eksik kalan açı (karşıt görüş, yanıtlar, özel hisse araması) satın alınır. Asgari X arama sayısı (12 §1-5) korunur; tekrar çekilen tweetler sayıya dahil edilmez.
- Fayda: makro bölümünde tahminen %20-30 daha az X kredisi, aynı bilgi. Risk: yok (önbellek yalnız ek, kaynak sayısı değişmez).

### Ö-3 · KALİTE · tüm katmanlar · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: 12.12 X taramasında @the_chart_life "SNDK zirveden %72 aşağıda" dedi; rakam fiyat geçmişiyle teyit edilmeden tartışmaya girdi (hakem bunu dışarıda bırakmak zorunda kaldı).
- Önerilen kural: fiyat ve yüzde iddiaları (zirveden düşüş, X ayda %Y) her zaman UW fiyat geçmişiyle kendimiz hesaplanır; hesaplanmadan kanıt defterine ve muhakeme kartına girmez.
- Fayda: ucuz (UW çağrısı, X kredisi yok), basit bir hatayı tamamen kapatır.

## 12.12.2026 · Claude kullanımı odaklı (Enes 22:39)

### Ö-4 · VERİM (Claude) · tüm katmanlar · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: her günlük oturum 01_asama1_makro.md (409 satır), 02 (307), 04 (168), 08 (121), 12 ve 13'ü baştan okuyacak şekilde kurulu; bunların çoğu her gün değişmiyor ama her gün yeniden bağlama giriyor.
- Önerilen kural: oturum kural dosyalarını (12, 13, 08) her gün tam okur (iş kuralı bunlar), ama büyük arka plan belgeleri (01, 02, 03) yalnız ilgili bölümüyle grep/satır aralığıyla okunur; DURUM.md tek sayfa özet olarak kalır.
- Fayda: oturum başına tahminen on binlerce token daha az; iş adımı değişmez.

### Ö-5 · VERİM (Claude) · tüm katmanlar · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: defterler (makro.md, sektör ve hisse defterleri) her gün büyüyecek ve her oturum "baştan sona okur" kuralıyla her gün daha pahalı hale gelecek.
- Önerilen kural: her defterin başında güncel "özet kartı" (görüş, güven, açık sorular, okunan kaynak listesi) tutulur; oturum önce özeti okur, eski girişleri yalnız gerektiğinde açar; 30 günden eski günlük girişler `arsiv/` dosyasına taşınır (silinmez).
- Fayda: kullanım zamanla artmaz, sabit kalır. "Yeni bilgi / tekrar yok" kuralı okunan kaynak listesiyle korunur.

## 13.12.2026 · günlük araştırma oturum 1

### Ö-6 · KALİTE · hisse · durum: ONAYLANDI 13.12 (Enes 'hepsine evet'; 08 §3-1 ve 04 §4'e işlendi)
- Gözlem: İki yanıldım kriteri mekanik hakem olamıyor. COHR'un "borç artışı" kriterinin eşiği yok ve tez yazıldığı gün (11.12) zaten aşılmıştı: borç Q1 FY27'de 3,22'den 4,00 mr $'a çıktı. RKLB'nin "yeni hisse ihracı" kriteri, 18 ayda 5 ATM programı açılmışken (9 ayda 3,91 mr $) her satışta tetiklenir.
- Önerilen kural: Her yanıldım/haklıydım kriteri yazılırken üç şey birlikte yazılır: sayısal eşik, bugünkü taban değer ve veri kaynağı. Mevcut 04 §4 kriterleri bir sonraki genel kontrolde bu gözle taranır.
  - COHR: toplam borç >4,75 mr $ (taban 4,00), net borç/FAVÖK >2x ya da hisse ihracı/ATM.
  - RKLB: dönem sonu seyreltilmiş hisse sayısı 12 ayda (Iridium hariç) %10'dan fazla artarsa ya da yeni ATM programı açılırsa.
- Fayda: 08 §3-1 ve §10-1'deki "kriter hakemdir" ilkesi işler hale gelir. Risk: eşik seçimi keyfi olabilir; bu yüzden Enes onaylar.

### Ö-7 · VERİM (Claude) · tüm katmanlar · durum: ONAYLANDI 13.12 (Enes 'hepsine evet'; 12 §5'e işlendi)
- Gözlem: Oturum 4 paralel ajanla yapıldı ve ~1,27 milyon token harcadı (makro 271 bin, sektör 287 bin, COHR 382 bin, RKLB 331 bin). İsrafın üç somut kaynağı:
  - Apify X sonuçları arama başına ~30 KB; bunun çoğu HTTP başlığı.
  - sec.gov üç ajanda izin zaman aşımına uğradı; yeniden denemeler boşa gitti.
  - Unusual Whales'te 1 haftalık 10 dakikalık mum sorgusu gereksiz büyük çıktı verdi.
- Önerilen kural:
  - (a) X'te twitterapi.io anahtarı gelene kadar Apify rag-web-browser maxResults=2 ile çağrılır, sorgu hesap adı ya da hisse simgesiyle daraltılır. Anahtar gelince doğrudan twitterapi.io kullanılır (yalnız metin döner).
  - (b) SEC verisi için önce UW gelir/nakit/bilanço tabloları ve şirketin yatırımcı sayfası denenir; sec.gov'a ilk denemede ulaşılamazsa tekrar denenmez.
  - (c) Fiyat için yalnız günlük kapanış (get_ticker_close_prices ya da ohlc limit=1) çekilir.
  - (d) Ajan dönüş mesajları 650 kelimeyle sınırlı kalır, defter ajan tarafından doğrudan yazılır.
- Fayda: aynı kaynak sayısıyla tahminen %20-30 daha az token. Asgari kaynak ve X arama sayıları değişmez.

### 13.12 · Enes'in doğrudan kuralı (öneri değil): iki aşamalı sektör seçimi → 12 §2 Adım 2 ve 08 §8-7'ye işlendi.

## 13.12.2026 · Kobeissi "En iyi %1 yatırımcı gibi düşünmek" yazısından (X makalesi, 13.12; Enes paylaştı)
Kaynak değerlendirmesi: genel ilkeler, çoğu kurallarımızda zaten var (fiyatlanan beklenti 13 §5-5 ve 08 §12-7; "ne değişti" 08 §4 ve 12 §8; olasılıklar 08 §9; fikir değiştirme 08 §3; pozisyon boyutu 08 §6). Yazarın kendi performans iddiası ("2020'den beri S&P'nin ~5 katı") abonelik satışıyla ilgili ve doğrulanamadı.

### Ö-8 · KALİTE · hisse · durum: ONAYLANDI 13.12 (Enes 'kabul'; 12 §2 Adım 4-C, kod/gunluk_bant.py)
- Gözlem: Yazının en güçlü noktası şu: temel aynı kalsa bile fiyat yükselince beklenen getiri düşer. Örnekte 100 $'da +%21 olan beklenti, fiyat 140 $'a çıkınca −%14'e iniyor. Bizde değerleme bandı yalnız 15 günde bir (derin kontrolde) güncelleniyor. COHR bant hesabından (11.12, 239 $) bu yana %7 yükseldi (255,83 $) ve hiç kontrol edilmedi.
- Önerilen kural: Günlük araştırma her gün portföy hisseleri için güncel fiyatla olasılık ağırlıklı 12 aylık beklenen getiriyi yeniden hesaplar. Senaryo hedefleri ve olasılıklar sabit tutulur, yalnız fiyat güncellenir (kod; Claude kullanımı çok az).
  - Beklenti %7,5 çıtasının altına inen ya da pahalı eşiğine %5'ten fazla yaklaşan hisse mesajda tek satırla "pahalandı" diye işaretlenir.
  - Ucuz eşiğe yaklaşan hisse "ucuzladı" diye işaretlenir. Bu, kalan %40 nakdin kullanımı için izleme seviyesi olur.
  - Tez olasılığı fiyatla değişmez (08 §1-3). Değişen yalnız beklenen getiri ve ağırlık önerisi.
- Fayda: "doğru tez ama pahalı fiyat" tuzağına karşı günlük koruma, kalan nakdi doğru yerde kullanma.
- Risk: fiyat gürültüsüyle sık uyarı çıkabilir. Bu yüzden eşik %5 ve bilgi niteliğinde.

### Ö-9 · KALİTE · makro · durum: ONAYLANDI 13.12 (Enes 'kabul'; 12 §2 Adım 1 tahvil panosu)
- Gözlem: Yazı tahvil piyasasını en önemli öncü gösterge sayıyor ve politika tepkisinin (2025 tarife duraklaması, 10y >%4,5) tahvile baktığını gösteriyor. Bizde tahvil verisi makro adımında var ama dağınık: HY 04 §5'te, 2y/5y X'ten geldi, CCC ve MOVE hiç izlenmiyor.
- Önerilen kural: Makro adımının başında tek satırlık bir "tahvil panosu" yazılır: 2y, 10y, 2y/10y, 2y/5y, HY ve CCC primi, MOVE, reel 10y, CRWV tahvili. Her biri için dünkü değer ve 5 günlük değişim, ayrıca önceden yazılmış eşikler.
  - Örnek eşikler: 10y >%5,0 → çarpan baskısı ve politika tepkisi ihtimali; HY >%4 (mevcut); CCC >1.500 bp; MOVE >130.
  - Eşik aşılırsa makro muhakeme kartı zorunlu olur.
  - Pano FRED ve UW getiri eğrisinden kodla çekilir.
- Fayda: kredi tezi (52, eşiğe yakın) ve Fed tezi için en erken uyarı; bugünkü dağınık veri tek yerde.
- Risk: yok denecek kadar az (kısa satır, kod).

(Değerlendirilip önerilmeyen: "teknik analiz yol haritasıdır". Kalan nakdin giriş seviyesi için ucuz eşikleri teknik destekle birleştirmek düşünülebilir, ama teknik seviyelerin kanıt değeri zayıf (08 §1-3). İstenirse ayrıca önerilir.)
