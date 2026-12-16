# 20 · Makro modülü (her gün, sıkı; Enes 14.12: "makro aynı kalsın sıkı devam")

> UNUSUAL WHALES YOK KURALI (Enes 16.12): UW araçları yoksa/hata veriyorsa ya da invest/uw_kapali.txt 'evet' ise invest/UW_YOK.md bu dosyadaki her UW maddesinden önceliklidir; görev durmaz, UW eksik uyarısı yazılmaz.


Defter: `arastirma/makro.md` (özet kartı + günlük girişler; 30 günden eski girişler `arastirma/arsiv/`).

## 1. Tahvil panosu (adımın ilk satırı)
`python3 portfoy/kod/tahvil_panosu.py`.
- **Kaynak sırası:** FRED ve Hazine CSV'si; erişilemezse o da olmazsa tek WebFetch. Aynı değer ikinci kaynakta aranmaz.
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

## 9. Volatilite ve koruma talebi panosu (Enes 14.12: "bu tarz metriklere de bak, kural ekle")
Amaç: düşüşün hisseye/sektöre mi özgü, yoksa sistemik mi olduğunu ve piyasanın korunmak için para ödeyip ödemediğini görmek. Kayıt: `veri/vol_panosu.csv` (tarih, gosterge, deger, degisim_1h, yuzdelik_1y, kaynak, teyit).

**Göstergeler** (tam tur haftalık modülde, pazartesi; günlük panoda yalnız VIX ve SPY vade yapısı):
- **Hisse:** VIX seviyesi ve haftalık değişimi · VIX/VIX3M (vade yapısı) · SPY ATM IV vade yapısı (90 §3-b: AV HISTORICAL_OPTIONS SPY, haftada 1; eski UW `get_implied_volatility_term_structure`: ~1 hafta, ~1 ay, ~1 yıl) · 1 aylık 25 delta risk reversal skew ve 1 yıllık yüzdeliği · Cboe SKEW · VVIX (konveksite).
- **Faiz:** MOVE (eşik 130, §1).
- **Kredi:** CDX HY/IG primi; kredi opsiyon volatilitesi bulunamazsa HY OAS 5 günlük değişimi vekildir.
- **Petrol:** OVX (FRED OVXCLS) ve Brent vadeli.

**Yorum kuralları:**
1. **Ayrışma testi:** hisse volatilitesi yükselirken faiz, kredi ve petrol volatilitesi düşüyorsa satış hisseye/sektöre özgüdür (pozisyon, değerleme, tema); makro tezlere olumsuz kanıt sayılmaz, neden sektör ve hisse katmanında aranır. Dört varlık birlikte yükseliyorsa sistemik stres: §7 ayı işaret sayımına girer ve makro muhakeme kartı yazılır.
2. **Koruma talebi testi:** düşüşte skew ve VVIX yükseliyorsa yeni koruma alınıyordur (korku fiyatlanıyor; dip bölgesi için karşıt sinyal adayı). Düşüşte skew, VVIX ve sabit kullanım fiyatlı volatilite geriliyorsa mevcut korumalar paraya çevriliyordur. Bu iki yönlü yazılır: kısa vadede satış baskısı hafifleyebilir, ama korumasız piyasada yeni bir şok daha sert vurabilir. Karar değil, not.
3. **Vade yapısı:** VIX/VIX3M >1 ya da SPY 1 aylık IV > 3 aylık IV, 3 işlem günü üst üste → ayı işareti. Bilanço veya veri haftasının ön uçtaki (1-5 gün) şişkinliği olay primidir; ayrı yazılır, sayılmaz.
4. **Kanıt gücü:** volatilite verisi "pozisyonlanma" türü kanıttır; en çok orta güçtedir ve bir tez olasılığını tek başına ±3 puandan fazla değiştirmez. Aynı haftanın fiyat hareketiyle aynı kökten sayılır (00 §3-3).
5. **Yüzdelik:** mümkünse kendi 1 yıllık serimizden hesaplanır; dış kaynağın yüzdeliği kullanılırsa "aktarım" diye işaretlenir.
6. **Alarm eşikleri:** VIX >30 · VIX/VIX3M >1 · MOVE >130 · OVX >50 · 25 delta skew yüzdeliği >90 (düşüşle birlikte). Biri aşılırsa o gün makro muhakeme kartı zorunlu, mesajın başına yazılır.
7. **Portföy bağlantısı:** haftalık modülde portföy hisselerinin IV yüzdeliği (90 §3-b; gelmezse "veri yok") listelenir; yüzdeliği >80 olan hisse için haber/bilanço nedeni aranır. Portföy betası (2,72) ile SPY'nin ima edilen haftalık hareketi çarpılıp "portföyün ima edilen haftalık aralığı" yazılır.
8. **Dış volatilite yazıları** (Enes'in paylaştıkları dahil) §3 tablosuyla işlenir: her rakam kendi verimizle teyit edilir, teyit edilemeyen "doğrulanamadı" diye işaretlenir; kaynaklar çelişiyorsa ikisi de yazılır.
9. **Piyasa yapıcı pozisyonlanması (haftalık; Ö-22):** SPX/SPY gamma dönüş seviyesi, en büyük put/call açık pozisyon kümeleri ve gamma işareti (90 §3-b: AV HISTORICAL_OPTIONS SPY ile OI×gamma kendi hesabımız; gelmezse "veri yok"; eski UW `get_gex_levels`). Tek cümlelik mekanizma yazılır: "X'in altında piyasa yapıcılar düştükçe satar, Y'nin üstünde hedge geri alımı başlar". Pozisyonlanma kanıtıdır, 4. maddedeki ±3 sınırı geçerlidir.
10. **Akış verisi (haftalık; Ö-23):** erişilebilirse bir kurum akış verisi (prime book: hedge fonların net alımı, brüt/net kaldıraç) ve ilgili emtiada (petrol, bakır) CFTC COT spekülatif pozisyonu. Erişilemezse "yok" yazılır, başka kaynakta aranmaz.

## 10. FOMC metin farkı (her FOMC kararında; Ö-27)
- Karar metni öncekiyle kelime kelime karşılaştırılır: değişen kelime oranı, oy dağılımı, muhalefet eden üyeler. `veri/fomc_metin.csv`'ye yazılır (ilk doldurmada son 2 yıl).
- Değişim %15'in üstündeyse "rejim mesajı" sayılır ve makro muhakeme kartı zorunludur. Asıl yön metnin değişen kısmından ve basın toplantısının tonundan okunur; karar fiyatlanmışsa karar kendisi kanıt sayılmaz.
- İlk uygulama: 26-27.01.2027.

## 11. Mevsimsel ve akış anlatıları (Ö-28)
"Yıl sonu rallisi", "Ocak etkisi", "seçim yılı" gibi iddialar takvimle değil mekanizmanın ön koşuluyla sınanır: yılbaşından beri büyük kazananlar var mı, fonlar endeksin önünde mi geride mi (yetişme alımı), vergi ertelemesi anlamlı mı, sistematik fonların konumu ne. Ön koşul yoksa iddia kanıt sayılmaz; §3 tablosunda "ön koşul yok" diye işlenir.
