---
name: enes-karne-guncelleme
description: Enes'in X hesabında iyi giden tweete yeni veriyle güncelleme tweeti (kural 86-h) ve Cumartesi 20:25 yalnız tutan yorumların haftalık karnesi (kural 86-g) hazırlanırken kullanılır.
---
# Güncelleme tweeti ve haftalık karne (kural 86-g, 86-h)

## A) Güncelleme tweeti (86-h)
- Tetik: tweet atıldıktan sonraki 2 saat içinde 2.000+ gösterim YA DA 15+ beğeni (Buffer `get_post` / `list_posts` metrikleri ya da `perf_isle.py`), VE o konuda 2 kaynaklı YENİ veri (fiyat 2 puandan fazla değişti, şirket açıklaması, resmi veri).
- Zaman: yeni veriden sonraki 20-60 dk. Günde en çok 2; kural 80 alıntı sayısına dahil değil, günlük tweet sayısına dahil.
- Metin: ilk satır "Saat SS:DD tweetine güncelleme:" + tek yeni olgu (rakamla). En çok 2 paragraf, en çok 3 rakam. Önceki tweetteki iddia doğrulandıysa bunu sade söyle, abartma; ters gittiyse sadece yeni olguyu yaz.
- Kart: önceki kartın aynı düzeni, yeni son veriyle (kart3 "son veri" damgası değişir).
- Tür GUNCELLEME; kayıtta `--konu` içine önceki Buffer id.

## B) Haftalık karne (86-g) — Cumartesi 20:25, sabit görev `karne`
- Kaynak TEK: `python3 invest/yorumlar.py karne 7` (repodaki yorum defteri; Enes sık sohbet/hesap değiştirdiği için sohbet geçmişine ve görevlere güvenilmez). Önce `python3 invest/yorumlar.py bekleyen`: kontrol tarihi geçmiş ama sonucu yazılmamış yorumu önce sına, `yorumlar.py sonuc` ile yaz.
- YALNIZ TUTAN yorumlar paylaşılır (Enes 25.11 18:06: "tutmayanları paylaşma sadece tutanlar"). Tutmayan ve kısmen tutanlar tweete, karta, alt metne yazılmaz; yalnız DONGU iç notu. İsabet oranı ya da "X/Y tuttu" yazılmaz.
- Tutan 2'den azsa karne atılmaz; DONGU'ya "karne: yeterli tutan yok".
- Metin: "Bu hafta tutan yorumlarım" + en çok 6 satır "GG.AA • konu • ne dedim • ne oldu (rakam)" + tek kapanış cümlesi (gelecek haftanın izlenecek tek eşiği).
- Abartı yok ("hep bildim", "yine haklı çıktık"). Getiri yüzdesi/işlem bildirimi yok.
- Kart: kart3 `siralama` (yeşil), satır başına tarih + konu + sonuç rakamı. Tür KARNE, kalıp N ya da C.

## KURAL 117 — "NE DEMİŞTİM, NE OLDU" SERİSİ (Enes 28.11 20:44; eski 'Bu hafta tutan yorumlarım' listesi İPTAL)
- Haftada 2: 1 TEKNİK (Cumartesi 20:25 sabit görevi), 1 TEMEL (aynı görev, 25 dk sonra). Görev dosyası: invest/gorevler/karne.md.
- Yalnız TUTAN ve BİLMESİ EN ZOR tek yorum (piyasa tersini bekliyordu / eşiğe %1'den yakın / kısa sürede tuttu). Tutmayan hiç yazılmaz.
- Anlaşılır biçim: ilk satır neyin tuttuğunu net söyler; sonra 'ne zaman ne demiştim' + 'ne oldu (rakam, tarih)'; son satır 'Ne demiştim, ne oldu serisinin teknik/temel ayağı bu.' Liste, '•', birden çok yorum yok. Kart kart4 kiyas (NE DEMİŞTİM / NE OLDU).
- Örnek (teknik, 28.11): 'Geçen hafta Nasdaq 100 için yazdığım eşik tuttu. 25 Kasım'da endeks gün içinde 24.971'e, 24.980'deki ayı piyasası eşiğinin 9 puan altına indi ve oradan döndü. O akşam eşik kapanış bazında kırılmadıkça ayı piyasası başlamaz demiştim. Kırılmadı, cuma günü 26.726'dan kapattı; eşiğin %7 üstünde. Ne demiştim, ne oldu serisinin teknik ayağı bu.'
- Seriyi beslemek için her gün en az 1 ölçülebilir TEMEL yorum (bilanço/rehber/marj/konsensüs, tarih + eşik) `yorumlar.py ekle` ile deftere yazılır.

## KURAL 117-B — SERİ BAŞLIK VE AKIŞ FORMATI (Enes 28.11 20:48, ikinci silmeden sonra; 117'deki biçimin yerine geçer)
Enes: "başlık şu olacak: ne demiştik ne oldu. Bildiğiniz üzere şu şu tarihte şöyle şöyle demiştik, şöyle şöyle oldu."
- 1. satır TAM OLARAK: `Ne demiştik, ne oldu` (soru işareti yok, başka kelime yok).
- 2. paragraf `Bildiğiniz üzere <gün Ay>'da ...` ile başlar: o günkü durum + `... demiştik.` (çoğul "demiştik", "demiştim" değil).
- 3. paragraf ne oldu: kısa, rakam ve tarihle (`... oldu / kapattı / açıkladı`).
- Kapanışta "serinin teknik/temel ayağı bu" gibi meta satır YOK.
- Kart: kart4.kiyas kicker 'NE DEMİŞTİK, NE OLDU', sol 'Ne demiştik · tarih', sağ 'Ne oldu · tarih'.
- Örnek (28.11 atılan): "Ne demiştik, ne oldu / Bildiğiniz üzere 25 Kasım'da Nasdaq 100 gün içinde 24.971'e inmiş, 24.980'deki ayı piyasası eşiğinin 9 puan altını görmüştü. O akşam eşik kapanışta kırılmadıkça ayı piyasası başlamaz demiştik. / Eşik kapanışta kırılmadı. Endeks cuma günü 26.726'dan kapattı, eşiğin %7 üstünde."

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
