---
name: enes-opsiyon-akisi
description: Enes'in X hesabında günde en az 1 opsiyon akışı (büyük put/call bahsi) tweeti hazırlanırken, akış hesapları taranıp kontrat Yahoo'dan doğrulanırken kullanılır (kural 121).
---
# KURAL 121 — OPSİYON AKIŞI TWEETİ (Enes 28.11 21:45)
Enes FL0WG0D'nin "Small $SPY bear" (SPY 694 put, 27.11 vade, 11:10'da 2.180 kontrat ask'tan, ort. 2,15, mum primi 468,9 bin $) ekranını attı: "bu tarz tweetler de atacağız, bu tarz tweet atan hesapları bul, günde en az bir tane, üst sınır yok".

## Sıklık
- Her gün EN AZ 1 (hafta sonu dahil; hafta sonu cuma akışının sonucu yazılır). Üst sınır yok. Tur `AKIS`, sayaç gun_ozet.py "AKIS n/1".
- En iyi saat: ABD seansı içinde (akış canlı) ya da kapanış sonrası "sonucu ne oldu".

## Kaynak hesaplar (yalnız arama motoru; x.com fetch/oturum YOK)
İLK 5 (Enes 30.11 20:27 'en iyi beşini ekle', araştırma 30.11): ölçüt = düzenli paylaşım + tek işlem detayı (kontrat, vade, prim, ask) + etkileşim.
1. FL0WG0D (Flow God): tek baskı ekranı (Bullflow), kontrat/vade/prim/ort. dolum; günde çok sayıda. Enes'in örneği ($LUNR 12C, $SPY bear spread).
2. CheddarFlow: tek işlem + "ask üstü" detayı, yüksek etkileşim (ör. 18.11 $AMZN Şub'27 285C 7,1M$; 02.03 $TSLA 7,5M$ tweeti 83,5B görüntülenme).
3. unusual_whales: en büyük akış hesabı; akış + karanlık havuz + kongre işlemleri. Reklam/haber çok, yalnız akış postları alınır.
4. eWhispers (Earnings Whispers): bilanço öncesi tek büyük bahis (kontrat sayısı, kullanım fiyatı, vade) + beklenen oynaklık -> bilanço önizlemeleriyle birleşir.
5. tradesviz (TradesViz): haftalık/günlük akış özeti (prim, vade, alış/satış ayrımı); ham aday listesi.
11. WhalesFlowRadar (Enes 30.11 20:45 örneği; $TSLA 220C 5,5M$ tweeti 2,5B görüntülenme).
6-10 (Enes 30.11 20:29 'yedek kalmasın, bunlardan da kontrol et'): FlowAlgo, Bullflow, Tradytics, InsiderFinance, QuantData. İlk 5 ile EŞİT kaynak; her akış taramasında hepsi aday havuzuna girer, sırayla dönüşümlü aranır (bir aramada 2-3 hesap adı OR ile), en iyi aday (prim büyüklüğü, ask'tan alım, olağandışı hacim, konsepte uygunluk) seçilir.
FL0WG0D (Flow God), unusual_whales, CheddarFlow, FlowAlgo, Bullflow (bullflow), tradytics, InsiderFinance, QuantData. Takipçi sayısı takipci.py defterine; 111-T oranı (görüntülenme / takipçi ≥5x) olanlar önce.
- Arama: WebSearch allowed_domains ["x.com","twitter.com"], sorgu "<hesap> $TICKER puts/calls sweep" ya da "unusual options activity <tarih>".
- Ücretli platform verisi (abone içeriği, Discord) KULLANILMAZ; yalnız herkese açık tweet + kendi doğrulamamız.

## Doğrulama (zorunlu, 2. kaynak)
`python3 invest/akis_tara.py <TICKER> <vade YYYY-AA-GG> <C|P> <kullanım fiyatı>` → Yahoo v8 opsiyon sembolü günlük kapanış + hacim + dayanak fiyatı. O günkü hacim akıştaki kontrat sayısıyla tutarlı değilse tweet ATILMAZ. Prim = kontrat x fiyat x 100 kendi hesabın. (Yahoo v7 zinciri ve Alpha Vantage opsiyon bu ortamda kapalı.)

## Yazım (3 paragraf, 400-900 karakter, kalıp serbest)
1. Kanca: kim/ne değil, PARA: "$X'te <gün> düşüşe/yükselişe yaklaşık N bin dolarlık bahis açıldı."
2. Kontrat sade Türkçe: vade, kullanım fiyatı, put/call ne demek (113-F "yani"), kaç kontrat, hangi fiyattan, ask'tan mı (agresif alıcı), dayanağa uzaklık %.
3. Benim yorumum: hedge mi yön bahsi mi, vade kısa mı, ne fiyatlanıyor; sonuç belliyse "ne oldu" (tuttu/tutmadı ikisi de yazılabilir, bu bir gözlem tweeti, Enes'in kendi yorumu değil). Kapanış 118 tek akış.
- Al/sat tavsiyesi, "takip edin", hesap adı anma (Enes istemedikçe) YOK. Ekran görüntüsü kopyalanmaz (abone içeriği).
- KURAL 121-K KART ZORUNLU (Enes 30.11 20:42 'buna da görsel koymamışsın'): her AKIS tweeti kendi kartımızla: kart4 'sutun' türü, akis_tara.py çıktısından kontratın son 10 gün hacim sütunları, bugünkü sütun vurgulu; alt satır prim, vade, kullanım fiyatı, ort. dolum; kaynak 'Yahoo opsiyon verisi, kendi hesabımız'. Kart yoksa tweet atılmaz.
- 116: kullanım fiyatı/vade AKIS tweetinde serbest (kalite.py AKIS istisnası); işlem fiili yine yasak.
- 113/114/118 aynen.

## Örnek (28.11 22:00 zamanlandı)
"$SPY'da 24 Kasım sabahı düşüşe yaklaşık 470 bin dolarlık bahis açıldı. / Kontrat 27 Kasım vadeli 694 put, yani endeks fonu 694 doların altına inerse para kazandıran bir sigorta. Alıcı 2.180 kontratı satıcının istediği fiyattan (ask), ortalama 2,15 dolardan topladı. ... / Düşüş gelmedi. $SPY cuma günü 728 dolardan kapattı ve put vadeyi 0,01 dolardan bitirdi. ..."

## KURAL 127 (Enes 30.11 20:47)
"Bu bir X değil" tanım-reddi kalıbı ve "kumar" kelimesi yasak; ne olduğunu doğrudan söyle (ör. "Alıcı hisseyi daha az nakitle tutuyor").

## KURAL 140 — UNUSUAL WHALES BAĞLAYICISI (Enes 01.12 08:11 bağladı)
Bu sohbette `mcp__unusual__*` araçları varsa opsiyon akışının BİRİNCİL kaynağı budur (gerçek zamanlı, 30.11 testi: MRVL bugünkü veri geldi). X'teki 10 akış hesabı ikincil: fikir ve teyit için.
- Günün aday listesi: `get_flow_alerts` (order=premium, newer_than=bugün, issue_types Common Stock, min_premium 500000) + `get_options_screener` (volume_greater_oi, min_premium).
- Hisse derinliği: `get_flow_per_expiry` (vade bazında call/put primi, ask/bid tarafı), `get_flow_per_strike`, `get_option_trades` (tek vade), `get_dark_pool_trades`, `get_gex_levels`, `get_max_pain`, `get_implied_volatility_term_structure`.
- Bilanço: `get_upcoming_earnings`, `get_earnings_history` (geçmiş bilanço hareketleri), ATM straddle için `get_atm_chains`.
- UW kuralı: hacim açık pozisyon değildir; OI değişimi ertesi sabah teyit edilir; teyitsizse "yeni pozisyon" deme, "hacim" de. Ask tarafı = alıcı ağırlıklı, bid tarafı = satıcı ağırlıklı.
- Kaynak satırı: "Unusual Whales verisi". Rakamlar arama_ozet.md'ye (136-A). Kart zorunlu (121-K).
- Kredi: UW sorgusu web aramasından ucuz ve kesin; akış ve bilanço beklenti tweetlerinde web araması yerine önce UW.
- Araçlar yoksa (yeni hesap, bağlantı kopuk): eski yol (X akış hesapları + akis_tara) ve Enes'e "Unusual Whales bağlayıcısını claude.ai/settings/connectors'tan yeniden ekle (https://mcp.unusualwhales.com, Unusual Whales girişi)" notu.
