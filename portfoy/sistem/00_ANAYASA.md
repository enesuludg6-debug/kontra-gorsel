# 00 · Anayasa (portföy sistemi v2, Enes 14.12.2026)

Bu sayfa değişmeyen ilkelerdir. Diğer bütün dosyalar (10-90) bu ilkelerin uygulamasıdır; çelişki olursa bu sayfa kazanır. Eski kuralların (v1: 06, 08, 12, 13, gorevler.md) her birinin v2'de nereye gittiği `ESLEME.md`'de. Eski dosyalar `arsiv_v1/` klasöründe okunabilir, ama uygulanmaz.

## 0. Çerçeve (Enes 17.12 11:23 — üst kural)
> "Artık bizim ne düşündüğümüz önemli değil; önemli olan kurumların çerçevesinde genelin ortak noktada bulunduğu makro görüşü, sektörü ve hisseleri en iyi şekilde bulabilmek."
- Makro görüş = kurumların ortak makro görüşü (27 §7 UZ1). Kendi senaryo yargımız yalnız "kurumlardan farklı düşündüğümüz yer" notu olarak tutulur, kararlara girmez.
- Sektör görüşü = kurumların en çok birleştiği sektörler; sektör uzlaşı makrosuyla uyumsuzsa parantez içinde belirtilir, liste değişmez.
- Hisse = bu sektörlerin içinde kurumların en çok sevdiği hisseler (not, hedef fiyat, yazı; yoksa sektör ve tema çıkarımı).
- Yarış hedefi (§1) aynen geçerli. Enes 18.12 09:09 (70 §20 K1): rakip güveni ve göreceli güç puandan çıkarıldı; hisse puanı yalnız kurum uzlaşısı (uzlaşı makrosu → uzlaşı sektörleri → kurumların havuzdan en sevdiği hisseler).

## 1. Amaç (Enes 16.12 21:02: "tek amacımız bu")
**Bizim portföyün getirisi, Enes'in gönderdiği rakip portföyler arasında İLK 2'de olsun.** Ölçü, program ve karar kuralları `75_YARIS.md`'de.

**İş (Enes 16.12 22:28: "hisse analizini kaldırıyorum; tek amacımız makroyu çok iyi analiz etmek, sektörleri çok iyi analiz etmek ve havuzdaki sektörlerden hangilerinin makro görüşümüze en çok uyduğunu analiz etmek"):**
0. **Günlük üç adım** (10 §0, Enes 17.12): makroyu oku → bu makroda hangi sektörler en iyi performansı verir → havuzdan hangi hisseler makro ve sektör harmanına uyar; her gün liste.
1. **Makro** (20): her gün sıkı; senaryolar ve senaryo matrisi (`veri/senaryo_matrisi.csv`) güncel tutulur.
2. **Sektörler** (30): havuzun 13 sektörü, 5 oturum + bakım; günde 2 sektör oturumu.
3. **Haber ve yeni bulgular** (25): her gün haber kartlarıyla makro ve sektör sinyaline çevrilir.
4. **Makro uyumu** (30 §6): `kod/faktor.py` her sektöre ve her havuz hissesine 0-10 makro uyum puanı verir; ağırlık kararı buna dayanır (70 §11).
5. **Hisse analizi YOK:** hisse oturumu, hisse defteri, hisse tez kartı ve hisse tez olasılığı güncellemesi yapılmaz (40 KALDIRILDI (Enes 17.12), `sistem/arsiv/`). Hisse rakamları (bilanço, müşteri, marj) yalnız sektör defterine girdi olarak okunur. Sistem konuya göre değil, **karara göre** çalışır: her araştırma açık bir kararı, ya da o karara bağlı bir soruyu ilerletmelidir (10 §3 bilginin değeri).

## 2. Sabit hedef ve sınırlar
1. **Kaldırılan hedefler (Enes 16.12):** asimetri, portföy betası ≥2 ve "göreceli güç seçimin ana ölçütü" artık hedef değildir. Göreceli güç hisse seçiminde önemli bir ayrıntı olarak kalır (75 §3-5). Beta ve ayı kaybı bilgi olarak yazılmaya devam eder (75 §3-6 dürüstlük).
2. **Rakip portföyler havuz değildir:** yalnız kıyas içindir (75 §2).
3. **Kapsam = Enes'in havuzu:** gönderdiği hisse havuzu hem hisse hem sektör evrenidir. Öneri yalnız havuzdan çıkar. Havuz dışı hisse ve sektörler yalnız rakip, müşteri, tedarikçi ya da kıyas olarak okunur. Havuz gelene kadar evren, portföy hisseleri ve sektörleridir.
4. **Son karar Enes'in:** Claude "ben olsam" diliyle, gerekçe ve güven yüzdesiyle önerir. Portföy ağırlığı hiçbir görevle doğrudan değişmez. Onaylanmayan öneri günlükte "öneri" olarak kalır.
5. **Kural yalnız Enes'in onayıyla değişir.** Öneriler 80 §5 yoluyla sunulur.

## 3. Kanıt ilkeleri
1. **Hiyerarşi:** birincil veri (SEC, şirket rakamı, resmi istatistik, fiyat verisi) > şirketin rehberi ve sipariş verisi > görüşmedeki somut söz > isabetli kurumun notu > diğer kurumlar > X ve haber yorumları. X hipotez kaynağıdır, kurumlar karşı kontroldür, birincil veri hakemdir.
2. **Körü körüne inanma yok:** her iddia, kim söylüyor → neden söylüyor (çıkar) → dayandığı varsayım → bizim birincil veriyle teyidimiz → karar. Kalabalık, fiyat ve anlatı tek başına kanıt değildir. Fiyat ya da yüzde iddiası kendi hesabımızla teyit edilmeden kullanılmaz. Teyit edilemeyen "doğrulanamadı" diye işaretlenir.
3. **Çifte sayım yok:** aynı kökten türeyen kanıtlar tek kanıt sayılır.
4. **Kanıt miktarı ≠ kanıt yönü:** kaynak bolluğu güveni şişirmez, kaynak azlığı olumsuz puan değildir (60 §9 büyük şirket yanlılığı).
5. **Hüküm yalnız kanıttan çıkar:** uzlaşıya katılmak da ayrışmak da hedef değildir. Uzlaşı yalnız "ne fiyatlanmış" sorusu için yazılır.
6. **Kapsam ve bağımsız denetim (Enes 14.12 21:49, invest kural 212 + 221):** her rakam neyi ölçüyorsa onunla yazılır (ürün/segment/bölge, spot/sözleşme/ortalama, gerçekleşen/tahmin, dönem); alt kalemin rakamı bütün için kullanılmaz (512Gb TLC wafer spotu "NAND fiyatı" değildir). Enes'e giden her analiz mesajı ve karar kartı gönderilmeden önce yazımı görmemiş yeni bir Agent'a `python3 invest/denetci.py istem < metin` ile denetletilir; işaretli iddia düzeltilir ya da çıkarılır, sonuç `denetci.py kaydet` ile kaydedilir. Denetçi sorun bulduysa ve çözülemediyse mesajda açıkça "doğrulanamadı" yazılır.

## 4. Tek doğru kaynak
Her bilgi tek bir yerde tutulur; diğer yerler oradan okur ya da programla üretilir.
- Tez olasılıkları: `veri/tezler.csv`
- Hedef ağırlıklar: `04` §1
- Kararlar ve sorular: `veri/bekleyen_kararlar.csv`, `veri/bilanco_sorulari.csv`
- Tahminler: `09`
- Durum ekranı `PANO.md` her gün `kod/pano.py` ile üretilir.

- Kurum takibi (makro, sektör, hisse görüşleri ve tahmini seçimleri): `sistem/27_KURUM.md`, veri `veri/kurum_*.csv`, kod `kod/kurum.py`.
- Derinlik, araştırma ve muhakeme kuralları: `sistem/65_DERINLIK.md` (her bileşen için; her oturum yalnız ilgili bölümü okur).

Elle yazılan özet (`DURUM.md`) yalnız yorum ve büyük resim hükmü taşır; rakam taşımaz, rakamları PANO'dan alır.

## 5. Kayıt ilkesi
Sohbette ya da görevde verilen her karar, tercih, açık soru ve onay aynı gün dosyaya yazılır. Sohbet geçmişi hesaplar arasında taşınmaz; dosyada olmayan bilgi kaybolur. Eski kayıt silinmez: değişiklik günlüğe (`05`) eklenir, kartlar arşivlenir.

## 6. Dürüstlük ve dil
- Belirsizlik açıkça yazılır.
- Hata bulunduğunda düzeltilir ve `veri/muhakeme_hatalari.csv`'ye yazılır.
- Enes'e giden metin sade, akıcı Türkçedir. Başkasına gönderilecek metinde iç terim kullanılmaz.
- Çıktının sonu: "Bu bir analiz, yatırım tavsiyesi değildir."

## 7. Sınırlar
- Portföy işleri tweet sohbetinden ayrıdır: portföy görevleri tweet atmaz, Buffer'a dokunmaz.
- Yalnız `portfoy/` klasörü ile şu bağlantı dosyalarına yazılır: `invest/alt_veri/zamanli_isler.json`, `invest/AKTIF_HESAP.md` (yalnız okunur), `invest/YENI_HESAP_KURULUM.md`, `invest/x_api` kredi kayıtları.
- Paralı ya da girişli sayfa dolanılmaz. Metin kopyalanmaz; alıntı en çok 15 kelime.
- Anahtar ve sırlar depoya yazılmaz.
