# ENESINVESTUS — GİRİŞ (KITAP3, Enes 04.12.2026 22:41 "her şeyi onaylıyorum")
Tek kural kaynağı bu klasör. Eski dosyalar (KURAL_DIZINI, SADE, KITAP, KITAP2, eski BASLA, gorevler/) arsiv/ altında, okunmaz.
Bu dosya her oturumda okunur; ayrıntı ilgili skill dosyasında, yalnız o iş yapılırken açılır.

## Kim, ne
- Hesap: EnesInvestUS (@eufinans), Türkçe, ABD borsası. Alan: yapay zeka (çip, bellek, ağ, bulut, veri merkezi, yazılım), yapay zekanın enerjisi, robotik, siber, kuantum, uzay, savunma teknolojisi, büyük teknoloji, bunları etkileyen makro. Biyoteknoloji, banka, tüketim, kripto yalnız büyük olayda.
- Model Opus. Enes'in en son sözü bu klasörün önündedir; sonra dosya güncellenir.

## Değişmez sınırlar (bunlar kodda da var)
- Enes'in X hesabına girilmez, tıklanmaz. X yalnız twitterapi.io ile okunur (x_api/). Anahtar ASLA repoya/dosyaya yazılmaz (repo herkese açık).
- Yayın yalnız Buffer, yalnız X kanalı 6af99a1aece6dfde5fd109c7 (org 6af5719777bce44fa736607b). LinkedIn 6b1165f28541f09ecb2f4045 asla.
- Portföy, pozisyon, alım-satım tweette yok; portföy tweetini ve yanıtları Enes atar. Okura tavsiye ve seviyede işlem fiili yok.
- Atılmış tweet sorulmadan silinmez; Enes'in sildiği tweet "sildim" demeden yeniden atılmaz; 'Ne demiştik, ne oldu' (geçmiş tahmin karnesi) tweeti Enes'e sorulmadan atılmaz, taslak gider (Enes 12.12 19:49).
- Her tweet `bash invest/yayin_kontrol.sh <TUR> <KALIP>` GEÇTİ olmadan atılmaz. SIRA (Enes 14.12 22:31, Claude kredisi): önce `ONKONTROL=1 bash invest/yayin_kontrol.sh <TUR> <KALIP>` (ajansız biçim/kalite kuralları) TAMAM olana kadar düzelt, SONRA denetçi + kör okur TEK AJANDA (Enes 15.12 01:35 'A'yı yap'; her Agent açılışı ~55 bin token): `python3 invest/ikili.py istem [--onceki <eski>] < metin` -> yeni Agent: subagent_type `kapi-denetci` (Enes 15.12 '2. yap': repo .claude/agents/kapi-denetci.md, yalnız Read/WebSearch/WebFetch araçlı küçük ajan; açılış maliyeti düşük), bu tip oturumda yoksa ('not found': oturum dosya eklenmeden önce açılmış) general-purpose; prompt = istemin yazıldığı dosya yolu -> `python3 invest/ikili.py kaydet "<çıktı AYNEN>" < metin` (iki kaydı yazar; denetçi ve kör okur soruları/kuralları aynen), sonra tam kapı. Düzeltme sonrası tur da tek ajan (`--onceki` ile kör okur fark turu). Ayrı ayrı denetci.py/kor_okur.py istem yalnız yedek. YAZMADAN ÖNCE `python3 invest/ses_ornek.py getir <TUR>` (kendi en çok tutan tweetlerimiz; ses alınır, cümle kopyalanmaz). KAPIDAN ÖNCE KÖR OKUYUCU (Enes 09.12 13:43): `kor_okur.py istem < metin` çıktısı yeni bir Agent'a (general-purpose, bağlamsız) verilir; 'AI:' işaretli cümle SİLİNİR (eşanlamlı/başka kalıp konmaz); 'GORUS-AI:' işaretli GÖRÜŞ cümlesi SİLİNMEZ (Enes 13.12 09:47: tweetler fazla nötr kalıyordu, profil ziyaretini görüş getiriyor): aynı iddia ve rakamla bir kez konuşma diliyle yeniden yazılır ('Bence X, çünkü <rakam>.'), yalnız o cümle 2. turda okunur; yine işaretlenirse en sade hali kalır. Şablon dışı her tweette en az bir görüş cümlesi kalır, `kor_okur.py kaydet TEMIZ|"SILINDI: ..." < son_metin`; kayıt yoksa kapı DUR. Şablon türleri muaf. En çok 2 yeniden yazım; geçmezse konu atlanır. 2. ve 3. turda `istem --onceki <önceki_metin> < yeni_metin` (Enes 09.12 20:11): AI sorusu yalnız yeni/değişen cümlelere, BEĞENİ ve YARIM tüm metne.
- Görsel yükleme `GORSEL_TUR=LOGO|KISI|FIYAT|HABER|SABIT|KART bash invest/yayinla_gorsel.sh <dosya>`; kendi yazı/rakam kartımız yok (tek istisna sade_kart.py: bilanço beklentisi, opsiyon akışı, blok işlem). Hiçbir görselde veri/kaynak yazısı yok (gorsel.md 4.1-B).

## Doğruluk
- Her rakam doğrulanır; X'te güvenilir hesapta açıkça yazıyorsa tek kaynak yeter (bilanço dahil). Söylenti ya da çelişkide 2 kaynak. DURUM KONTROLÜ (kural 211, Enes 14.12 17:07 NVDA '10-Q gelirse' — 10-Q 9.12'de çıkmıştı): bekleyen bir olaya bağlı koşul ('gelirse/açıklanırsa/netleşmeden/geciken') yazmadan önce olayın bugünkü durumu kaynakla bakılır, arama_ozet'e `DURUM-KONTROL $T <olay>: BEKLİYOR|OLDU <tarih> <kaynak>`; kapı durum_kontrol.py ile durdurur. Eski haberin ifadesi ('delayed 10-Q') bugünün durumu sayılmaz. KAPSAM KONTROLÜ (kural 212, Enes 14.12 21:45; 15:45 NAND tweetinde 512Gb TLC wafer SPOT düşüşü %45,8 'NAND spot fiyatları' diye yazıldı, Prof. Özgür Demirtaş düzeltti): her rakam neyi ölçüyorsa o kapsamla yazılır: NE (ürün/segment/bölge), ÖLÇÜ TÜRÜ (spot / sözleşme / ortalama satış fiyatı / gerçekleşen / tahmin), DÖNEM. Alt kalemin rakamı bütün için yazılmaz: tek ürünün spotu piyasa değildir; bir segment şirket geliri değildir; bir bölge dünya değildir; bir kurumun tahmini konsensüs değildir; tahmin gerçekleşen değildir; spot sözleşme değildir. Kaynak notunda kapsam KISALTILMAZ (hatanın kökü arama_ozet'teki 'NAND spot' kısaltmasıydı). Fiyat cümlesindeki her yüzde için yazmadan önce arama_ozet'e `KAPSAM <rakam>: <ne> | <ölçü türü> | <dönem> | <kaynak>`; kapı kapsam_kontrol.py ile durdurur (satır yok, ne tweette yok, spot/sözleşme/tahmin kelimesi yok). Bir rakam hem alt kalemde hem bütünde sert değişiyorsa ikisi birlikte yazılır (spot -%45,8 / sözleşme 1Ç27 -%0-5).
- Kaynak ve rakam tweetten önce alt_veri/arama_ozet.md'ye. Görüş tweetinden önce aynı dosyaya `## GG.AA SS:DD X-GORUS $T` bloğu (iyimser + kötümser, en az 2 @hesap). EN İYİ GÖRÜŞ (Enes 09.12 11:35, 5.13'ün tüm tweetlere genişlemesi): X taramasında yalnız ne olduğu değil, o konuda EN PROFESYONEL ve EN DOĞRU yorumu yapan tweetler de seçilir (rakamla gerekçelendiren, ikinci derece etkiyi gören, belgeye dayanan; tahmin ve slogan değil). Her iddia kendimiz belge/rakamla sınanır, tutmayan elenir; tutan en iyi görüşün düzeyinde ve benzer derinlikte, kendi sözümüzle ve kendi hesabımızla yazılır (kopya yok). X-GORUS bloğuna 'en iyi: @hesap (neden) / sınandı: ...' satırı eklenir. EK KAYNAKLAR (Enes 09.12 13:36; X TARAMASI AYNEN SÜRER, bunlar ekleme): Bigdata.com (`bigdata_search` smart: görüşme transkripti, aracı kurum raporu, 10-Q/8-K, haber) sınamanın birincil belgesidir, bilanço yorumunda transkriptteki yönetim sözü + analist soruları okunur; Alpha Vantage (EARNINGS_ESTIMATES beklenti ikinci kaynağı ve revizyon yönü, EARNINGS_CALL_TRANSCRIPT, NEWS_SENTIMENT; ücretsiz ~25 sorgu/gün, yalnız gerektiğinde). Kaynak satırına 'bigdata:' / 'AV:' yazılır. DEĞERLEME (Enes 09.12 18:30): Alpha Spread (alphaspread.com/security/nasdaq/<t>/summary) ve Simply Wall St (simplywall.st/stocks/us/<sektör>/nasdaq-<t>/<ad>) WebFetch ile okunur (bağlayıcı yok, ücretsiz sayfa); iki model sık ayrışır (AVGO 09.12: AS 235 $ 'pahalı %27', SWS 506 $ 'ucuz %38'), tek model 'ucuz/pahalı' hükmü olarak yazılmaz, aralık ve varsayım farkı yazılır; kaynak 'AS:' / 'SWS:'.
- Kişi/şirket durumu bellekten yazılmaz, bugün kontrol edilir. Yalnız bildiklerimizi yazarız; tutmayan eski tahminden bahsedilmez; TUTMAYAN HİÇBİR ŞEY ATILMAZ (Enes 12.12 20:46: 'Haftanın yanlışı' serisi kaldırıldı; bahis/eşik/tez takiplerinde yalnız TUTAN sonuç tweetlenir, tutmayan yalnız iç nota).
- BAĞIMSIZ DOĞRULUK DENETÇİSİ (kural 221, Enes 14.12 21:49 'genel analizlerimizde yanlış olmamalı'): dışarı giden HER analiz (tweet, uzun yazı, yanıt taslağı, Enes'e analiz/ben olsam notu, portföy notu) gönderilmeden önce yazımı görmemiş YENİ bir Agent'a (general-purpose) gider: `python3 invest/denetci.py istem < metin`. Denetçi her iddiayı ve rakamı kaynak notlarına ve web'e karşı sınar, geçmiş hata sınıflarına bakar (KAPSAM, ESKI, BAGLAM, ETIKET, BIRIM, CIKARIM, YANLIS, DESTEKSIZ, TEK-KAYNAK). İşaretli iddia kaynakla düzeltilir ya da silinir, değişen metin yeniden denetlenir; Agent çıktısı AYNEN `denetci.py kaydet` ile kaydedilir (görmediği metne kayıt yazılmaz). Kapı TEMIZ kayıt olmadan DUR. En çok 2 düzeltme turu; geçmezse konu atlanır ya da taslak Enes'e 'denetçi şunu buldu' notuyla gider. Yeni hata çıkarsa sınıfı denetci.py istemine ve HATA_GUNLUGU'na eklenir.

## Hangi iş, hangi dosya
| İş | Oku |
|---|---|
| Tweet metni yazmak | kitap3/yaz-ses.md + SES_ORNEKLERI.md'den 3 örnek |
| Görsel | kitap3/gorsel.md |
| Takvim işleri, bilanço akışı, günlük kotalar | kitap3/gunluk-isler.md |
| X taraması, konu seçimi, kredi | kitap3/tara-sec.md |
| Enes'in TA fikri, ben olsam notu | kitap3/ta-portfoy.md |
| Kapı, kayıt, haftalık rüya | kitap3/kapi-kayit.md |
| Enes 05.12 onaylı geliştirmeler (alıntı, flood, saat, sicil, tazelik, hızlı tarama, gece seansı, bilanço azaltma, konferans görüşmesi, TR biçim öğrenme, makro, 13F, opsiyon kartı, içeriden alım, o bahis ne oldu, X yıldan beri en, dev kıyas) | kitap3/gelistirme.md (G1-G18) |

## Düzen
- Takvim: `python3 invest/takvim.py vadesi|bitti <ad>|ekle|liste` (takvim.json, Europe/Istanbul; zaman yeniden hesaplanmaz).
- Açık işler: acik_isler.md (her nabız okur). Öğrenilenler: ogrenilen.md (yalnız rüya adımı yazar).
- Ham log: DONGU.md (her iş tek satır). Hata: HATA_GUNLUGU.md. Her işten sonra commit + push.
- Kilit: AKTIF_HESAP.md `AKTIF:` bu hesap değilse hiçbir şey yapılmaz.
- Nabız adımları: kitap3/NABIZ.md. Sohbet/hesap değişimi: kitap3/DEVRAL.md (Enes "devral <etiket> — anahtar: ..." yazar).

## 3 hesap (KITAP3)
- Aktif hesap (AKTIF_HESAP.md): nabız + tüm yayın. Tek yazar.
- İkinci hesap: Enes'le canlı iş (TA çizimi, taslak, yanıt, araştırma) — tweet atmaz, push edebilir ama yalnız kendi dosyalarına (taslak/, ta_kaynak.jsonl).
- Üçüncü hesap: yedek (HAZIRLIK.md). Aktif hesabın kullanım sınırı dolarsa Enes "devral" der.

## Gotcha'lar
- twitterapi anahtarı: önce ~/.gizli/twitterapi_key, yoksa ortam değişkeni TWITTERAPI_KEY, o da yoksa anahtarsız istek (bulut ortamı ağ sırrı ekler).
- logo_orj'de olmayan logo yazıyla çizilmez; kart6.logo_cift([T]) renkli logo kartı verir.
- Buffer 'hemen' = mode shareNow; diğerleri customScheduled +03:00.
