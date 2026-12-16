# 40 · Hisse modülü

> **ASKIDA (Enes 16.12 22:28):** hisse analizi kaldırıldı. Bu dosyadaki oturumlar, defterler, tez kartları ve tez olasılığı güncellemeleri yapılmaz. Yürürlükte kalan yalnız: §4 kazanç kalitesi ölçüleri ve §7 satın alma hariç büyüme, sektör oturumunun finansal kıyas tablosunda (30 §2-4) hisse başına satır olarak. Mevcut defterler arşivdir; okunabilir, güncellenmez.

> UNUSUAL WHALES YOK KURALI (Enes 16.12): UW araçları yoksa/hata veriyorsa ya da invest/uw_kapali.txt 'evet' ise invest/UW_YOK.md bu dosyadaki her UW maddesinden önceliklidir; görev durmaz, UW eksik uyarısı yazılmaz.


Defter: `arastirma/hisse/<TICKER>.md`. Başında ÖZET KARTI ve olgunlaşınca TEZ KARTI bulunur.

## 1. Üç oturum, gerekirse dört (Enes 14.12)
Her oturumda en az 20 gerçekten okunan kaynak, 8 ayrı X araması (haber, bilanço/görüşme, yönetim sözleri, boğa, ayı, açığa satıcı, opsiyon/konumlanma, rakip kıyası) ve en az 1 muhakeme kartı. Öne çıkan paylaşımların yanıtları da okunur.

1. **Rakamlar ve risk**
   - İş modeli ve son 8 çeyrek: gelir kalemleri, müşteri yoğunlaşması (10-K'daki %10+ müşteriler), marj, nakit akışı, borç, seyrelme.
   - Takip göstergeleri §3 · kazancın kalitesi §4-1 · gelir yapısı §4-3.
   - Aşağı yön kartı §5 · büyümenin kalitesi §7 · 10-K yıldan yıla fark §4-5.
2. **Görüşmeler ve dış görüşler**
   - Son 2-4 görüşme dökümü: rehber, ton değişimi, analistlerin üstüne gittiği riskler, geçiştirilen ve cevapsız soru sayısı. Soru-cevap tablosu 50 §6'ya göre.
   - Yönetim söz karnesi §2.
   - Hisse siteleri ve yazılar, kurum notları ve hedefler (07 §A kurumlarının hisse notları dahil).
   - X'te en güçlü 3 boğa ve 3 ayı görüşü, açığa satıcı raporları.
   - Piyasa konumlanması §8-5 · çapraz doğrulama §2-3.
3. **Kıyas, değerleme ve hüküm**
   - En az 2 rakip ve portföydeki ilgili hisseyle tablo.
   - Değerleme bandı (70 §6) · ters değerleme ızgarası §6 · senaryo bazlı beklenen getiri.
   - Sermaye getirisi ve rekabet avantajı kanıtı §4-2, §4-4 · göreceli güç §8 · portföye katkı §11.
   - Puan kartı §12 (kör ön puanla) · tez kartı §13.
4. **(Gerekirse) Tamamlama:** 3. oturum sonunda eksik kalan olgunluk şartı ya da çözülmemiş kritik çelişki varsa yalnız o kısım çalışılır; gerekçesi deftere yazılır.

**Olgunluk:** şartların hepsi sağlanınca hisse olgun sayılır:
- 3 oturum (gerekirse 4)
- en az 40 kaynak
- son 4 çeyrek rakamları ve en az 2 görüşme dökümü
- en az 3 kurum görüşü
- X'te 3 boğa + 3 ayı görüşü sınanmış
- 2 rakiple kıyas
- değerleme bandı
- tez kartı (yanıldım ve haklıydım kriterleri, olasılık)
- en önemli çelişkiler muhakeme kartından geçmiş

**Yeniden açılma:** olgun hisse en geç 30 günde, bilançoda ya da tetikleyicide yeniden açılır. Portföy hissesi 60 günde bir tam yenilenir.

## 2. Yönetim söz karnesi ve çapraz doğrulama
1. Her dökümden ölçülebilir sözler `veri/yonetim_soz_karnesi.csv`'ye yazılır: hisse, tarih, söz, vade, sonuç (tuttu / tutmadı / kısmen / bekliyor). Tutma oranı defterde yazılır. Düşük tutma oranı rehbere güveni düşürür. Söz türleri ayrı tutulur: rehber, takvim, bilanço sözü.
2. Yazma sırasında paylaşılan dosya kilidi (`flock`) kullanılır, yalnız satır eklenir.
3. **Çapraz doğrulama:** şirketin hikâyesi müşteri, tedarikçi ve rakip rakamlarıyla, en az 2 bağımsız kontrolle sınanır. Öncü sepet (90 §4), sözleşme kayıtları ve kamu verisi kullanılır. Tutmayan iddia "doğrulanamadı" diye yazılır.

## 3. Takip göstergeleri
Oturum 1'de tezi taşıyan 3-5 gösterge seçilir (birikmiş sipariş, işletme nakdi, segment geliri, brüt marj, fırlatma sayısı vb.). Her çeyrek `veri/kpi_takip.csv`'ye işlenir. Yanıldım ve haklıydım kriterleri bu göstergelere bağlanır.

## 4. Temel analiz derinliği
Sonuçlar `veri/temel_kalite.csv`'ye yazılır; hesaplar `kod/` altındadır.
1. **Kazancın kalitesi:**
   - Ölçüler: nakit/kâr (son 4 ve 8 çeyrek), tahakkuk oranı, GAAP ile non-GAAP farkı ve kalemleri, tekrar eden "tek seferlik" kalemler, hisse bazlı ödemenin gelire oranı (gerçek maliyet sayılır), DSO ve stok günleri, Piotroski F, Beneish M, Altman Z.
   - Kırmızı bayraklar: nakit/kâr <0,8 iki çeyrek üst üste; DSO 2 çeyrekte %20'den fazla artış; Beneish M > −1,78; Altman Z < 1,8.
2. **Sermaye getirisi:** ROIC ile sermaye maliyeti farkı, artımlı ROIC ve yeniden yatırım oranı. Sonuç tek cümle: büyüme değer yaratıyor mu?
3. **Gelir yapısı:** segment geliri ve marjı; fiyat × hacim; müşteri yoğunlaşması; birikmiş siparişin kalitesi (bağlayıcı mı, kaç ayda gelire döner).
4. **Rekabet avantajı ölçülür, söylenmez:** brüt marjın 5-8 yıllık istikrarı ve döngüdeki dibi, pazar payı, maliyet artışını fiyata yansıtabilme, müşteri tutma.
5. **10-K yıldan yıla fark:** risk faktörleri, muhasebe politikası, denetçi, davalar. Yeni risk tezin 3 varsayımına karşı tutulur.

## 5. Önce aşağı yön (serbest nakit akışı negatif her hisse)
Aşağı yön kartında şunlar yazılır:
1. **Pist:** (nakit + kullanılabilir kredi) / aylık yakım, ay olarak.
2. **Yeniden finansman:** tarihi ve muhtemel yolu.
3. **Ayı senaryosunda hisse başı değer:** seyrelme dahil.
4. **Sözleşmeli taban:** bağlayıcı asgari gelir ve gelire oranı. Manşet birikmiş sipariş ile bağlayıcı kısım ayrı yazılır.

Pist 18 ayın altındaysa tez kartında "finansman riski" satırı zorunludur.

## 6. Haber ve tez sağlığı (her gün; portföy, havuz ve defteri açık hisseler)
1. **Haber bulunca araştır:** birincil kaynak + 2 bağımsız teyit, gerekirse X (ilk kaynak kim, karşıt görüş ne). Söylenti "iddia" olarak kalır.
2. **Hüküm:** tez kartının 3 varsayımına ve takip göstergelerine karşı tutulur:
   - **Sağlam:** tezi etkilemiyor.
   - **Güçlendi:** varsayımı destekliyor.
   - **Sarsıldı:** bir varsayım zayıfladı; olasılık düşer, "izlemede" yazılır, neyle netleşeceği ve tarihi yazılır.
   - **Bozuldu:** yanıldım kriteri gerçekleşti ya da ana varsayım iki bağımsız birincil kaynakla çürüdü; 70 çerçevesi işler, karar kartı.
3. **Tetikleyiciler:**
   - yeni SEC dosyası, bilanço ya da rehber değişikliği
   - takip göstergesinde sapma ya da tutulmayan söz
   - kazanç kalitesi bayrağı
   - 30 günlük revizyon yönü değişimi (teyit)
   - büyük kurum ya da açığa satıcı raporu
   - sektörden 20 işlem gününde ±%15 ayrışma (fiyat kanıt değildir ama "neden?" sorulur)
   - makro ya da sektör değişikliği
   - değerleme bandından çıkış
   - göreceli güçte bozulma (aşağı/beta >1 ya da grup sırasında 25 puan düşüş)
   - raporlama bayrakları: geç 10-Q ya da NT 10-Q, denetçi/CFO/CAO değişikliği, geçiştirilen soru artışı, satın alma hariç büyümenin yavaşlaması
4. **Karar:**
   - **Gerek yok:** tek satır.
   - **Kısmi yeniden analiz:** 1-2 oturum.
   - **Tam yeniden analiz:** 3 oturum. Sebepleri: sarsıldı ya da bozuldu, iki varsayım birden etkilendi, son tam analizden 90 gün geçti.
   - Bilanço sonrası en az kısmi yeniden analiz zorunludur.
5. **Kayıt:** `plan.json` → `durum.<TICKER>` (tez sağlığı, son tam analiz, son kontrol), defterde tek satır, kanıt defteri.

**SEC dosya bayrakları (Ö-24):** haber taramasında portföy ve havuz hisseleri için şunlar ayrıca aranır: 8-K madde 4.01 (denetçi değişimi), 4.02 (geçmiş tablolara güvenilemez), 5.02 (yönetici ayrılığı), NT 10-Q/10-K (12b-25 gecikme). Bayrak çıkarsa denetçinin finansal tablo görüşü ile iç kontrol (ICFR) görüşü ayrı yazılır, yeniden düzenleme riskine olasılık verilir ve muhakeme kartı açılır. 5.02'de kimin ayrıldığı (CFO/CAO/denetim komitesi üyesi daha ağır), gerekçe ve halef yazılır. İlk uygulama: COHR CAO istifası (sonraki COHR oturumu).

**Short raporu protokolü (Ö-29):** portföy ya da havuz hissesine short raporu gelirse: iddialar en çok 3 maddeye indirilir → her biri birincil veriyle teyit edilir → raporu yazanın geçmiş isabeti ve pozisyon/kapama beyanı → şirketin yanıtı. Şirket yanıtına kadar (en az 24 saat) ağırlık önerisi yapılmaz; tez olasılığı yalnız teyit edilen iddiayla değişir. Fiyat tepkisi kanıt sayılmaz.

## 7. Büyümenin kalitesi
1. Organik ve satın alma kaynaklı büyüme ayrılır; satın almalar hariç büyüme ve marj yazılır.
2. Konsolide marj ile ana iş ya da segment marjı ters yöne gidiyorsa kırmızı bayrak.
3. Ana girdi maliyetinin gelire oranı izlenir.
4. Geçiştirilen ve cevapsız soru sayısı yazılır.

## 8. Betaya göre göreceli güç (önemli ayrıntı; Enes 16.12: artık hedef/ana ölçüt değil, 75 §3-5)
1. `kod/goreceli_guc.py` haftalık çalışır: beta (63/126/252 gün), yukarı ve aşağı yakalama ÷ beta, aynı beta grubunda (±0,3) yüzdelik. Sonuç `veri/goreceli_guc.csv`.
2. Puan kartında normal (1 kat) ağırlıklıdır (16.12'ye kadar 2 kat). İki benzer temel arasında belirleyicidir. Zayıf temeli tek başına öneriye taşımaz.
3. Fiyat kanıt değildir; temel hikâyenin fiyatta doğrulanıp doğrulanmadığını gösteren ayrı bir satırdır.
4. Pazartesi mesajında en iyi ve en kötü 5 yazılır.
5. **Konumlanma (oturum 2):**
   - revizyon yönü (30/90 gün)
   - son 8 bilançoda beklenti aşımı ve sonraki fiyat tepkisi
   - açığa satış ve ödünç maliyeti
   - opsiyon akışı (en çok zayıf kanıt; Ö-1)
   - kurumsal sahiplik ve 13F
   - içeriden işlemler (Form 4; kaynak sırası 90 §3-b)
   - Bu verilerden gelmeyen "veri yok" yazılır, olumsuz puan değildir (Enes 16.12: UW kapanıyor).
   
   Bunlardan sonra "herkes aynı yerde mi?" sorusu yazılır.

## 9. Büyük şirket yanlılığına karşı (Enes 14.12)
1. Kaynak azlığı ya da "doğrulanamadı" olumsuz puan değildir; yalnız kanıt sağlamlığını düşürür (daha küçük pozisyon, daha sık kontrol). Eksik veri ancak bir mekanizması yazılabiliyorsa risk satırına girer.
2. Her ölçü kendi büyüklük grubunda yüzdelik olarak da yazılır: büyük >50 mr $, orta 5-50 mr $, küçük <5 mr $.
3. **Kör ön puan:** puan kartından önce ad ve piyasa değeri gizlenmiş rakam tablosuyla bir ön puan verilir. İsimli puanla fark 1,5'ten büyükse gerekçesi yazılır; gerekçe zayıfsa kör puana yaklaşılır.
4. Küçük şirkette birincil veri önce gelir. Az kapsama, ayrışan görüş satırında fiyatlanmamış bilgi ihtimali olarak değerlendirilir.
5. Gerçek riskler (likidite, finansman, tek müşteri, oynaklık) yalnız "risk" ve "bilanço" başlıklarında ve pozisyon boyutunda bir kez sayılır.
6. Çeyreklik denetim: puan ile piyasa değeri arasındaki ilişki ve puan ile sonraki getiri arasındaki ilişki ölçülür (80 §4).

## 10. Beklenti evresi (13.03.2027'ye kadar yalnız etiket)
- **Ölçüler:** al oranı, geçmiş/ileri F/K, 90 günlük revizyon, 52 haftalık aralıktaki yer, konumlanma.
- **Evreler:**
  - **Evre 1, şüphe:** bilanço sürprizi en ayırt edici kanıttır.
  - **Evre 2, kabul.**
  - **Evre 3, coşku** (al oranı >%85, geçmiş/ileri F/K >2): bilanço aşımı bir kademe zayıf sayılır; yönetim sözleri söz karnesiyle indirimlenir; arz, verimlilik ve rakip haberlerindeki ilk halka "açık risk" yazılır.
- Ağırlık düzeltmesi, karneyle sınandıktan sonra Enes onayıyla açılır.

## 11. Portföye katkı
Önce `kod/yaris.py olasilik --beklenti --aday` ile ilk-2 olasılığına etkisi (ana ölçü, 75 §3), sonra `kod/evalp.py` ile bilgi olarak: beta, yükseliş/beta, düşüş/beta, korelasyon, ayı kaybı. Tek başına iyi ama portföyü kötüleştiren hisse önerilmez.

## 12. Puan kartı
`veri/hisse_puan.csv`'de 10 başlık, her biri 1-10:
1. rekabet avantajı
2. büyüme kalitesi
3. marj yapısı
4. nakde dönüşüm
5. bilanço/borç
6. yönetim ve sermaye tahsisi (söz karnesi dahil)
7. değerleme (ters DCF)
8. yakın tetikleyiciler
9. risk
10. betaya göre göreceli güç (1 kat; önemli ayrıntı)

Her başlıkta kendi büyüklük grubundaki yüzdelik de yazılır. Kör ön puan ve isimli puan birlikte tutulur. Havuz bu puanla sıralanır.

## 13. Ters değerleme ızgarası ve tez kartı
1. **Izgara:**
   - Fiyatın ima ettiği 5-10 yıllık büyüme ve marj bulunur.
   - Ana varsayımlar (iskonto oranı, uç büyüme/marj, capex yoğunluğu) en az 3x3 ızgarada değiştirilir; sonuç aralık olarak yazılır.
   - İma edilen değer şirketin kendi 10-15 yıllık geçmişinde ve sektörde hangi yüzdelikte, yazılır.
   - Döngüsel işlerde normalleştirilmiş (döngü ortası) marjla da hesaplanır.
   - Tutarlılık testi: büyüme = yeniden yatırım oranı × artımlı ROIC.
   - Kendi 3 senaryolu değerlememiz yanında dış modeller yalnız kıyas içindir. Kod `kod/ters_dcf.py`.
2. **Tez kartı (tek sayfa, defterin başında):**
   - tez (3 varsayım, rakamla) ve takip göstergeleri
   - değerleme bandı
   - en güçlü boğa ve ayı görüşü (kimden, varsayımı, teyidimiz)
   - yanıldım ve haklıydım kriterleri (sayısal eşik + taban değer + kaynak; sonradan esnetilmez)
   - olasılık ve kanıt sağlamlığı
   - aşağı yön kartı özeti, beklenti evresi
   - **ayrışan görüş:** "uzlaşı X'i fiyatlıyor; biz Y diyoruz, çünkü [veri]" ya da "ayrışma yok"
   - **risk/getiri (tek formül; Ö-30, Enes 15.12):** beklenen yukarı / beklenen kayıp; ikisi de senaryo olasılıklarıyla ağırlıklı (Σ olasılık × yukarı getiri ÷ Σ olasılık × kayıp). 1,5x'in altında yeni alım ya da artırma önerilmez. Ham ayı kaybı (%) yanında ayrıca yazılır.
   - puan kartı toplamı ve portföye katkı
   
   Portföy hisselerinde `04` §4 ile tutarlıdır. Kriterlerin tek kaynağı `04` §4'tür.

## 14. Derinlik ekleri (Enes 14.12 tartışması; mevcut oturumların içinde)
1. **Konferans dökümleri (oturum 2):** son 90 günün yatırımcı günleri, sektör ve aracı kurum konferansları ile röportajlar okunur. Bunlar çoğu zaman bilanço görüşmesinden daha tazedir (örnek: COHR Barclays 09.12). Yeni ölçülebilir sözler söz karnesine girer.
2. **Tedarik zinciri izi (oturum 2, çapraz doğrulamanın parçası):** şirketin adı ve ürünü müşteri, tedarikçi ve rakiplerin 10-K/10-Q dosyalarında, görüşmelerinde ve sunumlarında aranır. Bulgular "<şirket> hakkında <kim> şunu söyledi" satırlarıyla yazılır.
3. **Ön ölüm analizi (oturum 3, tez kartında):** "12 ayda hisse yarıya indi; en olası 3 neden?" Her nedenin erken işareti yazılır ve `veri/bilanco_sorulari.csv` ile takip göstergelerine bağlanır. Ters yön de yazılır: "12 ayda iki katına çıktı; neden?"
4. **Açığa satış okuması (Ö-23):** açığa satış oranı tek başına okunmaz; ödünç verilebilir hisse, ödünç ücreti ve kullanım oranı birlikte yazılır. Ödünç stoğu düşerken ücret yükselmiyorsa bu yeni short talebi değil, genel risk azaltma ya da short kapamadır.
5. **Kıyas eşdeğerliği (Ö-25):** her kıyas tablosunda "eşdeğer mi?" sütunu bulunur: başlangıç koşulu ve payda aynı mı (büyüme bazı, ürün karması, satın alma, kur, müşteri yoğunluğu, muhasebe tanımı). Eşdeğer değilse düzeltilmiş kıyas yapılır ya da "kıyaslanamaz" yazılır.
6. **Parça toplamı (oturum 3, §13 ızgarasının yanında; Ö-26):** tek başına piyasa değerinin büyük kısmını açıklayan segment (örn. AMZN'de AWS) emsal çarpanla değerlenir, net nakit eklenir; kalan işin ima ettiği değer yazılır. Negatif ya da sıfıra yakınsa "piyasa bunu bedava veriyor" ya da "segment değerlemesi şüpheli" diye işaretlenir ve hangisi olduğu gerekçelendirilir.
