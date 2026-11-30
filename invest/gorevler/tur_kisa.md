# TUR — KISA TALİMAT (30.11 kural diyeti, Enes onayı; Anthropic: minimal prompt + örnekler)
Uzun kural listesi yerine bu sayfa + örnekler. Yasaklar ve doğruluk KODDA (yayin_kontrol.sh); burada tekrar edilmez. Ayrıntı gerekirse `grep` ile gorevler/tur.md ve skills/*.md.

1. DURUM: ÖNCE `python3 invest/enes_aktif.py kontrol` -> ERTELE ise turu 30 dk sonraya kur ve bitir (136-E). Sonra `bash invest/tur_basi.sh <mesajdaki HESAP>` (kilit) + `python3 invest/durum.py` (bugün ne atıldı, ne zamanlı, açık hata) + `python3 invest/hareket_radari.py`. Fiyat/ortalama gerekiyorsa YALNIZ `python3 invest/fiyat.py T1 T2` (20 dk önbellek, 136-G); aynı veriyi web'de tekrar arama.
2. KONU (TOPLU TUR 136-D: bu turda 2-3 güçlü konu seç, aramaları birlikte yap; en çok 4 arama; sonuçların yalnız kullanılacak 3-5 satırını `alt_veri/arama_ozet.md`'ye yaz, ham sonucu tekrar okuma):
   son dakika > hareket radarı > saati gelen kaynak avı (skill enes-kaynak-avi) > plan öncelikleri. Aynı konu bugün varsa farklı açı ya da atla.
   Kişi/şirket durumu geçiyorsa o gün güncel kaynak (kural 126). Her rakam 2 kaynak ya da "civarı". Tweette kullanılacak HER rakamı kaynağıyla arama_ozet.md'ye yaz: kapı kaynağı olmayan rakamı durdurur (136-A).
3. FİKİR TARAMASI: aynı konuda X'te daha iyi görüş var mı (1 arama, kural 129); varsa kendi cümlemizle kat.
4. YAZ: önce `invest/ornekler.md` örneklerini oku, onların sesiyle yaz. İLK SATIR (136-C): iki farklı açılış yaz, `printf '%s' "<satır>" | python3 invest/insan_puan.py` ile ikisini ölç, hook kütüphanesine yakın ve puanı yüksek olanı seç. Kısa konu kısa (≤500), çok veri/neden-sonuç uzun (1500+). Düz Türkçe, mecaz yok, şirket adı ilk geçişte "Ad ($TICKER)".
5. GÖRSEL: veri/grafik/teknik/tablo -> kart (`K4.tema_sec()`, kart türü son 5'te 1 kez); tek karşılaştırmalı son dakika/soru -> kartsız. AKIS kartlı.
6. KAPI: `bash invest/yayin_kontrol.sh <TÜR> <KALIP> < metin` GEÇTİ -> Buffer. Son dakika shareNow; turdaki diğer tweetler customScheduled ile önümüzdeki 60-90 dk'ya yayılır (aralık serbest, ama aynı dakikaya iki tweet koyma). Kart ile metin rakamı farklıysa kapı durdurur (136-B).
7. KAYIT: `kalite.py kaydet` + `kayit.py` + `durum.py`. Sıradaki turu 60-90 dk sonraya (`python3 -c "import random;print(random.randint(60,90))"`; zamanlanmış tweetlerin bitişinden sonra) send_later ile kur + `python3 invest/devir.py kaydet` (mesaj şablonu gorevler/tur.md sonu, etiket mesajdaki). Enes'e yalnız istenirse ya da önemli bir şey varsa yaz.
KURAL DEĞİŞİKLİĞİ yaparken: önce `python3 invest/kapi_test.py` KAPI TEST TAMAM olmalı.
