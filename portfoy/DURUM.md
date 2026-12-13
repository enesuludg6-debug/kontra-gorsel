# DURUM · tek sayfa (görevler önce bunu okur)

Son güncelleme: 13.12.2026 ~08:30 TSİ (günlük araştırma, oturum 1; sonraki derin 27.12 18:17). Her kontrolün sonunda güncellenir (yalnız bu sayfa kısa tutulur; ayrıntı diğer dosyalarda).

## Portföy (hedef)
AMZN 18 · AVGO 15 · COHR 10 · CIEN 10 · VRT 10 · DELL 10 · RKLB 10 · SITM 7 · ALAB 5 · NVT 5
Beta 2,72 · yükseliş/β 0,96 · düşüş/β 0,74 · ayı −%41 · %40+ düşüş olasılığı %32 · uygunluk 33,5/50
Son gerçek ağırlık kaydı: 11.12 18:11 (hisse içi sapma en fazla 0,09 puan; nakit %40,3) · 11.12 kapanışıyla tahmini sapma en fazla +0,51 puan (AVGO), alarm yok · Son işlem kaydı: 11.12 18:10, 10 alım
Sermaye (11.12 18:06, Enes): toplam ₺113.686 (₺18.424 TL + $1.860,30; kur ~51,21). Enes kararı: %60 (~$1.332) şimdi hedef ağırlıklarla, %40 nakit (₺18.424 + ~$528) bekler. Ayrıntı veri/alim_plani.csv. İşlem başı komisyon 1,5 $ (her öneride hesaba katılır). Gerçekleşen alımlar Enes'in ekran görüntüsüyle islem_gunlugu.csv ve gercek_agirliklar.csv'ye.
Eski kademeli plan (AVGO/CIEN/DELL %40, diğerleri %20 şimdi) Enes'in %60/%40 kararıyla değişti; kalan %40'ın kullanımı 27.01-10.02 bilançolarından sonra değerlendirilir.

## Senaryolar
Baz %46 (S&P ~8.060) · Boğa %19 (~9.450) · Ayı %31 (~5.700) · Kuyruk %4 (Fed 3+ artış ve HY >%5 ya da fiziki Brent >120 $) · portföy beklentisi ~+%17 (13.12: kuyruk 08 §2-1 gereği ayrı yazıldı; ayı+kuyruk 35, aşağı yön değişmedi)

## Tez olasılıkları (eşik: ≥80 artır · 50-80 tut · <50 azalt · <30 çık)
Fed 1-2 artışla durur 67 · Kredi stresi neocloud'la sınırlı 52 (izlemede, belirsizlik arttı; HY 3,76, eşik 4)
Optik 75 · Bağlantı 67 · Elektrik/soğutma 62 (izlemede) · AI hesaplama 75 · Sunucu 54 (izlemede) · Platform 70
AMZN 70 · AVGO 75 · CIEN 75 · COHR 58 (izlemede) · VRT 62 (izlemede) · DELL 54 · SITM 60 · ALAB 64 (izlemede) · NVT 65 · RKLB 47 (eşik altı; 08 §9 azaltma önerisi = K-002'deki ≤%5 önerisi, Enes'in tercihi sürüyor)

## Açık riskler
Portföyün %72'si (RKLB ile ~%82) hiper ölçekli capex'ine bağlı · COHR nakit yakımı · RKLB eşikte · tahmin verisi 44 hafta

## Bekleyen kararlar / açık işler
- Sektör seçimi iki aşamalı (Enes 13.12; 12 §2 Adım 2, 08 §8-7): makroya uyumlu (≥5/10) → aralarında kalite puanı (/30). Bugünkü sıra: optik 22, sunucu 22, AI hesaplama 21, bağlantı 20, elektrik 18, platform 17; savunma ve yarı iletken ekipman uyumlu ama puanlanmadı (17.12/27.12).
- Günlük araştırma (12): oturum 1 bitti (13.12). Sektör: elektrik/soğutma 1/5 · hisse: COHR 1/5, RKLB 1/5 · defterler arastirma/, kartlar arastirma/muhakeme/20261213_*. Kuyruk ve makro uyum puanı plan.json'da.
- 13.12 Enes onayı: Ö-6 (COHR borç >4,75 mr $ / net borç/FAVÖK >2x / hisse ihracı; RKLB hisse sayısı 12 ayda >%10 (Iridium hariç) ya da yeni ATM) 04 §4'e, Ö-7 12 §5'e işlendi; Brent tetiği vadeli fiyat (fiziki yalnız bilgi). Kalan iş: diğer 04 §4 kriterlerinin eşiksiz olanları sonraki genel kontrolde (17.12) sayıya çevrilip Enes'e sunulacak.
- Veri tutarsızlığı: RKLB medyan beta 04'te 2,70, veri/stock_metrics.csv'de 3,06; COHR borcu K-002'de 4,35 mr $, 10-Q toplam finansal borç 4,00 mr $ (tanım farkı). Sonraki oturumlarda düzeltilecek.
- Değerleme bandı (12.12, ileri EPS ile): hepsi bant içinde. Ucuz eşik (kalan %40 nakit için izleme seviyesi, öneri değil): VRT 157 · AVGO 312 · NVT 98 · CIEN 176 · COHR 182 · DELL 227 · AMZN 199 · SITM 101 · ALAB 135
- Konsensüs revizyonları dolduruldu (12.12, veri/revizyon.csv); sonraki 27.12 derin kontrolde (30 gün kıyas)
- Savunma (AXON) izleme: ayı ağırlığı arttı, teslimat gecikmesi çözüldü mü doğrulanacak
- K-001, K-002 sonuçları: 11.01 / 11.03 / 11.06.2027
- Rakip bilanço görevleri kuruldu: ORCL 15.12 10:35, MU+JBL 18.12 10:35 (send_later, bu portföy oturumuna)
- X okuma anahtarı 13.12'de geldi ve bu oturumda çalıştı (xapi test: success); bulut oturumları her çalıştırmada yeni kapta açıldığından sonraki görevlerde ~/.gizli yoksa ortam değişkeni TWITTERAPI_KEY gerekir. Eski not: X okuma anahtarı bu hesapta yok (~/.gizli/twitterapi_key; twitterapi.io erişilebilir, anahtar istiyor): 12.12 X taraması tweet tarafının aynı günkü tarama önbelleği + Apify (2 profil) + web ile yapıldı; Enes'ten anahtar istendi
- OpenAI'ın 750 mr $ taahhüdü ↔ 50 mr $ gelir hızı: ORCL 14.12'de RPO içindeki OpenAI payı ve finansman; AVGO'nun OpenAI özel çip hattı için 03.03'te sorulacak
- Aday (Aşama 3 yapılmadan öneri yok): GOOGL (52 hafta dibi, Gemini pay alıyor, TPU üzerinden AVGO'ya da olumlu)
- Kredi: HY primi FRED 10.12 %3,76 (22.11 %3,52; 2 haftada +24 bp, tetik %4); CRWV tahvili ~%18-19 (tetik %20)

## Yaklaşan olaylar
14.12 ORCL (rakip) · 15.12 ÜFE · 16.12 JBL (rakip) · 17.12 MU (rakip) · 23.12 PCE · 13.01 TÜFE · 26-27.01 FOMC · 27.01 META, CLS · 03.02 COHR, SITM · 04.02 AMZN · 05.02 NVT · 09.02 ALAB · 10.02 VRT · 17.02 13F · 25.02 DELL · 01.03 CRDO · 03.03 AVGO · 08.03 çeyreklik inceleme

## Büyük resim hükmü (son)
13.12 günlük araştırma: Ana hikâye ayakta, değişen şey ayrışmanın netleşmesi. Kredi piyasası yapay zekâyı nakit akışına göre ayırıyor (BIS: ceza borçla harcayan halkada, ekipman üreticileri etkilenmiyor), ama HY temerrütlerinin yıllık +%40 artışı stresin yalnız neocloud'la sınırlı olmadığını gösteriyor. Fed noktaları 9'a 8 bölünmüş (2 ya da 3 artış). Hükmümüz Ocak+Mart artışı ve %4,50-4,75'te bekleme (%65). Portföyün içinde zayıf halkalar kendi bilançolarıyla öne çıktı: COHR (nakit/kâr 5 çeyrektir <0,8, borç +779 mn $; ama CEO Kasım'da ~1 mn $ hisse aldı ve çeyrek sonrası büyük bir LTA peşin nakitle genişledi) ve RKLB (yıllık %23 seyrelme). Güç tarafında darboğaz üretim ve şebekede güçleniyor, ama portföy görünürlüğü kısa olan beyaz alan yarısını tutuyor. Belirleyici değişkenler: ORCL 14.12, PCE 23.12, FOMC 27.01, VRT rehberi 10.02. Fed 70→67, kredi 55→52, güç/soğutma 59→62, COHR 58→55→58 (X ek taramasında içeriden alım teyidi), RKLB 50→47; pozisyon değişikliği yok.
12.12 derin: Ana hikâye ayakta ve fiyat ile temel arasındaki makas açıldı. Portföy 3 ayda −%20 (SPY −%8) düşerken 10 hissenin 9'unda 2027 kâr tahmini 90 günde yükseldi; ileri F/K'lar 16-26x'e indi (VRT 17x, 5 yıl ort. 27x). Yani düşüşü kâr değil çarpan ve finansman korkusu taşıyor. Karşı tarafta HY primi iki haftada 3,52'den 3,76'ya çıktı ve içeriden kimse alım yapmıyor: piyasa tahminlerin 2028'de kırılacağına bahis oynuyor. Belirleyici değişken aynı: borçla kurulan halkanın dayanıklılığı (ORCL 14.12) ve 27.01-04.02 capex rehberleri. Kredi 58→55, COHR 55→58; senaryolar 46/19/35; pozisyon değişikliği yok.
12.12 X taraması: Ana hikâye ayakta, ama talep tarafındaki ilk somut çatlak finansman zincirinin en tepesinden geldi: OpenAI'ın geliri iki aydır ~50 mr $ hızında duruyor, kurumsal ürün hedefin %42 gerisinde, buna karşılık ~750 mr $ hesaplama taahhüdü var (WSJ). Bu toplam talebin bittiği anlamına gelmiyor (Anthropic hızla büyüyor, Google pay alıyor, kurumların 2027 hiper ölçekli capex tahminleri 1,1-1,2 tn $), ama borçla kurulan halkayı (ORCL, neocloud) kendi nakdiyle harcayanlardan daha net ayırıyor. Nvidia 10-Q neocloud sermaye gecikmesini resmen yazdı, BI neocloud capex tahminini %40 kesti. Belirleyici değişken: ORCL 14.12 (OpenAI payı, finansman) ve 27.01-04.02 capex rehberleri. Ayı 33 → 35; eşik altına düşen tez yok; pozisyon değişikliği yok.
12.12 genel: Değişmedi. Talep tarafı yine destek buldu (AVGO rehber sonrası Cuma +%8,7, Nasdaq +%1,1); baskı faizde sürüyor (10 yıllık %4,93; Fed 9.12'de 4,00-4,25'e çıkardı, nokta grafiği 2027'de medyan 2 artış daha, Ocak artışı ~%74-76). Brent 90 $ altında ve düşüyor, enflasyon tarafına yardım. Belirleyici değişkenler aynı; yakın test ORCL 14.12 (finansman tarafının en kırılgan büyük halkası). Pozisyon değişikliği yok.
11.12 derin (test): Ana hikâye ayakta ama baskı arttı. Talep tarafının birincil verisi (AVGO rehberi, CIEN birikmiş siparişi) güçlü ve bu hafta yeni bir talep bozulması gelmedi; düşüşü faiz (Ocak artışı ~%76) ve finansman (Nscale'in saha duraklaması, bankaların ayı eşiğine gelmesi) taşıyor. Çatışma "talep sağlam" ile "finansman ve faiz sıkışıyor" arasında; belirleyici değişkenler hiper ölçeklilerin capex rehberleri (27.01-04.02) ve kredi primlerinin neocloud dışına yayılıp yayılmadığı. Ayı %30 → %33; pozisyon değişikliği yok.

## Son kontrolden bu yana değişenler
13.12 günlük: DÜZELTME: 12.12 derin kontroldeki 'içeriden alım yok' COHR için yanlıştı (CEO 09.11 ~1 mn $, yönetici 10.11 alım; UW Form 4). Haber kontrolü 10/10 sağlam (12.12 akşamından beri yeni not ya da haber yok). Senaryolar 46/19/31/4 (kuyruk ayrıldı). RKLB 08 §9 eşiğinin altına indi (47); öneri K-002'deki gibi (≤%5), yeni kart yok (1/5 oturum). Öneri: tut.
12.12 derin: 1 hafta portföy −%2,0 / SPY −%3,1; 1 ay −%8,4 / −%7,2. Revizyonlar: 9/10 hissede 2027 EPS 90 günde yukarı (COHR 30 günde +%10,5). İçeriden: alım yok (VRT yönetim kurulu üyesi plansız %48 satış, SITM bölünme sonrası Form 144'ler). Değerleme bandı ilk kez (hepsi bant içinde). 13 sektör: optik 22 (+1), AI 21 (+1), bağlantı 20 (−1), sunucu 22 (−1); kriter tetiklenmedi, bellek döngü zirvesi tarafında. Şeytanın avukatında açık kalan 2 risk: kâr zirvesi/2028 plato, borçlu halka + HY eşiğe yaklaşıyor. SITM 3:1 bölündü (7.12; fiyat serileri ayarlı). Öneri: tut.
12.12 X taraması: kredi 62→58 (OpenAI −7, PIMCO/HY +3), güç/soğutma 62→59 ve VRT 65→62 (neocloud kümesi: Nvidia 10-Q + BI), sunucu ve DELL 57→54 (aynı küme), bağlantı 70→67 (CRDO marj rehberi), ALAB 70→64 (Marvell 'UALink anahtarına pazar yok' + CRDO), ayı 33→35. Tetikleyici yok (HY ~%3,52 < %4; CRWV 2031 tahvili ~%18 (25.11) < %20; 2y=5y %4,78, 10y %4,93). X'te aşırılık: büyüme yatırımcıları yorgun (yılda −%30 portföy paylaşımları, VIX 4 ay üst üste yükseliş) → karşıt sinyal notu, karar değil. Öneri: tut.
12.12 genel: 11.12 (Cuma) kapanışı: hedef portföy +%2,55, SPY +%0,25. AVGO +%8,7 (rehber; bilançoyla aynı kök, olasılık değişmedi), SITM +%8,7, COHR +%7,0, ALAB +%4,2, DELL −%8,9 (Nvidia mülkiyet modeli; 11.12 19:50'de işlendi, tekrar sayılmadı). Kasım TÜFE çekirdek %0,2 (beklenti) — Fed tezi 70 korundu. Tetikleyici yok (Brent <90, CRWV <%20, HY <%4, sapma <3 puan). Gölge portföyler (10.12'den beri, 1 gün): gerçek hedef +2,55, Enes ilk hali +2,78, Claude B +2,71, RKLB/COHR alternatifi +2,49, eşit hedef +3,05, SPY +0,25 — anlamlı fark yok. Yeni kurum notu: yalnız CIEN bilanço sonrası hedefler (aynı kök). Öneri: tut.
11.12 19:50 (Enes sorusu): Nvidia'nın yurt dışı bölgesel bulutlara sistemleri kendi mülkiyetinde vermesi → DELL ve sunucu tezi 60→57, zayıfladı ama bozulmadı (bozma koşulu: sipariş iptali/marj düşüşü). İşlem yok.
11.12 derin (test): hedef portföy 1 hafta −%10,5 (SPY −%4,8; oran 2,2, beta 2,72'nin altında), 1 ay −%6,0 (SPY −%6,2). Olasılık: ayı +3, kredi −3, güç/soğutma −3. AVGO ve CIEN analist notları bilançoyla aynı kökten: çifte sayılmadı.
