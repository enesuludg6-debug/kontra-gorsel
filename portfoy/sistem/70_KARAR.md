# 70 · Karar: olasılık, eşikler, kartlar, bekleyen kararlar

## 1. Tezler ve tek doğru kaynak
Her tezin olasılığı ve durumu yalnız `veri/tezler.csv`'de tutulur. Sütunlar: tez, katman, olasılık, durum, son kontrol, son kanıt, belirleyici değişken. `04` §1b panosu ve DURUM'daki tez satırı bu dosyadan `kod/pano.py` ile üretilir. Yanıldım ve haklıydım kriterlerinin tek kaynağı `04` §4'tür. Kriterler sayısal eşik, taban değer ve kaynakla yazılır (Ö-6).

## 2. Olasılık güncelleme ölçeği
- **Zayıf** (tek kaynak, dolaylı, kısa vadeli): ±3
- **Orta** (iki kaynak ya da şirket verisi): ±7
- **Güçlü** (rehber ya da sipariş verisi, birden çok bağımsız birincil kaynak, kritere yakın): ±15

Ek kurallar:
- Tek haber en çok ±15 değiştirebilir. Önceden yazılmış kriter gerçekleşirse doğrudan karar verilir.
- Opsiyon akışı en çok zayıftır; ertesi gün açık pozisyon teyidi ve 10 günlük fiyat davranışıyla orta olabilir.
- Revizyon yönü teyittir, en çok zayıftır.
- Senaryo olasılıklarında bir seferde en çok ±10.
- Her güncelleme günlüğe "tez, eski %, kanıt (güç, ±), yeni %" biçiminde yazılır.

## 3. Eşikler ve eylem
| Olasılık | Eylem |
|---|---|
| ≥80 | Artırılabilir |
| 50-80 | Tut |
| <50 | Azaltma önerisi (bir seferde ≤5 puan) |
| <30 | Çıkış önerisi |

Ek kurallar:
- Yalnız yanıldım kriteri gerçekleşirse tam çıkış önerilir.
- Tek seferde 10 puandan büyük değişiklik ya da çıkış önerisinde, kriter yoksa 24 saat soğuma uygulanır.
- Sektör ağırlığı ayda en çok 5 puan değişir.
- Beta ≥2 şartı bozulmaz (00 §2).
- Eşikler çeyreklik karneyle (80 §4) ve Enes onayıyla ayarlanabilir.

**Fikir değiştirme gerekçeleri:**
1. Yanıldım kriteri gerçekleşti.
2. Ana varsayım iki bağımsız güvenilir kaynakla çürüdü.
3. Aynı yönde art arda veri geldi.
4. Rehber ve revizyon aynı yöne döndü.
5. Açıkça daha iyi bir alternatif çıktı.

**Fikre sahip çıkma gerekçeleri:**
1. Fiyat düştü ama 3 varsayım hâlâ doğru.
2. Gelen bilgi tek veri noktası ya da kalabalık.
3. Kötü haber zaten fiyatlanmış.
4. Karşıt görüşün varsayımı veriyle çürütülebiliyor.

Her iki durumda da karşıt görüşün en güçlü hali yazılır.

## 4. Öneri ve karar kartı
- **Öneri biçimi:** "ben olsam", gerekçe, güven %, `evalp.py` önce/sonra ölçüleri (beta, yükseliş/beta, düşüş/beta, ayı kaybı), işlem başı 1,5 $ komisyon.
- Önce mevcut hisselerin ağırlıklarıyla çözüm denenir. Aday hisse yalnız havuzdan seçilir ve mevcut hisseden açıkça daha iyi olmalıdır.
- **Karar kartı** `kararlar/K-<no>_<konu>.md`:
  - karar, seçenekler, kim karar verdi
  - gerekçe, kriterler
  - beklenen sonuç ve kontrol tarihleri
  - yanıldım ve haklıydım kriterleri
  - sonuç bölümü
- Enes reddederse ya da farklı karar verirse kendi kartı açılır ve Claude'un önerisi gölge portföyde izlenir.
- **Büyük karar:** hisse ya da sektörde ≥10 puan, giriş ya da çıkış, ya da senaryoda ≥10 puan. Büyük kararda 60 §7-3 uygulanır: tartışma ve hakem.

## 5. Bekleyen kararlar (`veri/bekleyen_kararlar.csv`)
"Bilançoya / veriye bakıp karar vereceğiz" kararları burada tutulur. Alanlar: konu, seçenekler, beklenen veri, karar tarihi, önceden yazılmış eşikler, bekleme gerekçesi ve maliyeti, durum.
- Tarih gelince karar zorunludur. En çok bir kez, gerekçeyle ertelenir.
- Bekleme ancak 50 §2'deki üç şartla kurulur.
- Eşikler sonradan esnetilmez.

## 6. Değerleme bandı ve fiyat kontrolü
- **Pahalı eşik:** baz senaryoda 12 aylık getirinin %7,5'e indiği fiyat.
- **Ucuz eşik:** ayı senaryosunda bile %7,5 veren fiyat.
- Bant derin modülde (80 §3) ve rehber değişince güncellenir.
- Her gün `kod/gunluk_bant.py` çalışır. Fiyat pahalı eşiğin %95'ine yaklaşırsa "pahalandı", ucuz eşiğin %105'ine inerse "ucuzladı" yazılır.
- Kalan nakdin kullanımı için izleme seviyesidir; tez olasılığı fiyatla değişmez.

## 7. İşlemler ve gerçek ağırlıklar
- Enes alım ya da satım söylerse `veri/islem_gunlugu.csv`'ye yazılır. Ekran görüntüsü gönderirse `veri/gercek_agirliklar.csv`'ye yazılır.
- Hedeften 3 puandan fazla sapma ya da zirveden %15 düşüş olursa yeniden dengeleme alarmı çalışır.
- **Portföy görseli:** `kod/portfoy_rapor_nakit.py`. Yalnız yüzdeler yazılır, para tutarı yazılmaz; nakit ayrı satır olarak gösterilir. Görsel yalnız Enes'e gider.
