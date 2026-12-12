# 04 · Güncel portföy, hisse tezleri ve tetikleyiciler

Son güncelleme: 11 Aralık 2026 (İstanbul). Her değişiklik önce `05_karar_gunlugu.md`'ye yazılır, sonra bu dosya güncellenir.

## 1. Güncel portföy (Enes'in onayladığı son hal)

| Hisse | Sektör | Ağırlık | Rol |
|---|---|---|---|
| AMZN | Büyük platform | %18 | Düşüş dengeleyicisi (düşüş β 0,44) |
| AVGO | AI hesaplama | %15 | Çekirdek, kendi nakdiyle büyüyen |
| COHR | Optik | %10 | Asimetri (yükseliş β 4,83 / düşüş β 2,50), finansman riski var |
| CIEN | Optik | %10 | Çekirdek, birikmiş sipariş 10,9 mr $ |
| VRT | Elektrik/soğutma | %10 | Çekirdek, güç darboğazı |
| DELL | Sunucu | %10 | Ucuz, ama montajcı + müşteri finansmanı riski |
| RKLB | Uzay | %10 | Enes'in bilinçli risk pozisyonu (makro tezin dışında) |
| SITM | Bağlantı | %7 | Asimetri, değerleme pahalı |
| ALAB | Bağlantı | %5 | Kalite |
| NVT | Elektrik/soğutma | %5 | Düşük beta, çeşitli gelir |

Sektör: optik %20 (hedef 20), platform %18 (11), AI hesaplama %15 (16), elektrik %15 (18), bağlantı %12 (20), sunucu %10 (15), uzay %10 (0).

Güncel tercihler (veriyle değişebilir, bkz. README):
- Yazılım, bellek ve neocloud şu an portföy dışında.
- COHR ve RKLB Enes'in bilinçli tercihi; değişiklik ancak veriyle önerilir.
- 11.12 ayarında yeni hisse eklenmedi (Enes 15:18). Tez bozulursa ya da makro değişirse yeni hisse/sektör önerilebilir.
- Öneriler "ben olsam ..." diliyle yazılır.

## 1b. Tez durum panosu

Her güncellemede bu tablo yenilenir. Durum: Destekleniyor / İzlemede / Zayıfladı / Bozuldu. Olasılık 08 §9'a göre güncellenir; eşikler: ≥%80 artır, %50-80 tut, <%50 azalt, <%30 çık.

| Tez | Olasılık | Durum | Son kontrol | Son kanıt |
|---|---|---|---|---|
| Makro: 2027 baz senaryo (yatırım sürüyor, 2028 yavaşlama fiyatlanır) — baz %46 · boğa %19 · ayı %35 | %46 (baz) | Destekleniyor (baskı arttı) | 12.12.2026 X taraması | OpenAI Kasım geliri +%3, kurumsal ürün hedefin %42 gerisinde, 50 mr $ gelir hızına karşı ~750 mr $ taahhüt (WSJ): finansman zincirinin tepesinde ilk talep çatlağı; ayı +2 |
| Makro: Fed 1-2 artışla durur | %70 | Destekleniyor | 12.12.2026 genel | Kasım çekirdek TÜFE %0,2 (beklenti); nokta grafiği 2027 medyan 2 artış (tezin üst sınırı, ~yarısı 3 görüyor); Ocak artışı ~%74-76, 50 bp fiyatlanmıyor |
| Makro: kredi stresi neocloud ile sınırlı kalır | %58 | İzlemede · belirsizlik arttı | 12.12.2026 X taraması | OpenAI gelir duraklaması (orta −7: ORCL ve neocloud'un ana alıcısı); PIMCO: HY stresi tabanda, HY primi ~%3,52 < %4 (zayıf +3) |
| Sektör: optik darboğaz 2027 boyunca sürer | %75 | Destekleniyor | 11.12.2026 | CIEN birikmiş sipariş 10,9 mr $, FY27 hedefi 8,6 mr $ |
| Sektör: bağlantı çiplerinde kısıt ve fiyatlama gücü sürer | %67 | Destekleniyor (fiyatlama sorgulanıyor) | 12.12.2026 X taraması | CRDO non-GAAP brüt marj %67,6 → Q3 rehberi %65-67 (talep güçlü, gelir rehberi +%20; fiyatlama baskısı) −3 |
| Sektör: güç ve soğutma darboğazı sürer | %59 | İzlemede | 12.12.2026 X taraması | Nvidia 10-Q neocloud sermaye gecikmesini resmen yazdı + BI neocloud capex tahmini −%40; hiper ölçekli 2027 tahminleri yukarı (Stifel 1,1 tn $) kısmen dengeliyor; net −3. Texas izin duraklaması kalktı (yayılma yok) |
| Sektör: AI hesaplamada kendi nakdiyle büyüyen kazanır | %75 | Destekleniyor | 11.12.2026 | AVGO yıllık FCF 45,3 mr $ |
| Sektör: sunucu (AI siparişleri gelire döner) | %54 | İzlemede | 12.12.2026 X taraması | Neocloud finansman gecikmesi (Nvidia 10-Q, BI) DELL'in neocloud müşterilerine dokunuyor; pay bilinmiyor −3 |
| Sektör: platformlar düşüşte dengeleyici | %70 | Destekleniyor | 11.12.2026 | 6 Ekim'den beri sepet −%12,6 |
| AMZN | %70 | Destekleniyor | 11.12.2026 | AWS +%39, birikmiş gelir 578 mr $ |
| AVGO | %75 | Destekleniyor | 11.12.2026 | AI yarı iletken geliri 22,3 mr $ (+%245) |
| CIEN | %75 | Destekleniyor | 11.12.2026 | 10.12 bilançosu, birikmiş sipariş 10,9 mr $ |
| COHR | %55 | İzlemede | 11.12.2026 | İşletme nakdi −92,7 mn $; sipariş takvimi 2027 sonuna dolu |
| VRT | %62 | İzlemede | 12.12.2026 X taraması | Neocloud kümesi −3 (sektörle aynı kök); ileri F/K ~18-20x (5 yıl ort. 27x), Q4 birikmiş sipariş 15 mr $ üstü test |
| DELL | %54 | Zayıfladı (bozulmadı) | 12.12.2026 X taraması | Neocloud kümesi −3 (sektörle aynı kök); 25.02 bilançoda birikmiş siparişin neocloud ve yurt dışı bölgesel bulut payı sorulacak |
| SITM | %60 | Destekleniyor | 11.12.2026 | Veri merkezi geliri +%202; 2031 vadeli tahvil |
| ALAB | %64 | İzlemede | 12.12.2026 X taraması | Marvell CEO: 'özel UALink anahtarlarına artık pazar yok' (rakip yorumu, ALAB'ın ölçek büyütme ürün planına dokunuyor) −3; CRDO marj baskısı −3; yönetim kurulu başkanına bağlı 77 mn $ planlı satış |
| NVT | %65 | Destekleniyor | 11.12.2026 | Satış +%44, organik sipariş düşük çift hane |
| RKLB (Enes'in tezi) | %50 | İzlemede | 11.12.2026 | Eşikte; Enes'in bilinçli tercihi (K-002), karnede izleniyor |

## 1c. Sektör giriş ve çıkış kriterleri (08 §8; aylık yeniden bakılır)

| Sektör | Durum | Çıkış / küçülme kriteri | Giriş / büyüme kriteri |
|---|---|---|---|
| Optik | Portföyde %20 | Hiper ölçekli capex kesintisi; 800G/1.6T fiyat savaşı; CPO ile pay kaybı | Birikmiş siparişin büyümeye devam etmesi, InP kısıtının sürmesi |
| Bağlantı çipleri | Portföyde %12 | Wafer kısıtının çözülüp fiyat düşmesi; tek müşteri kaybı | Rehberlerin yükselmesi, 1.6T geçişinin hızlanması |
| Elektrik/soğutma | Portföyde %15 | Fazla kapasite uyarısının siparişlere yansıması; izin siyasetinin yayılması | Sipariş ivmesi, değerlemenin tarihsel ortalamaya inmesi |
| AI hesaplama | Portföyde %15 | Özel çip siparişlerinde iptal; 2027 AI gelir hedefinin düşmesi | Yeni özel çip müşterileri, FCF artışı |
| Sunucu | Portföyde %10 | AI sunucu marjında düşüş; müşteri finansmanı kaynaklı iptaller | Marjın toparlanması, finansmanı sağlam müşteri payının artması |
| Platform | Portföyde %18 | Capex yükselirken serbest nakit akışının derinleşen negatifi | Capex disiplini, FCF'nin pozitife dönmesi |
| Uzay | Portföyde %10 (Enes'in risk pozisyonu) | Finansman ihtiyacı, takvim kayması | Yapay zeka sepetiyle korelasyonun düşmesi, nakit üretimi |
| Bellek | Dışarıda | — | DRAM/NAND kontrat fiyatlarının dip yapıp dönmesi, üreticilerin kapasite kesmesi, stokların normale inmesi (döngü dibi) |
| Yazılım ve siber | Dışarıda | — | Çarpanların normalleşmesi (EV/satış yarıya yakın) ya da büyümenin çarpanı haklı çıkaracak kadar hızlanması; "AI yazılımı yer" korkusunun verilerle çürümesi |
| Neocloud | Dışarıda | — | Teminatsız kredi primlerinin normale dönmesi, sözleşmeli ve teminatlı finansmanın ana model olması, nakit üretimine geçiş |
| Yarı iletken ekipman | Dışarıda (ASML tavan %5) | — | Bağlantı çipleriyle korelasyonun düşmesi; 2027-28 arz açığının fiyatlara yansıması |
| Savunma | Dışarıda (AXON tavan %3) | — | Federal teslimat gecikmesinin çözülmesi; ayı senaryosunun güçlenmesi (çeşitlendirici rolü) |
| Sağlıkta AI | Dışarıda (TEM tavan %3) | — | Nakit üretimine geçiş, ilişkili taraf gelirinin azalması |

## 1d. Alt sektör taraması (son derin kontrol: 11.12.2026, test)

1 aylık getiri (10.12 kapanışı, Unusual Whales), SPY −%6,2. Fiyat tek başına puan değiştirmez (08 §12-7); temel kanıt sütunu belirleyici.

| Alt sektör | Temsilci | 1 ay | Temel kanıt (15 gün) | Yön | Giriş/çıkış kriteri tetiklendi mi |
|---|---|---|---|---|---|
| Optik | CIEN, COHR, LITE | −14 / +11 / −6 | CIEN birikmiş sipariş 10,9 mr $ (zaten sayıldı) | = | Hayır |
| Bağlantı | ALAB, CRDO, SITM | −17 / −33 / −8 | Yeni temel veri yok; CRDO bilanço sonrası zayıf | = (izle) | Hayır |
| Elektrik/soğutma | VRT, NVT, ETN, GEV | −12 / −3 / −10 / −13 | Nscale duraklaması (zayıf, tek kaynak) | ↓ küçük | Hayır (siparişe yansıma yok henüz) |
| AI hesaplama | AVGO, NVDA | −3 / −26 | AVGO güçlü (zaten sayıldı); NVDA yönetim/ceza riski | = | Hayır |
| Sunucu | DELL, SMCI | −1 / −20 | Yeni veri yok | = | Hayır |
| Platform | AMZN, META, MSFT, GOOGL | −8 / +1 | Stifel AMZN al başlattı | = | Hayır |
| Uzay | RKLB | −10 | Planlı yönetici satışları | = | Hayır |
| Bellek (dışarıda) | MU | −2 | Kontrat fiyatı verisi yok | = | Hayır |
| Yazılım/siber (dışarıda) | IGV, CRWD | −3 / +4 | Görece güçlü; çarpan normalleşmesi kanıtı yok | ↑ görece | Hayır |
| Neocloud (dışarıda) | CRWV, NBIS | −10 / −33 | Finansman kapanıyor (Nscale) | ↓ | Hayır (dışarıda kalır) |
| Yarı iletken ekipman (dışarıda) | ASML, AMAT | −17 / −20 | Yok | ↓ | Hayır |
| Savunma (dışarıda) | AXON, LMT | +27 / +3 | Ayı ağırlığı arttı (çeşitlendirici kriterin yarısı); teslimat gecikmesi çözüldü mü doğrulanmadı | ↑ izle | Kısmen: izleme listesine, işlem yok |
| Sağlıkta AI (dışarıda) | TEM | −32 | Yok | ↓ | Hayır |

Değerleme bandı (ilk kaba hesap; ileri EPS yok, Alpha Vantage kotası doluydu): F/S ve analist hedef medyanı `veri/degerleme_bandi.csv`'de. Pahalı/ucuz fiyat seviyeleri ileri EPS gelince yazılacak.

## 2. Ölçüler (6 Şubat – 10 Aralık 2026, haftalık; kaynak: Unusual Whales, kendi hesap)

| Ölçü | Değer |
|---|---|
| Medyan beta (6 pencere) | 2,72 |
| Yükselişte yakalama ÷ beta | 0,96 |
| Düşüşte yakalama ÷ beta | 0,74 |
| Asimetri | 1,29 |
| Endeks −%10 olursa | ≈ −%27 |
| Baz / Boğa / Ayı | +%34 / +%83 / −%41 |
| Olasılık ağırlıklı beklenti | +%21 |
| %40'tan sert düşüş olasılığı (bootstrap) | %32 |
| Yapay zeka harcamasına bağlı kısım | %72 |
| Ağırlıklı senaryo uygunluk puanı | 33,5 / 50 |

Eski portföy (CBRS, RKLB, VRT, DOCN, BE, COHR, SITM eşit): beta 3,46, ayı −%60, %40+ düşüş olasılığı %74.

Aşırı uyum testi başarısız oldu (fiyata göre en iyi portföyler test dışı dönemde ortalamanın gerisinde). Bu yüzden fiyat istatistikleri garanti değildir; seçim makro + temele dayanır.

## 3. Makro görüşle uyum kontrolü (11.12, dürüst sonuç)

Uyuşan: Fed 1-2 artış tarafı, bellek/yazılım/neocloud dışarıda, platform dengeleyici, inşa edenler (sözleşmeli + kendi nakdi).
Çelişen ve bilerek kabul edilen:
1. RKLB %10: Aşama 1-2 verisi uzayın beta kaynağı olduğunu gösterdi (tavan %5 önerilmişti).
2. COHR %10: finansman uyarımızla çelişiyor (biz %4 önermiştik). Siparişleri 2027 boyunca dolu olduğu için kısmen savunuluyor.
3. Endeks görüşümüz temkinli (baz 8.060, kurum ortalaması 8.460) ama portföy yüksek betalı. 11.12'de SITM 10→7, AMZN 15→18 ile beta 2,79→2,72'ye çekildi.
4. Darboğazlarda "değerleme yavaşlamayı iskonto etmiş olsun" şartı yarı yarıya tutuyor (ALAB, CIEN, SITM pahalı).

## 4. Hisse tezleri ve tezi bozacak gelişmeler

| Hisse | Tez (neden portföyde) | Tezi bozacak / yeniden tartıştıracak gelişme |
|---|---|---|
| AMZN | Ayıda dayanan platform; harcama kesilirse nakit akışı rahatlar; AWS +%39, birikmiş gelir 578 mr $ | AWS büyümesi %30 altına inerse; 2028 capex rehberi yükselirken serbest nakit akışı daha da derin negatife giderse |
| AVGO | Özel çip + ağ, büyümeyi kendi nakdiyle finanse ediyor (yıllık FCF 45,3 mr $); yükseliş β 2,64 / düşüş β 1,39 | 2027 yapay zeka geliri için 115 mr $ hedefinin geri çekilmesi; özel çip müşterisi kaybı |
| COHR | InP darboğazı, kapasite 2 katı, FY27 takvim 2027 sonuna kadar siparişle dolu | İşletme nakdi 2 çeyrek daha negatif kalırsa; yeni hisse ihracı ya da borç artışı; brüt marj rehberi düşerse |
| CIEN | Optik darboğaz, birikmiş sipariş 10,9 mr $, FY27 hedefi 8,6 mr $ gelir, %46 brüt marj | Çeyrek rehberi 1,80 mr $ altı; sipariş/fatura oranında düşüş; yeni stok değer düşüklüğü |
| VRT | Güç ve soğutma darboğazının merkezi, siparişler +%100 | Veri merkezi izin siyaseti (Texas vb.) yayılırsa; organik büyüme rehberi düşerse (sipariş verisi artık paylaşılmıyor) |
| DELL | AI birikmiş siparişi 132,3 mr $, FY27 gelir rehberi 202 mr $, ucuz | Müşteri finansmanı yüzünden sipariş iptali/erteleme; AI sunucu marjı düşüşü |
| RKLB | Enes'in uzun vade inancı (gelir +%73, birikmiş sipariş 3,57 mr $) | Neutron takvimi 2027'den daha da kayarsa; yeni hisse ihracı |
| SITM | Wafer kısıtı 2027 boyunca; veri merkezi geliri +%202; borç vadesi 2031 | Renesas entegrasyon sorunu; kısıtın erken çözülüp fiyat düşmesi |
| ALAB | Gelir +%115 (12 ay), borçsuz, 1,4 mr $ nakit | Tek müşteri bağımlılığı artışı; Q4 rehberinin (730-750 mn $) altında sonuç |
| NVT | Düşük beta, çeşitli gelir, sıvı soğutma | Organik sipariş artışının satışların daha da gerisine düşmesi |

## 5. Makro tetikleyiciler (senaryo olasılıklarını değiştirir)

Mevcut olasılıklar: baz %46, boğa %19, ayı %35 (12.12 X taraması).

| Tarih | Olay | Ne olursa ne değişir |
|---|---|---|
| 15.12.2026 | Kasım ÜFE | Mallarda yeniden hızlanma → ayı ↑ |
| 23.12.2026 | Kasım PCE | Çekirdek ≥%0,3 → ayı ↑ |
| 13.01.2027 | Aralık TÜFE | Çekirdek %0,2 devam → boğa ↑ |
| 26-27.01.2027 | FOMC | Duraklama → boğa ↑; 50 bp artış → ayı ≈%40, alım planının 2. parçası bekletilir |
| 27.01.2027 | META bilançosu (+ CLS) | 2028 capex rehberi |
| 03.02.2027 | COHR, SITM | COHR işletme nakdi; SITM entegrasyon |
| 04.02.2027 | AMZN | 2028 capex rehberi: %15 üstü → boğa ↑; kesinti → ayı ↑, ALAB/CIEN/COHR 3. parça iptal |
| 05/09/10.02.2027 | NVT / ALAB / VRT | Sektör siparişleri |
| 25.02.2027 | DELL | AI siparişleri, müşteri finansmanı |
| 01.03 / 03.03.2027 | CRDO / AVGO | Bağlantı ve özel çip |
| Sürekli | CoreWeave tahvil getirisi >%20 ya da HY primi >%4 | Ayı ↑; COHR ve DELL gözden geçirilir |
| Sürekli | Brent >100 $ (Hürmüz) | Enerji şoku, ayı ↑ |

Bilanço tarihlerinin çoğu tahmini (Unusual Whales); yaklaştıkça şirketten teyit edilir.

## 6. Alım planı (11.12 kararı)

- %40 şimdi: AVGO, CIEN, DELL (yakın bilançosu yok).
- Diğerleri: şimdi hedefin %20'si, kalanı 27 Ocak – 10 Şubat bilançolarından sonra.
- Son parça: META ve AMZN'ın 2028 capex rehberi %15 üstüyse tamamlanır, kesinti sinyalinde beklenir.

## 7. Açık riskler

- Portföyün %72'si (RKLB ile ~%82'si) tek kaynağa bağlı: hiper ölçeklilerin harcaması.
- 6 Ekim – 10 Aralık'ta endeks −%9,7 iken altyapı hisseleri −%35-40: kredi stresi senaryosunda gerçek koruma yalnızca AMZN ve AVGO.
- Kalite kartı sadeleştirildi; veri dönemi kısa (44 hafta).
