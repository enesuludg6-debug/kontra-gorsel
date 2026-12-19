# PERFORMANS (kesin kural 14) — hangi tweet işe yarıyor

Her gün 09:05'te önceki günün tweetleri eklenir (Buffer get_post includeMetrics). Her Pazar 21:30 haftalık rapor.
Türler: VADELI, 13F, BILANCO-RAKAM, BILANCO-ANALIZ, BILANCO-ONIZLEME, ANALIST, SONDAKIKA, BAGLAM-GORUS, KAPANIS, TAKVIM, EGITICI, ENES-ISTEGI.

| Tarih | Saat | Tür | Konu | Düzen | Buffer id | Görüntülenme | Beğeni | Yanıt | Repost | Etkileşim % |
|---|---|---|---|---|---|---|---|---|---|---|
| 17.11 | 09:06 | VADELI | vadeli | isi | 6afbeed43e42cd001e578f96 | | | | | |
| 17.11 | 09:38 | 13F | Berkshire | bento | 6afbf65c3e42cd001e5a104c | | | | | |
| 17.11 | 10:13 | 13F | Ackman | uclu | 6afbfe90c6d951405b4cb992 | | | | | |
| 17.11 | 10:48 | 13F | Druckenmiller | dortlu | 6afc06ae81189bfde7f5c68c | | | | | |
| 17.11 | 11:13 | 13F | Tepper | ilerleme | 6afc0c91e445e0ec2b8b98f2 | | | | | |
| 17.11 | 11:41 | 13F | Soros | editoryal | 6afc132e99aa510fba465599 | | | | | |
| 17.11 | 12:14 | BAGLAM-GORUS (ENES-ISTEGI) | Nasdaq düşüş analizi | siralama | 6afc1ae2f94854b5e25e0f96 | | | | | |
| 17.11 | 12:22 | BILANCO-ONIZLEME (ENES-ISTEGI) | NVDA önizleme | bento | 6afc1c6d64f1073d81d26e1d | | | | | |
| 17.11 | 12:48 | 13F | Third Point | dortlu | 6afc22f305a7e8ecf8518a48 | | | | | |
| 17.11 | 13:16 | TAKVIM | key levels + başlıklar | takvim | 6afc2993ec24b44737d789b8 | | | | | |
| 17.11 | 14:07 | BILANCO-RAKAM | HD 3. çeyrek | uclu | 6afc3572681dcb15ba481a1e | | | | | |
| 17.11 | 14:16 | BAGLAM-GORUS (ENES-ISTEGI) | NVDA ihracat komitesi | editoryal | 6afc377e7e5c00d2a8e2106f | | | | | |
| 17.11 | 14:25 | BILANCO-ANALIZ | HD analiz | ilerleme | 6afc398a7eae93f519187b15 | | | | | |
| 17.11 | 14:44 | BILANCO-RAKAM | DIS 4. çeyrek | uclu | 6afc3e059d7d4c6b78587178 | | | | | |
| 17.11 | 15:01 | BILANCO-ANALIZ | DIS analiz | dortlu | 6afc4216b9fb95e12d03db93 | | | | | |
| 17.11 | 15:21 | VADELI | öğlen vadeli | isi | 6afc46d2bea63ad8bdd00a08 | | | | | |

## Haftalık raporlar
(Pazar 21:30'da eklenir: türe göre ortalama, en iyi/en kötü 5, saat dilimi, düzen, önerilen karışım.)
| 17.11 | 16:31 | MAKRO-SONUC | Ekim perakende satislari | editoryal | 6afc5731686bdd2a3c12d718 |

### KARIŞIM ÖNERİSİ #1 (17.11 17:20, Enes isteğiyle erken; veri 15.11-17.11 09:00, ölçülen 124 tweet; Buffer metrikleri ~24 saat gecikmeli; GÜVEN DÜŞÜK)
Bulgular: ortalama görüntülenme ~480, tweet türleri arasında fark küçük; en yüksekler görüş/duruş içerenler (YTD paylaşımı 3290, RKLB grafik görüşü 1475, NBIS 1466, "tepeden almanızı" 1225, portföy güncellemesi 1223). Düz haber/bilanço medyanı ~340-370. 13F (ER %1,4) ve eğitici (ER %1,2) en düşük etkileşim. 16.11'de 78 tweet atıldı: adet arttıkça tweet başı görüntülenme artmadı. Saat (TSİ, ort. görüntülenme): 09-12 350, 12-15 633, 15-18 470, 18-21 385 (en kalabalık 36 tweet, en düşük), 21-24 602, 00-03 530.
Önerilen günlük karışım (toplam 12-15):
| Tür | Günlük | En iyi dilim |
|---|---|---|
| Görüşlü hisse/tema analizi (bağlam + görüş, kural 25) | 4-5 | 12-15, 21-24 |
| Bilanço (büyük isimlerde rakam + 15 dk sonra yorumlu analiz) | 2-4 (bilanço günü) | açıklama anı |
| Son dakika (2 kaynak + yorum) | 1-2 | anında |
| Piyasa: sabah vadeli + key levels + kapanış | 3 | 09, 10:30, 00:05 |
| Makro veri (tek yorumlu tweet) | veri günü 1 | açıklama anı |
| Analist notu (yorumlu) | 0-1 | 12-15 |
| 13F (sezonda) | en çok 2 | 12-15 / 21-24 |
| Eğitici | haftada 3 (alt sınır), ölçülecek | 21-24 |
- 18-21 dilimini seyrelt (en çok 2). Durum: ÖNERİ, Enes "onay" yazınca DURUM.md "İçerik karışımı" ve skill'e işlenir.
- Sonraki öneri: 3 hafta sonra (periyot.py; ~08.12, ilk Pazar raporu 13.12).
| 17.11 | 17:36 | MAKRO-YORUM | Perakende yorum (kural 25) | uclu | 6afc666ed41d8612acc8a60e |
| 17.11 | 19:32 | 13F | 13F Greenlight Einhorn | dortlu | 6afc8184104bf3e624906e5f |
| 17.11 | 21:07 | BAGLAM-GORUS | NVDA bilanco oncesi satis | ilerleme | 6afc97e032ea84693c3376ba |
| 17.11 | 22:16 | YARIN-NE-VAR | TGT, FOMC tutanaklari, PANW | takvim | 6afca8229c73f3089bb12fe8 |
| 17.11 | 22:41 | EGITICI | Ileri F/K nasil okunur | editoryal | 6afcadf6ad43efddcc54c27a |
| 17.11 | 23:06 | BAGLAM-GORUS | TSM iki gunde yuzde 10 | cizgi | 6afcb3cf7847359f57adbac4 |
| 17.11 | 23:19 | EGITICI | VIX nasil okunur | uclu | 6afcb6d57338fb226f833d32 |
| 18.11 | 00:06 | KAPANIS | 17.11 kapanis | isi | 6afcc1cf9b0477630c937e20 |
| 18.11 | 00:23 | BILANCO-RAKAM | NVDA 3. ceyrek | uclu | 6afcc5b9fa88ce86dcb0cb94 |
| 18.11 | 00:25 | BILANCO-RAKAM | NVDA 3. ceyrek tam format (Enes) | uclu | 6afcc632bbe886f1b5140175 |
| 18.11 | 00:41 | BILANCO-ANALIZ | NVDA 3. ceyrek analiz | ilerleme | 6afcca0949939c25efa18bb2 |
| 18.11 | 01:08 | DETAY | NVDA taahhutler | grafik2 | 6afcd043536cf08383ca8135 |
| 18.11 | 01:31 | OPSIYON | TGT ve PANW bilanco oncesi opsiyon beklenen hareket | editoryal | 6afcd5d48e2194ed032b0fb1 |
| 18.11 | 11:02 | KEY-LEVELS | Gunun basliklari 18.11: NVDA sonrasi vadeliler, TGT, FOMC, PANW, WMT | takvim | 6afd5b93739d5342ff13f3ef |
| 18.11 | 11:17 | 13F | 13F Coatue Q3 2026: MSFT +%120, CRM yeni, META +1,99 Mn, SHOP/V/ICE yeni | dortlu | 6afd5f0e45783105f4378a2f |
| 18.11 | 11:42 | BILANCO-ANALIZ | Cagri NVDA 1/2: GPU kira fiyatlari (Hopper 2x, B300 +%60, token -%60) | uclu | 6afd64f0805b2f3bff40e508 |
| 18.11 | 11:43 | BILANCO-ANALIZ | Cagri NVDA 2/2: yonetim kurulu Jensen geri donmuyor, CEO takvimi yok, %75 rehber | editoryal | 6afd652c45783105f439a82c |
| 18.11 | 12:07 | 13F | 13F Tiger Global Q3 2026: CBRS +%48, INTC +%30, NVDA +%7, DHR +%178; TSM -%36, META -%20 | siralama | 6afd6ad3d015b337f13f0f87 |
| 18.11 | 12:41 | EGITICI | 13F nasil okunur: 45 gun gecikme, kapsam, baglam | zaman | 6afd72da085e629e46f362eb |
| 18.11 | 13:12 | BAGLAM-GORUS | Nvidia sonrasi acilis oncesi: neocloud NBIS IREN CRWV +%6-8, AMD +%3 | isi | 6afd79f3e4de71c5c6d9b5c8 |
| 18.11 | 13:57 | 13F | 13F Baupost Q3 2026: HONA ve SITE yeni, AXTA 2 kat, CME ekleme, GOOG azaltma, 4 cikis | dortlu | 6afd8483f4526871ade0df85 |
| 18.11 | 14:37 | BILANCO-RAKAM | TGT 3. ceyrek rakam | uclu | 6afd8de467b44b742a4f425d |
| 18.11 | 14:47 | BILANCO-ANALIZ | TGT 3. ceyrek analiz (kural 45) + kural 21 duzeltme | editoryal | 6afd904667b44b742a50348c |
| 18.11 | 15:01 | BILANCO-DETAY | TGT kategoriler | ilerleme | 6afd93b567b44b742a51bb38 |
| 18.11 | 15:02 | BILANCO-DETAY | TGT guzellik / Beauty Studio | zaman | 6afd93f103c6b6e75e05a645 |
| 18.11 | 15:41 | BILANCO-GORUS | LOW 3. ceyrek | uclu | 6afd9d1467b44b742a562442 |
| 18.11 | 15:42 | ANALIST | NVDA bilanco sonrasi analist hedefleri | editoryal | 6afd9d4767b44b742a563ffd |
| 18.11 | 16:42 | BILANCO-GORUS | TJX 3. ceyrek | ilerleme | 6afdab3ab1824861ddb9bc98 |
| 18.11 | 16:58 | 13F | 13F Himalaya Li Lu Q3 | dortlu | 6afdaf05b24db460bb0445cc |
| 18.11 | 18:08 | UZUN-GORUS | Yapay zeka stres testi: deger dar alanlara kayiyor (Enes metninden) | uclu | 6afdbf70b3f8322ac7454d4d |
| 18.11 | 18:26 | PIYASA | Nasdaq acilis: cipler yukari, yazilim/perakende asagi | editoryal | 6afdc3b06a70d040da0077e4 |
| 18.11 | 18:27 | PORTFOY | RKLB 100. Electron + siparis defteri | zaman | 6afdc3db0a7aa6dca2c72948 |
| 18.11 | 18:46 | BEKLENEN-HAREKET | NVDA opsiyon 8,5 vs gercek ~-1 | ilerleme | 6afdc85cb3f8322ac7492dc0 |
| 18.11 | 19:23 | ENES | Bellek geri alim + sermaye rekabeti (Enes metni) | uclu | 6afdd0f9b35a3030f043de24 |
| 18.11 | 19:36 | PORTFOY | AXON RBC konferansi + Q3 yazilim | editoryal | 6afdd415b35a3030f0453b15 |
| 18.11 | 21:28 | ENES-TEKNIK | RKLB SMC teknik analiz (Enes gorselleri, zamanli 21:28) | enes-grafik | 6afdd9107f787ce2b19347c4 |
| 18.11 | 20:08 | ENES-TEKNIK | VRT SMC teknik analiz (Enes gorselleri) | enes-grafik | 6afddb974a03ad131e7dd5ee |
| 18.11 | 20:15 | ENES-TEKNIK | CBRS SMC/ICT teknik analiz (Enes gorselleri) | enes-grafik | 6afddd3e4b233b0b898aab73 |
| 18.11 | 20:33 | BILANCO-ONIZLEME | PANW 1. ceyrek onizleme | uclu | 6afde163ba7cb28cce133902 |
| 18.11 | 20:51 | 13F | Lone Pine Q3 teknoloji hamleleri | dortlu | 6afde59ea11f24337a0f73c8 |
| 18.11 | 21:16 | BILANCO-ONIZLEME | Everpure 3. ceyrek onizleme + opsiyon | editoryal | 6afdeb88144d89f0a5b5ff42 |
| 18.11 | 22:10 | MAKRO | FOMC ekim tutanaklari | zaman | 6afdf820badbce99d00612fa |
| 18.11 | 22:13 | SON-DAKIKA | AAOI 550 Mn ATM hisse satisi | uclu | 6afdf8d37d64a85c92a34bf9 |
| 18.11 | 22:27 | SON-DAKIKA | SpaceX 40 Mr bilanco disi cip finansmani | spotlight | 6afdfc1df83633dc1bab10a6 |
| 18.11 | 22:51 | SON-DAKIKA | Cip rotasyonu AVGO AMD vs NVDA | editoryal | 6afe01c950f5b9552ad175a3 |
| 18.11 | 23:07 | BEKLENTI | PANW konsensus beklentisi | beklenti | 6afe057a750db4a2bff35f26 |
| 18.11 | 23:16 | BEKLENTI | Everpure konsensus beklentisi | beklenti | 6afe07951173b0b5f0e15539 |
| 18.11 | 23:38 | PORTFOY | CBRS analist hedef kesintileri ve dusus | uclu | 6afe0cb8f5888642f69cd6b3 |
| 19.11 | 00:11 | BILANCO-RAKAM | PANW Q1 FY27 rakam | uclu | 6afe14876fadb4be7117d535 |
| 19.11 | 00:12 | BILANCO-RAKAM | Everpure Q3 FY27 rakam | uclu | 6afe14c7a8bd8e4ffd19e8e7 |
| 19.11 | 00:23 | BILANCO-ANALIZ | PANW Q1 FY27 analiz | editoryal | 6afe17300d8c064ce4d8c374 |
| 19.11 | 00:38 | BILANCO-DETAY | PANW hisse sayisi 709->838 Mn (+%18), FY27 844-847 Mn | spotlight | 6afe1ac149e7044385b1ee05 |
| 19.11 | 00:38 | BILANCO-DETAY | PANW gelir kirilimi urun 595 Mn +%37, abonelik 2,85 Mr +%40, %83 | cam | 6afe1ac461993df3280862d4 |
| 19.11 | 00:38 | BILANCO-DETAY | PANW nakit OCF 1,93 vs 1,77 Mr, FCF 1,94 Mr %56,2, yil hedef %38 | terminal | 6afe1ac661993df328086411 |
| 19.11 | 00:38 | BILANCO-DETAY | PANW GAAP 96 Mn vs duz 1,06 Mr faaliyet, HBK 0,57 vs 1,05 | split | 6afe1ac94cec3cf024f1225d |
| 19.11 | 00:38 | BILANCO-DETAY | PANW NGS ARR 9,10->9,73, Q2 10,20-10,22, FY 11,475-11,525 (onceki 11,075-11,175) | zaman | 6afe1acbaff6b481b2ae1947 |
| 19.11 | 00:42 | BILANCO-ANALIZ | Everpure Q3 FY27 analiz | uclu | 6afe1bc70801c920897af721 |
| 19.11 | 01:18 | detay | P: RPO ve ertelenmiş gelir | uclu | 6afe2420c462756e9e21fa0d |
| 19.11 | 01:22 | detay | P: Serbest nakit ve geri alım | zaman | 6afe2423a588bd66879e5ee6 |
| 19.11 | 01:26 | detay | P: Ürün marjı düşüşü | spotlight | 6afe2424c69bd1cb888755fc |
| 19.11 | 01:30 | detay | P: Rehber ve büyüme | grafik2 | 6afe242401ba7c5e7917c41b |
| 19.11 | 01:34 | detay | P: Yapay zekâ kazanımları | editoryal | 6afe2425ebd4409dc9fcb37e |
| 19.11 | 01:52 | son-dakika | NVDA: Huang dönmüyor, çalışan toplantısı | zaman | 6afe29b101ba7c5e7919d7b0 |
| 19.11 | 11:01 | baslik | Günün başlıkları: vadeli; WMT; INTU; PANW | takvim | 6afeacef7dcd23a28ea92fa2 |
| 19.11 | 11:26 | yapay-zeka | GOOGL: Gemini 4 Neon | uclu | 6afeb2b7fba2406b99ae654d |
| 19.11 | 11:42 | cagri | PANW çağrı: acil durum bütçeleri | split | 6afeb6746d068c1c9d6701b6 |
| 19.11 | 11:50 | cagri | PANW çağrı: ajan trafiği ücretlendirme 6-9 ay | spotlight | 6afeb6776d068c1c9d6703b1 |
| 19.11 | 11:56 | cagri | PANW çağrı: Applied Compute 1 Mr ARR hedefi | editoryal | 6afeb6786d068c1c9d670415 |
| 19.11 | 12:02 | cagri | PANW çağrı: segment büyümesi ve 170 platform geçişi | terminal | 6afeb6792276cdcb15da1482 |
| 19.11 | 14:30 | 13f | 13F Viking Global: TSLA TSM GOOGL META | dortlu | 6afeb8c44a35072d027c8425 |
| 19.11 | 12:02 | beklenti | BABA bilanço beklentisi | beklenti | 6afebb054ad8a97b3a2d1698 |
| 19.11 | 12:12 | cagri | P çağrı: hyperscaler marjı %75-85 | spotlight | 6afebd8073dee41859366c49 |
| 19.11 | 12:20 | cagri | P çağrı: NAND maliyeti yüksek kalacak | split | 6afebd834ad8a97b3a2e5ccd |
| 19.11 | 12:26 | cagri | P çağrı: rehber 3. kez yükseldi; 2. hyperscaler gelecek yıl; FY28 | zaman | 6afebd8373dee41859366cf1 |
| 19.11 | 12:36 | haber | AMD: Taalas alımı tamamlandı | uclu | 6afec330bad67efd5adc1ba8 |
| 19.11 | 13:01 | 13f | 13F Bridgewater: NVDA QCOM MU SNDK | terminal | 6afec8eea51c94c1af71f097 |
| 19.11 | 13:16 | bilanco-rakam | BABA mali 2027 Q2 rakamları | uclu | 6afecc95ec3834f154504283 |
| 19.11 | 13:38 | portfoy | RKLB: Neutron fiyat 70 Mn; 16 görev | editoryal | 6afed1b6ffd0192517a92bde |
| 19.11 | 13:47 | bilanco-analiz | BABA Eylül 2026 çeyreği analiz | spotlight | 6afed3a8528b203593ecc2bc |
| 19.11 | 14:01 | beklenti | WMT bilanço beklentisi | beklenti | 6afed6f67c25de751c34e374 |
| 19.11 | 14:11 | detay | BABA detay: bulut kalitesi (dış +%64; tekrarlayan +%67) | uclu | 6afed95e7fc65314b9ec2d45 |
| 19.11 | 14:19 | detay | BABA detay: e-ticaret ve hızlı teslimat | split | 6afed961ec3834f154558ede |
| 19.11 | 14:25 | detay | BABA detay: kasa geri alım temettü | zaman | 6afed9627fc65314b9ec2f41 |
| 19.11 | 14:38 | 13f | 13F Baillie Gifford: LRCX KLAC ARM SPCX | terminal | 6afedfb4f365ba93c5823ad7 |
| 19.11 | 15:07 | bilanco-rakam | WMT Ekim 2026 çeyreği rakamları | uclu | 6afee66f2938086e1d4d8e9a |
| 19.11 | 15:17 | bilanco-analiz | WMT Ekim 2026 çeyreği analiz (makro) | editoryal | 6afee8d0fcd8732ff211a6d0 |
| 19.11 | 15:32 | detay | WMT detay: ilaç fiyat düzenlemesi ve GLP-1 | split | 6afeec462b33bbf880bb151f |
| 19.11 | 15:38 | detay | WMT detay: düzeltilmiş faaliyet kârı temposu 17;4 -> 5;5 | spotlight | 6afeec482d4643e56c937866 |
| 19.11 | 15:44 | detay | WMT detay: üyelik +%17 ve 120 $ paket | zaman | 6afeec495eafbd656fdd9b20 |
| 19.11 | 15:48 | son-dakika | PANW ön piyasa +%9; siber güvenlik rallisi | uclu | 6afef012d541877eb93a6454 |
| 19.11 | 17:40 | 13f | 13F ARK: NVDA SPCX TSLA | editoryal | 6afef7cb03dff68ab45a60ae |
| 19.11 | 16:41 | cagri | BABA çağrı: yerli çip ana motor | split | 6afefca3b3b455c2f570013f |
| 19.11 | 16:52 | cagri | BABA çağrı: nakit takvimi 2028 2. yarı | zaman | 6afefca503dff68ab45c3e12 |
| 19.11 | 17:07 | vadeli | Açılış öncesi vadeliler; 10 yıllık %5; Fed tutanakları | isi | 6aff02b2abf4ba608b78c9d5 |
| 19.11 | 17:46 | beklenen | PANW P BABA WMT opsiyon vs gercek tek tweet | dortlu | 6aff0bd8b3b455c2f5783672 |
| 19.11 | 18:12 | makro | İşsizlik 203 bin; Philly Fed 6;3 | uclu | 6aff11e15187bf7d546ee6ae |
| 19.11 | 18:36 | haber | Çip toparlanması MU AVGO AMD | editoryal | 6aff178ccfb6abb6944d8e38 |
| 19.11 | 19:01 | cagri | WMT Sparky sepet +40% | spotlight | 6aff1d60f996b44ffbc4e7b1 |
| 19.11 | 19:12 | cagri | WMT tüketici istikrarlı ve dayanıklı | zaman | 6aff1d6270751782c0cfa052 |
| 19.11 | 20:31 | son-dakika | Gün ortası sert dönüş; Nasdaq -1;5 Dow -2 | isi | 6aff328195650eb4b8b88df2 |
| 19.11 | 21:06 | 13f | Point72 MSFT NVDA artırdı AMD TSMC azalttı | uclu | 6aff3ab7ed6071e709915556 |
| 19.11 | 21:46 | son-dakika | AMD Hunterbrook açığa satış -9 | spotlight | 6aff440fd9396e656819f13a |
| 19.11 | 21:58 | son-dakika | Anthropic halka arz + 2;5 Tr silinen değer (ENES İSTEĞİ) | editoryal | 6aff46e0182c0ff41176a9c5 |
| 19.11 | 22:16 | son-dakika | AMD Hunterbrook yanıtı (takip) | zaman | 6aff4af8ff0f4be226851b65 |
| 19.11 | 23:06 | 13f | Renaissance NVDA -99;7 MU en büyük | uclu | 6aff56b7afe79203125be4a2 |
| 19.11 | 23:29 | teknik | NDX günlük teknik analiz (ENES İSTEĞİ; Enes'in TradingView görüntüleri) | ekran | 6aff5c31c233673006c1a233 |
| 20.11 | 00:06 | beklenti | KEYS bilanço beklentisi | beklenti | 6aff64ecd606779a4df98c43 |
| 20.11 | 00:12 | kapanis | Kapanış: Nasdaq -2;25 S&P -1;97 Dow -2;19 | isi | 6aff6634373c7db3cb537ce2 |
| 20.11 | 00:19 | bilanco-rakam | KEYS Ekim 2026 çeyreği rakam | dortlu | 6aff67ef8ba5b0cdc4ae936a |
| 20.11 | 00:26 | egitici | Açığa satış raporu nasıl işler (AMD örneği) | zaman | 6aff69838ec824f4cec13bb3 |
| 20.11 | 00:51 | 13f | Whale Rock ALAB çıkış SITM artış | uclu | 6aff6f678ec824f4cec357fe |
| 20.11 | 01:26 | gorus | Cuma için dört not | editoryal | 6aff778986abad2170218d8a |
| 20.11 | 12:30 | gorus | ENES İSTEĞİ: iyi bilançolar ve token düşüşüne rağmen düşüş gerçekçi değil (12:30 zamanlandı) | dortlu | 6affdc97738ce4635f8ce777 |
| 20.11 | 11:04 | baslik | Günün başlıkları 20.11; vadeliler ekside; Michigan 18:00; AMD ve Keysight takibi | terminal | 6afffef10f5eda1a57d1e806 |
| 20.11 | 11:19 | portfoy | NBIS Eylül 2026 çeyreği; gelir +%571; gecikme zamanlama sorunu | uclu | 6b0002857b0a126cebbce091 |
| 20.11 | 11:41 | portfoy | AVGO YZ çip geliri 16;7 Mr +%221; Ekim rehberi 21;7 Mr +%236; 115 Mr tedarik | ilerleme | 6b0007c97b0a126cebbec84e |
| 20.11 | 12:06 | haber | ABD uzaktan erişim çip kuralı 19.11 yürürlükte; Çin; lisans | zaman | 6b000da4738ce4635f9fb12d |
| 20.11 | 12:12 | enes-teknik | NBIS teknik; kademeler 88-93 / 82-85 / 74-78; dönüş 110 üstü | enes-grafik | 6b000f177b0a126cebc1ffdf |
| 20.11 | 12:46 | haber | ORCL S&P BBB-; borçla finansman; YZ talebiyle karıştırma | spotlight | 6b0017073409fcd68aa03586 |
| 20.11 | 13:11 | haber | vadeliler; YZ satışı Asya ve Avrupa'ya yayıldı | terminal | 6b001ce6e0dc26301cccee1f |
| 20.11 | 13:33 | fikir | VIX 28.44; korku endeksi | uclu | 6b0021e439116a845dcbedd3 |
| 20.11 | 13:56 | haber | Asya çip satışı; Tayvan 1991'den beri en kötü hafta | ilerleme | 6b00276539116a845dcdfe6d |
| 20.11 | 14:18 | makro | Michigan tüketici güveni 18:00 beklentisi | spotlight | 6b002c870c6d6b9052805c0a |
| 20.11 | 14:42 | haber | ASML %6 düşüş; zirvenin %30 altı | once_sonra | 6b00320e0c6d6b9052827be3 |
| 20.11 | 15:12 | SONDAKIKA | On piyasa cip satisi AMD MU MRVL | terminal | 6b00392644831c50e4c0c8d7 |
| 20.11 | 15:37 | BAGLAM-GORUS | RKLB siparis defteri Neutron gecikmesi | uclu | 6b003ef6fc5b97f0f8056789 |
| 20.11 | 16:00 | BAGLAM-GORUS | LITE MRVL birlesme farki | spotlight | 6b00447144831c50e4c5dde2 |
| 20.11 | 16:25 | VADELI | Vadeli ayrisma Nasdaq Dow opsiyon vade gunu | isi | 6b004a37234b6bb6ee9a983a |
| 20.11 | 16:51 | BAGLAM-GORUS | VRT temettu artisi yuzde 60 | grafik2 | 6b00504cfc5b97f0f80d6ee4 |
| 20.11 | 17:15 | TAKIP | KEYS takip prim yok | uclu | 6b0055ef5d9549971cb061f6 |
| 20.11 | 17:38 | SONDAKIKA | ABD acilis cip satisi DOCN NBIS DELL AXON | terminal | 6b005b61fc5b97f0f8135743 |
| 20.11 | 18:04 | ENES-ISTEGI | Michigan kasim nihai enflasyon beklentisi 3.7 | dortlu | 6b0061865d9549971cb5d47b |
| 20.11 | 18:26 | BAGLAM-GORUS | Faiz dustu cip satisi hizlandi SOX | isi | 6b0066a7234b6bb6eea902c0 |
| 20.11 | 18:49 | BAGLAM-GORUS | CBRS satista artida | spotlight | 6b006c112473d9c25a98c4c2 |
| 20.11 | 19:14 | BAGLAM-GORUS | SOX 5 Kasim kapanisinin altinda | grafik2 | 6b0071cdfcc25b8656450926 |
| 20.11 | 19:36 | BAGLAM-GORUS | GOOGL harcama serbest nakit akisi | uclu | 6b0076fc825e970fbdfa8276 |
| 20.11 | 19:59 | EGITICI | Neocloud nedir NBIS IREN CRWV satisi | dortlu | 6b007c6f8323fb252aa64612 |
| 20.11 | 20:21 | BAGLAM-GORUS | Uzay hisseleri satisi ASTS yillik dip | isi | 6b0081a96f199ec35b6961be |
| 20.11 | 20:47 | ICERIDEN-ALIM | TSMC yonetici alimlari | spotlight | 6b00879444c36191134c4278 |
| 20.11 | 21:10 | BAGLAM-GORUS | BofA anketi cipler en kalabalik islem | grafik2 | 6b008d1d63ab5fef6744ed10 |
| 20.11 | 21:26 | ENES-HABER | Trump yurt disi veri merkezi vergi tehdidi | sondakika | 6b0090cd44c3619113508860 |
| 20.11 | 21:34 | BAGLAM-GORUS | DOCN haber yok rakamlar guclu | uclu | 6b0092a4d425f1473a04a15a |
| 20.11 | 21:59 | EGITICI | ARR nedir | poster | 6b0098a444c3619113537103 |
| 20.11 | 22:24 | SONDAKIKA | S&P 500 ve Dow duzeltme bolgesinde | dortlu | 6b009e50861298c9b1483458 |
| 20.11 | 22:47 | BAGLAM-GORUS | Sektor rotasyonu defansif | isi | 6b00a3c6d425f1473a0c2779 |
| 20.11 | 23:10 | BAGLAM-GORUS | Altin Eylul 2025 dibi | spotlight | 6b00a9296f199ec35b7b8b50 |
| 20.11 | 23:33 | EGITICI | Fed Aralik artirimi ve buyume hisseleri | uclu | 6b00ae6dd425f1473a10b634 |
| 21.11 | 00:12 | TAKIP | Cuma kapanisi ve dort not takibi | dortlu | 6b00b7da5e993799d82c10ff |
| 21.11 | 00:37 | BAGLAM-GORUS | NVDA dusus ve temel | grafik2 | 6b00bd7dd9cbb430a1fac617 |
| 21.11 | 01:01 | BAGLAM-GORUS | Bitcoin 60 bin alti ETF cikisi | spotlight | 6b00c3225102766245d70fd9 |
| 21.11 | 10:56 | HAFTALIK-OZET | 16-20 Kasim haftalik ozet | isi | 6b014ec29ffbc8503c09f1ed |
| 21.11 | 11:16 | SONDAKIKA | NVDA SEC muhasebe sorusturmasi | sondakika | 6b015363d9cbb430a12e35c6 |
| 21.11 | 12:21 | PORTFOY | NBIS Israil 134 MW Mega DC | uclu | 6b0162a8d9cbb430a13488dd |
| 21.11 | 13:27 | SEKTOR | Haftalik sektor isi haritasi | dortlu | 6b0171f751027662451562d1 |
| 21.11 | 14:16 | EGITICI | Ayi piyasasi nedir | editoryal | 6b017da48bd84d5966e10749 |
| 21.11 | 15:21 | PORTFOY | VRT ATLAS Lab Nvidia | spotlight | 6b018ce4d5eabfb8cc2c016d |
| 21.11 | 17:16 | EGITICI | Neocloud nedir | uclu | 6b01a7be8bd84d5966f3eed3 |
| 23.11 | 20:18 | PORTFOY | NBIS neocloud korunan kazanc | grafik2 | 6b04754b827feee79c10a65f |
| 23.11 | 20:37 | PORTFOY | AVGO Kuo TPU kesintisi | dortlu | 6b0479bcff0a846b7faca7a9 |
| 23.11 | 20:38 | BAGLAM-GORUS | NVDA skandal oncesinin %11 alti | cizgi | 6b047a1c4129dae94380575d |
| 23.11 | 21:01 | BAGLAM-GORUS | MU Citi bellek talebi | spotlight | 6b047f690191a6ffcb813076 |
| 23.11 | 21:02 | EGITICI | Bellek DRAM ve NAND ayrimi | uclu | 6b047fc00720ccb673fd4e36 |
| 23.11 | 21:27 | BAGLAM-GORUS | CRWD ZS birlesme farki | editoryal | 6b04858376f8581f138ec5a1 |
| 23.11 | 21:28 | FIKIR | VRT siparis verisi gizli | terminal | 6b0485c783d02a1633847b27 |
| 23.11 | 21:52 | DERIN-ANALIZ | Dort endiseden biri kalkti | dortlu | 6b048b686dffe25404d712e6 |
| 23.11 | 22:05 | MAKRO | Sukran haftasi takvimi PCE | takvim | 6b048ba676f8581f13912df8 |
| 23.11 | 22:17 | BAGLAM-GORUS | VIX vade yapisi | grafik2 | 6b04915b0720ccb673056450 |
| 23.11 | 22:30 | BAGLAM-GORUS | DELL bilanco oncesi | editoryal | 6b0491940191a6ffcb8993ad |
| 23.11 | 22:43 | BAGLAM-GORUS | HPE bilanco oncesi | uclu | 6b04976f768ab8d8e40cc694 |
| 23.11 | 22:57 | BAGLAM-GORUS | ortuk korelasyon COR1M | once_sonra | 6b0497a90720ccb67308310a |
| 23.11 | 23:10 | BAGLAM-GORUS | SKEW cokus korumasi | cizgi | 6b049da1d73c10ed4ca51708 |
| 23.11 | 23:22 | BAGLAM-GORUS | esit agirlik genislik | siralama | 6b049df1c890e50e66ac0c41 |
| 23.11 | 23:35 | PORTFOY | SITM satin alinan buyume | spotlight | 6b04a3745678330d31d88a1f |
| 23.11 | 23:47 | PORTFOY | DOCN YZ payi ve nakit | halka | 6b04a3b6f80929239f3f3bea |
| 24.11 | 00:09 | BAGLAM-GORUS | kapanis rekora uzaklik | terminal | 6b04ab7407fee37ee600eee5 |
| 24.11 | 11:04 | KEYLEVELS | gunun basliklari DELL PCE | takvim | 6b05450eb34a1444db97adfd |
| 24.11 | 11:17 | BILANCO-ANALIZ | HPE Q4 sonuc takibi marj gider | uclu | 6b05480df1f0435123304e80 |
| 24.11 | 11:39 | PORTFOY | RKLB Electron fiyat gucu Neutron | once_sonra | 6b054d47e7f2021e56805e1a |
| 24.11 | 12:02 | BAGLAM-GORUS | Asya cip zincir TSMC Foxconn | siralama | 6b0552a42acbde8befbc8dc1 |
| 24.11 | 12:23 | PORTFOY | CBRS beta iki kat satis carpani | spotlight | 6b055794428d2546b7f950a7 |
| 24.11 | 12:46 | PORTFOY | AXON rehber revizyonu Dedrone zamanlama | editoryal | 6b055d03387f16878f837677 |
| 24.11 | 13:10 | EGITICI | PCE TUFE farki Fed hedefi | uclu | 6b0562768feb7d2bb85ea89f |
| 24.11 | 13:31 | BAGLAM-GORUS | NVDA not degisikligi F/K tersine hesap | siralama | 6b056796b2a80eb8e45d2744 |
| 24.11 | 14:22 | GERI-ALIM | HPE geri alim 5 Mr FCF %75 | halka | 6b05738c81eea170c9176e00 |
| 24.11 | 14:36 | SONDAKIKA | vadeliler geri cekilme NQ -2 | once_sonra | 6b0576b498255767f867683d |
| 24.11 | 15:00 | BILANCO-ANALIZ | HPE islem oncesi -10 marj | terminal | 6b057c3fbc0aa0829453a3b5 |
| 24.11 | 16:42 | BAGLAM-GORUS | DELL bilanco oncesi HPE kiyasi | dortlu | 6b05944ba9e62b5051a850e6 |
| 24.11 | 17:37 | BAGLAM-GORUS | ABD acilis sunucu bellek satis | siralama | 6b05a1086bb1e3ab6a388fc4 |
| 24.11 | 17:42 | BILANCO-ANALIZ | HPE nakit akis tedarikci borcu | uclu | 6b05a25bc592f5a905e46428 |
| 24.11 | 18:15 | MAKRO-YORUM | Tüketici güveni Kasım 103,3 | once_sonra | 6b05a9f1e86dabb983d85d4a |
| 24.11 | 18:32 | BAGLAM-GORUS | Çip rallisi geri verme oranı | dortlu | 6b05adf387ca84f8fe769833 |
| 24.11 | 18:54 | BILANCO-ANALIZ | ADI rehber: gelir +0,6 HBK -5,9 | editoryal | 6b05b334dac0a74131de0d38 |
| 24.11 | 19:17 | EGITICI | Neocloud neden sert oynar | siralama | 6b05b88684a6c936472b8ada |
| 24.11 | 19:38 | BAGLAM-GORUS | SOX-IGV korelasyon koptu, güvenlik artıda | terminal | 6b05bd9e78f91355c97a0071 |
| 24.11 | 19:59 | BAGLAM-GORUS | Güç zinciri: ekipman vs elektrik satıcısı (VRT portföy) | halka | 6b05c2882aa1a78e43941fc2 |
| 24.11 | 20:21 | PORTFOY | RKLB Neutron fiyat 55->70 | once_sonra | 6b05c7919694e6b567041954 |
| 24.11 | 20:44 | PORTFOY | [A:iddia] SITM 3'e 1 bölünme | spotlight | 6b05ccdabd6e90a3281cf52d |
| 24.11 | 21:07 | MAKRO-YORUM | [A:normal] Fed kararı Kasım TÜFE'den 1 gün önce, PCE eşiği | takvim | 6b05d2749694e6b567097272 |
| 24.11 | 21:29 | ANALIST | [A:iddia] PLTR analist hedefleri 80-265, 3,3 kat | siralama | 6b05d79220f9e770f0855c16 |
| 24.11 | 21:53 | BILANCO-BEKLENTI | [A:normal] SNOW 2 Aralık önizleme: RPO kırılma noktası | uclu | 6b05dd3720f9e770f087da78 |
| 24.11 | 22:16 | TAKVIM | [A:iddia] Yarın ne var: hafta tek seansa sıkıştı | dortlu | 6b05e2912db23f32428c5d3a |
| 24.11 | 23:01 | BILANCO-BEKLENTI | [A:normal] DELL bilanço beklentisi + brüt marj %20 eşiği | terminal | 6b05ecfe53ba61949d6178ac |
| 25.11 | 00:15 | BILANCO-RAKAM | [A:muaf] DELL 3Ç rakam: 54,9 / 9,45 / defter 132,3 | uclu | 6b05fe72bbd94e83696f6f13 |
| 25.11 | 00:17 | BILANCO-ANALIZ | [A:normal] DELL analiz: defter kâra dönüyor, marj sabit, 4Ç HBK -%11 | once_sonra | 6b05fec99dd8377af120a802 |
| 25.11 | 00:31 | KAPANIS | [A:iddia] [ALINTI-kendi] NDX sonuç takibi: rallinin %31'i geri verildi, %50 eşiği aşılmadı | halka | 6b060233bbd94e83697121fe |
| 25.11 | 11:02 | KEYLEVELS | [A:normal] Günün başlıkları: NQ -2 vadeli, DELL primi geri verdi, PCE 0,3=yıllık 3,7 | takvim | 6b069620c68d7845a492dc71 |
| 25.11 | 11:07 | HABER | [A:iddia] BIS kara liste 7 şirket MY/SG/TH, Megaspeed; ABD merkezli muafiyet -> kanal temizliği | editoryal | 6b069756d8874a038c0514ea |
| 25.11 | 11:20 | GUNUN-OLAYLARI | [A:normal] Bugünün önemli olayları (TSİ) listesi 25.11 — kural 83 ilk | terminal | 6b069874b6204bca46dbff6c |
| 25.11 | 11:43 | BILANCO-CAGRI | [A:iddia] DELL görüşme: her sipariş 4 kontrol (sermaye, müşteri kalitesi, ihracat, arazi/elektrik), açık 2027'de büyüyor | sutun | 6b069fa2b6204bca46deda4e |
| 25.11 | 12:07 | BAGLAM-GORUS | [A:iddia] NVDA dosya: zirveden −35 vs NDX −16, 1 yıl −14 vs +4, DELL defter 51->132 | dosya | 6b06a53222dfb7833a979788 |
| 25.11 | 12:54 | BAGLAM-GORUS | [A:normal] YZ çipleri 52 hafta: MU +180/−48, AMD ×2/−36, ANET −22 TSM −28, NBIS/CRWV −69/70; CRWV tahvil %14-16 | aralik | 6b06b03f6212ba833cb06fb0 |
| 25.11 | 13:17 | MAKRO | [A:iddia] Yeni gümrük vergileri: Çin, AB + 14 ekonomi, USTR aşırı kapasite; PCE 0,3 ile zincir | haber_dosya | 6b06b5a6f7449faeec45287e |
| 25.11 | 14:04 | HABER | [A:normal] Gümrük listesi 16 ekonomi: Tayvan, Kore, Japonya, Malezya, Singapur; tavan %15/%19, Tayvan tavansız -> TSM riski | haber_dosya | 6b06c0a64f2f059ad9a4f8a6 |
| 25.11 | 14:36 | BILANCO-RAKAM | [A:muaf] GDS 3Ç26 rakam: gelir 3,18 Mr yuan +10,1, net marj 0,9, alan +25,5, capex 8,5 | bilanco_dosya | 6b06c849e3ac2fcff79fbc05 |
| 25.11 | 15:22 | BILANCO-ANALIZ | [A:normal] GDS analiz: FAVÖK +2,8, doluluk 74,4->81,2, marj 46,5->43,4, capex 8,5, net borç/FAVÖK ~5,3 | sutun | 6b06d2fca98b4d223dac3eba |
| 25.11 | 16:47 | MAKRO | [A:iddia] [TEST-SONUC] PCE: çekirdek 3,3 yıllık / 0,3 aylık, GDP 4,3; eşik tuttu, 50 bp sorusu | haber_dosya | 6b06e6ec3b100906e7587db1 |
| 25.11 | 17:37 | BAGLAM-GORUS | [A:normal] Açılış: NDX ~−4, SPX ~−2,7; MU −11, CRWV/NBIS −10, NVDA −8,5; en az HPE/AXON/CRWD | isi | 6b06f2c1232e485be0cd5b9a |
| 25.11 | 18:00 | MAKRO | [A:iddia] Hisse düşerken tahvil yükseldi: 10Y 4,90->4,82, ZT/ZQ yukarı, NDX −3 (açılış −4); 17:37 açıklaması düzeltildi | haber_dosya | 6b06f80ecabcf2e3e37bd992 |
| 25.11 | 18:22 | PORTFOY | [A:normal] CRWV/NBIS tahvil baskısı: kredi primi rekor, 2031 tahvil %16 üstü; eşik %16 | dosya | 6b06fd325fe597980b65b3cf |
| 25.11 | 18:52 | HABER | [A:iddia] Tayvan USTR resmi öneri en çok %15 (anlaşma tavanı); TSM −%7 gümrükten değil çip satışından | haber_dosya | 6b070424304332fdc8e12c9b |
| 25.11 | 20:02 | EGITICI | [A:normal] Kredi temerrüt swabı (CDS) nedir; CRWV 1.155 / ORCL 298 / NVDA 139 bp (6.11) | siralama | 6b07125a95a0fa08d474a277 |
| 25.11 | 20:14 | ENES-HABER | [A:iddia] FCC SpaceX Starmind 1 milyon uydu izni; Starlink Gen2 15.000; ilk etki fırlatma talebi/Starship | haber_dosya | 6b0713abdb153417ca0fe4e1 |
| 25.11 | 20:57 | BAGLAM-GORUS | [A:normal] Nasdaq 100 ayı çizgisine (24.980) dokunup döndü; VIX gün içi zirveden ~5 puan geri; çizgi %3 yukarıda | cizgi_pro | 6b07218d52de4830633e1512 |
| 25.11 | 22:10 | MAKRO | [A:iddia] Fed Bej Kitap: 8/12 bölge büyüme, girdi maliyeti > satış fiyatı, ücret hızlandı; Aralık artırımı değişmez, baskı marjlarda; 13 Ocak sonraki Bej Kitap | haber_dosya | 6b07329c636c52154b99315f |
| 26.11 | 00:16 | SONUC | [A:iddia] TEST-AYRISMA-2511 sonuç takibi: NVDA 149,30>125,53, AMD 406,03<424,39, AVGO 300,86<304,41 tuttu | haber_dosya | 6b075026b96dd8d35161b98e |
| 26.11 | 10:40 | KORKU | [A:normal] Korku-Açgözlülük 17,4 aşırı korku (kural 90 ilk) | cizgi_pro | 6b07c6f4b96dd8d351914536 |
| 26.11 | 11:19 | HABER | [A:iddia] Kioxia +%12,6 yalnız Nvidia değil; 2,21 trilyon yen iç temettü + 144 SSD deneme; ikinci etki SanDisk/Micron | cizgi_olay | 6b07eb84aca8612480906cfc |
| 26.11 | 11:46 | HABER | [A:normal] SK Hynix Kore toparlanması akşama taşınmadı | dosya | 6b07f1fb63939e1d00875fa7 |
| 26.11 | 12:23 | HABER | [A:iddia] SpaceX yörünge veri merkezi FCC onayı 10 ayda | siralama | 6b07fa6c17fc84b971bcaa01 |
| 26.11 | 12:52 | HABER | [A:normal] Nvidia kredi notu S&P izleme / Moody's teyit | cizgi_pro | 6b08013510c0f7816e972e48 |
| 26.11 | 13:28 | HABER | [A:iddia] Asya veri merkezi kredileri ABD çip lisansına takıldı | bilanco | 6b0809d2a35d913b496dbd04 |
| 26.11 | 13:54 | HABER | [A:normal] Nikkei yükselişinin yarısı Advantest'ten, Topix +%0,1 | cizgi_olay | 6b080ff5b56cc066e5beaa97 |
| 26.11 | 14:27 | HABER | [A:iddia] OpenAI Private Inference / gizli hesaplama tedarikçileri | kucuk_coklu | 6b08178c3d35a6c490d28670 |
| 26.11 | 14:56 | PORTFOY | [A:normal] RKLB fiyatlama gücü / SpaceX yörünge veri merkezi ikinci derece etkisi | dosya | 6b081e6096d200044e41cfe6 |
| 26.11 | 15:40 | DERIN-ANALIZ | [A:iddia] AÇIKLAYICI 1/5: Neocloud iş modeli ve Nebius peşin ödeme | bilanco | 6b0824615b429f9be00a73ae |
| 26.11 | 16:20 | VERI-KUYRUK | [A:normal] Kuyruk riski: VVIX 115 (%87), SKEW ortalama | cizgi_pro | 6b08306eb56b3bb7f9fd0f73 |
| 26.11 | 16:57 | DERIN-ANALIZ | [A:iddia] AÇIKLAYICI 2/5: XPU / özel yapay zekâ çipi, AVGO | sutun | 6b083ac080ee2e8b6680cb1f |
| 26.11 | 17:50 | PORTFOY | [A:normal] AÇIKLAYICI 3/5: sıvı soğutma neden zorunlu, VRT ön ödemeler | dosya | 6b084713a9607f755582e90f |
| 26.11 | 19:21 | TARIHSEL | [A:iddia] TARİHSEL (kural 96) ilk: VIX 25 üstü -> Nasdaq 100 6 ay | egim | 6b085ca54e32cfdd23069e88 |
| 26.11 | 20:12 | PORTFOY | [A:normal] AÇIKLAYICI 4/5: zamanlama çipi, SITM | bilanco | 6b08688c3accdac92ce4d4f2 |
| 26.11 | 21:03 | HABER | SNOW tüketim bazlı gelir 2 Aralık öncesi | sutun | 6b087486ce64081689def217 |
| 26.11 | 21:47 | EGITICI | Ay sonu yeniden dengeleme (emeklilik fonu) | siralama | 6b087ed3ce64081689e3c950 |
| 26.11 | 22:24 | HABER | [A:iddia] MDB 1 Aralık bilançosu öncesi Atlas eşiği | cizgi_olay | 6b08876b3accdac92cf3b9ab |
| 26.11 | 23:13 | HABER | Kara Cuma çevrim içi harcama beklentisi (Adobe) | bilanco | 6b0892ecc81617797dddc881 |
| 27.11 | 00:04 | HABER | [A:iddia] Tokyo enflasyonu bu gece, yen taşıma işlemi riski | cizgi_pro | 6b089ed5ce64081689f2aad0 |
| 27.11 | 11:01 | VADELI | [A:normal] GÜNÜN BAŞLIKLARI: vadeliler +, Tokyo TÜFE beklenti altı, yarım gün | siralama | 6b0938e71fd46e62e7253a5e |
| 27.11 | 11:42 | AAII | [A:iddia] AAII ayı %45, nötr %18'e indi | aaii | 6b094271049983dcfba1ed3d |
| 27.11 | 12:22 | HABER | [A:normal] AÇIKLAYICI 1/5: jeopolitik risk primi  Brent 92 / ekim 117 | cizgi_olay | 6b094bd9062ed764a8ffd7b7 |
| 27.11 | 13:05 | HABER | [A:iddia] AÇIKLAYICI 2/5: ihracat kısıtlaması / Çin payı  ASML | dosya | 6b0955d1776ce21276079a57 |
| 27.11 | 13:55 | HABER | [A:normal] Gelecek hafta bilanço takvimi: MRVL CRWD MDB OKTA CRDO / CRM SNOW ZS | bilanco | 6b0961b9658222306c05eefc |
| 27.11 | 14:40 | ICERIDEN | [A:normal] COHR yönetim kurulu üyesi Pagliuca ~50 Mn $ açık piyasa alımı | cizgi_pro | 6b096c36049983dcfbb542df |
| 27.11 | 15:25 | HABER | [A:normal] AÇIKLAYICI 3/5: özel çip (ASIC)  MRVL 1 Aralık önizleme | sutun | 6b09769f062ed764a813b168 |
| 27.11 | 16:15 | VERI-FAKTOR | [A:iddia] Faktör panosu: momentum −11 puan, eşit ağırlık +6 | siralama | 6b09825a062ed764a8197aaf |
| 27.11 | 16:51 | HABER | [A:normal] AÇIKLAYICI 4/5: kontrol düzlemi  Air Force Cloud One ihlali | bilanco | 6b098af732c212878fd46ded |
| 27.11 | 18:14 | VERI-VIX | VIX vade eğrisi 8 gündür ters, oran 1,05 (biçim: görüş) | cizgi_pro | 6b099e5b32c212878fdeac6b |
| 27.11 | 18:52 | HABER | Faiz +7 bp iken Nasdaq +%1,7: para tahvilden hisseye (biçim: kartsız) | kartsiz | 6b09a722bb117e5ba75c43de |
| 27.11 | 19:32 | HABER | AÇIKLAYICI 5/5: dikey entegrasyon  Tesla EMAG başvurusu (biçim: kartlı) | dosya | 6b09b0a832c212878fe786d8 |
| 27.11 | 20:09 | EGITICI | EĞİTİCİ: yarım gün ve ince hacim, QQQ hacim 0,5x (biçim: kartsız) | kartsiz | 6b09b932d5bf252ef53a399a |
| 27.11 | 21:14 | HABER | Nasdaq 100 haftalık +%7, dip görüşü, 26.000 teyit eşiği (biçim: görüş) | cizgi_olay | 6b09c8720dc186ddf75d6d5e |
| 27.11 | 22:05 | HABER | Çipler +%5, Nvidia geride: Çin veri merkezinde Blackwell haberi (biçim: kartsız) | kartsiz | 6b09d46802e606c3af771a00 |
| 28.11 | 10:57 | HAFTALIK-OZET | Haftalık özet: 1,5 yılın en iyi haftası, Nvidia ~%20, genişlik (biçim: kartlı, kart4 siralama) | k4_siralama | 6b0a8949fe7140cdac9d63c2 |
| 28.11 | 11:35 | KORKU | Korku endeksi 24,9, aşırı korku, 25 eşiği (biçim: kartlı, kart4 olcer) | k4_olcer | 6b0a89f4fe7140cdac9d93e7 |
| 28.11 | 12:12 | SONUC | TEST-NDX-AYI tuttu: 24.980 savunuldu, kapanış 26.726 (biçim: kartsız) | kartsiz | 6b0a8caefe7140cdac9f0d29 |
| 28.11 | 12:50 | TEKNIK | TA-STİL TSLA haftalık: düşen trend 409, kırılım henüz yok, eşik 345 (biçim: stil çizim) | stil_cizim | 6b0a9386ced9496800aa44f9 |
| 28.11 | 13:01 | VERI-GENISLIK | Nasdaq 100 genişlik %46->%52, korku hâlâ aşırı (biçim: kart4 cizgi) | k4_cizgi | 6b0a9b189caa4fb9ca97756a |
| 28.11 | 13:22 | TEMEL-FIKIR | K107 HBM 2027 200 mlr $ fiyat 2 kat, MU SKHY marj (biçim: kartsız görüş) | kartsiz | 6b0aab62d2df6f06d3a2f889 |
| 28.11 | 15:11 | SEKTOR | Sektör haftalık: malzeme 7,9 teknoloji 7,5 önde, savunma 2,5 geride (biçim: kart4 isi) | k4_isi | 6b0ac50b0f9559e0ce0dac83 |
| 28.11 | 15:35 | K111-LISTE | K111 YZ hisseleri 52H zirveden düşüş listesi Kara Cuma (biçim: kart4 siralama, tartışma görüşü) | k4_siralama | 6b0aca77b8ec87c6cec48b55 |
| 28.11 | 16:06 | K111-HABER | K111 NVDA Blackwell Şanghay veri merkezi haberi, hisse %2,6 düşüp artıda kapattı (biçim: kartsız görüş) | kartsiz | 6b0ad1dd0f9559e0ce13ae48 |
| 28.11 | 16:38 | TARIHSEL | TARIHSEL NDX haftada %6,5+ sonrası 3 ay: %74 artıda, medyan %13,3 vs %4,6 (biçim: kart4 kiyas) | k4_kiyas | 6b0ad95bbe536564e4329426 |
| 28.11 | 17:05 | ACIKLAYICI | ACIKLAYICI SKHY hisse geri alım ve iptal: 2026'da 60 trilyon won, ağustos 40T = hisselerin %3,3'ü (biçim: kartsız) | kartsiz | 6b0adfabc6d7f1e7224a0e19 |
| 28.11 | 17:36 | GORUS | GORUS NVDA ileri F/K 12,5 vs S&P 500 18,3, 2012'den beri en düşük (biçim: kart4 sutun, tartışma görüşü) | k4_sutun | 6b0ae704b793a21e71ef09c9 |
| 28.11 | 18:11 | VERI-KALABALIK | Kalabalık endeksi: bireysel 34, kurumsal 33, fark -1 nötr (biçim: kart4 olcer) | k4_olcer | 6b0aef1e0f9559e0ce2142ba |
| 28.11 | 18:34 | ACIKLAYICI | ACIKLAYICI NDX 200 günlük ortalamanın %4,9 altında, 13 kasımdan beri üstünde kapanış yok (biçim: kartsız) | kartsiz | 6b0af46f4ebef2b6d4e6dd4d |
| 28.11 | 19:31 | VERI | SMH haftalık %10, 200G'nin %16 altında, hacim 1,4x; IGV 200G üstü (biçim: kart4 siralama, kural 113-C ilk tweet) | k4_siralama | 6b0b01f844ee786c1d8435e2 |
| 28.11 | 20:26 | KARNE | Haftalık karne: tutan 2 yorum (çip hisseleri 24.11, NDX ayı eşiği 25.11) (biçim: kart4 haber) | k4_haber | 6b0b0ec45d4376bde3c4b3bd |
| 28.11 | 20:47 | K111-HABER | K111 Situational Awareness Q3: NVDA/AMD/AVGO'dan uzak, bellek SKHY/SNDK/MU; NVDA'da ayrışma 12,5x (biçim: kartsız görüş) | kartsiz | 6b0b0f116deb644351c5d1a4 |
| 28.11 | 21:08 | K111-HABER | K111 ORAN:39x EhrmantrautCap_ 123B/3,2B: Leopold mektubu ASML eleştirisi; ASML tekel, zirveden %34 iskonto (biçim: kartsız görüş) | kartsiz | 6b0b10941a50ad405053605f |
| 28.11 | 21:29 | TEKNIK | NE DEMİŞTİM NE OLDU teknik: NDX 24.980 ayı eşiği tuttu, 26.726 (biçim: kart4 kiyas) | k4_kiyas | 6b0b13191a50ad40505464b9 |
| 28.11 | 20:49 | TEKNIK | NE DEMİŞTİK NE OLDU teknik NDX 24980 (117-B format) | N | 6b0b142a64285fb33724b27a |
| 28.11 | 21:29 | EGITICI | EGITICI 13F bildirimi nedir (45 gün, 30 Eylül fotoğrafı) | E | 6b0b14775e276ead9fc0133f |
| 28.11 | 21:39 | UZUN | UZUN MRVL bilanço öncesi: %42 düşüş vs rehber artışı, beklenti 3,15B/1,10 | D | 6b0b1fd1c2c05b6cf491a22f |
| 28.11 | 22:00 | AKIS | AKIS SPY 694P 27.11 ~470K$ ask, vadede 0,01 (FL0WG0D, Yahoo doğrulama) | G | 6b0b21d11a50ad40505b2242 |
| 28.11 | 22:15 | UZUN | UZUN Fed 9 Aralık artışı ~%94-99 fiyatlı, NDX hafta +%6,8; PCE 3,8/çekirdek 3,3, GSYH 4,3 | E | ENES-ELLE |
| 28.11 | 22:30 | TA-STIL | TA-STİL MSFT 200G hiç vermedi (spluscollective 18.11 '200ma en önemli, çizgisini tutanı izle' tezi), NVDA -%39 | stil | ENES-ELLE |
| 29.11 | 01:05 | K111-HABER | K111 ORAN:2x insiderwave 797,6B/399,3B: ABD borsası 6 Aralık'tan 23 saat (TSİ seans saatleri) | ozel | ENES-ELLE |
| 29.11 | 09:40 | TEZ | TEZ neocloud 1,0-1,2x kapasite (Leopold Q3) + NBIS 25 mn$/MW, peşin ödeme >%100 capex; spot %75 vs %15 | haber | ENES-ELLE |
| 29.11 | 10:30 | EGITICI | EGITICI GPU ile ASIC farkı (DRAM/NAND kalıbı, perf dersi 29.11), MRVL salı | k4_kiyas | ENES-ELLE |
| 29.11 | 11:17 | SONDAKIKA | Kasım SOX -%14 civarı, NVDA/MU/MRVL -26-28, GOOGL düz; capex kesilmedikçe risk/ödül lehimize | kartsiz | 6b0bdf8e26fc92a50f0c800d |
| 29.11 | 12:00 | TEKNIK | SPX 200G altında (7297 vs 7354), zirveden %6.7, direnç 50G 7596 (planlı) | kartsiz | 6b0bdfc816ff01c0e50c26f6 |
| 29.11 | 12:40 | TABLO | Zirveden uzaklık tablosu MU47 NVDA37 AMD35 TSLA18 SPX7, MRVL Salı sınav (planlı; haftalık tablo 1/2) | kartsiz | 6b0bdfc85d138ae0a84db38f |
| 29.11 | 13:20 | AKIS | MRVL 4 Ara 160C 2002 kontrat 1.66->3.00, put 130/120 1198; straddle 140 ~20$ ~%14; FY28 18B (planlı) | kartsiz | 6b0be5525d138ae0a84fb9cc |
| 29.11 | 14:00 | DERIN | planlı Q05 (Enes: hak Pzt 08:00 yenilenir, önceden kur) | kartsiz | 6b0be9c95d138ae0a851a045 |
| 29.11 | 14:50 | EGITICI | planlı Q06 (Enes: hak Pzt 08:00 yenilenir, önceden kur) | kartsiz | 6b0be9c96c638cc069a36c23 |
| 29.11 | 15:40 | SONDAKIKA | planlı Q07 (Enes: hak Pzt 08:00 yenilenir, önceden kur) | kartsiz | 6b0be9ca26fc92a50f104d02 |
| 29.11 | 16:30 | KISA | planlı Q08 (Enes: hak Pzt 08:00 yenilenir, önceden kur) | kartsiz | 6b0be9ca247644ad4c41d354 |
| 29.11 | 17:20 | BAGLAM | planlı Q09 (Enes: hak Pzt 08:00 yenilenir, önceden kur) | kartsiz | 6b0be9ca26fc92a50f104d96 |
| 29.11 | 18:10 | UZUN | planlı Q10 (Enes: hak Pzt 08:00 yenilenir, önceden kur) | kartsiz | 6b0be9cbc7ca1e95efbad80e |
| 29.11 | 19:00 | TEZ | planlı Q11 (Enes: hak Pzt 08:00 yenilenir, önceden kur) | kartsiz | 6b0be9e216ff01c0e50ffda9 |
| 29.11 | 19:50 | BAGLAM | planlı Q12 (Enes: hak Pzt 08:00 yenilenir, önceden kur) | kartsiz | 6b0be9e2247644ad4c41ea22 |
| 30.11 | 20:18 | SONDAKIKA | $NVDA ayrışma sepet toparlanırken yatay, ileri F/K 12 [merak radarı yok] | kartsiz | 6b0dafe1c338cfde970ead27 |
| 30.11 | 20:40 | AKIS | AKIS LUNR 12C 19.03.27 ~272K$ ask ort 2,23 (FL0WG0D, Enes ekranı; Yahoo doğrulama hacim 1718) | kartsiz | 6b0db24e935a1cc47edfb7e6 |
| 30.11 | 20:46 | AKIS | AKIS TSLA 220C 08.01.27 ~5,4M$ derin içeride (hisse ikamesi) (WhalesFlowRadar, Enes ekranı) | kiyas | 6b0db68065dff65b50debb12 |
| 30.11 | 21:05 | TEKNIK | TA-STİL 1/2 SPY haftalık 40H ortalama 734,5 sınavı (Jake__Wujastyk aylık 3. kırmızı mum fikri; bizde Eylül +%0,08 yeşil -> KISMEN) | stil_cizim | 6b0db70071b2629fee32d905 |
| 30.11 | 21:20 | EGITICI | K111 [ADTICKER] piyasa değeri kaybı nereye gidiyor: NVDA 2,1 tr$ silindi, günde 40 mr$ el değiştiriyor (bigmelloww 233,7B görüntülenme, takipçi doğrulanamadı) | kiyas | 6b0dbb811905b1dabbc99841 |
| 30.11 | 21:30 | TARIHSEL | K111 Deutsche Bank 200 yıl 19 teknoloji devrimi: IT hisse zirvesi ~5,4 yıl, YZ 4. yıl, 5 göstergeden 3 kırmızı (DeItaone 140,1B) | kiyas | 6b0dbcc73f8bfc141ebe2f8e |
| 30.11 | 21:45 | UZUN | TSLA dört veri: SpaceX birleşme (WSJ), Polymarket %50, 220C 5,4M$, teknik 417 (Enes isteği) | olcer | 6b0dbfe59c86623073ed5281 |
| 30.11 | 22:00 | HABER | HAREKET RADARI MU +8,4 KB Securities bellek stoku <10 gün, 2027 DRAM +40 NAND +30 | kartsiz | 6b0dc24e2d23d9dedf61581c |
| 30.11 | 22:15 | HABER | [ADTICKER] GOOGL +6 Gemini 4 Neon SWE-sweep 12,8 -> 39 Antigravity, TPU maliyet (Enes yapıştırdığı İngilizce tweet fikri) | sutun | 6b0dc429e95f5aeeb39ca9d0 |
| 30.11 | 22:05 | SONDAKIKA | ANT eğitim 6 hafta ertelendi, 14 gün bekleme, yasa çağrısı; ANT +11 (Enes isteği, Anthropic kuralı kaldırıldı) | kartsiz | 6b0dc8fe21460d356653781a |
| 01.12 | 11:20 | AKIS | MU 2027 call 16Mn + put 8Mn (sabah analizi) | kart-kiyas | 6b0e75ce48bc0a8b6eede9e0 |
| 01.12 | 11:20 | VERI | BE SpaceX 4,3 GW başvurusu (sabah analizi 1. sıra) | kart-kiyas | 6b0e78f40da1630b29d4a2bd |
| 01.12 | 10:42 | KORKU | Korku-Açgözlülük 29 yerinde | korku-kart | 6b0e7a53d9c179bf35649289 |
| 01.12 | 10:56 | AYLIK-OZET | Kasım 2026: Nasdaq 100 -%4,6, 2008'den beri en kötü Kasım | siralama | 6b0e7dae81af39340fdf40a4 |
| 01.12 | 13:02 | SONUC | NDX 26.000 dip teyidi tuttu | kartsiz | 6b0e9b1611bcced234c8e97b |
| 01.12 | 13:45 | AAII | AAII ayı 5 haftadır ortalama üstü (perspektif) | aaii-kart | 6b0e9b423bd958f566524433 |
| 01.12 | 13:06 | SONUC | NDX 27.065, dip tam teyit değil, 27.000 kalıcılık (Enes düzeltmesi) | kartsiz | 6b0e9c07839abde2f0b3c3ef |
| 01.12 | 13:19 | SONDAKIKA | CBRS-NVDA çok yıllık çıkarım işbirliği (Enes gönderdi) | kart-kiyas | 6b0e9f31c46c85e3a4ccb6cb |
| 01.12 | 13:31 | EGITICI | Cevap: 2 trilyon dolar nerede (soru tweetini alıntı) | kart-kiyas | 6b0ea1ff913391d3f3fd1741 |
| 01.12 | 13:33 | EGITICI | Cevap: 2 trilyon dolar nerede (kartsız alıntı, yeniden) | alinti | 6b0ea274ce33e0c8b19c5bb4 |
| 01.12 | 13:35 | EGITICI | Cevap: 2 trilyon dolar nerede (link-alıntı) | alinti | 6b0ea2dcd5b3e86c01653dd5 |
| 01.12 | 14:39 | AKIS | MU 2027 call akışı (net yön, kural 149) | kart-kiyas | 6b0eb2008daecbd5abe68187 |
| 01.12 | 15:07 | BEKLENTI | Bu gece 6 bilanço: opsiyon beklentisi vs son 4 ort; OKTA ucuz (kart5 tablo) | kart5-tablo | 6b0eb899cc8653a46697d0d6 |
| 01.12 | 15:23 | PORTFOY | NBIS tepeden %67 düşüş, gelir tahmini 1,2->6,8 Mr$ (ilk kart6 app grafik) | kart6-app | 6b0ebc4dae63d4b0f7cd96c2 |
| 01.12 | 16:12 | VERI-BAKIR_ALTIN | Bakır/altın 1 ayda -%8,7, 10Y %4,92 yerinde; 4,8 altına kadar bekliyorum | kart6-iki-cizgi | 6b0ec7b059562ef3a3f98a65 |
| 01.12 | 16:16 | EGITICI | İlke: yöntem uzun süre tutmuyorsa erken uyarıdır (Enes'in gönderdiği fikir, kendi dilimizle) | kartsiz | 6b0ec8bd59562ef3a3fa1f63 |
| 01.12 | 16:46 | GEX | QQQ 657-660 dar bant, flip 651; SPY flip 735 altında | kart5-tablo | 6b0ecfafef034cb13be9f800 |
| 01.12 | 16:53 | EGITICI | Bence düşüşte YZ talebi değişmedi; NDX zirveden dipte %20 (Enes ses örneği) | kart6-app | 6b0ed15a907ed72e4208a81f |
| 01.12 | 17:11 | ALINTI | MRVL 160C OI 2.475->5.968 teyit, bu gece ±%9 (29.11 tweeti link-alıntı) | alinti | 6b0ed5ac0cb50d1fb70783d9 |
| 01.12 | 18:13 | BEKLENTI | CRDO bilanço önizleme: gelir 532 Mn $, EPS 1,29, rehber belirleyici, ±%12 | kart6-app | 6b0ee41fc4b03d54f5023809 |
| 01.12 | 18:39 | TEKNIK | TSLA haftalık çanak + düşüş kanalı kırılımı, 440C 18 Ara 1,9 Mn$ (Enes TA ekran görüntüsü) | kart6-mum-cizim | 6b0eea1a570f67d1beb04c18 |
| 01.12 | 21:15 | EGITICI | Açığa satış oranı nedir (Enes eğitici kalıbı), NBIS %22 örnek - zamanlı | kartsiz | 6b0eebc50d7293102dbbd106 |
| 01.12 | 19:51 | AKIS | AMD Ara 2027 580C 2 dakikada 5,8 Mn$ ask, OI 305, hisse +%8 (Flow kartı stili) | akis-kart | 6b0efafb6aa9c4a6e5a84c8d |
| 01.12 | 20:25 | VERI | ISM 55,4 4 yıl zirvesine yakın, fiyat 70,2; 10Y yeniden %5 üstü; Fed 9 Aralık artış | kart6-app | 6b0eff43f6da266a96189ef3 |
| 01.12 | 21:45 | TEMEL-FIKIR | RBRK beat-raise ama -%13: Q4 net yeni ARR tek haneye (K107 Shay Boloor fikri) | kart6-app | 6b0eff44ec55d1f92cb68860 |
| 01.12 | 22:15 | SEKTOR | YZ altyapı Kasım'ın en çok düşenleri bugün dönüyor: NBIS -38/+11, IREN -38/+10 | kart5-tablo | 6b0eff45dc935a4e025be296 |
| 01.12 | 22:45 | EGITICI | 6 Aralık'tan ABD borsası 23 saat açık; TSİ 04-05 kapalı; limit emir | kartsiz | 6b0eff45dc935a4e025be30d |
| 01.12 | 23:00 | BEKLENTI | MRVL bilanço konsensüs: gelir 3,15 Mr$, EPS 1,10; Q4 rehber ~3,75 belirleyici | kartsiz | 6b0f230be5673466dbbd57a4 |
| 01.12 | 23:30 | BEKLENTI | OKTA/MDB/GTLB konsensüs kartı; MDB kritik | kart5-tablo | 6b0f230cdd1e5b8284aa7f09 |
| 02.12 | 00:09 | BILANCO | MDB Q3 sonuç: 781,7 vs 762, rehber yükseltildi, AH -%13 | kartsiz | 6b0f377b711a178bde8aade8 |
| 02.12 | 00:09 | BILANCO | GTLB Q3 sonuç: 293,6 vs 282, Net ARR +%56, AH +%14 | kartsiz | 6b0f379a523aeed54a6669e0 |
| 02.12 | 00:14 | BILANCO | CRDO Q2 sonuç: 540,2 vs 532, Q3 rehber 645-655, marj düşüyor | kartsiz | 6b0f37be29489a076b7cb036 |
| 02.12 | 00:18 | BILANCO | OKTA Q3 sonuç: 834 vs 816, cRPO yavaşlama | kartsiz | 6b0f37ce4b4a0b17a1157ff1 |
| 02.12 | 00:22 | BILANCO | MRVL Q3 sonuç: 3,155 vs 3,15; Q4 rehber 3,90 vs 3,74 | kartsiz | 6b0f37e4a967d793437484ca |
| 02.12 | 00:30 | BILANCO-DUSUNCE | MDB beğendim, CEO belirsizliği | logo-tek | 6b0f3829523aeed54a66b434 |
| 02.12 | 00:35 | BILANCO-DUSUNCE | GTLB çok beğendim, Net ARR hızlanma | logo-tek | 6b0f38294b4a0b17a115afe6 |
| 02.12 | 00:40 | SONUC | CRDO 18:13 'rehber belirleyici' sınandı: rehber beklenti kadar, marj geriliyor, beğenmedim | kartsiz | 6b0f382a232cb2ab2d28dce5 |
| 02.12 | 00:45 | BILANCO-DUSUNCE | OKTA beğenmedim, cRPO yavaşlama | kartsiz | 6b0f382a232cb2ab2d28dd27 |
| 02.12 | 00:50 | BILANCO-DUSUNCE | MRVL beğendim, rehber +%4, LITE sulandırması | logo-tek | 6b0f382b29489a076b7cdf60 |
| 02.12 | 00:56 | BILANCO | Gece toplu sonuç kartı: 5'i de beklentiyi geçti, 4'ü düştü | kart5-tablo | 6b0f3b7babc33608850820b7 |
| 02.12 | 01:02 | BILANCO-NEDEN | MDB neden düştü: Atlas %29 6 çeyrek yatay, geçici CEO | logo-tek | 6b0f3da49fcf28904377fb15 |
| 02.12 | 01:08 | BILANCO-NEDEN | GTLB neden yükseldi: Net ARR hızlanma, NRR 119 | logo-tek | 6b0f3da595da0f91f13a63f3 |
| 02.12 | 07:21 | ANMA | Buffett vefat | anma | 6b0f9ce1c64318af5268e977 |
| 02.12 | 10:28 | SELAM | Günaydın | kart | 6b0fc89543b88a018ed61227 |
| 02.12 | 10:33 | GUNUN-OLAYLARI | Bugünün olayları CRM SNOW | logo_sira | 6b0fc9e2daec19e797fb9417 |
| 02.12 | 10:41 | KORKU | Korku 34,9 | korku-kart | 6b0fcbab43b88a018ed7343b |
| 02.12 | 10:45 | CAGRI | CRDO 2028 rehber yok gigawatt | alinti | 6b0fc9889d8ac2ded1713c41 |
| 02.12 | 10:57 | MEVSIMSELLIK | Aralık mevsimsellik | tablo | 6b0fcf5188d9be09f5d32cba |
| 02.12 | 11:03 | CAGRI | MRVL FY28 22 Mr LITE | alinti | 6b0fc988587c7033f5a58135 |
| 02.12 | 11:12 | GUNUN-BASLIKLARI | Vadeliler CRM SNOW beklenen hareket | logo_yan | 6b0fd04c1d00db06e0244d6c |
| 02.12 | 11:21 | CAGRI | OKTA ajan kimlik Q4 kâr rehberi | alinti | 6b0fc989ed720a9923e4ac85 |
| 02.12 | 11:39 | CAGRI | GTLB güven darboğaz NetARR 56 | alinti | 6b0fc98aed720a9923e4acb6 |
| 02.12 | 11:57 | CAGRI | MDB Atlas rehber üstü bölünmüş | alinti | 6b0fc98adaec19e797fb7926 |
| 02.12 | 12:15 | CAGRI | CRDO optik 10 kat müşteri yoğunlaşması | alinti | 6b0fc98b9d8ac2ded1713e1f |
| 02.12 | 12:33 | CAGRI | MRVL EPS 9 LITE sulanma | logo | 6b0fc98cdaec19e797fb79b9 |
| 02.12 | 12:51 | CAGRI | OKTA en büyük iki anlaşma | logo | 6b0fc98d43b88a018ed67e2e |
| 02.12 | 13:09 | CAGRI | GTLB Flex 100 Mn hedef | logo | 6b0fc98d587c7033f5a5841f |
| 02.12 | 13:27 | CAGRI | MDB Agent Engine Firebolt CEO | logo | 6b0fc98eed720a9923e4addb |
| 02.12 | 12:19 | VERI-KREDI | HY primi 3,77->3,60 | cizgi | 6b0fe29c6a3cd0dbebc518eb |
| 02.12 | 13:32 | UZUN | NDX TA uzun: trend kırıldı, eşik 28.100 | mum_beyaz | 6b0ff3aa8d0b249d43c0350b |
| 02.12 | 13:49 | CAGRI | MRVL capex varsayımı yanlış okunuyor, optik TAM | alinti | 6b0ff7cb2237210278fc4fa0 |
| 02.12 | 15:03 | ENES-HABER | AMD HPE Helios, Juniper ağ marjı | logo_yan | 6b10091ae982dcd4e47d9f50 |
| 02.12 | 16:12 | VERI-KORELASYON | QQQ-TLT korelasyon -0,19 | cizgi | 6b10195125f3f2f3dc97573e |
| 02.12 | 17:18 | AKIS | SNDK Şubat 105C OI 914->20.120 | akis-kart | 6b1028a267b1ec920283235e |
| 02.12 | 17:54 | ENES-HABER | Terafab 100 EUV ASML 40 Mr | logo_yan | 6b10310960a27615f9346049 |
| 02.12 | 18:48 | SONDAKIKA | ALAB -12 MRVL UALink yorumu | kart6-app | 6b103dbaf5d48b7418a311ec |
| 02.12 | 18:53 | TA | NDX 27.200 gün içi test takibi | ndx-30dk-mum | 6b103ee2d6a04e456ade6e54 |
| 02.12 | 19:59 | ENES-ISTEGI | IREN aylık 14-16 destek, ikili tepe hedefi | iren-aylik-log | 6b104e793097a9365729f972 |
| 02.12 | 20:40 | EGITICI | Opsiyon dönüş eşiği nedir QQQ 662,5 | kartsiz | 6b1050254974c2e1ff643a64 |
| 02.12 | 21:07 | ENES-HABER | SNDK CEO yeni NAND projesi yok | alinti-kart | 6b105e7031ffad8380f88072 |
| 02.12 | 21:36 | AKIS | HPQ bilanço sonrası akış, smart money yok | kartsiz | 6b1065329413c837ec042a66 |
| 02.12 | 21:42 | ENES-HABER | TrendForce NAND kontrat 4Q27 -20-25, SNDK CEO köprüsü | kartsiz | 6b10668fbf816da5070c4258 |
| 02.12 | 23:00 | BEKLENTI | CRM bilanço beklentisi 02.12 | logo | 6b1075ccab56a3562a311d15 |
| 02.12 | 23:15 | BEKLENTI | SNOW bilanço beklentisi 02.12 | logo | 6b1075ccacc99cdd412c8b45 |
| 02.12 | 23:30 | BEKLENTI | NTSK-AI bilanço beklentisi 02.12 | logo | 6b1075cd68e736b820bb1920 |
| 02.12 | 23:42 | AKIS | Teknoloji net akış call +14,6 put -81 | kart5-tablo | 6b107b83c2c213081ee81a0f |
| 03.12 | 00:12 | BILANCO-RAKAM | snowr 03.12 Enes rakamları + 2. kaynak | logo-tek | 6b1089b8a531cfd3a0c88767 |
| 03.12 | 00:18 | BILANCO-RAKAM | crmr 03.12 Enes rakamları + 2. kaynak | logo-tek | 6b1089cea531cfd3a0c892b5 |
| 03.12 | 00:23 | ENES-HABER | sm 03.12 Enes rakamları + 2. kaynak | logo-yan | 6b1089f4801c4f3cc4125c48 |
| 03.12 | 00:28 | BILANCO-RAKAM | NTSK 3Ç sonuç | logo-tek | 6b108a2ca531cfd3a0c8b564 |
| 03.12 | 00:19 | SONDAKIKA | CRM OpenAI ChatGPTforce | logo-tek | 6b108b50bc4bf87df5d5d45b |
| 03.12 | 00:20 | SONDAKIKA | NBIS Jane Street 13G %5,8 | logo-tek | 6b108b76a531cfd3a0c96501 |
| 03.12 | 00:32 | BILANCO-NEDEN | CRM-neden--10 | logo-tek | 6b108e24a531cfd3a0cac8aa |
| 03.12 | 00:32 | BILANCO-RAKAM | AI-2Ç-sonuç | logo-tek | 6b108e43801c4f3cc4148da5 |
| 03.12 | 00:32 | BILANCO-DUSUNCE | SNOW-düşünce | logo-tek | 6b108e6a801c4f3cc4149cb8 |
| 03.12 | 00:37 | HABER | SNOW CFO değişimi | A | 6b108f83625246225f32f0ae |
| 03.12 | 00:37 | HABER | NTSK CFO + AWS | A | 6b108f8462d1ed70f77bb542 |
| 03.12 | 00:37 | BILANCO-TOPLU | 02.12 toplu sonuç | A | 6b108f879850d5cafe6cc12e |
| 03.12 | 10:31 | GUNUN-OLAYLARI | 03.12 günün olayları | E | 6b111ac7f2ff418fa8bebb59 |
| 03.12 | 11:05 | BILANCO-CAGRI | SNOW-çağrı | A | 6b111e7a5e9ca1697740743f |
| 03.12 | 11:30 | BILANCO-CAGRI | CRM-çağrı | A | 6b111e7a5e9ca1697740748b |
| 03.12 | 11:01 | KORKU | korku 32;4 yerinde | C | ENES-ELLE |
| 03.12 | 11:03 | GUNUN-BASLIKLARI | vadeliler karışık SNOW/CRM ayrışma | F | ENES-ELLE |
| 03.12 | 11:30 | AKIS | NVDA Ocak27 165C OI 18 gün | akis-kart | ENES-ELLE |
| 03.12 | 12:40 | FED-TAHVIL | Fed 9 Aralık artış fiyatlı; nokta tahmini | kart5-tablo | ENES-ELLE |
| 03.12 | 13:50 | SONDAKIKA | NVDA DOJ celp; hedef degil tanik; Kongre ihracat riski | app-grafik | ENES-ELLE |
| 03.12 | 14:50 | SONDAKIKA | MU Goldman Nötr->Buy; hedef 1.250->1.100 | app-grafik | 6b1153b66b5fa474019fc646 |
| 03.12 | 15:10 | SONDAKIKA | [A:iddia] NET Cloudflare Prince RSA eliptik eğri uyarısı | logo-tek | ENES-ELLE |
| 03.12 | 16:19 | SONDAKIKA | MRNA NVDA sunucu (UBS) | logo-cift | 6b116c3f50865cf0573b5c3e |
| 03.12 | 16:19 | SONDAKIKA | HOOD kripto satisi | logo-tek | 6b116c4150865cf0573b60a7 |
| 03.12 | 16:41 | SONDAKIKA | ONDS Omnisys BRO + Regna AI | logo-yan | 6b117153b513ce20871f4af6 |
| 03.12 | 16:58 | GEX | SPY QQQ gex seviyeleri | kiyas | ENES-ELLE |
| 03.12 | 17:52 | SONDAKIKA | Siber hisseler acilis +11 NSA CISA kuantum uyarisi | logo-yan | 6b1181f9b513ce20872927ca |
| 03.12 | 18:03 | VERI-MAKRO | ISM hizmet kasim 55;8 yeni siparis 61;9 istihdam daralma | k4_sutun | 6b1184ae0e91d24230d74c67 |
| 03.12 | 19:10 | BILANCO-ANALIZ | CRM Q3 rekor gelir ama Q4 rehberi beklenti alti | logo-tek | 6b1192d6a755999dbefe860b |
| 03.12 | 19:12 | SONDAKIKA | Siber rali genisledi PANW OKTA | logo-tek | 6b1192ee0e4296bf98f74091 |
| 03.12 | 19:35 | SONDAKIKA | NVDA Huang Senato ifadesi cip kacakciligi | logo-tek | 6b119982cdbf63cbfa260316 |
| 03.12 | 19:40 | SONDAKIKA | META telefon benzeri cihaz (Bosworth Bloomberg Power On) | logo-yan | 6b119b0acdbf63cbfa26f131 |
| 03.12 | 19:50 | SEKTOR | Sektor akisi 03.12 Teknoloji (XLK) | logo-yan | 6b119b520d0c71d806744d30 |
| 03.12 | 22:02 | SONDAKIKA | NBIS Rosenblatt al notu +%11 | KISA | 6b11bc933e44cf15b9857b21 |
| 03.12 | 22:02 | SONDAKIKA | BTC 51k NSA sifreleme uyarisi COIN MSTR dusus | KISA | 6b11bc963e44cf15b9857c64 |
| 03.12 | 22:48 | BILANCO | PATH bilanco beklentisi | KISA | 6b11c77ba00cc1d0fe0e9380 |
| 03.12 | 23:20 | BILANCO | S bilanco beklentisi | KISA | 6b11c77ebc1152233c79c74a |
| 04.12 | 00:22 | BILANCO | S Q3 FY27 sonuc | KISA | 6b11dd9625d7cee822b16d7b |
| 04.12 | 00:22 | BILANCO | PATH Q3 FY27 sonuc | KISA | 6b11dd99e68d7d88b9f3e545 |
| 04.12 | 01:30 | BILANCO | PATH rehber + S teyit; PATH/S gorus taslaklari Enes'e | rehber blogu, ENES kutusu | 6b11ea46229a54eca2faed44 |
| 04.12 | 10:47 | BILANCO-CAGRI | PATH gorusme: kur + uzayan satis suresi | logo, 2p | 6b126fdf8bc82fb2c615e846 |
| 04.12 | 11:20 | BILANCO-CAGRI | S gorusme: sifreleme; uc nokta rolu | logo, 3p | 6b126fe2d6295805229a4b9d |
| 09.12 | 14:07 | SORU | NVDA 10-Q son gün; eklediniz mi bekliyor musunuz [E soru] | yok | 6b1936810c15b93086664d00 |
| 09.12 | 16:07 | TARIHSEL | Fed karar günleri 2026: 7'de 6 SPY eksi; ort -%0;62 [viral tetik Mr_Derivatives; kendi verimizle] | yok | 6b19527766e033f734f8b75a |
| 09.12 | 16:09 | GEX | QQQ premarket 646;45 put duvarı 648 ve dönüş 649;2 altında; Fed günü | yok | 6b1952db79afa38de3096e0b |
| 09.12 | 16:19 | TEKNIK | MRVL 26 yıllık boyun çizgisi geri testi ~144; çeyreklik grafik [Enes istedi; MarketMaestro1 ilhamı] | fiyat | 6b195575d0db9e9db4580de1 |
| 09.12 | 16:55 | SONDAKIKA | WFC AI kredi limiti; kredi büyümesinin %10-12'si AI; CRWV NBIS tahvil | yok | 6b19596c413e1cefeb0de3ae |
| 09.12 | 18:16 | BILANCO-BEKLENTI | AVGO 4Ç beklenti: gelir 34;9; YZ 21;7 rehber; HBK 3;83; marj %73; opsiyon ±%9;1 | kart | 6b1970ce4ea74a83e0025f5c |
| 09.12 | 19:07 | SEKTOR | MU +%11 geri alım yasağı kalktı; 35 mr$ yetki; call/put prim 654/357 [seri_bellek; dünkü tweetin takibi] | logo | 6b197cc20ec17deb39ec5630 |
| 09.12 | 22:04 | FED | Fed +25 bp 4;00-4;25 oy birliği; 2027 iki artırım | foto | 6b19a6315a3ac088e65ccc5b |
| 10.12 | 00:08 | BILANCO-RAKAM | ADBE mali 2026 4C rakam | logo | 6b19c35aa7edc30928c581bb |
| 10.12 | 00:17 | BILANCO-RAKAM | AVGO mali 2026 4C rakam | logo | 6b19c54eb612582ec323156b |
| 10.12 | 00:23 | BILANCO-ANALIZ | ADBE 2027 ARR rehberi | logo | 6b19c6defc2463bb7bc26d9d |
| 10.12 | 00:33 | BILANCO-ANALIZ | AVGO YZ rehberi ve alacaklar | logo | 6b19c90ffc2463bb7bc304f9 |
| 10.12 | 00:47 | SONDAKIKA | NVDA 10-Q dosyalandi | logo | 6b19cc56a176b4051a368b91 |
| 10.12 | 00:48 | SONDAKIKA | NVDA 10-Q Tayvan ceza riski [alinti] | yok | 6b19cca1493e37a93400667b |
| 10.12 | 10:30 | GUNUN-OLAYLARI | gunun olaylari 10.12 | sabit | 6b1a4f8feaf8fcd7acadfe49 |
| 10.12 | 12:05 | HABER | TSM Kasim satislari | logo | 6b1a5d9f563a660e27a73ce7 |
| 10.12 | 12:20 | TEZ | Nscale durdu NBIS etkisi | logo | 6b1a6be965cd15da0353834d |
| 10.12 | 13:10 | HABER | YMTC dort fabrika SNDK | logo | 6b1a7a7719d3d7db34a34e39 |
| 10.12 | 13:35 | SORU | Fed 2027 kac artirim [E soru] | foto | 6b1a7a96b22625cef2b0f784 |
| 10.12 | 14:07 | VIRAL | NVDA Cin karaborsa B300 2.7 mn [alinti] oran 0.8 | yok | 6b1a87e082ad3202d45a1f33 |
| 10.12 | 15:07 | BILANCO-RAKAM | CIEN mali 2026 4C rakam | logo | 6b1a95ed3abaaa22bacce91c |
| 10.12 | 15:22 | BILANCO-ANALIZ | CIEN stok zarari ve 2027 rehberi | logo | 6b1a969d3abaaa22bacd5226 |
| 10.12 | 16:32 | SONDAKIKA | Kasim TUFE beklentiyle ayni | logo | 6b1aa9cb10743a008f02e77a |
| 10.12 | 17:37 | SONDAKIKA | Trump Huang destek siniri NVDA | logo | 6b1ab906e8f515f509837d77 |
| 10.12 | 19:37 | SONDAKIKA | TSLA Cybercab Miami UBS 4500 arac | logo | 6b1ad52a8ca816b7a6308778 |
| 10.12 | 19:52 | SONDAKIKA | ABD Siber Komutanligi hacklendi S FTNT PANW | logo | 6b1ad8ab7f20d0980dfd6340 |
| 10.12 | 21:22 | TARIHSEL | QQQ bu yil 10. kez -2.5 ustu dusus gunu sonrasi | logo | 6b1aedecab704ba41572c257 |
| 10.12 | 21:52 | SONDAKIKA | NVDA yurt dışı bulut şirketlerine çipi satmayıp kiralamayı planlıyor; Huang ifadesi | logo | 6b1af501200229e2e5b35d54 |
| 10.12 | 22:30 | TEZ | Musk bellek F/K yorumu; MU ve SNDK ucuzluğu; veri merkezi finansman riski | logo | 6b1afdde625585b8a1c91363 |
| 11.12 | 10:07 | GUNAYDIN | Günaydın; dünkü satış abartılı | yok | 6b1ba144623bb28540523397 |
| 11.12 | 12:05 | TARIHSEL | VIX 26;23; 2008'den beri en yüksek yıl sonu kapanışı adayı; 2018 sonrası QQQ +%39 | logo | 6b1ba230f8a960ad80f3d0e2 |
| 11.12 | 14:09 | HABER | Jefferies NET Al; hedef 500; 430 call 3;9 Mn; düşüş yönetim kaynaklı | logo | 6b1bd9d3baead1aa1bfea507 |
| 11.12 | 19:05 | TARIHSEL | NVDA zirveden -%49; 8. %45+ düşüş; önceki 7'de 1 yıl sonra 4 yukarı; ortanca +%46 | logo | 6b1c151a5bf857259f13e6d2 |
| 11.12 | 19:07 | HABER | JPM 2027 YZ capex 1;4 trilyon $ (2026 753 Mr) | logo | 6b1c1fa1493a6639d480d757 |
| 11.12 | 19:21 | HABER | Petrol -%6; 77 $ altı; 10 yıllık %4;86; Fed ocak artırım gerekçesi | logo | 6b1c23042db604a5088d4094 |
| 15.12 | 01:15 | BILANCO-ANALIZ | $ORCL mali 27 2Ç bilanço: rakam+analiz tek tweet (RPO 664->638; FCF -24;4) | logo | 6b206a6d48a3319c55ffa416 |
| 15.12 | 10:08 | GUNAYDIN | Günaydın; Salı başladı | yok | 6b20e74e74ffe4dab461d30a |
| 15.12 | 12:45 | VIRAL | NVDA Çin 4 model sevkiyat duraklatma [kendi] viral_bul wallstengine | logo | 6b210bbed3d7766111932a22 |
| 15.12 | 12:50 | VIRAL | BofA aralık FMS nakit 3;5 [kendi] wallstengine | logo | 6b210be458b62afa442fc029 |
| 15.12 | 13:05 | SONDAKIKA | ORCL çağrı: 110 Mr ertelenen nakit; vendor finansman | logo | 6b210c3e86ed1d82475b3fb5 |
| 15.12 | 13:10 | VADELI | ABD vadelileri yükselişte S&P 500 %0;59 Nasdaq 100 %0;59 | sabit | 6b2111951b3609f77ca1e62d |
| 15.12 | 13:35 | AKIS | AMZN karanlık havuz 1;58 mn hisse 405 mn $ blok | kart | 6b2111d31b3609f77ca1f514 |
| 15.12 | 13:30 | VERI | NAND vs DRAM değerleme: SNDK 3;0 MU 4;2 kat | logo-yan | 6b2116cb63a53c94137ffed9 |
| 15.12 | 14:50 | INSIDER | $CLF CEO+CFO 100'er bin hisse açık piyasa alım | logo | 6b21265f189bd94cb90d35ad |
| 15.12 | 14:55 | VIRAL | [alinti] $TSLA AB 27 ülke Assisted Driving oylaması | alinti | 6b2126831900d488d19ac03e |
| 15.12 | 16:08 | SONDAKIKA | $PFE FY27 rehber EPS 2;70-2;90 (bekl 2;95); gelir 58-61 | logo | 6b213b9c4cf9744b83bf0a7d |
| 15.12 | 16:09 | VIRAL | $MET Group Benefits veri ihlali SEC [kendi] oran 16.5 | logo | 6b213ba0e1a1ca8c1a9471c1 |
| 15.12 | 16:33 | VERI | ABD kasım ÜFE: manşet -0;1% aylık; çekirdek 0;4% (beklenti 0;2%) | logo | 6b21419d33fce54b328764d5 |
| 15.12 | 16:45 | SONDAKIKA | $PLAY Q3 sonrası %19; tasarruf hedefi 15→45 milyon $ | logo | 6b21428cfa4786e10719b338 |
| 15.12 | 19:21 | SONDAKIKA | $NVDA zirveden ~%50; 120 altı; 34/48 seans kırmızı | logo | 6b21690f2b8294be757da53d |
| 15.12 | 19:43 | VERI | $SPY zirveden %10;7; $QQQ %16;5 aşağı (alıntı Mr_Derivatives) | alinti | 6b216912063e298edf1b1c50 |
| 15.12 | 20:06 | SONDAKIKA | $TSLA-$SPCX birleşme bitti; 475$ Ives; 400x çarpan | logo | 6b2169122b8294be757da542 |
| 15.12 | 20:37 | AKIS | NVDA 17.12.2027 120 put 4;4 mn $ ask %100 (UW balina) | kart | 6b217ad1fa8d7040bdd593f5 |
| 15.12 | 20:38 | INSIDER | LMND Wininger 28.000 hisse 1;01 mn $ Form 4 alım | logo | 6b217afcdd9e454c6cdf6101 |
| 15.12 | 21:49 | AKIS | SPCX karanlık havuz 999.300 hisse 148;1 mn $ blok | logo | 6b218b6b93c5b5ab8e471361 |
| 15.12 | 22:07 | BEKLENTI | Yarın perakende satışlar; PMI; JBL ve LEN bilanço beklenen hareket | logo | 6b218fed8d03dfd0b222a9af |
| 15.12 | 22:08 | VIRAL | [kendi] BofA 2027 çip listesi; COHR al yükseltme (viral_bul 1.0) | logo | 6b219010f3e0f254b8fc9214 |
| 15.12 | 23:36 | SONDAKIKA | RKLB Iridium FCC onayı (alıntı) | alinti | 6b21a4e962f2d14a9b00b19b |
| 15.12 | 23:50 | SONDAKIKA | ORCL 15;7 mr tedarikçi finansmanı arkasında NVDA iddiası | logo | 6b21a4f162f2d14a9b00b221 |
| 16.12 | 10:03 | GUNAYDIN | Günaydın | yok | 6b22379485f64a73a3a56f25 |
| 16.12 | 10:04 | SONDAKIKA | Trump-Xi çip işbirliği; NVDA gece seansı %1;1 | logo | 6b2237e5ade794bd06ae352f |
| 16.12 | 10:07 | VIRAL | $STM $AMZN lazer anlaşması; gece +%5;1 (alıntı) | alinti | 6b2238ae85f64a73a3a60712 |
| 16.12 | 10:25 | AKIS | $MU bilanço öncesi 46;5 mn $ put alışı | logo | 6b2238b6ad98db79675b3b34 |
| 16.12 | 11:39 | SONDAKIKA | $GOOGL tarafında yeni nesil yapay zekâ çipi TPUv9 için seri  | alinti | 6b224d8ed2119598fa42b205 |
| 16.12 | 12:09 | VIRAL | $NBIS ve $IREN altyapısını kullanan Baseten; büyük bulut şir | alinti | 6b224d8fdce9e2108cf37c11 |
| 16.12 | 13:09 | VIRAL | $META; yapay zekâ ürünü Muse'u Hindistan'da kullanıma açtı.  | alinti | 6b2262a20a8d40d498ce7700 |
| 16.12 | 13:39 | SONDAKIKA | %15 oranında Samsung hissesi talebi gündemde. FT'ye göre ABD | alinti | 6b2262a32991220855a0ddfa |
| 16.12 | 14:39 | SONDAKIKA | $NET tarafındaki 8;6 milyar dolarlık yapay zekâ anlaşmasının | logo | 6b2277d649baafa0cb883efc |
| 16.12 | 15:09 | SONDAKIKA | $TSM Teksas'ta 22;6 milyar dolarlık yeni bir çip üretim yerl | logo | 6b2277d749baafa0cb883efe |
| 16.12 | 16:09 | VERI | $JBL son çeyrekte 12;55 milyar dolar gelir açıkladı; beklent | logo | 6b228ced9fca6025d09a4a21 |
| 16.12 | 16:39 | SONDAKIKA | $UNH; 2027 sonuna kadar tıbben gerekli ön onay başvurularını | logo | 6b228cee44b66d63ec8c4de8 |
| 16.12 | 17:39 | SONDAKIKA | $AAPL ve $MU; 5G modemleri için ABD'de bellek üretmek üzere  | logo | 6b22a20d66e21c629ae995eb |
| 16.12 | 18:09 | SONDAKIKA | $WULF; New York'ta 168 MW'lık yapay zeka veri merkezini devr | logo | 6b22a20ea6454a97727a9ff3 |
| 16.12 | 19:09 | VERI | $SNDK mali 2027 kâr beklentisinin yalnızca 2;9 katından işle | logo | 6b22b72172ac5a2e507efcbf |
| 16.12 | 19:39 | VERI | $GOOGL 2027 kâr beklentisinin 17;6 katından; $AMZN ise 23;5  | logo | 6b22b7228014a41d8daac260 |
| 16.12 | 19:42 | SONDAKIKA | $ANT ve $ARM; 1 yıldır birlikte geliştirdikleri standardı la | logo | 6b22becfa1a061ab95c213a9 |
| 16.12 | 20:40 | VERI | $VRT 14 Mayıs'tan 14 Aralık'a kadar %55 düştü; ama üçüncü çe | logo | 6b22cc691ef302c1842eebb1 |
| 16.12 | 21:10 | SONDAKIKA | Anthropic ($ANT); Nvidia ($NVDA) çipi almak için 17 milyar d | logo | 6b22cc691ef302c1842eed8e |
| 17.12 | 10:10 | VERI | 200 milyar dolarlık yapay zeka çipi depolarda kullanılmayı b | alinti | 6b238a60f2e4ce8c6e68f900 |
| 17.12 | 10:40 | VERI | $MU 17 Aralık'ta ABD kapanışından sonra bilanço açıklıyor: b | logo | 6b238a614de1011d29045320 |
| 17.12 | 11:39 | VERI | $MU için DRAM gelir tahmini bu çeyrek 45;3 milyar dolar; son | logo | 6b239f2d92ff9b69bfb1ea2f |
| 17.12 | 12:09 | VERI | $ORCL gelir ve EPS beklentisini geçti; rehberi yukarı aldı a | logo | 6b239f2e92ff9b69bfb1ea30 |
| 17.12 | 12:48 | SONDAKIKA | Elon Musk; $SPCX'ın Broadcom ($AVGO) ile kendi yapay zekâ çi | logo | 6b23af3f087dd1880710b56a |
| 17.12 | 13:09 | VERI | Dell ($DELL) 11 Aralık'ta %8;85 düşüp 300;80 dolara indi; Br | logo | 6b23b44c048c522fefc3f1ad |
| 17.12 | 13:39 | SONDAKIKA | $SNDK gibi NAND üreten $SKHY'ın Başkanı Kwak Noh-jung; belle | alinti | 6b23b44d048c522fefc3f1ae |
| 17.12 | 14:40 | SONDAKIKA | Piyasa öncesinde $LRCX %5;0; $SNDK %5;0 ve $AMAT %4;2 yüksel | logo | 6b23c995d0d4789600f85fb2 |
| 17.12 | 15:10 | SONDAKIKA | Nvidia ($NVDA); Ticaret Bakanı Lutnick'in bugün Senato Banka | logo | 6b23c995a74c78c07884ebc1 |
| 17.12 | 14:46 | SONDAKIKA | Amazon ($AMZN) CEO'su Andy Jassy; AWS'nin yıllık gelirinin 1 | logo | 6b23caff8fde0c19420b370b |
| 17.12 | 16:10 | SONDAKIKA | IREN ($IREN) ilk yönetilen yapay zekâ bulut kümesini British | logo | 6b23dea201454e4db358968c |
| 17.12 | 16:40 | SONDAKIKA | Moderna ($MRNA) ve Merck ($MRK) kişiye özel kanser aşısını K | logo | 6b23dea3299c912464e4a5d2 |
| 17.12 | 17:40 | SONDAKIKA | Micron ($MU); Wolfspeed ($WOLF) ile 600 milyon dolarlık stra | alinti | 6b23f3a9df6b24cbe647a8b2 |
| 17.12 | 18:10 | SONDAKIKA | $NBIS eylülde GPU'lar için canlı anlık fiyat uygulamasını du | logo | 6b23f3a9d61e4070028e29b1 |
| 17.12 | 19:10 | SONDAKIKA | Nvidia ($NVDA) bugün yaklaşık %9 yükselip piyasa değerine ya | logo | 6b2408afb3471151f16b19e3 |
| 17.12 | 19:40 | VERI | Morgan Stanley'e göre 2027 sonunda Google ($GOOGL) hesaplama | logo | 6b2408b0587a3358294b82b3 |
| 17.12 | 20:40 | SONDAKIKA | Cipher ($CIFR) bugün yaklaşık %18 yükseldi; çünkü Teksas'tak | logo | 6b241de0917ccef3f2e58a46 |
| 17.12 | 21:10 | VERI | Cisco ($CSCO) yönetimi; 25 ürün ailesinin desteğinin bittiği | logo | 6b241de1e535da71b75770a7 |
| 17.12 | 22:10 | SONDAKIKA | Oracle ($ORCL) için OpenAI'ın New Mexico'da kurduğu 165 mily | logo | 6b2432f8b5fafaab5ff66438 |
| 17.12 | 22:40 | SONDAKIKA | FCC; "hafif lisanslama" düzenlemesini 3-0 oyla onayladı. Ope | logo | 6b2432f9b5fafaab5ff66634 |
| 17.12 | 23:39 | SONDAKIKA | Nvidia ($NVDA); Vera Rubin 200 çipleri için bulut sağlayıcıl | logo | 6b2447f127adaf6de52af1e4 |
| 17.12 | 00:09 | SONDAKIKA | Micron ($MU) bilanço açıklamasına girerken son 4 haftada %50 | logo | 6b2447f2d7349bdc42905507 |
| 18.12 | 10:09 | VERI | $NVDA 17 Aralık'ta tek günde yaklaşık %11;8 yükselip 137;77  | logo | 6b24db8f87fe2d6a4473a884 |
| 18.12 | 10:39 | VERI | $CIEN 10 Aralık bilançosunda 128 milyon dolarlık tek seferli | logo | 6b24db9093eccca857bc02a4 |
| 18.12 | 11:40 | VIRAL | $COHR $MRVL $STM: Trendforce projeksiyonuna göre sürekli (CW | alinti | 6b24f0cb081fd37b14b33a7f |
| 18.12 | 12:10 | VERI | $ORCL $CBRS: OpenAI'ın yıllık gelir hızı Kasım sonunda yakla | logo | 6b24f0cb93eccca857c32f3f |
| 18.12 | 14:40 | VERI | 18 Aralık Cuma günü yılın son çeyreklik vadesi geldi ve hiss | logo | 6b251af718f908a548cdcfea |
| 18.12 | 15:10 | SONDAKIKA | $DRI ve $WGO bugün ABD saatiyle 07:00'de; $CCL ise 09:15'te  | alinti | 6b251af8897aab219c55f708 |
| 18.12 | 21:51 | SONDAKIKA | $NVDA yönetim kurulu Kongre'ye; Jensen Huang'ı CEO olarak ge | logo | 6b25801d44cf8408dadbf6c7 |
| 18.12 | 22:21 | VERI | $NVDA çiplerini 5 yıl kiralayarak; doğrudan satmaya göre yak | logo | 6b25801e6fd6c774bcc18e66 |
| 18.12 | 22:09 | VIRAL | $IREN: ERCOT kayıtlarında Childress 600 MW yerine 750 MW ola | alinti | 6b2584642b182f5020bfe781 |
| 18.12 | 22:39 | SONDAKIKA | $ASTS: Rakuten Mobile; Japonya düzenleyicisinden 2 GHz S-ban | logo | 6b2584642b182f5020bfe782 |
| 18.12 | 23:39 | SONDAKIKA | $MU; bellek tarihinin en iyi çeyreği olarak anlatılan bir bi | logo | 6b25996ebbeddcdd50495074 |
| 18.12 | 00:09 | SONDAKIKA | $RKLB; 266 milyon dolarlık Uzay Kuvvetleri sözleşmesi kapsam | logo | 6b25996fbbeddcdd50495076 |
| 19.12 | 10:10 | SONDAKIKA | $NBIS; yeni data center onaylamayı durdurmuş bir ilçede 50 M | alinti | 6b262d30b69b913abbab5287 |
| 19.12 | 10:40 | SONDAKIKA | $ASTS; 16 Aralık'ta 17 FCC yetkilisiyle görüşüp yeni nesil u | logo | 6b262d3126775268ff33400a |
| 19.12 | 11:40 | VERI | $NVDA'nın 10-Q'sunda azami garanti yükü 118 milyar dolar ve  | logo | 6b26424f4d1fecd24a98805e |
| 19.12 | 12:10 | SONDAKIKA | $NBIS; yeni veri merkezi onaylamayı durduran bir ilçede 50 M | logo | 6b264250d0c4ec9f2a495a8f |
| 19.12 | 13:10 | SONDAKIKA | $NVDA 140 doların üzerine çıkarak Salı günkü dipten %20 yüks | logo | 6b265797b69b913abbba436b |
| 19.12 | 15:16 | VERI | $APP'te 2026'nın ilk dokuz ayında kurulum sayısı yüzde 7 aza | logo | 6b266c65a35e6e409dbeae7c |
| 19.12 | 15:48 | SONDAKIKA | $RKLB; Iridium satın alımının tamamlandığını duyurdu ve hiss | logo | 6b266c6526775268ff49eefc |
| 19.12 | 14:58 | SONDAKIKA | ABD Senatosu NASA Yetkilendirme Yasası'nı (H.R. 7273) oybirl | alinti | 6b266f244d1fecd24aa910da |
| 19.12 | 15:27 | VIRAL | Anthropic ($ANT) büyümesi ve Claude gerçekten etkileyici. Am | logo | 6b2676f3b69b913abbc59500 |
| 19.12 | 19:35 | VERI | $JPM'e göre yapay zekâ ağ ekipmanı pazarı (anahtar; yönlendi | logo | 6b26ac83c7a6e541bdd3745a |
