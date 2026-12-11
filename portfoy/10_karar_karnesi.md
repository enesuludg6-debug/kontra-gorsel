# 10 · Karar karnesi ve gölge portföyler

Amaç: sistemin doğru yerde fikir değiştirip değiştirmediğini, doğru yerde savunup savunmadığını ölçmek ve eşikleri buna göre ayarlamak (Enes 11.12.2026 16:42).

## Nasıl çalışır

1. Her karar için `kararlar/` altında kart (şablon `kararlar/SABLON.md`), alternatifiyle birlikte.
2. Her kararın alternatifi `veri/golge_portfoyler.json`'da gölge portföy olarak izlenir. `python3 kod/golge.py` güncel fiyatlarla (veri/closes.csv) başlangıçtan bu yana getirileri hesaplar.
3. Her genel kontrolde gölge tablosu güncellenir; vadesi gelen kartların (1, 3, 6 ay) sonuç bölümü doldurulur.
4. Karne üç ayrı isabet tutar:
   - **Değiştir kararları:** değişiklik sonrası portföy, değişiklik yapılmamış gölgeden iyi mi?
   - **Tut/savun kararları:** tuttuğumuz hisse/sektör, önerilen alternatiften iyi mi?
   - **Enes ile Claude:** Enes'in kendi kararları ile Claude'un önerisi, hangisi daha isabetli?
5. **Eşik ayarı (çeyreklik):** Değiştir kararlarının isabeti %50'nin altındaysa olasılık eşikleri sıkılaştırılır (daha fazla kanıt istenir); tut kararlarının isabeti %50'nin altındaysa gevşetilir (daha erken değiştirilir). Ayar `08` §9'a ve günlüğe yazılır. En az 5 karar birikmeden ayar yapılmaz.

## Karne (vadesi gelen kararlar burada toplanır)

| Kart | Tür | Kim | 1 ay | 3 ay | 6 ay | Doğru muydu |
|---|---|---|---|---|---|---|
| K-001 | Kurma + ayar | Enes (Claude önerisine yakın) | | | | |
| K-002 | Tut (RKLB, COHR) | Enes (Claude farklı önerdi) | | | | |

## Gölge portföyler (başlangıç 10.12.2026 kapanışı)

| Ad | Ne | Getiri (başlangıçtan) | Son güncelleme |
|---|---|---|---|
| gercek_hedef | Güncel hedef portföy (04) | %0 | 10.12.2026 |
| enes_ilk_hali | AMZN 15 / SITM 10 hali | %0 | 10.12.2026 |
| claude_b_onerisi | Claude'un (b) önerisi | %0 | 10.12.2026 |
| enes_rklb_cohr_vs_claude | RKLB 5, COHR 4; boşalan 11 puan AMZN (+5) ve CIEN (+6) | %0 | 10.12.2026 |
| esit_hedef | Sektör hedefleri, sektör içi eşit | %0 | 10.12.2026 |
| eski_portfoy | CBRS, RKLB, VRT, DOCN, BE, COHR, SITM eşit | %0 | 10.12.2026 |
| SPY | Kıyas | %0 | 10.12.2026 |
