# gorsel
Ne zaman: Tweet görseli seçerken ve çizerken: tür->görsel eşleşmesi, logo ve grafik araçları.

## BÖLÜM 4 — GÖRSEL (onaylı, Enes 04.12 22:22-22:25)
4.1 GENEL: grafikler dikey (1080x1350, telefon boyu), koyu TradingView tarzı (`tv_grafik.py --dikey`), büyük yazı, önemli seviye sarı etiket. Logolar ŞİRKETİN KENDİ RENKLERİNDE (logo_orj, beyaza boyanmaz), büyük, beyaz zeminde; beyaz zeminde görünmüyorsa siyah zemin. Kendi yazı/rakam kartımız yok.
4.2 TÜR -> GÖRSEL:
- Şirket haberi (anlaşma, ürün, yönetim, dava): renkli logo.
- Ortaklık ve birden fazla hisseli görsel: bütün logolar TEK renk, zemin TEK renk, aralarında ince çizgi; varsayılan siyah zemin + beyaz logolar (`gorsel_coklu.py`, Enes 22:28 onay). Eski 'ana şirketin marka rengi zemin' kalktı.
- Kişi haberi: yalnız Enes'in gönderdiği fotoğraf (internetten ünlü fotoğrafı alınmaz); yoksa şirket logosu.
- Teknik analiz: dikey grafik.
- Sert hareket / zirve-dip kırılımı: logo bandı + grafik (üstte renkli logo bandı, altta dikey grafik).
- Opsiyon akışı: hisse grafiği + kullanım fiyatı çizgisi.
- Bilanço öncesi: beklenti tablosu (tek izinli tablo). Bilanço rakamları: renkli logo. Bilanço analizi/tepki: logo bandı + grafik.
- Makro veri (istihdam, enflasyon, ISM, PCE): verinin kendi zaman serisi grafiği (aynı koyu tarz).
- Fed kararı/konuşması: Enes'in Fed fotoğrafı; yoksa faiz grafiği.
- Piyasa geneli/rotasyon: endeks ya da sektör ETF grafiği.
- Günaydın: GÖRSELSİZ (Enes 22:25 "logosuz olsun").
- Günün önemli olayları: SABİT ÖZEL GÖRSEL, her gün aynı tasarım, yalnız tarih değişir (`gorsel_olaylar.py`).
- Korku-Açgözlülük: yarım daire gösterge. VIX: VIX grafiği. Vadeliler, GEX: endeks grafiği + seviyeler.
- Kripto (büyük olay): BTC grafiği.
- Analist fikri, tez, uzun analiz: tek şirketse logo bandı + grafik, sektörse ETF grafiği.
4.3 Logo yoksa yazıyla logo çizilmez: logo_orj -> şirket sitesi/resmi X profil fotoğrafı -> Enes'ten iste. Beyaz kutulu logo renkli zemine konmaz.
4.4 TA grafiği kaynağın birebir kopyası olmaz (farklı zaman dilimi/yakınlık; ta_kaynak kaydı). Yükleme `GORSEL_TUR=LOGO|KISI|FIYAT|HABER|SABIT`.
