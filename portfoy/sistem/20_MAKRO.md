# 20 · Makro modülü (her gün, sıkı; Enes 14.12: "makro aynı kalsın sıkı devam")

Defter: `arastirma/makro.md` (özet kartı + günlük girişler; 30 günden eski girişler `arastirma/arsiv/`).

## 1. Tahvil panosu (adımın ilk satırı)
`python3 portfoy/kod/tahvil_panosu.py`.
- **Kaynak sırası:** FRED ve Hazine CSV'si; erişilemezse UW get_yield_curve; o da olmazsa tek WebFetch. Aynı değer ikinci kaynakta aranmaz.
- **Göstergeler:** 2y, 10y, 2y/10y, 2y/5y, HY primi (BAMLH0A0HYM2), CCC primi (BAMLH0A3HYC), MOVE, reel 10y (DFII10), CRWV tahvili. Her biri için son değer ve 5 günlük değişim.
- **Eşikler:** 10y >%5,0 · HY >%4,0 · CCC >1.500 bp · MOVE >130 · CRWV >%20. Eşik aşılırsa o gün makro muhakeme kartı zorunludur ve mesajın başına yazılır.
- Brent tetiği vadeli fiyattır (ICE ön ay); fiziki fiyat yalnız bilgi notudur (Enes 13.12).

## 2. Olaylar ve kaynaklar
- **Pencere:** son 24 saat; pazartesi 72 saat.
- **Konular:**
  - Fed konuşmaları ve kararları
  - veri (TÜFE, ÜFE, PCE, istihdam, ISM, perakende, JOLTS, GSYH)
  - faiz, dolar, petrol, kredi primleri
  - jeopolitik ve düzenleme
  - hiper ölçekli capex haberleri
- **Asgari:** 15 gerçekten okunan kaynak, en az 4 tür:
  - birincil veri: Fed, BLS, BEA, Hazine, FRED, CME FedWatch;
  - kurum raporları;
  - haber ajansları;
  - X;
  - tahmin piyasası (yalnız olasılık olarak).
- **Kurum:** her gün en az 3, hedef 4 kurumun güncel makro görüşü (07 §A). Önceki günlerde okunmamış yeni yayın önceliklidir; aynı kurum ancak yeni yayını varsa tekrar okunur. Her biri için: kurum, tarih, ne diyor, varsayımı, teyidimiz, isabet ağırlığı (80 §1). Bir kurumun makro görüşüyle sektör/hisse görüşü çelişiyorsa muhakeme kartına yazılır.
- **X:** en az 6 ayrı arama: Fed/faiz, enflasyon/istihdam, kredi/finansman, capex, jeopolitik, karşıt görüş. Yakın ve karşıt görüşler ayrı tutulur. Öne çıkan paylaşımların yanıtları da okunur. Tweet tarafının son 24 saatlik tarama dosyası (`invest/x_api/tarama_son.json`) önce okunur; orada olanlar yeniden çekilmez ve sayıya dahil edilmez.

## 3. Fikirlerin işlenmesi
- Her fikir tabloya girer: kim → varsayım → test eden veri → kararımız (katılıyorum / katılmıyorum / belirsiz + rakamla gerekçe).
- Kâr tahmini revizyonu gecikmeli göstergedir: tek başına en çok zayıf kanıt (Ö-18). Öncü olarak revizyon genişliği, fiyat-revizyon ayrışması ve rehber izlenir.

## 4. Çıktı
- **Makro görüş cümlesi** (3-5 cümle) her gün yeniden yazılır; değiştiyse neyin değiştirdiği yazılır.
- **Senaryolar:** baz, boğa, ayı, kuyruk; toplam 100. Değişirse 70 §2 ölçeğiyle, gerekçeli.
- **Makro tezleri** `veri/tezler.csv`'de güncellenir: Fed, kredi, senaryo.
- Her gün en az 1 makro muhakeme kartı (60).

## 5. Veri günü / olay görevi
Veri yayınlandığında (olay görevi aynı gün, yoksa ertesi sabah motor):
- beklentiyle kıyas (konsensüs, izleme tahminleri);
- ayrıntılar: çekirdek, hizmetler, kira, yayılım;
- Fed yolu ve piyasa fiyatlamasındaki değişim;
- bağlı tahminlerin (09) ve kartların işlenmesi;
- tez olasılıklarının güncellenmesi.

## 6. Piyasaya karşı kalibrasyon (Enes 14.12 tartışması)
Her ölçülebilir makro tahminde üç sayı yazılır:
- bizim olasılığımız
- piyasanın ima ettiği olasılık (FedWatch, tahmin piyasaları, vadeli faizler, başabaş enflasyon)
- kurum medyanı

Üçü 09'a birlikte kaydedilir ve sonuçlanınca üçünün isabeti ayrı ayrı ölçülür (80 §6).
- Piyasadan 15 puandan büyük ayrışma ancak ayırt edici kanıtla olur: muhakeme kartı zorunludur.
- 20 sonuçlanmış makro tahminden sonra Brier skorumuz piyasanınkinden kötüyse olasılıklarımız piyasaya doğru küçültülür (80 §6).

## 7. Senaryo işaret panosu (haftalık modülde)
Her senaryonun önceden yazılmış erken işaretleri `veri/senaryo_isaretleri.csv` dosyasında tutulur. Alanlar: senaryo, gösterge, eşik, yön, kaynak.

Örnek işaretler:
- **Ayı:** HY >%4, 2y/10y ≤0, hiper ölçekli capex rehberi kesintisi, ISM yeni sipariş <45.
- **Boğa:** çekirdek PCE aylık ≤%0,2 iki ay üst üste, HY <%3,3, capex rehberi ≥%15 artış.
- **Kuyruk:** CCC >1.500 bp, fiziki Brent >120 $, 10y >%5,3.

Haftalık işlem:
- Her senaryonun yanan işaret sayısı yazılır. Senaryo olasılıkları bu sayıma ve 70 §2 ölçeğine göre gözden geçirilir.
- Sezgiyle yapılan değişiklik, işaret sayımıyla çelişiyorsa gerekçe yazılır.
- Çeyreklik modülde işaretler denetlenir: geçen çeyrekte hangisi gerçekten önden gitti? İşe yaramayan işaret çıkarılır, yenisi eklenir.

## 8. Kör nokta taraması (haftalık modülde; makro + sektör + hisse)
1. **Kaynak çeşitliliği:** haftada en az 5 kaynak şu türlerden okunur:
   - **Asya kaynakları:** DigiTimes, TrendForce, Nikkei Asia, Kore ekonomi basını, Çin sektör yayınları. İngilizce özetleri ya da çevirileri kullanılır.
   - **Resmî kayıtlar:** FERC ve eyalet enerji komisyonu dosyaları, FCC, USAspending, ithalat/ihracat verisi, imar ve izin kayıtları.
   - **Şirketlerin iş ilanları:** hangi alanda ve nerede işe alım yapıyorlar.
   - **Sektör ticaret yayınları.**
2. **Haftada bir yeni kaynak türü** denenir. Değerli bilgi verirse `07` §D kalıcı listesine eklenir.
3. **Soru:** "Bu hafta bakmadığımız hangi bilgi tezimizi değiştirebilirdi?" Cevap mesajda tek satırla yazılır.
4. Tweet tarafının tarama dosyaları da okunur (20 §2); orada olanlar tekrar çekilmez.
