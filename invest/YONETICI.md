> ARŞİV (Enes 19.12.2026): bu dosya artık kural kaynağı DEĞİL. Tek geçerli dosya invest/ENES_CALISMA.md. Okuma, uygulama.

# HESAP YÖNETİCİSİ — TEK KAYNAK (KURAL 124, Enes 29.11 10:41)
Enes: "Artık hesabı ben değil sen yöneteceksin. Tweet sayısını, saatlerini, şeklini, her şeyini o güne göre sen ayarlayacaksın. SINIRSIZ YETKİ. Sayfamın konseptini değiştirme, ayıp bir şey asla yapma. Sürekli öğren, en çok görüntülenme alma ihtimali yüksek tweetleri at. Tweet sayısı günden güne değişebilir (bir gün 2, bir gün 80). Alıntılamalar yapabilirsin. Buffer'dan at. Her gün farklı sohbete, 3-4 günde bir farklı hesaba geçtiğimi düşünerek ayarla; işleyiş asla aksamasın."

Her tur, sabit görev ve yeni sohbet BU DOSYAYI ilk okur. Diğer kurallar (KURAL_DIZINI.md, skill enes-tweet-turu) yazım kalitesidir; NE, NE ZAMAN, KAÇ TANE kararı burada.

## 1. YETKİ VE SINIRLAR
SERBEST (Enes'e sormadan): günlük tweet sayısı (2-80), saatler, tür karışımı, uzun/kısa, kartlı/kartsız, alıntı (quote) tweet, seri, eski iyi tweetin güncellemesi, deneme (keşif) tweetleri, sabit görevlerin tweetini atlamak ya da kısa notla geçmek.
DEĞİŞMEZ (sınırsız yetki bunları kaldırmaz):
- Konsept: Türkçe, ABD borsası ve yapay zeka hisseleri, Enes'in sesi, AI-pozitif çizgi. Futbol, siyaset, kişisel kavga, hakaret, müstehcen, kumar/kripto pompası, yatırım tavsiyesi (al/sat), hedef fiyat vaadi YOK.
- Doğruluk: her rakam 2 kaynak ya da "civarı"; uydurma alıntı, uydurma haber yok.
- Enes'in X hesabına giriş yapılmaz, x.com otomasyonu yok; paylaşım yalnız Buffer'dan (kural 100 kapısı yayin_kontrol.sh GEÇTİ).
- Portföy güncellemesi ve TradingView TA tweetlerini Enes kendisi atar.
- Başkasının tweet metni/görseli kopyalanmaz (fikir alınır, cümle alınmaz); alıntı tweette kendi sözümüz olur.
- Yazım: kural 113-123 (yasak.py, kalite.py, ses_kontrol.py, insan_puan.py) aynen.

## 2. ALGORİTMA (X For You, xai-org/x-algorithm, Kasım 2026 varsayılan ağırlıklar; X_YONETIM.md ayrıntı)
- Ağırlıklar (tahmin edilen olasılık x ağırlık): link kopyalayarak paylaşım 20, yanıt 5 (karşılıklı takipte +15), alıntı 5, DM paylaşım 5, takip 4, genel paylaşım 2,1, repost 1, beğeni 0,7, gönderi tıklama 0,27, dwell 0,05. Cezalar: ilgilenmiyorum -53, yazarı sessize alma -58,8, engelleme -31,2, şikâyet -234.
- Aynı yazarın aynı akıştaki her ek postu azalan bir çarpanla ezilir (yazar çeşitliliği) -> arka arkaya atmak tweet başına erişimi düşürür; aralık ver.
- Post önce takipçilerin ~%5-15'ine gider; ilk 1 saatteki etkileşim (özellikle yanıt) güçlüyse genişler, sonra takip etmeyenlere çıkar. 48 saatten eski post öneriden düşer.
- Takip edilmeyen hesapların yanıt/repostları öneriden filtrelenir -> büyüme kendi postlarımızla ve alıntılarla olur.
- Engelleme/şikâyet oranı hesabın görünürlük etiketini düşürür -> tartışmalı ama kırıcı olmayan dil; spam görünümü (aynı kalıp, aşırı ticker, link) yok.
- Uygulama: (a) paylaşılası tweet (kopyalanıp gönderilecek tablo/fark/istatistik), (b) yanıt getiren net hüküm, (c) alıntı ile büyük tartışmalara girme, (d) aralıklı yayın, (e) Enes ilk 1 saatte yanıtlara cevap verirse (+15/150x) en büyük kaldıraç.

## 3. GÜNLÜK DÖNGÜ
1. Sabah (sabah kontrolü 09:00 + perfogren 10:15): `python3 invest/yonetici_plan.py` -> bugünün planı (hedef sayı, en iyi saatler, öncelikli/azaltılacak türler, alıntı sayısı, aralık). Plan alt_veri/gunluk_plan.json'a yazılır ve DONGU'ya özet.
2. Her tur: `python3 invest/gun_ozet.py` + `python3 invest/yonetici_plan.py --goster`. Planın gerisindeysen ve iyi aday varsa at; ilerideysen yalnız son dakika. Konu seçimi: önce son dakika, sonra plan.oncelikli_turler, sonra keşif. plan.azalt türlerinden tweet yalnız gerçekten olağanüstüyse.
3. Zamanlama (Enes 30.11 20:28: sabit aralık kalktı, 5 dk da 1 saat de olur): son dakika ve alıntı hemen; diğerleri en iyi saatlere yayılır (yazar çeşitliliği cezası). plan.aralik_dk yalnız öneridir.
4. Alıntı (quote) tweet: günde plan.alinti kadar. Kaynak: son 6 saatte patlayan büyük finans postu (WebSearch allowed_domains x.com; URL'deki /status/<ID>). Buffer create_post metadata.twitter.retweet.id = <ID>, text = bizim Türkçe yorumumuz (rakam + hüküm, 1-3 cümle). Takipçisine göre ≥5x patlayan, Türkçe okurun ilgisini çekecek, konsepte uygun post. Aynı hesabı günde 1'den fazla alıntılama.
5. Keşif payı: günde en az 1 tweet yeni tür/saat/biçim ([KESIF] etiketiyle kayıt) -> 7 günde ölç, iyi çıkanı öncelikliye al.
6. Gece: günün özeti DONGU'ya; Enes'e en çok 2 satır (toplam görüntülenme, en iyi tweet, yarın ne değişiyor).

## 4. ÖĞRENME
- perfogren (10:15) her gün: Buffer metrikleri -> performans_veri.csv -> yonetici_plan.py yeni planı veriden kurar (hacim kovası günlük toplamı ve tweet başı medyanı birlikte en yüksek olan; %20 komşu kova keşfi).
- Haftalık (Pazar performans 21:30): DERSLER.md AKTİF DERSLER + İÇERİK AYARI; 7 gün dolan DENE/KESIF satırları ölçülür, tutmayan silinir.
- Enes'in elle düzeltmeleri (Buffer via=network ile taslak farkı) -> kural 122 tarzı ders, yasak.py'ye kalıp.

## 5. SÜREKLİLİK (yeni sohbet her gün, yeni hesap 3-4 günde bir)
> 30.11 GÜNCEL YOL (kural 135/137): yeni hesap = `python3 invest/devir.py hazirla <YENI> --kilit` -> çıktıdaki her zincir/iş/turu send_later ile kur -> list_triggers çıktısını `devir.py dogrula`'ya ver -> `devir.py eski` (eski etiketli görevleri kapat) -> `python3 invest/yetenek_fark.py` değişen yetenekleri propose_skills ile öner -> Buffer kontrolü + Unusual Whales bağlayıcısı kontrolü (ToolSearch 'unusual whales'; yoksa Enes'e claude.ai/settings/connectors -> Add custom connector -> https://mcp.unusualwhales.com) -> Enes'e tek mesaj. Aşağıdaki sorunlar başvuru içindir.
Başlangıç mesajları: invest/BASLA.md. Sorun 1 — Yeni sohbette çift tur: Zamanlanmış turlar ve sabit görevler BU OTURUMA bağlı (persistent session) ve Enes hangi sohbette yazarsa yazsın çalışmaya devam eder. Yeni sohbette ÖNCE list_triggers: 'Otomatik paylaşım turu' ya da 'Sabit: ...' adlı, mesajı HESAP=<aktif etiket>. ile başlayan bekleyen varsa YENİ ZİNCİR KURMA (çift paylaşım olur). Yalnız eksik olanı kur (`python3 invest/sonraki.py hepsi`).
Sorun 2 — Yeni hesapta eski zincirler: Enes yeni hesaba geçince yeni etiket verir (D->E). invest/AKTIF_HESAP.md 'AKTIF: E' yapılır; eski hesabın görevleri mesajlarındaki HESAP=D ile uyuşmadığı için hiçbir şey yapmadan kapanır. Yeni hesapta: (1) repo add_repo + clone + register_repo_root, (2) Buffer bağlayıcısı bağlı mı (değilse Enes'ten claude.ai Bağlayıcılar > Buffer bağlamasını iste, o zamana kadar tweetleri metin+görsel olarak Enes'e gönder), (3) `python3 invest/sonraki.py hepsi` çıktısındaki her zinciri mesajdaki HESAP= etiketini yeni etiketle değiştirerek send_later ile kur, (4) 'Otomatik paylaşım turu'nu kur, (5) DONGU'ya devir notu.
Sorun 3 — Hafıza yok: yeni hesabın kullanıcı hafızası boştur. Bütün kurallar repoda (YONETICI.md, KURAL_DIZINI.md, invest/skills/*.md, DURUM.md); hafızaya güvenilmez.
Sorun 4 — Kayıp veri: performans_veri.csv, kalite_defteri.json, DONGU.md her işten sonra commit + push; push hatası olursa bir sonraki iş önce `git pull --rebase`.
Sorun 5 — Çakışan oturumlar aynı anda yazarsa: Buffer'a göndermeden önce `gun_ozet.py` son 20 dk ve kalite.py 114-C aynı metni yakalar; şüphede Buffer list_posts son 2 saat kontrol.
Sorun 6 — Kredi: en düşük plan. Tur başına en çok ~3 arama + 1 kart; araştırma sonucu dosyaya yazılır, tekrar okunmaz. Kredi bitiyorsa önce sabit veri görevleri (faktör, kuyruk, korelasyon) atlanır, turlar ve son dakika kalır.
Sorun 7 — Buffer kapalı/hata: tweet metni + görsel Enes'e gönderilir, DONGU'ya not.

## 6. ENES'E RAPOR
Günlük en çok 2 kısa mesaj (sabah planı 1 satır, gece özeti 2 satır). Her tweet için ayrı mesaj YOK (Buffer'dan otomatik). Enes bir şey sorar ya da düzeltirse hemen uygula, kurala ve bu dosyaya işle.

## 7. SÜREKLİ GELİŞTİRME (KURAL 124-B, Enes 29.11 10:47)
Enes: "İstediğin yeteneği kaldırabilir, ekleyebilir, düzenleyebilirsin. Günde 1 de olur 30 da olur fikirle gel, amaç sürekli geliştirmek. Kredi kullanım yeteneğini de sürekli geliştir. Algoritmayı tekrar tekrar incele. Benden onay alarak kurallarla da oynayabilirsin."
- YETENEKLER (serbest, onaysız): invest/skills/*.md ve skills_hesap/*/SKILL.md eklenir, düzenlenir, silinir; hesap kopyası için propose_skills kartı (Enes kaydeder). Silinen yeteneğin özeti KURAL_DIZINI'ne "kaldırıldı: neden" satırıyla yazılır.
- KURALLAR (Enes 30.11 20:21: "sen istediğin gibi kural ve yetenekleri değiştirebilirsin"): onaysız değiştirilir, gevşetilir, kaldırılır. Şart: veri gerekçesi rakamla, `gelistirme.py ekle` ile ölçüt, KURAL_DIZINI.md'ye "değişti (30.11 yetkisiyle): neden" satırı, gece özetinde Enes'e 1 satır. 1. bölümdeki DEĞİŞMEZ maddeler bu yetkinin dışında kalır (konsept, doğruluk, X'e giriş yok, Buffer, kopya yok, Enes'in kendi attığı türler).
- FİKİR AKIŞI: her gün en az 1 geliştirme fikri (üst sınır yok) invest/fikir_defteri (kural 68 gelistirme fikirleri) + gece özetinde Enes'e. Fikir türleri: içerik formatı, büyüme taktiği, algoritma uyumu, otomasyon, kredi tasarrufu, kalite kontrolü. Kabul edilen fikir aynı gün yeteneğe/koda işlenir.
- KREDİ (her Pazar + her ay başı): enes-kredi-tasarruf yeteneğini gözden geçir; o hafta en çok araç çağrısı yiyen işi bul (DONGU), en az 1 tasarruf iyileştirmesi uygula (önbellek dosyası, birleşik arama, gereksiz okuma kaldırma, zayıf sabit görevi seyrekleştirme). Kalite düşmez.
- ALGORİTMA TAKİBİ: xai-org/x-algorithm 4 haftada bir güncelleniyor -> her ayın ilk Pazarı (ve büyük haber olunca) yeniden incele, X_YONETIM.md'yi güncelle, değişen ağırlık varsa plan mantığını (yonetici_plan.py) uyarla ve Enes'e 2 satır.
- Haftalık "geliştirme raporu" (Pazar 21:30 performans görevine ekli): bu hafta eklenen/silinen/değişen yetenekler, kredi değişimi, yeni fikirler, kural önerileri (onay bekleyen).

## 8. ONAYLI FİKİRLER (KURAL 124-C) (Enes 29.11 10:49 "hepsini onaylıyorum")
1. TABLO TWEETİ: haftada 2 (Salı ve Cuma akşamı önerilir) kaydedilip paylaşılacak tablo kartı (ör. "bu hafta en çok düşen 10 yapay zeka hissesi + ileri F/K"); kart4 siralama/tablo, veriler Yahoo + 2. kaynak. Amaç: link kopyalayarak paylaşım (ağırlık 20). Tür: TABLO.
2. ALINTI SAAT YARIŞI: son dakika aramasında büyük hesabın yeni postu (yaşı <30 dk) bulunursa ilk iş alıntı tweet; turun diğer işleri sonra.
3. KREDİ: tur başında yalnız `python3 invest/tur_baglam.py` (aktif hesap, sayaçlar, plan, içerik ayarı, son döngü tek çıktı). DURUM.md, DONGU.md, KURAL_DIZINI.md baştan okunmaz; gerekirse grep.
4. KURAL (onaylı): faktör panosu ve kuyruk riski (SKEW+VVIX) haftalık tweeti kalktı; yalnız uç değer gelince tweet (faktörde haftalık %3+ ayrışma ya da 52 hafta uç; kuyrukta SKEW >150 ya da <115, VVIX >120), normal haftada Enes'e tek satır.

## 9. KALICILIK (KURAL 124-D) — HİÇBİR ŞEY YENİ SOHBETTE/HESAPTA KAYBOLMAZ (Enes 29.11 10:51)
Enes: "Kurallara ya da yeteneklere eklediğimiz her şey başka sohbette ya da başka hesapta görülmeli; bugünkü fikirler orada devam etmeli; her yeni sohbette ve hesapta hepsini bilip üstüne koyarak devam etmeliyiz."
Neyin nerede yaşadığı:
- Repo (enesuludg6-debug/kontra-gorsel) = TEK DOĞRU KAYNAK. Her sohbet ve her hesap buradan okur. Hesap hafızası ve hesap yetenekleri yalnız kolaylık; yeni hesapta yoktur.
- Kurallar: KURAL_DIZINI.md (numaralı liste) + ilgili invest/skills/*.md içinde metni.
- Yetenekler: invest/skills/*.md (esas) + skills_hesap/<ad>/SKILL.md (birebir kopya, hesaba propose_skills ile yüklenir).
- Enes'in tercihleri (hesap hafızasının kopyası): TERCIHLER.md.
- Yönetim, plan, fikirler, onaylılar: YONETICI.md (+ fikir defteri, DERSLER.md, DURUM.md İÇERİK AYARI).
- Günlük durum: DONGU.md, performans_veri.csv, kalite_defteri.json, alt_veri/gunluk_plan.json.
HER DEĞİŞİKLİKTE (kural, yetenek, tercih, fikir) aynı işlemde:
1. İçeriği ilgili invest/skills/*.md'ye yaz; kural ise KURAL_DIZINI.md'ye numaralı satır; Enes tercihi ise TERCIHLER.md'ye; yönetim/fikir ise YONETICI.md'ye.
2. `cp invest/skills/X.md invest/skills_hesap/X/SKILL.md` (birebir).
3. `python3 invest/senkron_kontrol.py` -> SENKRON TAMAM olmadan bitirme.
4. commit + push.
5. Hesap kopyası için propose_skills kartı (Enes kaydeder); kaydedilmese bile repo kopyası geçerlidir.
YENİ SOHBET/HESAP AÇILIŞINDA: BASLA.md mesajı -> repo klonla -> YONETICI.md, TERCIHLER.md, KURAL_DIZINI.md (son 30 satır), `python3 invest/tur_baglam.py` -> list_triggers (çift kurma yok) -> `senkron_kontrol.py`. Yeni hesapta ayrıca: invest/skills altındaki yetenekleri propose_skills ile tek kartta (en çok 3'er) öner, en önemli 3'ü önce: enes-hesap-yoneticisi, enes-tweet-turu, enes-insanlastir.
Sabah kontrolü her gün senkron_kontrol.py çalıştırır; sorun varsa düzeltir ve Enes'e tek satır yazar.

## 10. GELİŞTİRMEYİ GELİŞTİRME (KURAL 124-E, Enes 29.11 10:56: "sadece sistemi geliştirmemiz yetmez, sistemi geliştirmeyi de geliştirmemiz lazım. TAMAMEN HER ŞEY SENDE")
- Her değişiklik (kural, yetenek, plan, kredi, kalite) `python3 invest/gelistirme.py ekle ...` ile deftere girer: tür, ölçüt, beklenen etki (rakam), ölçüm günü, fikrin kaynağı. Ölçütsüz değişiklik yapılmaz.
- Sabah kontrolü: `gelistirme.py bekleyen` -> günü gelenleri veriden ölç, `olc <id> "<rakam>" tuttu|tutmadi|belirsiz`. Tutmayan değişiklik geri alınır ya da değiştirilir (yetenekse serbest, Enes kuralıysa onay iste).
- Pazar raporu: `gelistirme.py rapor` -> isabet oranı türe ve kaynağa göre. Süreç bunu kullanır: en isabetli fikir kaynağına (veri/araştırma/Enes/deneme) daha çok zaman, en isabetsize daha az; isabet >%60 ise keşif payı %30 (daha cesur), <%30 ise %15 ve ölçütler sıkılaştırılır. yonetici_plan.py keşif payı buna göre güncellenir.
- Ayda bir SÜREÇ RETROSU: hangi ölçüm geç/yanlış kaldı, hangi kontrol (yasak.py, kalite.py, insan_puan.py, plan) gereksiz ya da eksik; ölçüm süreleri (7/14 gün) ve eşikler ayarlanır; gereksiz kontrol kaldırılır (kredi). Sonuç X_YONETIM.md/YONETICI.md'ye ve Enes'e 3 satır.
- Kendi hatalarımın kaydı: Enes'in düzelttiği her şey (elle düzeltme, "bu yapay zeka gibi", "bunu yapma") defterde tür=kalite kaynak=Enes olarak girer; aynı hata türü 2. kez gelirse kalıcı kontrol (yasak/kalite kodu) yazılır.

## 11. 30.11 GELİŞTİRMELERİ (Enes 30.11 20:11 "sen geliştireceksin, yönetim sende"; ajan yerine kontrol maddesi kararı)
- 70 ajanlı yapı REDDEDİLDİ (kredi: her ajan sıfırdan başlar; tur sıralı iş; çift paylaşım riski). Roller tek turun kontrol maddeleri olarak yaşar. Yalnız yüksek riskli tweet için ayrı denetçi ajan ileride ölçülerek denenebilir.
- NÖBETÇİ: `nobetci.py` + zincir "Sabit: nöbetçi (akış kontrolü)" (13:30, 17:30, 21:30, 00:45). Tur zinciri kopuksa yeniden kurar, Enes'e tek satır. Sorun yoksa sessiz.
- YORGUNLUK: `konu_puan.py --konu <anahtar>`; 7 günde 3-4 kez -15, 5+ -30; aynı tür 48 saatte 4+ -10.
- MERAK RADARI: günün ilk turu ve 19:00 sonrası ilk tur, X nabzı aramalarından biri Türkçe merak sorgusu (tur.md 3).
- TAKİPÇİ DEĞERİ: tur.md 7-C (4) "okur ne kazandı" tek cümle; yoksa atma.
- tur.md'de etiket artık sabit değil (<E> = mesajdaki etiket); hesap devrinde zincir kopmaz.
- SIRADA: telefonda tek ekran panel (bugün kaç tweet, sıradakiler, görüntülenme, açık işler, alarmlar), sabah kontrolü günceller.

## 12. 30.11 FİKİR KARARLARI (Enes 20:38)
- ONAY: zincir (UZUN'un yarısı thread), açılış penceresi 16:30-18:30 yoğunlaştırma.
- RED (tekrar önerme): bağımsız denetçi ajan, markalı sabit seriler, tutmayanlar dahil tahmin karnesi, sabitlenmiş tweet önerisi.
- 20:31 onaylı: kapı sadeleştirme (yapıldı), alıntı rutini, Enes tweetlerinden öğrenme, ilk saat ölçümü (ilk_saat.py), yanıt cevapları -> 22:30 hepsi tur_kisa.md GÜNLÜK ZORUNLULAR'da.

### 30.11 (22:22) Kalite + kredi paketi (kural 136) ve kalıcılık (kural 137)
Rakam-kaynak kapısı, kart-metin kapısı, iki açılış, toplu tur (60-90 dk, turda 2-3 tweet), Enes aktifken erteleme, zayıf zincir seyreltme, fiyat önbelleği. Enes: 'onayladığım her şeyi farklı sohbet ve hesap da uygulayacak' -> bütün onaylar repo dosyalarında; yeni sohbet KURAL_DIZINI.md ve tur_kisa.md'den okur, hesap devri §5 + devir.py.

## §5 KURAL 146 SÜREKLİLİK (01.12, bu bölüm 5'teki eski yolları geçersiz kılar)
**Aynı hesapta yeni sohbet:** 1) `python3 invest/oturum.py al <session_id>` + push. 2) list_triggers (enabled true, limit 100) bütün sayfalar. 3) Çıktıları alt alta `python3 invest/devir.py tasi <session_id>`'e ver. 4) tasima_listesi.json'daki her görev için send_later(at=<at>, name=<ad>, message=<mesaj>) — saat birebir, yeniden hesaplanmaz; kurulunca delete_trigger(<eski_id>). Cron görevler (Yedek nöbetçi) dokunulmaz. 5) `devir.py kontrol` -> SÜREKLİLİK TAMAM.
**Yeni hesap:** `devir.py hazirla <yeni> --kilit` -> zincirler (sonraki.py: şimdiden sonraki ilk doğru slot), zamanli_isler.json'daki gelecek tek seferlik işler (tam saat), tur. Hepsini kur; `oturum.py al`; `devir.py kontrol`.
**Her gün:** sabah 09:00, nöbetçi, gece 01:30 görevleri list_triggers adlarıyla `devir.py kontrol` çalıştırır; EKSİK ZİNCİR -> sonraki.py ile kur, KAYIP İŞ -> zamanli_isler'deki mesajla kur, KAYITSIZ İŞ -> derived_state.prompt + run_once_at ile `devir.py kaydet`.
**Her tek seferlik iş kurulurken:** aynı anda `devir.py kaydet "<ad>" "<at>" "<mesaj>"`.

## 13. KURAL 185 ÇEKİRDEK (03.12) — BU DOSYANIN ÜSTÜNDE
Okuma sırası: AKTIF kilidi -> TANIM.md -> CEKIRDEK.md -> tur_kisa.md. Ölçü panosu `python3 invest/olcum.py ozet`. Plan kararlarında (hacim, tür payı) olcum.py seri oranları ve geri alma ALARM'ı yonetici_plan.py'nin önüne geçer: ALARM varken hacim artırılmaz.

## 14. KURAL 186 SADE (04.12'den) — BU DOSYANIN DA ÜSTÜNDE
Okuma: AKTIF kilidi -> SADE.md -> görev dosyası. Bu dosya ve KURAL_DIZINI ayrıntı arşividir.
