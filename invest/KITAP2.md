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
