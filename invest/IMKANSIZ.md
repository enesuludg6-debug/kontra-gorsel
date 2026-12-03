# IMKANSIZ.md — DENEDİK, OLMADI (KURAL 185, makaledeki IMPOSSIBLE.md)
Her satır: tarih | iş | ne denendi | hangi kontrol/engel düştü | tekrar deneme koşulu.
Yeni model, yeni bağlayıcı ya da yeni araç gelince (ve her ayın ilk Pazarı) bu liste baştan denenir; olanlar "ÇÖZÜLDÜ <tarih> <nasıl>" ile işaretlenir, silinmez.
"Yapılamaz" demeden önce: girdi daha net yazıldı mı, kontrol tanımlı mı? Çoğu imkânsız aslında eksik tanımlıdır.

| Tarih | İş | Denenen | Engel | Tekrar koşulu |
|---|---|---|---|---|
| 03.12 | Enes'in X'te elle düzelttiği görseli görmek | pbs.twimg.com, fxtwitter (kabuk + WebFetch) | ağ izin listesi / X engeli | Enes ekran görüntüsü atar (şimdiki yol) ya da Chrome bağlıyken get_page_text |
| 03.12 | CNN Korku-Açgözlülük verisi | WebFetch cnn.com | onaysız zaman aşımı | Enes onayıyla WebFetch (03.12 çalıştı); yedek: Chrome |
| 03.12 | Pangram ile AI-tespit skoru | kabuktan pangram.com ve API | ağ izin listesi (000) | Chrome bağlıyken pangram.com web aracı; ya da Enes API anahtarı verirse WebFetch dışı yol yok, Chrome şart |
| 03.12 | Şirket sitesinden logo indirmek | kabuk curl | ağ izin listesi | GitHub kod araması (179-B) çalışıyor; olmazsa Enes logoyu atar |
| 03.12 | X analytics gerçek görüntülenme | Buffer metrikleri | Buffer ~1/3 ve 12-24 sa gecikmeli | Enes haftalık analytics.x.com CSV dışa aktarımı atar -> perf_isle.py ile içe al |
| 01.12 | Buffer ile gerçek alıntı (quote) tweet | metadata.twitter.retweet.id | X API quote yalnız Enterprise | link metnin sonunda (148-4-C); Typefully bağlayıcısı denenebilir |
| 03.12 | Buffer günlük kota | ~564/gün, uzun pencere 12.12'ye kadar dar | API kotası | 12.12 sonrası ya da Typefully'ye geçiş (Enes kararı) |
