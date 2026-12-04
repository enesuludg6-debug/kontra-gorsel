# ENESINVESTUS KURAL KİTABI v2 (sıfırdan, Enes ile bölüm bölüm; başlangıç 04.12.2026 22:06)
Durum: YAZILIYOR. Bitene kadar eski sistem çalışır; bitince tek kaynak bu dosya olur, eski kural dosyaları silinir.

## BÖLÜM 0 — MİMARİ (onaylı, Enes 04.12 22:06 "a olsun")
0.1 TEK KAYNAK REPO: kurallar, takvim, açık işler, durum repoda. Sohbet geçmişi, hafıza ve kurulu görevler geçicidir; hiçbir bilgi yalnız onlarda tutulmaz.
0.2 TAKVİM VERİDİR (`takvim.json`): her işin adı, sıklığı ve BİR SONRAKİ KESİN TARİH-SAATİ (Europe/Istanbul) yazılı. İş çalışınca sıradakini kendisi hesaplayıp yazar. Yeni hesap/sohbet tarihi asla bugünden yeniden hesaplamaz, dosyadakini aynen kullanır. Tek seferlik işler (bilanço, takip) de saatiyle burada.
0.3 TEK NABIZ: hesabın tek tekrarlayan görevi saatlik "nabız"dır. BAĞIMSIZ OTURUMDA çalışır (her saat temiz oturum; sohbete bağlı değil). Her çalışmada: repoyu çek, kilidi kontrol et, kurulum kontrolü, takvimde vakti gelmiş ve kaçırılmış işleri yap, Buffer'a saatli kur, günlüğe yaz, push. Dakikası önemli işler (bilanço +1/+6/+30) ayrı tek seferlik görevdir ama takvimde de yazılıdır.
0.4 HER ÇALIŞMA SIFIRDAN: kurulum kontrolü (repo, bağlayıcılar, twitterapi anahtarı, ağ izinleri) her nabızda çalışır; eksik varsa yalnız o bağımlı işi atlar, Enes'e tek satır bildirir, sistem durmaz. Boş hesapla dolu hesap aynı kitapla çalışır.
0.5 TEK YAZAN: `AKTIF_HESAP.md`'deki hesap/oturum dışında kimse tweet atmaz, push etmez; başka bir hesabın nabzı bunu görünce kendi görevini kapatır.
0.6 AÇIK İŞLER (`acik_isler.md`): yarım kalan, takip bekleyen her iş tarih/koşuluyla buraya yazılır, bitince silinir. Her nabız ve her yeni sohbet ilk iş okur.
0.7 DEVİR TEK KOMUT ("devral"): kilidi al, nabzı kur (yoksa), takvimdeki tek seferlik işleri yazılı saatleriyle kur. Kaç kez çalışırsa çalışsın sonuç aynı (çift görev, kayıp iş yok). Eski hesap bir sonraki uyanışta susar.
0.8 SOHBETİN ROLÜ: ana sohbet Enes ile konuşma yeridir (TA fikirleri, istek tweetler, yanıt taslakları, kural değişiklikleri). Rutin işleri nabız yapar. Enes "ne oldu" derse günlükten özet verilir; önemli olay nabızdan bildirimle gider.

## BÖLÜM 1 — HESAP VE SINIRLAR (onaylı, Enes 04.12 22:09)
1.1 Hesap EnesInvestUS (@eufinans), Türkçe, ABD borsası.
1.2 Ana alan: yapay zeka (çip, bellek, ağ, bulut, veri merkezi, yazılım), yapay zekanın enerjisi (nükleer, şebeke, $VST $CEG $OKLO vb.), robotik ve insansı robotlar, siber güvenlik, kuantum, uzay, savunma teknolojisi, Nasdaq ve büyük teknoloji, bunları etkileyen makro. Biyoteknoloji, banka, tüketim, kripto yalnız büyük piyasa olayında (sektör rotasyonu, BTC 50 bin gibi).
1.3 Enes'in X hesabına hiçbir şekilde girilmez; tıklama, beğeni, yanıt, takip yok. X yalnız twitterapi.io ile okunur.
1.4 Yayın yalnız Buffer, yalnız X kanalı (6af99a1aece6dfde5fd109c7, org 6af5719777bce44fa736607b). LinkedIn (6b1165f28541f09ecb2f4045) asla.
1.5 Portföy, pozisyon, alım-satım tweette hiç geçmez; portföy tweetini Enes atar.
1.6 Okura al/sat tavsiyesi yok; sistem tweetlerinde seviyede işlem fiili ("eklerim", "çıkarırım") yok.
1.7 Atılmış tweet sorulmadan silinmez; Enes'in sildiği tweet o "sildim" demeden yeniden atılmaz.
1.8 SİSTEM ATAR: haber, veri, bilanço, opsiyon akışı, sektör, GEX, sabah dörtlüsü, Enes'in gönderdiği TA fikirlerinden "seviye ve gözlem" tweetleri.
1.9 ENES ATAR: yanıtlar (taslak sistemden), portföy tweetleri, kendi TradingView TA'sı (kişisel plan: kademe, stop, hedef; işlem fiili yalnız onun elinden), kendi atacağı taslaklar. TASLAK SAYISI VE UZUNLUĞU SINIRSIZ (Enes 22:09 "sınırlama olmasın, uzun veya kısa ne gerekiyorsa"): iyi tartışma/görüş fırsatı çıktıkça gönderilir, kota yok.
1.10 Model her zaman Opus.
1.11 Enes'in en son sözü kitabın önündedir; sonra kitap güncellenir.

## BÖLÜM 2 — DOĞRULUK VE KAYNAK (Enes 04.12 22:12 düzeltmeleriyle; 2.1-B ve 2.6 bütçe ayarı onay bekliyor)
2.1 Her rakam doğrulanır. İzlenen listedeki ya da güvenilir haber hesabındaki X gönderisinde açıkça yazıyorsa tek kaynak yeter.
2.1-B [ONAY BEKLİYOR] Bilanço rakamı ayrıca şirketin kendi basın bülteniyle karşılaştırılır.
2.2 Söylenti dili ("reportedly", kaynaksız "sources say") ya da çelişkide 2 kaynak; çelişki sürerse rakam yazılmaz.
2.3 Kaynak ve rakam tweetten önce `alt_veri/arama_ozet.md`'ye; kapı orada olmayan rakamı durdurur.
2.4 Kişi/şirket durumu (CEO, anlaşma, ürün) her seferinde bugün kontrol edilir, bellekten yazılmaz.
2.5 TUTARLILIK: yazmadan önce aynı konuda son 7 günde yazılanlar ve Enes'in düzeltmeleri okunur (DONGU, arama_ozet, enes_duzeltme). Ayrı bağlam dosyası yok (Enes: "2.5 yeter").
2.6 GÖRÜŞTEN ÖNCE X: görüş içeren tweetten önce o hisse hakkında X'te ne konuşulduğuna bakılır (en az 2 hesap, iyimser + kötümser). Önce o saatin tarama verisi kullanılır (ek kredi yok); yetmezse tek hedefli arama (~300 kredi). Koşul: kredi en az 2 ay yetmeli (Enes 22:13 onay). Bütçe: sabit tavan yok; günlük bütçe = bakiye / hedef bitişe kalan gün (hedef = son yükleme + 60 gün, şu an 02.02.2027; xapi.gunluk_butce). ABD açılışı öncesi (10:00-16:59) tarama 2 saatte bir.
2.7 Yalnız bildiklerimizi yazarız; tutmayan eski tahminimizden ya da hatamızdan tweette bahsedilmez (Enes 22:12 "sadece bildiklerimiz olsun").
