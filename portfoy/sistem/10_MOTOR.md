# 10 · Motor: tek günlük görev ve olay görevleri

> UNUSUAL WHALES YOK KURALI (Enes 16.12): UW araçları yoksa/hata veriyorsa ya da invest/uw_kapali.txt 'evet' ise invest/UW_YOK.md bu dosyadaki her UW maddesinden önceliklidir; görev durmaz, UW eksik uyarısı yazılmaz.


Bütün portföy işi tek bir günlük görevle yürür: **"Portföy: motor"** (yeni oturumlu sabit görev, her gün 07:43 TSİ; Enes 15.12 kredi, eski "Portföy: günlük araştırma" zinciri kapatıldı). Eski ayrı görevler (genel kontrol 5 günde bir, X taraması 10 günde bir, derin kontrol 15 günde bir, rakip ve kendi bilanço görevleri, 13F, çeyreklik inceleme) bu motorun **modülleridir**. Takvime göre aynı oturumda çalışırlar, ayrı görev olarak kurulmazlar.

Tek istisna aynı gün tepki gereken olaylardır (§6 olay görevi).


## 0. Günlük üç adım (Enes 17.12 00:32: "önce makroyu çok iyi okuyacağız; sonra bu makro ortamda ve genel gelişmelerde hangi sektörlerin en iyi performansı vereceğini anlayacağız; sonra havuzdan her gün hangi hissenin sektör ve makro harmanına uyduğunu söyleyeceksin")
Her gün, bu sırayla. Bir adım bitmeden sonrakinin puanı yayımlanmaz (P1).

**Adım 1 · Makroyu oku** (20; sabah motoru): tahvil panosu, olaylar ve haber kartları (25), makro görüş cümlesi, senaryolar, senaryo matrisi, tetikleyici panosu (20 M3), piyasa ile görüş farkı (M10). Çıktı: "senaryolar değişti mi, neden" + matris.

**Adım 2 · Sektör performansı** (30; `faktor.py`):
- **P2 Sektör performans puanı (0-10)** = 0,40 makro uyumu (U9) + 0,30 sektör görüşü (kalite /30) + 0,15 haber akışı (son 14 gün haber kartları; sinyal ±1, rejim ±2) + 0,15 göreceli güç (sepetin 13 haftalık getirisi − SPY). Güven ayarlı (U22). Ağırlıklar yalnız Enes onayıyla değişir.
- **P4 Göreceli güç fiyatın doğrulamasıdır:** makro ve görüşe ters güçlü bir eğilim varsa (ör. görüşümüz zayıf ama sektör SPY'yi 13 haftada %10'dan fazla geçiyor) muhakeme kartı: "piyasa neyi biliyor?" Kart çözülmeden görüş puanı değişmez.
- Her sektör için tek satır neden: puanı en çok hangi bileşen taşıyor.

**Adım 3 · Günün hisse listesi** (`faktor.py`):
- **P3 Hisse puanı** = 0,5 × hissenin makro uyumu + 0,5 × sektörünün performans puanı; güven ayarlı (U21). Yalnız önerilebilir havuz hisseleri sıralanır (U13); havuz dışı ve ABD dışı ayrı satırda.
- **P5 Değişim:** `veri/uyum_gecmis.csv` her gün yazılır. Sırası ≥3 basamak ya da puanı ≥0,5 değişen hisse ve sektör nedeniyle yazılır.
- **P6 İstikrar:** sıra yalnız kanıtla değişir. Nedeni bulunmayan büyük değişim veri hatası sayılır ve kontrol edilir (fiyat, XBRL, eksik hafta).
- **P7 Ufuk:** puanlar 12 aylık makro ve sektör görüşüdür. Gün içi fiyat hareketi tek başına sırayı değiştirmez; göreceli güç haftalık veriyle girer.
- **P9 Yarış:** listenin ilk 10'u ve portföyün sırası yan yana; ağırlık önerisi gerekiyorsa `yaris.py --aday` (75).

**P8 Karne (aylık, 80):** günlük listenin ilk 10'u ile son 10'unun sonraki 1 ve 3 aylık getiri farkı; sektör sırasının isabeti. İsabet zayıfsa formül için Enes'e kural önerisi.

**P10 Mesaj biçimi** (§7'nin yerine geçer; en çok 50 satır):
1. **Yarış:** sıra ve ilk-2 olasılığı (75).
2. **Makro:** görüş cümlesi (en çok 3 satır), senaryo olasılıkları, değiştiyse neden.
3. **Bugünün haberleri:** en çok 5 madde (25 H22).
4. **Sektörler:** performans puanına göre ilk 5 ve son 3, değişenler ve tek satır neden.
5. **Günün hisseleri:** ilk 10 (puan, güven), portföy hisselerinin sırası, listeye girenler/çıkanlar ve en zayıf 5. Her biri tek satır "çünkü".
5-b. **Derinlik kontrolleri** (65): mesajdan önce D-Ç9 önyargı taraması; kırılgan/sağlam etiketleri, aşırı uzama ve çelişki matrisi (D-P1) sonuçları merdiven açıklamalarına yansır; puanı bir günde 0,5'ten fazla oynayan hissenin nedeni yazılır (D-P4).
6. **Beta merdiveni** (70 §12 K10, §18 B23): 1,5 / 2 / 2,5 / 3 / 3,5 betalı en iyi portföyler. Her basamakta önce özet satırı (hisseler ve ağırlıklar, uyum, ayı kaybı, DÖRT OKUMALI ilk-2 olasılığı `kod/merdiven.py`, 70 §19; sağlam seçim ve hangi yöne bahis olduğu), sonra HER hisse için rolü, avantajları (+) ve dezavantajları (−) (`kurgu.py --cok` çıktısı, veri/kurgu_gunluk_detay.json). Merdiven bölümü satır sınırına sayılmaz.
6-a. **Kurum gerekçesi her mesajda** (Enes 18.12 09:12: "gerekçe kısmını da hep ver böyle"): merdivenin ardından, en az beta 1,5 ve sağlam seçim basamağı için her ana hissenin kurum gerekçesi düz cümleyle: hangi sektörde (kurum net oyu), kaç kurumun favori listesinde, uzlaşı çekirdeğinde mi, son 90 gün kurum not/hedef hareketi (kaçı olumlu), varsa kaçınan kurum ve uyumsuz parantez; kurumların doğrudan yazmadığı (yalnız sektörden puan alan) hisseler ayrıca işaretlenir. Kaynak `veri/kurgu_gunluk_detay.json` (70 §20 K1).
6-b. **Kurumlar** (27): bugün değişen kurum görüşleri (yalnız değişen), tutarsızlık bulunan kurum, ayrışan hisse hareketleri, kurum uyumu ilk 5 ve dört grup (KR16), en temkinli ve en iyimser kurumun gerekçesi yan yana (KR25). En çok 8 satır.
7. **Fikrimi ne değiştirir:** en yakın tetikleyici ve tarihi.
8. Sonu: "Bu bir analiz, yatırım tavsiyesi değildir."

**P11 Zamanlama:** sabah motoru adım 1 + `faktor.py --yaz`; sektör hattı (15:12) 1 sektör oturumu + adım 2-3 yeniden + günün listesi mesajı. Rejim değişikliği sınıfında bir haber gelirse (25 H12) üç adım gün içinde yeniden çalışır.

**P12 Dürüstlük:** liste "makro ve sektör harmanına uyum" sırasıdır, getiri tahmini değildir. Her satırda güven etiketi; düşük güvenli hisse ilk 10'a girerse uyarı.

## 1. Adım 0: hazırlık (her gün)
1. **Zamanlama (Enes 15.12 kredi):** motor her gün 07:43'te YENİ OTURUMLU sabit görevle ("Portföy: motor") çalışır; `send_later` zinciri KURULMAZ (uzun oturum her gün bütün geçmişi yeniden öder). Başta `python3 portfoy/kod/motor_kilit.py al` → 'DUR' derse hiçbir şey yapma (aynı gün ikinci çalışma). X anahtarı görev mesajından stdin ile `invest/v4/anahtar.py`'ye verilir.
2. **Kilit:** `invest/AKTIF_HESAP.md` AKTIF satırı mesajdaki HESAP etiketiyle aynı değilse hiçbir şey yapılmaz. Kural 146 oturum kilidi portföyde uygulanmaz.
3. `git pull --rebase`.
4. **Kurulum kontrolü:** `python3 portfoy/kod/kurulum_kontrol.py` çalıştırılır. Ayrıca ToolSearch ile Alpha Vantage ve Apify (Unusual Whales EKSİK SAYILMAZ, UW_YOK.md), list_triggers ile görevler kontrol edilir. Fiyat için her gün önce `python3 portfoy/kod/fiyat.py`; portföyün ayrıntılı veri sırası 90 §3-b. Eksik varsa mesajın en başına "Kurulum eksik:" satırı yazılır (ne eksik, nasıl eklenir, bugün ne yapılamadı). Eksik giderilene kadar her gün bir kez tekrarlanır; giderildiği gün "Kurulum tamam" yazılır.
5. **İç bağlam ve pano:** önce `python3 portfoy/kod/pano.py` çalıştırılır (`PANO.md` ve DURUM'un rakam bölümleri üretilir), sonra `python3 portfoy/kod/ic_baglam.py`, en son `python3 portfoy/kod/gunun_isi.py` (bugünün modülleri ve bilginin değerine göre iş sırası).
6. **Tweet tarafından gelenler (Enes 15.12):** `python3 invest/portfoye_ilet.py oku` -> tweet tarafının X taramasında ve tweet araştırmasında bulduğu, portföy ve ilgili hisselerle (veri/ilgili_tickerlar.json) ilgili HAM bilgiler. Tweet tarafı yorum yapmaz; değerlendirme tamamen burada yapılır (doğrula, kanıt defteri, tez etkisi, gerekirse karar kartı). İletide "ARAŞTIRILACAK SORU/KUŞKU" satırı varsa (Enes 15.12, genel kural) o soru bugünün iş listesine P2 soru odaklı iş olarak girer (`arastirma/plan.json`): kuşku iki tarafıyla araştırılır (lehte ve aleyhte kanıt, ölçülebilir işaret, eşik), hüküm muhakeme kartına ve mesajın 'Bugün öğrenilenler' bölümüne yazılır. Önemsiz olanlar sessizce geçilir. Olay görevleri (§6) ve rakip bilanço görevleri de başta okur.
6. **Okuma:**
   - Her gün: anayasa (00) ve bu dosya (10).
   - Bugün çalışılacak modüllerin rehberleri (20-90).
   - Çalışılacak defterlerin yalnız ÖZET KARTI ve "açık sorular → yarın" bölümü.
   - Büyük arka plan belgeleri (01-03) yalnız gereken bölümüyle okunur.

## 2. Bugünün modülleri (`gunun_isi.py` takvimden seçer)
| Modül | Ne zaman | Rehber |
|---|---|---|
| **Makro** | Her gün, sıkı (Enes 14.12) | 20 |
| **Araştırma işleri** (Enes 16.12 22:28) | Her gün: sabah 1 sektör oturumu; sektör hattında (15:12, §9) 1 sektör oturumu + makro uyum (`faktor.py`). Hisse oturumu YOK | 30 |
| **Kurum takibi** (Enes 17.12 10:47) | Her gün: `kurum.py --sira` 5 kurum + ara hedef/not değişikliği taraması + havuz ve rakip hisselerindeki kurum hareketleri (KR10); ayın ilk iş günü belge güncellemesi | 27 |
| **Haber ve yeni bulgular** (Enes 17.12) | Her gün: makro, 13 sektör, havuz ve rakip şirketleri (yalnız sektör sinyali) | 25 |
| **Bilanço hazırlığı** | Havuz bilançosundan 10 iş günü önce, 2 iş günü öncesine kadar | 50 §1 |
| **Bilanço günü / sonrası** | Havuz hissesinin açıklamasından sonraki ilk iki oturum | 50 §3 |
| **Rakip bilançosu** | Rakip, müşteri ya da tedarikçi açıklamasından sonraki ilk oturum | 50 §4 |
| **Veri günü** | Önemli makro verinin ertesi sabahı; aynı gün olay görevi varsa o yapar | 20 §5 |
| **Haftalık** | Her pazartesi | 80 §2 |
| **Derin** | Son derinden 14 gün geçtiyse | 80 §3 |
| **Çeyreklik** | Bilanço sezonu bitince | 80 §4 |
| **Paylaşım** | Enes'in işlenmemiş paylaşımı varsa | 60 §7 |

Takvim: `veri/takvim.csv` (makro olaylar ve dönemsel modüller) ve `veri/bilanco_takvimi.csv` (havuz ve rakipler). Yeni olay öğrenilince aynı gün takvime eklenir.

## 3. Bilginin değeri: hangi işi bugün yapalım?
Günlük kapasite (Enes 16.12 22:28): makro (sıkı) + 2 sektör oturumu (sabah 1, sektör hattı 1) + makro uyum tablosu. Hisse oturumu yok; aşağıdaki HİSSE SEÇİMİ kuralı askıda. Hisseyi `gunun_isi.py` "HİSSE SEÇİMİ" bölümü seçer: zorunlu (sarsıldı/bozuldu, bilanço hazırlığı) → portföy → yarım kalan → puan; aynı hisse aynı gün iki kez çalışılmaz (`durum.<T>.oturum_tarih` her oturumda yazılır). Bu kapasitenin neye harcanacağını `gunun_isi.py` puanla sıralar.
1. **Puan:** her aday iş (yarım sektör oturumu, açık P1/P2 soru, bekleyen karar, eksik sektör haber kapsamı) için:
   - **Önem:** P1 = 3, P2 = 2, P3 = 1.
   - **Yakınlık:** bağlı karar ya da bilanço tarihi ne kadar yakın: 14 / (14 + gün).
   - **Eşik yakınlığı:** bağlı tez olasılığı 30, 50 ya da 80 eşiğine 10 puandan yakınsa ×1,5.
   - **Ağırlık:** portföydeki ağırlık; aday hissede 5 kabul edilir.
   - **Süreklilik:** yarım kalan oturum ×1,3. Bir konu yarım kalınca ertesi gün sürer, keyfi atlama yok.
2. **Zorunlu öncelikler** (puandan önce):
   - bilanço hazırlık penceresindeki havuz hissesi;
   - rejim değişikliği sınıfında haber kartı olan sektör (25 §5);
   - Enes'in istediği konu.
3. **Sonuç:** ilk 3 iş seçilir: en çok 1 sektör, en çok 2 hisse ya da hisse yerine soru odaklı kısa iş. Seçim gerekçesiyle `arastirma/plan.json`'a yazılır.
4. Olgunlaşmış konu yeniden ancak tetikleyiciyle ya da bakım döngüsüyle açılır (30 §5, 25 §5).

## 4. Günlük akış (sırayla)
1. Adım 0 (§1).
2. Makro modülü (20). Her gün en az 1 makro muhakeme kartı.
3. Haber ve yeni bulgular (25): en az 8 haber kartı; rejim değişikliği sınıfı mesajın başına.
3-b. Kurum takibi (27): makro ajanına `kurum.py --sira` çıktısındaki 5 kurum ve ara değişiklik taraması verilir (KR4-KR5); ajan `veri/kurum_gorus.csv`, `kurum_hisse.csv`, `kurum_degisim.csv`'yi günceller. Ana oturum her kontrol edilen kurum için makro↔sektör tutarlılığını (KR8) ve her kurum hisse hareketinin kurumun görüşüne uyup uymadığını (KR10) yazar, sonra `python3 portfoy/kod/kurum.py`.
4. Takvim modülleri: bilanço, rakip, veri, haftalık, derin, çeyreklik (50, 80).
5. Araştırma işleri (§3; 30, 40). Her çalışılan konu için en önemli 1-3 çelişki muhakeme kartından geçer (60).
6. Sentez (60 §5): kanıt defteri, çifte sayım, belirleyici değişken, tez olasılıkları (`veri/tezler.csv`).
7. Karar kontrolü (70): eşik aşımı var mı, bekleyen kararların tarihi geldi mi, öneri gerekiyor mu (karar kartıyla).
8. Kayıt:
   - defterler, kartlar, CSV'ler, `plan.json`, `05` günlük;
   - `pano.py` yeniden çalıştırılır;
   - `git pull --rebase` → commit → push (yalnız `portfoy/` ve `invest/alt_veri/zamanli_isler.json` + x_api kredi kayıtları).
9. Öğrenme (80 §5): kalite ve verim için en çok 2 kural önerisi; öğrenme yoksa "yok".
10. Mesaj (§7).

## 5. Ajanlar ve kullanım bütçesi
- Paralel ajan kullanılabilir. Tipik bölüşüm: makro, sektör ve her hisse için birer ajan; en çok 4 ajan.
- **Kredi verimi (Enes 15.12: aynı iş, aynı kalite, daha az kredi):**
  - Kaynak okuyup defter yazan ajanlar `model: sonnet` ile çağrılır; muhakeme kartı, sentez, tez olasılığı ve karar ana oturumda (Opus) kalır. Asgari kaynak, X arama ve oturum sayıları DEĞİŞMEZ.
  - Rehberler (20-90) bütün olarak değil, bugünkü modülün bölümüyle okunur (`grep -n "^## "` ile bölüm bulunur, yalnız o aralık açılır). Anayasa (00) ve bu dosya her gün tam okunur.
  - Uzun komut çıktıları dosyaya yazılır, ekrana yalnız özet (`| tail`/`| head`). `list_triggers` yalnız telafi gerektiğinde ve `limit` küçük tutularak çağrılır.
  - Aynı kaynak gün içinde iki kez okunmaz: ajan "okunan kaynaklar" listesine bakar; ortak olay notu (Ö-31) tek kez yazılır.
  - Enes'e günlük mesaj §7 biçiminde ve kısa; ayrıca ara mesaj yok.
- **Hisse ajanının talimatı (Enes 16.12 kredi, 'metrikler asla etkilenmesin'):** `python3 portfoy/kod/ajan_istem.py <T> <oturum> "<ek odak>" > /home/claude/scratch/istem_<T>.txt` ile üretilir ve ajana dosya yolu verilir ("dosyayı oku, talimatı uygula"). İçinde AJAN_ORTAK, 00 §3 özeti, 40'ın o oturuma gereken bölümleri, defterin ÖZET KARTI + açık sorular, tez satırı ve plan.json 'sonraki' bulunur; ajan bu dosyaları yeniden açmaz. Asgariler (20 kaynak, 8 X araması, kart taslağı), model (sonnet), oturum sayısı ve denetim aynıdır. Ölçü: ajan başına token (taban 16.12: DELL 314 bin, VRT 325 bin) her hisse mesajının kayıtlarında `05`'e tek satır yazılır; derinlik sayıları düşerse değişiklik geri alınır.
- **Ana oturum (aynı tarih):** uzun liste/arama çıktıları (`list_triggers` dahil) küçük `limit` ve `| head` ile; kullanılmayacak dosya (DURUM tamamı vb.) okunmaz, gereken satır `grep` ile alınır. `xara.py` boş ya da `--help` sorguda kredi harcamadan durur.
- Her ajana ortak kural özeti (`sistem/AJAN_ORTAK.md`), konunun defteri ve rehber bölümü verilir. Ajan defteri kendisi yazar, en çok 600 kelimelik özet döner. Sayıyı kodla hesaplar.
- **Ortak olay notu (Ö-31, Enes 15.12):** günün ortak olayını (büyük bilanço, veri) ajanlar başlamadan ana oturum birincil belgeden tek sayfa nota döker; ajanlar olayı yeniden okumaz, yalnız kendi konusuna etkisini yazar. Asgari kaynak ve arama sayıları değişmez.
- Muhakeme kartı, sentez ve karar ana oturumdadır.
- **Bütçe (Claude kullanımı önceliklidir):**
  - Sıradan gün en çok ~700 bin token.
  - Bilanço, veri ve derin modül günleri en çok ~1,1 milyon token.
  - Hisse hattı ayrı bütçedir: ~750 bin token, X en çok ~7.000 kredi (Enes 16.12).
  - X kredisi sabah motorunda en çok ~12.000.
  - Bütçe aşılacaksa asgariler korunur; düşük puanlı iş ertesi güne kalır. Bu durum mesajda tek satırla yazılır.
- Kaynak kuralları: 90 §3 (FRED/Hazine önce, sec.gov ilk denemede açılmazsa tekrar yok, UW yok sayılır, veri 90 §3-b; AV portföyde en çok 10/gün, Apify yalnız yedek).

## 6. Olay görevi (aynı gün tepki gereken olaylar)
- **Kapsam:** ABD makro verileri (TÜFE, ÜFE, PCE, istihdam) ve gerekirse büyük bir gün içi olay.
- **Zamanlama:** veriden ~45 dakika sonra tek seferlik görev çalışır: "Portföy: olay <ad>".
- **Kurulum:** motor, takvimdeki bir sonraki veri günü için görevi en geç 3 gün önce kurar ve `devir.py kaydet` ile kaydeder (aynı adlı varsa kurmaz).
- **Mesaj şablonu:** `HESAP=<etiket>. PORTFÖY: OLAY <ad> (v2). Kilit: invest/AKTIF_HESAP.md AKTIF satırı HESAP etiketiyle aynı değilse hiçbir şey yapma (kural 146 uygulanmaz). git -C /home/claude/kontra-gorsel pull (depo yoksa add_repo enesuludg6-debug/kontra-gorsel ve klon). printf %s '<motorun kendi görev mesajındaki X anahtarı>' | python3 invest/v4/anahtar.py. portfoy/sistem/10_MOTOR.md §6 ve 20 §5'i bu olay için uygula. Tweet atma, Buffer'a dokunma. Commit + push. Enes'e tek kısa mesaj (SendUserMessage). Sonu: "Bu bir analiz, yatırım tavsiyesi değildir."`
- **X taraması (Enes 15.12 kredi):** olay görevi yeni oturumda çalışır ve X anahtarını kendi mesajından stdin ile alır (`invest/v4/anahtar.py`); X aramasını (6 arama + 3 tam metin) kendisi yapar. Ayrı "X ön taraması" görevi artık kurulmaz (eski kurulanlar çalışmaya devam eder).
- **Olay görevinin işi:**
  - Veriyi birincil kaynaktan okumak; beklentiyle kıyaslamak.
  - Makro muhakeme kartlarını ve bağlı tahminleri işlemek.
  - Tez olasılıklarını güncellemek.
  - Kısa mesaj göndermek: ne geldi, ne değişti, öneri var mı.
- Şirket bilançoları için ayrı görev kurulmaz: ABD kapanış sonrası açıklamalar ertesi sabah motorda işlenir.

## 7. Oturum sonu özeti (Enes 16.12: "kısa basit özetler; neden neden neden"; sabah motoru VE hisse hattı aynı biçim)
Sade Türkçe, kısa cümle, terim yok ya da açıklamalı. Hedef 40-50 satır. Her hüküm "çünkü" ile gerekçelenir. Değişmeyen gerekçe bir cümleye iner; bugün değişen kalın yazılır. Sıralama `python3 portfoy/kod/begeni.py` çıktısından gelir, elle değiştirilmez; katılmıyorsan nedenini yaz.
00. **Yarış** (her mesajda, Enes 16.12; 75 §4): `yaris.py durum` sırası ve `olasilik --beklenti` ilk-2 olasılığı, değiştiyse neden. Nakit payının etkisi tek satır.
0. **Uyarı** (yalnız varsa): kurulum eksiği, sarsılan/bozulan tez, öneri, eşik aşımı.
1. **Bugün ne değişti?** Çalışılan sektörler (n/5) ve makro, öğrenilen en önemli 1-2 şey, olasılık/uyum puanı önce → sonra ve nedeni.
2. **Makro görüşüm:** 2-3 cümle + neden + neyle değişir.
3. **Sektör görüşüm:** sektörler beğeni sırasıyla, her biri tek satır: neden beğeniyorum / neden temkinliyim.
4. **Makro görüşüme en çok uyanlar** (Enes 16.12 22:28): `faktor.py` çıktısından sektörler (ilk 5 ve son 3, U9) ve hisseler (portföy hisseleri + havuzun ilk 5'i, U10 bileşik uyum), güven etiketi ve tek satır "çünkü" (hangi senaryo değişkeni ya da kısıt; 30 §6-c U20).
5. **Neden bunları seçtim?** Üç soru: makroda neye göre · sektörde neye göre · sektörün içinde neden o hisse (yanında elenen rakip). Seçim aynıysa her sektör tek satır.
6. **Portföydeki görevi:** her hissenin rolü ve neden (koruma, çekirdek, hızlandırıcı, dengeleyici, bilinçli risk).
7. **En büyük risk** ve **fikrimi ne değiştirir** (tarih ve sayıyla).
8. **Fiyat açısından şimdi:** pahalı / makul / ucuza yakın olanlar. "Al" denmez; alım önerisi yalnız 70 §4 karar kartıyla.
9. **Sıradaki:** sonraki oturumun sektörleri, kalan oturum, yaklaşan tarih. Varsa en çok 1 tweet fikri ve 1 kural önerisi, tek satır.
10. Sonu: "Bu bir analiz, yatırım tavsiyesi değildir."

Ayrıntı (kanıt, çelişki kartı, tahmin) mesajda değil dosyadadır. Gönderimden önce 00 §3-6 denetimi. PushNotification yalnız eşik aşımı, bozulan tez, öneri ya da kurulum eksiğinde.

## 8. Kesinti ve telafi (Enes 15.12: "kredi bittiği için durursan kredi geri gelince otomatik olarak yaparsın")
Kullanım sınırı ya da hata yüzünden yarım kalan iş, Enes bir şey yazmadan tamamlanır.
1. **Yarım iş kaydı:** sohbette ya da görevde birden çok adımlı bir işe başlanırken önce `python3 kod/telafi.py ac "<işin tam tarifi>" <kaynak>` ile `veri/yarim_isler.csv`'ye yazılır; iş bitince `kapat <no>`. Tarif, başka bir oturumun işi sıfırdan bitirebileceği kadar açık olur.
2. **Telafi kontrolü (ucuz yol, Enes 15.12 kredi):** önce yalnız betikler: `python3 kod/telafi.py` ve `python3 kod/motor_kilit.py durum`. İkisi de sorun göstermiyorsa (TAMAM + CALISTI ya da saat 11:00'den önce) hiçbir şey yapılmaz, `list_triggers` ÇAĞRILMAZ.
   a) "MOTOR EKSİK" / CALISMADI (11:00 sonrası): `list_triggers` (enabled true, limit 20) ile "Portföy: motor" görevini bul, `fire_trigger`. Görev yoksa Enes'e PushNotification.
   a2) "HİSSE HATTI EKSİK" (18:00 sonrası; görevin adı 16.12'den beri "Portföy: sektör hattı"): bekleyen "Portföy: sektör hattı" yoksa aynı metinle send_later kur.
   b) "YARIM <no>": işi bu oturumda tamamla ya da tek seferlik görev ("Portföy: telafi <no>") kur; en çok 3 deneme.
   c) Olay görevinin (TÜFE, ÜFE, PCE, istihdam) bugün çalışıp çalışmadığına yalnız olay günü ve olay saatinden sonra bakılır (`list_triggers` include_completed, limit 20); FAILED ise aynı ad ve prompt ile şimdi + 3 dk.
3. **Telafi nöbetçisi:** günde 3 kez (09:19, 13:19, 19:19 TSİ). Yalnız 2. maddeyi yapar.
4. Telafi işi yeni analiz üretmez; yalnız yarım kalanı bitirir. Aynı iş iki kez yapılmışsa (görev + telafi) ikinci sonuç yalnız farkı yazar.

## 9. Sektör hattı (Enes 16.12 22:28)
- **Görev:** "Portföy: sektör hattı", her gün 15:12 TSİ (eski hisse hattı görevi). `motor_kilit.py al hisse` kilidi aynen kullanılır (ikinci günlük oturum kilidi).
- **İş:** (1) `gunun_isi.py` "SEKTÖR" satırındaki sıradan, sabah motorunun çalıştığından FARKLI bir sektörde 1 oturum (30 §2, asgari 15 kaynak, 6 X araması, en az 1 başka sektörle kıyas, 1 muhakeme kartı); (2) `faktor.py --yaz`; (3) `yaris.py durum` ve `olasilik --beklenti`.
- Ajan kullanımı: kaynak okuma sonnet ajanı (AJAN_ORTAK + 30 ilgili oturum bölümü + sektör defterinin ÖZET KARTI); muhakeme kartı, sektör hükmü ve uyum yorumu ana oturumda.
- **Kayıt:** sektör defteri, kart, kanıt, `plan.json` (`durum.<sektör>.oturum`, `oturum_tarih`, `sonraki`), `05`, `pano.py`, commit + push. Makro defterine sabah motoru yazar.
- **Mesaj:** §7, aynı biçim. Bitiş yok: bütün sektörler olgunlaşınca §11 derinleşme.

## 10. Enes'in komutları (Enes 16.12 22:28)
- **"sektör oturumu yap"** (sayı ya da sektör adı verebilir; yoksa 1): §9'daki gibi bir sektör oturumu, günlük oturumların ÜSTÜNE. Başta `telafi.py ac "SEKTÖR OTURUMU: <sektör> (Enes komutu)" enes` + commit + push; her sektör bitince commit + push; sonda `kapat`.
- **"makro oturumu yap":** 20'nin tam günlük akışı (tahvil panosu, olaylar, fikirler, senaryo önerisi, senaryo matrisi) + `faktor.py --yaz`.
- **"hisse oturumu yap" yazarsa:** hisse analizi kaldırıldı; tek satırla söylenir ve onun yerine sektör oturumu yapılır (Enes aksini söylemedikçe).
- Asgariler hız için düşürülmez; ajanın SAYIM satırı tutmazsa geri gönderilir (sektör: 15 kaynak / 6 X araması / 1 kart).

## 11. Derinleşme modu: bütün sektörler olgunlaşınca (Enes 16.12 22:28)
Sektör hattı ve sabah sektör oturumu boş geçmez; 30 §5 bakımına ek olarak sırayla şu işler (asgariler aynı; puan = yarış etkisi × önem × yakınlık; aynı sektör 7 gün içinde aynı iş türüyle tekrar açılmaz):
1. **Sektörler kafa kafaya:** iki sektörün makro uyumu, kalite puanı ve senaryo davranışı yan yana; ağırlık önerisi gerekiyorsa `yaris.py --aday`.
2. **Rakip portföy farkı:** rakiplerin ağır olduğu sektörler (16.12: bellek, enerji/BE, yazılım/siber, savunma) ile bizimkiler: hangi makro varsayım onları haklı çıkarır, olasılığı ne (75 §2).
3. **Kırmızı takım (sektör):** en yüksek ağırlıklı sektörün tezine karşı yalnız ayı kanıtı.
4. **Senaryo matrisi kalibrasyonu:** her senaryonun değişken varsayımları kurum tahminleri ve piyasa fiyatlamasıyla (vadeli faiz, HY, petrol vadelisi) karşılaştırılır.
5. **Faktör modeli sınaması:** `faktor.py` duyarlılıklarının dönem içi istikrarı (ilk yıl / ikinci yıl), R² ve tahmin hatası; zayıf sektörde mekanizma ağırlığı artırılır.
6. **Öncü göstergeler:** sektörün öncü sepetinin (90 §4) son çeyrek verisi.
7. **Şok testi:** AI capex −%20, faiz +100 bp, HY +200 bp, petrol +%50, ihracat kısıtı; hangi sektör ve hisse ilk-2'yi en çok düşürür.
8. **Tarihsel analog:** bugünkü rejime benzeyen dönemlerde (ESLEME) sektörlerin davranışı.
9. **Karne:** makro tahminleri (09) ve senaryo isabeti; tekrar eden hata için kural önerisi.
10. **Yeni sektör:** havuza yeni hisse/sektör gelirse kuyruğun başı.
