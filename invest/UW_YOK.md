# UNUSUAL WHALES YOK KURALI (Enes 16.12.2026 19:54)

Enes'in Unusual Whales üyeliği bitiyor. Bu dosya, UW araçları (mcp__usual__*) bir oturumda yoksa, hata/401 verirse ya da
`invest/uw_kapali.txt` dosyasında "UW_KAPALI: evet" yazıyorsa HER görevde, diğer bütün maddelerden ÖNCE uygulanır.
(UW araçları çalışıyorsa bayrak "hayir" kalır ve eski düzen sürer; Enes üyeliği yenilerse bayrağı "hayir" yap.)

## Genel
1. UW yok diye hiçbir görev DURMAZ, soru sorulmaz, "UW eksik" mesajı/uyarısı yazılmaz (motorun "Kurulum eksik:" satırına UW girmez).
2. UW'ye ihtiyaç duyan adım aşağıdaki karşılığıyla yapılır; karşılığı yoksa adım sessizce atlanır ve o gün o format atılmaz.
3. Veri uydurulmaz, bellekten rakam yazılmaz. Hesaplanan değer tweette "hesapladığım" diye açık yazılır; kaynak ölçtüğü şeyle adlandırılır.
4. Alpha Vantage günlük ~25 istek (tweet ve portföy ortak): önce Yahoo ve web, Alpha Vantage yalnız Yahoo'nun veremediği için. Portföy günde en çok 10, tweet tarafı en çok 10.

## UW işi -> karşılığı
| UW işi | Karşılığı |
|---|---|
| Fiyat, günlük kapanış, mum | Yahoo (query1.finance.yahoo.com chart/v8) -> Alpha Vantage GLOBAL_QUOTE / TIME_SERIES_DAILY |
| Opsiyon akışı tweeti (kural 121) | Akış hesaplarındaki (FL0WG0D vb.) gönderi + kontratı Yahoo opsiyon zincirinde doğrula (hacim, açık pozisyon, ödeme). Doğrulanamayan kontrat yazılmaz. Günde en az 1 asgarisi UW yokken "mümkünse" olur |
| GEX / max pain / gamma seviyeleri | Yahoo opsiyon zincirinden (açık pozisyon x gamma) hesapla ve tweette "hesapladığım tahmini seviye" yaz; zincir alınamıyorsa o günkü GEX tweeti atılmaz |
| Sektör akışı tweeti | Sektör ETF'lerinin (XLK, SMH, XLE...) 1 haftalık getiri ve hacim değişimi (Yahoo). "Akış" kelimesi kullanılmaz, "hareket" yazılır. "Ben demiştim" 2 hafta sonrası kontrolü aynı ETF ile |
| Karanlık havuz, lit flow, net akış, delta/exposure | Atlanır, yerine konmaz |
| Bilanço beklenti hareketi (opsiyonun fiyatladığı) | Yahoo zincirinde bilanço sonrası ilk vadenin ATM straddle'ı / hisse fiyatı; geçmiş 8 bilanço ortalaması web'den (tek kaynak yeter). Olmazsa tweette yalnız konsensüs (gelir, EPS) yazılır |
| Konsensüs revizyonu | Alpha Vantage EARNINGS_ESTIMATES (portföy: 80_OLCUM §2) |
| Yönetici/içeriden alım (Form 4) | sec.gov Form 4 (açılmazsa tekrar yok) -> Alpha Vantage INSIDER_TRANSACTIONS |
| 13F kurumsal pozisyon | sec.gov EDGAR -> Alpha Vantage INSTITUTIONAL_HOLDINGS |
| Kongre işlemleri | Alpha Vantage CONGRESS_TRADES |
| Faiz eğrisi / getiri | FRED, Hazine CSV; olmazsa Alpha Vantage TREASURY_YIELD |
| Put/call, IV, vade yapısı, IV yüzdeliği | Yahoo zincirinden hesapla (SPY ATM IV, vade yapısı) ya da CBOE put/call web; yüzdelik hesaplanamıyorsa o satır atlanır |
| Takvim (bilanço/olay) | Alpha Vantage EARNINGS_CALENDAR + şirket IR sayfası |
| Analist hedef/derecelendirme | X'teki analist notu hesapları + web; tek kaynak yeter (tarihle) |
| Tahmin piyasaları (Polymarket/Kalshi) | UW'ye bağlı olanlar atlanır; web'den doğrudan |

## Portföy tarafı
- 10_MOTOR §1 kurulum kontrolünde UW bağlayıcısı EKSİK sayılmaz. Piyasa verisi "önce UW" yerine "önce Yahoo, sonra Alpha Vantage".
- 20_MAKRO haftalık opsiyon/gamma/IV modülü UW'ye bağlıysa "veri yok, bu hafta atlandı" yazılır, hesaplanabiliyorsa Yahoo zincirinden hesaplanır.
- Karar, tez ve ağırlık mantığı değişmez; yalnız veri kaynağı değişir. UW'siz çıkan veri daha zayıfsa muhakeme kartına "UW'siz, zayıf kaynak" notu düşülür.

## Tweet tarafı (nabız, plan)
- Günlük plan: "5 Unusual Whales çağrısı" hakkı kullanılmaz; teyit WebSearch/WebFetch/Yahoo/Alpha Vantage ile yapılır. UW'ye dayalı konu (akış, GEX, karanlık havuz) plana girmez.
- Nabız zaten UW kullanmaz; etkilenmez. Opsiyon/GEX/sektör akışı günlük asgarileri UW yoksa yukarıdaki karşılıklarla ya da atlanarak karşılanır; "asgari tutmadı" diye tur bozulmaz, soru sorulmaz.
