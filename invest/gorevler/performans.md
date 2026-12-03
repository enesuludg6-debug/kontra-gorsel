# Performans raporu + ders sistemi, Pazar 21:30 (kural 14, 22a, 26)
> KURAL 124-E: `python3 invest/gelistirme.py rapor` -> isabet oranına göre süreci ayarla (keşif payı, fikir kaynağı ağırlığı); ayın ilk Pazarı süreç retrosu.
> KURAL 124-B (29.11): bu görev aynı zamanda HAFTALIK GELİŞTİRME RAPORU (YONETICI.md 7): yetenek değişiklikleri, kredi tasarrufu iyileştirmesi (en az 1 uygula), yeni fikirler, onay bekleyen kural önerileri; ayın ilk Pazarı X algoritma yeniden incelemesi (X_YONETIM.md).
Buffer son 7 gün includeMetrics (dosyaya yaz, python ile işle) → performans_veri.csv + performans.md eksiklerini doldur. `python3 invest/ders_analiz.py` (28 gün) + gerekiyorsa `--test`: DERSLER.md protokolüne göre gözlem→aday→aktif, çelişki/deney kararları, 4 haftalık yeniden test. `periyot.py kontrol karisim_onerisi` UYGUN ise karışım önerisi (Enes onayı ister) + `yap`. Pazar karne sistemi özeti (periyot: karne_sistemi_ozet). Enes'e: rapor (türe/saate/düzene göre, en iyi/kötü 5) + "bu hafta öğrendiklerim" 3-5 madde (eklenen/silinen/çatışan ders). performans.md "Haftalık raporlar", DONGU "PERFORMANS HAFTALIK: ...", push. Tweet yok. periyot: performans_raporu.
SONRA SİSTEM DENETİMİ (kural 36g): zincirler (`python3 invest/sonraki.py hepsi` vs list_triggers), DURUM.md boyu (100 satır üstü → eski bölümler arsiv/), HATA_GUNLUGU + TA-FARK tekrarları → O-xxx, skill kopyası/DEVIR_TAM kural numarası uyumu; `python3 invest/ta_ek.py --karne` seviye karnesi. Enes'e 3-5 madde.

- (30.11 BAŞARISIZ İÇERİK) `python3 invest/icerik_ogren.py basarisiz 7`: en kötü 5 tweetin nedeni; tekrar eden neden (tür/saat/düzen) varsa DERSLER.md'ye ders + plan ayarı; Enes'e raporda 2 satır.

- (30.11 HAFTALIK KARNE, Enes onayı) Pazar: `python3 invest/icerik_ogren.py gunluk` (7 gün) + `gelistirme.py rapor` + basarisiz 7 -> DURUM.md 'HAFTALIK KARNE GG.AA' (tutan tür/saat, sonuçlanan deneyler, gelecek hafta değişenler, en çok 8 satır) ve panel_veri.py + panel güncellemesi; Enes'e 3 satır.
- (136-F) Pazar karnesinde `python3 invest/zincir_karne.py uygula`: 21 günde ort. <0,7x ve >=3 tweet olan sabit zincir iki dönemde bire iner, >=1,0x olan geri açılır. Değişeni karne mesajında Enes'e yaz.
- (145-14) Pazar: `python3 invest/akis_karne.py rapor` + `python3 invest/uw_format.py oner` -> haftalık karnede UW format çeşitliliği ve akış isabeti.

- KURAL 148-5: `python3 invest/tur_kota.py` çalıştır, sonucu performans raporuna ve Enes mesajına tek satır ekle.
- (185-B) Pazar: Enes'e tek satır 'X Analytics > Gönderiler > dışa aktar (CSV) atarsan haftanın gerçek sayılarıyla karar veririm.' CSV gelince performans_veri.csv'ye gerçek görüntülenme olarak işle, olcum.py seri bununla karar verir.
