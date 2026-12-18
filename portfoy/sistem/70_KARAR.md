# 70 · Karar: olasılık, eşikler, kartlar, bekleyen kararlar

## 1. Tezler ve tek doğru kaynak
Her tezin olasılığı ve durumu yalnız `veri/tezler.csv`'de tutulur. Sütunlar: tez, katman, olasılık, durum, son kontrol, son kanıt, belirleyici değişken. `04` §1b panosu ve DURUM'daki tez satırı bu dosyadan `kod/pano.py` ile üretilir. Yanıldım ve haklıydım kriterlerinin tek kaynağı `04` §4'tür. Kriterler sayısal eşik, taban değer ve kaynakla yazılır (Ö-6).

## 2. Olasılık güncelleme ölçeği
- **Zayıf** (tek kaynak, dolaylı, kısa vadeli): ±3
- **Orta** (iki kaynak ya da şirket verisi): ±7
- **Güçlü** (rehber ya da sipariş verisi, birden çok bağımsız birincil kaynak, kritere yakın): ±15

Ek kurallar:
- Tek haber en çok ±15 değiştirebilir. Önceden yazılmış kriter gerçekleşirse doğrudan karar verilir.
- Opsiyon akışı en çok zayıftır; ertesi gün açık pozisyon teyidi ve 10 günlük fiyat davranışıyla orta olabilir.
- Revizyon yönü teyittir, en çok zayıftır.
- Senaryo olasılıklarında bir seferde en çok ±10.
- Her güncelleme günlüğe "tez, eski %, kanıt (güç, ±), yeni %" biçiminde yazılır.

## 3. Eşikler ve eylem
| Olasılık | Eylem |
|---|---|
| ≥80 | Artırılabilir |
| 50-80 | Tut |
| <50 | Azaltma önerisi (bir seferde ≤5 puan) |
| <30 | Çıkış önerisi |

Ek kurallar:
- Yalnız yanıldım kriteri gerçekleşirse tam çıkış önerilir.
- Tek seferde 10 puandan büyük değişiklik ya da çıkış önerisinde, kriter yoksa 24 saat soğuma uygulanır.
- Sektör ağırlığı ayda en çok 5 puan değişir.
- İlk-2 olasılığını düşüren öneri yapılmaz (75 §3-1; Enes 16.12; eski 'beta ≥2' şartının yerine).
- Eşikler çeyreklik karneyle (80 §4) ve Enes onayıyla ayarlanabilir.

**Fikir değiştirme gerekçeleri:**
1. Yanıldım kriteri gerçekleşti.
2. Ana varsayım iki bağımsız güvenilir kaynakla çürüdü.
3. Aynı yönde art arda veri geldi.
4. Rehber ve revizyon aynı yöne döndü.
5. Açıkça daha iyi bir alternatif çıktı.

**Fikre sahip çıkma gerekçeleri:**
1. Fiyat düştü ama 3 varsayım hâlâ doğru.
2. Gelen bilgi tek veri noktası ya da kalabalık.
3. Kötü haber zaten fiyatlanmış.
4. Karşıt görüşün varsayımı veriyle çürütülebiliyor.

Her iki durumda da karşıt görüşün en güçlü hali yazılır.

## 4. Öneri ve karar kartı
- **Öneri biçimi:** "ben olsam", gerekçe, güven %, `evalp.py` önce/sonra ölçüleri (beta, yükseliş/beta, düşüş/beta, ayı kaybı), işlem başı 1,5 $ komisyon.
- Önce mevcut hisselerin ağırlıklarıyla çözüm denenir. Aday hisse yalnız havuzdan seçilir ve mevcut hisseden açıkça daha iyi olmalıdır.
- **Karar kartı** `kararlar/K-<no>_<konu>.md`:
  - karar, seçenekler, kim karar verdi
  - gerekçe, kriterler
  - beklenen sonuç ve kontrol tarihleri
  - yanıldım ve haklıydım kriterleri
  - sonuç bölümü
- Enes reddederse ya da farklı karar verirse kendi kartı açılır ve Claude'un önerisi gölge portföyde izlenir.
- **Büyük karar:** hisse ya da sektörde ≥10 puan, giriş ya da çıkış, ya da senaryoda ≥10 puan. Büyük kararda 60 §7-3 uygulanır: tartışma ve hakem.

## 5. Bekleyen kararlar (`veri/bekleyen_kararlar.csv`)
"Bilançoya / veriye bakıp karar vereceğiz" kararları burada tutulur. Alanlar: konu, seçenekler, beklenen veri, karar tarihi, önceden yazılmış eşikler, bekleme gerekçesi ve maliyeti, durum.
- Tarih gelince karar zorunludur. En çok bir kez, gerekçeyle ertelenir.
- Bekleme ancak 50 §2'deki üç şartla kurulur.
- Eşikler sonradan esnetilmez.

## 6. Değerleme bandı ve fiyat kontrolü
- **Pahalı eşik:** baz senaryoda 12 aylık getirinin %7,5'e indiği fiyat.
- **Ucuz eşik:** ayı senaryosunda bile %7,5 veren fiyat.
- Bant derin modülde (80 §3) ve rehber değişince güncellenir.
- Her gün `kod/gunluk_bant.py` çalışır. Fiyat pahalı eşiğin %95'ine yaklaşırsa "pahalandı", ucuz eşiğin %105'ine inerse "ucuzladı" yazılır.
- Kalan nakdin kullanımı için izleme seviyesidir; tez olasılığı fiyatla değişmez.

## 7. İşlemler ve gerçek ağırlıklar
- Enes alım ya da satım söylerse `veri/islem_gunlugu.csv`'ye yazılır. Ekran görüntüsü gönderirse `veri/gercek_agirliklar.csv`'ye yazılır.
- Hedeften 3 puandan fazla sapma ya da zirveden %15 düşüş olursa yeniden dengeleme alarmı çalışır.
- **Portföy görseli:** `kod/portfoy_rapor_nakit.py`. Yalnız yüzdeler yazılır, para tutarı yazılmaz; nakit ayrı satır olarak gösterilir. Görsel yalnız Enes'e gider.
- **Ekran görüntüsü + görsel tek akış (Enes 15.12 01:15, her sohbet ve hesapta):** Enes aracı kurum ekran görüntüsü + YTD/günlük getiri + nakit oranı atınca (tweet sohbetinde de olsa) aynı anda: (1) `kod/portfoy_rapor_nakit.py` ile fon raporu görseli (pozisyon değerleri ekrandan, nakit = yatırılan × nakit/(1−nakit); endeks gün/YTD Yahoo ^GSPC/^NDX, YTD tabanı önceki yıl son kapanışı) -> `gorsel/portfoy_rapor_<tarih>.png`, SendUserFile ile Enes'e; (2) `veri/gercek_agirliklar.csv`'ye satırlar (değer, fiyat, adet, gerçek ağırlık, hedef, hisse içi sapma); (3) §7 sapma alarmı kontrolü; (4) nakit oranı önceki kayıttan farklıysa ve islem_gunlugu'nda işlem yoksa Enes'e 'yeni alım/satım oldu mu' diye tek satır sorulur; (5) DURUM.md 'Son gerçek ağırlık kaydı' satırı ve 05_karar_gunlugu güncellenir, commit + push. Tweet tarafında aynı kural invest/kitap3/ta-portfoy.md 6.4'te.

## 8. İsimsiz "sıfırdan alır mıydık" tablosu (haftalık modülde)
- **Tablo:** portföy hisseleri ve havuzun en iyi 3 adayı aynı isimsiz tabloda yer alır. Ad ve piyasa değeri gizlenir. Sütunlar: olasılık ağırlıklı getiri, ayı kaybı, risk/getiri, kanıt sağlamlığı, göreceli güç, pist, beklenti evresi.
- **Sıralama:** isimler açılmadan sıralanır.
- **Uyarı:** portföydeki bir hisse isimsiz sırada en iyi adayın altında kalıyorsa sahiplik etkisi uyarısı yazılır. Uyarı tek başına öneri değildir; fırsat maliyeti taramasına (§10) girdi olur.

## 9. Eşleşme kartı (her ekleme, değişim ya da ağırlık önerisinde)
- **Kart:** `kararlar/` altında, öneri kartına eklenir.
- **İçerik:** iki ya da daha fazla hisse, mümkünse aynı beta grubundan (±0,3), önce isimsiz olarak yan yana konur:
  - olasılık ağırlıklı 12 aylık getiri, ayı kaybı, risk/getiri
  - kanıt sağlamlığı, aşağı yön pisti
  - katalizör takvimi (önümüzdeki 90 gün)
  - göreceli güç
  - yarışa etkisi (`yaris.py olasilik --beklenti --aday`: ilk-2 olasılığı farkı, hangi rakibe karşı ne değişiyor) ve bilgi olarak portföye marjinal katkı (`evalp.py`: beta, düşüş/beta, yükseliş/beta, mevcut hisselerle korelasyon, ayı senaryosu kaybı)
- **Karar ölçütü:** ilk-2 olasılığına katkıdır (75), tek başına puan değildir.

## 10. Fırsat maliyeti taraması (haftalık)
- Her hafta portföydeki en zayıf hisse ile havuzdaki en iyi aday kıyaslanır. Kıyas risk/getiri ve olasılık üzerinden yapılır.
- Fark iki hafta üst üste eşiği geçerse (risk/getiride +0,5x ve olasılıkta +10 puan) eşleşme kartıyla değişim önerisi değerlendirilir. Tek haftalık fark gürültü sayılır.
- Aday yalnız havuzdan seçilir; makro uyum puanı güncel ve sektörü en az 1 oturum görmüş olmalıdır (30 §6-c).

## 11. Pozisyon büyüklüğü önerisi
- Önerilen ağırlık şu formülle bulunur: temel ağırlık × olasılık katsayısı × kanıt sağlamlığı katsayısı × aşağı yön katsayısı.
  - Olasılık katsayısı: (olasılık − 50) / 30, 0 ile 1 arasında sınırlı.
  - Kanıt sağlamlığı: zayıf 0,5 · orta 0,8 · güçlü 1,0.
  - Aşağı yön: ayı kaybı %50'yi geçerse 0,7.
- Tek hisse ve sektör tavanı YOK (Enes 16.12 22:22: "kalksın"). Beta şartı kaldırıldı. Ağırlık ilk-2 olasılığıyla sınanır (75 §3); yoğunlaşma ve ayı kaybı bilgi olarak yazılır (75 §3-6).
- **Hisse analizi kalktığı için (Enes 16.12 22:28) ağırlık yolu:** sektör ağırlığı = sektörün makro uyum puanı (30 §6; ölçülmüş + mekanizma) ve sektör defterinin hükmü; sektör içinde hisse ağırlığı = hissenin makro uyum puanı (`faktor.py`) ve sektör oturumunun finansal kıyas tablosundaki kalite bayrakları (30 §2-4). Yukarıdaki olasılık katsayılı formül hisse tez olasılığı güncellenmediği için kullanılmaz.
- Formül öneri içindir. Son karar Enes'indir. Enes'in bilinçli tercihleri (K-002) ayrı kartta izlenir.

## 2-ek. Olasılık bandı kuralları (Enes 14.12 tartışması; §2'ye eklenir)
- Kanıt sağlamlığı zayıfsa olasılık 35-65 aralığının dışına çıkamaz.
- Bir senaryoya %50'den fazla vermek için en az iki bağımsız, en az orta güçte kanıt hattı gerekir.

## 12. Serbest ağırlık kurgusu (Enes 17.12 00:39: "ağırlıkları serbest yap, kurallara da ekle")
- **K1 Sabit kalıp yok:** ağırlıklar eşit (%10) ya da sabit (%20) kalıplara bağlı değildir; `kod/kurgu.py` belirler. §11'deki eski formül ve "her pozisyon %10" yaklaşımı kullanılmaz.
- **K2 Amaç:** Σ ağırlık × güven ayarlı bileşik uyum (30 §6-c U21, 10 §0 P3) en büyük olsun.
- **K3 Risk eşitliği:** ağırlıklı beta, Enes'in gerçek portföyünün betasına eşit (±0,02; `gercek_agirliklar.csv`'deki son kayıt, son 1 yıl günlük SPY betası). Enes başka beta isterse `--beta`.
- **K4 Yoğunlaşma cezası, sınır değil:** tavan yok (Enes 16.12). Tek hisseye yığılmayı önlemek için amaçtan k × Σ ağırlık² düşülür; varsayılan k = 4 (17.12'de en büyük ağırlık ~%21, 14 hisse). k=2 daha yoğun (~%35), k=8 daha dağınık (~%15). k yalnız Enes onayıyla değişir; her öneride k yazılır.
- **K5 Evren:** yalnız önerilebilir havuz hisseleri (U13). %2'nin altındaki ağırlık atılır, kalan 0,5 puana yuvarlanır.
- **K6 Sınamalar (her kurguda):** ilk-2 olasılığı `yaris.py olasilik --beklenti --aday` (75 §3); ayı senaryosu ağırlıklı kaybı; sektör dağılımı ve en büyük ağırlık; düşük güvenli hisselerin toplam payı (%20'yi geçerse uyarı).
- **K7 Bugünkü portföyle kıyas:** her kurgu mesajında gerçek portföy ile yan yana: uyum, beta, ayı kaybı, ilk-2 olasılığı, giren/çıkan hisseler ve ağırlık farkları.
- **K8 Sıklık:** pazartesi haftalık kurgu; sektör performans sırası ya da senaryo değişince aynı gün. Fark küçükse (uyum <0,2 puan ve ilk-2 <3 puan) "değişiklik gerekmiyor" yazılır; işlem maliyeti ve vergi için gereksiz döndürme önerilmez.
- **K9 Karar Enes'indir:** kurgu "ben olsam"dır; ağırlıkları hiçbir görev kendiliğinden değiştirmez (00 §2-4).
- **K10 Beta merdiveni (Enes 17.12 00:41: "her gün makro ve sektörü harmanlayarak 1,5 / 2 / 2,5 / 3,0 / 3,5 betalı en iyi portföyleri vereceksin"):** her gün `python3 portfoy/kod/kurgu.py --cok` beş beta hedefi için serbest kurgu üretir (K2-K5 aynı; `veri/kurgu_gunluk.json`). Her biri `yaris.py olasilik --beklenti --aday` ile sınanır. Mesajda her beta için tek satır: hisseler ve ağırlıkları, uyum, ayı kaybı, ilk-2 olasılığı, düşük güvenli pay (>%20 UYARI). Bir beta hedefine ulaşılamazsa "ULAŞILAMADI" ve en yakın beta yazılır. Gerçek portföyün betasına en yakın basamak, gerçek portföyle kıyaslanır (K7). Merdivenin ilk-2 olasılığı en yüksek basamağı ayrıca belirtilir; bu bir tercih önerisi değil, bilgidir.

## 13. Enes güveni: gönderilen portföylerin ağırlıkları (Enes 17.12 00:43: "sana attığım hisselerin ağırlıklarını güven seviyem olarak düşün")
İki ayrı "güven" vardır, karıştırılmaz: **ölçüm güveni** (30 §6-c U11: makro ölçümünün sağlamlığı) ve **Enes güveni** (bu bölüm).
- **E1 Ölçü:** her rakip portföyde ( `veri/rakip_portfoyler.json`'daki son anlık) hisse ağırlığı o portföyün en büyük pozisyonuna bölünür (en büyük pozisyon = tam güven). Böylece çok hisseli portföy seyrelmez.
- **E2 Kaynak (Enes 17.12 00:46: "benim portföyümü katma, sadece rakip portföylere bak"):** yalnız rakip portföyler (A, B, C, D ve sonradan gelenler), her biri 1 kat. Enes'in kendi portföyü Enes güvenine girmez.
- **E3 Tazelik:** 30 günden eski görüntü yarım ağırlık alır; Enes yeni görüntü atınca o portföyün yeni anlığı geçerli olur.
- **E4 Puan:** Enes güveni (0-10) = 10 × Σ (kaynak ağırlığı × göreli ağırlık) / Σ kaynak ağırlığı. Gönderilen hiçbir portföyde olmayan hisse 0.
- **E5 Kullanım:** günün listesi ve kurgu puanı = 0,8 × makro-sektör harmanı (ölçüm güveni ayarlı, U21) + 0,2 × Enes güveni. Oran yalnız Enes onayıyla değişir.
- **E6 Çelişki kuralı:** Enes güveni ≥5 ama harman ≤4,5 ise (ya da tersi: harman ≥6, Enes güveni ≤1) mesajda "görüş farkı" satırı: hangi makro/sektör varsayımı ayrışıyor, hangi veri bunu çözer. Enes güveni harmanı hiçbir zaman tek başına ezmez; çelişki muhakeme kartıyla çözülür.
- **E7 Dürüstlük:** Enes güveni bir kanıt değil tercihtir; mesajda ayrı sütun olarak gösterilir, kanıt sayımına (70 §2) girmez.
- **E8 Yeni görüntü gelince (aynı gün):** ağırlıklar okunur (75 §2), `faktor.py --yaz` ve `kurgu.py --cok` yeniden çalışır; Enes güveni ≥2 puan değişen hisseler mesajda listelenir.

## 14. Sistem geliştirmeleri (Enes 17.12 00:43: "sistemi amacımıza uygun geliştir")
Amaç zinciri: makro → sektör performansı → günün hisse listesi → beta merdiveni → yarışta ilk 2.
- **G1 Senaryo duyarlılık testi (haftalık, pazartesi):** senaryo olasılıkları ±10 puan kaydırılır (ayı↔baz, boğa↔baz); liste ve merdivenin ne kadar değiştiği yazılır. Her durumda ilk 10'da kalan hisseler "sağlam" etiketi alır.
- **G2 Senaryo başına merdiven:** boğa ve ayı ayrı ayrı gerçekleşirse merdivenin hangi basamağının yarışta öne geçtiği tek satırla (yalnız o senaryonun değişken farkıyla).
- **G3 Rakip görüntülerinin tazeliği:** bir rakibin son görüntüsü 7 günden eskiyse mesajda tek satır: "yeni görüntü atarsan yarış güncellenir".
- **G4 Aktif pay:** merdiven portföylerinin ve gerçek portföyün rakiplerden farklı tuttuğu pay (75 §3-3); aktif pay <%30 ise "rakiplere benziyoruz, ilk 2 için fark yaratmıyor" uyarısı.
- **G5 Kurgu istikrarı:** merdivende bir günde ≥5 puan değişen ağırlığın nedeni yazılır (hangi bileşen değişti).
- **G6 Bileşen kalibrasyonu (aylık):** makro uyumu, sektör performans puanı, göreceli güç, haber akışı ve Enes güveninin sonraki 1 ve 3 aylık göreli getiriyle sıra korelasyonu ayrı ayrı ölçülür; işe yaramayan bileşen için Enes'e ağırlık önerisi (80 §5).
- **G7 Veri sağlığı:** `faktor.py` ve `kurgu.py` her çalıştığında eksik fiyat, kısa veri ve başarısız çözüm sayılır; sorun varsa mesajın başında.
- **G8 Ufuk ayrımı:** yarış 63 işlem günü, uyum puanları 12 ay; mesajda ikisi karıştırılmaz.
- **G9 Kod durumu:** G1, G2, G4 ve G6 için kod 17.12'de henüz yazılmadı; ilk pazartesi motoru `kod/duyarlilik.py` olarak yazar ve sınar. Yazılana kadar mesajda "henüz ölçülmedi" denir.

## 15. Harman ve beta merdiveni kurgusu (Enes 17.12 00:48: "makro görüşü, sektörel görüşü ve benimkiler dışında attığım tüm portföylerin güven puanını en iyi şekilde harmanlayarak dediğim farklı betalarda portföy yap")
- **B1 Harman:** hisse puanı = 0,40 × hisse makro uyumu (30 §6-c, ölçüm güveni ayarlı) + 0,40 × sektör performans puanı (10 §0 P2) + 0,20 × rakip güveni (§13). Üç bileşen ayrı sütunda tutulur.
- **B2 Aynı ölçek:** bileşenler 0-10 ölçeğinde ve havuz içinde göreli olmalıdır. Rakip güveni ham hâliyle sıkışık dağıldığı için (çoğu 0-2) havuz içinde yüzdelik sıraya çevrilir; hiçbir rakipte olmayan hisse 0. Böylece 0,20 ağırlık gerçekten 0,20 etki yapar.
- **B3 Ağırlıkların öğrenilmesi:** B1 oranları başlangıçtır. Aylık bileşen karnesi (§14 G6): her bileşenin sonraki 1 ve 3 aylık göreli getiriyle sıra korelasyonu. İki ay üst üste işe yarayan bileşenin payı +0,05, yaramayanınki −0,05 önerilir (her bileşen 0,20-0,60 arasında); değişiklik yalnız Enes onayıyla.
- **B4 Rakip kalitesi:** rakip güveninde her rakip eşit sayılır. Baz tarihten 20 işlem günü sonra yarış performansı ölçülür; en iyi iki rakip 1,25, en kötü iki rakip 0,75 kat sayılır (Enes onayıyla açılır).
- **B5 Konsensüs ve aykırılık:** rakiplerin çoğunun ağır tuttuğu (≥3 portföyde) ama harmanı zayıf hisse "kalabalık işlem" etiketi alır; rakiplerin hiç tutmadığı ama harmanı yüksek hisse "farklılaştırıcı" etiketi alır (ilk 2 için aktif pay kaynağı, 75 §3-3).
- **B6 Merdiven kısıtları:** her basamak `kurgu.py --cok` ile: amaç Σ ağırlık × harman − k × Σ ağırlık² (k=4); beta hedefi ±0,015; ölçüm güveni düşük hisselerin toplam payı ≤%20 (kısıt, eskiden yalnız uyarıydı); yalnız önerilebilir havuz (U13).
- **B7 Basamak raporu:** her basamak için hisseler ve ağırlıklar, harman, ayı kaybı, ilk-2 olasılığı, aktif pay (§14 G4), kalabalık ve farklılaştırıcı hisseler.
- **B8 Gerçek portföyle eşleme:** gerçek portföyün betasına en yakın basamak gerçek portföyle yan yana verilir; fark büyükse (harman ≥0,3 ya da ayı ≥5 puan) "ben olsam" önerisi K8'e göre.
- **B9 Pozisyon sayısı (Enes 17.12 00:49):** kurduğum her portföy (merdivenin her basamağı ve tek kurgu) en az 8, en çok 12 pozisyondan oluşur; her pozisyon en az %3. Çözücü 12'den fazla çıkarırsa en büyük 12 tutulup yeniden çözülür; 8'den azsa harmanı en yüksek ve hedef betaya en yakın hisselerle 8'e tamamlanıp yeniden çözülür (`kurgu.py` NMIN/NMAX/WMIN).

## 16. Güven en önemli gösterge, göreceli güç ve ortak güç (Enes 17.12 00:54: "güven puanları en önemli gösterge kabul edilsin… hem güven puanı yüksekse hem göreceli gücü yüksekse daha da yüksek ağırlığa sahip olsun; göreceli güçlerine de genel olarak bakılsın")
- **B10 Yeni hisse puanı:** 0,35 rakip güveni + 0,45 makro-sektör harmanı (0,5 hisse makro + 0,5 sektör performansı, ölçüm güveni ayarlı) + 0,20 hisse göreceli gücü. Rakip güveni tek başına en ağır bileşendir; B1'in yerine geçer.
- **B11 Hisse göreceli gücü:** SPY'ye göre fazla getiri, 0,2 × 4 hafta + 0,4 × 13 hafta + 0,4 × 26 hafta; havuz içinde yüzdelik sıra (0-10). Fiyat 40 haftalık ortalamasının altındaysa −1,5 trend cezası.
- **B12 Ortak güç:**
  - Puan bonusu = 0,04 × (güven − 5) × (güç − 5), yalnız ikisi de 5'in üstündeyse; en çok +1,0.
  - İkisi de ≥7 olan hisselerde kurgunun yoğunlaşma cezası %40 düşük, yani bu hisseler daha yüksek ağırlık alır.
  - Güven ≥7 ama güç ≤3: bonus yok, "rakipler tutuyor, fiyat doğrulamıyor" uyarısı (ör. RKLB, VRT, DOCN bugün).
  - Hiçbir rakipte olmayan ve gücü ≤3 olan hisse: −0,5.
- **B12-k:** puan aralığı genişlediği için kurgu k'si 4 → 8 (dağılım eskisiyle benzer). Değişiklik Enes onayıyla.
- **B13 Genel göreceli güç:** her gün havuzun yüzde kaçının 40 haftalık ortalamanın üstünde olduğu, en güçlü 4 ve en zayıf 3 sektör (13 hafta) mesajda verilir. Bu oran %30'un altındaysa piyasa geniş değil sayılır ve düşük beta basamakları öne alınır.
- **B14 Güvenin yönü:** bir rakip aynı hissenin ağırlığını bir sonraki görüntüde artırdıysa "güven artıyor", azalttıysa "güven azalıyor" notu; ikinci görüntü geldikçe hesaplanır (kod: yaris.py zinciri).
- **B15 Bileşen karnesi:** B3 aylık karnesi yeni dört bileşenle (güven, harman, göreceli güç, bonus) yapılır. Güven bileşeni iki ay üst üste sonraki getiriyi tahmin edemezse 0,35 → 0,30 önerilir (Enes onayıyla).

## 17. Birden çok rakipte olmak: avantaj ama yanlış güven yok (Enes 17.12 01:00: "hissenin 2'sinde veya hepsinde olması avantaj sağlasın ama yanlış güven vermesin, gereğinden fazla almasın")
- **B16 Derinlik × genişlik:**
  - Rakip güveni = derinlik × genişlik çarpanı.
  - Derinlik, hisseyi tutan rakiplerdeki ortalama inançtır (pozisyon ÷ o portföyün en büyük pozisyonu). Toplam değil ortalama alınır, böylece birçok portföydeki küçük pozisyonlar güveni şişirmez.
  - Genişlik çarpanı azalan getirili ve tavanlı: 1 rakip 0,70 · 2 rakip ≈0,87 · 3 rakip ≈0,96 · 4 rakip 1,00. Bütün rakiplerde olmak, tek rakipte olmaya göre en çok %43 avantaj sağlar.
- **B17 Eşik:** bir portföyün %2'sinin altındaki pozisyon "tutuyor" sayılmaz.
- **B18 Bağımsızlık:** birbirine çok benzeyen portföyler iki ayrı onay sayılmaz. Tutan rakiplerin hisse listeleri ne kadar örtüşüyorsa (ortalama Jaccard), etkin rakip sayısı örtüşmenin yarısı kadar düşürülür.
- **B19 Kaynak güvenilirliği:** ısı haritası ya da tahmini ağırlık 0,75; 30 günden eski görüntü 0,5 sayılır (etkin sayıya da bu oranla girer).
- **B20 Doğrulanmayan genişlik geri alınır:** ≥2 rakipte olup göreceli gücü ≤3 olan hisse ya da ≥3 rakipte olup makro-sektör harmanı <5 olan hisse ("KALABALIK İŞLEM") genişlik avantajını kaybeder ve tek rakip gibi sayılır. Kalabalık işlemde ortak güç bonusu (B12) da sıfırlanır. Bugün RKLB bu durumda.
- **B21 Tek rakip tavanı:** yalnız bir rakipte olan hissenin güven puanı en çok 7. Tek bir yatırımcının inancı tek başına "yüksek güven" sayılmaz. Bugün PLTR bu durumda (9,7 → 7).
- **B22 Rapor:** her hissede kaç rakipte olduğu, hangileri, etkin sayı ve derinlik yazılır; tavan ya da geri alma uygulandıysa nedeni de belirtilir.

## 18. Her hisse için rol, avantaj ve dezavantaj (Enes 17.12 01:06: "her portföyü paylaşırken her hissenin rolünü, avantajını, dezavantajını yazacaksın")
- **B23:** kurduğum her portföyde (merdivenin her basamağı, tek kurgu, "ben olsam" önerisi) her hisse için üç bilgi yazılır.
  - **Rol:** "çekirdek" (≥%15), "ana pozisyon" ya da "tamamlayıcı" (≤%3,5). Gerekiyorsa ek rol: hedefin 0,8 üstünde betası olan "betayı yukarı taşıyor", 0,8 altında olan "betayı düşürüp dengeliyor"; hiçbir rakipte olmayıp harmanı ≥5,5 olan "farklılaştırıcı".
  - **Avantajlar (+):** ≥2 rakipte olması (hangileri), güven ≥7, göreceli güç ≥7, güven ve güç birlikte yüksek (bonus), makro ≥6,5, sektörü ilk 3'te, ayı senaryosunda kaybı ≤%25.
  - **Dezavantajlar (−):** yalnız 1 rakipte (tavanlı), hiçbir rakipte yok, güven ≤4, göreceli güç ≤4, makro ≤4, sektörü son 3'te, ayıda kaybı ≥%55, ölçüm güveni düşük, kalabalık işlem, "rakipler tutuyor fiyat doğrulamıyor", finansman ya da nakit yakımı riski.
- **B24:** eşikler sabittir; avantaj ya da dezavantaj yalnız ölçülmüş veriden yazılır, yorumla eklenmez. Bir hissenin hiç dezavantajı yoksa "—" yazılır; yapay dezavantaj uydurulmaz.
- **B25:** aynı hisse birden çok basamakta varsa ilk geçtiği yerde tam yazılır; sonrakilerde rol yazılır ve "+/− aynı" denir. Rol değiştiyse (ör. çekirdekten tamamlayıcıya) yeni rol yazılır.

## 19. Merdivende sağlamlık: tek varsayıma dayanma (Enes 17.12 09:43: "1,5 beta nasıl geçsin diğer portföyleri, burada yanlışların var")
> Hata kaydı: 17.12 sabah mesajında 1,5 basamağı "ilk-2 için en iyi" diye sunuldu. Olasılık yalnız bizim makro okumamıza dayanıyordu (senaryolar S&P için ~%0 ima ediyordu) ve simülasyonda aritmetik sıfır yön yüksek oynaklığı medyanda cezalandırıyordu. Düzeltilince sıra değişti.
- **B26 Dört okuma:** her basamak ve gerçek portföy için ilk-2 olasılığı dört okumayla verilir (`kod/merdiven.py`): (1) bizim makro görüşümüz, (2) piyasa uzlaşısı (S&P getirisi strateji ekiplerinin medyanından, `veri/uzlasi.json`; hisseler arası farklar bizim modelden), (3) yön yok (her hissenin bileşik büyümesi sıfır), (4) son 1 yılın gidişi sürerse. Okumalar arası fark ≥15 puansa "görüşe bağlı" etiketi.
- **B27 Sağlam seçim:** önerilen basamak, en kötü okumadaki olasılığı en yüksek olandır; en kötü okumada 5 puandan yakın basamaklar eşit sayılır ve aralarından ortalaması yüksek olan seçilir. Tek okumada öne çıkan basamak "en iyi" diye sunulmaz.
- **B28 Kapsam:** beklentisi olmayan rakip hissesi (yabancı borsa, yeni halka arz, özel şirket) piyasa betası 1 sayılır ve o okumanın S&P getirisini alır; 0 sayılmaz (rakibi yapay olarak zayıflatırdı).
- **B29 Yön ve oynaklık:** geçmiş yön bileşik (log) ölçüde çıkarılır, beklenti medyan büyüme olarak eklenir. Böylece yüksek oynaklık tek başına sıralamayı bozmaz.
- **B30 Mesajda dürüstlük:** merdiven mesajı her basamakta dört okumayı ve "bu basamak hangi piyasa yönüne bahis" cümlesini yazar (ör. "1,5: piyasa düşerse öne geçer, yükselirse geride kalır"). Uzlaşı ile senaryolarımızın ima ettiği S&P getirisi arasındaki fark her gün tek satırla verilir (65 D-M2).

## 20. K1 · Yalnız kurumlar (Enes 18.12 09:09: "güven olayını kaldır; sadece kurumlara odaklanmıştık: makrosuna, sektörüne bakacaktık, sonra kurumların bunların arasından en sevdiği hisseleri anlamaya çalışacaktık; bunu havuzdaki hisselerden yapacaktık")
- Hisse puanı = YALNIZ kurum uzlaşısı: 0,5 × sektörün kurum uzlaşı puanı (5 + 0,625 × net) + 0,5 × hissenin kurum uyumu (`kurum_secim.csv`: notlar, hedefler, yazılar, tema çıkarımı). Kurumların kendi makrosuyla uyumsuz sektör parantezle işaretlenir.
- Rakip güveni (§13-17) ve göreceli güç (§16) puana GİRMEZ; B10, B11, B12, B16-B22 askıda. İkisi yalnız bilgi notu olarak yazılabilir.
- Evren yalnız Enes'in havuzu; havuz dışı/ABD dışı ayrı satırda, öneriye girmez.
- Beta merdivenindeki her hissenin rolü/artısı/eksisi yalnız kurum gerekçesiyle yazılır (kurumların sevdiği sektör, kaç kurumun favorisi, kaçınan kurum, son 90 gün not/hedef hareketi, uyumsuz parantez); ayı kaybı yalnız bilgi.
- Duyarlılık testi (sağlam/kırılgan): sektör/hisse payı 0,3-0,7 oynatılınca ilk 10'da kalma oranı.
- K2 (18.12): uzlaşı kurumlarından (kurum_gorus.csv) hiçbiri son 180 günde hisse için not/hedef yazmadıysa hisse kısmı en çok 5 (nötr); tema çıkarımı tek başına kurum favorisi saymaz (ilk örnek VICR).
