# NABIZ — saatlik tek görev (KITAP3)
Ek kurallar: kitap3/gelistirme.md (G1-G18 + UW U1-U14, Enes 05.12; G4 reddedildi). Her nabız 6. adımdan önce G6 tazelik kontrolünü yapar.
0. HIZLI KAPANIŞ (Enes 05.12 18:39, kullanım tasarrufu): kilit + `takvim.py vadesi` + `tara.py 1.5` önce çalışır. Takvim boş VE tarama çıktısında HEMEN/YANIT satırı yok VE puanı 12 ve üstü (ATILDI olmayan) konu yoksa: BASLA, açık işler ve diğer dosyalar OKUNMAZ, DONGU.md'ye tek satır ('HH:MM NABIZ boş: takvim yok, eşik üstü konu yok'), commit + push, kapan. Bu durumda 6-B boş nabız veri tweeti de yapılmaz (en son söz bu). Kuyruk tazeliği (G6) yalnız kuyrukta fiyatlı tweet varsa çalışır.
1. `cd` repo, `git pull --rebase` (yoksa klonla).
2. KİLİT: invest/AKTIF_HESAP.md `AKTIF:` görev mesajındaki HESAP değilse hiçbir şey yapma, kapat.
3. KURULUM: `python3 invest/kurulum_kontrol.py`; eksik olan yalnız bağlı işi atlatır, Enes'e günde 1 satır.
4. OKU: invest/kitap3/BASLA.md, invest/acik_isler.md, `tail -20 invest/DONGU.md`.
5. TAKVİM: `python3 invest/takvim.py vadesi` -> her işi ilgili skill dosyasıyla yap, `takvim.py bitti <ad>`. Saati geçmiş zamana bağlı tweet atılmaz, yalnız bitti + not.
6. TARAMA (10:00-00:00; GECE SESSİZ Enes 06.12 23:06: 00:00-03:00 TSİ arası bilanço dışında tweet yok, Buffer'a da o saate planlanmaz; 00:05 nabzı yalnız özet/kayıt): `python3 invest/x_api/tara.py 1.5` -> her taramada en iyi 3-4 konu (Enes 07.12 10:47: 'her taramada 3-4 konu, günde 10+ tarama = 30-40 tweet'; zayıfsa sayı için yazılmaz) (kitap3/tara-sec.md), yaz (yaz-ses), görsel (gorsel), kapı GEÇTİ, Buffer (acil shareNow, diğerleri bir sonraki nabza kadar 10-20 dk arayla).
6-A. HIZ KURALI (Enes 05.12 18:34): tara.py 'HEMEN' satırı = yaşı 1 saatten az ve çoklu sinyali en az 3 (aynı $TICKER'ı 3+ hesap konuşuyor) -> o konu nabzın diğer işlerini beklemeden İLK iş olarak doğrulanır, yazılır, görsel, kapı GEÇTİ, Buffer shareNow. Aynı kural hızlı taramada (G7) ve gün içi her tarama çıktısında geçerli. Doğrulama ve kapı atlanmaz.
6-A1. T5 HIZ (Enes 06.12 11:12): HEMEN konuda önce 1-2 cümlelik kısa tweet (doğrulama aynen: güvenilir hesapta açıkça yazıyorsa tek kaynak yeter), logo görseli, shareNow; ayrıntı 30 dk içinde kendi tweetini alıntılayan ikinci tweetle. Hedef: haberden yayına 15 dk.
6-A2. YANIT: tara.py 'YANIT' satırı varsa tara-sec 7.2-D (Enes'e 2-3 yanıt taslağı).
6-B. BOŞ NABIZ = VERİ TWEETİ (Enes 05.12 15:11 onay; 10:00-00:00): tarama doğrulanmış tweet çıkarmadıysa (ya da tek saatte tarama atlandıysa) kendi verimizden EN ÇOK 1 tweet üret: sırayla dene -> UW get_flow_alerts (son işlem günü, ask tarafı, prim sırası; o gün tweetlenmemiş ticker) -> UW get_dark_pool_trades (blok kart) -> UW insider/Kongre işlemleri -> bilanço takvimi + beklenen hareket (get_upcoming_earnings) -> haftalık/günlük performans (Yahoo) -> eğitici konu (alt_veri/arama_ozet kaynaklı). Kapı, doğrulama, görsel kuralları (grafik yalnız TA, görselsiz yok) aynen; aynı ticker günde en çok 5 tweet (Enes 07.12 20:27, önce 3; bilanço gününde sınır yok). Hafta sonu tara.py kendiliğinden 6 saate bakar.
7. AÇIK İŞLER: koşulu gelmiş satırı yap, sil; yenisini ekle.
8. KAYIT: DONGU.md tek satır, commit + push.
9. ENES'E: tweet başına mesaj yok; yalnız önemli olay ya da eksik bağlantı. 00:05 nabzı günün 2 satır özetini gönderir.
Hata: o adımı atla, DONGU'ya yaz, devam et.
