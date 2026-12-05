# kapi-kayit
Ne zaman: Yayın kapısı, kayıt dosyaları, haftalık rüya/öğrenme adımı.

## BÖLÜM 8 — KAPI, KAYIT VE ÖĞRENME
8.0 RAKAM ŞARTI YOK (Enes 05.12 10:43): tweetin rakam içermesi zorunlu değil, rakamsız tweet kapıdan geçer. Rakam yazılırsa kaynak kontrolü (rakam_kontrol, arama_ozet) aynen geçerli. Rakam sayısı sınırı da yok (Enes 05.12 10:45, kural 86 kaldırıldı).
8.1 Her tweet `bash invest/yayin_kontrol.sh <TUR> <KALIP>` GEÇTİ olmadan atılmaz. KATI (DUR): yasak kelime/kalıp listesi, ses (soru sonu, emoji, hashtag), rakam kaynağı (arama_ozet), tekrar kapısı (3.8), görsel türü (yayinla_gorsel GORSEL_TUR), TA kaydı, X-GORUS (görüşte), portföy/işlem fiili. UYARI (atılabilir, DONGU'ya tek cümle): kalıp harfi uyumu (63), ikinci katman veri (65), rakam sayısı (86), fon yöneticisi dili (89), insan puanı 70-80 arası. Eski kurallar arasındaki çelişki (89 'katalizör yaz' vs yasak) uyarıya inerek çözülür.
8.2 Kapı bir tweeti en çok 2 yeniden yazımda geçirmeli; 3. denemede de geçmiyorsa konu atlanır, DONGU'ya sebep yazılır (sonsuz döngü ve Claude kullanımı israfı yok).
8.3 Kayıt: DONGU.md (her iş tek satır), alt_veri/arama_ozet.md (kaynak + X-GORUS), HATA_GUNLUGU.md (hatalar), acik_isler.md (takipler). Her işten sonra commit + push.
8.4 Öğrenme: Enes bir tweeti silerse/düzeltirse `olcum.py geri ekle`, mümkünse kapı koduna çevrilir (yeni yasak -> yasak listesi), elle düzeltme SES_ORNEKLERI'ne örnek olur; tek düzeltme şablon olmaz.
8.5 Haftalık performans (Pazar): tür ve saat bazında medyan görüntülenme; en iyi 3 tür artırılır, en kötü 2 tür yalnız uç değerde atılır; KITAP2 Bölüm 5'e öneri olarak Enes'e tek mesaj.
8.6 Dosya düzeni: büyük dosyalar okunmaz grep'lenir; DONGU.md ve arama_ozet.md her Pazar 7 günden eskisi arsiv/ klasörüne taşınır (okuma maliyeti sabit kalır).

## RÜYA (KITAP3, Enes 04.12 22:41 onay) — Pazar performans işinin son adımı
1. DONGU.md'nin 7 günden eski satırlarını arsiv/DONGU_<hafta>.md'ye taşı (DONGU ham log olarak kalır).
2. ogrenilen.md'yi (en çok 200 satır) haftanın logu, Enes düzeltmeleri ve performans verisiyle karşılaştır: doğrulanan dersi "[doğrulandı <tarih>]" yap, tutmayanı sil, tekrarları birleştir, yeni dersleri "[doğrulanmadı]" ekle.
3. Kesinleşen ders kod olabiliyorsa kapıya taşı (yasak listesi, kontrol), ogrenilen.md'den sil.
4. Tek yazar: ogrenilen.md'yi yalnız bu adım yazar.
