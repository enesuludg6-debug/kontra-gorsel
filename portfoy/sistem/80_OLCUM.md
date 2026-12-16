# 80 · Ölçüm, karne, öğrenme ve dönemsel modüller

> UNUSUAL WHALES YOK KURALI (Enes 16.12): UW araçları yoksa/hata veriyorsa ya da invest/uw_kapali.txt 'evet' ise invest/UW_YOK.md bu dosyadaki her UW maddesinden önceliklidir; görev durmaz, UW eksik uyarısı yazılmaz.


Amaç: sistemin daha iyi karar üretip üretmediğini ölçmek ve değer katmayan parçaları kesmek.

## 1. Karneler
- **Tahmin karnesi (`09`):** ölçülebilir her tahmin olasılık ve kontrol tarihiyle yazılır. Vadesi gelen tahmin motor tarafından aynı gün işlenir. `kod/karne.py` Brier skorunu ve kalibrasyonu hesaplar (%70 dediklerimizin ~%70'i tutuyor mu?). Sistematik sapma olasılıklara yansıtılır.
- **Kaynak isabeti:**
  - Kayıt yerleri: `veri/x_hesap_karnesi.csv`, `veri/kurum_karnesi.csv`, Enes'in paylaşım kaynakları.
  - Ağırlık en az 5 sonuçlanmış iddiadan sonra hesaplanır; öncesinde 1,0. İsabet ≥%70 → 1,5 · %55-70 → 1,2 · %45-55 → 1,0 · %30-45 → 0,7 · <%30 → 0,4.
  - Alan bazında tutulur (makro / sektör / hisse). Birincil veri karneye girmez.
  - Sonuç `veri/kaynak_agirlik.csv`.
- **Muhakeme hataları:** `veri/muhakeme_hatalari.csv`; hata türleri sayılır. Ayda bir en sık 2 tür `11_dersler.md`'ye yazılır ve kartlarda ek kontrol olur. Süreç ile sonuç ayrı değerlendirilir.
- **Hakem karnesi:** `veri/hakem_karnesi.csv`.
- **Söz karnesi:** yönetim sözleri sektör oturumunda sektör düzeyinde izlenir (30 §8-S9); `veri/yonetim_soz_karnesi.csv`.

## 2. Haftalık modül (her pazartesi)
0. 14.12 eklenenler: senaryo işaret panosu (20 §7), kör nokta taraması (20 §8), faktör maruziyeti (§7), isimsiz tablo (70 §8), fırsat maliyeti (70 §10), Brier biz/piyasa/kurum (§6). 14.12 akşam: volatilite ve koruma talebi panosu + piyasa yapıcı pozisyonlanması + akış verisi (20 §9), korelasyon riski (§8).
1. Göreceli güç (`kod/goreceli_guc.py`) ve sıralama; mesajda en iyi ve en kötü 5.
2. Geçen haftanın tahminleri ve görüş değişiklikleri; kaynak karnesi; Brier.
3. **Geniş X taraması** (eski 10 günlük taramanın işi, ~8 ek arama):
   - kurum notları
   - yeni fırsatlar (yalnız havuz)
   - erken uyarı (yanıldım kriterine yaklaşan haberler)
   - aşırılık (herkes aynı yönde mi; karşıt sinyal notu)
4. Fiyatlar `veri/closes.csv`'ye eklenir. Ölçüler `evalp.py`, gölge portföyler `golge.py`. Yeniden dengeleme alarmı kontrol edilir.
5. **Kıyas:** sistem portföyü üç basit kurala karşı ölçülür: hiç değişiklik yapmamak, eşit ağırlık, SPY. Sonuç tek satır yazılır.

## 3. Derin modül (son derinden 14 gün geçtiyse)
1. Kurumsal raporlar: son 15 günün makro, sektör, hisse ve rakip notları (07 §A).
2. Konsensüs revizyonları (30/90 gün) → `veri/revizyon.csv`. AV EARNINGS_ESTIMATES (90 §3-b; portföy AV bütçesi 10/gün, tweet tarafıyla ortak 25).
3. İçeriden işlemler ve kurumsal sahiplik.
4. Değerleme bandı güncellemesi (70 §6).
5. Kapsam sektörlerinin kalite ve uyum puanları; giriş/çıkış kriterleri (04 §1c).
6. Şeytanın avukatı: portföye karşı en güçlü 5 argüman (değerleme, finansman, kalabalık, makro, veri hatası); her birine veriyle cevap, cevapsız kalan "açık risk". Ayın ilk derin modülünde iddia denetimi (60 §7-1).
7. Büyük resim hükmü (60 §5) ve karar kontrolü (70).

## 4. Çeyreklik modül (bilanço sezonu bitince; ilki ~08.03.2027)
1. Gölge portföyler; vadesi gelen bütün karar kartları.
2. En iyi ve en kötü 3 karar: süreç mi, şans mı?
3. Enes ile Claude isabeti.
4. En az 5 karar varsa eşik ayarı (`10_karar_karnesi.md`). Dersler `11_dersler.md`'ye.
5. Kapsam sektörlerinin tam yenilenmesi (02 yöntemi; hedef sektör ağırlıkları).
6. Büyük şirket yanlılığı denetimi (60 §9).
7. **Sistem denetimi:**
   - Hangi modül ya da kural karar kalitesine katkı yaptı (tahmin isabeti, karar sonucu), hangisi yapmadı?
   - Katkısızlar kaldırma önerisi olarak Enes'e gider.
   - Kullanım bütçesi gerçekleşmesi raporlanır.
8. 13F dosyaları (Şubat, Mayıs, Ağustos, Kasım ortası): büyük fonların havuz hisselerinde ve rakiplerdeki değişimi.

## 5. Öğrenme ve kural önerisi (her motor oturumu sonunda)
1. **İki soru:**
   - (a) Bugün analiz kalitesini artıracak ne öğrendim?
   - (b) Aynı işi kaliteden ödün vermeden daha az Claude kullanımıyla ya da X kredisiyle nasıl yapardım?
2. Gerçek bir öğrenme varsa `veri/kural_onerileri.md`'ye yazılır: tür, katman, somut gözlem, önerilen kural, fayda, risk, durum. Zorla öneri üretilmez.
3. Mesajda en çok 2 öneri (kalite ve verim ayrı), 2-3 satır.
4. Kural yalnız Enes onayıyla değişir. Onaylanan öneri ilgili sistem dosyasına işlenir ve `ESLEME.md`'ye eklenir. Reddedilen öneri aynı gerekçeyle tekrar önerilmez.
5. Verim önerisi asgari kaynak ve arama sayılarını, muhakeme ve olgunluk şartlarını azaltamaz.

## 6. Kalibrasyon ve piyasa kıyası (Enes 14.12 tartışması)
- `kod/karne.py` üç kaynağın Brier skorunu ayrı hesaplar: biz, piyasanın ima ettiği, kurum medyanı. Kayıtlı oldukları tahminlerde (20 §6).
- **Küçültme:** 20 sonuçlanmış tahminden sonra bizim skorumuz piyasanınkinden kötüyse yeni olasılıklar şöyle hesaplanır: bizim × (1 − k) + piyasa × k. Başlangıçta k = 0,3. Fark sürerse her çeyrek k 0,1 artar, en çok 0,7 olur. İyileşirse azalır.
- Hisse ve sektör tezlerinde piyasa olasılığı yoktur. Orada küçültme taban orana doğru yapılır (60 §3).
- Sonuç haftalık mesajda tek satır: "Brier biz / piyasa / kurum".

## 7. Faktör maruziyeti ve gizli yoğunlaşma (haftalık modülde)
- **Hesap:** `kod/faktor.py` portföyün ve her hissenin haftalık getirisini şu faktörlere regresyonla ayrıştırır: SPY, yarı iletken (SMH), uzun tahvil (TLT), yüksek getirili tahvil (HYG), dolar (UUP), petrol (USO). Fiyatlar `veri/closes.csv`'ye eklenir.
- **Önceden yazılmış eşikler:**
  - SMH'ye duyarlılık > 2,0
  - HYG'ye duyarlılık > 1,5
  - tek bir faktörün açıkladığı varyans payı > %60
- Eşik aşılırsa "gizli yoğunlaşma" uyarısı yazılır ve hangi tezin aslında en büyük risk olduğu belirtilir. Öneri gerekiyorsa 70 çerçevesi işler.
- Sektör duyarlılıkları da aynı kodla `veri/sektor_duyarlilik.csv`'ye yazılır (30 §6).

## 8. Korelasyon riski (haftalık modülde; Enes 14.12, Ö-21)
- `python3 kod/korelasyon.py`: hedef hisselerin 20/60/250 günlük ortalama ikili korelasyonu (`veri/korelasyon.csv`). Varsa Cboe ima edilen korelasyon (COR1M) yanına yazılır.
- 20 gün >0,7 → "çeşitlendirme yok" uyarısı mesaja girer; ayı senaryosu ve düşüş simülasyonu ayrıca stres korelasyonuyla (0,8) çalıştırılır, iki sonuç birlikte yazılır.
- Korelasyon tek başına ağırlık önerisi doğurmaz; 70 çerçevesi işler.
