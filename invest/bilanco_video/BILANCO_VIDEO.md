# KURAL 219: BİLANÇO GÖRÜŞMESİ SORU-CEVAP VİDEOLARI (Enes 18.12.2026)

**Tetikleyici:** Enes bir bilanço görüşmesi metninin linkini gönderir (stockanalysis, Seeking Alpha, şirket IR vb.) ya da "<TICKER> bilanço görüşmesi videoları" yazar. Soru sorulmaz, aşağıdaki iş baştan sona yapılır.

## 1. Metni oku
- WebFetch ile linki iki parça halinde oku (soruların ilk yarısı, ikinci yarısı). İstem: soruyu soran analistin adı ve kurumu, cevabı veren yöneticinin adı ve unvanı, cevaptaki her rakam/tarih/ürün adı; metin aynen değil, ayrıntılı özet.
- Shell'den site çoğu zaman kapalı; WebFetch yeter. Belirsiz rakamı (birimi yok, anlamsız oran) videoya koyma.

## 2. Soru seç
- En önemli 5-8 soru: talep/fiyat görünürlüğü, marj, arz/kapasite, yatırım harcaması, geri alım/temettü, rehber, yeni ürün, son dönemin tartışmalı konusu.
- Her video tek soru + cevap. Konuşmacı özetten belli değilse "<Şirket> yönetimi".

## 3. İçerik dosyası
- `invest/bilanco_video/ornek_MU_q1fy27.py` biçiminde `<TICKER>_<donem>.py` yaz: TICKER, BASLIK_UST, KAYNAK, VIDEOS.
- Her sahne cümle cümle `(en, tr)` çifti. Ses ve alt yazı Türkçe `tr` metninden üretilir (`en` yalnız kayıt için). Cümle 25 kelimeyi geçmesin, alt yazı 3 satırı geçmesin.
- Cevap sahnesinde `stat`: en fazla 2 satırlık öne çıkan rakam kutusu.
- Metin birinci tekil özet (yönetimin ağzından), birebir alıntı değil.

## 4. Render
```
cd invest/bilanco_video && ./kur.sh          # bir kez: Türkçe ses modeli (GitHub, Coqui glow-tts tr + hifigan)
CIKTI=<scratchpad> python3 video.py <TICKER>_<donem>.py
```
- Görünüm: 1280x720 beyaz zemin, sol üstte şirket logosu (`invest/g/v5_<TICKER>.jpg`, yoksa önce logo kartını hazırla), "ANALİST SORUSU / YÖNETİM CEVABI" etiketi, konuşmacı, başlık, rakam kutusu, siyah bant içinde Türkçe alt yazı, altta "Sesler yapay seslendirmedir" notu.
- Ses: soru normal, cevap biraz kalın (aynı model). Sayılar/kısaltmalar `tr_norm.py` ile okunuşa çevrilir; yeni kısaltma çıkarsa REPL listesine ekle.
- Render sonrası en kalabalık 2 kareye bak (taşma, üst üste binme).

## 5. Teslim
- Videoları SendUserFile ile gönder.
- Aynı mesajda her video için paylaşım metni (tweet tarafı):
  - Seri girişi: "$TICKER bilanço görüşmesinde analistler N kritik soru sordu: ... Her soruyu ve yönetimin cevabını kısa bir videoyla Türkçe anlattım."
  - Video başına 2 kısa paragraf, ilk cümle $TICKER ile ve rakamla başlar, yalnız videodaki rakamlar.
  - Enes sesi: birinci tekil, sade Türkçe, emoji/hashtag/soru yok, al/sat tavsiyesi yok. 7 metnin 2-3'ünde tek cümlelik "Bence ..." görüşü.
  - Sonuna not: rakamları görüşme sayfasından teyit et; "(Yapay seslendirme)" eklenebilir.
- Buffer'a otomatik atılmaz; Enes kendisi paylaşır (isterse Buffer'dan atılır).
