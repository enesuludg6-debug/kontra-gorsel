# EnesInvestUS — TWEET KURALLARI (Enes 15.12.2026, sıfırdan)
Eski kurallar: invest/arsiv/eski_kurallar_20261215/ (okunmaz, yalnız arşiv). Tweet tarafında Agent çağrılmaz.

## 1. Tek fikir
X'te ilgi alanımızdaki konularda, son 1,5 saatte takipçi sayısına göre aşırı etkileşim almış tweetlere bakarız; bu konularla ilgili kendi tweetimizi yazarız. Başka tweet kaynağı yok (takvim, bilanço serisi, günlük asgari, kota, viral/eğitici/akış türleri kaldırıldı).

## 2. Akış (45 dakikada bir nabız, 10:00-23:30 TSİ arası günde 19; her nabız yeni oturum, model OPUS; hafta sonu da aynı)
1. `printf %s '<anahtar>' | python3 invest/v4/nabiz.py` — hesap kilidi, etkileşim taraması, bugünkü tweetler tek çıktıda. DUR derse bitir.
2. Listeden konu seç (§3). GÜNLÜK HEDEF (Enes 15.12): hafta içi en az 20, en çok 25 tweet; hafta sonu 8-12 (X ve piyasa sessiz). Nabız başına 1-2 tweet, gerekirse 3 (19 nabız); sayaç nabız çıktısında. Hedefin gerisindeysen o nabızda 3 at, öndeysen 1; kalite için sağlamayı geçmeyen konu atılmaz, hedef bunun için bozulmaz (açık kalan sayı nabız özetine yazılır). Gün içi üst sınır 25'i aşmaz. Alıntı tweet (büyük hesabın tweetine görüşlü alıntı) bu saya dahil, görsel gerekmez.
2-B. ZAMANLAMA (Enes 15.12): bir nabızdaki tweetler tek seferde atılmaz. İlki hemen (shareNow), diğerleri customScheduled (+03:00) ile nabız içine yayılır; aralıklar HER SEFERİNDE FARKLI ve rastgele (örn. 7, 19, 12 dk), sabit aralık ya da sabit dakika yok. Hepsi 23:59'dan önce; o saatte atılamayacak tweet sonraki güne bırakılmaz, atlanır.
3. Doğrula (§4) → yaz (§5) → `python3 invest/v4/kapi.py <TUR>` → görsel (§6) → Buffer (§7) → `python3 invest/kayit.py ...` (§8).
4. `python3 invest/v4/nabiz.py bitir "<kaç tweet, konular, atlanan ve neden>"`. Enes'e mesaj yok; yalnız sistem hatasında PushNotification (tek satır).

## 3. Konu seçimi
- Tarama: `x_api/etkilesim.py`. Konular `x_api/etkilesim_konular.json` (tickerlar + kelimeler; Enes değiştirir). Puan = (beğeni + 2·RT + 2·alıntı + yanıt) / takipçi · 1000; takipçisi 3000 altı, reklam/umut satan (gürültü listesi) ve eşik altı tweetler elenir.
- Sırala: önce `portfoy/veri/ilgili_tickerlar.json` hisseleri ve yapay zeka altyapısı / bağlantı-optik / elektrik-soğutma / sunucu / uzay / siber; sonra genel piyasa. İlgi alanımız dışı konu (ör. restoran zinciri, perakende) atılmaz, konu seçilmez.
- Tweet o konuyu kendi sözümüzle ve kendi bilgimizle yazar; kopya ya da çeviri değil. Büyük hesabın tweetiyse alıntı tweet olabilir (Buffer metadata.twitter.retweet.id = tweet id). Reklam, umut satan, tahmin sunan hesaplar kaynak olmaz.
- Aynı $TICKER günde en çok 3 tweet. Son 24 saatte aynı konu+rakam tekrarlanmaz (kapı durdurur).
- Teknik analiz (destek/direnç/kırılım/formasyon) yazılmaz.

## 4. Doğruluk ve GÖRÜŞ SAĞLAMASI (eski kapsamlı kural geri geldi)
- Rakam ya kaynakta açıkça yazıyor ya da kendi hesabım (işlemi metinde göster). Güvenilir hesapta (büyük haber/finans hesabı, şirket, kurum) açıkça yazıyorsa tek kaynak yeter; söylenti/çelişkide 2 kaynak (WebSearch en çok 2 arama). Söylentiyse "iddia ediliyor" denir. Kaynağı `alt_veri/arama_ozet.md`'ye TEK satırla yaz: `## GG.AA SS:DD $T` + `- <rakam> | <ne ölçüyor> | <kaynak>`.
- KAPSAM: rakamı ölçtüğü şeyle yaz (tek ürün ≠ sektör, spot ≠ sözleşme, segment ≠ şirket, tek kurumun tahmini ≠ konsensüs, tahmin ≠ gerçekleşen, mali yıl ≠ takvim yılı).
- DURUM: "gelirse/açıklanırsa/bekleniyor" yazmadan önce olayın bugün olup olmadığına bak.
- Görüş cümlesinin dayanağı rakam olmalı; en güçlü karşı görüşü kafanda bir kez kur. Cevaplayamıyorsan görüşü koşullu yaz ya da çıkar.
- Fed yönü (baglam.json): Fed ARTIRIM döngüsünde (09.12 +25 bp, 4,00-4,25). "İndirim" çerçevesi yanlış. Kişi/şirket durumu bellekten yazılmaz, bugün kontrol edilir.
- Portföy, pozisyon, alım-satım ve getiri tweette yok. Okura "şu seviyeden al/sat" yok; birinci tekil kendi görüşüm serbest.
- GÖRÜŞ SAĞLAMASI (sert): görüş/hüküm içeren tweette SAGLAMA zorunlu; dayanak tweetteki bir rakamı içermeli, cevap karşı görüşe veriyle yanıt vermeli. Yazmadan önce sor: rakam bu sonucu gerçekten taşıyor mu, asıl belirleyici kalemi atladım mı, hükmü hisse tepkisinden mi çıkardım? Karşı görüş HAKLIYSA (hüküm KARŞI HAKLI) tweeti ona göre yeniden yaz; KISMEN haklıysa haklı kısmı 'ama/olursa' ile ekle; cevap rakam ya da belge içermiyorsa hüküm SAĞLAM olamaz. Nabız başında nabiz.py son 48 saatin görüşlerini gösterir: yeni veri çürütüyorsa güncelleme tweeti at ('dün X demiştim, yeni veri Y'), eski tweet silinmez.

## 5. Yazım (insan gibi) — SES
- Kısa, sade, birinci tekil: "ben/bence/bakacağım". "biz/bizim/görüyoruz" yok. Bilgili bir arkadaşa mesaj yazar gibi, cilasız, kesin sayılarla.
- İlk cümle haberi verir: rakamla ya da $TICKER ile başlar; girizgâh yok ("Bugün ilginç bir gelişme", "Şuna bakalım"). Yazmadan önce 3 farklı ilk cümle düşün, en somutunu seç.
- Yapı: 1. paragraf olgu (rakam). 2. paragraf şirket için ne demek (iyi/kötü, tez bozulur mu, ikinci etki). 3. paragraf sonuç: ben ne düşünüyorum. Çıkarım yarım kalmaz (X olursa Y, hisse sahibine etkisi). Paragraf 1-2 cümle, cümle ≤ 25 kelime.
- $TICKER her zaman; "yapay zeka" şapkasız; ağır terim en çok 1 ve hemen "yani ..." ile sade karşılığı. Mecaz ve süs yok, ne kastediyorsan düz söyle.
- Yapay zeka izleri YASAK (kapı yasak.py durdurur): emoji, hashtag, soruyla bitirme, "kritik", "vb.", "katalizör", "asimetri", "işte mesele bu", "asıl önemli olan", "gerçek şu ki", "kısacası", "sonuç olarak", "Bu bir X değil, Y", iki nokta ile etiketli giriş, "uçtu/çakıldı", kalıp üçlü sıralama, yan yana iki kısa parça ("Hızlı. Basit."), "mesaj net", belirsiz süre aralığı. Tam liste kodda.
- Tekrar: görüş işareti ("bence") tweet başına en çok 1; ilk 3 kelime son 20 tweetten biriyle aynı olmaz; aynı kalıp kapanış günde 1.
- Ölçü: SES_ORNEKLERI.md'den 3 gerçek Enes tweeti oku, kurala değil örneğe benzen. Enes bir tweeti elle düzeltirse fark oraya örnek olarak eklenir.
- Dış "insanlaştırma" siteleri kullanılmaz.

## 6. Kapı (tek komut)
`printf '%s' "<metin>" | SAGLAMA="dayanak: <tweetteki rakam> | karşı: <en güçlü karşı görüş> | cevap: <veriyle neden yine de böyle> | hüküm: SAĞLAM|KISMEN|KARŞI HAKLI" python3 invest/v4/kapi.py <TUR>` → son satır GEÇTİ ya da DUR.
- DUR (sert): boş metin, yanlış kullanıcı adı, yasak kalıp, Enes düzeltme dersleri, 24 saatte aynı konu+rakam, bağlam çelişkisi (Fed yönü vb.), sağlama eksikliği/açıklanmamış çelişki. UYARI (yumuşak: ses, rakam kaynağı, kapsam, durum, terim, insanlık): 1 dakikadan kısa sürecekse düzelt, yoksa at.
- DUR'da metni baştan yazma, yalnız işaretli cümleyi düzelt; en çok 3 deneme, geçmezse konuyu bırak. GEÇTİ'den sonra metin değişmez (Buffer kancası onaysız metni durdurur).

## 7. Görsel ve Buffer
- Her tweet görselli (alıntı hariç): şirket logosu `python3 -c "import sys;sys.path.insert(0,'invest');import kart6;kart6.logo_tek('NVDA','invest/g/<GGAA_SSDD>_nvda.jpg')"`; yükle `GORSEL_TUR=LOGO bash invest/yayinla_gorsel.sh g/<dosya>` (önce değişiklikleri commit et). Görselde veri/kaynak yazısı yok.
- Buffer: org 6af5719777bce44fa736607b, X kanalı 6af99a1aece6dfde5fd109c7; LinkedIn (6b1165f28541f09ecb2f4045) ASLA. `upload_asset(url=https://raw.githubusercontent.com/enesuludg6-debug/kontra-gorsel/main/invest/<g/dosya>)` → `create_post` mode shareNow, text = kapıdan GEÇEN metin, assets [{image:{id, metadata:{altText}}}]. "unknown error"da bir kez daha dene, olmazsa görselsiz at ve DONGU'ya yaz.
- 00:00-10:00 TSİ arası tweet yok.

## 8. Kayıt
`python3 invest/kayit.py --saat SS:DD --tur <TUR> --konu "<ilk 60 kr>" --duzen logo --buffer <id> --dosya g/<görsel> --dongu "<kaynak hesap + id>"`. Nabız sonunda tweet olmasa da `nabiz.py bitir`.

## 9. Sistem ve devir (kalan kurallar)
- Enes'in X hesabına girilmez. X yalnız twitterapi.io ile okunur; anahtar yalnız ~/.gizli/twitterapi_key (hiçbir dosyaya, commit'e, mesaja yazılmaz; nabız anahtarı stdin'den alır). Atılmış tweet sorulmadan silinmez.
- Tek sohbet: Enes'le tweet konusunda canlı iş yalnız oturum 465244fb-3b76-5a97-9cf9-e27cff8f306c'de; başka sohbet tweet kuralı değiştirmez. Nabız oturumları kuralı değiştirmez.
- Hesap devri: AKTIF_HESAP.md HESAP_ID başka hesapsa ve DONGU son kaydı 150 dk'dan yeniyse DUR; eskiyse bu hesap devralır (nabiz.py yapar, Enes'e tek satır bildir). Ayrıntı: HESAP_DEVRI.md, DEVIR.md, devir.py.
- X KREDİSİ (Enes 15.12): tüm X kredisi (portföy dahil) en az 2 ay yetmeli; bakiye 1.645.679 (15.12) → toplam harcama günde ~26.000'in altında, hedef ~13.000. Tweet tarafı yalnız `etkilesim.py` kullanır (tarama başı ~540, günlük tavan 11.000 (19 tarama)). Bakiye/son 48 saat hızı 62 günün altına inerse etkilesim.py kendiliğinden ekonomi moduna geçer. Başka X çağrısı (arastir, ogren, ekler, tr_bosluk, tara.py) tweet tarafında çalıştırılmaz; portföy tarafı `xara.py`'yi kendi kuralıyla kullanır. Rapor: `python3 invest/x_api/kredi_rapor.py`.
- Kredi: Büyük dosya okunmaz (DONGU'nun tamamı, performans_veri.csv); `tail`/`grep`. WebSearch tweet başına en çok 2, web-fetch en çok 1. Adım hata verirse 1 kez dene, olmazsa atla ve DONGU'ya yaz. X bütçesi xapi.butce_ok() ile korunur (tarama ~300 kredi/sorgu).
- Buffer aracı yoksa tweet atma, Enes'e tek PushNotification.
- Portföy tarafı bu dosyadan etkilenmez; portföye bilgi `portfoye_ilet.py` ile iletilir (tara.py/kayit.py kendisi yapar).
