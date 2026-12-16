# 10 · Motor: tek günlük görev ve olay görevleri

> UNUSUAL WHALES YOK KURALI (Enes 16.12): UW araçları yoksa/hata veriyorsa ya da invest/uw_kapali.txt 'evet' ise invest/UW_YOK.md bu dosyadaki her UW maddesinden önceliklidir; görev durmaz, UW eksik uyarısı yazılmaz.


Bütün portföy işi tek bir günlük görevle yürür: **"Portföy: motor"** (yeni oturumlu sabit görev, her gün 07:43 TSİ; Enes 15.12 kredi, eski "Portföy: günlük araştırma" zinciri kapatıldı). Eski ayrı görevler (genel kontrol 5 günde bir, X taraması 10 günde bir, derin kontrol 15 günde bir, rakip ve kendi bilanço görevleri, 13F, çeyreklik inceleme) bu motorun **modülleridir**. Takvime göre aynı oturumda çalışırlar, ayrı görev olarak kurulmazlar.

Tek istisna aynı gün tepki gereken olaylardır (§6 olay görevi).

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
| **Araştırma işleri** | Her gün: sabah 1 sektör + 2 hisse oturumu; hisse hattında (15:12, §9) 2 hisse oturumu daha; §3'e göre seçilir | 30, 40 |
| **Haber ve tez sağlığı** | Her gün: havuz ve portföy hisseleri | 40 §6 |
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
Günlük kapasite: 1 sektör oturumu + 4 hisse oturumu (Enes 16.12: sabah motorunda 2, hisse hattında 2; derinlik ve asgariler aynı, havuzdaki 34 hissenin hepsi 3 oturum). Hisseyi `gunun_isi.py` "HİSSE SEÇİMİ" bölümü seçer: zorunlu (sarsıldı/bozuldu, bilanço hazırlığı) → portföy → yarım kalan → puan; aynı hisse aynı gün iki kez çalışılmaz (`durum.<T>.oturum_tarih` her oturumda yazılır). Bu kapasitenin neye harcanacağını `gunun_isi.py` puanla sıralar.
1. **Puan:** her aday iş (yarım sektör/hisse oturumu, açık P1/P2 soru, bekleyen karar) için:
   - **Önem:** P1 = 3, P2 = 2, P3 = 1.
   - **Yakınlık:** bağlı karar ya da bilanço tarihi ne kadar yakın: 14 / (14 + gün).
   - **Eşik yakınlığı:** bağlı tez olasılığı 30, 50 ya da 80 eşiğine 10 puandan yakınsa ×1,5.
   - **Ağırlık:** portföydeki ağırlık; aday hissede 5 kabul edilir.
   - **Süreklilik:** yarım kalan oturum ×1,3. Bir konu yarım kalınca ertesi gün sürer, keyfi atlama yok.
2. **Zorunlu öncelikler** (puandan önce):
   - bilanço hazırlık penceresindeki havuz hissesi;
   - tez sağlığı "sarsıldı/bozuldu" olan hisse (40 §6);
   - Enes'in istediği konu.
3. **Sonuç:** ilk 3 iş seçilir: en çok 1 sektör, en çok 2 hisse ya da hisse yerine soru odaklı kısa iş. Seçim gerekçesiyle `arastirma/plan.json`'a yazılır.
4. Olgunlaşmış konu yeniden ancak tetikleyiciyle ya da bakım döngüsüyle açılır (30 §5, 40 §6).

## 4. Günlük akış (sırayla)
1. Adım 0 (§1).
2. Makro modülü (20). Her gün en az 1 makro muhakeme kartı.
3. Haber ve tez sağlığı (40 §6). "Sarsıldı" ve "bozuldu" mesajın başına yazılır.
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
1. **Bugün ne değişti?** Çalışılan hisseler (n/3), öğrenilen en önemli 1-2 şey, olasılık önce → sonra ve nedeni.
2. **Makro görüşüm:** 2-3 cümle + neden + neyle değişir.
3. **Sektör görüşüm:** sektörler beğeni sırasıyla, her biri tek satır: neden beğeniyorum / neden temkinliyim.
4. **En çok beğendiğim hisseler:** 10 portföy hissesi sıralı; güçlü / orta / zayıf; her biri tek satır "çünkü". İnceleme sayısı (n/3) yazılır; 3/3 olmayan "ön görüş"tür. 3/3 olan adaylar listeye girer.
5. **Neden bunları seçtim?** Üç soru: makroda neye göre · sektörde neye göre · sektörün içinde neden o hisse (yanında elenen rakip). Seçim aynıysa her sektör tek satır.
6. **Portföydeki görevi:** her hissenin rolü ve neden (koruma, çekirdek, hızlandırıcı, dengeleyici, bilinçli risk).
7. **En büyük risk** ve **fikrimi ne değiştirir** (tarih ve sayıyla).
8. **Fiyat açısından şimdi:** pahalı / makul / ucuza yakın olanlar. "Al" denmez; alım önerisi yalnız 70 §4 karar kartıyla.
9. **Sıradaki:** sonraki oturumun hisseleri, kalan oturum, yaklaşan tarih. Varsa en çok 1 tweet fikri ve 1 kural önerisi, tek satır.
10. Sonu: "Bu bir analiz, yatırım tavsiyesi değildir."

Ayrıntı (kanıt, çelişki kartı, tahmin) mesajda değil dosyadadır. Gönderimden önce 00 §3-6 denetimi. PushNotification yalnız eşik aşımı, bozulan tez, öneri ya da kurulum eksiğinde.

## 8. Kesinti ve telafi (Enes 15.12: "kredi bittiği için durursan kredi geri gelince otomatik olarak yaparsın")
Kullanım sınırı ya da hata yüzünden yarım kalan iş, Enes bir şey yazmadan tamamlanır.
1. **Yarım iş kaydı:** sohbette ya da görevde birden çok adımlı bir işe başlanırken önce `python3 kod/telafi.py ac "<işin tam tarifi>" <kaynak>` ile `veri/yarim_isler.csv`'ye yazılır; iş bitince `kapat <no>`. Tarif, başka bir oturumun işi sıfırdan bitirebileceği kadar açık olur.
2. **Telafi kontrolü (ucuz yol, Enes 15.12 kredi):** önce yalnız betikler: `python3 kod/telafi.py` ve `python3 kod/motor_kilit.py durum`. İkisi de sorun göstermiyorsa (TAMAM + CALISTI ya da saat 11:00'den önce) hiçbir şey yapılmaz, `list_triggers` ÇAĞRILMAZ.
   a) "MOTOR EKSİK" / CALISMADI (11:00 sonrası): `list_triggers` (enabled true, limit 20) ile "Portföy: motor" görevini bul, `fire_trigger`. Görev yoksa Enes'e PushNotification.
   a2) "HİSSE HATTI EKSİK" (18:00 sonrası): `list_triggers` ile "Portföy: hisse hattı" görevini bul, `fire_trigger`.
   b) "YARIM <no>": işi bu oturumda tamamla ya da tek seferlik görev ("Portföy: telafi <no>") kur; en çok 3 deneme.
   c) Olay görevinin (TÜFE, ÜFE, PCE, istihdam) bugün çalışıp çalışmadığına yalnız olay günü ve olay saatinden sonra bakılır (`list_triggers` include_completed, limit 20); FAILED ise aynı ad ve prompt ile şimdi + 3 dk.
3. **Telafi nöbetçisi:** günde 3 kez (09:19, 13:19, 19:19 TSİ). Yalnız 2. maddeyi yapar.
4. Telafi işi yeni analiz üretmez; yalnız yarım kalanı bitirir. Aynı iş iki kez yapılmışsa (görev + telafi) ikinci sonuç yalnız farkı yazar.

## 9. Hisse hattı (Enes 16.12: "hepsini 3 oturumda yap, derinlik aynı kalsın, günde 4 hisse oturumu")
- **Görev:** "Portföy: hisse hattı", her gün 15:12 TSİ, yeni oturum. Makro, sektör ve takvim modülü çalıştırmaz.
- **Başlangıç:** `motor_kilit.py al hisse`; `pano.py`, `ic_baglam.py`, `gunun_isi.py`. Sabah motoru o gün çalışmadıysa yine devam eder.
- **İş:** `gunun_isi.py` "HİSSE SEÇİMİ"ndeki 2 hisse. Her hisse için 1 ajan (sonnet, `AJAN_ORTAK.md` + 40 ilgili oturum bölümü + defter). Asgariler 40 §1'deki gibi: 20 kaynak, 8 X araması, 1 muhakeme kartı. Kart, tez olasılığı ve karar ana oturumda.
- **Aday hisse (portföyde olmayan):** tez olasılığı 3. oturumda `veri/tezler.csv`'ye girer; o zamana kadar defterde kalır. 3. oturum sonunda puan kartı ve isimsiz kıyas yazılır. Ekleme önerisi yalnız 70 §4 ve §9 ile.
- **Kayıt:** defter, kart, kanıt, sorular, `plan.json` (`oturum`, `oturum_tarih`, `sonraki`), `05`, `pano.py`, commit + push. Sabah motorunun dosyalarına (makro, sektör defteri) dokunulmaz.
- **Mesaj:** §7 oturum sonu özeti, aynı biçim (Enes 16.12). Makro ve sektör satırları sabahki görüşten alınır; bu oturumun hisseleri öne yazılır.
- **Bitiş YOK (Enes 16.12):** kuyrukta 3 oturumu dolmamış hisse kalmayınca görev durmaz; Enes'e bir kez "ilk tarama bitti, derinleşme moduna geçildi" yazar ve §11'e geçer.

## 10. Enes'in "hisse oturumu yap" komutu (Enes 16.12: "hisse oturumu yap yazarsam nerede kaldıysan oradan devam edersin")
- **Tetik:** Enes sohbette "hisse oturumu yap" yazar. Onay sorulmaz, hemen başlanır. Günlük 4 oturumun ÜSTÜNE eklenir; 07:43 ve 15:12 görevleri aynen çalışır, `motor_kilit.py` alınmaz.
- **Miktar:** sayı yazmazsa 2 hisse; "hisse oturumu yap 4" gibi sayı ya da hisse adı yazarsa o kadar/o hisse. Aynı gün birden çok kez yazabilir.
- **Seçim:** `git pull`, sonra `gunun_isi.py` "HİSSE SEÇİMİ" (sıra ve kaldığı yer `plan.json`'da). Bugün çalışılmış ya da o an başka oturumda çalışılan hisse atlanır.
- **Başlarken:** `python3 portfoy/kod/telafi.py ac "HİSSE OTURUMU: A, B (Enes komutu; 10 §9 derinliği; kaldığı yer plan.json)" enes` + commit + push. Bu kayıt hem başka oturumun aynı hisseyi almasını önler hem de kredi biterse telafi nöbetçisinin işi bitirmesini sağlar.
- **Derinlik:** §9 ile birebir aynı (20 kaynak, 8 X araması, 1 muhakeme kartı); hız için asgari düşürülmez.
- **Kredi:** Claude kullanım sınırı önceden görülemez. X ve Alpha Vantage sınırı başta ölçülür; X yetmezse Enes'e bir satır yazılır, eksik X araması sonraki oturuma soru olarak kalır. Bir hisse bitmeden sonrakine geçilmez, her hisse bitince commit + push (sınır gelirse biten iş kaybolmaz).
- **Bitiş:** kayıt §9'daki gibi, `telafi.py kapat <no>`, mesaj §7 özeti.
- İlk tarama bittiyse "hisse oturumu yap" da §11 derinleşme oturumu açar.

## 11. Derinleşme modu: ilk tarama bittikten sonra (Enes 16.12: "hisse taramaları boş geçmemeli")
Havuzun bütün hisseleri 3/3 olunca hisse hattı, sabah motorunun hisse oturumları ve "hisse oturumu yap" komutu boş geçmez; her oturum aşağıdaki işlerden birini yapar. Asgariler aynıdır: oturum başına en az 20 gerçekten okunan YENİ kaynak, 8 ayrı X araması, 1 muhakeme kartı (konu iş türüne göre). Oturum, defterine "derinleşme: <iş türü>" diye yazılır.

**Seçim (puanla, `gunun_isi.py`):** puan = yarış etkisi (o işin karara bağlanınca ilk-2 olasılığını ne kadar değiştirebileceği; `yaris.py marjinal --beklenti` ve portföy ağırlığı) × önem × yakınlık (14/(14+gün)) × eşik yakınlığı (§3). Aynı hisse 7 gün içinde aynı iş türüyle tekrar açılmaz. Zorunlu öncelikler §3-2 gibi.

**İş türleri:**
1. **Kafa kafaya kıyas (yarış):** portföyün en zayıf hissesi ile havuzun en iyi adayı ya da aynı sektörde iki hisse; 70 §9 eşleşme kartı + `yaris.py --aday`. İlk-2 olasılığını ≥3 puan artıran değişim varsa 70 §4 karar kartı.
2. **Rakip farkı:** rakiplerin ağır tutup bizim tutmadığımız havuz hissesi (16.12 örnek: MU, BE, SNDK, META, AXON, CRDO) ya da bizim ağır tutup rakiplerin hiç tutmadığı hisse: "neden onlar haklı / neden biz haklıyız", sayılarla. Havuz dışı rakip hissesi önerilmez, yalnız açıklama için okunur (75 §2).
3. **Kırmızı takım:** portföy hissesinin tez kartındaki en zayıf varsayımına karşı yalnız ayı kanıtı toplanır (açığa satıcı raporları, rakip beyanları, kanal kontrolleri); sonuç ön ölüm satırına ve yanıldım kriterlerine işlenir.
4. **Bilanço öncesi derin hazırlık (T-10'dan önce de):** konsensüs ile bizim tahminimiz (gelir, marj, rehber), görüşmede sorulacak 5 soru, opsiyonun fiyatladığı hareket (90 §3-b), senaryo başına yarış etkisi.
5. **Tedarik zinciri ve kanal kontrolü:** müşteri, tedarikçi ve rakiplerin dosya ve görüşmelerinde hissenin izi (40 §14-2), öncü sepet (90 §4); yalnız yeni çeyrek verisiyle.
6. **Değerleme ve senaryo güncellemesi:** fiyat bandından çıkan ya da ±%15 hareket eden hissede ters DCF ızgarası, değerleme bandı ve senaryo getirileri yeniden; tez kartının beklenen getirisi değişirse `yaris.py --beklenti` yeniden.
7. **Kör yeniden puanlama:** sektör içinde isimsiz rakam tablosuyla puan kartı baştan (40 §9-3); isimli puanla fark >1,5 ise gerekçe.
8. **Karne ve hata incelemesi:** geçmiş kartların ve tahminlerin (09) sonucu, `muhakeme_hatalari.csv` dersleri; tekrar eden hata türü için kural önerisi (80 §5).
9. **Şok testi:** yarış portföylerine şok senaryosu (AI capex −%20, faiz +100 bp, tek müşteri kaybı, ihracat kısıtı) `yaris.py` ile; hangi şokta ilk-2'den düşeriz, korunma hangi havuz hissesiyle olur.
10. **Bakım:** olgun hissenin 30 günlük yeniden açılışı (40 §1) ve portföy hissesinin 60 günlük tam yenilemesi bu moda dahildir; öncelik sırası puanla.

**Kayıt ve mesaj:** §9 ile aynı; mesajın "Bugün ne değişti?" bölümü iş türünü ve yarışa etkisini söyler. Derinleşme oturumunun sonunda en çok 1 kural önerisi (80 §5).
