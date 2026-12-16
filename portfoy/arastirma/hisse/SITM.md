# $SITM defteri · sektör: Bağlantı çipleri (hassas zamanlama) · durum: 1/3 oturum · olgun: hayır

## ÖZET KARTI (her oturum günceller; önce bu okunur)
- **Görüş (16.12, oturum 1):** Çekirdek SiTime ve Renesas zamanlama işi (TPD) birlikte sağlam büyüyor, ama kazancın büyük kısmı non-GAAP; GAAP net kâr 4,4 mn $ (non-GAAP 130,3). Asıl sınav 2027 H1: TPD tarafında wafer kısıtı ne zaman çözülür. TPD geliri 2Ç→3Ç yalnız +%3 (83,7 → 86,3 mn $), çekirdek +%35. Yönetim "ciddi kısıt 2027 başında hafifler" diyor; wafer rakamı vermedi.
- **Güven %:** 60 (tez olasılığı değişmedi; öneri 0, gerekçe oturum girişinde)
- **Takip göstergeleri (`veri/kpi_takip.csv`):** TPD geliri (86,3) · çekirdek gelir (212,4) · non-GAAP brüt marj (%70,7) · işletme nakdi (−6,6) ve Renesas alacağı (69,8) · CED geliri (127,3).
- **Açık sorular → oturum 2/3:**
  1. TPD wafer kapasitesi: Renesas'ın taahhüt ettiği yıllık wafer miktarı ve "geçiş dönemi" (TSA) bitişi (10-Q'da tutar/tarih yok). Q4'ten itibaren birleşik raporlama yüzünden TPD görünürlüğü kaybolacak.
  2. Bosch MEMS wafer sözleşmesi: ilk dönem Şubat 2027'de bitiyor, otomatik yenileniyor (10-Q); koşulları?
  3. Renesas'a verilen hisseler (3,56 mn eski hisse ≈ 10,7 mn yeni hisse, kapanışta 2,5 mr $ değerinde, şimdi ~1,5 mr $): kilit süresi ve satış baskısı?
  4. Apple (3Ç'te 42,7 mn $, gelirin %14,3'ü) siparişinin 4Ç/1Ç seyri; "büyük müşteri sevkiyatı kayabilir" uyarısı.
  5. "2-5x 2027 tasarım kazanımı" neye göre (Rosenblatt sordu, cevap yok): taban, TPD/çekirdek ayrımı, bağlayıcı payı.
  6. Bağlayıcı birikmiş sipariş tutarı: yönetim rakam vermedi ("istisnai görünürlük").
  7. Açığa satış: güncel short interest, ödünç ücreti, kullanım oranı bulunamadı (veri yok; en yeni bulunan Benzinga tablosu Nisan 2025).
- **Son güncelleme:** 16.12.2026 (oturum 1)

## Okunan kaynaklar (tekrar okunmaz)
Birincil: (1) SiTime 3Ç26 basın bülteni (news.sitime.com; GAAP-non-GAAP kalemleri, bilanço) · (2) 3Ç26 görüşme dökümü, Longbridge (hazırlıklı konuşma + 16 soru-cevap baştan sona) · (3) 10-Q 30.09.2026: dipnotlar (Renesas alımı, borç, konsantrasyon, satın alma taahhütleri, TSA), MD&A, risk faktörleri · (4) 8-K ek 99.2 Renesas zamanlama işi 1Ç26 carve-out tabloları · (5) 8-K/A ek 99.1 aynı işin 6 aylık tabloları · (6) 10-K FY2025 (dağıtıcı/Apple payları, denetçi, brüt marj, stok, AI dili) · (7) 424B5 (konvertibl 1,2 mr $ + Renesas anlaşma tarihi 04.02.2026, FY25 pro forma) · (8) SiTime 2Ç26 basın bülteni · (9) Renesas anlaşma duyurusu (fiyat, %70 brüt marj, 300 mn $/12 ay) · (10) SEC XBRL 8 çeyrek tablo (sec_tablo.py → kalite.py).
İkincil/üçüncül: (11) Futurum 3Ç26 notu · (12) Futurum Titan notu (4 mr $ rezonatör, rakipler adsız) · (13) Quartr 3Ç26 özeti · (14) StatementDog 3Ç26 (Çince özet, kısmen kapalı) · (15) Yahoo/Reuters-türevi: CEO'nun Renesas sözleri · (16) DataCenterDynamics anlaşma haberi (CED >%60 sözü) · (17) Trefis 08.12 (düşüş nedeni) · (18) StockAnalysis tahmin sayfası (Ekim verisi, bölünme öncesi hedefler) · (19) QuiverQuant 11.12 (Barclays/Rosenblatt/UBS..., içeriden satış, kurumlar) · (20) QuiverQuant 11.11 (MegaChips 400 bin hisse satışı, T. Rowe, FMR) · (21) MarketBeat 04.12 (hedefler, içeriden işlem) · (22) DefenseWorld 09.12 (bölünme sonrası hedefler, 12 ay aralığı) · (23) Benzinga short interest (bayat, Nisan 2025). Atılan: MarketBeat "transcript highlights" sayfası (içeriksiz, sayılmadı).
X (aşağıda ayrı): 10 arama, 6 tam metin, 2 yanıt dizisi.

## Rakamlar (son 8 çeyrek) · Görüşme dökümlerinden notlar
SEC XBRL, mn $ (bölünme öncesi hisse sayısıyla; `veri/temel_kalite.csv`, kalite.py). 3Ç26 = 30.09.2026, TPD 1.07.2026'dan itibaren dahil.
| Çeyrek | Gelir | GAAP brüt marj | GAAP faaliyet kârı | Net kâr | İşletme nakdi | SBC |
|---|---|---|---|---|---|---|
| 4Ç24 | 68,1 | %52,6 | −23,0 | −18,8 | 13,5 | 25,2 |
| 1Ç25 | 60,3 | %50,3 | −28,1 | −23,9 | 15,0 | 25,0 |
| 2Ç25 | 69,5 | %51,9 | −24,6 | −20,2 | 15,3 | 26,3 |
| 3Ç25 | 83,6 | %53,5 | −16,0 | −8,0 | 31,4 | 27,8 |
| 4Ç25 | 113,3 | %56,4 | 1,8 | 9,2 | 25,4 | 24,4 |
| 1Ç26 | 113,6 | %59,0 | −12,3 | −5,2 | 31,2 | 30,8 |
| 2Ç26 | 157,4 | %63,0 | 8,2 | 18,2 | 39,8 | 31,0 |
| 3Ç26 | 298,7 | %51,6 | 8,3 | 4,4 | −6,6 | 35,0 |
- **Gelir yapısı 3Ç26 (görüşme + 10-Q):** TPD 86,3 mn $ (%29); çekirdek 212,4 (+%154 yıllık, +%35 çeyreklik). Çekirdek içinde: CED (iletişim, kurumsal, veri merkezi) 127,3 (+%202; yaklaşık yarısı modül/AOC/bağlantı, yarısı raf/anahtar/hızlandırıcı), otomotiv-sanayi-A&D 35,5 (+%76), mobil-IoT-tüketici 49,5 (+%133; tek büyük tüketici müşteri 42,7). Segment toplamı 212,3 = çekirdek; TPD bunların dışında. (Not: bir özet CED'i toplam gelirin %43'ü sandı; yanlış, payda çekirdek.)
- **Birleşik CED payı (kendi hesabımız):** çekirdek CED 127,3 + TPD'nin %80+'ı (≈69) ≈ 196 mn $ ≈ toplamın ~%66'sı; CEO'nun anlaşma sırasındaki ">%60" sözüyle uyumlu. Yalnız AI veri merkezi payı ayrı verilmedi (veri yok).
- **TPD seyri (carve-out + 10-Q; kendi hesabımız):** 1Ç26 69,3 → 2Ç26 83,7 → 3Ç26 86,3 (+%3). 3Ç25 ≈ 51,7 (+%67 yıllık, yönetim). 1Ç26 brüt marj %77 (amortisman öncesi). 12 ayda 300 mn $ ve ~%70 brüt marj vaadine karşı 3Ç yıllıklandırılmış 345 mn $: vaat aşıldı.
- **Çekirdek brüt marj (ima):** birleşik non-GAAP %70,7, TPD %77 varsayımıyla çekirdek ≈ %68 (2Ç26 çekirdek non-GAAP %67,1). Çekirdekte marj yatay-yukarı, TPD karışımdan geliyor. Varsayım: TPD marjı SiTime'ın muhasebesinde 1Ç26 carve-out marjıyla aynı (Renesas'a ödenen geçiş maliyetleri 18,2 mn $ cost of revenue).
- **GAAP–non-GAAP farkı (3Ç26, mn $):** 125,9 = edinilen maddi olmayan varlık itfası 61,8 + hisse bazlı ödeme 35,0 + satın alma maliyeti 21,3 + finansman maliyeti itfası 4,8 + stok yeniden değerleme 3,0. Hisse bazlı ödeme gelirin %11,7'si (3Ç25'te %33); bunu gerçek maliyet sayınca non-GAAP faaliyet kârı 129,5 → ~94,5 (%31,6). Satın alma maliyeti "tek seferlik" ama entegrasyon boyunca sürecek (yönetim 2027 gider artışı bekliyor).
- **Kazanç kalitesi (kalite.py):** son 4 çeyrek işletme nakdi/net kâr 3,39 (iyi), 8 çeyrek −3,7 (net kâr 8Ç toplamı ≈ sıfır, anlamsız); 3Ç26 tek çeyrek işletme nakdi < kâr (−6,6 vs 4,4; iki üst üste değil, 2Ç 39,8 vs 18,2). Serbest nakit −16,7 mn $, SBC sonrası −51,8. Tahakkuk oranı −0,02. Piotroski F 6. Altman Z (piyasa, bölünme ayarlı fiyat 417,69) 5,30; defter 3,05. Beneish M +1,81 (eşik −1,78): bileşenler DSRI 3,72, AQI 4,38, SGI 2,43, LVGI 3,33; hepsi satın alma muhasebesinin mekanik etkisi (alacak, şerefiye/itfa, 1,35 mr $ konvertibl), manipülasyon işareti saymıyorum; 4Ç'de pro forma tabloyla yeniden hesaplanacak.
- **Alacak ve nakit:** AR 88,7 → 202,9; bunun 69,8'i Renesas'tan (geçiş hizmetleri) → Renesas hariç AR 133,1 ≈ 41 gün (2Ç: 51 gün). DSO 61 gün (yönetim: TPD tahsilatı, ilk haftalarda geldi, bizim teyidimiz yok). İşletme nakdi eksi çıkması bu alacağa bağlı; 4Ç'de dönmezse kırmızı bayrak.
- **Stok:** 111,4 mn $ (2Ç 103,9); TPD yalnız ~5 mn $ stokla geldi (fabless, ham madde/WIP hariç). Stok günü 70 (TPD maliyeti paydaya girdiği için 2Ç ile kıyaslanamaz). Stok değer düşüşü 2025: 6,6 mn $ (2024: 4,4).
- **Borç ve likidite:** 1,35 mr $ %0 faizli konvertibl, vade 15.06.2031, dönüşüm fiyatı ~1.040 $ (bölünme sonrası ~347 $; fiyat 139 → çok uzak), sınırlı çağrı üst fiyatı 1.734 $. Nakit 324,4, kısa vadeli yatırım 0 (12.2025: 791,6). 200 mn $ kullanılmamış revolver; kaldıraç sözleşmesi ≤4,5x (2Ç27'de 3,5x'e iniyor). Net borç ≈ 1,03 mr $; 4Ç rehberiyle yıllık non-GAAP faaliyet kârı ~614 mn $ → net borç/FAVÖK ~1,7x.
- **Bağlayıcı taban:** iptal edilemez satın alma taahhüdü 62,9 mn $ (2026 kalanı 20,6; 2027 25,2); wafer için ayrı tutar yok. Bağlayıcı sipariş rakamı yönetimden gelmedi.
- **Müşteri yoğunlaşması:** ilk 3 dağıtıcı 3Ç'de gelirin %53'ü (3Ç25: %58); ilk 10 son müşteri %56 (%65). 10-K FY25: Arrow %26, Pernas %25 (2024: 19/24); en büyük son müşteri (Apple, "inanıyoruz") ~%17 (2024 %22). TPD: WT Microelectronics %51, Macnica %18, Avnet %13 (2Ç26) → TPD'nin tek dağıtıcısı birleşik gelirin ~%15'i. 3Ç'de tek büyük tüketici müşteri %14,3 (42,7 mn $); 10-Q Apple'ı adıyla sıralıyor, asgari alım yükümlülüğü yok.
- **Görüşme (3Ç26) cevapsız/geçiştirilen soru (§7-4):** 16 sorudan 3 cevapsız/geçiştirme (birikmiş sipariş rakamı ve teslim süresi, "2-5x" tabanı ve bağlayıcı payı, Morgan Stanley'nin ilk sorusu hat düştüğü için), 5 kısmi (wafer miktarı, çapraz satış rakamı, tek tek müşteri/pazar bölüşümü, XPU-merchant ayrımı, 800G payı belirsiz). Cevapsız+kısmi 8/16.
- **Rehber 4Ç26:** gelir 331-341 mn $ (orta nokta +%12,5), non-GAAP brüt marj %70±1, gider yatay, non-GAAP EPS ~4,76 (eski hisse; yeni hisseyle ~1,59). 3Ç gerçekleşmesi rehber üstü (293 konsensüs, 285-295 rehber).

## Dış görüşler: boğa (varsayım → teyit) | ayı (varsayım → teyit)
- **Boğa:** (a) Optik (CPO/NPO/pluggable) zamanlama içeriğini 2-5x artırır, tasarım kazanımları 4 mr $'lık çip üreticisi hunisinde (Futurum 3Ç notu: yönetim "2027'de az, 2028-29'da çoğu" diyor) → ✓ yönetim sözü, teyit 2028'e kayıyor. (b) Çapraz satış: TPD saatleri + SiTime osilatörü (convequity 09.12: saat seçimi osilatör satışını 12-18 ay sonrasına taşır; anlaşma temmuzda kapandı → etki Tem.2027-Oca.2028) → ✓ mantık, rakam yok. (c) Brüt marj %70 ve kâr gücü → ✓ rakamla (Q4 non-GAAP EPS 4,76).
- **Ayı:** (a) Değerleme (P/E GAAP 400+, non-GAAP ~22x 4Ç yıllıklandırılmış EPS'e) → bizim hesap: fiyat 139,23, ileri EPS 6,05 (AV FY27) → ~23x; Seaport 141,67, Needham 200, UBS 217. (b) Wafer kısıtı gelir tavanı → ✓ yönetim doğruluyor, TPD +%3. (c) İçeriden satış: 6 ayda 0 alım, CEO 72 bin eski hisse (~50 mn $), MegaChips 400 bin eski hisse (~312 mn $); rutin ağırlıklı ama alım yok. (d) Fiyat: tepeden (300,49) %54 düşüş, 50 günlük 154,9 ve 200 günlük 184,2'nin altında (closes.csv, bizim hesap); PrimeTrading (32 bin takipçi) 21 günlük yapı SHORT taramasında SITM'yi 11.12 ve 15.12'de listeledi.
- **Kurum hedefleri (bölünme sonrası, DefenseWorld/Quiver):** Rosenblatt 300 (Al), Barclays 283 (Ağırlık artır; 3'e bölme ayarı, HyungsokAhn "kesinti değil" dedi), Morgan Stanley ~243, UBS ~217, Needham 200, Seaport 141,67, ortalama 241,44. Ekim sonunda fiyat 462,72 (eski hisse) idi; hedefler fiyatın ~%70 üstünde, ama hedeflerin yaşı 5-6 hafta.
- **X (10 arama, `--tweet`, `--yanit`):** $SITM konuşması çok ince (168 saatte 5+ beğeni alan yalnız 7 tweet, "boğa" ve "ayı" aramaları sıfır sonuç). AuditTheHerd (7,9 bin takipçi, 52 beğeni): "en büyük pozisyonum", "6-12 ayda küçük adımlarla al, daha ucuzlayabilir" (yanıt). KairosPraxis (6,4 bin, 17): küçük pozisyon; A&D geliri çeyrekte 35 mn $ (10-Q ile uyuşuyor), savunmada FEIM/MPTI rakibi; "MEMS uzun vadede daha gürültülü, aşırı koşullarda zayıf" (kendi tahmini). convequity (11,5 bin): tedarik ve çapraz satış çerçevesi. Renesas tarafı (OptionKing 15.12): Renesas 111,2 mlr ¥ dijital güç kapasitesi yatırımı; zamanlama wafer'ıyla ilgisi doğrulanamadı. Opsiyon akışı, açığa satış: $SITM'ye özgü akış tweet'i yok (veri yok).

## Rakip kıyası ve değerleme bandı
| Ölçü | SITM | Eşdeğer mi? |
|---|---|---|
| 3Ç26 non-GAAP brüt marj | %70,7 | Kıyas tablosu 2. oturumda (CRDO/ALAB/MRVL); TPD katkısı ve satın alma karışımı nedeniyle önceki çeyrekle kıyaslanamaz, çekirdek %67-68 ile kıyaslanmalı |
| Gelir büyümesi | +%257 yıllık | Hayır: satın alma dahil; çekirdek +%154 |
- Değerleme bandı (`veri/degerleme_bandi.csv`, 12.12): pahalı 169 / ucuz 101; fiyat 139,23 bant içinde. Ayı senaryosu (aşağıda) bandın altına inmiyor.

## Oturumlar
**16.12.2026 · oturum 1 · Rakamlar ve risk** · kaynak 23 web/SEC + 10 X araması, 6 tam metin, 2 yanıt dizisi · 
Yeni: (1) Satın alma hariç büyüme: çekirdek 212,4 mn $ (+%154 yıllık), TPD 3Ç'de çeyrek bazda yalnız +%3 (83,7 → 86,3) çünkü wafer kısıtlı; (2) GAAP–non-GAAP farkı 125,9 mn $ (GAAP net 4,4 vs non-GAAP 130,3), SBC sonrası faaliyet marjı ~%31,6; (3) birleşik CED payı ~%66, ilk 10 müşteri %65 → %56'ya indi ama tek Apple %14 ve TPD dağıtıcı WT %15 yoğunluk bırakıyor.
Önceki görüşle fark: tez olasılığı 60 kalıyor. Artı: rehber 4Ç +%12,5, çekirdek marj yükseliyor, yoğunlaşma azalıyor, borç tehlikesi yok (vade 2031, net borç/FAVÖK ~1,7x). Eksi: TPD yavaşlaması, 69,8 mn $ Renesas alacağı, GAAP kârı sıfıra yakın, cevapsız/kısmi soru 8/16.
Tez etkisi önerisi: **0** (aralık ±3 içinde; gerekçe: wafer kısıtı ve Renesas entegrasyonu zaten 04 §4 tezinde sayıldı, yeni olan TPD +%3 hesabı bizim türetmemiz ve yönetimin 1Ç'de kısıtın hafifleyeceği sözüyle test edilecek. Çifte sayım yok.)
Açık sorular → yarın: özet kartında.

## Tez, "yanıldım" kriterleri, olasılık (olgunlaşınca)
Oturum 3'te yazılır. Mevcut: `04 §4` (wafer kısıtı 2027 boyunca; veri merkezi geliri +%202; borç vadesi 2031; yanıldım: Renesas entegrasyon sorunu, kısıtın erken çözülüp fiyat düşmesi). Bu oturumdan önerilen ek ölçüler: TPD geliri 4Ç'de ≥ 90 mn $ (birleşik raporlama olsa da yönetim ayırırsa), 1Ç27'de Renesas alacağı < 30 mn $ ve işletme nakdi > 0, çekirdek non-GAAP marj ≥ %67, ilk 3 dağıtıcı payı ≤ %55.

### Aşağı yön kartı (§5; 3Ç26 serbest nakit −16,7 mn $)
1. **Pist:** (nakit 324 + kullanılabilir revolver 200) / aylık yakım 5,6 = ~94 ay; yakım tek çeyreklik alacak zamanlaması, 4Ç rehberiyle (non-GAAP faaliyet kârı ~154 mn $/çeyrek) yakım yok. Pist 18 ayın çok üstünde → "finansman riski" satırı gerekmez.
2. **Yeniden finansman:** konvertibl 15.06.2031, %0; dönüşüm ~347 $ (bölünme sonrası) → hisse 2,5 katı olmadıkça nakitle ödenir (1,35 mr $; 2027-30 serbest nakit ve 324 mn $ nakitle karşılanabilir; kaldıraç sözleşmesi 2Ç27'de 3,5x'e iniyor). Vade 18 ay içinde değil; 2030 H2'de yeniden finansman yolu belirsiz.
3. **Ayı senaryosunda hisse başı değer (kendi hesabımız, varsayımlı):** 2027 non-GAAP EPS 4,50 (konsensüs 6,05; wafer kısıtı 2027 sonuna uzar, Apple payı küçülür, TPD yatay) × 18 çarpan = ~81 $ (−%42). Seyrelme: konvertibl dönüşmez, yeni hisse ihracı gerekmez; mevcut hisse sayısı Renesas payı dahil ~90,6 mn; hisse bazlı ödeme çeyrekte 35 mn $ (gelirin %11,7'si).
4. **Sözleşmeli taban:** bağlayıcı alım taahhüdü 62,9 mn $ (gider tarafı); bağlayıcı gelir tabanı rakamı yok ("istisnai görünürlük" sözü). Manşet birikmiş sipariş açıklanmıyor; tavan: 4Ç rehberi 336 mn $ × 4 = 1,34 mr $ yıllık hız.

### Ön ölüm (tez kartı oturum 3'e taslak; §14-3)
- **12 ayda yarıya indi, 3 neden:** (1) Wafer kısıtı 2027'ye uzar ve TPD geliri yatay kalır; Renesas geçiş dönemi uzar → erken işaret: 1Ç27 TPD geliri < 90 mn $ ya da yönetim TPD'yi ayrı vermeyi bırakır; Renesas alacağı ≥70 mn $'da kalır (SITM-2, SITM-3). (2) AI optik içerik çarpanı 2028'e kayar, hiper ölçekli capex yavaşlar, çarpan 24x → 15x → erken işaret: ilk 3 dağıtıcı payı artar, CED çeyreklik büyüme <%10, "2-5x" sözü sayısallaşmaz (SITM-5). (3) Apple/dağıtıcı yoğunlaşması: tek tüketici müşteri 4Ç'de 42,7 mn $'dan belirgin düşer (SITM-4).
- **12 ayda iki katına çıktı, neden:** wafer kısıtı 1Ç'de çözülür, TPD 100+ mn $, çapraz satış çalışır, FY27 EPS 8+ ve çarpan 28x (kendi tahminimiz, düşük olasılık).

### Aşağı yön / yoğunlaşma dışı kalan açık işler (oturum 2-3): kıyas eşdeğerliği tablosu (§14-5), parça toplamı (§14-6; SITM'de tek segment yok, atlanır gerekçesiyle), açığa satış okuması (§14-4: veri yok).
