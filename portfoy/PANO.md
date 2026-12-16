# PANO (OTOMATİK · 16.12.2026 20:32 · kod/pano.py; elle düzenlenmez)

## Tez olasılıkları (OTOMATİK: kod/pano.py ← veri/tezler.csv; elle düzenlenmez · eşik: ≥80 artır · 50-80 tut · <50 azalt · <30 çık)
Senaryolar: Baz %46 · Boğa %19 · Ayı %31 · Kuyruk %4
Makro: Fed 1-2 artışla durur 67 · Kredi stresi neocloud + ORCL ile sınırlı (HY <%4) 52 (izlemede)
Sektör: Optik darboğaz 2027 boyunca sürer 75 · Bağlantı çiplerinde kısıt ve fiyatlama gücü 67 · Güç ve soğutma darboğazı sürer 59 (izlemede) · AI hesaplamada kendi nakdiyle büyüyen kazanır 75 · Sunucu: AI siparişleri gelire döner 54 (izlemede) · Platformlar düşüşte dengeleyici 67 (izlemede)
Hisse: AMZN 67 (izlemede · finansman riski) · AVGO 72 (izlemede) · COHR 55 (izlemede · finansman riski) · CIEN 72 (izlemede) · VRT 62 (izlemede) · DELL 51 (izlemede) · SITM 60 · ALAB 61 (izlemede) · NVT 65 · RKLB 50 (izlemede · eşikte (K-002))

## Bekleyen kararlar
| id | konu | tarih | durum |
|---|---|---|---|
| BK-1 | Kalan %40 nakdin kullanımı | 2027-02-11 | bekliyor |
| BK-2 | RKLB ağırlığı (tez 50, eşikte; 15.12 öncesi 47) | 2027-02-26 | bekliyor |
| BK-3 | COHR ağırlığı (tez 55, finansman riski) | 2027-02-04 | bekliyor |

## Açık bilanço soruları: 102 (P1: 60) · ayrıntı veri/bilanco_sorulari.csv

## Tahvil panosu
| gösterge | son | 5g | eşik | aşıldı |
|---|---|---|---|---|
| 2y | 4.74 (2026-12-11) | -5 bp | - | - |
| 10y | 4.88 (2026-12-11) | -13 bp | 5.0 | hayır |
| 2y10y | 14.0 (2026-12-11) | -8.0 bp | - | - |
| 2y5y | -1.0 (2026-12-11) | - | - | - |
| HY_OAS | 3.76 (2026-12-10) | +21 bp | 4.0 | hayır |
| CCC_OAS | 1381.0 (2026-12-10) | +23.0 bp | 1500 | hayır |
| MOVE | 104.36 (2026-10-15) | - | 130 | hayır |
| reel10y | 2.8 (2026-12-10) | -10 bp | - | - |
| CRWV_getiri | 17.91 (2026-11-25) | - | 20.0 | hayır |
| 2y | 4.72 (2026-12-14) | -6 bp | - | - |
| 10y | 4.86 (2026-12-14) | -6 bp | 5.0 | hayır |
| 2y10y | 14.0 (2026-12-14) | +0.0 bp | - | - |
| 2y5y | -2.0 (2026-12-14) | - | - | - |
| HY_OAS | 3.8 (2026-12-11) | +25 bp | 4.0 | hayır |
| CCC_OAS | 1380.0 (2026-12-11) | +22.0 bp | 1500 | hayır |
| MOVE | 104.36 (2026-10-15) | - | 130 | hayır |
| reel10y | 2.79 (2026-12-11) | -11 bp | - | - |
| CRWV_getiri | 16.41 (2026-12-14) | - | 20.0 | hayır |
| 2y | 4.72 (2026-12-14) | -6 bp | - | - |
| 10y | 4.86 (2026-12-14) | -6 bp | 5.0 | hayır |
| 2y10y | 14.0 (2026-12-14) | +0.0 bp | - | - |
| 2y5y | -2.0 (2026-12-14) | - | - | - |
| HY_OAS | 3.85 (2026-12-14) | +20 bp | 4.0 | hayır |
| CCC_OAS | 1374.0 (2026-12-14) | +5.0 bp | 1500 | hayır |
| MOVE | 104.36 (2026-10-15) | - | 130 | hayır |
| reel10y | 2.78 (2026-12-14) | -3 bp | - | - |
| CRWV_getiri | 16.41 (2026-12-14) | - | 20.0 | hayır |

## Fiyat bandı
```
hisse tarih fiyat | baz_getiri ayi_getiri | pahaliya% ucuza% | durum
AMZN 2026-12-15 250.87 | +19.1% -14.7% | +10.8% -20.7% | bant içi
AVGO 2026-12-15 349.95 | +46.2% -4.2% | +36.0% -10.8% | bant içi
COHR 2026-12-15 251.19 | +30.1% -22.1% | +21.0% -27.5% | bant içi
CIEN 2026-12-15 245.79 | +28.1% -23.0% | +19.2% -28.4% | bant içi
VRT 2026-12-15 168.22 | +53.4% +0.3% | +42.7% -6.7% | bant içi
DELL 2026-12-15 298.30 | +22.5% -18.2% | +14.0% -23.9% | bant içi
SITM 2026-12-15 139.23 | +30.5% -22.0% | +21.4% -27.5% | bant içi
ALAB 2026-12-15 187.80 | +34.5% -22.7% | +25.1% -28.1% | bant içi
NVT 2026-12-15 109.31 | +41.6% -3.6% | +31.7% -10.3% | bant içi
RKLB 2026-12-15 57.02 | +6.0% -58.9% | -1.4% -61.8% | PAHALANDI
RKLB: bant F/S tabanlı (15.12); baz çarpan 22x yargıdır, 18x-26x arası pahalı eşik 47-65 $
```
