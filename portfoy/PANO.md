# PANO (OTOMATİK · 14.12.2026 14:14 · kod/pano.py; elle düzenlenmez)

## Tez olasılıkları (OTOMATİK: kod/pano.py ← veri/tezler.csv; elle düzenlenmez · eşik: ≥80 artır · 50-80 tut · <50 azalt · <30 çık)
Senaryolar: Baz %46 · Boğa %19 · Ayı %31 · Kuyruk %4
Makro: Fed 1-2 artışla durur 67 · Kredi stresi neocloud ile sınırlı 52 (izlemede)
Sektör: Optik darboğaz 2027 boyunca sürer 75 · Bağlantı çiplerinde kısıt ve fiyatlama gücü 67 · Güç ve soğutma darboğazı sürer 59 (izlemede) · AI hesaplamada kendi nakdiyle büyüyen kazanır 75 · Sunucu: AI siparişleri gelire döner 54 (izlemede) · Platformlar düşüşte dengeleyici 70
Hisse: AMZN 70 · AVGO 75 · COHR 55 (izlemede · finansman riski) · CIEN 75 · VRT 62 (izlemede) · DELL 54 (sarsıldı (işlendi)) · SITM 60 · ALAB 64 (izlemede) · NVT 65 · RKLB 47 (izlemede · eşik altı (K-002))

## Bekleyen kararlar
| id | konu | tarih | durum |
|---|---|---|---|
| BK-1 | Kalan %40 nakdin kullanımı | 2027-02-11 | bekliyor |
| BK-2 | RKLB ağırlığı (tez 47, 08 §9 eşik altı) | 2027-02-26 | bekliyor |
| BK-3 | COHR ağırlığı (tez 55, finansman riski) | 2027-02-04 | bekliyor |

## Açık bilanço soruları: 27 (P1: 22) · ayrıntı veri/bilanco_sorulari.csv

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

## Fiyat bandı
```
hisse tarih fiyat | baz_getiri ayi_getiri | pahaliya% ucuza% | durum
AMZN 2026-12-11 252.39 | +18.4% -15.2% | +10.1% -21.2% | bant içi
AVGO 2026-12-11 350.80 | +45.9% -4.4% | +35.7% -11.1% | bant içi
COHR 2026-12-11 255.83 | +27.7% -23.5% | +18.8% -28.9% | bant içi
CIEN 2026-12-11 243.01 | +29.6% -22.1% | +20.6% -27.6% | bant içi
VRT 2026-12-11 172.29 | +49.7% -2.0% | +39.3% -8.9% | bant içi
DELL 2026-12-11 300.80 | +21.5% -18.9% | +13.0% -24.5% | bant içi
SITM 2026-12-11 147.71 | +23.0% -26.5% | +14.4% -31.6% | bant içi
ALAB 2026-12-11 187.07 | +35.0% -22.4% | +25.6% -27.8% | bant içi
NVT 2026-12-11 110.49 | +40.1% -4.7% | +30.3% -11.3% | bant içi
RKLB: bant yok (F/S tabanlı; hisse defteri oturum 4'te kurulacak)
```
