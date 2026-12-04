# gorsel
Ne zaman: Tweet görseli seçerken ve çizerken: tür->görsel eşleşmesi, logo ve grafik araçları.
Onaylı örnekler: `invest/kitap3/ornek/` (numara = 4.2'deki tür). Yeni görsel bunlara benzemeli.

## BÖLÜM 4 — GÖRSEL (onaylı, Enes 04.12 22:22-22:25; kartlar ve veri yazısı 23:52-23:55)

4.1 GENEL
- Grafikler dikey (1080x1350, telefon boyu), koyu TradingView tarzı (`tv_grafik.py --dikey`), büyük yazı, önemli seviye sarı etiket.
- Logo görseli (şirket haberi, logo bandı): logo ŞİRKETİN KENDİ RENKLERİNDE (logo_orj, beyaza boyanmaz), büyük, beyaz zeminde; beyaz zeminde görünmüyorsa siyah zemin.
- Kendi yazı/rakam kartımız yok; TEK istisna `sade_kart.py` kartları (bilanço beklentisi, opsiyon akışı, blok işlem).

4.1-B VERİ YAZISI YOK (Enes 23:52): hiçbir görselde veri/kaynak yazısı olmaz ("Veri: ...", "Kaynak: ...", Unusual Whales, Yahoo, BLS vb.). Kaynak tweet metninde ya da alt_veri/arama_ozet.md'de kalır. Görselin alt satırında yalnız tarih ve/veya @eufinans.

4.1-C KART ZEMİNİ (Enes 23:54): sade_kart kartlarında arka plan şirketin logo rengi (logo_hq/renk.json); renk bilinmiyorsa ya da beyaz kayıtlıysa siyah (#111111). Logo zeminde düz TEK RENK (koyu zeminde beyaz, açık zeminde koyu), beyaz kutu yok, logonun iç boşlukları korunur (ör. Broadcom dalgası). Renk eksikse renk.json'a resmi marka rengi eklenir.

4.1-D KART DÜZENİ (Enes 23:50-23:54, "çok daha sade"): tek büyük rakam + en çok 3 küçük ayrıntı; tablo, çerçeve, simge, açıklama paragrafı yok. Yazı Inter, opsiyon satırlarındaki rakamlar JetBrains Mono.

4.2 TÜR -> GÖRSEL (araç; örnek dosya)
- Şirket haberi (anlaşma, ürün, yönetim, dava): renkli logo (`kart6.logo_tek`; ornek/01).
- Ortaklık / birden fazla hisse: bütün logolar TEK renk, zemin TEK renk, aralarında ince çizgi; varsayılan siyah zemin + beyaz logolar (`gorsel_coklu.py`; ornek/02).
- Kişi haberi: yalnız Enes'in gönderdiği fotoğraf (internetten ünlü fotoğrafı alınmaz); yoksa şirket logosu.
- Teknik analiz: dikey grafik, seviyeler sarı etiket (`tv_grafik.py --dikey`; ornek/03).
- Sert hareket / zirve-dip kırılımı: logo bandı + grafik (`logo_bant.py <T> --ay 3`; ornek/04).
- Opsiyon akışı: akış ekranı kartı (`sade_kart.py opsiyon <T> "<tarih>" "<spot>" '<satırlar json>'`; ornek/15). Üstte tek renk logo + $TICKER + hisse fiyatı, büyük toplam prim, altta 1-4 satır (saat, vade, kullanım + C/P, adet, prim, ask %); en büyük prim ilk satır ve vurgulu; call yeşil, put kırmızı. Kontrat her zaman UW get_flow_alerts ile doğrulanır. Hacim > OI ise "yeni pozisyon" denmez, ertesi gün OI ile teyit.
- Kurumsal blok / karanlık havuz işlemi: blok kartı (`sade_kart.py akis <T> "BLOK İŞLEM · KARANLIK HAVUZ" "<tutar>" "<adet · tek işlem>" "Fiyat=.." "Saat=.."`; ornek/16). Yön (alım/satım) veride yoksa "alım" yazılmaz; QCT/ortalama fiyat işlemi korunma olabilir, tweet metninde belirtilir.
- Bilanço öncesi: sade beklenti kartı (`sade_kart.py bilanco <T> "<gün · saat · çeyrek>" "Gelir=.." "Hisse başı kâr=.."`; ornek/06). Tablo yok, en çok 3 satır, alt satır "Analist ortalaması". Eski bilanco_kart.py kullanılmaz. Beklenti iki kaynakta farklıysa teyitli olan yazılır.
- Bilanço rakamları: renkli logo. Bilanço analizi/tepki: logo bandı + grafik.
- Makro veri (istihdam, enflasyon, ISM, PCE): verinin kendi zaman serisi grafiği, aynı koyu tarz, son değer sarı etiket (ornek/07).
- Fed kararı/konuşması: Enes'in Fed fotoğrafı; yoksa faiz grafiği.
- Piyasa geneli/rotasyon: endeks ya da sektör ETF grafiği (ornek/08).
- Günaydın: GÖRSELSİZ (Enes 22:25 "logosuz olsun").
- Günün önemli olayları: SABİT ÖZEL GÖRSEL, her gün aynı tasarım, yalnız tarih değişir (`gorsel_olaylar.py`; ornek/10).
- Korku-Açgözlülük: yarım daire gösterge (`kart_gosterge.py`; ornek/11). VIX: VIX grafiği (ornek/12). Vadeliler, GEX: endeks grafiği + seviyeler.
- Kripto (büyük olay): BTC grafiği (ornek/14).
- Analist fikri, tez, uzun analiz: tek şirketse logo bandı + grafik, sektörse ETF grafiği.

4.3 Logo yoksa yazıyla logo çizilmez: logo_orj -> şirket sitesi/resmi X profil fotoğrafı -> Enes'ten iste. Beyaz kutulu logo renkli zemine konmaz.
4.4 TA grafiği kaynağın birebir kopyası olmaz (farklı zaman dilimi/yakınlık; ta_kaynak kaydı). Yükleme `GORSEL_TUR=LOGO|KISI|FIYAT|HABER|SABIT|KART`.
