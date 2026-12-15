# gorsel
Ne zaman: Tweet görseli seçerken ve çizerken: tür->görsel eşleşmesi, logo ve grafik araçları.
Onaylı örnekler: `invest/kitap3/ornek/` (numara = 4.2'deki tür). Yeni görsel bunlara benzemeli.

## BÖLÜM 4 — GÖRSEL (onaylı, Enes 04.12 22:22-22:25; kartlar ve veri yazısı 23:52-23:55)

4.1 GENEL
- Grafikler dikey (1080x1350, telefon boyu), koyu TradingView tarzı (`tv_grafik.py --dikey`), büyük yazı, önemli seviye sarı etiket.
- Logo görseli (şirket haberi, logo bandı): logo ŞİRKETİN KENDİ RENKLERİNDE (logo_orj, beyaza boyanmaz), büyük, beyaz zeminde; beyaz zeminde görünmüyorsa siyah zemin.
- Kendi yazı/rakam kartımız yok; TEK istisna `sade_kart.py` kartları (bilanço beklentisi, opsiyon akışı, blok işlem).

4.1-A GRAFİK YALNIZ TEKNİK ANALİZDE (Enes 05.12 10:45, P=BQP tweeti grafikli diye silindi): fiyat/zaman serisi grafiği (tv_grafik, logo_bant, makro seri) yalnız TEKNIK tweette kullanılır. Haber, akış, makro, kripto, rotasyon, Fed, VIX, sert hareket tweetlerinde grafik YOK: şirket/kripto logosu, sade_kart kartı, sabit görsel (olaylar, korku göstergesi) ya da Enes'in fotoğrafı.
4.1-A2 GÖRSELSİZ TWEET YOK (Enes 05.12 10:48, DRAM tweeti görselsiz diye silindi): Günaydın dışında her tweet görselli. Logo yoksa logo_orj.al(T) ile GitHub'dan çekilir (nvstly/icons, gilbarbara/logos, lobehub/lobe-icons); yine yoksa konunun şirket/kurum logosu; o da yoksa Enes'ten istenir, tweet bekletilir.
4.1-B VERİ YAZISI YOK (Enes 23:52): hiçbir görselde veri/kaynak yazısı olmaz ("Veri: ...", "Kaynak: ...", Unusual Whales, Yahoo, BLS vb.). Kaynak tweet metninde ya da alt_veri/arama_ozet.md'de kalır. Görselin alt satırında yalnız tarih ve/veya @eufinans.

4.1-C KART ZEMİNİ (Enes 23:54): sade_kart kartlarında arka plan şirketin logo rengi (logo_hq/renk.json); renk bilinmiyorsa ya da beyaz kayıtlıysa siyah (#111111). Logo zeminde düz TEK RENK (koyu zeminde beyaz, açık zeminde koyu), beyaz kutu yok, logonun iç boşlukları korunur (ör. Broadcom dalgası). Renk eksikse renk.json'a resmi marka rengi eklenir.

4.1-D KART DÜZENİ (Enes 23:50-23:54, "çok daha sade"): tek büyük rakam + en çok 3 küçük ayrıntı; tablo, çerçeve, simge, açıklama paragrafı yok. Yazı Inter, opsiyon satırlarındaki rakamlar JetBrains Mono.

4.2 TÜR -> GÖRSEL (araç; örnek dosya)
- Şirket haberi (anlaşma, ürün, yönetim, dava): renkli logo (`kart6.logo_tek`; ornek/01).
- Ortaklık / birden fazla hisse: bütün logolar TEK renk, zemin TEK renk, aralarında ince çizgi; varsayılan siyah zemin + beyaz logolar (`gorsel_coklu.py`; ornek/02).
- Kişi haberi: yalnız Enes'in gönderdiği fotoğraf (internetten ünlü fotoğrafı alınmaz); yoksa şirket logosu.
- Teknik analiz: dikey grafik, seviyeler sarı etiket (`tv_grafik.py --dikey`; ornek/03). FORMASYON ÇİZİLİR (Enes 05.12 15:54 'neden çizmedin fincanı'): tweette formasyon adı geçiyorsa grafikte de çizilir: fincan/çanak = ENES ÖRNEĞİ (ornek/fincan_kase.jpg): aylık mum (`--aralik 1mo`, tüm geçmiş), `--kase SOLTARIH,son+2,KENAR,DIP` -> kenar seviyesinde düz üst çizgi + altta simetrik kalın mavi yay + yarı saydam mavi dolgu; yay mumların ALTINA sarkar (dip, en düşük mumun epey altında), kırılım mumu kasenin üstünde görünür. `--kavis` (mumlara yapışık çizgi) fincan için KULLANILMAZ, trend/bayrak/üçgen kenarı `--cizgi T1:p1:T2:p2`, kırılım seviyesi `--seviye`. Yalnız yatay çizgiyle formasyon anlatılmaz.
- Sert hareket / zirve-dip kırılımı: renkli logo (`kart6.logo_tek`); grafik yalnız TA tweetiyse (4.1-A).
- Opsiyon akışı: akış ekranı kartı (`sade_kart.py opsiyon <T> "<tarih>" "<spot>" '<satırlar json>'`; ornek/15). Üstte tek renk logo + $TICKER + hisse fiyatı, büyük toplam prim, altta 1-4 satır (saat, vade, kullanım + C/P, adet, prim, ask %); en büyük prim ilk satır ve vurgulu; call yeşil, put kırmızı. Kontrat her zaman UW get_flow_alerts ile doğrulanır. Hacim > OI ise "yeni pozisyon" denmez, ertesi gün OI ile teyit.
- Kurumsal blok / karanlık havuz işlemi: blok kartı (`sade_kart.py akis <T> "BLOK İŞLEM · KARANLIK HAVUZ" "<tutar>" "<adet · tek işlem>" "Fiyat=.." "Saat=.."`; ornek/16). Yön (alım/satım) veride yoksa "alım" yazılmaz; QCT/ortalama fiyat işlemi korunma olabilir, tweet metninde belirtilir.
- Bilanço öncesi: sade beklenti kartı (`sade_kart.py bilanco <T> "<gün · saat · çeyrek>" "Gelir=.." "Hisse başı kâr=.."`; ornek/06). Tablo yok, en çok 3 satır, alt satır "Analist ortalaması". Eski bilanco_kart.py kullanılmaz. Beklenti iki kaynakta farklıysa teyitli olan yazılır.
- Bilanço rakamları ve tepki: renkli logo (grafik yok, 4.1-A).
- Makro veri (istihdam, enflasyon, ISM, PCE): grafik yok (4.1-A); Enes'in sağladığı haber görüntüsü ya da ilgili kurum logosu (4.1-A2). BLS logosu: logo_orj/BLS_KURUM.png (TÜFE, ÜFE, istihdam).
- Fed kararı/konuşması: Enes'in Fed fotoğrafı; yoksa Fed logosu (4.1-A2).
- Piyasa geneli/rotasyon: grafik yok (4.1-A); ilgili şirket logoları (gorsel_coklu).
- Günaydın: GÖRSELSİZ (Enes 22:25 "logosuz olsun").
- Günün önemli olayları: SABİT ÖZEL GÖRSEL, her gün aynı tasarım, yalnız tarih değişir (`gorsel_olaylar.py`; ornek/10).
- Korku-Açgözlülük: yarım daire gösterge (`kart_gosterge.py`; ornek/11). VIX, vadeliler, GEX: grafik yok (4.1-A); ilgili logo/sabit görsel (4.1-A2); seviye konuşan TA tweetiyse grafik.
- Kripto (büyük olay): grafik yok (4.1-A); kripto logosu (yoksa logo_orj.al ile çekilir, 4.1-A2).
- Analist fikri, tez, uzun analiz: tek şirketse renkli logo, birden çoksa gorsel_coklu (grafik yok, 4.1-A).

4.3 Logo yoksa yazıyla logo çizilmez: logo_orj -> şirket sitesi/resmi X profil fotoğrafı -> Enes'ten iste. Beyaz kutulu logo renkli zemine konmaz.
4.4 TA grafiği kaynağın birebir kopyası olmaz (farklı zaman dilimi/yakınlık; ta_kaynak kaydı). Yükleme `GORSEL_TUR=LOGO|KISI|FIYAT|HABER|SABIT|KART`.
