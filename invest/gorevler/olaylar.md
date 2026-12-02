# Günün olayları 10:30 (ABD borsası açık her hafta içi gün, kural 166 — Enes 02.12 10:32)
Günün İLK tweeti. Örnek biçim Enes'in 02.12 attığı liste; aynısını yazmak zorunda değiliz, kendi konseptimize göre seçeriz.
1. git pull. ABD tatili/borsa kapalıysa (takvim.md, kural 37) tweet yok, kapan.
2. Kaynaklar (iki kaynakla teyit): invest/takvim.md, UW get_upcoming_earnings / get_market_events (ToolSearch 'unusual'), WebSearch "earnings today <tarih>" + "economic calendar today". Şirketin kendi IR duyurusu varsa en güçlü kaynak.
3. Seçim (en çok ~12 satır): ABD makro veri (TÜFE, ÜFE, istihdam, ADP, ISM, PCE, Fed konuşması/kararı, Hazine ihalesi önemliyse); bilançolarda önce YZ/yarı iletken/siber/uzay/yazılım ve büyük şirketler, perakende/banka yalnız büyükse. Önemsiz kalemi koyma.
4. Saatler TSİ (ET + 8 saat; ABD yaz saatinde +7). Biçim:
   Bugünün önemli olayları (TSİ)
   <saat> <veri adı>
   (boş satır) Açılış öncesi / <saat> $TICKER ...
   (boş satır) Kapanış sonrası / <saat> $TICKER ...
   (boş satır) 1-2 cümle 'Bence gecenin ana olayı ...' + neden. Soru işaretiyle bitirme.
   Listede şirket adı yazma, yalnız $TICKER (109-B + parantez sınırı). Emoji yok (155).
5. Görsel: kart6.logo_sira([en önemli 2-4 ticker]) orijinal logolarla (162); dosya adı g/olaylar_<GGAA>.jpg, commit+push sonra Buffer.
6. Kapı: `bash invest/yayin_kontrol.sh gunun-olaylari E < metin` GEÇTİ. shareNow (10:30). Kayıt kayit.py, DONGU '- 10:3x GÜNÜN OLAYLARI ...', push.
7. Bu tweet atıldıysa 11:00 civarı eski kural 83 'Bugünün önemli olayları' listesi tekrar ATILMAZ.
