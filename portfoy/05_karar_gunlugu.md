# 05 · Karar günlüğü

Kural: Bu dosyaya **yalnızca ekleme** yapılır, eski satırlar silinmez ya da değiştirilmez. En yeni kayıt en altta. Her kayıtta tarih ve saat (İstanbul), ne değişti, neden, kim karar verdi, hangi veri.

---

## 11.12.2026

- 01:26 · Enes kendi "PORTFÖY KOMUTU: MAKRO → SEKTÖR → HİSSE → PORTFÖY" komutunu başlattı. Evren 36 hisse; HPSA (ABD listesi yok) ve DATA (eşleşme yok) çıkarıldı, kalan 34.
- 02:04 · Aşama 1 (makro) tamamlandı → `01_asama1_makro.md`. Senaryolar: baz %50 (S&P ~8.060), boğa %20 (~9.450), ayı %30 (~5.700).
- 02:24 · Enes: tema tanımı = alt sektör (öneri kabul). DATA evrenden çıkarıldı.
- 13:40 · Enes: komuttan beta ≥3 şartı kaldırıldı → `komutlar/PORTFOY_KOMUTU_betasiz.txt`.
- 13:44 · Enes: Aşama 2 tamamen Aşama 1 görüşleriyle uyumlu olacak; **yazılım ve bellek portföyde istenmiyor**.
- 13:48 · Enes: aralık yerine tek sektör ağırlığı. Karar: bağlantı %20, optik %20, elektrik %18, AI hesaplama %16 (AVGO ağırlıklı), sunucu %15, platform %11 (puan × görüş katsayısı: darboğaz ×1,25, sunucu ×0,85, AI ×1,0, platform ×0,8) → `02_asama2_sektor.md` 7B.4.
- 13:56 · Enes: hisse sıralaması kalite değil, "olacağını düşündüğümüz şeye" göre olsun → senaryo uygunluk puanı (/50) → `03_hisse_karnesi.md` A.
- 14:13 · `komutlar/PORTFOY_KURMA_KOMUTU.txt` uygulandı. Aşama A: COHR ayı 4→3, PENG ayı 3→2. Kalite <10: COHR, PENG, CBRS, FPS (kitaba uygun portföye giremez).
- 14:33 · Enes "devam" → kitaba uygun portföyde optik açığı %10 nakit, AI açığı (6 puan) diğer sektörlere dağıtıldı (öneri kabul sayıldı).
- 14:35 · 2×200.000 simülasyon. Aşırı uyum testi başarısız → nihai seçim %55 uygunluk + %45 temel; fiyat yalnız eleme kuralı (yükseliş/β ≥0,90, düşüş/β ≤0,90).
- 14:36 · Aşama C: (a) portföyden MELI ve VICR çıkarıldı (en iyi %1'de skoru düşürüyorlardı). CIEN 10.12 bilançosu: gelir 1,80 mr $ (+%33), FY27 hedefi 8,6 mr $, birikmiş sipariş 10,9 mr $, 128 mn $ stok değer düşüklüğü, hisse −%11,6.
- 14:39 · Claude önerisi (b) portföy: AVGO 16, CIEN 16, ALAB 13, VRT 12,5, DELL 10,5, CRDO 7, AMZN 6, NVT 5,5, META 5, CLS 4,5, COHR 4.
- 14:55 · Enes kendi %80'ini belirledi: AVGO 15, AMZN 15, COHR 10, VRT 10, DELL 10, RKLB 10, SITM 10. Kalan %20 için öneri: ALAB 10 + CIEN 10.
- 14:58 · Enes: CIEN 10, ALAB 5, NVT 5. Kontrol: uygunluk 33,4, beta 2,79; çelişkiler RKLB %10 ve COHR %10 (bilerek kabul).
- 15:14 · Kurum uyum kontrolü: ortak görüşlere uyuyor; endeks görüşü temkinli ama portföy iyimser (çelişki).
- 15:17 · Enes: COHR ve RKLB'ye dokunmadan betayı ve capex bağımlılığını temkinli tarafa yaklaştır; **yeni hisse eklenmez**.
- 15:23 · **Nihai portföy (Enes):** AMZN 18, AVGO 15, COHR 10, CIEN 10, VRT 10, DELL 10, RKLB 10, SITM 7, ALAB 5, NVT 5. Beta 2,72, yükseliş/β 0,96, düşüş/β 0,74, ayı −%41, %40+ düşüş olasılığı %32 → `04_portfoy_ve_tezler.md`.
- 15:30 · Enes: her şey kayıt altında olsun, farklı Claude hesaplarından erişilsin, mevcut kurallara dokunulmasın → bu `portfoy/` klasörü açıldı.
- 15:42 · Enes: klasörün şifresiz olarak herkese açık kontra-gorsel deposuna konmasını onayladı (seçenek 2). İlk kayıt gönderildi.
- 15:45 · Enes: sabit kurallar yerine veriye dayalı sürekli güncelleme. Makro, sektör ve hisse tezleri her veriyle sınanacak; destekliyorsa devam, desteklemiyorsa aksiyon değişir (olasılık, sektör ağırlığı, hisse ağırlığı, gerekirse yeni hisse/sektör). README'deki 'değişmez kurallar' → 'güncel tercihler'; 06'ya karar çerçevesi, 04'e tez durum panosu eklendi.
- 15:51 · Enes: portföy sistemi Twitter devir sistemine bağlansın, her hesap/sohbet devrinde kurulsun. 9 görev kuruldu (haftalık Cumartesi 12:47 zinciri + ÜFE 15.12, PCE 23.12, TÜFE 13.01, FOMC/META 28.01, COHR/SITM/AMZN 05.02, NVT/ALAB/VRT 11.02, DELL 26.02, CRDO/AVGO 04.03), devir.py kaydet ile kaydedildi. invest/AKTIF_HESAP.md'ye kural 203, YENI_HESAP_KURULUM.md'ye satır 10 eklendi → portfoy/gorevler.md.
- 16:09 · Enes: kontroller kurumsal raporları (makro, sektör, portföy hisseleri, rakip hisseler), aynı sektördeki diğer hisseleri ve haftada bir X taramasını (yakın ve karşıt görüşler) kapsasın; her şey yeniden değerlendirilsin → 06'ya 'Bilgi kaynakları', yeni 07_izleme_listesi.md, gorevler.md'ye haftalık kontrol listesi; haftalık görev mesajı güncellendi.
- 16:12 · Enes: 6 ek takip kuralının hepsi onaylandı (tahmin karnesi, konsensüs revizyonu, yeniden dengeleme alarmı, içeriden işlemler + 13F, değerleme bandı, aylık şeytanın avukatı) ve körü körüne inanmama / her ihtimal / doğru yerde fikir değiştirme ve sahip çıkma kuralları istendi → 08_karar_kurallari.md, 09_tahmin_karnesi.md (10 ilk tahmin), veri/revizyon.csv, 13F görevi (17.02.2027), haftalık liste güncellendi.
- 16:14 · Enes: sektörlerin iyi/kötü durumu zamanla değişir; yeri gelince fırsatı değerlendir, yeri gelince değiştir. Mevcut kurallarda yalnız genel bir cümle vardı → 08 §8 sektör rotasyonu (aylık 13 sektör taraması, çeyreklik Aşama 2 yenileme, rotasyon sinyalleri, değişim hızı), 04'e 1c sektör giriş/çıkış kriterleri (portföy dışı sektörler dahil), haftalık listeye aylık tarama eklendi.
- 16:15 · Enes: X taraması 10 günde bir, genel tarama 5 günde bir. Haftalık görev 'Portföy: genel kontrol' (5 günde bir, 12:47) olarak değişti, X taraması ayrı görev oldu ('Portföy: X taraması', 10 günde bir, 15:47; ilki 12.12). Aylık işler 'ayın ilk genel kontrolü'ne taşındı; kayıt defteri ve belgeler güncellendi.
- 16:19 · Enes: portföy görseli için attığı ekran görüntülerindeki gerçek ağırlıklar sapma kontrolünde kullanılsın → veri/gercek_agirliklar.csv, 06'ya 'Gerçek portföy ağırlıkları', 08 §7-3 ve kural 203 güncellendi.
- 16:42 · Enes: muhakeme altılısının hepsi onaylandı → kararlar/ (şablon, K-001 nihai portföy, K-002 Enes'in RKLB/COHR kararı), 10_karar_karnesi.md + veri/golge_portfoyler.json + kod/golge.py (gölge portföyler, değiştir/tut/Enes-Claude isabeti, çeyreklik eşik ayarı), 08 §9 olasılıkla güncelleme (04 panosuna olasılık sütunu), §10 hakem, §11 geriye dönük inceleme ve Enes'in kararları, 11_dersler.md, 'Portföy: çeyreklik inceleme' görevi (08.03.2027, 3 ayda bir).
- 16:44 · Enes: ajan kullanım hakkını çok yer → 08 §10 ajansız yapıldı (önceden yazılmış kriterler, kör ters analiz, dış karşıt görüşler, Enes son hakem); ajan yalnız çeyrekte en fazla 1 kez, portföyün ≥%15'ini değiştiren kararda ya da Enes 'hakem çalıştır' derse.
- 16:48 · Enes: X taraması genişletildi → makro, kurumlar, en iyi makro yazıları, sektörlerde ve hisselerde olumlu/olumsuz yazıların karşılaştırması, kendi araştırmamızla teyit, ek olarak yeni fırsatlar, erken uyarı/aşırılık, söylenti takibi, X hesap isabet karnesi (veri/x_hesap_karnesi.csv). gorevler.md X listesi ve 07 C güncellendi.
- 16:48 · Enes: bilançolarda rakiplere de bakılsın, bizim hisselere pay çıkarılsın; önemli tweet fikri görülürse tweet tarafına sunulsun → 06'ya 'Rakip bilançoları' (10 gün önceden rakip bilanço görevleri) ve 'Tweet fikri sunma' (invest/fikir_havuzu.md + mesaj sonunda en fazla 2 fikir; tweet atılmaz), gorevler.md güncellendi.
- 16:51 · Enes: bilanço sonrası görüşme dökümleri de okunsun → 06 'Rakip bilançoları' 4. madde (kaynaklar, bakılacaklar, kanıt olarak kullanım). Tweet fikirlerinde son kararı tweet tarafı verir (06 ve invest/fikir_havuzu.md notu).
- 16:52-16:53 · Enes onayladı: (1) tek sayfa DURUM.md, görevler önce onu okur; (2) genel kontrol 5 günde bir hafif, ağır işler 15 günde bir 'Portföy: derin kontrol' (ilki 14.12 13:17); (3) konsensüs revizyonları derin kontrolde, önce Unusual Whales (Alpha Vantage kotası tweet tarafıyla ortak); (4) işlem günlüğü veri/islem_gunlugu.csv. Ayrıca portföy mesajları tweet sohbetine gelmez, ayrı sohbette; devirde 'Portföy:' görevleri tweet sohbetinde send_later ile değil create_trigger ile kurulur (kural 203 güncellendi).
- 16:55 · Enes: derin kontrolün ilki de yarın (12.12 18:17). Kanıtları birbiriyle bağdaştırıp büyük resim hükmü verecek kural istendi → 08 §12 büyük resim sentezi (kanıt defteri veri/kanit_defteri.csv, çifte sayım temizliği, kanıt ağırlık sırası, tezlere göre net etki, belirleyici değişken, makro→sektör→hisse hiyerarşisi, fiyatlanmış mı, zaman ufku, çözülemeyen çatışma, 3-5 cümlelik hüküm, tutarlılık, mesaj sırası); görev listeleri ve DURUM.md güncellendi.
