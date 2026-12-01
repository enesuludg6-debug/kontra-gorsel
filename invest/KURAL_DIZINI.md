# KURAL DİZİNİ — GÜNCEL, ÇELİŞKİSİZ (sadeleştirme 27.11 19:40, Enes "hepsini yap", kural 101)
Eski 106 satırlık dizin hiçbir şey silinmeden `KURAL_DIZINI_ARSIV_2711.md`'de; tam metinler `KURALLAR_TAM.md` ve `skills/*.md`. Burada her kuralın YALNIZ GÜNCEL hâli var. Ayrıntı gerekirse arşivde ya da skill'de o kuralı grep'le aç. Yeni kural gelince: buraya tek satır, eski hâli varsa burada GÜNCELLE (yan yana iki rakam bırakma), eskisini arşive ekle.

## A. Kilit ve akış
- 17 Kilit: görev mesajındaki HESAP=X ≠ AKTIF_HESAP.md → hiçbir şey yapma. tur_basi.sh çıkış 2/3 ya da DONGU'da `DURDUR` → dur.
- 29 Her mesaj bu sohbete (SendUserMessage/SendUserFile). Sabit görevler send_later zinciri (`sonraki.py <anahtar>`), İLK İŞ sonrakini kur; aynı adlı bekleyen varsa kurma.
- 99 Tur talimatı `gorevler/tur.md` (KISA ŞABLON ile zincir); sayaçlar `gun_ozet.py`; yayın kapısı `yayin_kontrol.sh <TUR> <KALIP> < metin` → GEÇTİ.
- 100 Buffer hook'u (`buffer_kapi.py`) GEÇTİ almamış/değişmiş metni durdurur. Gönderim öncesi Enes gözüyle son okuma (tur.md 7-C).
- 43/76 Zamanlı her iş `isler.py` (ekle/durum/devir); iptal yalnız Enes'in sözüyle.
- 24 Periyotlu işler `periyot.py`. 44 18:00 ve 23:30 analiz görevleri YOK.
- EKSİK BULUNCA Enes'e sorma; tek cümleyle ne yapacağını söyle, yap.

## B. Hacim, zaman, biçim (TEK geçerli rakamlar)
- 112 (Enes 28.11 12:20, 98'in sayılarını değiştirir) Pencere 11:00-02:00 TSİ. Sistem tweeti HER GÜN (hafta sonu dahil) EN AZ 20, EN ÇOK 40. Sistem tweetleri arası EN AZ 20 dk, tur aralığı 20-30 dk, turda 1-2 tweet. Konu eşiği konu_puan ≥60 (son dakika, bilanço, 2 kaynaklı haber, K107/K108/K111 her zaman yeterli); alt sınıra yetişmek için tur boş geçmez, zayıf konu yerine açıklayıcı/eğitici/tarihsel/veri tweeti atılır. Aynı tema günde en çok 2.
- 98 Biçim her gün: ≥3 kartsız (1-2 cümle, görselsiz), ≥2 tartışma açan görüş (soru işaretsiz), kalanı kartlı; art arda iki tweet aynı biçimde olmaz.
- 98/69 ENES-TASLAK hafta içi 6 (11-13, 13-15, 15-17, 17-19, 19-21, 21-24), Cmt 3, Paz 2; Buffer'a gitmez; altına "Atarsan ilk 1 saatte gelen yanıtlara cevap ver."
- AÇIKLAYICI (haberi tek kavramla) hafta içi ≥5, hafta sonu ≥2. EGITICI 20-23 günde 1 (86-d). TARIHSEL günde 1-2, yalnız tabandan belirgin iyiyse (96).
- 79 Açılış: günün çift sıradaki tweeti iddia açılışı (≤12 kelime, rakamla başlamaz), tek sıradaki normal (A/B 08.12'ye kadar).
- 87 Konu `konu_puan.py`; 7 gün tekrar yok (DONGU + performans_veri). 85 Hisse-faiz ayrışma sinyali tur adayı.

## C. Konu alanı
- 46/55/73 Yalnız yapay zekâ (çip, bellek, ağ, bulut, veri merkezi enerjisi, YZ yazılımı, siber güvenlik), uzay, Nasdaq/büyük teknoloji + bunları etkileyen makro; portföy ve tedarik zinciri dahil. Perakende, banka, sanayi, ilaç, emtia yok.
- 59 Görüş Enes profiliyle (ENES_GORUS_PROFILI.md): YZ altyapısına inanan, dip toplayan uzun vadeli yatırımcı; YZ'yi toptan kötüleme, kötü veriyi gizleme.
- Bilanço: 49 konsensüs tweeti (30-60 dk önce, 71 belirleyici kalem) → rakam (yorumsuz) → 15 dk sonra analiz (45). Bilanço başına en çok 6 tweet (67). 51 dönem = takvim çeyreği + mali çeyrek.
- 37/38 TEKNİK ANALİZ TWEETİ YOK. Enes'e özel teknik analiz serbest ve yetenek enes-teknik-smc'nin TÜM adımlarıyla yapılır (çizim, seviye testi, kanıt kuralı); otomatik tweet olmaz.
- Sabit veri zincirleri (90-93, 97): korku Sal-Cmt 10:40, AAII Per 18:40 + Sal 12:40, vix Cum 18:10, kredi Çar 12:10, genişlik Cmt 12:10, putcall Cmt 15:10, açığa Pzt 12:10, fed Cum 12:10, içeriden Per 12:10, faiz Pzt 16:10 (çift), fedwatch Sal 18:10, kuyruk Per 16:10, korelasyon Çar 16:10 (tek), rotasyon Paz 16:10, faktör Cum 16:10, bakır/altın Sal 16:10 (tek), revizyon Pzt 18:10, kalabalık Cmt 18:10. Ayrıntı `gorevler/<anahtar>.md`. Veri değişmediyse tweet yok.
- 66 Ölçülebilir yorum içeren tweet → `isler.py ekle TEST-...`; olay açıklanınca sınanır. 23/56-B Yalnız TUTAN beklenti yazılır, tutmayan hiç anılmaz.
- 88 Numaralı seri yok. Anthropic adı/konusu yok. x.com'a girilmez. Enes'in kendi attığı konu tekrar edilmez.

## D. Doğrulama
- 3/16 Her rakam 2 bağımsız kaynak; tek kaynak = "civarı" (78, `fiyat_teyit.py`). 75 Resmi bültenin alt kalemleri birincil kaynakla yazılabilir. 21 Yanlış rakamda düzeltme tweeti.
- Kartta grafik ham veriyle birebir (84); başlık güncel fiyatla çelişmez; kanıt satırında taban oran (vix kartı dersi 27.11).

## E. Yazım (yasak.py + kalite.py + gorus.py otomatik yakalar)
- 102 SES (her tweet, istisnasız): Enes'in kendi tweetleri gibi; `ses_kontrol.py` yayin_kontrol içinde DUR verir; kural 60/89 içerik içindir, kelimede Enes sesi kazanır; her tur yazmadan önce `python3 invest/ses_ornek.py` (3 gerçek Enes örneği + ses özellikleri, kural 101). Kural listesi değil örnek önce.
- Uzunluk: HABER 600, görüş/portföy 800, EGITICI 900, derin analiz 1200. İlk satır ≤12 kelime. En çok 3 farklı rakam (TARIHSEL muaf), en az 2 doğrulanmış.
- Her tweet: haber + yorum, birinci tekil net görüş (25/50), görüş ifadesi tekrar etmez (50-B gorus.py), "bence" en çok 1.
- Analiz açısı kalıbı A-N (63-B/C/D): birincil kalıp son 4'te yok, yapı imzası son 3'te yok, kapanış türü son 2'de yok (89-B).
- 65 İkinci katman veri, 74 iki uzmanlık izi (U1-U6), 89 fon yöneticisi düşünme sırası (en az 3'ü) — süssüz.
- 62 Jargon tweet başına en çok 1. 64/64-B "izleyeceğim/merak ediyorum" ailesi en çok 1, tweet onunla bitmez.
- YASAK KALIPLAR (54-54-H): etiketli giriş ("Not:", satır başı "X:"), "okuyorum/okumam", iki tarafı dengeleme, ruh hâli klişesi, mecaz/dramatik sahne, sunucu açılışı, veriye konuşma yükleme ("rakamlar başka hikâye anlatıyor"), rakamsız "X tarafı güçlü", "asıl X", "masadaki soru", "saymam / olarak görüyorum / aynı gözle", süslü vecize kapanış ("risk masada kalır", denklem, terazi, ibre, tabloyu bozar, pusula, perde aralandı). Kapanış düz ve rakamlı koşul.
- YASAK: al/sat, hedef fiyat, emoji, hashtag, @, link, soruyla bitirme, portföy tutarı/ağırlığı.

## F. Kart, yayın, kayıt
- 104 GÖRSEL STANDARDI (Enes 27.11 23:53 'görseller bunlar olacak artık'): VARSAYILAN kart4 ailesi (14 tür, g/tur/ katalog, skill enes-gorsel tablosu); kart3 yalnız kart4'te karşılığı olmayan özel düzen için. Son 3 tweette kullanılan tür tekrar yok, logo büyük, Read ile bak, denetim temiz, `yayinla_gorsel.sh` OK + raw URL 200.
- Buffer: org 6af5719777bce44fa736607b, kanal 6af99a1aece6dfde5fd109c7, automatic; 35 dk dolmadıysa customScheduled.
- 47 Her tweetten sonra Enes'e "Paylaşıldı + Ne anlama geliyor?" (3-6 madde).
- 26 Kayıt: `kayit.py` (--kaynak YALNIZ sistem|enes), `kalite.py kaydet`, `gorus.py kaydet`; DERSLER.md aktif dersler.
- 68 Geliştirme fikri: tur başına en çok 1, günde en çok 6, 02-09 arası yok.

## G. Enes'e özel (tweet değil)
- Portföy "ben olsam" notları ve aday karşılaştırma: skill enes-portfoy-analiz. 94 Unusual Whales ekranı → akis_puan.py. IB gerçek emir Enes'in ayrı açık onayı olmadan YOK.
- 103 (27.11 23:39) Kart denetimi: kart3.denetle taşma/çakışma bulursa .denetim dosyası yazar, yayinla_gorsel.sh yayınlamaz. Olay etiketi doğru güne, kanıt satırında taban oran.
- 105 (27.11 23:57) Takipçi psikolojisi: skill enes-takipci-psikolojisi; her tweet en az 1 kaldıraç (K1-K17), DONGU'ya 'psiko: Kx'; günde ≥2 kişisel kendini açma, mesleki övünme haftada ≤1, her ölçülebilir yorum açık döngü (TEST), seri tema bağı, haftada 1 kaydetmelik içerik; sahte aciliyet/FOMO/uydurma sosyal kanıt YASAK.
- 106 (28.11) X NABZI ücretsiz: WebSearch allowed_domains [x.com, twitter.com] ile herkese açık tweetler (X'e giriş/WebFetch/otomasyon YOK); tur başına en çok 2 arama; tweet içeriği kaynak değil, rakam yine 2 kaynak; ayrıntı X_NABIZ.md.
- 107 (28.11) Enes'in favori 4 hesabı (StockSavvyShay, aleabitoreddit, Venu_7_, DSAkdag): her tur X nabzı aramalarından en az 1'i bunlardan, sırayla; fikir alınır cümle alınmaz, isim anılmaz, rakam yine 2 kaynak, Pazar format dersi; ayrıntı X_NABIZ.md.
- 108 (28.11) TA-STİL günde 1: takip hesaplarının AYNI GÜN teknik tweetleri (dünkü yok) → kendi analizimizle karşılaştır → en beğenilenin çizim tarzında benzer ama birebir olmayan kendi grafiğimiz (stil_cizim.py) → Enes sesinde görselli tweet, sistem atar. Hafta içi ≥23:00, hafta sonu ≥19:00 ilk tur. Enes'in kendi TradingView'lı teknik tweetleri ayrı, o kural aynen.
- 108-K (28.11 11:43) TA-STİL'de onların tezi/çizgisi kabul; bizim analiz yalnız beğenme süzgeci (çizim net mi, veri doğru mu), farklı görüş tweete yazılmaz.
- 54-H ek (28.11): 'ciddiye alıyorum' / 'Bu yüzden ben ...' kanaat kalıbı yasak.
- 109 (28.11) Tweetlerde şirket adı yerine $TICKER ($TSLA, $NVDA'nın); yasak.py SIRKET_TICKER yakalar. Taslak ve kart başlığı dahil.
- 110 (28.11) Günlük alt sınır: TA-STİL ≥2 (hafta içi ≥19:00 ve ≥23:00, hafta sonu ≥11:00 ve ≥19:00), TEMEL-FİKİR (K107 hesapları) ≥1; üst sınır yok, günlük toplam içinde öncelikli; gun_ozet sayar.
- 54-H ek-2 (28.11): 'kalabalık henüz inanmadı / piyasa ikna olmadı' kişileştirme kalıbı yasak.
- 111 (28.11) PATLAYAN TWEET AVCISI: kaynak YALNIZ yabancı/İngilizce finans hesapları (Türk hesaplar sadece kıyas); günde EN AZ 2 K111 tweeti; görüntülenme ≥5x takipçi ve ≥10B olan finans tweetinin nedenini çıkar, aynı konu/biçimde kendi verimiz + Enes sesiyle yaz (kopya/çeviri yok, isim anılmaz); konu 'K111'; 48 saat sonra kıyas.
- 54-H ek-3 (28.11): 'Yönü X belirler / son sözü X söyler' kehanet kapanışı yasak.
- 113 (28.11 19:26) Enes sesi + ÇOK ÜST DÜZEY BORSACI: net hüküm + seviye, 2-3 doğru borsacı terimi (kalite sınırı 1->3), en az 1 masa detayı (fiyatlanan / beklenti farkı / pozisyonlanma / tetikleyici / geçersiz kılan seviye), tereddüt kelimesi yok; taslak ve açıklamalar dahil. Ses Enes, içerik kıdemli borsacı.
- 113-B (28.11 19:29 'daha da prof') kalite.py ZORUNLU: en az 3 borsacı öğesi, tereddüt kelimesi yok (olabilir/sanırım/galiba/belki/muhtemelen/düşünüyorum), 'bence' ≤1, somut rakam; sıra olgu -> fiyatlanan/beklenti farkı -> benim seviyem -> tezi bozan eşik.
- 113-C (28.11 19:30 'yetmez') kalite.py ZORUNLU: en az 4 borsacı öğesi + iki çapa (değerleme/beklenti VE risk/eşik); hedge fon sabah notu düzeyi, her terim bir rakama bağlı.
- 113-D (28.11 19:33 'olmaz daha da prof') kalite.py ZORUNLU: kıyas çapası (endeks/akran/tarihsel/konsensüs), farklı görüş (piyasa ne fiyatlıyor + ben nerede ayrışıyorum), amatör dil yasağı (güzel, uçtu, fırsat, alım gerçek...), jargon sınırı 5; yapı olgu+kıyas -> fiyatlanan -> benim tezim -> asimetri+teyit+bozan seviye.
- 113-E (28.11 19:35) kalite.py ZORUNLU: fiyat dışı rakamlı kurumsal metrik (çarpan, marj, konsensüs, revizyon, rehber, EPS, ima edilen hareket) + iki yönlü senaryo (üstü teyit VE altı bozar); veri önceliği şirket belgesi > konsensüs > kendi hesap > haber.
- 113-MAX (28.11 19:37 'EN YÜKSEK PROFESYONELLİK') tek standart en yüksek: 113-B/C/D/E + her tweette kıdemli PM editör geçişi (5 soru: yeni açı, konsensüs rakamı, ayrışılan değişken, rakamlı asimetri, gereksiz kelime yok), en az 1 birincil/konsensüs verisi, ölçülebilir tez (kural 66), DONGU 'PM: a✓..e✓'.
- 113-F (28.11 19:40) Profesyonel VE anlaşılır: en ağır terim aynı cümlede 'yani ...' ile açılır (kalite.py zorunlu); aynı iskelet tekrarlanmaz, 6 biçim döner (makas, o zaman/şimdi, senaryo, akran, tersine hesap, takvim), son 3'te kullanılan biçim yok.
- 113-G (28.11 19:42) Ben dili, insan konuşması: profesyonel içerik aynı, yazış arkadaşına anlatır gibi; terim parantezde + günlük dille anlamı ('yani aynı kâr için yarı fiyat ödüyorsun'), kendi davranışı/duygusu ('acele etmiyorum', 'daha rahat ederim', 'yanıldığımı kabul ederim'), kısa satırlar.
- 114 (28.11 19:45) YZ yazım izleri yasağı: yasak.py YZ114 (X değil Y, sadece X değil Y de, üçlü yığın, uzun tire, retorik soru, hazır açılış, tezi bozar/teyit eder, acele etmiyorum/daha rahat ederim/yanıldığımı kabul ederim, masa/pusula mecazı, kritik/kilit rol/çığır açan, gözler X'te/zaman gösterecek, sonuç olarak/özetle, işaret ediyor, temkinli iyimser...). 113 örneklerindeki bu kalıplar geçersiz. Liste: YZ_IZLERI.md.
- 114-B (28.11 20:22) ek yasaklar: tekrar ettiğimiz kalıplar (tek başına sinyal değil, benim gördüğüm risk, aşırı tepki, kendi ölçeğimde), borsa gazetesi klişeleri, boş güçlendiriciler, bağlaç ≤1, sahte samimiyet, 'yani' ≤1, belirsiz zaman; + aynı gün tekrar yasağı (açılış, kapanış fiili, hüküm kelimesi; kalite.py).
- 115 (28.11 20:24) KREDİ TASARRUFU: skills/enes-kredi-tasarruf.md. Grep ile oku, komutları birleştir, çıktıyı kırp, arama standard ve tur başına ≤3, veri turda 1 kez, propose_skills günde ≤2 toplu (repo anında geçerli), mesaj kısa, taslak havuzu; doğrulama/kapı/kilit/kayıt/zincir/alt sınırlar ASLA kısılmaz.
- 111-T (28.11 20:29) K111 takipçi doğrulaması zorunlu: takipci.py (defter + oran), profil için tek WebSearch '<handle> followers'; ORAN<5x aday elenir; konu 'K111 ORAN:<n>x', gun_ozet yalnız ≥5x sayar.
- 111-M İPTAL (28.11 20:33): yalnız ORAN ≥5x; bulma: günün sıcak konusuna tepki veren küçük hesaplar (EhrmantrautCap_ 39x örneği).
- 116 (28.11 20:36) İşlem fiili yok (eklerim, çıkarırım, alıcı olurum, kenara çekilirim...); teknik öğeler (ortalama, destek, direnç, kırılım, kapanış seviyesi, RSI...) yalnız TA tweetinde; diğerlerinde temel tetikleyici ('kâr tahminleri aşağı dönerse görüşümü değiştiririm'). kalite.py zorunlu.
- 114-C (28.11 20:39) art arda aynı kalıp yasağı: son 3 tweetle yapı benzerliği ≥%45, aynı ilk kelime, aynı kapanış, tekrar eden kalıp ifade (görüşümü değiştir, aynı yerdeyim, ayrılıyorum...) HATA; Buffer'da düzenlenen metin kalite defterinde de güncellenir.
- 117 (28.11 20:44) 'Ne demiştim, ne oldu' serisi: haftada 1 teknik + 1 temel, yalnız tutan ve bilmesi en zor tek yorum, net biçim (ne demiştim + ne oldu), kart4 kiyas; eski karne listesi iptal; her gün 1 ölçülebilir temel yorum deftere.
- 117-B (28.11 20:48): 'Ne demiştik, ne oldu' başlığı + 'Bildiğiniz üzere <tarih> ... demiştik' + ne oldu; meta kapanış yok.
- 118 (28.11 21:12): tetikleyici+hüküm kapanışı tek akışta konuşur gibi ('...gerilerse fikrim değişebilir ama şu an böyle bir şey gözükmüyor, o yüzden bu fiyatlamayı mantıksız buluyorum'); kesik kapanış yasak.py'de.
- 119 (28.11 21:36): günde 2 UZUN tweet (1500-4000 kr, ≥5 paragraf), tur UZUN, kalite.py + gun_ozet sayaç.
- 120 (28.11 21:42): TEZ ÇÖZÜMÜ formatı (oyuncunun tezini sayıyla çöz, örtük varsayım + karşı veri + pozisyon), günde 1 kaynak varsa, tur TEZ.
- 121 (28.11 21:45): günde ≥1 opsiyon akışı tweeti (tur AKIS), skill enes-opsiyon-akisi, doğrulama akis_tara.py (Yahoo v8 opsiyon sembolü).
- 118-B (28.11 22:23): 'fikrim/görüşüm değişebilir' ailesi yasak; tetikleyici '-medikçe' ya da düz koşul cümlesiyle.
- 122 (29.11 10:24): Enes'in elle düzeltmeleri: okurla 'biz', veri özne değil, sunum kalıbı yok, görseli tekrar etme, kısa paragraf, 'yapay zeka'.
- 123 (29.11 10:29): insanlaştırma hattı (skill enes-insanlastir, insan_kontrol.py).
- 123-B (29.11 10:32): tarayıcısız iç insanlaştırma insan_puan.py (yayin_kontrol zorunlu, 70 altı yeniden yaz).
- 124 (29.11 10:41): HESAP YÖNETİCİSİ, sınırsız yetki; tek kaynak YONETICI.md, plan yonetici_plan.py, araştırma X_YONETIM.md; Buffer yeniden açık; alıntı tweet serbest.
- 124-B (29.11 10:47): yetenekler serbest, kurallar onaylı; günde ≥1 fikir; haftalık kredi iyileştirmesi; aylık algoritma takibi (YONETICI.md 7).
- 124-C (29.11 10:49 Enes onay): tablo tweeti haftada 2, alıntı ilk 30 dk önceliği, tur_baglam.py ile kredi tasarrufu, faktör/kuyruk yalnız uç değerde.
- 124-D (29.11 10:51): KALICILIK — repo tek kaynak; her değişiklik skills + skills_hesap + KURAL_DIZINI/TERCIHLER/YONETICI'ye; senkron_kontrol.py (YONETICI.md 9).
- 124-E (29.11 10:56): geliştirmeyi geliştirme — gelistirme.py defteri, ölçütsüz değişiklik yok, haftalık isabet raporu süreci ayarlar, aylık süreç retrosu (YONETICI.md 10).
- 122-B (29.11 11:21): "Piyasa bunu X diye fiyatlıyor. Ben aynı fikirde değilim." karşıtlık kurgusu ailesi YASAK; görüş gerekçesiyle tek düz cümle. yasak.py engeller. Yer: enes-tweet-turu, enes-fon-yoneticisi-dili, YZ_IZLERI.
- 98-c değişti (30.11 Enes 20:21 yetkisiyle): günlük 'en az 3 kartsız' zorunluluğu kalktı; görsel içeriğe göre, oran veriden (kartsız örnek 4, medyan 609 vs kartlı 346).
- 125 (Enes 30.11 20:23 'haklı bulurum, görüşüm değişir, iskonto gibi terimler çok, çok yapay zeka gibi'): 'haklı bul/çık', 'iskonto', 'katalizör', 'asimetri' yasak (yasak.py); 113-E/116 tetikleyici zorunluluğu kalktı (uyarı), 113-B borsacı öğesi 4->1 (uyarı). Kök neden: kapı kalıp kapanışı dayatıyordu.
- 112 aralık değişti (Enes 30.11 20:28): tweetler arası 20 dk alt sınırı ve tur 20-30 dk kalıbı kalktı; aralık serbest (5-60 dk), karar duruma göre.
- 126 (30.11 20:32 HATA, Enes yakaladı): $NVDA tweetinde 'Huang sonrası yönetim belirsizliği' yazıldı; Huang 23.11'de göreve iade edilmişti (8-K). Kaynak 18.11 tarihliydi. KURAL: tweette kişi/rol/şirket durumu (CEO, istifa, dava, satın alma, yasak) geçiyorsa AYNI GÜN güncel arama zorunlu; kaynak tarihi 3 günden eskiyse o cümle atılmaz. DONGU satırına 'guncel: <kaynak tarihi>'.
- 121-K (Enes 30.11 20:42): AKIS tweetleri kartlı (kendi hacim sütun kartımız), kartsız AKIS yok.
- 127 (Enes 30.11 20:47): 'Bu bir X değil' tanım-reddi kalıbı ve 'kumar' yasak (yasak.py); iki AKIS tweetinde aynı kalıp tekrarlandı.
- 128 (Enes 30.11 20:50): mecaz/süslü ifade listesi yasak (gündeme gelir, sarsıntı, sınav, nefes, fırtına, yakıt, kapı açar, çıta, fren, gaza basar, yol haritası, turnusol vb.); görsel başlıkları da düz.
- 129 (Enes 30.11 20:51): her tweet öncesi aynı konudaki tweet taraması (2 arama), en iyi görüşler kendi cümlemizle kendi görüşümüz olarak tweete katılır; cümle kopyası ve doğrulanmamış rakam yok (skill enes-fikir-tarama).
- 130 (Enes 30.11 20:58): kaynak avı: Reddit/StockTwits, podcast/röportaj, Bigdata.com analist notları, Polymarket/Kalshi, Google Trends TR; her biri günde 1, saatleri skill enes-kaynak-avi.
- 131/132 (Enes 30.11 21:02): 'büyük isimler ne diyor' haritası haftada 2; başkasının temel grafik fikri kendi verimizle günde 1 (skill enes-x-icerik).
- 104-T (Enes 30.11 21:03): kart çeşitliliği: K4.tema_sec() 7 tema dönüşümlü (son 4 tekrar yok), kart türü son 5'te en çok 1.
- 109-B (Enes 30.11 20:56 onay, 14 gün deneme): ilk geçişte 'Nvidia ($NVDA)' serbest, ad bir kez, sonrası ticker.
- 133 (Enes 30.11 21:09 'ona biraz daha benzer'): SORU kalıbı: merak sorusu tweeti soruyla bitebilir (yayin_kontrol.sh <TUR> SORU); cevap ertesi gün kartlı ayrı tweet. Cümle çevirisi yok.
- 116-B/86-U (30.11): UZUN/TEZ türünde teknik öğeler serbest (birleşik analiz), UZUN uzunluk tavanı 4000.
- KALICI KISIT DEĞİŞTİ (Enes 30.11 22:04 'kuralı değiştir, girer'): Anthropic tweete girebilir. Şart: yalnız doğrulanmış haber, tarafsız dil, övgü/yergi yok (Claude Anthropic modeli: çıkar çatışması), piyasa etkisi odaklı.
- 134 (Enes 30.11 22:07, Anthropic rehberleri): KURAL DİYETİ tur_kisa.md birincil + ornekler.md; KAPI TEST SETİ kapi_test.py (kural değişikliği öncesi zorunlu); GÜN DURUMU durum.py -> alt_veri/gun_durumu.json; arama özeti alt_veri/arama_ozet.md (ham sonuç tekrar okunmaz).
- 135 (Enes 30.11 22:18): süreklilik: devir.py (hazirla/kaydet/dogrula/eski), gece özeti 01:30 (gorevler/gece.md), 48 saat kendi alıntı, yetenek_fark.py kartları, haftalık karne (performans.md).
- 136 (Enes 30.11 22:22): A) her rakam kaynakta (rakam_kontrol.py, kapıda) B) kart-metin rakam uyumu (kart3.kart_rakam) C) iki açılış yaz, insan_puan ile seç D) TOPLU TUR: turda 2-3 tweet, sonraki tur 60-90 dk (kural 112 yerine) E) Enes aktifse tur 30 dk ertelenir (enes_aktif.py) F) zayıf zincir seyrekleşir (zincir_karne.py, Pazar) G) fiyat yalnız fiyat.py önbelleğinden.
- 137 (Enes 30.11 22:22): ONAYLANAN HER ŞEY REPODA YAŞAR. Enes'in onayladığı her kural/araç aynı turda KURAL_DIZINI + ilgili görev dosyası + yetenek dosyasına yazılır, push edilir; yetenek değiştiyse gece özeti hesaba yetenek kartı önerir. Yeni sohbet/hesap: YONETICI §5 + `devir.py hazirla`.
- 138 (Enes 30.11 22:26 'daha önce koyduğumuz ve eklemediğin kurallar varsa ekle'): denetim yapıldı; tur_kisa.md GÜNLÜK ZORUNLULAR (AKIS ≥1 kartlı, TA-STİL ≥2, UZUN denemesi, alıntı + 48 saat kendi alıntı, ilk saat ölçümü ilk_saat.py, yanıt cevap taslakları, çeşitlilik, Enes tweetlerinden öğrenme), TERCIHLER.md 30.11 bloğu, BASLA.md/HESAP_DEVRI/YONETICI §5 devir.py ile güncellendi. Eski notlardaki çelişen kurallar geçersiz; KURAL_DIZINI'nde aynı konuda EN YENİ satır geçerli.
- 139 KALDIRILDI (Enes 01.12 13:28 'kaldır bu sınırlamayı'): saat başı tweet sınırı yok; yalnız aynı dakikaya iki tweet konmaz.
- 140 (Enes 01.12 08:11): Unusual Whales bağlayıcısı (mcp__unusual__*) opsiyon akışının birincil kaynağı; X akış hesapları ikincil; yoksa yeniden bağlama notu (YONETICI §5).
- 141 (Enes 01.12 08:16): SABAH ANALİZİ HER GÜN 10:20 (01.12 08:20 Enes: hafta sonu dahil): 3 portföy (sırayla) + 2 öne çıkan hisse; temel (Unusual Whales/Bigdata.com) + karanlık havuz (UW) + X teknik görüş + kendi seviyemiz -> 1-10 puan; Enes'e rapor (≤12 satır) + puan ≥7 en güçlü bulgu 1 tweet. Kural 44'ün kaldırdığı eski 18:00 temel görevinin yerine bu biçim. Skill enes-sabah-analiz, görev gorevler/sabahanaliz.md.
- 142 (Enes 01.12 08:33): UW İÇERİK PAKETİ günde ≥2 (biri karanlık havuz): karanlık havuz bloğu, GEX, piyasa akışı, max pain, bilanço beklenen vs geçmiş hareket, içeriden işlem, açığa satış, sezonsallık, analist notu, OI teyidi, sektör ETF akışı, tahmin piyasası. Kongre/Trump/seçim verisi hariç (siyaset yok). Skill enes-uw-icerik.
- 142-B (Enes 01.12 08:35 'blok işlemlerin en dikkat çekenleri olsun'): karanlık havuz bloğu DİKKAT PUANI 0-10 (büyüklük, hisse hacmine oran, fiyat ayrışması, kümelenme/tanınırlık); ≥6 olan en yüksek tek blok tweet olur, yoksa o gün karanlık havuz tweeti yok.
- 143 (Enes 01.12 10:08): hisse analizinde Unusual Whales'in 8 katmanı (fiyat/teknik, opsiyon akışı, gamma/yapı, karanlık havuz/büyük işlem, temel, sahiplik/açığa satış, piyasa bağlamı, sentez) kullanılır; skill enes-teknik-smc + enes-sabah-analiz.
- 144 (Enes 01.12 10:08): Unusual Whales'in her özelliğinden tweet: 26 format, uw_format.py ile dönüşüm, her format ≥14 günde 1; skill enes-uw-icerik. Kongre/Trump/seçim ve kripto hariç.
- 145 (Enes 01.12 10:14): UW verimlilik paketi: akış karnesi (akis_karne.py, Cmt 14:10), ertesi sabah OI teyidi alıntısı, GEX bülteni (hafta içi 16:45), bilanço kartı, vadeli eğri (Paz 17:10, Yahoo), gün içi GEX, gün sonu net akış, tur başı alarm taraması, ikinci görüş (stance ranking), risk/oynaklık katmanı, panel, haftalık öğrenme.
- 146 (Enes 01.12): SÜREKLİLİK. Sohbet ya da hesap değişince hiçbir görev atlanmaz, kaymaz, çift çalışmaz. (a) Zincirler sonraki.py ile "şimdiden sonraki ilk doğru gün/saat"e kurulur (haftalık iş doğru haftanın gününde, bir hafta ileri atılmaz). (b) Aynı hesapta yeni sohbet: `devir.py tasi` her görevi eski run_once_at ile BİREBİR taşır, eski silinir; `oturum.py al` eski sohbeti susturur (her görev `oturum.py kontrol` DUR derse hiçbir şey yapmaz). (c) Yeni hesap: `devir.py hazirla <etiket> --kilit` zincirleri + zamanli_isler.json'daki tek seferlik işleri tam saatleriyle verir. (d) Her tek seferlik iş kurulduğu an `devir.py kaydet` ile kaydedilir. (e) sabah, gece ve nöbetçi görevleri `devir.py kontrol "<bekleyen adlar>"` çalıştırır; eksik zincir/kayıp iş/kayıtsız iş varsa hemen düzeltir. Ölçüt: kontrol çıktısı her gün SÜREKLİLİK TAMAM. Kaynak: kurallar repoda (bu dosya + YONETICI §5 + BASLA.md), yetenekler ayna; işi scriptler yapar.
- 141-B (Enes 01.12 10:25): sabah analizinde her hisse için temel (UW EPS geçmişi) + X teknik/katalizör (extended arama) + UW diğer (havuz, akış, GEX seviyeleri) üçü de zorunlu; rapor puana göre sıralı. Skill enes-sabah-analiz.
- 141-C (Enes 01.12 10:26): sabah analizinde araçlar sabit sırayla ve verimli kullanılır (UW toplu çağrılar, Bigdata.com/Alpha Vantage temel ve haber yedeği, extended X araması, stance ranking ikinci görüş), puanlar sabah_puan.py defterine yazılır, rapor sıralı + dünden değişim, Cumartesi puan karnesi. Skill enes-sabah-analiz.
- 141-D (Enes 01.12 10:30): sabah analizi YZ, YZ'yi ilgilendiren, siber güvenlik ve uzay hisselerinin TAMAMINI tarar (evren.py, ~95 hisse, Yahoo + UW toplu çağrılar); en güçlü 8 + portföy 3 + sektör lideri derin analize; rapor sektör özeti + sıralama. Skill enes-sabah-analiz.
- 141-E (Enes 01.12 10:37): sabah analizinin asıl amacı uzun vadeli portföy potansiyeli; uzun_vade.py 100 puan (büyüme, PEG, marj, analist hedefi, açığa satış/UW akıllı para, uzun vade teknik, tema), Bigdata.com tearsheet verisi, her gün portföy + ilk 10 + evrenden 10 yeni. Kısa vade puanı yalnız tweet için. Skill enes-sabah-analiz.
- 141-F (Enes 01.12 10:41): uzun vade puanında UW'nin tüm opsiyon/akış araçları (leaps akışı, OI teyidi, karanlık havuz birikimi, 13F, içeriden işlem, IV vade yapısı) uw_detay 0-10 olarak akıllı para kalemine girer. Skill enes-sabah-analiz.
- 141-G (Enes 01.12 10:44): sabah analizi/sıralama/uzun vade puanında teknik analizi kendimiz yapmıyoruz; önce Enes'in TA hesapları (J_TradezZ, Jake__Wujastyk, TrendSpider, spluscollective, Venu_7_, Shay Boloor, Serenity, Akdağ), yoksa X'teki tüm TA tweetleri; en beğenilen + en doğru (yakın tarih, fiyata yakın seviye, çoklu hesap teyidi, UW seviyesiyle örtüşme, karne) seçilir; puan uzun_vade_veri 'xta'. Skill enes-sabah-analiz + enes-teknik-smc notu.
- 66-T (Enes 01.12 13:05) TEYİT: eşik yorumunda tek kapanış 'teyit' sayılmaz; ≥3 kapanış ya da haftalık kapanışla kalıcılık. Skill enes-sonuc-takibi.
- 147 (Enes 01.12 13:12 onayı): 1 düzeltme kapısı (duzeltme_kontrol.py, yayin_kontrol'de), 2 görüş ön-onayı (Enes aktifse +10 dk), 3 her tweet kartlı, 4 geciken görev (_ORTAK: zincir her zaman kurulur, bayat tweet atlanır), 6 zayıf veri zincirleri seyrek (zincir_mod.json: vix kredi putcall aciga fed iceriden kuyruk kalabalik), 7 uzun vade verisi 2 günde bir + portföy her gün (uzun_vade.py yenile), 9 UW tarayıcı, 10 OI teyidi her sabah, 11 leaps sıralaması, 12 UW nabız 1/gün, 13 Cuma vade sonu tweeti (zincir vadesonu 16:20). Ölçüt: performans.md haftalık medyan + oturum sayısı.
- 148 (Enes 01.12 13:16 onayı): 1 TL bazlı getiri (tl.py), 2 bilançoda hız (T-60 hazırlık + T+1 yayın, ≤3 dk; skill enes-bilanco-13f), 3 balina karnesi herkese açık (akiskarne.md), 4 hikâye zinciri (hikaye.py, devamlar öncekini alıntılar), 5 tür kotası (tur_kota.py, Pazar), 6 Pazar Haftanın 4 grafiği (zincir dortgrafik 13:40), 8 altın saatler 11:00-11:40 ve 14:00-14:40 en güçlü tweetlere. Ölçüt: haftalık medyan görüntülenme, bilanço tweet hızı.
- 148-4-B (01.12 13:32): alıntı tweetinde görsel olmaz (Buffer görselle alıntıyı düşürüyor); alıntılar kartsız.

- KURAL 148-4-C ALINTI = METNİN SONUNA LİNK (01.12 13:34 Enes: 'yine alıntılayamamışsın'): X API'de quote_tweet_id yalnız Enterprise planında çalışıyor; Buffer metadata.twitter.retweet.id ile atılan tweet görselli de görselsiz de ALINTI OLMADAN çıkıyor (6b0ea1ff, 6b0ea274). Kural: alıntı tweetlerinde metadata.twitter.retweet KULLANILMAZ; metnin en sonuna boş satırdan sonra 'https://x.com/i/status/<ID>' yazılır, X bunu alıntı olarak gösterir. Assets boş kalır (link + görsel olursa alıntı kartı çıkmaz). Kural 80, 86-h, 148-4-B ve tüm alıntı görevleri buna uyar. DOĞRULANDI (01.12 13:36 Enes: 'şimdi oldu'): link yöntemi X'te alıntı olarak görünüyor. KESİN: Buffer'da metadata.twitter.retweet ASLA kullanılmaz (ne alıntı ne retweet için).
