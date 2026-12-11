# 06 · Güncelleme protokolü

## Ne zaman bakılır

- **Olay bazlı (zorunlu):** `04_portfoy_ve_tezler.md` bölüm 5'teki her tarih (ÜFE, PCE, TÜFE, FOMC, portföy hisselerinin bilançosu), CoreWeave/HY primi eşikleri, Brent 100 $.
- **Haftalık (Cumartesi):** portföy ölçüleri yeniden hesaplanır (beta, yükseliş/düşüş ÷ beta, ayı kaybı), son hafta haberleri hisse tezlerine karşı kontrol edilir.
- **Aylık:** senaryo olasılıkları ve kurum görüşleri gözden geçirilir; yeni kurum notları `01` dosyasına değil, günlüğe özet olarak eklenir.
- **Enes istediğinde:** her zaman.

## Nasıl bakılır (sıra)

1. **Makro:** Yeni veri hangi senaryoyu güçlendiriyor? Baz/boğa/ayı olasılıkları değişmeli mi? (en fazla ±10 puan bir seferde, gerekçeli)
2. **Sektör:** Sektör ağırlıklarını değiştirecek kadar güçlü bir kanıt var mı? (ör. 2028 capex rehberi, sipariş verisi, kredi primi)
3. **Hisse:** Her hissenin "tezi bozacak gelişme" satırını kontrol et. Senaryo puanı en fazla ±2 değişir, eski ve yeni puan + kanıt yazılır.
4. **Portföy:** Gerekirse yalnız mevcut hisselerle ağırlık önerisi; `kod/evalp.py` ile önce/sonra ölçüleri tablo halinde.
5. **Kayıt:** `05_karar_gunlugu.md`'ye tarihli satır, sonra `04` güncellenir. Enes onaylamadığı öneri portföye işlenmez, günlükte "öneri" diye kalır.

## Commit

```bash
cd /home/claude/kontra-gorsel
git add portfoy/
git -c user.name="Portfoy bot" -c user.email="noreply@anthropic.com" commit -m "portfoy: <kısa açıklama>"
git -c push.negotiate=true push -q origin main
```

Push öncesi `git pull --rebase` (başka hesaplar da aynı depoya yazıyor). Yalnızca `portfoy/` klasörü eklenir.
