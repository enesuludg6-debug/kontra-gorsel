# kapi-kayit
Ne zaman: Yayın kapısı, kayıt dosyaları, haftalık rüya/öğrenme adımı.

## BÖLÜM 8 — KAPI, KAYIT VE ÖĞRENME
8.0 RAKAM ŞARTI YOK (Enes 05.12 10:43): tweetin rakam içermesi zorunlu değil, rakamsız tweet kapıdan geçer. Rakam yazılırsa kaynak kontrolü (rakam_kontrol, arama_ozet) aynen geçerli. Rakam sayısı sınırı da yok (Enes 05.12 10:45, kural 86 kaldırıldı).
8.1 Her tweet `bash invest/yayin_kontrol.sh <TUR> <KALIP>` GEÇTİ olmadan atılmaz. KATI (DUR): yasak kelime/kalıp listesi, ses (soru sonu, emoji, hashtag), rakam kaynağı (arama_ozet), tekrar kapısı (3.8), görsel türü (yayinla_gorsel GORSEL_TUR), TA kaydı, X-GORUS (görüşte), portföy/işlem fiili. UYARI (atılabilir, DONGU'ya tek cümle): kalıp harfi uyumu (63), ikinci katman veri (65), rakam sayısı (86), fon yöneticisi dili (89), insan puanı 70-80 arası. Eski kurallar arasındaki çelişki (89 'katalizör yaz' vs yasak) uyarıya inerek çözülür.
8.2 Kapı bir tweeti en çok 2 yeniden yazımda geçirmeli; 3. denemede de geçmiyorsa konu atlanır, DONGU'ya sebep yazılır (sonsuz döngü ve Claude kullanımı israfı yok).
8.3 Kayıt: DONGU.md (her iş tek satır), alt_veri/arama_ozet.md (kaynak + X-GORUS), HATA_GUNLUGU.md (hatalar), acik_isler.md (takipler). Her işten sonra commit + push.
8.4 Öğrenme: Enes bir tweeti silerse/düzeltirse `olcum.py geri ekle` ve metin düzeltmesiyse `ses_testi.py ekle` (ses testi seti), mümkünse kapı koduna çevrilir (yeni yasak -> yasak listesi), elle düzeltme SES_ORNEKLERI'ne örnek olur; tek düzeltme şablon olmaz.
8.4-B ÖĞRENME (Enes 05.12 12:49: "ne tarz tweetler tutuyor öğrensin, bana kural teklif etsin"): `invest/ogren.py`. Her 12:00 ve 22:00 TSİ tarama sonunda kendiliğinden çalışır (topla + analiz). Ölçülen özellikler: uzunluk, paragraf, görüş, sade anlatım (konuşma dili), rakam, ticker sayısı, konu, görsel var/yok ve türü (logo/grafik/kart), saat, gün, ilk satır biçimi, alıntı. Ölçü: görüntülenme / önceki 14 günün medyanı (hesap büyümesi dengelenir); yalnız SİSTEM tweetleri karşılaştırılır, Enes'in elle attıkları ayrı referans. Sonuç alt_veri/ogrenme_aday.md (ADAY+ = diğerlerinden +%40, ADAY- = -%30, en az 6 tweet).
- Kaynak ayrımı için 12:00 ve 22:00 nabzında Buffer list_posts (sent, son 2 gün) çekilip alt_veri/buffer_kaynak.jsonl güncellenir (via=network -> Enes).
- KURAL TEKLİFİ: Pazar rüyasında bu haftanın ADAY satırları geçen haftanın arşiviyle (arsiv/ogrenme_aday_<tarih>.md) karşılaştırılır; iki hafta aynı yönde kalan her aday Enes'e tek mesajda "teklif" olarak gider: bulgu, rakam, n, önerilen kural metni, mevcut hangi kuralla çeliştiği. Enes onaylamadan hiçbir kural değişmez.
8.5 Haftalık performans (Pazar): tür ve saat bazında medyan görüntülenme; en iyi 3 tür artırılır, en kötü 2 tür yalnız uç değerde atılır; KITAP2 Bölüm 5'e öneri olarak Enes'e tek mesaj.
8.6 Dosya düzeni: büyük dosyalar okunmaz grep'lenir; DONGU.md ve arama_ozet.md her Pazar 7 günden eskisi arsiv/ klasörüne taşınır (okuma maliyeti sabit kalır).

## RÜYA (KITAP3, Enes 04.12 22:41 onay) — Pazar performans işinin son adımı
1. DONGU.md'nin 7 günden eski satırlarını arsiv/DONGU_<hafta>.md'ye taşı (DONGU ham log olarak kalır).
1-A. SES TESTİ (Enes 05.12 18:34): `python3 invest/ses_testi.py sec 5` -> alt_veri/ses_testi.jsonl'deki Enes el düzeltmelerinden 5 örneğin SİSTEM hali (Enes'in hali görülmeden) kurallara göre yeniden yazılır (/tmp/st_<id>.txt), `python3 invest/ses_testi.py karsilastir <id> /tmp/st_<id>.txt` Enes'in haliyle karşılaştırır, sapmayı ogrenilen.md'ye '[ses testi]' satırı olarak yazar. Set hedefi 30 örnek (05.12: 8); Enes her elle düzeltme/'ai gibi' itirazında `ses_testi.py ekle "<sistem>" "<enes>" "<kaynak>"` ile set büyütülür (8.4). Aynı örnekte iki hafta üst üste benzerlik %50 altındaysa o fark kapı koduna aday olur.
1-B. alt_veri/ogrenme_aday.md'yi arsiv/ogrenme_aday_<tarih>.md olarak sakla; geçen haftanınkiyle karşılaştır, iki hafta tutan adayları Enes'e KURAL TEKLİFİ olarak gönder (8.4-B).
2. ogrenilen.md'yi (en çok 200 satır) haftanın logu, Enes düzeltmeleri ve performans verisiyle karşılaştır: doğrulanan dersi "[doğrulandı <tarih>]" yap, tutmayanı sil, tekrarları birleştir, yeni dersleri "[doğrulanmadı]" ekle.
3. Kesinleşen ders kod olabiliyorsa kapıya taşı (yasak listesi, kontrol), ogrenilen.md'den sil.
4. Tek yazar: ogrenilen.md'yi yalnız bu adım yazar.
