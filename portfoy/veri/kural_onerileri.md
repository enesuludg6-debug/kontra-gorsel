# Kural önerileri (12 §13) · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul') / onaylandı / reddedildi

## 12.12.2026 · ilk tur (kurulum günü, SNDK hakem testi ve kredi hesabından)

### Ö-1 · KALİTE · hisse/sektör · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: SNDK hakem testinde (12.12) üç hakem de opsiyon akışını "yeni pozisyon kanıtlandı ama yönlü/bilgili para kanıtlanmadı" diye değerlendirdi (A %33). Aynı gün bu akış tweette "yükseliş bahsi gibi duruyor" diye yazıldı; 02.12'deki benzer SNDK birikiminden sonra hisse düştü.
- Önerilen kural: opsiyon akışı (balina, OI birikimi) tez kanıtı olarak en çok "zayıf" (08 §9: ±3) sayılır. Ertesi gün OI teyidi + sonraki 10 işlem gününde fiyatın akış yönünde davranmasıyla "orta"ya çıkabilir; tek başına hiçbir zaman "güçlü" olamaz.
- Fayda: akış gürültüsüyle tez olasılığının şişmesini önler. Risk: gerçekten bilgili akışın ağırlığı geç artar.

### Ö-2 · VERİM · makro/hisse · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: tweet tarafının saatlik taraması (`invest/x_api/tarama_son.json`, `gundem.json`) zaten repoya işleniyor; aynı hesapların aynı tweetleri portföy araştırmasında yeniden çekilirse iki kez kredi ödenir (tweet başı 15 kredi, arama başı ~300).
- Önerilen kural: portföy oturumu X'te arama yapmadan önce son 24 saatlik tarama dosyalarını okur; aynı konu/hesap orada varsa yeniden çekilmez, yalnız eksik kalan açı (karşıt görüş, yanıtlar, özel hisse araması) satın alınır. Asgari X arama sayısı (12 §1-5) korunur; tekrar çekilen tweetler sayıya dahil edilmez.
- Fayda: makro bölümünde tahminen %20-30 daha az X kredisi, aynı bilgi. Risk: yok (önbellek yalnız ek, kaynak sayısı değişmez).

### Ö-3 · KALİTE · tüm katmanlar · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: 12.12 X taramasında @the_chart_life "SNDK zirveden %72 aşağıda" dedi; rakam fiyat geçmişiyle teyit edilmeden tartışmaya girdi (hakem bunu dışarıda bırakmak zorunda kaldı).
- Önerilen kural: fiyat ve yüzde iddiaları (zirveden düşüş, X ayda %Y) her zaman UW fiyat geçmişiyle kendimiz hesaplanır; hesaplanmadan kanıt defterine ve muhakeme kartına girmez.
- Fayda: ucuz (UW çağrısı, X kredisi yok), basit bir hatayı tamamen kapatır.

## 12.12.2026 · Claude kullanımı odaklı (Enes 22:39)

### Ö-4 · VERİM (Claude) · tüm katmanlar · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: her günlük oturum 01_asama1_makro.md (409 satır), 02 (307), 04 (168), 08 (121), 12 ve 13'ü baştan okuyacak şekilde kurulu; bunların çoğu her gün değişmiyor ama her gün yeniden bağlama giriyor.
- Önerilen kural: oturum kural dosyalarını (12, 13, 08) her gün tam okur (iş kuralı bunlar), ama büyük arka plan belgeleri (01, 02, 03) yalnız ilgili bölümüyle grep/satır aralığıyla okunur; DURUM.md tek sayfa özet olarak kalır.
- Fayda: oturum başına tahminen on binlerce token daha az; iş adımı değişmez.

### Ö-5 · VERİM (Claude) · tüm katmanlar · durum: ONAYLANDI 13.12 00:41 (Enes 'hepsi kabul')
- Gözlem: defterler (makro.md, sektör ve hisse defterleri) her gün büyüyecek ve her oturum "baştan sona okur" kuralıyla her gün daha pahalı hale gelecek.
- Önerilen kural: her defterin başında güncel "özet kartı" (görüş, güven, açık sorular, okunan kaynak listesi) tutulur; oturum önce özeti okur, eski girişleri yalnız gerektiğinde açar; 30 günden eski günlük girişler `arsiv/` dosyasına taşınır (silinmez).
- Fayda: kullanım zamanla artmaz, sabit kalır. "Yeni bilgi / tekrar yok" kuralı okunan kaynak listesiyle korunur.
