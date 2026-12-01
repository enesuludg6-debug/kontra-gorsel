---
name: "enes-buyuk-cerceve"
description: "Enes'in X hesabında büyük bir kurumun (Citadel, Goldman, Morgan Stanley vb.) yeni notunu ya da piyasa rejimini tarihsel bir dönemle (2018, 2022, 2000 gibi) takvim takvime eşleyen, erişimi takipçi sayısının çok üstüne çıkabilen 'büyük çerçeve' makro tweetleri ve haftalık eşleme serisini hazırlarken kullanılır (kural 81-82)."
---

# KURAL 81-82 — Büyük çerçeve tweeti ve haftalık eşleme serisi (Enes 24.11.2026 21:12)

Çıkış noktası: 3.000 takipçili bir hesabın Citadel Securities'in 2018 benzetmesi üzerine yazdığı uzun gönderi 50.000 görüntülenme aldı (takipçisinin ~16 katı). Bizim aynı dönemdeki medyanımız ~340. Fark konudan değil YAPIDAN geliyor. Repo `/home/claude/kontra-gorsel/invest`, her zaman Türkçe.

## 1. Gönderiyi çok okutan 8 yapı taşı
1. **Ödünç otorite + tazelik:** İlk cümlede büyük bir kurum ve BUGÜN çıkan not ("Citadel Securities bugün ... not yayımladı"). Okur "bunu ilk burada gördüm" der, paylaşır.
2. **Herkesin hatırladığı bir dönem:** 2018 Noel dibi, 2022 ayı piyasası, 2000. Korku anında okur "bu sefer de öyle mi" sorusunun cevabını arar.
3. **Kesin tarihli hikâye:** "3 Ekim Powell, 19 Aralık artırım, 24 Aralık dip, 4 Ocak dönüş". Tarihler okura uzmanlık hissi verir ve kaydedilir.
4. **Düşünce değişimi:** "Hafta sonu 2022 dedim, inceledim, 2018'e daha çok benziyor." Fikrini veriyle değiştiren biri güven verir.
5. **Somut yol haritası:** Endeks için tarih + seviye (27.000 → 22.600 → 25.000 → 30.000). Tartışma, yanıt ve alıntı üretir; okur kaydeder.
6. **En kritik tek nokta:** "Bence işin en kritik kısmı şu" + bir mekanizma (enflasyon %3 üstündeyken Fed dönüş yapamaz).
7. **Okurun takvimine bağlanan sonuç:** "Noel Baba rallisi beklemiyorum." Herkesin aklındaki mevsimsel inanca karşı net cümle.
8. **Seri sözü:** "Bu tabloyu her hafta güncelleyeceğim." Takip etmek için sebep verir. Takipçi buradan gelir.

## 2. KURAL 81 — Büyük çerçeve tweeti (haftada 2, tercihen 12-15 ya da 21-24)
- Tetikleyici: (a) büyük kurumun aynı gün/dün çıkan makro notu (2 kaynak: Bloomberg/Reuters + Investing/Yahoo vb.), ya da (b) Nasdaq 100'de zirveden %10 ve üstü düşüş, %10 üstü sıçrama, Fed rejim değişikliği.
- Yapı (sıra serbest ama hepsi olur): kurum + tazelik açılışı → tarihsel dönemin kesin tarihli 3-5 durağı → bugünle 2-3 ortak işaret ve EN AZ 1 kritik fark (biz bu farkı bulduğumuz için daha bilgili görünürüz) → "takvim takvime eşleme" sonucu → bizim mekanizma yorumumuz → seri sözü.
- Eşleme seviyeleri BİZİM tahminimiz olarak değil, tarihsel yolun mekanik sonucu olarak yazılır: "2018'in yolunu bugünkü zirveye uygularsam dip 24.100 civarına denk geliyor." Hesap Yahoo verisiyle `python3 invest/esleme.py` ile yapılır (kendi hesabım), kapanış bazlı. Hedef fiyat, al/sat, "nakit yapın / ekleyin" YOK (kesin kurallar). Enes kendi planını yazmak isterse bu enes-taslak ile ona taslak olarak gider.
- Uzun tek tweet (uzun yazı tavanı, kural 32 kalıbı serbest); kart: eşleme grafiği (cizgi/zaman) ya da takvim.
- Kural 74 uzmanlık izi en az 3 (kesin emsal U4 + kendi hesap U3 + ikinci derece etki U5).
- DONGU türü BUYUK-CERCEVE; performans ayrıca ölçülür.

## 3. KURAL 82 — Haftalık eşleme serisi ("Nasdaq 100: 2018 ve 2022 haritası #N")
- Her Cuma 22:30 (ABD kapanışından önce son tur) ya da Cumartesi 12:30: tek tweet + kart. Numaralı seri (#1, #2 ...), DURUM.md'de sıradaki numara.
- İçerik: bugünkü Nasdaq 100 zirveden kayıp ve zirveden bu yana geçen işlem günü; aynı günde 2018 ve 2022 yolu nerede (kendi hesabım); hangisine daha yakın gidiyoruz (fark puanı); önümüzdeki haftanın takvimi (Fed, PCE, TÜFE, büyük bilanço).
- KURAL 23 ile uyum: seri BİZİM tahminimizi değil, tarihsel yolları gerçekleşenle karşılaştırır. Tarihsel yoldan ayrışma "tutmayan tahmin" değil, veridir ve yazılabilir. Kendi tahminimizi ölçen cümle yazılmaz.
- Seri başlangıcı: Cuma 27.11 (Şükran Günü sonrası yarım gün) ya da Cumartesi 28.11.

## 4. Ölçüm
- 08.12 ve sonrası her Pazar: BUYUK-CERCEVE ve seri tweetlerinin göreli görüntülenmesi, beğeni/1000, yanıt+repost, kaydedilme; takipçi değişimi (Buffer kanal). Hedef: göreli görüntülenme ≥ 2,0.

## Hesap kopyasından birleştirilen satırlar (29.11 senkron; repo esas)
1. **Ödünç otorite + tazelik:** İlk cümlede büyük bir kurum ve BUGÜN çıkan not. Okur "bunu ilk burada gördüm" der, paylaşır.
3. **Kesin tarihli hikâye:** "3 Ekim Powell, 19 Aralık artırım, 24 Aralık dip, 4 Ocak dönüş". Tarihler uzmanlık hissi verir ve kaydedilir.
5. **Somut yol haritası:** Endeks için tarih + seviye. Tartışma, yanıt ve alıntı üretir; okur kaydeder.
6. **En kritik tek nokta:** bir mekanizma (enflasyon %3 üstündeyken Fed dönüş yapamaz).
7. **Okurun takvimine bağlanan sonuç:** "Noel Baba rallisi beklemiyorum" gibi mevsimsel inanca karşı net cümle.
8. **Seri sözü:** "Bu tabloyu her hafta güncelleyeceğim." Takip etmek için sebep verir.
- Tetikleyici: (a) büyük kurumun aynı gün/dün çıkan makro notu (2 kaynak), ya da (b) Nasdaq 100'de zirveden %10 ve üstü düşüş, %10 üstü sıçrama, Fed rejim değişikliği.
- Yapı: kurum + tazelik açılışı → tarihsel dönemin kesin tarihli 3-5 durağı → bugünle 2-3 ortak işaret ve EN AZ 1 kritik fark (bizi daha bilgili gösteren) → takvim takvime eşleme sonucu → bizim mekanizma yorumumuz → seri sözü.
- Eşleme seviyeleri tahminimiz olarak değil, tarihsel yolun mekanik sonucu olarak yazılır ("2018'in yolunu bugünkü zirveye uygularsam dip 24.100 civarına denk geliyor"). Hesap `python3 invest/esleme.py` (Yahoo verisi, kapanış bazı, kendi hesabım). Hedef fiyat, al/sat, "nakit yapın / ekleyin" YOK. Enes kendi planını yazmak isterse enes-taslak ile ona taslak gider.
- Uzun tek tweet; kart: eşleme grafiği ya da takvim. Kural 74 uzmanlık izi en az 3 (U4 kesin emsal + U3 kendi hesap + U5 ikinci derece etki). DONGU türü BUYUK-CERCEVE.
- Her Cuma 22:30 ya da Cumartesi 12:30: tek tweet + kart, numaralı seri; sıradaki numara DURUM.md'de.
- İçerik: Nasdaq 100 zirveden kayıp ve zirveden beri geçen işlem günü; aynı günde 2018 ve 2022 yolu nerede (esleme.py); hangisine daha yakınız; haftanın takvimi (Fed, PCE, TÜFE, büyük bilanço).
- KURAL 23 ile uyum: seri kendi tahminimizi değil tarihsel yolları gerçekleşenle karşılaştırır; tarihsel yoldan ayrışma veridir, yazılabilir. Kendi tahminimizi ölçen cümle yazılmaz.
- #1: Cuma 27.11 ya da Cumartesi 28.11.
- Her Pazar ve 08.12: BUYUK-CERCEVE ve seri tweetlerinin göreli görüntülenmesi, beğeni/1000, yanıt+repost; takipçi değişimi. Hedef göreli görüntülenme ≥ 2,0.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
