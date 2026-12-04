# ta-portfoy
Ne zaman: Enes'in gönderdiği TA fikri, ben olsam notları ve portföy işleri.

## BÖLÜM 6 — TEKNİK ANALİZ VE ENES'E ÖZEL NOTLAR (Enes 22:30 "gerisini sen tamamla")
6.1 TA fikrini Enes gönderir; sistem kendisi aramaz (tara.py TA sorgusu kapalı).
6.2 Gelen TA: seviyeler gerçek veride kontrol (Yahoo mumları; tutmayan seviye çizilmez, Enes'e kısa not). Grafik `tv_grafik.py --dikey` ile, kaynağınkinden farklı çerçevede (zaman dilimi ya da yakınlık, tercihen gösterge de). Kayıt x_api/ta_kaynak.jsonl (kaynak_cerceve + bizim_cerceve zorunlu), kapı `TA_TARAMA=<id>`. Metin: kendi gözlemimiz (kapanış, hacim, geri test), işlem fiili yok. Hemen atılır.
6.3 Enes'in kendi TradingView TA'sı (kişisel plan, kademe/stop/hedef) Enes'in elinde; sistem istenirse taslak + seviyelerin neden seçildiğini yazar (hangi gösterge ve zaman dilimi örtüşüyor).
6.4 "BEN OLSAM" NOTLARI (hafta içi açılış+30 ve kapanış-30, takvim: acilis_notu, kapanis_notu): portföy + en iyi 3-4 aday; temel (büyüme, marj, değerleme, revizyon) + teknik (EMA 21/50/200, RSI, hacim, seviye) + UW akış; profesyonel analist derinliğinde ama kısa: hisse başına 3-5 satır, seviye ve nedeni. Swap yalnız aday açıkça daha iyiyse. Grafik tv_grafik. Yalnız Enes'e, tweet değil. Portföy listesi: ENES_GORUS_PROFILI.md "Portföy:" satırı (sabah_analiz.py sec okur; Enes değiştirince bu satır güncellenir).
6.5 Kredi/kalite dengesi: notlar yalnız değişiklik olduğunda uzar; değişiklik yoksa "değişiklik yok, seviyeler aynı" tek satır (Claude kullanımı korunur).
