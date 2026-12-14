# Muhakeme kartı · 14.12.2026 · SEKTÖR · Beyaz alanda fiyatlama gücü var mı?

1. **Soru:** VRT, NVT ve ETN'nin Q4 2026 brüt marjı yıllık bazda artar mı? Açıklama tarihleri: ETN ~03.02, NVT ~05.02, VRT 10.02. Katman: sektör.
2. **Pozisyonlar:**
   - A (var): VRT yönetimi, Morningstar.
   - B (sınırlı): ABB (fiyat artışı ~%3, emtia enflasyonunu ancak karşılıyor), Dell'Oro (~100 CDU satıcısı, beyaz alan kısıtı 2027 sonu-2028 başı çözülüyor), kendi hesabımız.
3. **Anlaşmazlık türü:** tanım farkı (segment marjı ile GAAP brüt marj; ETN'de segment marjı +30 bp, GAAP −305 bp) ve satın alma muhasebesi. Tanım eşitlenince VRT'de A, NVT ve ETN'de B kalıyor.
4. **Taban oran:** Kapasite kısıtı biten ekipman alt sektörlerinde marj genellikle 2-4 çeyrek içinde normale döner. Dışarıdan bakış: beyaz alanda kalıcı fiyatlama gücü %40.
5. **Ayırt edici kanıt:** girdi maliyeti artarken marjın korunması. Son 4 çeyrek, önceki 4 çeyreğe göre (kod/sektor_arz_olcu.py):
   - VRT +239 bp: A lehine.
   - GEV +225 bp: üretim tarafı, A lehine.
   - NVT −200 bp ve ETN −305 bp: B lehine.
   - Kararı değiştirmeyen: yönetimlerin "rekor sipariş" sözleri (iki senaryoda da söylenir).
6. **Belirleyici değişken:** Q4 brüt marjları (03.02-10.02).
7. **Uzlaşı:** VRT ve GEV şüphe evresinde (52 haftalık aralığın %10-13'ünde, al oranı %64-69). NVT ve ETN kabul evresinde. Piyasa VRT'de fiyatlama gücünü fiyatlamıyor.
8. **Hüküm:** ön hüküm VRT'de fiyatlama gücü var %65; NVT ve ETN'de %40. Son hüküm aynı.
   - **Tez etkisi:** "güç ve soğutma darboğazı sürer" 62 → 59 (zayıf −3). Gerekçe: beyaz alan kısıtı 2027 sonunda çözülüyor, marj kanıtı yalnız VRT'de var, türbin kuyruğunun %48'i yalnız slot rezervasyonu. Trafo darboğazı ise 2028-30'a kadar birincil veriyle sürüyor.
   - **Çifte sayım:** SoftBank iptali, BI'ın neocloud kesintisiyle aynı kökten; Nvidia'nın SB Energy garantisi ile GEV'in Ohio sözleşmesi aynı saha (PORTS-Pike).
   - VRT tezi (62) aynen; NVT 65 aynen (marj kanıtı 05.02'de netleşecek; tek veri noktası).
9. **Ters sınama:**
   - (1) VRT'nin marj artışı karışım etkisi olabilir.
   - (2) Sıvı soğutmada fiyat rekabeti yakın.
   - (3) Trafo kısıtı beyaz alan sevkiyatını geciktirebilir.
   - Çürütülemeyen nokta: (2).
10. **Fikrimi ne değiştirir:** VRT'nin Q4 brüt marjı yıllık bazda düşerse A %40'ın altına iner. Bkz. 09 #19.

**Düzeltme (muhakeme hatası kaydı):** 13.12 kartında "türbin fiyatı kW başına +%50" birincil veri gibi kullanıldı. Bu rakam X kaynaklıydı ve abartılıydı; birincil teyit: yeni gaz sözleşmeleri 2025 sonuna göre +10-20 puan pahalı. 13.12'deki +3, bu düzeltmeyle bugünkü −3 içinde geri alınmış sayılır (veri/muhakeme_hatalari.csv).
