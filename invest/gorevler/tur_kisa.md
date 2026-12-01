# TUR — KISA TALİMAT (30.11 kural diyeti, Enes onayı; Anthropic: minimal prompt + örnekler)
Uzun kural listesi yerine bu sayfa + örnekler. Yasaklar ve doğruluk KODDA (yayin_kontrol.sh); burada tekrar edilmez. Ayrıntı gerekirse `grep` ile gorevler/tur.md ve skills/*.md.

1. DURUM: ÖNCE `python3 invest/enes_aktif.py kontrol` -> ERTELE ise turu 30 dk sonraya kur ve bitir (136-E). Sonra `bash invest/tur_basi.sh <mesajdaki HESAP>` (kilit) + `python3 invest/durum.py` (bugün ne atıldı, ne zamanlı, açık hata) + `python3 invest/hareket_radari.py`. Fiyat/ortalama gerekiyorsa YALNIZ `python3 invest/fiyat.py T1 T2` (20 dk önbellek, 136-G); aynı veriyi web'de tekrar arama.
2. KONU (TOPLU TUR 136-D: bu turda 2-3 güçlü konu seç, aramaları birlikte yap; en çok 4 arama; sonuçların yalnız kullanılacak 3-5 satırını `alt_veri/arama_ozet.md`'ye yaz, ham sonucu tekrar okuma):
   son dakika > hareket radarı > saati gelen kaynak avı (skill enes-kaynak-avi) > plan öncelikleri. Aynı konu bugün varsa farklı açı ya da atla.
   Kişi/şirket durumu geçiyorsa o gün güncel kaynak (kural 126). Her rakam 2 kaynak ya da "civarı". Tweette kullanılacak HER rakamı kaynağıyla arama_ozet.md'ye yaz: kapı kaynağı olmayan rakamı durdurur (136-A).
3. FİKİR TARAMASI: aynı konuda X'te daha iyi görüş var mı (1 arama, kural 129); varsa kendi cümlemizle kat.
4. YAZ: önce `invest/ornekler.md` örneklerini oku, onların sesiyle yaz. İLK SATIR (136-C): iki farklı açılış yaz, `printf '%s' "<satır>" | python3 invest/insan_puan.py` ile ikisini ölç, hook kütüphanesine yakın ve puanı yüksek olanı seç. Kısa konu kısa (≤500), çok veri/neden-sonuç uzun (1500+). Düz Türkçe, mecaz yok, şirket adı ilk geçişte "Ad ($TICKER)".
5. GÖRSEL: veri/grafik/teknik/tablo -> kart (`K4.tema_sec()`, kart türü son 5'te 1 kez); tek karşılaştırmalı son dakika/soru -> kartsız. AKIS kartlı.
6. KAPI: `bash invest/yayin_kontrol.sh <TÜR> <KALIP> < metin` GEÇTİ -> Buffer. Son dakika shareNow; turdaki diğer tweetler customScheduled ile önümüzdeki 60-90 dk'ya yayılır (aralık serbest, ama aynı dakikaya iki tweet koyma; saat başı tweet sınırı YOK (kural 139 Enes 01.12 13:28 kaldırdı)). Kart ile metin rakamı farklıysa kapı durdurur (136-B).
7. KAYIT: `kalite.py kaydet` + `kayit.py` + `durum.py`. Sıradaki turu 60-90 dk sonraya (`python3 -c "import random;print(random.randint(60,90))"`; zamanlanmış tweetlerin bitişinden sonra) send_later ile kur + `python3 invest/devir.py kaydet` (mesaj şablonu gorevler/tur.md sonu, etiket mesajdaki). Enes'e yalnız istenirse ya da önemli bir şey varsa yaz.
GÜNLÜK ZORUNLULAR (Enes onaylı; `python3 invest/durum.py` eksikleri gösterir, eksik varsa o turda öncelik):
- OPSİYON AKIŞI (AKIS) günde ≥1, HER ZAMAN kendi kartımızla; BİRİNCİL kaynak Unusual Whales bağlayıcısı (mcp__unusual__*, kural 140), ikincil 10 akış hesabı + WhalesFlowRadar (skill enes-opsiyon-akisi).
- UW PAKET (145, skill enes-uw-icerik KURAL 145): tur başında ALARM TARAMASI (get_flow_alerts portföy+izleme); günün ilk turunda dünkü akışlar için OI TEYİDİ; 22:30 sonrası ilk turda NET AKIŞ; S&P ±%1,5 günlerinde GÜN İÇİ GEX; bilanço günlerinde BİLANÇO KARTI; her akış tweetini `akis_karne.py ekle` ile kaydet.
- UW HER ÖZELLİK (144): `python3 invest/uw_format.py oner` -> önerilen formatlardan olağandışı veri olan varsa turda 1 tweet; atınca `uw_format.py kaydet <KOD>`.
- UW İÇERİK (142): günde ≥2 Unusual Whales içerik tweeti (biri KARANLIK HAVUZ), formatlar ve saatler skill enes-uw-icerik tablosunda; o saatin formatına bak, olağandışı rakam varsa at. Kongre/Trump/seçim verisi YOK.
- SABAH ANALİZİ (141): her gün 10:20 ayrı görev; turda aynı hisseyi o gün tekrar ele alma, analiz dosyasındaki bulguları konu adayı olarak kullan.
- TA-STİL teknik tweet günde ≥2 (hafta içi biri ≥19:00, biri ≥23:00); stil_cizim.py grafiğiyle. Temel+teknik fikir kaynakları X_NABIZ.md (Mj4Stocks dahil).
- UZUN tweet denemesi (7 gün, günde ~4; yarısı zincir/thread); açılış penceresi 16:30-18:30 yoğun.
- ALINTI: günde plan kadar; son 6 saatte patlayan konsepte uygun büyük finans postu (Buffer metadata.twitter.retweet.id) + 48 saat kendi en iyi tweetimizi yeni veriyle alıntı (gece özeti seçer).
- İLK SAAT: 50-90 dk önce atılan tweetler için Buffer get_post -> `python3 invest/ilk_saat.py kaydet <id> <görüntülenme> <dk>`; `ilk_saat.py rapor` ZAYIF ise o düzeni gün içinde tekrar etme, GÜÇLÜ ise aynı konuda devam/alıntı.
- YANIT CEVAPLARI: nöbetçi ve gece özeti, en çok görüntülenen tweetlerimize gelen yanıtları x.com aramasıyla bulur; cevap gerektiren 1-2 tanesine taslak cevap Enes'e gider (Enes kendisi atar; X'e giriş yok).
- ÇEŞİTLİLİK: kart teması `K4.tema_sec()`, kart türü son 5'te 1 kez; aynı ifade aynı gün iki tweette yok (127-B); mecaz ve yapay zeka kalıbı yok (125/127/128, yasak.py).
- ENES TWEETLERİNDEN ÖĞRENME: perfogren her gün Enes'in kendi tweetlerini (Buffer via=network) okur, duruşu ENES_GORUS_PROFILI.md'ye, yazım farkını yasak.py/ornekler.md'ye işler.
KURAL DEĞİŞİKLİĞİ yaparken: önce `python3 invest/kapi_test.py` KAPI TEST TAMAM olmalı.

## KURAL 147 (Enes 01.12 13:12 onayı)
- 147-1 DÜZELTME KAPISI: Enes bir tweeti silerse/düzeltirse dersi `python3 invest/duzeltme_kontrol.py ekle "<yasak regex>" "<istisna regex>" "<mesaj>"` ile ekle; yayin_kontrol.sh her tweette uygular. Ayrıca TERCIHLER.md + ENES_GORUS_PROFILI.md'ye satır.
- 147-2 GÖRÜŞ ÖN-ONAYI: tür SONUC/TEZ/gorus ya da metinde "teyit", "dip", "zirve", "trend döndü" gibi kesin hüküm varsa VE `enes_aktif.py kontrol` son 20 dk'da Enes aktif diyorsa: taslağı SendUserMessage ile Enes'e gönder ("10 dk içinde itiraz etmezsen atılacak"), Buffer'a customScheduled şimdi+10 dk kur. Enes itiraz ederse edit_post/delete_post. Enes aktif değilse normal akış.
- 147-3 HER TWEET KARTLI: kartsız tweet yalnız (a) Enes'in kendi sesiyle kısa taslak, (b) alıntı tweet, (c) son dakika ilk 5 dk. Diğer tüm tweetlerde kart zorunlu.
- 147-12 UW NABIZ 1/gün (hafta içi, seans içi 19:00-22:30 TSİ, bir turda): get_market_sector_tide (Technology, Communication Services, Industrials, Utilities) + piyasa geneli -> net call/put primi; "bugün opsiyon parası nereye akıyor" kartı (kart4.siralama). Tür UW-NABIZ.

## KURAL 148 (Enes 01.12 13:16 onayı)
- 148-1 TL BAZLI GETİRİ: aylık/haftalık özet, 4 grafik ve getiri içeren her sıralama kartına TL satırı/sütunu: `python3 invest/tl.py <başlangıç> <bitiş> T1 T2...` (USD/TRY Yahoo + 2. kaynak TCMB/haber). Metinde en fazla bir TL cümlesi ("TL bazında ise ...").
- 148-4 HİKÂYE ZİNCİRİ: her yeni fikir tweeti `hikaye.py ekle <id> <buffer> [x_id] "<özet>"`; devamı (OI teyidi, bilanço sonucu, karne, güncelleme) `hikaye.py son <id>` ile bir öncekini metadata.twitter.retweet.id olarak ALINTILAR. X id yoksa Buffer get_post ile al (yoksa alıntısız at, sonra doldur). Açık hikâyeler her tur `hikaye.py liste` ile kontrol edilir.
- 148-5 TÜR KOTASI: her Pazar performans görevinde `python3 invest/tur_kota.py` -> alt_veri/tur_kota.json; turlar konu seçerken kota +1 türlere öncelik, -1 türleri azaltır (sabit veri zincirleri hariç).
- 148-8 ALTIN SAATLER: 11:00-11:40 ve 14:00-14:40 TSİ günün EN GÜÇLÜ iki tweetine ayrılır (sabah analizi 1. sırası, AKIS, UZUN, hikâye devamı). Bu aralıklara zayıf tür (BILANCO-DETAY, cagri, veri paketi) konmaz; sabit görev o saate düşerse içerik bir sonraki tura kayar.

- KURAL 148-4-B ALINTI + GÖRSEL BİRLİKTE OLMAZ (01.12 13:32 Enes: 'alıntılamamışsın'): Buffer'da metadata.twitter.retweet.id ile birlikte görsel (assets) gönderilince X'te tweet ALINTI OLMADAN, normal kartlı tweet olarak çıkıyor (NVDA cevap tweeti 6b0ea1ff). Kural: alıntı tweetlerinde assets BOŞ (kart yok; alıntılanan tweetin kartı görünür). Kart şartsa alıntı yerine kartlı tweet at ve metinde 'dünkü tweetimde' gibi bağ kur. Hikâye zinciri, 48 saat kendi alıntı, OI teyidi, karne alıntıları buna uyar.
