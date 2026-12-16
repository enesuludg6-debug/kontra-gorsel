# 09 · Tahmin karnesi

Her ölçülebilir tahmin buraya yazılır; kontrol tarihi gelince sonuç işlenir. Tahminler silinmez, değiştirilmez. Ayda bir isabet (Brier skoru = (olasılık − sonuç)², sonuç 1 ya da 0; düşük iyi) hesaplanır.

| # | Tarih | Tahmin | Olasılık | Kontrol tarihi | Sonuç | Not |
|---|---|---|---|---|---|---|
| 1 | 11.12.2026 | Fed 2027'de en fazla 2 artış yapıp durur (üst sınır ≤ %4,75) | %70 | 31.12.2027 | | Baz + boğa |
| 2 | 11.12.2026 | 27 Ocak 2027 FOMC'de 50 bp artış olmaz | %90 | 27.01.2027 | | |
| 3 | 11.12.2026 | S&P 500 2027 sonu 7.000-9.000 arasında | %55 | 31.12.2027 | | Baz senaryo bandı |
| 4 | 11.12.2026 | S&P 500 2027 sonu 5.700'ün altında (ayı) | %10 | 31.12.2027 | | Ayı senaryosunun uç hali |
| 5 | 11.12.2026 | En az bir büyük hiper ölçekli 2028 için %15 üstü capex büyümesi rehberi verir | %35 | 28.02.2027 | | Boğa tetikleyicisi |
| 6 | 11.12.2026 | CoreWeave teminatsız tahvil getirisi 2027 ilk yarısında %20'yi aşar | %30 | 30.06.2027 | | Ayı tetikleyicisi |
| 7 | 11.12.2026 | Kasım çekirdek PCE aylık ≤ %0,2 | %55 | 23.12.2026 | | Kasım çekirdek TÜFE %0,2 |
| 8 | 11.12.2026 | CIEN mali 2027 1. çeyrek geliri ≥ 1,80 mr $ (rehber 1,85 ± 0,05) | %80 | Mart 2027 | | |
| 9 | 11.12.2026 | COHR'un işletme nakdi Aralık çeyreğinde pozitife döner | %50 | 03.02.2027 | | Finansman tezi |
| 10 | 11.12.2026 | Portföy 12 ayda S&P 500'ü geçer | %60 | 11.12.2027 | | Beta 2,72, beklenti +%21 |
| 11 | 12.12.2026 | ICE BofA HY primi 29.01.2027'de %4'ün altında | %70 | 29.01.2027 | | 10.12: %3,76; kredi tezi 55 |
| 12 | 12.12.2026 | ORCL 14.12'de mali 2027 için ≥90 mr $ gelir tabanını korur | %75 | 15.12.2026 | DOĞRU (14.12: FY27 gelir >90 mr $ rehberi korundu; stockanalysis) | Finansman halkası testi |
| 13 | 12.12.2026 | 10 portföy hissesinden en az 7'sinde 2027 konsensüs EPS'si 12.03.2027'de bugünden (veri/revizyon.csv) yüksek | %60 | 12.03.2027 | | Şeytanın avukatı 1'in testi |

## İsabet kayıtları

- 12.12.2026 derin kontrol: vadesi gelen tahmin yok (ilki #7, 23.12.2026). Brier skoru hesaplanamadı (n=0); sistematik yanılgı ayarı yok. 3 yeni tahmin eklendi (#11-13).
| 14 | 13.12.2026 | Fed üst bandı 30.04.2027'de ≤ %4,75 (2 artış daha en fazla) | %65 | 30.04.2027 | | Muhakeme 20261213_makro_fed_tavan; değiştirir: Kasım çekirdek PCE ≥0,25 ve Aralık çekirdek TÜFE ≥0,30 |
| 15 | 13.12.2026 | VRT 10.02.2027'de 2027 organik satış büyümesi rehberi ≥ %15 verir | %62 | 10.02.2027 | | Muhakeme 20261213_sektor_guc_siparis_zirvesi (seviye büyür) |
| 16 | 13.12.2026 | COHR Aralık-26 çeyreği işletme nakdi ≥ 0 | %55 | 03.02.2027 | | Muhakeme 20261213_cohr_nakit_yakimi; K-002 kriteri (iki çeyrek negatif) olasılığı %35 |
| 17 | 13.12.2026 | RKLB Neutron ilk uçuşu 30.06.2027'ye kadar gerçekleşir | %38 | 30.06.2027 | | Muhakeme 20261213_rklb_neutron_seyrelme; 2027 içinde %72 |
| 18 | 14.12.2026 | 31.01.2027'de 10y <4,75 iken 2y/10y >+10 bp (uzun uç düşüşü dezenflasyon kaynaklı) | %55 | 31.01.2027 | | Muhakeme 20261214_makro_uzun_uc |
| 19 | 14.12.2026 | VRT Q4 2026 brüt marjı yıllık bazda artar | %65 | 10.02.2027 | | Muhakeme 20261214_sektor_fiyatlama_gucu |
| 20 | 14.12.2026 | RKLB 31.12.2027'ye kadar yeni ATM açmaz ve Iridium hariç hisse sayısı 12 ayda %10'u aşmaz | %65 | 31.12.2027 | | Muhakeme 20261214_rklb_seyrelme_soz_karnesi |
| 21 | 14.12.2026 | COHR Q2 FY27 (Aralık) sözleşme yükümlülüğü ≥600 mn $ ve işletme nakdi ≥0 | %30 | 03.02.2027 | | Nakit kartı 14.12 eki (müşteri nakdi capex'i finanse ediyor mu) |
| 22 | 14.12.2026 | ORCL 15.12 kapanışı 11.12 kapanışının (97,18 $) altında (bilanço tepkisi aşağı) | %55 | 15.12.2026 | YANLIŞ (15.12 kapanış 108,32 $; 11.12'ye göre +%11,5) | Enes'in bilanço bahsi sorusu; ima edilen hareket ±%12,6 (UW, 18.12 vade); gerekçe: finansman halkası cezalandırılıyor, capex/FCF baskısı; karşısı: aşırı karamsar konumlanma, art arda 4 beklenti aşımı |
| 23 | 15.12.2026 | 31.01.2027'de HY OAS <%4,0 ve ORCL 5y CDS <400 bp | %55 | 31.01.2027 | | Muhakeme 20261215_makro_kredi_yer_degistiriyor |
| 24 | 15.12.2026 | VRT Q4 2026 satışı ≥4,4 mr $ ve stok <3,29 mr $ | %45 | 10.02.2027 | | Muhakeme 20261215_sektor_vrt_stok; hazırlık okuması %60, iki şart birlikte %45 |
| 25 | 15.12.2026 | 27.01.2027 FOMC'de 25 bp artış | %78 | 27.01.2027 | | Üç sayı: biz 78 · piyasa 80 (FedWatch) · kurum 6/8 evet |
| 26 | 15.12.2026 | Kasım çekirdek ÜFE aylık ≤ %0,2 | %57 | 15.12.2026 | YANLIŞ (15.12: 0,4; BLS/FRED PPIFES 0,44) | Üç sayı: biz 57 · piyasa yok · kurum medyanı 0,2; olay görevi 17:15 işler |
| 27 | 15.12.2026 | RKLB 15.12.2027 kapanışı >61,2 $ (+%7,5) | %45 | 15.12.2027 | | Muhakeme 20261215_rklb_degerleme_carpani |
| 28 | 15.12.2026 | InP kıtlığı Aralık 2027'ye kadar sürer (ölçü: LITE karşılayamadığı talep oranı ≥%15) | %70 | 31.12.2027 | | Muhakeme 20261215_cohr_cao_inp |
| 29 | 15.12.2026 | Kasım çekirdek PCE aylık <%0,25 (0,2'ye yuvarlanır) | %52 | 23.12.2026 | | Üç sayı: biz 52 · piyasa bulunamadı · kurum: ÜFE sonrası Oxford 0,2, Capital Economics 0,26, Pantheon 0,26. Muhakeme 20261215_makro_ufe_cekirdek. #7 (≤0,2, %55) değiştirilmedi |

- 15.12.2026: #26 sonuçlandı, YANLIŞ. Brier (0,57 − 0)² = 0,325; piyasa olasılığı yoktu, kurum medyanı (0,2) da yanıldı. Tabloda olmayan yan tahmin: manşet ≤0,0 (%78) doğru.
| 30 | 15.12.2026 | OpenAI yıllıklandırılmış geliri 31.03.2027'ye kadar ≥60 mr $ (güvenilir basın) | %30 | 31.03.2027 | | Muhakeme 20261215_sektor_skydive_talep |
| 31 | 16.12.2026 | VRT 4Ç26 brüt marj (GAAP; aynı gün etiket düzeltmesi) ≥%36,5 ve ertelenmiş gelir >4.120 mn $ | %70 | 10.02.2027 | | Muhakeme 20261216_sektor_vrt_emtialasma |
| 32 | 16.12.2026 | AVGO 03.03 raporunda FY27 YZ geliri hedefi ≥125 mr $ ve üçüncü bir kalıntı değer garantisi yok | %75 | 03.03.2027 | | Muhakeme 20261216_avgo_garanti_marj |
| 33 | 16.12.2026 | AMZN 4Ç26 nakit capex <65 mr $ ve AWS büyümesi ≥%35 | %65 | 04.02.2027 | | Muhakeme 20261216_amzn_dengeleyici; nakit capex rehberi ~45-48 ima ediyor |
| 34 | 16.12.2026 | MU mali 2Ç27 gelir rehberi orta noktası, açıklanan mali 1Ç gelirinin üstünde | %80 | 17.12.2026 | | Muhakeme 20261216_bellek_nand_dram |
| 35 | 16.12.2026 | MU mali 2027 HBK'sı 16.12.2026 konsensüsünün (175,04 $) altında gerçekleşir | %60 | 30.09.2027 | | Aynı kart; dayanak beş döngülük 0-5 ay örüntüsü (n=5) |

- 16.12.2026: #22 sonuçlandı, YANLIŞ. Brier (0,55 − 0)² = 0,303. Ders: finansman korkusu zaten fiyattaydı; bilanço tepkisinde konumlanma (aşırı karamsarlık) ağırlığı düşük tutulmuştu.
| 36 | 16.12.2026 | Aralık 2027 çekirdek TÜFE yıllık ≥%3,5 | %17 | Ocak 2028 | | Üç sayı: biz 17 · piyasa bulunamadı · kurum medyanı %2,6 (SPF, SIFMA). Muhakeme 20261216_makro_cekirdek_tufe_2027 |
