# 50 · Bilanço modülü: hazırlık, gün, sonrası, rakipler, sorular

> **(Enes 16.12 22:28):** hisse analizi kaldırıldı. Havuz ve rakip bilançoları SEKTÖR girdisidir: rakamlar ve rehber sektör defterine (talep, marj, sipariş, müşteri yoğunlaşması) işlenir; hisse tez kartı ve hisse olasılığı yazılmaz. Bilanço hazırlığı (§1) sektör sorusu olarak yapılır.

Kayıtlar:
- `veri/bilanco_takvimi.csv`: havuz ve rakipler; tahmini tarihler teyit edilince güncellenir.
- `veri/bilanco_sorulari.csv`
- `veri/bekleyen_kararlar.csv`
- `arastirma/bilanco/<TICKER>_<çeyrek>_hazirlik.md`

## 1. Hazırlık (bilançodan 10 iş günü önce başlar, 2 iş günü önce biter)
Hazırlık penceresindeki havuz hissesi, motorun iş sırasında zorunlu önceliktir (10 §3). Hazırlık dosyasının bölümleri:
1. **Beklenti haritası:**
   - konsensüs (gelir, EPS, brüt marj, segmentler, rehber)
   - 90 günlük revizyon yönü
   - opsiyonun ima ettiği hareket
   - beklenti evresi
   - son 8 bilançoda beklenti aşımı ve fiyat tepkisi örüntüsü
2. **Kendi tahminimiz:** takip göstergeleri için. Dayanakları: öncü sepet (90 §4), rakiplerin bu çeyrekte açıkladıkları, kanal verisi. Konsensüsle farkı yazılır.
3. **Rakiplerden pay çıkarma:** "<rakip> şunu söyledi → bizim hisse için anlamı" satırları. Örnekler:
   - COHR öncesi: CIEN, LITE, Innolight
   - VRT öncesi: ETN, GEV, Schneider
   - AMZN öncesi: MSFT, GOOGL, META capex rehberleri
4. **Güncel sektör kıyas tablosu;** sektör defterine çapraz not.
5. **Önceden yazılmış karar ağacı:**
   - "Şu olursa tez güçlenir / zayıflar / bozulur" eşikleri rakamla; sektör tezinin varsayımlarına ve sektör görüş puanına bağlı.
   - Her dal için önceden yazılmış eylem: tut, izleme, kısmi yeniden analiz ya da karar kartı.
   - Eşikler bilançodan sonra esnetilmez.
6. **Sorular:** o hissenin bütün açık soruları (§5), öncelik sırasıyla.
7. **Aşağı yön kartı ve fiyat bandının güncel hali.**

**Sezon öncesi sektör hazırlığı:** havuz sektörlerinin defterleri, sezonun ilk havuz bilançosundan 10 iş günü önce güncellenir: talep göstergeleri, öncü sepet, rakip takvimi, kıyas tablosu.

## 2. Bilançodan önce tez değişirse
Önce haber kartı (25 §2) ve sektöre etkisi yazılır. Sonra:
- **Yanıldım kriteri gerçekleştiyse:** bilanço beklenmez; 70 çerçevesi ve karar kartı.
- **"Sarsıldı" ve belirleyici değişken bilançoda netleşecekse:** "bilançoyu bekle" ancak şu üç şart birlikte varsa verilir:
  1. Yanıldım kriteri gerçekleşmemiş.
  2. Kalan süre ve bekleme maliyeti (olası kayıp, ayı senaryosu) yazılmış.
  3. Beklemeyi bitirecek olay önceden yazılmış.
  
  Kayıt `veri/bekleyen_kararlar.csv`'ye girer.
- **Güçlendiyse:** olasılık artar. Artırma önerisi aynı üç şartla karar ağacını bekleyebilir.

## 3. Bilanço günü ve sonrası
1. **İlk oturum (açıklamadan sonraki ilk motor ya da olay görevi):** rakamlar karar ağacına karşı tutulur ve ön hüküm yazılır. Açık soruların her biri işaretlenir: cevaplandı, kısmen, cevapsız/geçiştirildi.
2. **İkinci oturum:** görüşme dökümü okunur. Söz karnesi güncellenir. Geçiştirilen P1 sorular sarı bayraktır ve sonraki çeyreğe "devredildi" diye taşınır.
3. Son hüküm ve olasılık (70 §2) verilir. Bağlı tahminler (09) ve muhakeme kartları sonuçlandırılır. Bekleyen karar varsa karar verilir (70 §5).
4. Bilanço sonrası sektör defterinin "sektörün nabzı" tablosu (30 §8-S9) güncellenir.

## 4. Rakip, müşteri ve tedarikçi bilançoları
- `bilanco_takvimi.csv`'deki rakip açıklamasından sonraki ilk motor oturumunda işlenir.
- Dökümler de okunur: rehberin ayrıntısı ve varsayımları, yönetim tonu, sipariş ve kapasite yorumları, müşteri sözleri.
- **Her bulgu tek satır:** "<rakip> şunu söyledi → <bizim hisse> için anlamı → tez olasılığı ±".
- Aynı olayın türevleri tek kanıt sayılır.
- Önemli rakip açıklamaları ilgili hissenin bilanço hazırlık dosyasına da yazılır.

## 5. Bilançoda kontrol edilecekler (soru kaydı; Enes 14.12)
1. **Kayıt her zaman:** bir oturumda, kartta ya da sohbette "bilançoda / görüşmede / X tarihinde bakacağız" denen her şey aynı oturumda `veri/bilanco_sorulari.csv`'ye yazılır. Alanlar:
   - kimlik
   - soru
   - neden önemli (hangi tez varsayımı)
   - ölçü ve eşik
   - öncelik: P1 tez varsayımı ya da yanıldım kriteri; P2 önemli; P3 bilgi
   - bağlı kayıtlar
   - beklenen kaynak ve tarih
   - durum, sonuç ve etki

   Sohbette söylenip kaydedilmemiş soru bulunursa geriye dönük eklenir.
2. **Sayı sınırı yok, liste canlı:**
   - Yeni bilgi yeni soru doğurursa eklenir.
   - Cevabı bilançodan önce gelen soru "bilanço öncesi cevaplandı" diye kapatılır ve işlenir.
   - Anlamını yitiren soru silinmez, "iptal" yapılır ve gerekçesi yazılır.
   - Hazırlık dosyası bütün açık soruları taşır; mesajda yalnız P1'ler yazılır.
3. **Bağlar:** soru → sektör tezi varsayımı ve sektör görüş puanı → karar ağacı → tahmin (09) → muhakeme kartı → bekleyen karar → karar kartı. Biri değişince bağlı kayıtlar aynı oturumda güncellenir. `ic_baglam.py` 30 gün içinde bilançosu olan hisselerin açık P1 sorularını ve 14 gün içinde tarihi gelen bekleyen kararları her sabah gösterir.

## 6. Analist soruları ve cevapları (Enes 15.12: "analist sorularına ve onların cevaplarına da dikkat et")
Havuz, rakip, müşteri ve tedarikçi dökümlerinin hepsinde geçerlidir.
1. **Soru-cevap bölümü baştan sona okunur.** Özetle yetinilmez; tam metin yoksa "soru-cevap okunamadı" yazılır.
2. **Deftere tablo:** soran (kurum) · soru tek cümle · cevap tek cümle · tür (rakamla cevaplandı / genel cevap / geçiştirildi / cevaplanmadı) · hangi tez varsayımı.
3. **Bakılacaklar:** birden çok analistin döndüğü konu (piyasanın asıl kaygısı) · hazırlanmış konuşmada olmayıp yalnız soruyla çıkan bilgi · önceki çeyrekte de sorulup yine rakamsız kalan soru · cevapta değişen ton ya da tanım · kimsenin sormadığı önemli risk.
4. **Sonuç:** geçiştirilen tez sorusu P1 olarak `veri/bilanco_sorulari.csv`'ye; ölçülebilir söz `veri/yonetim_soz_karnesi.csv`'ye. Geçiştirme tek başına en çok zayıf kanıttır; aynı soru iki çeyrek üst üste geçiştirilirse sarı bayrak.
5. **Mesaj:** bilanço mesajında "En önemli soru ve cevabı" satırı bulunur (en çok 3).
6. **Cevapsız sorunun üstüne git (Enes 15.12: "cevapsızsa araştırma yap, orada bir sıkıntı olabilir"):** geçiştirilen ya da cevaplanmayan, tez varsayımına dokunan her soru (bilanço başına en önemli 3) aynı oturumda, yetişmezse ertesi motorda araştırılır.
   - **Nereye bakılır:** 10-Q/10-K dipnotları ve risk bölümü, önceki 2-4 dökümde aynı konu, 8-K'lar, müşteri/tedarikçi/rakip beyanları, kurum notları, X'te karşıt görüş, kendi hesabımız. En az 2 bağımsız kaynak.
   - **Önce masum açıklama sınanır:** rekabet gizliliği, müşteri anlaşması, çeyrek ortası rehber vermeme politikası, düzenleyici kısıt. Sessizlik tek başına sorun kanıtı değildir.
   - **Hüküm:** sıkıntı var (kanıtı yaz) / sıkıntı görünmüyor / hâlâ belirsiz. Olasılık yalnız bulunan kanıtla değişir (70 §2), susmayla değil.
   - Belirsiz kalan soru, netleşeceği kaynak ve tarihle `veri/bilanco_sorulari.csv`'de P1 olarak açık tutulur. "Sıkıntı var" ise haber kartı sinyal ya da rejim değişikliği sınıfıyla işler ve mesajın başına yazılır.
