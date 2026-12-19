> KAPATILDI (Enes 19.12.2026): portföy tarafı bir daha asla çalışmaz. Bkz. portfoy/DURDURULDU.md.

# Portföy görevleri (v2, 14.12.2026)

Kural: `sistem/10_MOTOR.md`. Eski görev listeleri `arsiv_v1/gorevler.md`'de.

## Görevler
| Ad | Zaman (TSİ) | Ne yapar |
|---|---|---|
| Portföy: motor | Her gün 07:43 (yeni oturumlu sabit görev, trig_01RrFHUw; eski zincir 15.12 kapatıldı) | Motor: makro, haber ve tez sağlığı, takvim modülleri (bilanço, rakip, veri, haftalık, derin, çeyreklik), bilginin değerine göre 1 sektör + 2 hisse, muhakeme, sentez, karar, mesaj |
| Portföy: hisse hattı | Her gün 15:12 (kuruldu 16.12) | 10 §9: yalnız 2 hisse oturumu; kuyruk bitince kendini durdurur |
| Portföy: telafi nöbetçisi | 09:19, 13:19, 19:19 (Sonnet, önce betik) (tekrarlayan; kuruldu 15.12, trig_0111cMxFpgowbS7w3AZTPsg8) | 10 §8: başarısız portföy görevlerini yeniden çalıştırır, kopan motor zincirini kurar, yarım işleri (veri/yarim_isler.csv) bitirir; eksik yoksa sessiz |
| Portföy: olay <ad> | Veri yayınından ~45 dk sonra, tek seferlik | ABD makro verisi (TÜFE, ÜFE, PCE, istihdam) aynı gün; motor takvimden en geç 3 gün önce kurar |

Kapatılanlar (14.12): genel kontrol, X taraması, derin kontrol, rakip bilanço ORCL ve MU/JBL, FOMC ve META/CLS, COHR/SITM/AMZN, NVT/ALAB/VRT, DELL, CRDO ve AVGO, 13F, çeyreklik inceleme. İşleri motorun modülleridir; görevler silinmedi, devre dışı bırakıldı.

## Mesaj şablonları
- Günlük zincir: `HESAP=<etiket>. PORTFÖY: GÜNLÜK MOTOR (v2) ...` (tam metin `invest/alt_veri/zamanli_isler.json` ve 10 §1).
- Olay: 10 §6.

## Kilit ve ayrı sohbet
- **Kilit:** `invest/AKTIF_HESAP.md` AKTIF satırı mesajdaki HESAP etiketiyle aynı değilse hiçbir şey yapılmaz. Kural 146 oturum kilidi portföyde uygulanmaz.
- **Ayrı sohbet:** portföy mesajları tweet sohbetine gelmez. Devirde portföy sohbeti `list_triggers` ile "Portföy:" görevlerini kendi oturumuna taşır (send_later, aynı ad, zaman ve mesaj; HESAP etiketi güncellenir; eski görev silinir). Her kurulum `invest/devir.py kaydet` ile kaydedilir.
