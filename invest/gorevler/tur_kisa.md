# TUR — KISA TALİMAT (30.11 kural diyeti, Enes onayı; Anthropic: minimal prompt + örnekler)
Uzun kural listesi yerine bu sayfa + örnekler. Yasaklar ve doğruluk KODDA (yayin_kontrol.sh); burada tekrar edilmez. Ayrıntı gerekirse `grep` ile gorevler/tur.md ve skills/*.md.

1. DURUM: `bash invest/tur_basi.sh <mesajdaki HESAP>` (kilit) + `python3 invest/durum.py` (bugün ne atıldı, ne zamanlı, açık hata) + `python3 invest/hareket_radari.py`.
2. KONU (en çok 3 arama; sonuçların yalnız kullanılacak 3-5 satırını `alt_veri/arama_ozet.md`'ye yaz, ham sonucu tekrar okuma):
   son dakika > hareket radarı > saati gelen kaynak avı (skill enes-kaynak-avi) > plan öncelikleri. Aynı konu bugün varsa farklı açı ya da atla.
   Kişi/şirket durumu geçiyorsa o gün güncel kaynak (kural 126). Her rakam 2 kaynak ya da "civarı".
3. FİKİR TARAMASI: aynı konuda X'te daha iyi görüş var mı (1 arama, kural 129); varsa kendi cümlemizle kat.
4. YAZ: önce `invest/ornekler.md` örneklerini oku, onların sesiyle yaz. Kısa konu kısa (≤500), çok veri/neden-sonuç uzun (1500+). Düz Türkçe, mecaz yok, şirket adı ilk geçişte "Ad ($TICKER)".
5. GÖRSEL: veri/grafik/teknik/tablo -> kart (`K4.tema_sec()`, kart türü son 5'te 1 kez); tek karşılaştırmalı son dakika/soru -> kartsız. AKIS kartlı.
6. KAPI: `bash invest/yayin_kontrol.sh <TÜR> <KALIP> < metin` GEÇTİ -> Buffer (zamanlama serbest; sıradan tweetler 15-40 dk arayla, son dakika hemen).
7. KAYIT: `kalite.py kaydet` + `kayit.py` + `durum.py`. Sıradaki turu send_later ile kur (mesaj şablonu gorevler/tur.md sonu, etiket mesajdaki). Enes'e yalnız istenirse ya da önemli bir şey varsa yaz.
KURAL DEĞİŞİKLİĞİ yaparken: önce `python3 invest/kapi_test.py` KAPI TEST TAMAM olmalı.
