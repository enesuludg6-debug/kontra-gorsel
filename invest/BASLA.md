# YENİ SOHBET / YENİ HESAP BAŞLANGIÇ MESAJI (güncel 01.12.2026, kural 146)
## Aynı hesapta yeni sohbet (etiket aynı, ör. E)
HESAP=E. EnesInvestUS hesabını yönetmeye devam et; bu sohbet artık ana sohbet. enesuludg6-debug/kontra-gorsel reposunu ekle (push) ve klonla; invest/YONETICI.md 5. bölüm "Aynı hesapta yeni sohbet" adımlarını harfiyen uygula: (1) `python3 invest/oturum.py al <bu sohbetin session_id>` + push (eski sohbet susar), (2) list_triggers'ı BÜTÜN SAYFALARIYLA al (next_cursor bitene kadar), (3) `python3 invest/devir.py tasi <session_id>` -> listedeki her görevi AYNI at (UTC), AYNI ad, AYNI mesajla send_later kur, kurulunca eskisini delete_trigger ile sil, (4) `devir.py kontrol` SÜREKLİLİK TAMAM demeli. Sonra TERCIHLER.md, KURAL_DIZINI.md, tur_kisa.md ile yönetmeye devam et. Bütün mesajlar bu sohbete.
## Yeni hesaba geçince (etiketi bir harf ilerlet: E -> F)
HESAP=F. Yeni hesaba geçtim. enesuludg6-debug/kontra-gorsel reposunu ekle (push) ve klonla, invest/YONETICI.md 5. bölüm "Yeni hesap" adımlarını uygula: `python3 invest/devir.py hazirla F --kilit` (AKTIF_HESAP F olur), `python3 invest/oturum.py al <bu sohbetin session_id>`, Buffer bağlı mı kontrol et, listedeki BÜTÜN zincirleri, tek seferlik işleri (kayıtlı tam saatleriyle) ve turu HESAP=F ile kur, `devir.py kontrol` SÜREKLİLİK TAMAM demeli, değişen yetenekleri kartla öner. Sonra TERCIHLER.md, KURAL_DIZINI.md ve tur_kisa.md'ye göre yönetmeye devam et. Bütün mesajlar bu sohbete.

---- eski sürüm 30.11 (başvuru) ----
# YENİ SOHBET / YENİ HESAP BAŞLANGIÇ MESAJI (güncel 30.11.2026)
## Aynı hesapta yeni sohbet (etiket aynı, ör. E)
HESAP=E. EnesInvestUS hesabını yönetmeye devam et. enesuludg6-debug/kontra-gorsel reposunu ekle ve klonla; invest/YONETICI.md, invest/TERCIHLER.md, invest/KURAL_DIZINI.md ve invest/gorevler/tur_kisa.md dosyalarını oku ve harfiyen uygula. Önce list_triggers ile mevcut görevleri gör; `python3 invest/devir.py hazirla E` listesindeki eksik olanları kur (çift kurma). Bütün mesajlar bu sohbete.
## Yeni hesaba geçince (etiketi bir harf ilerlet: E -> F)
HESAP=F. Yeni hesaba geçtim. enesuludg6-debug/kontra-gorsel reposunu ekle ve klonla, invest/YONETICI.md 5. bölümdeki "Yeni hesap" adımlarını uygula: `python3 invest/devir.py hazirla F --kilit` (AKTIF_HESAP F olur), Buffer bağlı mı kontrol et, listedeki bütün zincirleri, işleri ve turu HESAP=F ile kur, `devir.py dogrula`, değişen yetenekleri kartla öner. Sonra TERCIHLER.md, KURAL_DIZINI.md ve tur_kisa.md'ye göre yönetmeye devam et. Bütün mesajlar bu sohbete.

---- eski sürüm (başvuru) ----
# YENİ SOHBET / YENİ HESAP BAŞLANGIÇ MESAJI (Enes 29.11 10:50)
## Aynı hesapta yeni sohbet
HESAP=D. EnesInvestUS hesabını yönetmeye devam et. enesuludg6-debug/kontra-gorsel reposunu ekle ve klonla, sonra invest/YONETICI.md (özellikle 9. bölüm), invest/TERCIHLER.md ve invest/KURAL_DIZINI.md dosyalarını oku ve harfiyen uygula (kural 124, sınırsız yetki). Önce list_triggers ile mevcut zamanlanmış görevlere bak; "Otomatik paylaşım turu" ve "Sabit: ..." görevleri varsa yenisini KURMA, yalnız eksik olanı kur (python3 invest/sonraki.py hepsi). Bütün mesajlar bu sohbete.
## Yeni hesaba geçince (etiketi bir harf ilerlet: D -> E)
HESAP=E. Yeni hesaba geçtim. enesuludg6-debug/kontra-gorsel reposunu ekle ve klonla, invest/YONETICI.md (5. ve 9. bölüm), invest/TERCIHLER.md ve invest/KURAL_DIZINI.md dosyalarını oku, "Yeni hesap" adımlarını uygula: invest/AKTIF_HESAP.md dosyasını "AKTIF: E" yap ve pushla, Buffer bağlı mı kontrol et (değilse bana söyle), sonra python3 invest/sonraki.py hepsi çıktısındaki bütün zincirleri ve "Otomatik paylaşım turu"nu mesajlarda HESAP=E yazarak kur. Sonra invest/YONETICI.md'ye göre hesabı yönetmeye devam et. Bütün mesajlar bu sohbete.

- KURAL 148-4-C ALINTI = METNİN SONUNA LİNK: alıntı tweetinde metnin en sonuna boş satırdan sonra https://x.com/i/status/<ID>; assets boş. DOĞRULANDI (01.12 13:36 Enes: 'şimdi oldu'): link yöntemi X'te alıntı olarak görünüyor. KESİN: Buffer'da metadata.twitter.retweet ASLA kullanılmaz (ne alıntı ne retweet için).

- KURAL 152 KULLANICI ADI (Enes 01.12 15:25: 'kullanıcı adımı yanlış yazmışsın, bir daha aynı hatayı yapma'): Enes'in X kullanıcı adı @eufinans (ad: Enes Uludağ). 'EnesInvestUS' yalnız iç proje/dosya adı; hiçbir görselde, metinde, imzada kullanıcı adı olarak YAZILMAZ. Kartlar kullanıcı adını yalnız invest/hesap.py KULLANICI'dan alır; kapı metinde @EnesInvestUS görürse DURDURUR. Yeni hesap devrinde hesap.py güncellenir.
