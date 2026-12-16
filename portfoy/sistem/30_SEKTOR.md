# 30 · Sektör modülü

## 1. Kapsam ve seçim (iki aşama; Enes 13-14.12)
- **Kapsam (Enes 16.12 22:28):** havuzun 13 sektörü (`veri/sectors.json`). Havuz dışı sektörlere derin oturum açılmaz. Sektör çalışması artık ana iştir (00 §1): günde 2 sektör oturumu (sabah motoru 1, sektör hattı 1; 10 §2, §9).
- **Aşama A, makro uyum filtresi:** her kapsam sektörüne 0-10 uyum puanı verilir. Ölçütler: faiz duyarlılığı, capex döngüsüne bağımlılık, finansman ihtiyacı, makro rejimde fiyatlama gücü. Puanı ≥5 olan sektör uyumludur. Puanın girdileri kaynaklı tabloda tutulur (`veri/sektor_puan_girdi.csv`).
- **Aşama B, uyumlular arasında en iyisi:** sıralama kalite puanıyla yapılır (/30, 02 §7B.4 yöntemi). Kalite girdileri:
  - talep görünürlüğü
  - arz darboğazı ve fiyatlama gücü
  - revizyon yönü (teyit)
  - değerleme
  - kalabalık ve beklenti evresi
  - betaya göre göreceli güç
  - sektör defterinin hükmü
  
  Makro uyum yalnız eşitlik bozar. Kalitesi düşük uyumlu sektöre ağırlık önerilmez. Uyumsuz sektör yalnız 04 §1c giriş kriteri tetiklenirse değerlendirilir.
- Sıra ve gerekçe `plan.json`'a yazılır; mesajdaki "ilk 5" Aşama B sırasıdır.

## 2. Beş oturum (her oturum öncekinin açık sorularından başlar)
1. **Talep ve döngü:** kim alıyor, ne kadar, kaç yıl sürer; sipariş ve birikmiş sipariş; hiper ölçekli ve neocloud payı.
2. **Arz, rekabet ve darboğaz:** kapasite, teslim süresi, fiyatlama gücü (marj kanıtı), Çin ve teknoloji riski. Sektör kurumları: TrendForce, Dell'Oro, LightCounting, SemiAnalysis.
3. **Kurum ve X görüşleri:** boğa ve ayı tezleri yan yana, varsayım ve teyit. Makro kurumlarının (07 §A) sektör notları da okunur. Her oturumun 3. gününde en az 3-4 kurum görüşü.
4. **Finansal kıyas:** sektördeki bütün hisselerin büyüme, marj, nakit, borç, değerleme, beta ve yakalama tablosu; makro senaryolara göre davranış.
5. **Hüküm:** makro uyum, en iyi havuz hisseleri (hisse kuyruğuna), ağırlık önerisi (70 çerçevesiyle).

- **Her oturumda asgari:** 15 okunan kaynak; 6 ayrı X araması (talep, arz/fiyat, rakipler, tedarik zinciri, boğa, ayı); en az bir başka sektörle kıyas; 1 muhakeme kartı.
- **Beklenti evresi etiketi:** 40 §10. 13.03.2027'ye kadar yalnız etiket olarak yazılır.

## 3. Defter
`arastirma/sektor/<sektör>.md` dosyası iki bölümden oluşur:
- **ÖZET KARTI:** görüş, güven %, açık sorular, okunan kaynaklar, son güncelleme, son bakım.
- **Oturum girişi:** tarih, oturum no, kaynak ve X arama sayısı, yeni öğrenilenler, önceki görüşle fark, görüşüm şimdi, açık sorular → yarın.

Kıyas tablosu ve boğa/ayı tezleri oturumlar boyunca birikir. Okunan kaynak yeniden özetlenmez.

## 4. Olgunluk
Bir sektör şu şartların hepsi sağlanınca olgun sayılır:
- 5 oturum
- en az 30 kaynak ve en az 3 kurum
- boğa ve ayı tezlerinin her biri kendi verimizle sınanmış
- kıyas tablosu
- makro uyum hükmü
- en önemli çelişkiler muhakeme kartından geçmiş

## 5. Bakım döngüsü (Enes 14.12)
Bütün kapsam sektörleri olgunlaşınca ve havuza yeni sektör gelmediğinde, günlük sektör oturumu olgun sektörlerin sırayla yeniden kontrolüne ayrılır.
- **Sıra:** en uzun süredir kontrol edilmeyen önce. Öne alınanlar: 15 iş günü içinde havuz bilançosu olan, tetikleyicisi olan (büyük haber, rakip bilançosu, makro rejim, giriş/çıkış kriteri) ve olasılığı 50-60 aralığında olan sektörler.
- **Bakım oturumunda:**
  1. Önceki hüküm hâlâ geçerli mi?
  2. Tezin varsayımları ve giriş/çıkış kriterleri son veriye karşı kontrol edilir.
  3. Yeni veri işlenir: rakip bilançoları, öncü sepet, kurum notları, X boğa ve ayı görüşleri.
  4. Vadesi gelen kartlar ve tahminler sonuçlandırılır.
  5. Kıyas tablosu ve kalite puanı güncellenir.
  6. Tek satır sonuç yazılır.
- **Asgari:** normal oturumun yarısı. Bozulma işareti varsa tam oturuma, gerekirse 5 oturumluk yeniden analize çevrilir.
- **Yeni sektör gelirse:** havuza yeni sektörden hisse eklendiği gün o sektör kuyruğun başına girer ve 5 oturumla çalışılır. Bakım döngüsü bekler; bilanço hazırlığı beklemez.

## 6. Makro uyumunun hesaplanması (Enes 14.12 tartışması; §1 Aşama A'nın yöntemi)
1. **Ölçülmüş duyarlılık:** her kapsam sektörünün sepet getirisi, makro değişkenlerin haftalık değişimine regresyonla ayrıştırılır (`kod/faktor.py`). Değişkenler: 10y faiz, HY primi, dolar, petrol, SPY, yarı iletken. Sonuç `veri/sektor_duyarlilik.csv`.
2. **Senaryo matrisi:** her senaryonun değişken varsayımları (10y, HY, dolar, petrol, capex büyümesi) `veri/senaryo_matrisi.csv`'de yazılır. Sektörün her senaryodaki beklenen göreceli getirisi duyarlılık × değişken farkı + mekanizma düzeltmesinden hesaplanır.
3. **Uyum puanı (0-10):** senaryo olasılıklarıyla ağırlıklı beklenen göreceli getiri, eksi ayı ve kuyruk senaryosundaki kayıp cezası, 0-10'a ölçeklenir. Makro görüş değişince puan kendiliğinden değişir.
4. **Mekanizma kontrolü:** geçmiş duyarlılık geleceği göstermeyebilir; yeni sektörlerde veri kısa olabilir. Hesaplanan puan ile mekanizma muhakemesi 3 puandan fazla ayrışırsa muhakeme kartı açılır. Kartın hükmü puana yazılır ve gerekçesi görünür.
5. **Senaryo çeşitliliği:** ağırlık önerilen sektörlerin hepsi aynı değişkene bağlı olamaz. En az biri ayı senaryosunda sektör ortalamasından iyi davranmalıdır. Sağlanamıyorsa mesajda açıkça "tek bahis" uyarısı yazılır.

## 6-b. Makro uyum programı (Enes 16.12 22:28)
- `python3 portfoy/kod/faktor.py --yaz`: her gün sektör hattında, senaryo olasılığı ya da `senaryo_matrisi.csv` değişince aynı gün. Çıktılar `veri/makro_uyum_sektor.csv`, `veri/makro_uyum_hisse.csv`, `veri/sektor_duyarlilik.csv`.
- **Senaryo matrisi** (12 ay; SPY, yarı iletken fazlası, 10y, HY, dolar, petrol) makro modülün işidir: senaryo tanımı değişince değişkenler de güncellenir, gerekçesi makro defterine yazılır.
- **Okuma:** ölçülmüş puan yalnız makro bileşendir (şirkete özgü getiri yok). R² <0,25 olan sektör/hissede puan zayıf kanıttır ve öyle yazılır. Ölçülmüş ile mekanizma puanı (stageA_scores) >3 ayrışırsa sektör oturumunda muhakeme kartı (§6-4).
- Mekanizma puanı olmayan sektörün (16.12: savunma, yazılım/siber, uzay, neocloud, yarı iletken ekipman, sağlıkta AI, bellek) ilk sektör oturumunun 5. gününde mekanizma puanı yazılır.

## 6-c. Hisse ve sektör uyum kuralları (Enes 16.12 22:39: "hisselerin makro ve sektör görüşümüze uygun olmasını sağlayacak çok daha fazla kural")
Program `kod/faktor.py`; U1-U11 kodda, diğerleri süreç kuralıdır. Formül ve ağırlıklar yalnız Enes onayıyla değişir; puan elle düzeltilmez, itiraz muhakeme kartıyla `notlar` sütununa yazılır.
- **U1 Anlamlılık:** her duyarlılık t-değeriyle küçültülür (ağırlık t²/(t²+4)); şans eseri çıkan etki puanı taşımaz.
- **U2 Sektöre çekme:** zayıf ölçülen etki, hissenin sektör sepetinin etkisine çekilir (kısmi havuzlama). Sektör sepetinde de anlamsız etki küçültülür (t²/(t²+1)).
- **U3 Mekanizma işaret kısıtları:** kredi primi açılınca yükselme (+) ve güçlü dolarla yükselme (+) hisse senedi için mekanizmaya terstir → 0; F/K >40 olan hissede faiz artışıyla yükselme (+) → 0. Her kısıt `notlar`a yazılır; sektör oturumunda tersini gösteren kanıt bulunursa kartla kaldırılabilir.
- **U4 Senaryo matrisi:** beklenen getiri yalnız `senaryo_matrisi.csv` (makro görüşümüz) × duyarlılık; uç kayıp −%95 ile sınırlı.
- **U5 Alt dönem istikrarı:** 2 yıl iki yarıya bölünür; işaret değiştiren ve iki yarıda da zayıf etki yarıya iner.
- **U6 Stres davranışı:** SPY'nin en kötü %10 haftasındaki gerçek beta ölçülür; ayı ve kuyruk kaybı = (model + stres betası × SPY düşüşü) / 2.
- **U7 Değerleme:** F/K >50 → ayıda −5, kuyrukta −8 puan ek (çarpan daralması).
- **U8 Finansman riski:** işletme nakdi eksi, `tezler.csv` finansman riski etiketi ya da bilinen nakit yakımı → ayıda −8, kuyrukta −12 puan. Veri yoksa sektör oturumu doldurur (`veri/survival.csv`).
- **U9 Sektör makro uyumu:** (ölçülmüş + mekanizma)/2; mekanizma yoksa ölçülmüş. Fark >3 → KART.
- **U10 Bileşik uyum (0-10):** 0,5 × hisse makro uyumu + 0,25 × sektör makro uyumu + 0,25 × sektör görüşü (sektör seçimi kalite /30 → 0-10; uyumsuz/izleme 3; puanlanmamış 5). Sıralamanın ölçüsü budur.
- **U11 Güven:** yüksek (R² ≥0,4 ve ≥2 yıl) · orta (R² ≥0,25 ve ≥1 yıl) · düşük; düşükte hisse puanı %50 sektöre çekilir. Hisse ile sektör uyumu >3 ayrışırsa "sektörüyle çelişki" → sektör oturumunda kart.
- **U12 Olay yakınlığı:** 30 gün içinde bilançosu olan hissede ağırlık önerisi bilanço sonrasına bırakılır; uyum puanı etiketle gösterilir.
- **U13 Listeleme:** ABD dışı (komut §6), Kanada (HPSA), halka açık olmayan (DATA) ve havuz dışı rakip hisseleri hesaplanır ama önerilmez; yalnız kıyas ve sektör sinyali.
- **U14 Sıklık:** her gün sektör hattında; senaryo olasılığı ya da matris değişince aynı gün; pazartesi alt dönem ve stres raporu.
- **U15 Senaryo çeşitliliği:** önerilen hisselerin en az biri ayıda havuz medyanından iyi olmalı (30 §6-5); yoksa "tek bahis" uyarısı.
- **U16 Yarış testi:** bileşik uyuma dayanan her ağırlık önerisi `yaris.py olasilik --beklenti --aday` ile sınanır (75 §3).
- **U17 Eksik mekanizma:** mekanizma puanı olmayan sektörün (savunma, yazılım/siber, uzay, neocloud, yarı iletken ekipman, sağlıkta AI, bellek) ilk oturumunda baz/ayı/boğa mekanizma puanı yazılır (`stageA_scores.csv` sektör satırı).
- **U18 Bayat sektör görüşü:** kalite /30 puanı 30 günden eskiyse ya da sektör "uyumsuz/izleme" etiketiyle hiç oturum görmediyse sektör oturumunda yenilenir; o zamana kadar görüş bileşeni "geçici" yazılır.
- **U19 Karne:** 3 ayda bir bileşik uyum sırası ile sonraki 3 ayın göreli getirisi arasındaki sıra korelasyonu ölçülür (80 §4); ≤0 ise formül ağırlıkları için Enes'e kural önerisi.
- **U21 Güven ayarlı sıra (Enes 16.12 22:45: "en çok güvendiğimden en az güvendiğime"):** sıralamanın tek ölçüsü güven ayarlı bileşik uyumdur: 5 + k × (bileşik − 5), k = yüksek 1,0 · orta 0,7 · düşük 0,4. Ölçümüne güvenmediğimiz hisse ne kadar yüksek ya da düşük çıkarsa çıksın nötre yaklaşır; mesajdaki sıra budur.
- **U22 Sektör sırası (Enes 17.12):** sektörler mesajda güven ayarlı birleşik puanla sıralanır: (makro uyumu + sektör görüşü)/2, güven R² ile (≥0,4 yüksek, ≥0,25 orta, altı düşük; mekanizma puanı yoksa en çok orta), U21'deki gibi nötre çekilir. Yalnız makro sırası yanında parantezle verilir.
- **U20 Mesajda dürüstlük:** her uyum satırında güven etiketi; düşük güvenli hisse ilk 5'e girerse "zayıf ölçüm" uyarısı; puanı en çok değiştiren kısıt (U3/U6/U7/U8) bir kelimeyle yazılır.

## 7. Sektör içinde hisse ayrımı (hisse analizi YOK (Enes 16.12 22:28))
Sektör oturumunun finansal kıyas tablosu (§2-4) sektördeki her havuz hissesi için satır içerir: büyüme, marj, nakit, borç, değerleme, kazanç kalitesi bayrakları (`kalite.py` + `sec_tablo.py`), satın alma hariç büyüme, makro uyum puanı (`faktor.py`). Aşağıdaki huni bu tabloya uygulanır; ayrı hisse oturumu açılmaz.

## 7-eski. Sektör içinde en iyi hisseyi seçme hunisi (yalnız havuz hisseleri)
1. **Sert eleme:**
   - pist ≥18 ay ya da kendi nakdiyle büyüme (40 §5)
   - kazanç kalitesinde kırmızı bayrak yok (40 §4-1)
   - (16.12'den beri eleme değil, not: göreceli güç kendi beta grubunda alt %25'te mi; 40 §8, 75 §3-5)
   
   Eleme nedeni yazılır.
2. **Sıralama:** isimsiz ön puan ve puan kartı (40 §9, §12), risk/getiri (40 §13). Önce isimsiz, sonra isimli.
3. **Seçim:** portföye marjinal katkı ve eşleşme kartı (70 §9).
4. **Darboğaz sahibi:** sektörde fiyatlama gücünün kimde olduğu ölçülür: girdi maliyeti artarken brüt marjı rakiplere göre korumak ya da artırmak (son 4-8 çeyrek). Darboğazı tutan öne, darboğazın çözüldüğü yerdeki geriye yazılır.
5. **Elenenlerin takibi:** her aşamada elenenler ve nedenleri `veri/huni_elenenler.csv`'ye yazılır. Getirileri çeyreklik modülde seçilenlerle kıyaslanır; elenenler sürekli daha iyi gidiyorsa eleme kuralları gözden geçirilir.
