---
name: enes-sabah-analiz
description: Enes'in X hesabı için her hafta içi sabah portföy hisseleri ve günün öne çıkan hisselerinde temel analiz + karanlık havuz + X'teki teknik görüşler birleştirilip Enes'e rapor verilirken ve en güçlü bulgu tweete çevrilirken kullanılır (kural 141).
---
# KURAL 141 — SABAH ANALİZİ (Enes 01.12 08:16; kural 44'teki eski 'temel analiz görevi' yerine bu biçim)
Ne zaman: HER GÜN 1 kez 10:20 TSİ (`invest/gorevler/sabahanaliz.md`), hafta sonu dahil (Enes 01.12 08:20). Hafta sonu ABD kapalı: karanlık havuz ve akış Cuma seansından, rapor "haftaya hazırlık" odaklı.

## Hisseler (her gün 5)
- PORTFÖY 3: Enes portföyü (`ENES_GORUS_PROFILI.md` 'Portföy:' satırı, güncel olan) sırayla döner: `python3 invest/sabah_analiz.py sec` bugünün 3 portföy hissesini verir (3 günde tüm portföy).
- ÖNE ÇIKAN 2: Unusual Whales `get_flow_alerts` (dünkü seans, order=premium, min_premium 500000, Common Stock) + `python3 invest/hareket_radari.py`; portföyde olmayan, konseptte (ABD YZ/çip/uzay/altyapı) en güçlü 2 hisse.

## Her hisse için (araç sırası, kredi için sınırlı)
1. TEMEL (Unusual Whales, yoksa Bigdata.com/Yahoo): `get_earnings_history` (son 4 çeyrek beklenti farkı ve bilanço sonrası hareket), `get_analyst_ratings` (son 30 gün not/hedef değişimi), `get_upcoming_earnings` (bilanço tarihi yakın mı), gerekirse `get_income_statements` (gelir büyümesi, brüt marj). Tek satır hüküm: büyüme hızlanıyor/yavaşlıyor, değerleme pahalı/makul (rakamla).
2. KARANLIK HAVUZ: `get_dark_pool_trades` (dünkü seans, en büyük bloklar: fiyat, büyüklük, prim) + `get_dark_pool_volume_price_group` varsa; bloklar hangi fiyatta yoğunlaşmış, fiyatın üstünde mi altında mı. Ek: `get_flow_per_expiry` (call/put primi ask tarafı), `get_gex_levels` (büyük gamma seviyesi).
3. X TEKNİK: WebSearch allowed_domains ["x.com"] "$T chart" ya da "$T technical" (TEK sorgu/hisse); son 48 saatin teknik görüşlerinden ortak seviyeler (destek/direnç, formasyon). Hesap adı raporda anılabilir, tweette fikir kendi sözümüzle (kural 129). Kendi seviyelerimiz `python3 invest/fiyat.py T` (50/200 gün, 52h).
4. BİRLEŞİK PUAN (1-10, enes-akis-puan mantığı): temel 0-3 + karanlık havuz/akış 0-4 + teknik 0-3. Gerekçe tek satır.

## Çıktı
- RAPOR Enes'e (SendUserMessage, en çok 12 satır): her hisse 2 satır (puan, temel hüküm, karanlık havuz bloğu, X teknik ortak seviye, bizim seviye) + 'Bugünün en güçlü bulgusu'. Al/sat tavsiyesi ve hedef fiyat sözü YOK; "izlediğim seviye" dili.
- DOSYA: `alt_veri/sabah_analiz/<YYYY-MM-DD>.md` (ham rakamlar + kaynak) ve rakamlar `alt_veri/arama_ozet.md`'ye (kural 136-A).
- TWEET: puanı ≥7 olan EN GÜÇLÜ 1 bulgu (yoksa tweet yok) tur kurallarıyla (tur_kisa.md, kapı GEÇTİ, kart zorunlu) 11:00-12:30 arasına customScheduled. Tür: karanlık havuz/akış ağırlıklıysa AKIS, teknik ağırlıklıysa TA-STIL (stil_cizim.py), temel ağırlıklıysa VERI. Portföy hissesinde "portföyümde" denmez (portföy güncellemesini Enes atar).
- Kredi: 5 hisse × (UW 3-5 çağrı + 1 web araması). UW yoksa temel için Bigdata.com, karanlık havuz için chartexchange (enes-teknik-smc).
