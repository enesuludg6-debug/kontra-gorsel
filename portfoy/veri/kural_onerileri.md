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

## 13.12.2026 · X'te hisse seçimi ve temel analiz üzerine en detaylı paylaşımlar (Enes isteği)
Tarama: twitterapi.io ile 19 arama (son 200 gün, ≥150-300 beğeni, uzun metin öncelikli), 13 uzun paylaşım tam okundu.
- Okunan uzun paylaşımlar:
  - @Alpha_Fox11: MU ters DCF
  - @Kaizen_Investor: yüksek büyüme hisselerinde önce aşağı yön
  - @stocktalkweekly: değerleme neden önemli
  - @gregoryblotnick: Mauboussin, "Thoughts on Valuation"
  - @soicfinance: F/S yerine EV/FCF
  - @Ramkuma66261700: KRN, büyüme arkasındaki kırmızı bayraklar
  - @DowdEdward: NVDA 10-Q gecikmesi ve DSO
  - @CreditCapi: SBUX açığa satış tezi (alternatif veri, R/R)
  - @ideaswithakshay: iş modeli soru listesi
  - @BoringBiz_: üç avantaj türü
  - @FundamentEdge: analist eğitimi
  - @_clarktang: Anthropic S-1, gelir ve sabit hesaplama taahhüdü
  - @Agrippa_Inv: IREN finansman çarkı
- Sonuçların çoğu kısa vadeli işlem ve tarama gürültüsüydü. Kurallarımızda zaten olanlar: ters değerleme, kazanç kalitesi, söz karnesi, ROIC, rekabet avantajı kanıtı, 10-K farkı.
- Eksik bulunan dört konu aşağıda.

### Ö-10 · KALİTE · hisse (oturum 4) · durum: ONAYLANDI 13.12 (Enes 'kabul'; 12 §7-9)
**Ters değerleme ızgarası, tarihsel yüzdelik ve büyüme tutarlılığı**
- Gözlem: @Alpha_Fox11'in MU analizi.
  - Fiyatın ima ettiği uzun vadeli brüt marjı, iskonto oranı, capex, maliyet ve boom süresinin 20 farklı kombinasyonunda hesaplamış: sonuç %46-62 aralığında.
  - Bunu şirketin 16 yıllık geçmişiyle kıyaslamış: bu marj 16 yılda yalnız 1 kez görülmüş.
  - Bizim 12 §7-1 kuralı ima edilen büyümeyi "rehber ve taban oranla kıyasla" diyor, ama tek bir varsayım setiyle çalışıyor. Tarihsel yüzdelik ve büyümenin kendi içinde tutarlılığı sorulmuyor.
- Önerilen kural (ters değerleme her yapıldığında üç ek):
  - (a) Ana varsayımlar en az 3x3 ızgarada değiştirilir: iskonto oranı, uç büyüme ya da marj, capex yoğunluğu. Sonuç tek sayı değil, ima edilen aralık olarak yazılır.
  - (b) İma edilen marj ya da büyüme şirketin kendi 10-15 yıllık geçmişinde ve sektörde hangi yüzdelikte, yazılır. Örnek: "son 16 yılın en üst %6'sı".
  - (c) Döngüsel işlerde (bellek, güç ekipmanı, optik) değerleme zirve kârla değil, normalleştirilmiş (döngü ortası) marjla da yapılır.
  - (d) Büyüme tutarlılık testi: büyüme = yeniden yatırım oranı × artımlı ROIC. Fiyatın ima ettiği büyüme, şirketin bu formülle ulaşabileceği büyümeden yüksekse fark açıkça yazılır.
  - Kod `kod/ters_dcf.py` dosyasında olur, tek fonksiyon ve tüm hisseler için ortak.
- Fayda: "doğru şirket, yanlış fiyat" ve döngü zirvesinde pahalıya alma hatasını yakalar. Doğrudan ilgili hisseler: VRT, COHR, CIEN, ALAB (marjlar tarihsel zirvede mi?).
- Risk: ızgara sahte kesinlik verebilir. Bu yüzden sonuç aralık olarak yazılır, tek sayı yazılmaz.

### Ö-11 · KALİTE · hisse (oturum 1 ve 4) · durum: ONAYLANDI 13.12 (Enes 'kabul'; 12 §7-10)
**Önce aşağı yön: nakit pisti, finansman takvimi ve sözleşmeli taban**
- Gözlem: @Kaizen_Investor yüksek büyüme hisselerinde yukarı yönün her zaman parlak çıktığını, asıl bakılması gerekenin aşağı yön olduğunu yazıyor. Aşağı yönü nakit, borç, kısa vadeli yükümlülük ve yakım hızından kuruyor.
- @Alpha_Fox11 MU'da manşetteki "uzun vadeli anlaşmalar"ın bağlayıcı asgari kısmını (RPO) ayırmış: bu kısım gelirin yalnız ~%12'si.
- Bizde serbest nakit akışı negatif iki hisse var: COHR −1,83 mr $, RKLB −326 mn $. Ama "nakit kaç ay yeter, ne zaman yeniden finansman gerekir, o gün seyrelme ya da borçla hisse başı değer ne olur" hesabı kuralda yok.
- Önerilen kural: Serbest nakit akışı negatif her hissede oturum 1'de bir "aşağı yön kartı" yazılır.
  - (a) Pist: nakit ve kullanılabilir kredi hattının aylık yakıma bölümü, ay olarak.
  - (b) Yeniden finansman tarihi ve muhtemel yolu: ATM, dönüştürülebilir tahvil ya da borç.
  - (c) Seyrelme dahil hisse başı değer, ayı senaryosunda.
  - (d) Sözleşmeli taban: bağlayıcı asgari gelir (RPO, al-ya-da-öde, ön ödeme) ve bunun gelire oranı. Manşetteki birikmiş sipariş ile bağlayıcı kısım ayrı yazılır.
  - Pist 18 ayın altındaysa tez kartında "finansman riski" satırı zorunlu olur.
- Fayda: COHR ve RKLB'nin en zayıf noktası doğrudan ölçülür. Tez kartı yalnız yukarı yöne bakmaz.
- Risk: yok (ek hesap kısa).

### Ö-12 · KALİTE · hisse (oturum 1-2) · durum: ONAYLANDI 13.12 (Enes 'kabul'; 12 §7-11 ve §11)
**Büyümenin kalitesi ve raporlama kırmızı bayrakları**
- Gözlem: @Ramkuma66261700'in KRN örneği.
  - Konsolide gelir +%119 büyürken ana işin marjı 374 bp daraldı ve hammadde maliyeti gelire oranla 670 bp arttı. Büyüme satın alınan iştirakten geliyordu.
  - Hisse %42 düştü.
- @DowdEdward'ın NVDA örneği: 10-Q bilançoyla aynı anda dosyalanmadı, DSO 45'ten 60'a, oradan 64'e çıktı, görüşmede sorular geçiştirildi. Hisse güçlü bilançoya rağmen düştü.
- Bizde segment ve DSO bakılıyor, ama organik ile satın alma kaynaklı büyüme ayrımı ve dosyalama zamanlaması kuralda yazılı değil. RKLB'de Geost, Mynaric ve Motiv alındı, Iridium geliyor.
- Önerilen kural (her hisse oturum 1-2):
  - (a) Büyüme organik ve satın alma kaynaklı diye ayrılır. Satın almalar çıkarıldığında büyüme ve marj ayrıca yazılır.
  - (b) Konsolide marj ile ana işin ya da segmentin marjı ters yöne gidiyorsa kırmızı bayrak.
  - (c) Ana girdi maliyetinin gelire oranı izlenir. Ör. COHR için InP ve hammadde.
  - (d) Bu durumlar §11 tetikleyici listesine eklenir: 10-Q/10-K'nın her zamankinden geç dosyalanması ya da NT 10-Q (geç dosyalama bildirimi); görüşmede cevaplanmayan ya da geçiştirilen soruların sayısı (oturum 2'de sayılır); denetçi ya da finans direktörü değişikliği.
- Fayda: manşetteki güçlü büyümenin arkasındaki bozulmayı erken yakalar.
- Risk: yok.

### Ö-13 · KALİTE · hisse (oturum 5, tez kartı) · durum: ONAYLANDI 13.12 (Enes 'kabul'; 12 §7-12)
**Ayrışan görüş ve risk/getiri oranı**
- Gözlem: @CreditCapi'nin SBUX tezi bir kalıp olarak işe yarar.
  - Uzlaşı ne düşünüyor: "dönüşüm başarılı".
  - Biz neden farklıyız: üç ölçülebilir veri (kapanan mağazalardan aktarılan müşteri büyümeyi 483 bp şişiriyor, rakip açılışları, personel sayısı).
  - Hedef, 12 aylık getiri ve risk/getiri oranı (2,8x).
- Bizim tez kartında olasılık var, ama "uzlaşıdan nerede ve hangi veriyle ayrışıyoruz" ve risk/getiri oranı zorunlu değil. 13 §5-5'e göre uzlaşıya katılmak da ayrışmak da hedef değildir. Bu kural yalnız ayrışma varsa onun kanıtını ister.
- Önerilen kural: Tez kartına iki satır eklenir.
  - (1) Ayrışan görüş: "Uzlaşı X'i fiyatlıyor; biz Y diyoruz, çünkü [ölçülebilir veri]; uzlaşıyla aynıysak 'ayrışma yok'." Ayrışma yoksa da yazılır.
  - (2) Risk/getiri: boğa ve baz senaryodaki olasılık ağırlıklı kazanç ile ayı senaryosundaki kaybın oranı. Oran 1,5x'in altındaysa yeni alım ya da ağırlık artırma önerisi yapılmaz (mevcut pozisyon kuralları aynen).
- Fayda: Enes'in "betasına göre göreceli güç" ilkesiyle aynı yönde, asimetriye dayalı seçim.
- Risk: senaryo hedefleri öznel. Bu yüzden 08 §2-1 (dört senaryo) ve Ö-10 ızgarasıyla birlikte kullanılır.

## 13.12.2026 · X'te yapay zekâyla hisse analizi paylaşımları (Enes isteği: "yalnız çok iyi fikirler")
Tarama: twitterapi.io ile 8 arama (son 200 gün), 9 uzun paylaşım tam okundu.
- Okunan uzun paylaşımlar:
  - @businessbarista: Coatue'nun yapay zekâ başkanının konuşma notları
  - @stevenfiorillo: Zitron'un yapay zekâ ayı tezindeki 37 iddianın dosyalarla tek tek denetimi
  - @ideaswithakshay: Georgetown öğrencilerinin Carvana tezi (32.264 ilan kazındı)
  - @citrini: beklentiler olgunlaşınca neyin fiyatı oynattığı
  - @EquityInsightss: yönetim güvenilirliği tablosu
  - @BoringBiz_: 20 sayfalık şirket özeti
  - @gusik4ever: TradingAgents, çok ajanlı tartışma
  - @SmallwoodAl_: şirketler arası benzerlik bulma
  - @crypto_condom: haftalık ajan taramaları
- Zaten kurallarımızda olanlar (önerilmedi): yönetim söz karnesi (12 §7-2), boğa-ayı tartışması ve hakem (13 §8-C), analog arşivi (13 §8-B-4), şirket özeti (oturum 1).
- Dört güçlü fikir aşağıda. Her biri makro, sektör ve hisseye uyarlandı.

### Ö-14 · KALİTE + VERİM · tüm katmanlar · durum: ONAYLANDI 13.12 (Enes 'hepsini onaylıyorum'; 12 §14)
**Her adıma doğru yürütücü: önce kod, yorum için model**
- Gözlem: Coatue'nun yaklaşımı:
  - Kararı "dış bağlam + iç bağlam → seçim, boyut, zamanlama" fonksiyonu olarak kuruyor.
  - Her alt adım en uygun yürütücüye veriliyor: kesin kural ve hesap için kod, karmaşık ilişki için istatistik ya da ML, metin yorumu için dil modeli, yönetimle görüşme için insan.
  - İç bağlam (pozisyonlar, risk sınırları, geçmiş vakalar, yönetimle geçmiş) sistematik besleniyor.
- Bizde durum:
  - Fiyat, bant, revizyon, kalite oranları, makro uyum ve sektör /30 puanları çoğu zaman oturum içinde modelin elle hesabıyla yapılıyor. Bugün iki tutarsızlık bulduk: RKLB betası 2,70 ile 3,06; COHR borcu 4,35 ile 4,00.
  - İç bağlam her gün dağınık dosyalardan okunuyor.
- Önerilen kural:
  - (a) Sayıya dayalı her ölçü (beklenen getiri ve bant, tahvil panosu, revizyonlar, temel kalite oranları, beta ve yakalama, makro uyum ve kalite puanları) `kod/` altında bir betikle hesaplanır, `veri/`ye yazılır ve oturum yalnız çıktıyı okur. Model sayıyı elle yeniden hesaplamaz, yalnız yorumlar.
  - (b) Makro uyum ve sektör kalite puanının girdileri tablo olarak tutulur (ölçüt × sektör, kaynaklı). Puan değişirse hangi girdinin değiştiği otomatik görünür.
  - (c) Oturum başında tek bir "iç bağlam" özeti okunur: pozisyonlar ve sapmalar, açık karar kartları, son 30 günün muhakeme hataları, kaynak isabet ağırlıkları. `kod/ic_baglam.py` bunu DURUM ve CSV'lerden derler.
- Fayda:
  - Kalite: hesap hatası ve tutarsızlık biter; aynı ölçü her gün aynı yöntemle çıkar.
  - Verim: modelin elle hesap ve tekrar okuma kullanımı düşer. 12 §13-6'daki Claude önceliğiyle uyumlu.
- Risk: betiklerin bakımı gerekir. Hata olursa sistematik olur, bu yüzden her betik ilk çalıştırmada elle bir kez doğrulanır.

### Ö-15 · KALİTE · tüm katmanlar · durum: ONAYLANDI 13.12 (Enes 'hepsini onaylıyorum'; 12 §14)
**En güçlü karşı tezin iddia iddia denetimi (simetrik)**
- Gözlem: @stevenfiorillo, Zitron'un yapay zekâ ayı tezindeki 37 iddiayı dosyalarla tek tek karşılaştırmış.
  - Sonuç: 19 yanlış ya da yanlışlanamaz, 12 yarı doğru, 6 sağlam.
  - Sağlam altı iddiayı ("OpenAI 2025'te 13,07 mr $ gelirle 20,9 mr $ zarar etti", "Oracle ve CoreWeave borçlu", "özel kredi ölçülemeyen bulaşma kanalı") açıkça kabul ediyor.
  - Yazar kendisi uzun pozisyonda; bu teşvik denetimin neden simetrik olması gerektiğini de gösteriyor.
- Bizim muhakeme kartlarımız mekanizma halkalarını sınıyor, ama karşı tarafın en güçlü metni bütün olarak iddialara bölünüp puanlanmıyor. "Yanlışlanamaz" kategorisi de yok.
- Önerilen kural: Her katmanda ayda en az bir kez ve her büyük kararda, en güçlü karşı tezin metni (ayı tezi ya da dışarıda tuttuğumuz sektörün boğa tezi) en çok 15-20 tek iddiaya bölünür.
  - Her iddia birincil kaynakla puanlanır: sağlam / yarı doğru / yanlış / yanlışlanamaz.
  - Sağlam iddialar "açık risk" olarak tez kartına ve kanıt defterine girer.
  - **Simetri şartı:** aynı ay içinde kendi en güçlü boğa tezimiz de aynı denetimden geçer. Sağlam oranı kendi tezimizde karşı tezden düşükse muhakeme kartı zorunlu olur.
  - Önerilen ilk iki denetim: makroda "yapay zekâ yatırımı finansman balonu" tezi (Zitron/Citrini türü), hissede COHR ve RKLB için en güçlü ayı metni.
  - Kayıt: `arastirma/muhakeme/<tarih>_<konu>_iddia_denetimi.md`.
- Fayda: kalabalığın değil iddianın tartılması (13 §4), doğrulama yanlılığına karşı yapısal koruma (08 §5). Açık riskler tek listede toplanır.
- Risk: zaman alır. Bu yüzden ayda bir ve yalnız büyük kararda yapılır.

### Ö-16 · KALİTE · sektör + hisse + makro · durum: ONAYLANDI 13.12 (Enes 'hepsini onaylıyorum'; 12 §14)
**Kendi yüksek frekanslı verimiz: aylık öncü gösterge sepeti**
- Gözlem: En iyi örnek tezler kimsenin bir araya getirmediği birincil veriyle kurulmuş.
  - Georgetown öğrencileri 32 bin ilanı kazımış, 100 gerçek araç teklifi istemiş ve Wayback Machine ile FTC öncesi/sonrası fiyatları kıyaslamış.
  - @CreditCapi SBUX tezinde 1,2 mn mağaza-hafta verisi, izin kayıtları ve kira belgeleri kullanmış.
  - Bizim hisselerimizin tedarik zinciri büyük ölçüde Tayvan ve Kore'de. Bu şirketler aylık gelir açıklıyor (her ayın ~10'u), Kore 10 günlük ihracat yayımlıyor. Bu veriler çeyreklik bilançodan 1-2 ay önce talebi gösterir.
- Önerilen kural: `veri/oncu_aylik.csv` + `kod/oncu.py`. Her ayın 10-15'i arası günlük araştırma, sepeti güncelleyip sektör defterlerine tek satır yazar. Sepet (izinli kaynaklardan; erişilemeyen "erişilemedi" yazılır):
  - **Optik:** InP epitaksi ve lazer tedarikçileri (ör. LandMark Optoelectronics, VPEC), optik modül ve bileşen üreticilerinin aylık gelirleri.
  - **Güç/soğutma:** Delta Electronics (güç ve sıvı soğutma), AVC/Auras (soğutma).
  - **Sunucu:** Wiwynn, Quanta, Foxconn (aylık gelir).
  - **Bellek ve makro:** Kore yarı iletken ihracatı (10 günlük/aylık), TSMC aylık geliri.
  - **Elektrik talebi:** ERCOT/PJM büyük yük kuyruğu ve bağlantı verileri (çeyreklik).
  - Her gösterge için yıllık değişim, 3 aylık eğilim ve bizim hissenin çeyreklik rehberiyle uyumu (12 §7-3 çapraz doğrulama) yazılır.
  - Sapma ±%15'i aşarsa ilgili hissenin §11 tez sağlığı tetikleyicisi olur.
- Fayda: bilanço gelmeden talep değişimini görmek; ayırt edici kanıt (13 §3) için en değerli veri türü. "Kalabalık okumaz" türünden bilgi avantajı.
- Risk: kaynak erişimi (bazı sayfalar engelli olabilir). Göstergenin bizim hisseyle ilişkisi önce 4-8 çeyreklik geçmişle sınanır; ilişkisi zayıf olan sepetten çıkarılır.

### Ö-17 · KALİTE · hisse + sektör + makro · durum: ONAYLANDI 13.12 (Enes 'hepsini onaylıyorum'; 12 §14)
**Beklenti evresi: neyin fiyatı oynattığı evreye göre değişir**
- Gözlem: @citrini'nin "olta" benzetmesi:
  - Rallinin başında en güçlü katalizör iyi bilançodur.
  - Herkes boğaya döndüğünde ve değerleme 2-3 yıl sonraki kâra dayandığında ise bilanço artık fiyatı taşımaz.
  - Bugün yanlışlanamayan anlatılar (verimlilik, yeni arz, rakip) oynaklığı büyütür. Yarı iletken yönetimleri döngünün dibi dışında hemen hep iyimserdir.
- Bizim kanıt ağırlıklarımız (08 §9) evreden bağımsız. Oysa aynı kanıtın ayırt ediciliği evreye göre değişiyor.
- Önerilen kural: Her hisse ve sektör için tez kartında bir "beklenti evresi" satırı tutulur. Ölçüler kodla hesaplanır: analist al oranı, geçmiş F/K ile ileri F/K oranı, 90 günlük revizyon yönü, fiyatın 52 haftalık aralıktaki yeri, konumlanma (Ö-1 sınırıyla).
  - **Evre 1, şüphe:** al oranı düşük, geçmiş/ileri F/K ≈1-1,5. Bilanço ve rehber sürprizleri en ayırt edici kanıttır; olumlu sürpriz +1 güç kademesi alabilir.
  - **Evre 2, kabul:** normal ağırlıklar.
  - **Evre 3, coşku:** al oranı >%85, geçmiş/ileri F/K >2, revizyonlar çok yukarı. Bilanço aşımı bir kademe zayıf sayılır. Yönetimin iyimser sözleri söz karnesindeki isabetle indirimlenir. Arz, verimlilik ve rakip haberleri ayrıca izlenir; ayı mekanizmalarının ilk halkası "açık risk" yazılır.
  - **Makroya uyarlama:** aynı mantık endekse ve faize uygulanır. Fon yöneticisi anketi ve konumlanma "herkes aynı yerde" diyorsa veri sürprizinin etkisi asimetrik okunur.
  - **Sektöre uyarlama:** sektör kalite puanının "kalabalık" girdisi evreyle doldurulur.
- Fayda: aynı kanıtı her ortamda aynı ağırlıkla tartma hatasını giderir. Bugünkü örnekler:
  - COHR: piyasa düşerken yükseliyor, X'te ayı görüşü yok → evre 3'e yakın.
  - VRT: zirveden −%54, F/K 17x → evre 1'e yakın.
- Risk: evre sınırları keyfi olabilir. İlk 3 ay yalnız etiket olarak yazılır, ağırlık düzeltmesi 09/10 karnesiyle sınandıktan sonra açılır.

## 14.12.2026 · günlük araştırma oturum 2

### Ö-18 · KALİTE · makro + hisse · durum: ONAYLANDI 14.12 (Enes; 08 §7-2)
**Kâr tahmini revizyonları öncü değil, gecikmeli göstergedir**
- Gözlem: 12.12'deki büyük resim hükmü "10 hissenin 9'unda 2027 kâr tahmini 90 günde yükseldi, düşüşü kâr değil çarpan taşıyor" argümanına dayandı. Bugünkü tarihsel kontrol:
  - 2007'de ileri EPS tahmini fiyat zirvesinden 9-10 ay sonra zirve yaptı.
  - 2009'da tahminler fiyat dibinden 2-3 ay sonra döndü.
  - Fidelity'ye göre fiyat, kazançtan 2-3 çeyrek önce döner.
  - Yani revizyonlar fiyatı izliyor, öncülemiyor. 08 §3-4 ve 08 §7-2 ise revizyonu "en erken uyarılardan biri" sayıyor.
- Önerilen kural: Revizyon yönü kanıt defterinde "teyit" türü olarak yazılır; kendi başına en çok zayıf (±3) sayılır.
  - Öncü sayılabilecek olanlar ayrıca izlenir: revizyon genişliği (yukarı/aşağı analist oranı) ve ivmesi; fiyatın revizyondan ayrışması (fiyat düşerken tahmin yükseliyorsa "piyasa tahminin düşeceğine bahis oynuyor" diye ayrı satır); rehber değişikliği.
  - 08 §3-4'teki "revizyon + rehber aynı yöne dönerse fikir değişir" kuralı aynen kalır (rehber birincil veridir).
- Fayda: düşüş dönemlerinde "tahminler hâlâ yukarı" rahatlığının yanıltmasını önler; 2027'deki olası kâr kesintisine geç kalma riskini azaltır.
- Risk: yok (ağırlık düzeltmesi).

### Ö-19 · VERİM (Claude) · makro · durum: ONAYLANDI 14.12 (Enes; 12 §2 Adım 1; alan adı izni Enes ekleyecek)
**Tahvil verisinin otomatik çekilmesi için ağ izni**
- Gözlem: Tahvil panosu bugün elle dolduruldu. FRED (fred.stlouisfed.org) ve Hazine (home.treasury.gov) CSV'leri proxy'de 403 verdi.
  - Makro ajanı değerleri sayfa sayfa aradı; MOVE ve CRWV tahvili hiç bulunamadı.
  - Bu, makro adımının ~%15-20'lik kullanımına mal oluyor ve her gün tekrarlanacak.
- Önerilen kural/ayar: Enes izinli alan adlarına `fred.stlouisfed.org` ve `home.treasury.gov` eklerse `kod/tahvil_panosu.py` HY, CCC, reel faiz ve getiri eğrisini doğrudan CSV'den çeker. Model yalnız çıktıyı okur (Ö-14).
  - Eklenmezse sıralama şöyle: UW get_yield_curve, ardından tek WebFetch. Aynı değeri ikinci bir kaynakta aramak yasak (bir kaynak yeter, tarihi yazılır).
- Fayda: günlük makro adımında belirgin daha az kullanım ve elle giriş hatasının bitmesi. Kalite düşmez.

### 14.12 · Enes'in doğrudan kuralları (öneri değil): hisse 3(+1) oturum, havuz = sektör+hisse evreni, makro aynı, bilanço hazırlığı (12 §15), büyük şirket yanlılığı (12 §16).

### Ö-20 · KALİTE · makro · durum: ONAYLANDI 14.12 (Enes'in doğrudan isteği; sistem/20 §9)
**Volatilite ve koruma talebi panosu**: hisse, faiz, kredi ve petrol volatilitesi ile skew/konveksite haftalık izlenir; satışın sistemik mi hisseye özgü mü olduğu ve koruma alınıp alınmadığı yazılır. Vol kanıtı en çok orta güç, tez başına ±3.

## 14.12.2026 · @DSAkdag taraması (arastirma/x/20261214_dsakdag.md) · durum: ONAYLANDI 14.12 (Enes: "mantıklı gelenleri ekle"; hepsi eklendi, Ö-23 prime book "erişilebilirse")

### Ö-21 · KALİTE · portföy riski · Korelasyon ayrı risk faktörüdür
Haftalık: portföy hisselerinin 20/60/250 gün ortalama ikili korelasyonu (kod: closes.csv) ve Cboe ima edilen korelasyon (COR1M). 20 gün >0,7 → "çeşitlendirme yok" uyarısı; ayı simülasyonu ayrıca stres korelasyonuyla (0,8) çalıştırılır ve iki sonuç birlikte yazılır. Bugün: 0,80 / 0,71 / 0,49.

### Ö-22 · KALİTE · makro · Piyasa yapıcı pozisyonlanma haritası (20 §9'a ek)
Haftalık: SPX/SPY gamma dönüş seviyesi, en büyük put/call açık pozisyon kümeleri, gamma işareti (UW get_gex_levels, greek exposure). Tek cümlelik mekanizma: "X'in altında piyasa yapıcılar düştükçe satar, Y'nin üstünde hedge geri alımı başlar". Pozisyonlanma kanıtı, ±3 sınırı.

### Ö-23 · KALİTE · hisse + makro · Akış verisini doğru okumak
Açığa satış verisi tek başına okunmaz: ödünç verilebilir stok + ödünç ücreti + kullanım oranı birlikte (stok düştü ama ücret oynamadıysa short talebi değil genel risk azaltmadır). Haftalık bir kurum akış verisi (prime book HF net alım/brüt kaldıraç) ve ilgili emtiada CFTC COT spekülatif pozisyon.

### Ö-24 · KALİTE · hisse · SEC dosya bayrakları
8-K madde 4.01 (denetçi değişimi), 4.02 (geçmiş tablolara güvenilemez), 5.02 (yönetici ayrılığı), NT 10-Q/10-K (12b-25), denetçinin tablo görüşü ile iç kontrol görüşünün ayrımı. Her bayrağa olasılık yazılır: yeniden düzenleme riski. İlk uygulama: COHR CAO istifası (sonraki COHR oturumu).

### Ö-25 · KALİTE · hisse + sektör · Kıyas eşdeğerliği
Her kıyas tablosunda "eşdeğer mi?" sütunu: başlangıç koşulu ve payda aynı mı (büyüme bazı, ürün karması, satın alma, kur, müşteri yoğunluğu, muhasebe tanımı). Eşdeğer değilse düzeltilmiş kıyas ya da "kıyaslanamaz".

### Ö-26 · KALİTE · hisse · Parça toplamı: piyasa neyi bedava veriyor?
Ters DCF'nin yanında: tek başına piyasa değerinin büyük kısmını açıklayan segment (örn. AMZN'de AWS) + net nakit; kalan işin ima edilen değeri (negatifse "bedava" ya da "şüpheli").

### Ö-27 · KALİTE · makro · FOMC metin farkı
Her FOMC'de: metinde değişen kelime oranı, oy dağılımı, muhalefet; veri/fomc_metin.csv'de 2 yıllık tablo. Değişim %15'in üstündeyse "rejim mesajı" sayılır ve makro muhakeme kartı yazılır. İlk: 26-27.01.

### Ö-28 · KALİTE · makro · Mevsimsel anlatılar ön koşulla sınanır
"Yıl sonu rallisi", "Ocak etkisi", "seçim yılı" gibi iddialar takvimden değil mekanizmanın ön koşulundan sınanır (yılbaşından beri kazananlar var mı, fonlar endeksin önünde mi, vergi ertelemesi anlamlı mı). Ön koşul yoksa kanıt sayılmaz.

### Ö-29 · KALİTE · hisse · Short raporu protokolü
Portföy hissesine short raporu gelirse: iddialar 3 maddeye → her biri birincil veriyle teyit → short satıcının geçmiş isabeti ve kapama beyanı → şirket yanıtı. İlk 24 saatte (şirket yanıtına kadar) ağırlık önerisi yok; tez olasılığı yalnız teyit edilen iddiayla değişir.

### Ö-30 · KALİTE · hisse · Risk/getiri oranının tek tanımı (15.12, ONAYLANDI: Enes 15.12 'en mantıklı ne geliyorsa uygula')
Gözlem: 40 §13-2 "olasılık ağırlıklı yukarı / ayı kaybı" diyor. COHR ve RKLB ajanları aynı gün iki farklı paydayla hesapladı: COHR 1,31x (ağırlıklı kayıp), RKLB 0,41x (ham ayı kaybı). Aynı tanımla COHR 1,31x / RKLB 1,34x ya da 0,39x / 0,40x.
Öneri: payda da olasılıkla ağırlıklandırılır (beklenen yukarı / beklenen kayıp), eşik 1,5x aynı kalır. Fayda: hisseler kıyaslanabilir. Risk: ham ayı kaybı görünmez olur; bu yüzden ayı kaybı yanında ayrıca yazılır. Ham tanımda 1,5x pratikte ulaşılamaz (ayı %30 iken yukarının ayı kaybının 1,5 katı olması gerekir).

### Ö-31 · VERİM · hepsi · Günün ortak olayı bir kez okunur (15.12, ONAYLANDI: Enes 15.12 'en mantıklı ne geliyorsa uygula')
Gözlem: ORCL bilançosunu dört ajan ve ana oturum ayrı ayrı okudu.
Öneri: ajanlar başlamadan ana oturum günün ortak olayını (büyük bilanço, veri) birincil kaynaktan tek sayfa nota döker; ajanlar yalnız kendi konusuna etkisini yazar. Asgari kaynak sayıları değişmez. Fayda: gün başına tahminen 4 tekrar okuma azalır. Risk: nottaki hata herkese yayılır; not birincil belgeden yazılır.

### Ö-32 · KALİTE · makro+hisse · Finansman tutarı dört alanla yazılır (16.12, BEKLİYOR)
Gözlem: Oracle'ın 15,7 mr $ satıcı kredisi 15.12'de kullanılmış para gibi yazıldı; 10-Q'ya göre 30.11'de çekilen tutar sıfır. Aynı gün AVGO'da "50 mr $ garanti" ile azami kayıp karışabiliyordu.
Öneri: her kredi, garanti ve taahhüt dört alanla yazılır: üst sınır · kullanılan/çekilen · azami kayıp · kaynak (10-Q mu, görüşme mi). Bilinmeyen alana "açıklanmadı" yazılır. Fayda: finansman riski ne şişer ne gizlenir. Risk: yok denecek kadar az.

### Ö-33 · VERİM · hepsi · Bigdata belgeleri ana araçla açılır (16.12, BEKLİYOR)
Gözlem: sayfa okuyan ajana verilen app.bigdata.com bağlantıları açılmadı ve ~5 dakika bekletti.
Öneri: bu bağlantılar yalnız bigdata_fetch_document ile okunur, sayfa ajanına verilmez. Fayda: boş ajan çağrısı ve bekleme biter. Asgariler değişmez.
