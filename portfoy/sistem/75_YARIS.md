# 75 · Yarış: tek amaç (Enes 16.12.2026 21:02)

> "Amacımız bu portföyleri ve benim portföyümü düşünerek bizim portföyümüzü getiri anlamında ilk ikiye sokmak; diğer amaçları boş ver, tek amacımız bu."

## 1. Amaç ve ölçü
- **Tek amaç:** bizim portföyün getirisi, Enes'in gönderdiği rakip portföyler arasında **ilk 2**'de olsun. Asimetri, beta ≥2 ve "göreceli güç seçimin ana ölçütü" hedefleri kaldırıldı (00 §2).
- **Ölçü:** baz tarihten (ilk görüntüler: 15.12.2026 kapanış) bu yana USD getiri, nakit dahil (gerçek para). Rakipler ekran görüntüsündeki ağırlıkla al-tut sayılır; yeni görüntü gelince o tarihten itibaren yeni ağırlık işler (`veri/rakip_portfoyler.json` → `anliklar`).
- **Program:** `python3 portfoy/kod/yaris.py durum` (sıra) · `olasilik --beklenti` (ilk-2 olasılığı; ana okuma) · `olasilik` ve `--drift0` (ters sınama) · `marjinal --beklenti` (nakitten +5 puan hangi hisseye) · `olasilik --beklenti --aday aday.json` (önerinin etkisi).
- Rakiplerin kendi YTD rakamları (ör. A +%11,47 YTD) baz tarihleri farklı olduğu için sıraya girmez; yalnız bilgi.

## 2. Rakip portföyler havuz DEĞİLDİR
- Enes'in gönderdiği portföyler yalnız kıyas içindir; hisse havuzu ve portföy değişmedi (00 §2-3). Rakip portföyde olup havuzda olmayan hisse (ör. SK hynix, ANT, GOOGL) önerilmez; yalnız "rakip neden önde/geride" açıklamasında okunur.
- **Yeni görüntü gelince (aynı gün):** görüntü `portfoy/rakip/<tarih>_<harf>_<ad>` olarak saklanır; ağırlıklar okunur (bakiye/pay; ısı haritasında kutu alanı → "tahmini ±2 puan" etiketi); `rakip_portfoyler.json`'a yeni anlık eklenir (eskisi silinmez); yeni ticker için Yahoo sembolü ve kur eşlemesi eklenir; fiyatı bulunamayan "fiyat_yok"a yazılır ve raporda işaretlenir; `yaris.py durum` çalıştırılır; `05`'e tek satır.
- Aynı rakip yeni görüntüde aynı harfi alır (kaynak adı, hisse kümesi ve tasarımdan tanınır); emin değilsen yeni harf verilir ve not düşülür.

## 3. Karar kuralları (70 ile birlikte)
1. Her ağırlık önerisi `yaris.py olasilik --beklenti --aday` ile ilk-2 olasılığını ölçer. **İlk-2 olasılığını düşüren öneri yapılmaz**; artış ≥3 puan değilse "fark küçük" diye yazılır.
2. Beklenen getiri (16.12 22:28'den beri) bizim MAKRO görüşümüzden gelir: `veri/makro_uyum_hisse.csv` beklenen 12 ay (senaryo matrisi × ölçülmüş duyarlılık; `faktor.py`). Hisse tez kartları dondurulduğu için kullanılmaz. Geçmiş yılın momentumu ve sıfır yön yalnız ters sınamadır; üçü ters yönü gösteriyorsa öneri güveni düşürülür.
3. **Rakip farkı (aktif pay):** rakiplerle aynı hisseyi tutmak sırayı değiştirmez; sıra, rakiplerden FARKLI tuttuğumuz ve haklı çıktığımız yerden gelir. Öneri kartında "bu öneri hangi rakibe karşı neyi değiştiriyor" satırı zorunlu.
4. **Nakit:** rakiplerin nakdi ~%0. Bizim nakit payı ilk-2 olasılığına etkisiyle her mesajda yazılır; nakdi kullanma kararı Enes'indir (00 §2-4), Claude yalnız ölçer ve "ben olsam" der.
5. Göreceli güç (betaya göre fazla getiri; tanım arşiv 40 §8) artık hedef değil, **önemli bir ayrıntı**: puan kartında normal ağırlık (1 kat), iki benzer aday arasında belirleyici, fiyatın temel hikâyeyi doğrulayıp doğrulamadığını gösteren ayrı satır.
6. **Dürüstlük:** sıralama hedefi yoğunlaşmayı ve riski artırmaya iter. Her öneride ilk-2 olasılığının yanında son sıraya düşme olasılığı ve ayı senaryosu kaybı da yazılır. Tavanlar kaldırıldı (Enes 16.12 22:22); bu yüzden yoğunlaşma payı (en büyük hisse ve sektör) her öneride yazılır.

## 4. Mesaja yansıma
10 §7 özetinin en başına iki satır: **Yarış:** sıra (baz tarihten bu yana) ve ilk-2 olasılığı (--beklenti; değişim neden). Pazartesi mesajında ayrıca marjinal tablo (en çok 5 hisse).
