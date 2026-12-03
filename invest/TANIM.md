# İYİ TWEET TANIMI — ÖNCE YAZILAN ŞART (KURAL 185, 03.12)
Makale: "AI slop üretiyor" şikâyeti çoğu zaman "iyi"nin yazılı tanımı olmamasından gelir; kontrol edilecek bir şey yoksa model tahmin eder.
Bu dosya her yeni kural, seri, deneme ve görselden ÖNCE okunur. Bir istek buradaki ölçülerden birine bağlanamıyorsa kural olarak değil "deneme" olarak girer (seri kaydı + eşik + öldürme tarihi).

## Bir tweet İYİ sayılır, eğer:
1. DOĞRU: her rakam kaynakta (rakam_kontrol, 2 kaynak ya da "civarı"); kişi/rol/şirket durumu güncel (126); rehber yönü tam (178). -> ölçü: hata kaydı = 0.
2. ENES'İN: Enes silmiyor, düzeltmiyor, "bu ne" demiyor. -> ölçü: geri alma oranı (olcum.py geri), hedef ≤ %5, 3 günlük ortalama yükselirse ALARM.
3. OKUNUYOR: X görüntülenmesi hesabın son 14 gün sistem medyanının ≥ 0,8 katı. Gerçek sinyal X analytics; Buffer metrikleri yalnız göreli sıralama (~1/3, 12-24 sa gecikmeli).
4. YENİ BİR ŞEY SÖYLÜYOR: okur tweetten bir rakam + bir hüküm + bir sebep alıyor (149). Tekrar kalıp yok (tekrar_kontrol, kalip_siklik).
5. ENES SESİNDE: kısa, sade, birinci tekil (155, 155-E). Jargon yığını yok.

## Doğrulama katmanları (makaledeki tablo, bizdeki karşılığı)
| Katman | Bizde | Durum |
|---|---|---|
| Otomatik ret | yayin_kontrol.sh (yasak, kalite, ses, insan, rakam, rehber, görüş-X, TA onayı, tekrar), kapi_test.py | VAR |
| Güvenli maruz kalma | ENES kutusu taslak olarak Enes'e; KUCUK kutusu az sayıda + seri kaydı; düzeltme tweeti (21) | KISMEN |
| Gerçek sinyal | X analytics (Enes'in ekranı/CSV dışa aktarımı), Buffer metrikleri göreli | EKSİK -> haftalık X analytics CSV |
| Önce yazılı tanım | bu dosya | 03.12 itibarıyla VAR |

## Karar kutusu (olcum.py matris <TUR>, kapı çıktısında "KUTU")
| | kolay doğrulanır | zor doğrulanır |
|---|---|---|
| düşük risk | OTOMATIK: veri serileri (korku, AAII, VIX, kredi, olaylar...) -> kapı GEÇTİ = at, toplu yap | KUCUK: yeni biçim/deneme -> az at, seri kaydı, eşikle ölç |
| yüksek risk | KANIT: bilanço rakamı, rehber, haber, akış -> 2 kaynak + kapı, sonra at | ENES: görüş/hüküm, TA, kişisel işlem, düzeltme, kişi iddiası -> Enes'in zamanı |
Görüş cümlesi (beğendim/bence/mantıklı değil...) kutuyu bir basamak yukarı taşır.
Hedef: Enes'in zamanı yalnız ENES kutusuna harcanır; OTOMATIK kutusu ona hiç gelmez (Buffer açıkken).
