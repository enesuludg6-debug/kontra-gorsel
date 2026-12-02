---
name: enes-gorsel
description: Enes'in X hesabındaki her tweet görseli (kart) hazırlanırken kullanılır: kart3 tasarım sistemi ve gerçek veriyle birebir grafik kuralları (kural 84).
---
Repo kopyası (propose_skills ile önerilen SKILL.md + 25.11 11:55 dosya ailesi eki). Tam kural metni KURAL_DIZINI.md kural 84; kod kart3.py; örnekler g/ornek_1..16.
VARSAYILAN DOSYA AİLESİ (Enes 25.11 11:51 beğendi): dosya (hisse/endeks), dosya_video (8 sn, günde 1-2 en önemli tweet; Buffer'a video asset olarak raw mp4 URL), haber_dosya (HABER), bilanco_dosya (BİLANÇO). Diğer kart3 düzenleri (cizgi_pro, kucuk_coklu, egim, aralik, sutun, isi, siralama, esleme, esleme_video, hikaye) konuya göre. Her kartta: marka renk zemini (MARKA sözlüğü; yoksa mavi), yalnız DOGRULANDI.txt logosu, serif spot, YÖNTEM satırı, sonuç cümlesi, son veri tarihi. Grafik verisi ham kaynakla birebir (kart3.dogrula), rakam formatı Türkçe (virgül ondalık, nokta binlik). Read ile kontrol: çakışma, kesilme, yanlış rakam.


## KART DENETİMİ (Enes 27.11 23:39 "görselleri daha da geliştirelim"): kart3.kaydet() kaydetmeden önce `denetle()` çalıştırır: kart dışına taşan/kırpılan yazı ve üst üste binen etiket bulursa `<kart>.denetim` dosyası yazar ve ekrana "KART DENETİM SORUNU" basar; yayinla_gorsel.sh bu dosya doluyken yayınlamaz. 27.11 dersleri: (1) alt başlık/spot uzun olunca sağdan kırpılıyordu, (2) olay etiketi yanlış güne konmuştu (gün içi dip ≠ kapanış dibi; etiketi doğru güne ve rakamıyla koy), (3) kanıt satırında taban oran yoktu, (4) TSLA logosu yok (logo/ klasöründe değil; shell CDN'e çıkamıyor, Enes logo PNG atarsa logo/'ya eklenir ve logo_dogrula.py ile onaylanır).


## PRO v4 (Enes 27.11 23:42 'daha da geliştir, daha profesyonel')
- cizgi_pro: seritler=[(etiket, değer, renk)] ile sağ üstte 3'lü terminal tarzı kilit rakam şeridi (ör. Zirveden / 200 günlük / Cuma hacmi), son değer renkli etiket kutusunda, eksen yazıları JetBrains Mono ve en çok 5 aralık, son değere yakın eksen yazısı gizlenir, çizgi altı hafif alan dolgusu, referans çizgisi etiketi solda mono (TEYİT 26.000). Logolu dosya kartında logo 150 px.
- Başlık Enes sesiyle (kural 102), sonuç bandı birinci tekil hüküm. Şerit rakamları da tweet rakamları gibi doğrulanmış olmalı.


## ESTETİK KART — kart4 (Enes 27.11 23:43 'görünüş olarak daha estetik istiyorum')
- Yeni varsayılan çizgi kartı: `kart4.cizgi(kicker, baslik, vurgu, seri, kahraman, kahraman_alt, olaylar, ref, alinti, kaynak, out, renk, ticker=, kiyas=, kiyas_ad=)`. Editoryal: Instrument Serif başlık (2. satır italik ve renkli), serif büyük kahraman rakam (Türkçe biçim +%6,8), mono küçük harfli etiketler, ızgarasız grafik, parlayan ince çizgi + yumuşak geçişli alan, köşeden hafif renk ışığı, alıntı biçiminde Enes'in tek cümlelik hükmü, sağ altta serif 'Enes Uludağ'. Şirket kartında logo 170 px sağ üstte, vurgu rengi şirket rengi (NVDA #76B900).
- Fontlar repoda invest/fonts/ (Instrument Serif, JetBrains Mono; OFL). kart4 import edilince yüklenir.
- Denetim kart3.kaydet ile aynı (taşma/çakışma -> yayın yok).

- kart4 v3 TASARIMCI DÜZENİ (Enes 27.11 23:47 'bir tasarımcı gibi düşün'): tek kahraman (beyaz serif dev rakam, işaret küçük-soluk, yön yalnız küçük ▲/▼), tek vurgu rengi (çizgi + italik başlık satırı), 90 px kenar ızgarası, tip ölçeği 11/17/34/58/180, kenardan kenara eksensiz grafik (yalnız zirve, olay, son değer etiketli), sağda yan=[(etiket, değer)] en çok 2 küçük veri, alıntı biçiminde Enes hükmü, ince ayraç çizgileri, iki ışık + gren + vinyet zemin.

## KART4 AİLESİ — 14 TÜR (Enes 27.11 23:49 'en az 10-15 görsel türü, hepsi estetik'); örnekler g/tur/
Hepsi aynı iskelet: üst şerit (mono, harf aralıklı) + iki satırlı serif başlık (2. satır italik vurgu, Enes sesiyle) + ince ayraç + içerik + alıntı biçiminde Enes hükmü + alt bilgi. Tek vurgu rengi (şirket rengi ya da yön). Son 3 tweette kullanılan tür tekrar edilmez.
| tür | fonksiyon | ne zaman |
|---|---|---|
| 01 çizgi | kart4.cizgi | endeks/hisse seyri, kahraman yüzde + 2 yan veri |
| 02 sıralama | kart4.siralama | aynı gün/hafta birden çok hisse kıyası, vurgulanan satır |
| 03 beklenti | kart4.beklenti | bilanço öncesi konsensüs (kural 49), logo |
| 04 sütun | kart4.sutun | çeyreklik gelir/kâr, son çubuk kesikli = beklenti |
| 05 kıyas | kart4.kiyas | A vs B iki dev rakam (faktör, iki şirket, iki dönem) |
| 06 ölçer | kart4.olcer | 0-100 göstergeler (CNN korku, kalabalık endeksi) |
| 07 ısı | kart4.isi | haftalık/günlük getiri ızgarası (6-12 hisse) |
| 08 takvim | kart4.takvim | gelecek hafta bilanço/veri takvimi |
| 09 tarihsel | kart4.tarihsel | taban oranlı tarihsel istatistik (kural 96) |
| 10 söz | kart4.soz | tartışma açan görüş tweeti, yalnız tipografi |
| 11 haber | kart4.haber | son dakika: logo + 3 numaralı olgu |
| 12 aralık | kart4.aralik | 52 haftalık aralıkta konum (2-5 hisse) |
| 13 küçük çoklu | kart4.kucuk_coklu | 4 mini grafik, aynı sektör farklı seyir |
| 14 içeriden | kart4.iceriden | yönetici alımı: dev tutar + kişi + işlem şeridi |
Kurallar: kartlardaki her rakam tweet rakamı gibi 2 kaynak; alıntı Enes sesi (kural 102), alıntı ile veri çelişmez (27.11 dersi: 'bellek ayakta' yazıp Micron −%34 göstermek yanlıştı). Denetim (kural 103) her türde çalışır.

## Hesap kopyasından birleştirilen satırlar (29.11 senkron; repo esas)
# Tweet görselleri: kart3 + grafik doğruluğu (KURAL 84, Enes 25.11.2026)
Repo kopyası: `invest/KURAL_DIZINI.md` kural 84, kod `invest/kart3.py`, örnekler `invest/g/ornek_1..6_*.jpg`. Çelişkide repo geçerli.
## Neden
- 299 sistem tweetinde gerçek grafik/ekran görüntüsü olan kartlar medyanın 1,5-4 katı gösterim aldı; kutuya rakam yazılan kartlar ortalamanın altında kaldı.
- Enes 25.11 11:38: 6 örneğin hepsini beğendi ve şart koydu: "grafiklerin gerçekten olduğu gibi konması lazım; mum gerekmez, çizgi olabilir ama grafik gerçekten o şekilde olmalı".
## Tasarım sistemi (`kart3.py`, varsayılan)
- Tek koyu tema (BG #0B0E14), tek vurgu mavi (#3D8BFF), yükseliş yeşil, düşüş kırmızı; ikinci seri için altın (#E8B44C), üçüncü için gri.
- Sabit iskelet: kicker (vurgu rengi) + başlık (en çok 2 satır) + alt başlık; ortada grafik; altta SONUÇ bandı (tweetin hükmü tek cümle); en altta kaynak + ENES ULUDAĞ.
- Yazı ölçeği 1080 px genişlikte: en küçük 22 px (kaynak), grafik etiketi ≥ 24, sonuç 30-34, başlık 56-72.
- Düzenler: `cizgi_olay` (fiyat + olay işaretleri), `esleme` (dönem karşılaştırma, zirveden yol), `siralama` (sıralı yatay çubuk), `isi` (ısı haritası), `bilanco` (gelen vs beklenti kutuları), `goreli` (iki seri, ilk gün 100).
- Haber/portföy/makro tweetlerinde varsayılan GRAFİK; kutu kart yalnız bilanço rakamında. Son 3 düzen tekrar etmez.
- Logo yalnız `logo/DOGRULANDI.txt` listesindeyse; emin değilsen logosuz.
## Grafik doğruluğu (pazarlıksız)
1. Veri yalnız ham kaynaktan: Yahoo chart uç noktası günlük kapanış, şirket bülteni, resmi kurum. Yumuşatma, ara değer uydurma, nokta atlama, elle düzeltme YOK.
2. Çizilen seri kaynakla birebir: `kart3.dogrula(seri, kaynak_seri)` hata verirse kart çizilmez.
3. Son nokta gerçek son kapanış; kart alt başlığında "son veri GG.AA.YYYY" (kart3 otomatik).
4. Olay işareti gerçek tarihteki noktaya (gece bilançosunda tepki günü).
5. Eksen etiketleri gerçek değer, tarih ekseni gerçek tarih; y ekseni sıfırdan başlamak zorunda değil ama hareketi abartacak kırpma yok (seri aralığının %3-6 payı).
6. Tweet metnindeki her rakam grafikteki veriyle aynı.
7. Read ile bak: şekil kaynaktaki grafikle (Yahoo/TradingView görüntüsü) aynı mı; etiketler çakışıyor mu, kesiliyor mu.
- Mum grafik gerekmez; çizgi yeterli.
## Dosya ailesi — VARSAYILAN (Enes 25.11 11:51 beğendi)
Okurda "bunu hazırlarken çok emek vermiş" hissi uyandırmak için: daha çok veri katmanı + sinematik görünüm + video.
- `dosya`: hisse/endeks grafiği. Marka renginde ışıklı zemin (`kart3.MARKA`; yoksa mavi), parlayan fiyat çizgisi, aynı başlangıca ölçekli kıyas endeksi (gri), olay şeritleri (bilanço, karar günleri), altta "zirveden uzaklık" paneli, 4 istatistik (dönem getirisi, kıyas getirisi, en derin düşüş, bugün zirveden), sonuç cümlesi, YÖNTEM satırı.
- `dosya_video`: aynı kartın 8 saniyede çizilen videosu; günde 1-2, günün en önemli tweetinde. Buffer'a video asset olarak raw mp4 URL'si.
- `haber_dosya`: HABER. Numaralı 3 olgu (büyük rakam + kısa açıklama) + etkilenen hisselerin 5 günlük mini grafikleri.
- `bilanco_dosya`: BİLANÇO. Her kalemde gelen rakam, beklentiye göre fark yüzdesi, beklenti işaretli çubuk; sağda çeyreklik trend sütunları (son çeyrek marka renginde).
- Ortak: serif italik spot cümlesi, üst şeritte tür etiketi (DOSYA/HABER/BİLANÇO) ve veri tarihi, yalnız doğrulanmış logo, Türkçe sayı biçimi (virgül ondalık, nokta binlik).
- Diğer kart3 düzenleri konuya göre kullanılır: `cizgi_pro`, `hikaye`, `kucuk_coklu`, `egim`, `aralik`, `sutun`, `isi`, `siralama`, `esleme`, `esleme_video`.
## Ölçüm
- 2 hafta (25.11-09.12) kart3 kartları vs eski kartlar göreli görüntülenme ve beğeni (perfogren, `duzen` sütunu).

## KURAL 104-T ÇEŞİTLİLİK (Enes 30.11 21:03)
Her kartta önce `K4.tema_sec()`: 7 tema (gece, bordo, orman, mor, komur, krem, gazete), son 4 kartta kullanılan tekrar edilmez. Kart türü son 5 kartta en çok 1 kez. Katalog g/tur/15_temalar.jpg.

- KURAL 151 GÖRSEL YÖNÜ (Enes 01.12 15:00-15:01: 'görsellerimizi hiç beğenmiyorum', seçim 'grafik ağırlıklı', örnek hesaplar Shay Boloor, Serenity (@aleabitoreddit), Wall St Engine, J_tradezZ): Hisse tweetlerinde varsayılan kart kart5.grafik: logo + $T + son fiyat/değişim, yön etiketi (kural 149), en çok 2 satır başlık, kartın yarısı gerçek mum grafiği (sağda fiyat ekseni, hacim, 200g ort., en çok 2 seviye, son fiyat etiketi), altta 3 kilit rakam kutusu. Bu hesapların ortak çizgisi: süssüz, bilgi yoğun, gerçek grafik ve tablo; dekoratif serif/editoryal kart yok. Onların görselleri KOPYALANMAZ, yalnız sadelik ve bilgi yoğunluğu örnek alınır. kart4 editoryal kartlar yalnız grafiği olmayan veri (endeks anketi vb.) için ve kart5 çizgisine taşınana kadar. Kart rakamları metinle birebir (136-B).

- KURAL 151-B ÖRNEK HESAP GÖZLEMİ (Enes 01.12 15:14 ekran kaydı: Wall St Engine, Shay Boloor, Enrich Trades): bu hesaplar TASARLANMIŞ YAZILI KART KULLANMIYOR. Görsel türleri: (1) beyaz zeminli 'uygulama ekranı' fiyat grafiği: şirket adı + logo, büyük fiyat, yeşil/kırmızı değişim satırı, çizgi grafik, dönem sekmeleri (kart6.app_grafik); (2) haber tweetinde şirket logoları yan yana karo, yazısız (kart6.logo_cift); (3) teknik tweette beyaz zeminli mum grafik + çizilmiş seviye/trend (kart6.mum_beyaz); (4) portföy/liste için düz tablo ekran görüntüsü tadında tablo. Yorum, yön ve rakamlar METİNDE; görselde başlık cümlesi, yön etiketi, süs yok. Metin biçimi: Wall St Engine haberde BÜYÜK HARFLİ tek satır manşet + madde işaretli rakamlar (bilanço: kalem, gerçekleşen, (Beklenti X) 🟢/🔴); Shay 'Bence ...' ile başlayan net görüş + 2-3 kısa paragraf. Varsayılan: hisse/fiyat tweeti -> kart6.app_grafik; haber/ortaklık -> kart6.logo_cift; TA -> kart6.mum_beyaz; bilanço önizleme/çoklu kıyas -> kart5.tablo. kart4 editoryal kartlar emekli. Bu kurala Enes onayı sonrası geçilir (01.12 15:20 örnekler gönderildi).

- KURAL 151-C GÖRSEL SİSTEMİ ONAYLI (Enes 01.12 15:21: 'bunları beğendim'): 151-B geçerli ve VARSAYILAN. (a) LOGO: her şirketin KENDİ logosu `logo_hq.py` ile (sıra: simple-icons resmi vektör + marka rengi -> nvstly ticker PNG -> eski logo/). Evrenin 94 hissesi + portföy indirildi; eksik: SNDK ONTO FN RBRK IRDM KRMN FLY CBRS (Enes dosya atarsa logo_hq/<T>.png). Uydurma/çizilmiş logo yok; logo yoksa logo karosu kullanılmaz. (b) FİYAT GRAFİĞİ: kart6.app_grafik, gerçek Yahoo verisiyle birebir; atmadan önce son fiyat ikinci kaynakla (UW ohlc ya da haber) kontrol, tutmazsa atma. (c) TEKNİK ANALİZ TWEETİ (141-G ile): teknik yorum YALNIZ Enes'in TA hesaplarından / X'teki en çok beğenilen ve en doğru TA tweetlerinden alınır; o tweetteki çizimin AYNISI ya da çok benzeri (aynı seviyeler, aynı trend çizgisinin başlangıç-bitiş noktaları, aynı formasyon) bizim gerçek verili beyaz mum grafiğimize (kart6.mum_beyaz seviyeler/trend) çizilir. Onların görseli kopyalanmaz ve hesap adı anılmaz (rakip büyütülmez); seviyeler kendi grafiğimizde veriyle doğrulanır, tutmayan seviye çizilmez. Kaynak tweet bulunamazsa TA tweeti atılmaz. (d) HABER/ORTAKLIK: kart6.logo_cift resmi logolarla. (e) BİLANÇO KIYASI: kart5.tablo. (f) KİŞİ FOTOĞRAFI KULLANILMAZ (gerçek kişi fotoğrafı indirilip görsele konmaz, ünlü olsa da); kişi haberinde şirket logosu + sözü metinde. (g) Görselde yorum/başlık cümlesi yok; yön ve yorum metinde (149). kart4/kart5.grafik editoryal kartlar emekli.

- KURAL 152 KULLANICI ADI (Enes 01.12 15:25: 'kullanıcı adımı yanlış yazmışsın, bir daha aynı hatayı yapma'): Enes'in X kullanıcı adı @eufinans (ad: Enes Uludağ). 'EnesInvestUS' yalnız iç proje/dosya adı; hiçbir görselde, metinde, imzada kullanıcı adı olarak YAZILMAZ. Kartlar kullanıcı adını yalnız invest/hesap.py KULLANICI'dan alır; kapı metinde @EnesInvestUS görürse DURDURUR. Yeni hesap devrinde hesap.py güncellenir.

- KURAL 153 TA YALNIZ ENES EKRAN GÖRÜNTÜSÜYLE (Enes 01.12 15:28): teknik analiz tweeti YALNIZ Enes'in sohbete attığı TA ekran görüntüsünden hazırlanır: görseldeki seviye, trend çizgisi ve formasyon kart6.mum_beyaz ile kendi gerçek grafiğimize aynen/çok benzer çizilir, Enes'e taslak + kart gönderilir. Sistem (tur, sabah analizi, sabit görevler) kendi başına TA tweeti ATMAZ ve X'te TA hesabı TARAMAZ; 141-G'nin 'X'ten TA bul' kısmı ve 151-C(c) bununla DEĞİŞTİ. TA-STİL günlük kotası kaldırıldı. X araması (WebSearch allowed_domains x.com/twitter.com, X_NABIZ yöntemi) yalnız TEMEL içerik için: Enes'in önerdiği hesaplar Shay Boloor (@StockSavvyShay), Serenity (@aleabitoreddit), Wall St Engine (@wallstengine) ve diğer temel analiz hesapları; haber, bilanço, değerleme, tedarik zinciri fikri. Fikir kendi cümlemizle, 2 kaynakla, hesap adı anılmadan.

- KURAL 151-D ORTAKLIK GÖRSELİ = LOGO YAN YANA (Enes 01.12 16:25, CrowdStrike | AWS örneği 'çok beğendim, kurallara ekle'; örnek: invest/ornek_stil/enes_begendi_logo_yan.jpg, yalnız stil referansı, paylaşılmaz): iki şirket arasındaki ortaklık, anlaşma, yatırım, müşteri haberi -> kart6.logo_yan([T1,T2], out): koyu düz zemin (#111), sol ve sağda şirketlerin logoları, ortada ince dikey renkli çizgi, başka hiçbir yazı yok, 16:9. Logo önceliği: logo_hq/<T>_yazi.png (şirketin resmi yazılı logosu, Enes ya da resmi kaynaktan) > logo işareti + şirket adı kalın beyaz. kart6.logo_cift (renkli karo) yalnız yazılı logo yoksa yedek. Bu görsel türü 151-C(d)'nin yerine geçer.

- KURAL 157 GÖRSELDE KAYNAK YOK (Enes 01.12 17:27: 'görsellerde veriyi nereden aldığını yazmanı istemiyorum, Yahoo Finance vs'): hiçbir kart/görselde 'Kaynak', 'Veri: Yahoo Finance', 'Unusual Whales' gibi veri kaynağı satırı yazılmaz. Tüm kart modüllerinden (kart, kart2, kart3, kart4, kart5, kart6) kaynak satırı kaldırıldı; kaynak parametresi verilse de basılmaz. Kaynak doğrulaması (2 kaynak, arama_ozet.md) içeride aynen sürer; yalnız görselde görünmez. Görselde imza olarak yalnız @eufinans / Enes Uludağ kalır.

- KURAL 151-E AKIŞ KARTI (Enes 01.12 19:49, Flow God/Bullflow örneği 'günün en dikkat çekenini bul, bu tarz görselle tweet at'): günün en dikkat çekici opsiyon akışı (UW get_flow_alerts: ask tarafı, OTM, en yüksek prim, önceki OI'ye göre büyük) -> akis_kart_ornek.py tarzı kart: koyu kart, 'TICKER STRIKE Call' yeşil başlık + vade, kontrat fiyatı, Ask/Bid primi, hacim, önceki OI, toplam prim, fiyata uzaklık, hisse fiyatı; altta hissenin gün içi fiyat çizgisi (sarı) + prim çubuğu (yeşil, saat). Başka sitenin adı/logosu yok, kaynak yazılmaz (157). Metin: 'X'te bugün ... call'larına N dakikada Y milyon dolar girdi.' + OI ve ask açıklaması + düz bir 'Bence ...' görüşü + somut seviye/senaryo ile kapanış (kalıp kapanış yok, 158).

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.

- KURAL 161 GÖRSEL ÇEŞİTLİLİĞİ: BAZEN SADECE LOGO (Enes 01.12 23:46: 'görsel olarak sürekli grafikler yapmışsın, tamam onları yap ama bazen de sadece logo vs koyabilirsin'): grafik/tablo kartları (kart6.app_grafik, mum_beyaz, kart5.tablo, akış kartı) VARSAYILAN kalır; ama kartlı tweetlerin yaklaşık 4'te 1'i SADECE LOGO görseli olur: tek şirket kart6.logo_tek(t, out) (koyu düz zemin, şirketin kendi logosu + adı, başka yazı/rakam yok), iki şirket kart6.logo_yan([t1,t2], out). Logo için uygun tweetler: haber/son dakika, görüş tweeti, bilanço DÜŞÜNCE tweeti, ortaklık/satın alma, kısa yorum; rakam karşılaştırması olan tweet (bilanço sonucu, akış, teknik) grafik/tabloda kalır. Art arda 3 kartlı tweet aynı görsel türünde olmaz (gun_ozet 'son 3 düzen'). Logo yoksa (logo_hq eksik: SNDK ONTO FN RBRK IRDM KRMN FLY CBRS) logo görseli yapılmaz, grafik kullanılır. kayit.py --duzen logo-tek | logo-yan.

- KURAL 160-D BİLANÇO SONUÇ TWEETİ GÖRSELSİZ ATILMAZ (Enes 02.12 00:25: 'neden görsel koymadın'): 01-02.12 gecesi 5 sonuç tweeti hız için kartsız atıldı, bu HATAYDI. Sonuç tweeti her zaman beklenti | gerçekleşen kartıyla (python3 invest/bilanco_kart.py <T> '<satırlar>', 1 dakikada çizilir; hazırlık görevi şablonu önceden hazırlar) ya da kart çizilemiyorsa en azından kart6.logo_tek. Bülten gelir gelmez: rakam -> kart -> git push -> raw URL 200 kontrolü -> tweet; bu sıra 3 dakikayı geçmez. Düşünce tweetleri logo ya da kart taşır (161). Toplu gece sonucu (160-B d) kart5.tablo ile.

- KURAL 160-E BİLANÇO GÖRSELİ = SADECE ŞİRKET LOGOSU (Enes 02.12 00:27: 'bilançolarda görsel sadece şirketin logosu olsun'): BÜTÜN bilanço tweetlerinde (beklenti, sonuç, düşünce, detay, çağrı, toplu) görsel YALNIZ şirketin kendi logosu: tek şirket kart6.logo_tek(T, out), birden çok şirket kart6.logo_sira([T1,T2,...], out). Tablo/grafik kartı (bilanco_kart.py, kart5.tablo) bilanço tweetinde KULLANILMAZ; rakamlar metinde (160 madde formatı). 160-D 'görselsiz atılmaz' geçerli: logo her zaman var. Logo yoksa (logo_hq eksik) şirket adı yazılı logo_tek (yalnız ad) kullanılır. 160-B/160-D'deki kart ifadeleri bununla değişti.

- KURAL 160-F BİLANÇO SONRASI 'NEDEN' TWEETİ (Enes 02.12 00:31: 'bilançolardan sonra bilanço neden düşmüş olabilir veya bilançoda ne iyiydi ki yükseldi tarzı tweetler de paylaş'): her bilanço sonrası, seans sonrası hareket belirgin olduğunda (±%5 ya da opsiyon beklentisine yakın), sonuç tweetinden 15-40 dk sonra NEDEN tweeti atılır (düşünce tweetiyle birleşebilir, tek tweet). Biçim: '$T beklentiyi geçti ama %X düştü. Neden?' ya da '$T neden %X yükseldi?' + 2-3 madde '• <somut sebep, rakamla>' (rehber vs beklenti, kilit metrik yavaşlama/hızlanma, marj, önceden fiyatlanma/gün içi yükseliş, yıllık getiri, sulandırma, yönetim belirsizliği, geçmiş bilanço tepkisi) + 1 kısa görüş cümlesi ('Bilançoyu beğendim/beğenmedim', 149 net yön). Sebepler haber/analist/şirket bülteninden (2 kaynak ya da 'civarı'); uydurma sebep yok. Görsel 160-E: yalnız şirket logosu. Bir bilanço toplam 6 tweet sınırı içinde.
- KURAL 162 ORİJİNAL RENKLİ LOGO, HER TWEETTE (Enes 02.12 00:32: 'görsellerde logolar şirketin kendi renginde olsun, orijinal logolar olsun; bunu her tweet için söylüyorum, sadece bilanço tweetleri değil'): bütün görsellerde (logo_tek, logo_sira, logo_yan, app_grafik başlık logosu, tablo, akış kartı) logo invest/logo_orj.py'den: önce gilbarbara/logos orijinal renkli SVG (tam logo, yoksa ikon), sonra nvstly renkli PNG, sonra simple-icons işareti MARKA RENGİNDE, en son beyaz PNG (yalnız orijinali beyaz/tek renk olanlar, ör. MRVL). Logoyu beyaza boyamak YASAK. Zemin logo_orj.zemin(): orijinal logo koyu renkliyse beyaz zemin, açık renkliyse koyu zemin (renk bozulmaz). Eksik şirket için ticker->slug AD sözlüğüne eklenir; bulunamazsa logo yerine şirket adı yazılır (uydurma logo yok). raw.githubusercontent önbelleği yüzünden değişen görsel YENİ DOSYA ADIYLA push edilir.

- KURAL 162-B LOGO BÜYÜKLÜĞÜ (Enes 02.12 00:44: 'logolar çok küçük kalıyor, biraz büyük olsun'): logo görselinde logo karenin büyük kısmını kaplar. logo_tek: tam (yazılı) logo genişliğin ~%84'ü / yüksekliğin en çok %62'si; ikon + ad: ikon genişliğin %40'ı, yüksekliğin %56'sı. logo_sira: her logo kendi diliminin %90'ı, yüksekliğin %50'si. logo_yan: her logo genişliğin %44'ü. Küçük, ortada kaybolan logo görseli atılmaz; Read ile bakılıp 'logo baskın mı' kontrol edilir.
- KURAL 165 GÖRÜŞME ALINTI KARTI (Enes 02.12 10:27 örneği): bilanço görüşmesi (earnings call) tweetlerinde görsel ya şirketin orijinal logosu ya da alıntı kartıdır (ya da ikisi). `python3 invest/alinti_kart.py <T> <out> '<ad>' '<unvan>' '<tarih>' '<kırmızı kısım>' ['<siyah devam>']`: solda şirket logosu (kişi fotoğrafı YOK, 151-C f), ad + unvan · şirket, tarih; alıntının en önemli cümlesi kırmızı, devamı siyah. Alıntı BİREBİR olmalı (transkript, şirket açıklaması ya da iki haber kaynağında aynı kelimeler); uydurma/yeniden kurulmuş alıntı yok. Tweet metninde alıntı Türkçe kendi cümlemizle + ne demek + bence. Etiketli giriş ('Ne demek:') yasak, 'Yani ...' ile bağla.
- KURAL 166 GÜNÜN OLAYLARI HER GÜN BAŞINDA (Enes 02.12 10:32): ABD borsasının açık olduğu her hafta içi gün 10:30'da ilk tweet 'Bugünün önemli olayları (TSİ)' listesi (sabit zincir 'olaylar', gorevler/olaylar.md). Kendi önceliğimize göre seçilir (makro veri + YZ/çip/siber/uzay/yazılım bilançoları), saatler TSİ, yalnız $TICKER, sonda 'Bence gecenin ana olayı ...'. Görsel logo_sira. Kural 83'ün 11:12 listesi bunun yerine geçer (aynı gün ikinci liste yok).
