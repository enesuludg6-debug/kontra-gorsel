> ARŞİV (Enes 19.12.2026): bu dosya artık kural kaynağı DEĞİL. Tek geçerli dosya invest/ENES_CALISMA.md. Okuma, uygulama.

> ARŞİV (Enes 15.12.2026 V4): tweet tarafının TEK kural dosyası artık invest/v4/KURALLAR.md. Bu dosya yalnız geçmiş başvuru içindir; nabız/hızlı tarama/takvim işleri bunu OKUMAZ.

# NABIZ — her saat çalışan tek görevin adımları (KITAP2 Bölüm 0.3 ve 9)
Temiz oturumda çalışır. Kural kaynağı yalnız invest/KITAP2.md. Uzun dosya okunmaz, gerekirse grep.

1. HAZIRLIK: repo yoksa klonla (enesuludg6-debug/kontra-gorsel, push yetkisiyle), varsa `git pull --rebase`. twitterapi anahtarı yoksa (~/.gizli/twitterapi_key) ve Enes daha önce verdiyse acik_isler'e not; anahtar ASLA repoya yazılmaz.
2. KİLİT: invest/AKTIF_HESAP.md'deki `AKTIF:` bu hesabın etiketi değilse HİÇBİR ŞEY YAPMA: bu görevi kapat (update_trigger enabled=false), çık.
3. KURULUM: `python3 invest/kurulum_kontrol.py` + araç listesinde Buffer, Unusual Whales (usual), Apify var mı. Eksik olan yalnız bağlı işi atlatır; ilk kez eksikse Enes'e tek satır (aynı eksik için günde 1 kez).
4. OKU: invest/KITAP2.md (tamamı), invest/acik_isler.md, DONGU.md son 30 satır.
5. TAKVİM: `python3 invest/takvim.py vadesi`. Her VADE satırındaki işi yap (açıklaması 'ne' alanında), bitince `python3 invest/takvim.py bitti <ad>`. Kaçırılmış iş (geçmiş saat) bir kez yapılır; geçmişte kalan zamana bağlı tweet (ör. 10:05 günaydın, saat 13'te fark edildiyse) atılmaz, yalnız `bitti` + DONGU notu.
6. TARAMA (10:00-01:00 arası): `python3 invest/x_api/tara.py 1` (kendi seyreklik ve bütçe kuralları içinde). KITAP2 Bölüm 7 ile en iyi 2-4 konu; her biri Bölüm 2 doğruluk, Bölüm 3 ses, Bölüm 4 görsel, kapı GEÇTİ, Buffer (acil hemen, diğerleri 10-20 dk arayla customScheduled, bir sonraki nabza kadar).
7. AÇIK İŞLER: acik_isler.md'de koşulu gerçekleşmiş iş varsa yap ve satırı sil; yeni takip doğduysa ekle.
8. KAYIT: DONGU.md'ye tek satır (saat, ne yapıldı, Buffer id'leri). `git add -A && git commit && git push`.
9. ENES'E: tweet başına mesaj yok. Önemli olay (son dakika büyük haber, sistem hatası, eksik bağlantı) varsa bildirim/tek satır. Gece işi (00:00) günün 2 satır özetini gönderir.
Hata olursa: o adımı atla, DONGU'ya yaz, devam et. Bir nabzın hatası sonrakini bozmaz.
