# 27 — Kurum takibi: makro, sektör ve hisse görüşlerinin harmanı (Enes 17.12 10:47)

> "Bunların sürekli güncellemelerine ulaşıp fikri güncellemeyi unutma. Her portföy taramasında onların hisse analizlerine de bak; bu hareket o kurumun makro ve sektör görüşüne uyuyor mu? Her gün her kurumun makro görüşüyle sektörel görüşü çelişiyor mu bak; çelişmiyorsa en beğendiği sektörlerdeki hisse fiyat hedeflerine ve yazılarına bak, hangi hisseleri seçtiklerini tahmin et; hepsini harmanla."
> Kurum listesi: Goldman Sachs (+GSAM), Morgan Stanley, J.P. Morgan (araştırma + AM), BofA/Merrill, Citi, Stifel, Deutsche Bank (araştırma + özel bankacılık), UBS (GWM + araştırma), Barclays (+ özel banka), Wells Fargo Inv. Inst., BlackRock BII, Vanguard, Schwab, PIMCO, Fidelity (+ International). Yeni kurum Enes onayıyla eklenir. Aynı kurumun birimleri ayrı satır tutulur (araştırma ≠ varlık yönetimi).
> Telif: kurum metinleri kendi cümlemizle özetlenir; alıntı ≤15 kelime, kaynak başına bir alıntı. Belge: "Kurumların 2027 görünümleri ve sektör görüşleri" (Claude Docs) + `arastirma/kurum_2027.md`.

## 1. Veri (tek doğru kaynak)
- **KR1 `veri/kurum_gorus.csv`** — kurum başına güncel görüş: `tarih, kurum, birim, sp_hedef, buyume_abd, fed_son, us10y, senaryo_notu, sektor_artir, sektor_azalt, tema, kaynak, sonraki_yayin`. Sektörler bizim 13 sektör adıyla (`;` ile).
- **KR2 `veri/kurum_hisse.csv`** — kurumun hisse düzeyindeki her hareketi: `tarih, kurum, hisse, tur (not|hedef|yazi|cikarim), yon (+|-|0), not_once, not_sonra, hedef_once, hedef_sonra, fiyat_o_gun, gerekce, makro_uyum (evet|hayir|kismen), sektor_uyum (evet|hayir|kismen), kaynak`. Olumlu ya da olumsuz fark etmez; havuz hisseleri ve rakip portföy hisseleri.
- **KR3 `veri/kurum_degisim.csv`** — görüş değişiklikleri günlüğü (hedef, senaryo, sektör notu): eski → yeni, tarih, neden.
- Kod: `python3 kod/kurum.py` (§4 hesapları) çıktısı `veri/kurum_secim.csv`.

## 2. Takip sıklığı (unutma kuralı)
- **KR4 Her gün (sabah motoru, makro ajanı):** en az 5 kurumun yeni yayını kontrol edilir; 15 kurum 3 iş gününde bir tam döner (`kurum.py --sira` bugünün 5 kurumunu verir: en eski kontrol tarihli önce). Haftalık yorumlar (BlackRock, UBS, WFII), aylık sektör notları (Schwab, Merrill CIO), çeyreklik notlar (Barclays, Citi) ve ara hedef değişiklikleri.
- **KR5 Ara değişiklik taraması:** her gün tek arama "S&P 500 target raised/cut" + "upgrade/downgrade sector"; piyasa 5 günde ±%5'ten fazla oynadıysa bütün kurumlar o gün taranır (hedef değişiklikleri o haftalarda kümelenir).
- **KR6 Aylık:** her ayın ilk iş günü belge ve `kurum_2027.md` güncellenir; Enes'e "kim ne değiştirdi" notu (en çok 10 satır). Büyük rapor dönemleri (Haziran–Temmuz yıl ortası, Kasım–Aralık yıllık) her rapor çıktığı gün işlenir.
- **KR7 Değişiklik → bizim görüş:** bir kurum hedefini ≥%5 ya da senaryo/sektör notunu değiştirirse aynı gün KR3'e yazılır; uzlaşı medyanı değişirse `veri/uzlasi.json` güncellenir (70 §19 B26 uzlaşı okuması). Değişikliğin nedeni bizim senaryo göstergelerimizden biriyse (65 D-M3) makro kartı yazılır.

## 3. Kurum içi tutarlılık (her gün, kontrol edilen kurumlar için)
- **KR8 Makro ↔ sektör çelişkisi:** her kurum için sorulur: makro varsayımı (büyüme, Fed, faiz, dolar, petrol) sektör tercihini destekliyor mu? Örnekler: faiz yükselir diyor ama uzun vadeli/borçlu sektörü seviyor; dolar güçlenir diyor ama ihracatçıyı seviyor; büyüme yavaşlar diyor ama döngüseli seviyor. Sonuç: tutarlı / kısmen / çelişkili, tek cümle gerekçe.
- **KR9 Çelişki varsa:** o kurumun hisse çıkarımı (§4) yarım ağırlık alır ve "kurum içi çelişki" notu düşülür. Çelişkinin nedeni anlaşılırsa (ör. araştırma ve varlık yönetimi birimleri farklı) birimler ayrı değerlendirilir.
- **KR10 Hisse hareketi ↔ kurum görüşü:** her portföy taramasında (sabah motoru ve sektör hattı) havuz ve rakip hisselerindeki kurum notu/hedef/yazı hareketleri KR2'ye işlenir ve sorulur: bu hareket o kurumun makro ve sektör görüşüne uyuyor mu? Uymayan hareket (ör. bellek sektörüne temkinli kurumun bellek hissesinde hedef yükseltmesi) "ayrışan hareket" olarak işaretlenir; nedeni yazılır (hisseye özgü katalizör mü, görüş değişiminin ilk işareti mi, fiyat kovalama mı).

## 4. Kurumun hisse seçimini tahmin etmek
- **KR11 Üç kanıt:** her kurum ve her havuz hissesi için:
  1. **Sektör kanıtı:** kurumun o sektöre notu (+1 artır / 0 / −1 azalt) ve temaları (ör. "darboğaz", "hiper ölçekli", "yapay zekâ kullanıcısı").
  2. **Makro kanıtı:** kurumun makro varsayımları altında hissenin duyarlılığı: bizim faktör modelimizdeki betalar kurumun faiz, dolar, büyüme varsayımıyla çalıştırılır (`faktor.py` duyarlılıkları × kurumun senaryosu).
  3. **Hisse kanıtı:** kurumun o hisseye notu, hedef fiyattan ima edilen getiri (hedef / fiyat − 1), son 90 gündeki yön (yükseltme/indirme) ve yazılarının tonu (+/0/−).
- **KR12 Birleşik çıkarım puanı (0-10):** 0,35 hisse kanıtı + 0,35 sektör kanıtı + 0,30 makro kanıtı; hisse kanıtı yoksa sektör ve makro 0,5/0,5. Kurum içi çelişkide puan 5'e doğru yarı yarıya çekilir (KR9). Her kurum için ilk 5 "tahmini seçim" ve son 3 "tahmini kaçınma".
- **KR13 Güven etiketi:** doğrudan hisse kanıtı (not/hedef) varsa "yüksek"; yalnız yazı tonu varsa "orta"; yalnız sektör + makro çıkarımı varsa "düşük". Mesajda düşük güvenli tahmin "kurumun açıkça söylediği" gibi yazılmaz.
- **KR14 Harman (bütün kurumlar):** hisse başına: kaç kurumun ilk 5'inde, kaç kurumun kaçınma listesinde, ortalama çıkarım puanı. Bu üçüyle "kurum uyumu" (0-10) hesaplanır ve `veri/kurum_secim.csv`'ye yazılır.

## 5. Bizim sisteme bağlanması
- **KR15 Ayrı bileşen, önce ölçüm:** kurum uyumu şimdilik puana GİRMEZ; `makro_uyum_hisse.csv` yanında ayrı sütun ve mesajda tek satır. 8 hafta veri birikince (65 D-D3) sonraki getiriyle ilişkisi ölçülür; işe yarıyorsa B1 harmanına 0,10 ağırlıkla eklenmesi Enes'e önerilir.
- **KR16 Dört grup (mesajda):** (1) kurumlar + biz seviyoruz (uzlaşı çekirdeği), (2) kurumlar seviyor biz düşük puan veriyoruz (izle: fiyat dönerse en hızlı yükselecek adaylar), (3) rakipler seviyor kurumlar temkinli, (4) kimse sevmiyor. Gruplar arası geçiş haber sayılır.
- **KR17 Yarış bağlantısı:** grup 1 koruma sağlar ama farklılaştırmaz; aktif pay için grup 2 ve bizim kurumlardan farklı düşündüğümüz yerler önemlidir (75).

## 6. Derinlik ve önyargı kuralları
- **KR18 Satış tarafı eğilimi:** "Al" notları çoğunluktadır; mutlak not değil değişim önemlidir. Not yükseltme/indirme ve hedef değişiminin yönü, notun kendisinden fazla ağırlık alır.
- **KR19 Fiyat kovalama:** hedef değişikliği son 20 günde fiyat aynı yönde ≥%15 hareket ettikten sonra geldiyse "fiyat kovalama" etiketi alır ve hisse kanıtında yarım sayılır.
- **KR20 Sürü:** aynı hafta ≥5 kurum aynı yönde değiştiriyorsa bağımsız 5 kanıt değil, 1 güçlü + 4 zayıf kanıt sayılır (aynı veriye tepki).
- **KR21 Çıkar çatışması:** kurum o şirketin halka arzında, borç ihracında ya da birleşmesinde danışmansa (S-1, 8-K'da görünür) o kurumun notu "çıkar notu" etiketiyle yarım sayılır.
- **KR22 Kurum isabet karnesi:** her kurumun geçmiş hedeflerinin ve sektör çağrılarının isabeti tutulur (yıl sonu hedef sapması, sektör notunun sonraki 6 aylık göreli getirisi). 2 dönem sonra isabetli kurumların çıkarımı ×1,25, isabetsizlerinki ×0,75 (Enes onayıyla).
- **KR23 Birim farkı:** aynı kurumun araştırma ve varlık yönetimi birimleri çelişebilir (ör. J.P. Morgan 7.700 vs JPM AM "still up"); ikisi ayrı kurum gibi sayılır, ama sürü kuralında tek kurum sayılır.
- **KR24 Zaman ufku:** yıllık hedef 12 ay, sektör notları 6-12 ay, haftalık yorum 1-3 ay ufkunda okunur; bizim yarış ufkumuz (3 ay) için en yakın ufuktaki görüş daha ağır basar.
- **KR25 Karşı görüş zorunlu:** her gün kurum özetinde en temkinli ve en iyimser kurumun gerekçesi yan yana yazılır; bizim görüşümüz hangisine yakın, neden.


## 7. Uzlaşı çerçevesi ana yöntemdir (Enes 17.12 11:23)
- **UZ1 Hisse puanındaki harman:** 0,45 ağırlıklı harman artık KURUM UZLAŞISI: 0,5 × sektörün uzlaşı puanı (5 + 0,625 × (artır − azalt), 0-10) + 0,5 × hissenin kurum uyumu (`kurum.py`). Bizim makro-sektör harmanı yalnız bilgi sütunu. Formülün geri kalanı aynı: 0,35 rakip güveni + 0,45 kurum uzlaşısı + 0,20 göreceli güç + ortak güç bonusu (70 §16). KR15'teki "8 hafta ölç" şartı Enes'in açık talimatıyla kaldırıldı; ölçüm yine yapılır (karne), ama bileşen bugünden puandadır.
- **UZ2 Senaryo matrisi kurumlardan:** `veri/senaryo_matrisi.csv` olasılık yayımlayan kurumların (şimdilik UBS ve Fidelity) senaryolarının ortalamasıdır; baz senaryonun S&P, 10y ve petrol varsayımları kurum medyanlarıdır. Yeni bir kurum olasılıklı senaryo yayımlarsa ortalamaya eklenir. 65 D-Ç8'deki günlük 5 puan sınırı bu matris için geçerli değildir: matris kurumlar değiştikçe aynı gün güncellenir.
- **UZ3 Günlük akış (`uzlasi_kur.py`):** (1) uzlaşı makro: S&P, büyüme, 10y medyanları ve Fed görüşleri, ortak temalar; (2) uzlaşı sektörleri: artır − azalt sırası; her sektörün uzlaşı makrosuyla uyumu sektör duyarlılıklarından kontrol edilir, uyumsuzsa "(makroyla uyumsuz: neden)" yazılır ve sektör listede kalır; (3) uzlaşı hisseleri: net ≥2 sektörlerin içinde kurum uyumu sırası.
- **UZ4 Mesaj:** makro bölümü "kurumlar ne diyor" ile açılır (medyanlar, kaç kurum, en temkinli ve en iyimser); sektör bölümü uzlaşı sırası ve parantezli uyumsuzluklar; hisse bölümü uzlaşı hisseleri. Bizim kurumlardan farklı düşündüğümüz yer en çok 2 satır, "bizim notumuz" başlığıyla.
- **UZ5 Uzlaşının zayıf olduğu yer:** bir sektörde artır ve azalt sayısı birbirine yakınsa (fark ≤1 ve toplam ≥3) "kurumlar bölünmüş" etiketi; bu sektörde hisse seçimi yalnız doğrudan hisse kanıtıyla (not/hedef) yapılır.
- **UZ6 Uzlaşının kalitesi:** her gün kaç kurumun güncel (son 30 gün) görüşüyle çalışıldığı yazılır; 10 kurumdan azsa uzlaşı "zayıf" sayılır ve mesajda belirtilir.
