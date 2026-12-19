> ARŞİV (Enes 19.12.2026): bu dosya artık kural kaynağı DEĞİL. Tek geçerli dosya invest/ENES_CALISMA.md. Okuma, uygulama.

# EnesInvestUS — V4 TEK KURAL DOSYASI (Enes 15.12.2026: "sistem çok uzadı, kredi yetmiyor, tweet tarafında ajan yok")
Tweet tarafında okunacak TEK dosya budur. kitap3/, BASLA.md, KITAP*.md, SADE.md ve eski skill metinleri ARŞİVDİR, okunmaz.
Takvim işinin açıklaması eski bir dosyaya ("kitap3/...", skill) atıf yapıyorsa o dosyanın YALNIZ ilgili bölümünü aç (grep ile), tamamını okuma.
Eski metinlerdeki "kör okur, denetçi, ikili.py, kapi-denetci, yayin_kontrol.sh, X-GORUS bloğu, KUTU" ifadelerinin hepsi artık `v4/kapi.py` demektir. Tweet tarafında Agent ÇAĞRILMAZ.
Portföy tarafı (portfoy/) bu dosyadan etkilenmez.
TEK SOHBET (Enes 15.12): Enes'le tweet konusunda canlı iş YALNIZ oturum 465244fb-3b76-5a97-9cf9-e27cff8f306c'de. Başka sohbet tweet atmaz, tweet kuralı değiştirmez, tweet zinciri kurmaz; yalnız V4 nabız/hızlı tarama sabit görevleri (yeni oturum) bu dosyayla tweet atar.

V5 (Enes 16.12): tweet üretimi günde 10 hafif nabızla (nabız başına 2 tweet) `v4/V5.md` + `v4/toplu.py` ile yapılır; o oturumlar bu dosyayı okumaz. Eski nabız akışı (§2) kapalıdır.

## 1. Değişmez sınırlar
- Yayın yalnız Buffer: org 6af5719777bce44fa736607b, X kanalı 6af99a1aece6dfde5fd109c7. LinkedIn (6b1165f28541f09ecb2f4045) ASLA.
- Enes'in X hesabına girilmez. X yalnız twitterapi.io ile okunur (x_api/). Anahtar hiçbir dosyaya/commit'e/mesaja yazılmaz (yalnız ~/.gizli/).
- Portföy, pozisyon, alım-satım ve getiri tweette yok. Okura tavsiye ve "şu seviyeden al/sat" yok; birinci tekil kendi görüşüm serbest.
- Atılmış tweet sorulmadan silinmez. Enes'in sildiği konu "sildim" demeden yeniden atılmaz. Tutmayan tahmin tweetlenmez; "Ne demiştik" Enes'e sorulmadan atılmaz.
- Teknik analiz (destek/direnç/kırılım/formasyon) tweeti Enes onayı olmadan atılmaz: taslak + görsel Enes'e gider (kapı ENES_ONAY=1 ister).
- 00:00-10:00 TSİ arası tweet yok (bilanço rakamı hariç).

GÜNLÜK PLAN (Enes 16.12 'kur'): `v4/plan.py` sabah 09:24 görevinde 5-6 konuluk planı `v4/plan.json`'a yazar (fikir havuzu + okur soruları + tutan tweetler); nabızlar `toplu.py tara` çıktısında görür (V5.md madde 13). Pazar günü aynı görev okur sorularını yeniler (`plan.py kitle`). Kütüphane: `v4/kutuphane.json`.

## 2. Nabız akışı (her nabız yeni oturum, model Sonnet)
1. `python3 invest/v4/nabiz.py` — kilit, takvim vadesi, X taraması, bugünkü tweet sayısı ve son konular tek çıktıda. DUR derse hiçbir şey yapma, bitir.
2. Takvim vadesi gelen işlerin HEPSİNE bak: anı geçmiş olanları hemen `bitti` yap, tweet üreten işlerden en çok 3'ünü yap (kotaya sayılır), kalanı sonraki nabza (birikme olmasın). Bitince `python3 invest/takvim.py bitti <ad>`. Nabız 90 dk arayla geldiği için takvim işi gecikmeli de yapılır; yalnız ANI geçmiş iş (veri açıklaması, açılış/kapanış anı, bilanço saati, 'pencere dışı' notlu deney işi) tweetsiz bitti olur. nabiz.py'nin DAKİKA İŞİ listesindeki tek seferlik işler için hemen `create_trigger` (run_once_at = işin saati, yeni oturum, mesajı ÜFE V4 görevinin biçiminde) kur.
2-A. AÇIK İŞLER: nabiz.py'nin gösterdiği bugünkü `acik_isler.md` satırlarını yap; biten satırı sil.
3. TARAMA KOTASI (Enes 15.12): her nabız en az 4 aday seçer, EN AZ 2'sini atar. Takvim işinden çıkan tweet bu 2'ye sayılır. Aday sırası: tara.py HEMEN > yüksek puanlı taze konu (≤3 saat, rakamlı, $TICKER) > UW verisi (akış, karanlık havuz, içeriden alım, analist notu, GEX) > eğitici/bağlam tweeti. Aynı $TICKER günde en çok 5.
4. Her aday: doğrula (§3) → yaz (§4) → kapı (§5) → görsel (§6) → Buffer shareNow (§7) → kayıt (§8).
5. Enes'e mesaj yok; yalnız (a) TA taslağı, (b) büyük hesaba yanıt taslağı (tara.py 'YANIT'), (c) sistem hatası. Bunlar PushNotification ile (tek satır).

## 3. Doğruluk (ajansız, kısa)
- Rakam ya kaynakta açıkça yazıyor ya da kendi hesabım (işlemi metinde göster). Güvenilir hesapta (büyük haber/finans hesabı, şirket, kurum) açıkça yazıyorsa tek kaynak yeter; söylenti/çelişkide 2 kaynak (WebSearch en çok 2 arama).
- Kaynağı `alt_veri/arama_ozet.md`'ye TEK satırla yaz: `## GG.AA SS:DD $T` + `- <rakam> | <ne ölçüyor> | <kaynak>`. Uzun X-GORUS/UZMAN blokları YOK.
- KAPSAM: rakamı ölçtüğü şeyle yaz (tek ürün ≠ sektör, spot ≠ sözleşme, segment ≠ şirket, tek kurumun tahmini ≠ konsensüs, tahmin ≠ gerçekleşen, mali yıl ≠ takvim yılı). (Ders: 14.12 NAND tweeti, Demirtaş düzeltmesi.)
- DURUM: "gelirse/açıklanırsa/bekleniyor" yazmadan önce olayın bugün olup olmadığına bak (Ders: NVDA 10-Q 9.12'de çıkmıştı).
- Görüş cümlesinin dayanağı rakam olmalı; en güçlü karşı görüşü kafanda bir kez kur. Cevaplayamıyorsan görüşü koşullu yaz ya da çıkar.
- Fed yönü (baglam.json): Fed ARTIRIM döngüsünde (09.12 +25 bp, 4,00-4,25). "İndirim" çerçevesi yanlış.
- Kişi/şirket durumu bellekten yazılmaz, bugün kontrol edilir.

## 4. Yazım (Enes'in sesi)
- Birinci tekil, kısa, sade, bilgili bir arkadaşa yazar gibi. "biz/bizim/görüyoruz" yok; "ben/bence/bakacağım".
- İlk cümle haberi verir: rakamla ya da $TICKER ile başlar; girizgâh yok ("Bugün ilginç bir gelişme", "Şuna bakalım").
- Yapı: 1. paragraf olgu (rakam). 2. paragraf şirket için NE DEMEK (iyi/kötü, tezi bozar mı, ikinci derece etki). 3. paragraf SONUÇ: ben ne düşünüyorum / neye bakacağım (tek cümle, rakamlı). Çıkarım yarım kalmaz (X → Y → hisse sahibine etkisi).
- Paragraf 1-2 cümle, cümle ≤ 25 kelime. $TICKER her zaman. "yapay zeka" şapkasız. Ağır terim en çok 1 ve hemen "yani ..." ile sade karşılığı.
- YASAK: emoji, hashtag, soruyla bitirme, "kritik", "vb.", "katalizör", "asimetri", "işte mesele bu", "asıl önemli olan", "gerçek şu ki", "kısacası", "sonuç olarak", "Bu bir X değil, Y", iki nokta ile etiketli giriş ("Asıl rakam: ..."), "uçtu/çakıldı", kalıp üçlü sıralama, yan yana iki kısa parça ("Hızlı. Basit."), "mesaj net". Tam liste kapıda (yasak.py).
- Bilanço dönemi: "Eylül 2026 çeyreği (mali 2027 2. çeyrek)". Rehber çeyreklik mi yıllık mı yaz.
- Alıntı tweet (büyük hesabın tweeti, günde 2-8): Buffer metadata.twitter.retweet.id = tweet id; metin tercüme değil, görüş + rakam. Alıntıda görsel gerekmez.
- VİRAL BENZER (Enes 15.12, günde EN AZ 5): nabiz.py'deki viral listesinden (beğeni/takipçi oranı en yüksek tweetler) bizim alana uyan, doğrulanabilir rakamı olan ve son 24 saatte bizde olmayan konuyu seç; aynı açıyı kendi sözümle ve kendi hesabımla yaz (kopya yok). Kotada 5'in altındaysak her nabızın en az 1 tweeti buradan. Büyük hesabın tweetiyse alıntı tweet olarak at. Söylentiyse "iddia ediliyor" diye işaretle. kayit.py --tur VIRAL.
- İyi giden türler (veri, 15.12): SONDAKIKA, VERI, AKIS (opsiyon/blok), EGITICI, BEKLENTI, VADELI. Zayıf: BILANCO-DETAY, uzun 13F detayı, çağrı/yönlendirme.

## 5. Kapı (ajansız, tek komut)
`printf '%s' "<metin>" | SAGLAMA="dayanak: <tweetteki rakam> | karşı: <en güçlü karşı görüş> | cevap: <neden yine de böyle; veri ya da mantık> | hüküm: SAĞLAM|KISMEN|KARŞI HAKLI" python3 invest/v4/kapi.py <TUR>`  → son satır GEÇTİ ya da DUR.
- GÖRÜŞ SAĞLAMASI (Enes 15.12, sert): görüş/hüküm içeren tweette SAGLAMA zorunlu; dayanak tweetteki bir rakamı içermeli, cevap karşı görüşe veriyle yanıt vermeli. Yazmadan önce sor: rakam bu sonucu gerçekten taşıyor mu, asıl belirleyici kalemi atladım mı, hükmü hisse tepkisinden mi çıkardım? Karşı görüşü dürüstçe tart: HAKLIYSA (hüküm KARŞI HAKLI) tweeti karşı görüşün sonucuna göre yeniden yaz, o artık senin görüşün; KISMEN haklıysa haklı kısmı tweete 'ama/olursa' ile ekle; cevap rakam ya da belge içermiyorsa hüküm SAĞLAM olamaz. Her nabız başında nabiz.py son 48 saatin görüşlerini gösterir: yeni veri çürütüyorsa güncelleme tweeti at ('dün X demiştim, yeni veri Y'), eski tweet silinmez. Kapı ayrıca açıklanmamış çelişkiyi (beğendim + beklentinin altında) durdurur; fiyattan hüküm, aşırı kesinlik, yarım çıkarım ve nedensellik hatası için uyarır.
- DUR (sert): yasak kalıp, Enes'in düzeltme dersleri, 24 saatte aynı konu+rakam, bağlam çelişkisi, onaysız TA, yanlış kullanıcı adı. Düzelt, en çok 2 kez dene; geçmezse adayı bırak, sıradakine geç.
- UYARI (yumuşak: ses, rakam kaynağı, kapsam, durum, terim, insanlık): durdurmaz. Hızlı düzelebiliyorsa düzelt, yoksa at.
- DEVAM TWEETİ (Enes 15.12 13:00): aynı şirketin son 24 saatteki tweetinin devamı olan, yeni açı ya da yeni kaynak taşıyan tweet (bilanço sonrası konferans görüşmesi, 'dün X demiştim' güncellemesi, aynı olayın yeni verisi) Enes'e taslak göndermeden atılır. Kapıya `DEVAM=1` ile ver: `printf ... | DEVAM=1 SAGLAMA=... python3 invest/v4/kapi.py <TUR>`. Eski tweetteki cümle ve gerekçe tekrarlanmaz; silinmiş konu için kural değişmez (ESKI_SILINDI).
- ENES'İN TWEETİ ÖNCELİKLİ (Enes 16.12, $UNH): @eufinans'ta son 24 saatte aynı konu varsa (Enes'in elle attığı dahil) sistem o konuyu atmaz; metin değiştirilip yeniden denenmez. Kapı `hesap_kontrol.py` ile canlı hesaba bakar. DEVAM=1 yalnız sistemin kendi tweeti için geçer, Enes'in tweetine devam yazılmaz; Enes o metne açıkça 'at' derse ENES_ONAY=1. Çakışma olmuşsa iki tweet de silinmez, Enes'e bildirilir.
- Kapı GEÇTİ'den sonra metin DEĞİŞMEZ (Buffer kancası onaysız metni durdurur).

## 6. Görsel (her tweet görselli; Günaydın ve alıntı hariç)
- Şirket haberi/görüş/bilanço: renkli logo `python3 -c "import sys;sys.path.insert(0,'invest');import kart6;kart6.logo_tek('NVDA','invest/g/<GGAA_SSDD>_nvda.jpg')"`. İki+ şirket: `gorsel_coklu.ciz([...], out)`.
- Opsiyon akışı / blok işlem / bilanço beklentisi: `sade_kart.py` (opsiyon | akis | bilanco). Grafik YALNIZ teknik analizde (tv_grafik.py --dikey).
- Günaydın görselsiz (Enes 15.12); buffer_kapi.py "Günaydın" ile başlayan ≤12 kelimelik metni görsel şartından muaf tutar.
- Görselde kaynak/veri yazısı yok. Logo yoksa logo_orj.al(T); o da yoksa ilgili kurum logosu.
- Yükleme: `GORSEL_TUR=LOGO|KART|SABIT|HABER|KISI bash invest/yayinla_gorsel.sh <dosya>` (push + raw URL kontrolü).

## 7. Buffer
- Önce `upload_asset(url=https://raw.githubusercontent.com/enesuludg6-debug/kontra-gorsel/main/invest/g/<dosya>)` → asset id.
- Sonra `create_post`: channelId 6af99a1aece6dfde5fd109c7, mode shareNow, text = kapıdan GEÇEN metin, assets [{image:{id, metadata:{altText}}}]. İkinci tweet aynı nabızda 10-20 dk sonraya customScheduled (+03:00) olabilir.
- Görselli shareNow "unknown error" verirse bir kez daha dene; yine olmazsa görselsiz at ve DONGU'ya yaz.

## 8. Kayıt (tweet başına tek komut)
`python3 invest/kayit.py --saat SS:DD --tur <TUR> --konu "<ilk 60 kr>" --duzen logo --buffer <id> --dosya <görsel> --dongu "<kaynak kısa>"` (DONGU + performans + commit + push).
Nabız sonunda (tweet olmasa da) `python3 invest/v4/nabiz.py bitir "<tek satır özet>"`.

## 9. Kredi kuralları
- Tweet tarafında Agent yok. WebSearch tweet başına en çok 2, web-fetch en çok 1 sayfa.
- Büyük dosya okunmaz (DONGU'nun tamamı, arama_ozet'in tamamı, performans_veri.csv). `tail`/`grep` kullan.
- Bir adım hata verirse 1 kez dene, olmazsa atla, DONGU'ya yaz.
- Kapı DUR derse metni baştan yazma; yalnız işaretlenen cümleyi düzelt. Aynı dosyayı aynı nabızda iki kez okuma; komut çıktısını `| tail -20` ile sınırla.
- Hızlı taramada nabiz.py "İŞ YOK" derse hiçbir şey yapma, bitir (kayıt yazılmıştır).

## 10. Eski kurallardan taşınanlar (15.12 karşılaştırması; ayrıntı gerekirse kitap3'te grep)
- VADELİ (Enes 15.12): sabah vadeliler tweeti (TUR=VADELI) YALNIZ BİLGİ: endeks vadelileri, yüzde değişim, varsa günün olayı; görüş, yorum, 'bence', beklenti yok. Kapı durdurur.
- GÜNAYDIN 10:05: görselsiz, en çok 12 kelime, rakam/$TICKER/link yok. Sabah dörtlüsü, vadeli, GEX, sektör: takvim işi + varsa `brif/<is>.py` (ham veri modele yüklenmez). Hafta sonu VIX/korku yerine haftalık değişim ve kripto korku endeksi.
- GÜNLÜK ASGARİLER: en az 1 opsiyon akışı (kontrat UW get_flow_alerts ile doğrulanır), en az 1 favori analist fikri (Shay, Serenity, Venu, Akdağ), en az 2 UZUN tweet (4+ paragraf; konu zayıfsa uzatılmaz), 2-8 alıntı, 5+ viral benzer. Flood (3-5 parça) günde en çok 2. Neden→sonuç zincir cümlesi günde en çok 1. Seri adları tweette başlık olmaz.
- HEMEN: önce 1-2 cümlelik kısa tweet + logo, shareNow (hedef haberden yayına 15 dk); ayrıntı 30 dk içinde kendi tweetini alıntılayan ikinci tweetle. Büyük konuda (bilanço, büyük son dakika) `x_api/arastir.py "<sorgu>"` bir kez; uzman görüşü kendi sözümle, @hesap yazmadan.
- OPSİYON/BALİNA: tweetten önce `balina_yon.py`; dil YONLU -> "bahsi gibi duruyor", KORUNMA_OLASI -> "korunma olabilir", BELIRSIZ -> yön yok. "Yeni pozisyon" yalnız ertesi gün OI artışıyla. Kullanım fiyatına uzaklık % ve vade gün yazılır. Yayından sonra `balina_yon.py takip ...` (7 gün; yalnız tutan bahis tweetlenir).
- BİLANÇO: beklenti tweeti = opsiyonların fiyatladığı hareket + son 8 bilançonun ortalama hareketi (UW). Açıklanınca 15-30 dk içinde TEK tweet: rakam şablonu (sablonlar.md 3: "$T <MALİ YIL> <N>. ÇEYREK BİLANÇOSU", "• Gelir: x / Beklenti: y", "• Hisse başı kâr: x / Beklenti: y", şirkete özgü •, sonraki çeyrek tahmini) + altında 6-12 paragraf analiz (1500-4000 kr) + beğendim/beğenmedim; ayrı rakam tweeti yok. Büyük bilançoda 2-6 saat sonra konferans görüşmesi tweeti (birebir doğrulanmış kısa alıntı, DEVAM=1). Bilanço günü o hissenin tweetleri 5 sınırına sayılmaz.
- EK TÜRLER: içeriden alım alarmı (CEO/CFO/YK, açık piyasa, 1 mn $+, Form 4 P) aynı gün; "X yıldan beri en/tarihte ilk" iddiası kodla doğrulanmadan atılmaz; dev kıyas ve "o bahis ne oldu" haftada en çok 2; gece seansında (05-12 TSİ) %5+ hareket eden büyük hisse kısa HABER (10:00 sonrası). Rotasyon/sektör akışı 2 hafta sonra tutarsa "ben demiştim" alıntısı.
- TÜRKÇE BOŞLUK: seçilen konuda `x_api/tr_bosluk.py '$T'`: KALABALIK/DOLU ise farklı açı (Türkçe hesapların söylemediği rakam/görüş), yoksa atla (Fed/NVDA gibi büyük haberde yalnız açı farklılaşır).
- KAYNAK ARAÇLARI: Bigdata.com (transkript, aracı kurum, 10-Q/8-K) birincil belge; Alpha Vantage (beklenti, transkript) günde ~25 sorgu; değerleme Alpha Spread + Simply Wall St birlikte, tek model "ucuz/pahalı" hükmü değildir. TA fikrini Enes gönderir; sistem TA aramaz.
- KUYRUK: customScheduled tweet atılmadan önce fiyat %3+ saptıysa `tazelik.py` ile düzelt, edit_post.
- KAPI 3. deneme: kalan tek mekanik hata (tek kelime, ek, ad biçimi, kaynak satırı) düzeltilip 4. kez denenir; Enes'e sorulmaz.
- ÖĞRENME: Enes bir tweeti siler/düzeltirse `duzeltme_kontrol.py ekle` + `olcum.py geri ekle`; haftalık rüya ve karne takvim işleriyle (kural bütçesi artık bu dosya, 90 satır).
- PORTFÖY (Enes 16.12 19:44: haberdeki şirket portföyde/listede olmasa da portföy hisselerini DOLAYLI etkiliyorsa, tweet atılsın atılmasın, `portfoye_ilet.py ilet --tik <etkilenen portföy/ilgili hisseler> --bilgi <ham olgu> --kaynak <URL> --cikarim "<kısa etki yolu: hangi hisse, neden>"` ile çıkarımıyla iletilir; al/sat/ağırlık önerisi yok, karar portföyde): tara.py ve kayit.py ham bilgiyi portföye kendisi iletir (günlük üst sınırlı); portföy ya da ilgili hisseyi (portfoy/veri/ilgili_tickerlar.json) etkileyen ARAŞTIRMA bulgusu (rakam, kurum tahmini, belge) ayrıca `portfoye_ilet.py ilet --tik .. --bilgi .. --kaynak ..` ile elle iletilir; konuyla ilgili piyasadaki KUŞKU ya da açık soru (ör. 'emtialaşma korkusuyla çarpan düşüyor, haklı mı?', 'döngü NAND'de önce mi dönüyor?') her zaman `--soru "..."` ile eklenir (yorum/öneri değil, soru; portföy tarafı araştırır); tweet tarafı portföy yorumu yapmaz, Enes'e portföy mesajı atmaz. Enes portföy görseli isterse (yalnız canlı sohbet): `portfoy/kod/portfoy_rapor_nakit.py`, yalnız Enes'e, ASLA tweet/Buffer.
- BAĞLAYICI: Buffer aracı yoksa tweet atma, Enes'e tek PushNotification; Unusual Whales yoksa (üyelik bitti, 16.12) invest/UW_YOK.md: karşılığı Yahoo/Alpha Vantage ile yap ya da atla, görev durmaz, uyarı yazma.
