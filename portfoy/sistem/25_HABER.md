# 25 · Haber ve yeni bulguları yorumlama (Enes 17.12: "makro, sektör ve yeni bulguları/haberleri yorumlamayı genişlet, kuralları arttır")

Hisse analizi yok (00 §1-4). Şirket haberleri ve bilançolar yalnız **makro ve sektör sinyali** olarak okunur. Bu dosya eski "haber ve tez sağlığı" (arşiv 40 §6) işinin yerini alır.

## 1. Kapsam ve akış
- **H1 Kapsam:** makro (Fed, veri, faiz, kredi, dolar, emtia, likidite), 13 sektör, havuz şirketleri, rakip portföylerin hisseleri (75), tedarik zinciri (müşteri, tedarikçi, rakip), düzenleme, jeopolitik.
- **H2 Pencere:** son 24 saat; pazartesi 72 saat. Sabah motoru (07:43) makro ve genel akışı, sektör hattı (15:12) o günün sektörüyle ilgili akışı tarar.
- **H3 Asgari:** günde en az 25 haber başlığı taranır, en az 8 haber kartı yazılır (§2). X'te en az 6 ayrı haber araması (Fed/veri, kredi/finansman, AI capex, enerji/güç, ihracat kontrolü/jeopolitik, karşıt görüş). Her sektör haftada en az 3 haber kartı alır; eksik kalan sektör ertesi günün kuyruğuna girer.
- **H4 Kaynak sırası:** birincil (Fed, BLS, BEA, SEC 8-K, şirket bülteni, düzenleyici kararı) > kurum notu > haber ajansı > X > forum. X'te açıkça yazılmış bir rakam tek kaynak olarak kullanılabilir ama "tek kaynak" etiketi taşır. Aynı kökten gelen haberler tek kanıttır.

## 2. Haber kartı (her önemli haber; `veri/haber_kartlari.csv`)
- **H5 Alanlar:** tarih · başlık · kaynak ve tür · ne oldu (rakamla) · kim söyledi · **sürpriz** (beklentiye göre sapma, §3) · **fiyatlanma** (§4) · etkilenen makro değişken (senaryo matrisi sütunu: SPY, yarı iletken fazlası, 10y, HY, dolar, petrol) · etkilenen sektör(ler) ve yön (+/−) · büyüklük (şirket / sektör / makro) · süre (geçici / kalıcı) · ikinci derece etkiler (§6) · en güçlü karşı görüş · sınıf (§5) · geçerlilik tarihi ve teyit edecek veri/tarih · sonuç (sonra doldurulur).
- **H6 Tek cümle hüküm:** "Bu haber <sektör/senaryo> için <iyi/kötü/nötr>, çünkü <mekanizma>." Hüküm mekanizmasız yazılmaz.

## 3. Sürpriz
- **H7** Haber yalnız beklentiden saptığı kadar bilgi taşır. Beklenti kaynağı: konsensüs, önceki rehber, vadeli fiyatlama (FedWatch, vadeli faiz), opsiyonun fiyatladığı hareket, tahmin piyasası. Beklentisi bilinmeyen haber "sürpriz bilinmiyor" diye yazılır ve en çok zayıf kanıttır.
- **H8 Olay takvimi:** bilinen olaylardan (veri, Fed, büyük bilanço, düzenleme kararı) önce **beklenti kartı** yazılır (ne bekliyoruz, piyasa ne fiyatlıyor, senaryo başına etki); sonuç gelince **sonuç kartı** (fark = sürpriz) ve karne.

## 4. Fiyatlanma testi
- **H9** Habere tepki ölçülür: ilgili sektör sepeti ve SPY'ye göre fazla getiri (1 gün, 5 gün), faiz ve HY hareketi. `kod/fiyat.py` ve `faktor.py` verisiyle.
- **H10** Yorum ile tepki çelişirse (iyi haber, düşen sektör gibi) muhakeme kartı (60): "piyasa neyi farklı görüyor?" Çelişki çözülmeden puan değişmez.
- **H11** Haber öncesinde fiyat zaten hareket ettiyse (sızıntı, beklenti) etki küçültülür.

## 5. Sınıf ve puan etkisi
- **H12 Sınıf:** gürültü (puan yok) · sinyal (sektör görüşü/uyum için kanıt; 70 §2 ölçeği) · rejim değişikliği (senaryo olasılığı ya da senaryo matrisi değişir; makro muhakeme kartı zorunlu).
- **H13 Birikim:** aynı yöndeki bağımsız zayıf sinyaller toplanır: 3 bağımsız zayıf = 1 orta. Kök kaynağı aynıysa tek sayılır.
- **H14 Etki yolu:** makro değişken değişirse `senaryo_matrisi.csv` ve `faktor.py --yaz` aynı gün; sektör görüşü değişirse sektör defteri ve `plan.json` `sektor_secimi`; ikisi de değişmezse yalnız kart.

## 6. İkinci derece etkiler
- **H15 Zincir:** her sinyal sınıfı haber için müşteri → tedarikçi → rakip → altyapı zinciri yazılır (ör. hiper ölçekli capex artışı → optik, güç, soğutma, bellek; neocloud finansman sorunu → sunucu, bağlantı, güç). Zincir haritası `veri/zincir.csv`'de tutulur, sektör oturumları genişletir.
- **H16 Rakip portföy:** haberin rakip portföyleri nasıl etkilediği tek satır (75): yarışta sırayı değiştirebilecek haber mesajın başına.

## 7. Önyargı ve dürüstlük
- **H17 Portföy savunma yanlılığı:** portföyümüzdeki sektörler için olumlu haber iki bağımsız kaynakla teyit edilir; olumsuz haber tek kaynakla bile kart açar.
- **H18 Anlatı ile veri:** manşet ile rakam ayrı yazılır; manşetin abarttığı yer belirtilir.
- **H19 Son okunan etkisi:** günün son haberi, önceki kanıtlardan ağır basmaz; karar 70 §2 ölçeğiyle.
- **H20 Yeni bulgu kontrolü:** araştırmadan çıkan "yeni" bulgu önce `kanit_defteri.csv`'de aranır; daha önce sayıldıysa tekrar puan almaz.

## 8. Karne ve mesaj
- **H21 Ömür:** her kartın geçerlilik tarihi gelince sonuç yazılır (doğru / yanlış / belirsiz); sınıf isabeti 80'de ölçülür.
- **H22 Mesaj:** "Bugünün haberleri" bölümü en çok 5 madde: tek satır + etkilenen sektör + yön + puan etkisi (varsa) + sürpriz. Gürültü yazılmaz.
