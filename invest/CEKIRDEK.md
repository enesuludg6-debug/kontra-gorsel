> ARŞİV (Enes 19.12.2026): bu dosya artık kural kaynağı DEĞİL. Tek geçerli dosya invest/ENES_CALISMA.md. Okuma, uygulama.

# ÇEKİRDEK — SİSTEMİN YENİ OMURGASI (KURAL 185, Enes 03.12 13:05 "sistemi baştan kurabiliriz, en iyisini yapmak istiyorum")
Kaynak: "10-100x daha iddialı ol" makalesi. Ana fikir: üretim ucuzladı; darboğaz DOĞRULAMA, KARAR ve ÖLDÜRME.
Hiçbir eski kural silinmedi (KURAL_DIZINI, arşiv, skills aynen duruyor). Bu dosya onların ÜSTÜNDE durur: çelişkide burası ve Enes'in en son sözü kazanır.

## 1. Okuma sırası (her tur, her görev, her yeni sohbet)
1. AKTIF_HESAP kilidi -> 2. SADE.md (186, tek sayfa, 04.12'den birincil) -> 3. görev dosyası. TANIM.md ve bu dosya gerekçe/ölçü içindir -> ayrıntı gerekirse KURAL_DIZINI'nden grep.

## 2. Üç ölçü (olcum.py) — her gün sabah ve gece
- GERİ ALMA: Enes'in sildiği/düzelttiği/kural ekletildiği iş / sistem tweeti. `olcum.py geri`. 3 günlük ortalama yükseliyorsa ALARM = hacim artmaz, o günkü düzeltmeler önce KAPIYA çevrilir (kural metni yetmez, kod kontrolü şart).
  03.12 durumu: son 3 gün günde ~27 düzeltme/kural, önceki dönem ~5 -> ALARM. Yani şu an darboğaz üretim değil, doğrulama.
- KARAR SÜRESİ: Enes'e giden taslağın kararı kaç dakikada çıktı (`olcum.py stok`). Bayatlayan haber atılmaz.
- ÖLDÜRME: her seri/deneme eşik + öldürme tarihiyle kayıtlı (`olcum.py seri`). Tarihte eşik altındaysa VARSAYILAN KAPANIR; Enes itiraz ederse yeni eşik + yeni tarihle döner.

## 3. Yeni kural nasıl girer (kural enflasyonunu durdurmak için)
Enes bir şey düzelttiğinde sırasıyla:
1. `olcum.py geri ekle <sildi|duzeltti|hata> <TUR> "<not>"` (kayıt, 10 sn).
2. Düzeltme bir KONTROLE çevrilebiliyor mu? (regex, rakam kontrolü, görsel denetimi) -> evet: kapıya kod (duzeltme_kontrol.py / enes_duzeltme.json / ilgili kontrol) + kapi_test örneği. Metin kuralı yalnız kodlanamıyorsa.
3. Tek seferlik mi, kalıcı mı? Tek tweete ait düzeltme kural olmaz (180: "bir el düzeltmesi her tweete şablon olmaz").
4. İstek bir İÇERİK FİKRİYSE (yeni seri, yeni biçim, sıklık) kural değil DENEME: `olcum.py seri ekle <AD> "<tür regex>" 14 0.8`.
5. Eski bir kuralla çelişiyor mu? -> 4. bölüme "askıda" satırı; eski metin silinmez.

## 4. Çelişki çözümü (aynı anda ikisi tutulamayan kurallar; en son Enes sözü kazanır)
| Eski | Yeni (geçerli) | Neden |
|---|---|---|
| 37/38 TA tweeti yok | 153/171 TA yalnız Enes onayıyla | Enes 02.12 |
| 110 TA-STİL günde ≥2 otomatik | TA-STİL taslağı Enes'e gider, onaylananlar sayılır (171) | onaysız TA yok |
| 112 günde 20-40, 20 dk aralık | 124 + 30.11: sayı ve aralık serbest, seri verisine göre | Enes 29-30.11 |
| 113-B..MAX kurumsal öğe/jargon zorunluluğu | 155/155-E sade dil, jargon yığını yok; kalite.py 113 uyarıları KAPALI (K113=1 ile açılır) | Enes 01.12 |
| 47 her tweetten sonra Enes'e 3-6 madde | YONETICI §6: tweet başına mesaj yok (bugünlük manuel mod hariç) | 124 |
| 105 günde ≥2 kişisel kendini açma | 154/156: kişisel işlem/portföy Enes'e sorulmadan yok; kendini açma yalnız görüş düzeyinde | Enes 01.12 |
| 68 fikir günde ≤6 / 124-B sınırsız | fikir yalnız ölçüt + ölçüm tarihi + eşikle girer; tarihi geçen ölçülmemiş fikir kapanır (`olcum.py fikir`) | 63 fikir 0 ölçüm |

## 5. Üç yığın (makaledeki "30'a böl" egzersizi, bizim hedef: aynı emekle 10 kat daha çok okunan hesap)
- GERÇEK KISITLAR (bugün başlanır, paralel): Buffer kotası (12.12'ye kadar dar), Enes onayı gereken türler (TA, kişisel, görüş-düzeltme), X'e giriş yok, ağ izin listesi, rakamın 2 kaynağı.
- MİRAS KISITLAR (sorgulanır): sabit saatli 40+ zincir. 26.11'den beri PUTCALL, ACIGA, FED, FAIZ, KREDI, KORELASYON, ROTASYON, REVIZYON ~0 tweet üretti ama her biri kredi yiyor; günlük kotalar (UW ≥2, her UW formatı 14 günde 1, kaynak avı her biri günde 1). Hepsi seri kaydına alındı, 17.12'de veri karar verir.
- DOĞRULAMA KISITLARI (yatırım buraya): gerçek görüntülenme verisi yok (X analytics CSV gerekli), görselin Enes gözüyle kontrolü yok (kart3.denetle yalnız taşma bakar), rehber/hüküm yönü (178/164 kapıları var). Hız artırmanın tavanı bunlar.

## 6. Veriye göre yön (Buffer göreli oran, 26.11-03.12, hesap medyanı = 1,0)
Güçlü: TEZ 4,2 · TABLO 2,5 · TA-STİL 1,9 · K111 1,6 · UZUN 1,5 · VADELI 1,4 · AKIS 1,15 · KORKU 1,1
Zayıf: FAKTOR 0,55 · KALABALIK 0,54 · KUYRUK 0,56 · VIX 0,63 · AAII 0,64 · BILANCO-ANALIZ 0,68
Örnek sayıları küçük (1-9). Karar 17.12'de; o zamana kadar güçlülerin payı artar, zayıflar yalnız uç değerde atılır (124-C mantığı).

## 7. Sıfır ekleme kuralı
Hacim/otomasyon bir basamak artırılmadan önce: geri alma ALARM'da değil + yeni türün kapı testi var + seri kaydı açık. Geri alma yükselirse bir basamak geri: önce atlanan kontrol kurulur.
