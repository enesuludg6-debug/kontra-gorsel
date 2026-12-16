# Eşleme: v1 kuralı → v2'deki yeri (14.12.2026)

> 17.12: 40_HISSE kaldırıldı (sistem/arsiv/). Aşağıdaki eşlemelerde 40 geçen satırlar tarihsel kayıttır.

Hiçbir onaylı kural düşürülmedi. "Değişti" yazanlar Enes'in 14.12 v2 kararıyla birleştirildi ya da sadeleştirildi. Eski metinler `arsiv_v1/` içinde.

## 12_gunluk_arastirma.md
| v1 | İçerik | v2 |
|---|---|---|
| §1-1 | Tek günde bitmez; sektör 5 oturum, hisse 3(+1) | 30 §2, 40 §1 |
| §1-2 | Defter ve özet kartı, 30 günlük arşiv (Ö-5) | 20 başı, 30 §3, 40 başı |
| §1-3 | Oturum sonu dört başlık | 30 §3, AJAN_ORTAK |
| §1-4 | Karşılaştırma zorunlu | 30 §2, 40 §1-3 |
| §1-5 | Derinlik asgarileri (15/15/20 kaynak; 6/6/8 X) | 20 §2, 30 §2, 40 §1 |
| §1-6 | Pazartesi öğrenme | 80 §2 |
| §2 Adım 0 | Hazırlık, okuma (Ö-4), X önbelleği (Ö-2), kurulum kontrolü | 10 §1, 20 §2 |
| §2 Adım 1 | Makro, kurum asgarisi, fikir tablosu, görüş cümlesi; tahvil panosu (Ö-9); FRED/Hazine (Ö-19) | 20 §1-4 |
| §2 Adım 2 | İki aşamalı sektör seçimi | 30 §1 |
| §2 Adım 3 | Sektör 5 oturumu | 30 §2 |
| §2 Adım 4 | Hisse 3(+1) oturum | 40 §1 |
| §2 Adım 4-B | Muhakeme kartları | 60 başı |
| §2 Adım 4-C | Günlük fiyat bandı (Ö-8) | 70 §6 |
| §2 Adım 5-6 | Birleştirme, kayıt, mesaj | 10 §4, §7 |
| §3 | Olgunluk | 30 §4, 40 §1 |
| §4 | Kuyruk ve öncelik | **Değişti:** 10 §3 bilginin değeri (zorunlu öncelikler korunur: bilanço penceresi, sarsılan tez, Enes isteği) |
| §5 | Sınırlar (ağırlık doğrudan değişmez, paralı sayfa, X kredisi, AV kotası, tweet yok) | 00 §2, §7; 90 §3 |
| §6 | İzinli liste = havuz; kapsam; sektör bakım döngüsü | 00 §2-3, 30 §1, 30 §5; liste işleme ayrıntısı aşağıda * |
| §7-1..8 | Ters değerleme, söz karnesi, çapraz doğrulama, KPI, konumlanma, portföye katkı, puan kartı, tez kartı | 40 §13, §2, §3, §8-5, §11, §12, §13 |
| §7-9..12 | Ö-10..Ö-13 | 40 §13, §5, §7 + §6, §13 |
| §8 | Haberde tez kontrolü | 40 §6 |
| §9 | Kaynak ağırlığı | 80 §1 |
| §10 | Temel analiz derinliği | 40 §4 |
| §11 | Olgun hisse tez sağlığı | 40 §6 |
| §12 | Betaya göre göreceli güç | 40 §8, 00 §2-1 |
| §13 | Öğren, kural öner; Claude verimi öncelik | 80 §5, 10 §5 |
| §14 | Kod önce (Ö-14), iddia denetimi (Ö-15), öncü sepet (Ö-16), beklenti evresi (Ö-17) | 90 §2, 60 §7-1, 90 §4, 40 §10 |
| §15 | Bilanço hazırlığı | 50 §1, §3 |
| §16 | Büyük şirket yanlılığı | 40 §9, 00 §3-4 |
| §17 | Enes'in paylaşımları | 60 §7-2 |
| §18 | Bilanço soruları, bekleyen kararlar, bağlar | 50 §2, §5; 70 §5 |

\* İzinli liste işleme (v1 §6 1-5; aynen geçerli):
1. Liste gelince `veri/izinli_hisseler.json`'a yazılır, eskisi `_arsiv.jsonl`'a taşınır.
2. Seçim yalnız listeden yapılır.
3. Sektör hükmünde "listede kaç hisse var" yazılır.
4. Yeni listede portföyde olup listede olmayan hisse Enes'e bilgi olarak bildirilir. Kuyruk listeye göre yeniden kurulur.
5. Liste 14 günden eskiyse günlük mesajda bir kez "yeni liste var mı" diye sorulur.

## 13_muhakeme.md
| v1 | v2 |
|---|---|
| Üç katmanda aynen; günlük asgari kart | 60 başı |
| §1 soruyu kur | 60 §1 |
| §2 anlaşmazlık türleri | 60 §2 |
| §3 ayırt edici kanıt, taban oran, eksik kanıt | 60 §3 |
| §4 kaynak tartma | 60 §4 |
| §5 en güçlü haller, ortadan bölme yasak, belirleyici değişken, ters sınama, çoğunluk | 60 §6 (kart), 00 §3-5 |
| §6 katmanlar arası tutarlılık | 60 §6 |
| §7 kart içeriği | 60 §6 |
| §8 muhakemeyi ölç | 80 §1 |
| §8-B önce veri, mekanizma, dışarıdan/içeriden, analog arşivi, kendi hatalarımız, olasılık ve sağlamlık | 60 §3, §6 |
| §8-C büyük kararda tartışma ve hakem | 60 §7-3 |
| §9 mesaja yansıma | 60 §8 |

## 08_karar_kurallari.md
| v1 | v2 |
|---|---|
| §1 körü körüne inanmama | 00 §3 |
| §2 dört senaryo, taban oran, kötü sonuç provası, bilinmeyenler, ikinci derece | 20 §4, 60 §3, §5-6 |
| §3 fikir değiştirme (Ö-6: sayısal kriter) | 70 §3, 70 §1 |
| §4 fikre sahip çıkma | 70 §3 |
| §5 önyargı listesi | 60 §9 |
| §6 beta tabanı, süreç ve sonuç, kademeli değişim, soğuma, tutarlılık, son karar Enes | 00 §2, 70 §3, 80 §1 |
| §7-1 tahmin karnesi | 80 §1 |
| §7-2 revizyon takibi (Ö-18) | 80 §3, 70 §2 |
| §7-3 yeniden dengeleme alarmı | 70 §7 |
| §7-4 içeriden işlemler ve 13F | 80 §3, §4 |
| §7-5 değerleme bandı | 70 §6 |
| §7-6 şeytanın avukatı | 80 §3 |
| §8 sektör rotasyonu, tarama, giriş/çıkış, değişim hızı | 30 §1, §5; 80 §3-4; 70 §3 |
| §9 olasılık ölçeği, opsiyon sınırı (Ö-1), eşikler | 70 §2-3 |
| §10 bağımsız hakem | 60 §7-3 |
| §11 geriye dönük inceleme, Enes kararları | 80 §4, 70 §4 |
| §12 büyük resim sentezi | 60 §5 |

## 06_guncelleme_protokolu.md
| v1 | v2 |
|---|---|
| Ne zaman bakılır | **Değişti:** 10 §2 modüller + §6 olay görevi |
| İşlem günlüğü, gerçek ağırlıklar | 70 §7 |
| Bilgi kaynakları | 20 §2, 30 §2, 40 §1, 50 §4 |
| Rakip bilançoları ve dökümler | 50 §4 |
| Tweet fikri sunma (fikir havuzu, tweet kuralları, son karar tweet tarafı) | 10 §7-7 (ayrıntı aynen: fikir `invest/fikir_havuzu.md`'ye; 2 kaynakla doğrulanmış; portföy tweet atmaz) |
| Karar çerçevesi (destekliyor / nötr / zayıflatıyor / bozuyor) | 40 §6 hüküm dili, 70 §2-3, 60 §5-6 (zincir etkisi) |
| Nasıl bakılır (sıra) | 10 §4 |
| Commit | 10 §4-8 |

## gorevler.md ve README
| v1 | v2 |
|---|---|
| Genel kontrol (5 günde bir) | **Değişti:** motorun her günü ile haftalık modül (80 §2); ayrı görev kapatıldı |
| X taraması (10 günde bir) | **Değişti:** haftalık modüldeki geniş X taraması (80 §2-3); günlük katman X aramaları sürüyor |
| Derin kontrol (15 günde bir) | **Değişti:** derin modül (14 günde bir, 80 §3) |
| Rakip ve kendi bilanço görevleri | **Değişti:** motor modülleri (50 §3-4); ayrı görevler kapatıldı |
| Veri günü görevleri (ÜFE, PCE, TÜFE) | 10 §6 olay görevi (aynı gün; v2 şablonuyla) |
| 13F, çeyreklik inceleme | 80 §4 (takvimde) |
| Ayrı portföy sohbeti, devir, kilit | gorevler.md (v2), 10 §1, 90 §5 |
| Sabit ilkeler: asimetri, beta ≥2, veri, günlük, son karar Enes, sonuç cümlesi, klasör sınırı | 00 §2, §5-7 |
| Kurulum kontrolü ve hatırlatma | 10 §1-4, README |

## Onaylı öneriler
| Öneri | v2 |
|---|---|
| Ö-1 opsiyon akışı en çok zayıf | 70 §2 |
| Ö-2 X önbelleği | 20 §2 |
| Ö-3 fiyat iddiası kendi hesabımızla | 00 §3-2 |
| Ö-4 büyük belgeler bölümle | 10 §1-6 |
| Ö-5 özet kartı ve arşiv | 30 §3, 40 başı |
| Ö-6 sayısal kriterler | 70 §1 |
| Ö-7 verim kuralları | 90 §3 |
| Ö-8 günlük bant | 70 §6 |
| Ö-9 tahvil panosu | 20 §1 |
| Ö-10 ters değerleme ızgarası | 40 §13 |
| Ö-11 aşağı yön kartı | 40 §5 |
| Ö-12 büyümenin kalitesi ve raporlama bayrakları | 40 §7, §6 |
| Ö-13 ayrışan görüş ve risk/getiri | 40 §13 |
| Ö-14 kod önce | 90 §2 |
| Ö-15 iddia denetimi | 60 §7-1 |
| Ö-16 öncü sepet | 90 §4 |
| Ö-17 beklenti evresi | 40 §10 |
| Ö-18 revizyon gecikmeli | 70 §2, 20 §3 |
| Ö-19 FRED/Hazine | 20 §1, 90 §3 |

## v2'de yeni olanlar (Enes 14.12 kararıyla)
1. Tek motor görev; modüller takvimden seçilir.
2. Bilginin değerine göre iş seçimi.
3. Tek doğru kaynak (`veri/tezler.csv`); PANO ve DURUM rakamları programla üretilir.
4. Kullanım bütçesi.
5. Basit kurallarla kıyas (hiç değişiklik yapmamak, eşit ağırlık, SPY).
6. Çeyreklik sistem denetimi: katkısız parçalar kesilir.
7. Sabit mesaj biçimi.

## Tartışma simülasyonundan eklenenler (Enes 14.12; ayrıntı arastirma/muhakeme/20261214_sistem_tartismasi.md)
| Kural | Yer |
|---|---|
| Biz / piyasa / kurum üçlüsü, 15 puan ayrışmada kart | 20 §6 |
| Kalibrasyon küçültmesi | 80 §6 |
| Senaryo işaret panosu | 20 §7 |
| Kör nokta taraması | 20 §8 |
| Faktör maruziyeti, gizli yoğunlaşma | 80 §7 |
| İsimsiz "sıfırdan alır mıydık" tablosu | 70 §8 |
| Olasılık bandı kuralları | 70 §2-ek |
| Konferans dökümleri, tedarik zinciri izi, ön ölüm | 40 §14 |
| Eşleşme kartı | 70 §9 |
| Fırsat maliyeti taraması | 70 §10 |
| Pozisyon büyüklüğü | 70 §11 |
| Hesaplanmış makro uyum, mekanizma kontrolü, senaryo çeşitliliği | 30 §6 |
| Sektör içi huni, darboğaz sahibi, elenenlerin takibi | 30 §7 |
| Ö-30 risk/getiri tek formül (Enes 15.12) | 40 §13-2 |
| Ö-31 ortak olay notu (Enes 15.12) | 10 §5 |
| X taraması olay görevinin kendi oturumunda, anahtar stdin (Enes 15.12 kredi; eski: ön tarama motor oturumunda) | 10 §6 |
| Analist soru-cevap okuması (Enes 15.12) | 50 §6 |
| Cevapsız analist sorusunun araştırılması (Enes 15.12) | 50 §6-6 |
