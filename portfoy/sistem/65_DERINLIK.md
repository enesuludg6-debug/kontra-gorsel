# 65 — Derinlik, araştırma ve muhakeme kuralları (Enes 17.12 01:11)

> "Her maddenin analizini, araştırmasını, seçimini daha iyi ve daha derin yapıp muhakeme edip daha doğru sonuçlar almamızı sağlayacak kurallar ekle."
> Kapsam: puanın her bileşeni (makro, sektör, haber, rakip güveni, göreceli güç), harman, portföy kurgusu, muhakeme, doğrulama.
> İlke: derinlik önce kodda aranır (ölçüm, test, karşılaştırma). Ajan yalnız kodun ölçemediği kanıt için çalışır (haber, rehber, sipariş, fiyatlama). Böylece doğruluk artarken kredi artmaz.
> Her puan üç soruya cevap verir: **neden bu puan · neyle değişir · ne kadar eminiz.** Üçünden biri boşsa puan "eksik" sayılır ve mesajda öyle yazılır.

## 0. Genel muhakeme protokolü (her bölümde geçerli; 60 MUHAKEME ile birlikte)
- **D-Ç1 Temel oran önce:** her iddiadan önce "bu tür durumlarda genelde ne olur?" sorulur ve sayıyla yazılır (ör. "HY primi 2 haftada 50 bp açıldığında SPY'nin sonraki 3 ayı, son 20 yılda"). Özel hikâye temel orandan en çok yarı yola kadar uzaklaştırabilir; daha fazlası için ayırt edici kanıt gerekir.
- **D-Ç2 Karşı tez:** her önemli sonuç için karşı tarafın en güçlü argümanı tek cümleyle yazılır. Bu argümanı çürüten veri yoksa sonucun güveni bir kademe düşer.
- **D-Ç3 Ön-mortem:** "3 ay sonra bu yanlış çıktıysa en olası neden ne olur?" sorusu cevaplanır. O neden izlenebilir bir göstergeye bağlanır ve izleme listesine (veri/zincir.csv) girer.
- **D-Ç4 Üçgenleme:** önemli bir sonuç en az iki bağımsız yoldan (ör. fiyat verisi + şirket/sektör verisi, ya da iki farklı birincil kaynak) aynı yöne çıkmalıdır. Tek yol varsa "tek kaynaklı" etiketi alır.
- **D-Ç5 Olasılık dili:** "muhtemel", "güçlü" gibi kelimeler yerine sayı kullanılır (%60, 3/5). Aynı kelime her zaman aynı aralığı anlatır: "büyük olasılık" ≥%70, "olası" %40–70, "zayıf olasılık" <%40.
- **D-Ç6 Önceden kayıt:** önemli bir veri ya da olaydan önce (PCE, TÜFE, FOMC, istihdam, büyük bilanço) "şu çıkarsa şu senaryo şu kadar değişir" tablosu yazılır (veri/on_kayit.csv). Olaydan sonra tablo değiştirilmez; sonuç tabloyla karşılaştırılır. Sonradan hikâye uydurmayı bu engeller.
- **D-Ç7 Fiyatlanma testi:** "bu bilgi fiyatta var mı?" sorusu her yorumda cevaplanır: olay günü ve sonraki 3 günün göreceli tepkisi, opsiyon ima ettiği hareketle karşılaştırılır. Fiyatlanmış bilgi puanı değiştirmez, yalnız teyit eder.
- **D-Ç8 Görüş değiştirme disiplini:** görüş tek veriyle tersine çevrilmez. Senaryo olasılığı tek günde en çok 5, bir haftada en çok 15 puan oynar (kuyruk senaryosu hariç: kuyruk tetikleyicisi gerçekleşirse sınırsız). Her değişiklik kanıtıyla 05_karar_gunlugu'na yazılır.
- **D-Ç9 Önyargı taraması:** her mesajdan önce dört soru sorulur. Elimizdeki portföyü savunuyor muyum? Son haberin etkisini abartıyor muyum? Herkesin söylediğini mi tekrarlıyorum? Sevdiğim hikâye için veriyi mi zorluyorum? Herhangi birine "evet" ise ilgili sonuç yeniden kurulur.

## 1. Makro derinliği
- **D-M1 Rejim etiketi:** her gün dört eksen ölçülür.
  - Büyüme: işsizlik başvuruları, ISM/PMI, reel satış.
  - Enflasyon: breakeven, çekirdek PCE/TÜFE eğilimi.
  - Finansal koşullar: HY OAS, dolar, 10 yıllık reel faiz.
  - Risk iştahı: VIX vade yapısı, hisse-tahvil korelasyonu.
  - Her eksen için yön ve seviye yazılır, buradan rejim çıkar: "yumuşak iniş / reflasyon / stagflasyon / yavaşlama / likidite şoku". Senaryo olasılıkları rejimle tutarlı olmalı; tutarsızlık "kart" konusudur.
- **D-M2 Piyasa ne fiyatlıyor:** bizim senaryolar piyasanın ima ettiğiyle her gün karşılaştırılır: fed fonları vadelileri, 2 ve 10 yıllık faiz, breakeven, HY OAS, VIX vade yapısı, SPY opsiyonlarının ima ettiği hareket. Ayı senaryomuz piyasanın ima ettiğinden 10 puandan fazla ayrışıyorsa "piyasadan farklıyız" kartı yazılır: neden farklıyız ve hangi veri bizi haklı çıkarır.
- **D-M3 Ayırt edici gösterge listesi:** her senaryonun onu diğerlerinden ayıran 3–5 göstergesi önceden yazılır (20_MAKRO senaryo matrisi yanında). Senaryo olasılıkları yalnız bu göstergelerdeki hareketle güncellenir; gösterge listesi dışındaki haber yalnız "gürültü" ya da "aday gösterge" olur.
- **D-M4 Ölçüm sağlamlığı:** faktör betaları üç pencerede ölçülür (1, 2 ve 3 yıl; haftalık). Bir betanın işareti pencereler arasında değişiyorsa o etkinin ölçüm güveni düşük sayılır ve puanda sıfıra çekilir. Faktörler birbirine çok bağımlıysa (VIF >5) "çoklu bağımlılık" uyarısı verilir ve etkiler ayrı ayrı yorumlanmaz. (kod: `kod/duyarlilik.py`, ilk pazartesi motoru)
- **D-M5 Senaryo matrisinin karnesi:** senaryo olasılıkları aylık Brier skoruyla ölçülür (gerçekleşen 12 aylık hareketin hangi senaryoya en yakın düştüğü). Matris iki ay üst üste "eşit olasılık" varsayımından kötüyse olasılıklar yeniden kurulur.
- **D-M6 Kuyruk taraması:** her hafta düşük olasılıklı ama yüksek etkili 3 risk yazılır (ör. yapay zekâ capex kesintisi, kredi olayı, jeopolitik çip arzı), her biri için erken uyarı göstergesi. Kuyruk senaryosu %4'te sabit kalmaz; erken uyarı yanarsa olasılığı artırılır.

## 2. Sektör derinliği
- **D-S1 Kanıt zinciri:** her sektörün görüş puanı beş halkadan kurulur. Her halka +/0/− ve tek birincil kaynakla yazılır; kaynaksız halka 0 sayılır.
  - Talep: müşteri capex rehberleri, siparişler, birikmiş iş.
  - Arz: kapasite, teslim süreleri, fiyatlama gücü.
  - Marj eğilimi.
  - Değerleme: sektör çarpanının kendi 5 yıllık medyanına göre yeri.
  - Pozisyonlanma: fon sahipliği, rakiplerdeki ağırlık, kısa pozisyon.
- **D-S2 Döngü konumu:** her sektör için döngü evresi yazılır (erken yükseliş / olgun / zirve sinyalleri / düşüş) ve kanıtı belirtilir. Kanıtlar: sipariş/satış oranı, stok günleri, fiyat artışları, kapasite duyuruları. Zirve sinyali veren sektörün görüş puanı en çok 6 olur, ölçümü ne derse desin.
- **D-S3 Sepet temsili:** bir sektörün ölçümü en az 3 hisseye dayanmalı. Daha azsa ölçüm güveni bir kademe düşer. Tek hissenin sepetin %50'sinden fazlasını sürüklediği sektörde "tek hisse sektörü" uyarısı verilir.
- **D-S4 Sektör içi ayrışma:** sektör güçlü ama sektördeki hisselerin yarısından azı 40 haftalık ortalamasının üstündeyse sektör gücü dar sayılır, göreceli güç bileşeni yarıya iner.
- **D-S5 Yayılma zinciri:** bir sektördeki önemli gelişme (ör. hiper ölçekleyici capex rehberi) önceden çizilmiş tedarik zincirine (veri/zincir.csv) göre bağlı sektörlere yayılır. Her halkada etki yönü ve gecikmesi yazılır. Hiçbir sektör yorumu zincirdeki komşusundan bağımsız yapılmaz.
- **D-S6 Değerleme freni:** sektörün çarpanı kendi 5 yıllık dağılımının %90 üstündeyse ve kazanç revizyonları yükselmiyorsa görüş puanından 1 puan düşülür. Çarpan %10 altında ve revizyonlar yükseliyorsa 1 puan eklenir.

## 3. Haber derinliği (25 HABER ile birlikte)
- **D-H1 Kaynak hiyerarşisi:** şirket açıklaması / SEC belgesi / resmi veri > büyük ajans > sektör yayını > X'teki analist > anonim. Puanı değiştiren her haber en az bir birincil kaynakla teyit edilir; teyitsiz haber "aday" olarak kaydedilir, puana girmez.
- **D-H2 Etki yarı ömrü:** haber etkisi sabit 14 gün sonunda birden silinmez, üstel olarak azalır. "Sinyal" haberinin yarı ömrü 7 gün, "rejim" haberininki 21 gün. (kod: faktor.py HAB hesabı, sonraki motor oturumunda)
- **D-H3 Sürprizin büyüklüğü:** haber "beklentiye göre" ölçülür: konsensüs, önceki rehber, piyasanın ima ettiği. Beklentiye uyan "iyi" haber nötrdür.
- **D-H4 Çelişen haberler:** aynı sektörde aynı hafta zıt yönlü iki güçlü haber varsa ikisi de yarım sayılır ve "çelişki kartı" yazılır: hangisi daha birincil, hangisi daha yeni, hangisinin parası daha büyük.
- **D-H5 Haber-fiyat uyumsuzluğu:** iyi habere rağmen 3 gün içinde göreceli olarak düşen hisse ya da sektör kayda geçer. Üç uyumsuzluk birikirse pozisyonlanma doygunluğu düşünülür ve haber bileşeni o sektörde yarıya iner.

## 4. Rakip güveni derinliği (70 §13, §17 ile birlikte)
- **D-G1 Okuma doğrulaması:** görüntüden okunan her portföyde ağırlıklar toplamı %100 ± 2 olmalı (dolar bakiyeli portföyde toplam bakiye tutmalı). Ticker eşlemesi kontrol edilir. Okunamayan ya da belirsiz satır "belirsiz" işaretlenir ve %50 sayılır. Toplam tutmuyorsa portföy düzeltilene kadar 0,75 sayılır.
- **D-G2 Güvenin yönü önemlidir:** yeni eklenen ya da artırılan pozisyon, aynı büyüklükteki eski pozisyondan daha güçlü sinyaldir (×1,15). Azaltılan pozisyon ×0,85 sayılır. Tamamen çıkarılan hisse için ayrıca "rakip çıktı" notu düşülür. (yaris.py zinciri ikinci görüntüden itibaren)
- **D-G3 Rakip profili:** her rakip için yoğunlaşma (ilk 5'in payı), hisse sayısı ve sektör dağılımı kaydedilir. Çok dağınık portföydeki %5'lik pozisyon, yoğun portföydeki %5'ten daha güçlü inanç sayılır. Bu, "en büyük pozisyona oran" ölçüsüyle zaten yakalanıyor; çelişki çıkarsa not düşülür.
- **D-G4 Rakip isabeti:** 20 işlem gününden sonra her rakibin hisse seçim isabeti ölçülür (tuttuğu hisselerin SPY'ye göre getirisi). İsabetli rakibin güveni ×1,25, isabetsizinki ×0,75 sayılır (B4; Enes onayıyla açılır).
- **D-G5 Kopya sürü riski:** rakiplerin büyük kısmı aynı küçük hisse grubunda yoğunlaşmışsa (örtüşme >%50) bu grup "sürü" sayılır. İlk 2 hedefi için yalnız sürüyü kopyalamak yetmez; aktif pay (farklılaştırıcı hisseler) ayrıca raporlanır (75 YARIŞ).

## 5. Göreceli güç derinliği
- **D-R1 Betadan arındırma:** yükselen piyasada yüksek betalı her hisse güçlü görünür. Bu yüzden göreceli güç iki ölçünün ortalamasıdır:
  - Ham fazla getiri (SPY'ye göre).
  - Hissenin kendi piyasa ve yarı iletken betası düşüldükten sonra kalan getiri.
  - (kod: faktor.py, 17.12'den itibaren)
- **D-R2 Çoklu pencere:** 4, 13 ve 26 hafta birlikte okunur. 26 haftada güçlü ama 4 haftada sert zayıf hisse "dönüş riski", 26 haftada zayıf ama 4 ve 13 haftada güçlü hisse "erken dönüş" etiketi alır. İkisi de mesajda yazılır.
- **D-R3 Aşırı uzama:** 4 haftada SPY'yi %40'tan fazla geçen hissenin ortak güç bonusu yarıya iner ve "geri çekilme riski" yazılır. (kod: faktor.py)
- **D-R4 Bilanço sıçraması:** göreceli gücün yarısından fazlası tek bir bilanço günündeki fiyat boşluğundan geliyorsa bu ayrıca yazılır. Boşluk sonraki 10 günde korunduysa güç gerçek, kapandıysa zayıf sayılır.
- **D-R5 Piyasa genişliği:** havuzun yüzde kaçının 40 haftalık ortalamasının üstünde olduğu her gün izlenir (B13). Dar piyasada (%30 altı) güç taşıyan az sayıda hisseye yoğunlaşma riski mesajda belirtilir.

## 6. Harman ve puan derinliği
- **D-P1 Çelişki matrisi:** bileşenler çeliştiğinde ne yapılacağı önceden tanımlıdır.
  - **Güven yüksek, makro düşük:** rakipler makro dışında bir şey görüyor olabilir. Bir sonraki sektör oturumunda "rakip ne görüyor?" kartı yazılır; kart yazılana kadar puan değişmez.
  - **Makro yüksek, güç düşük:** fiyat henüz katılmıyor. Ya erken giriş fırsatı ya da makro modeli yanlış. 4 hafta içinde göreceli güç 5'i geçmezse makro ölçümünün güveni bir kademe düşer.
  - **Güç yüksek, makro ve güven düşük:** momentum tek başına. Ağırlık en çok %3–5 (tamamlayıcı).
  - **Hepsi yüksek:** çekirdek adayı. Yine de ayıda kayıp ve değerleme kontrol edilir.
  - **Hepsi düşük:** havuzda kalır, portföye girmez. Üç ay üst üste böyleyse havuzdan çıkarılması Enes'e önerilir.
- **D-P2 Ağırlık duyarlılığı:** bileşen ağırlıkları ±0,10 oynatılınca (güven 0,25–0,45, güç 0,10–0,30) her hissenin ilk 10'da kalma oranı ölçülür. %80 ve üstü "sağlam", altı "kırılgan" etiketi alır ve her iki etiket de rol/avantaj/dezavantaj satırına yazılır. Kırılgan bir hisseye çekirdek ağırlık (≥%15) verilmeden önce gerekçe yazılır. (kod: faktor.py, 17.12'den itibaren)
- **D-P3 Belirsizlik bandı:** iki hissenin puan farkı 0,3'ten küçükse sıralamaları eşit sayılır ve "aradaki fark ölçüm gürültüsü içinde" denir. Sıra değişikliği ancak fark 0,3'ü geçince haber sayılır.
- **D-P4 Puan değişiminin nedeni:** bir hissenin puanı bir günde 0,5'ten fazla oynarsa hangi bileşenin oynattığı yazılır (DEĞİŞENLER satırı). Nedensiz büyük değişim veri hatası şüphesidir; veri kontrolü yapılmadan mesaja girmez.

## 7. Portföy kurgusu derinliği
- **D-K1 Korelasyon kontrolü:** kurgu bittikten sonra portföyün son 1 yıllık günlük getirisiyle ortalama ikili korelasyonu ölçülür. En büyük 3 pozisyonun aynı faktöre (ör. yarı iletken fazlası) birlikte maruziyeti %50'yi geçiyorsa "gizli yoğunlaşma" uyarısı verilir (80 §7).
- **D-K2 Tarihî stres tekrarı:** her basamak gerçek tarihî dönemlerde, hisselerin o dönemdeki gerçek getirileriyle sınanır.
  - 2022 faiz şoku (Ocak–Ekim 2022).
  - 2025 başı yapay zekâ satışı.
  - En kötü 20 günlük SPY dönemi.
  - Veri yetmeyen hisse için faktör modeli kullanılır ve bu belirtilir. (kod: kurgu.py, sonraki motor oturumunda)
- **D-K3 Kurgu kararlılığı:** puanlara küçük gürültü (±0,3) eklenip kurgu 50 kez çözülür. Ağırlığı en çok oynayan hisse "kararsız ağırlık" etiketi alır ve kararsız hissenin ağırlığı mesajda aralıkla yazılır (ör. %8–14).
- **D-K4 Gürültüye göre işlem yapma:** gerçek portföy için "ben olsam" değişikliği, ancak beklenen fark (harman farkı × ağırlık farkı) belirsizlik bandını geçiyorsa önerilir. Bir pozisyonda %3'ten küçük ayar önerilmez; günlük küçük oynamalar gürültüdür.
- **D-K5 Yarış bağlantısı:** her basamak için ilk 2 olasılığı iki varsayımla hesaplanır: bizim beklentimizle (`--beklenti`) ve sıfır beklentiyle (`--drift0`). Arada büyük fark varsa sonuç görüşümüze bağımlıdır ve bu açıkça yazılır.

## 8. Doğrulama ve öğrenme (80 ÖLÇÜM ile birlikte)
- **D-D1 Tahmin defteri:** her gün ilk 10 hisse, sektör sıralaması, merdiven ve senaryo olasılıkları kaydedilir (veri/uyum_gecmis.csv, kurgu_gunluk.json).
- **D-D2 İsabet ölçümü:** her bileşen için sonraki 1, 4 ve 13 haftalık göreceli getiriyle sıra korelasyonu (bilgi katsayısı) ölçülür. Ayrıca ilk 10'un alt 10'u geçme oranı ve merdivenin gerçekleşen yarış sırası tutulur.
- **D-D3 Kural değiştirme eşiği:** bir ağırlık ya da eşik, en az 8 haftalık veri ve tutarlı bir sonuç olmadan değiştirilmez. Bir ayda en çok bir değişiklik yapılır, değişiklik Enes onayıyla olur. Değişiklik önceden ayrılmış son 4 haftada da test edilir; yalnız geçmişe uyan ayar kabul edilmez.
- **D-D4 Hata kök nedeni:** büyük ıskada (ilk 10'daki hisse 4 haftada SPY'nin %15 altına düşerse, ya da yarışta 2 sıra düşersek) kök neden kartı yazılır. Neden veri mi, model mi, muhakeme mi, şans mı? Şans dışındaki her neden bir kurala ya da koda bağlanır.
- **D-D5 Kalibrasyon:** "%70 olası" dediğimiz şeylerin gerçekleşme oranı tutulur. 20 tahmin birikince kalibrasyon tablosu çıkarılır. Sürekli fazla emin çıkıyorsak tüm olasılıklar %50'ye doğru çekilir.

## 9. Veri kalitesi
- **D-V1:** her çalıştırmada eksik fiyat, bayat fiyat (son işlem günü değil), bölünme/temettü sıçraması (tek günde ±%40 ve hacim normal) ve aykırı değer taranır. Şüpheli veriyle hesaplanan puan "veri şüpheli" etiketi alır ve portföye girmez.
- **D-V2:** dış kaynak düşerse (Yahoo, FRED, SEC) son geçerli veri kullanılır ve tarihi yazılır. 3 iş gününden eski veriyle merdiven kurulmaz.
- **D-V3:** ABD dışı hisselerde hafta damgası ve kur etkisi kontrol edilir; dolar bazlı getiri kullanılır.

## 10. Uygulama sırası ve kredi
- 17.12'de koda geçenler: D-R1, D-R3, D-P2 (faktor.py) ve kırılgan/sağlam/uzama etiketleri (kurgu.py açıklamaları).
- Sıradaki motor oturumları: D-M4 (duyarlilik.py), D-H2 (üstel çürüme), D-K2 (stres tekrarı), D-K3 (kararlılık), D-G2 (güvenin yönü), D-M2 (piyasa fiyatlaması tablosu).
- Ajanla yapılanlar (sektör/makro oturumu): D-S1, D-S2, D-S6, D-H1, D-H4, D-M6. Her oturum yalnız ilgili bölümü okur; bu dosyanın tamamı ajana verilmez.
