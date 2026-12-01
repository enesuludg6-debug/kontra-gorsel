# Akış karnesi Cumartesi 14:10 (kural 145-1, 145-14)
1. `python3 invest/akis_karne.py guncelle` sonra `rapor`.
2. En az 5 kayıt 5. gününü doldurduysa tweet (kart ZORUNLU, kart4 olcer/siralama): "Son N opsiyon akışı paylaşımımızın 5 günlük sonucu: X/N doğru yönde, ortalama yönlü hareket %Y" + en iyi 2 örnek. Tutmayan tek tek anlatılmaz ama toplam oran dürüstçe yazılır. 5'ten az ise tweet yok, yalnız Enes'e not.
3. KURAL ÖĞRENME (145-14): karnede tutan/tutmayan akışların ortak özelliklerini çıkar (sweep mi blok mu, vade, Vol/OI, OI teyidi var mı, teknik seviye uyumu). 4 hafta veri birikince enes-opsiyon-akisi yeteneğine 'tutan akış profili' satırı ekle (KURAL_DIZINI + gelistirme.py ekle + Enes'e not).
4. panel_veri.py sonrası alt_veri/panel/akis_karne.json'u panele yükle (sabah.md panel adımı gibi).

- KURAL 141-C: `python3 invest/sabah_puan.py karne` çalıştır; sonucu karne raporuna ve DURUM.md 'SABAH PUAN KARNESİ' satırına yaz.

- KURAL 148-3 BALİNA KARNESİ HERKESE AÇIK (Enes 01.12 onayı): karne artık TWEET olur. `akis_karne.py guncelle` + `rapor` -> son 4 haftada tweetlediğimiz büyük akışlardan kaçı kârda (kontrat ve hisse bazında), en iyi/en kötü örnek. Kart kart4.siralama (akış başına % değişim), başlık "Balina karnesi: N işlemin X'i kârda". Kaybedenler de gösterilir (şeffaflık; kural 23 burada geçerli değil çünkü karne kendi tahminimiz değil, başkasının akışı). Hikâye zinciri: her akışın orijinal tweetini hikaye.py ile bul, karne tweeti en güçlü akışın tweetini alıntılayabilir. Tür BALINA-KARNE.

- KURAL 159-B KARNE: alt_veri/uw_skor.json'daki 7+ gün önceki puanlar için fiyat.py ile 5 seans getirisi; 'UW>=7: n kayıt, ort %x' satırı karne tweetine/raporuna. 20 kayıt sonrası eşik önerisi Enes'e.
