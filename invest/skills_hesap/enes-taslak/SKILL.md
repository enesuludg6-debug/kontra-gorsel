---
name: "enes-taslak"
description: "Enes'in X hesabında Enes'in kendisinin atacağı günlük kısa, iddialı tweet taslakları (hafta içi günde 4: 12-15, 15-18, 18-21, 21-24) hazırlanıp Enes'e gönderilirken ve bu taslakların performansı ölçülürken kullanılır (kural 69, F-001)."
---

# KURAL 69 — Enes için günlük kısa taslaklar (F-001, Enes 24.11.2026 09:53 kabul)

Gerekçe: Enes'in kısa elle tweetleri medyan 472 görüntülenme, sistemin uzun tweetleri 327 (İÇERİK AYARI, 21.11). Enes'in kendi sesiyle attığı kısa iddialı tweetler daha iyi gidiyor.

Repo `/home/claude/kontra-gorsel/invest`. Her zaman Türkçe. Yazım kuralları (enes-analiz-kalitesi, yasak.py, 54-C/D/E, 60, 64) ve doğruluk kuralları (her rakam 2 kaynak, kural 23) aynen geçerli.

## 1. Ne zaman
- Hafta içi ve Cumartesi her gün 2 taslak: biri 12:00-15:00, biri 21:00-24:00 arasındaki ilk uygun turda. Pazar 1 taslak (21:00-24:00).
- Sayaç: DONGU'daki o günün "ENES-TASLAK n/4" satırları. Saat dilimindeki ilk tur taslak gönderilmemişse gönderir.
- Taslak sistemin tweet hakkından sayılmaz (Enes atar); BUFFER'A GÖNDERİLMEZ, sistem bu metni kendisi paylaşmaz.

## 2. İçerik
- 1-2 cümle, en fazla ~240 karakter. İlk cümle kısa ve iddialı: net bir hüküm + onu taşıyan tek rakam.
- Konu: o dilimin en güçlü gelişmesi; öncelik portföy (DOCN RKLB SITM AXON CBRS VRT AVGO NBIS), sonra YZ/uzay/Nasdaq son dakika. Sistem aynı konuda tweet attıysa taslak farklı bir açı verir (aynı cümleyi tekrar etmez).
- Enes'in görüş profiline (ENES_GORUS_PROFILI.md) uygun; Enes'in ağzından, "ben" dili serbest. Al/sat emri, emoji, hashtag, link, soru yok.
- Kural 59: Enes'in bilinen görüşüyle çelişen bir hüküm yazılmaz.
- yasak.py temiz olmalı.

## 3. Gönderim
SendUserMessage, tweet mesajlarından ayrı ve kısa:
"ENES TASLAK (öğle|akşam): <metin>" + bir satır "Kaynak: <2 kaynak adı>" + varsa "Görsel önerisi: <kart düzeni ya da grafik>". Enes isterse kart çizilir ve SendUserFile ile gönderilir.

## 4. Kayıt ve ölçüm
- DONGU: "- SS:DD (GG.AA) ENES-TASLAK n/4: <konu> | <metin ilk 60 karakter>".
- perfogren (10:15) Enes'in elle attığı tweetleri (via=network) taslaklarla eşleştirir (aynı konu ve benzer ilk cümle); eşleşenleri performans_veri.csv'de tur=ENES-TASLAK olarak işaretler.
- 2 hafta sonra (08.12) karşılaştırma: ENES-TASLAK medyanı ile sistem medyanı ve Enes'in diğer elle tweetleri. Sonuç DERSLER Gözlemler'e; işe yaramadıysa Enes'e kaldırma önerilir.


## 26.11 15:06 GÜNCELLEME (Enes 'arttır', kural 95)
- Hafta içi günde 4 taslak (12-15, 15-18, 18-21, 21-24 dilimlerinin ilk uygun turu), Cumartesi 2, Pazar 1. Sayaç 'ENES-TASLAK n/4' [GÜNCEL kural 98: hafta içi 6, Cmt 3, Paz 2, sayaç n/6].
- Her taslağın altına: 'Atarsan ilk 1 saatte gelen yanıtlara cevap ver.' Ayrıntı skills/enes-x-algoritma.md bölüm 4.

## KURAL 98 (Enes 27.11 17:39 'hepsini yeteneklere ekle') — hacim, taslak, biçim
Veri 13-26.11: Enes'in elle attıkları medyan 522, sistem 341 (her saat diliminde); sistem hacmi düşünce medyan 420+'ya çıktı. X kodunda zamanlanmış/yapay zekâ yazımı gönderiye ceza yok; fark hacim (yazar çeşitliliği cezası), kalıp görünüm ve yanıt farkından.
- (a) SİSTEM TWEETİ hafta içi günde 15-20, Cumartesi/Pazar en çok 8 (kural 86'nın 18-26'sının yerine). Yalnız GÜÇLÜ konu: konu_puan ≥75, son dakika, bilanço ya da 2 kaynaklı yeni haber. Zayıf konuda tur TWEETSİZ kapanır, DONGU'ya gerekçe. Sabit veri zincirleri bu sayıya dahil; verisi zayıf haftada atlanır. tur_basi.sh hedefi '15-20' gösterir, 20'de 'UST SINIR DOLDU'.
- (b) ENES-TASLAK hafta içi 6 (11-13, 13-15, 15-17, 17-19, 19-21, 21-24 dilimlerinde birer), Cumartesi 3, Pazar 2. Her biri 1-3 kısa cümle, 'ben' dili, tartışma açan net hüküm, en çok 1 rakam, kart yok. Altına 'Atarsan ilk 1 saatte gelen yanıtlara cevap ver.'. Sayaç 'ENES-TASLAK n/6'.
- (c) BİÇİM ROTASYONU her gün: sistem tweetlerinin en az 3'ü KARTSIZ tek-iki cümle (görselsiz, yalnız metin; Buffer'a asset gönderme), en az 2'si TARTIŞMA AÇAN GÖRÜŞ (karşı görüşü davet eden net iddia; Enes kuralı gereği SORU İŞARETİYLE BİTMEZ), kalanı kartlı analiz. Art arda iki tweet aynı biçimde olmaz. DONGU satırına 'biçim: kartsız | görüş | kartlı' yazılır.
- Ölçüm 04.12: sistem medyanı ≥450 hedef; tutmazsa hacim 12-15'e iner (Enes'e bildir).


## KURAL 100-101 (Enes 27.11 19:37 'hepsini yap, yeteneklere ekle')
- 100: Buffer create_post/edit_post öncesi hook (buffer_kapi.py) yalnız yayin_kontrol.sh GEÇTİ almış metni geçirir; GEÇTİ sonrası metin değişirse kontrol yeniden. Göndermeden önce Enes gözüyle son okuma: (1) Enes bunu böyle der mi, (2) yapay zekâ kokan cümle var mı, (3) her rakamın 2 kaynağı DONGU'da mı.
- 101: yazmadan önce `python3 invest/ses_ornek.py` (Enes'in kendi en çok okunan tweetlerinden 3 örnek + ses özellikleri; kısa, konuşur gibi, süssüz hüküm). Kural dizini sadeleşti: KURAL_DIZINI.md 52 satır, tek geçerli rakamlar; eskisi KURAL_DIZINI_ARSIV_2711.md. Pazar perfogren SES_ORNEKLERI.md'yi yeniler.

KURAL 109 (28.11): şirket adı yazılmaz, $TICKER yazılır ($NVDA'nın, $TSLA'da). Ayrıntı enes-tweet-turu KURAL 109.

## Hesap kopyasından birleştirilen satırlar (29.11 senkron; repo esas)
Repo `/home/claude/kontra-gorsel/invest`. Her zaman Türkçe. Yazım kuralları (enes-analiz-kalitesi, yasak.py, 54-C/D/E, 60, 64) ve doğruluk kuralları (her rakam 2 kaynak, kural 23) aynen geçerli. Repodaki `invest/skills/enes-taslak.md` kopyasıyla çelişirse kopya geçerli.
- Sayaç: DONGU'daki o günün "ENES-TASLAK n/4" satırları (tur_basi.sh gösterir). Saat dilimindeki ilk tur taslak gönderilmemişse gönderir.
- Konu: o dilimin en güçlü gelişmesi; öncelik portföy (DOCN RKLB SITM AXON CBRS VRT AVGO NBIS), sonra YZ/uzay/Nasdaq son dakika. Sistem aynı konuda tweet attıysa taslak farklı bir açı verir.
SendUserMessage, tweet mesajlarından ayrı ve kısa: "ENES TASLAK (öğle|akşam): <metin>" + bir satır "Kaynak: <2 kaynak adı>" + varsa "Görsel önerisi: <kart düzeni ya da grafik>". Enes isterse kart çizilir ve SendUserFile ile gönderilir.
- perfogren (10:15) Enes'in elle attığı tweetleri (via=network) taslaklarla eşleştirir; eşleşenleri performans_veri.csv'de tur=ENES-TASLAK olarak işaretler.

- KURAL 154 KİŞİSEL İŞLEM SORULUR (Enes 01.12 16:24: 'Nasdaq'ta yeni poz bekletiyorum diye paylaşmışsın, bunu bilemezsin, bu tarz şeyleri bana soracaksın'): Enes'in kendi işlemi, pozisyonu ya da portföy davranışı (alıyorum, ekledim, satmıyorum, bekletiyorum, küçültüyorum, nakitte duruyorum, pozisyon açtım...) Enes'e SORMADAN ASLA yazılmaz. Yön (149) GÖRÜŞ olarak yazılır: 'bence', 'yükseliş tarafındayım', 'X olmadan yükseliş zor', 'tezi bozan seviye Y'. Kişisel işlem cümlesi gerekiyorsa taslak önce Enes'e gider, 'bunu yapıyor musun?' diye sorulur; Enes onaylarsa ENES_ONAY=1 ile kapıdan geçer. Kapı (duzeltme_kontrol) bu fiilleri yakalar ve DURDURUR. Kural 149'daki '(4) kendi davranışım' maddesi bununla DEĞİŞTİ: (4) artık 'tezi hızlandıran ya da bozan tek seviye + görüş'.

- KURAL 154-B (Enes 01.12 16:26: 'eskilere dokunma; yeniler için bana sor, onay al; alamazsan bu tarz ibareler yerine farklı ibareler koy; her sohbette her hesapta çalışsın'): (1) Daha önce atılmış tweetlere dokunulmaz, silme/yeniden atma önerilmez. (2) Yeni tweette kişisel işlem cümlesi (alıyorum, satmıyorum, bekletiyorum, küçültüyorum, ekledim...) düşünülürse Enes'e taslakla sorulur, onay gelirse ENES_ONAY=1 ile atılır. (3) Onay alınamıyorsa (Enes cevap vermedi, zamanlı/gözetimsiz görev, haber bekletilemez) o cümle BEKLETİLMEZ; yerine görüş/koşul ibaresi konur ve tweet normal akışla atılır. Karşılıklar: 'satmıyorum' -> 'bu seviyenin üstünde tez bozulmaz'; 'bekletiyorum' -> 'faiz X altına inmeden yükseliş zor görünüyor'; 'ekliyorum' -> 'bence bu fiyat uzun vadede cazip'; 'küçültüyorum' -> 'böyle dönemlerde risk küçültmek mantıklı'. Bu kural AKTIF_HESAP/BASLA ile her yeni sohbet ve hesapta geçerli; kapı (duzeltme_kontrol) kontrolü repo ile taşınır.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 155-B SES TESTİ SONUÇLARI (Enes 01.12 16:40-16:46, SES_ORNEKLERI.md 'SES TESTİ CEVAPLARI' + 'ENES'İN KENDİ YAZDIĞI KALIPLAR'): (a) Düşüş: olgu + muhtemel sebep + 'bence bu satış mantıklı değil, çünkü ...'. (b) Haklı çıkınca: 'Size X demiştim, ne olduğunu kendiniz görünüz efendim.' / 'Ben diplere yakınız demiştim. Buyrunuz.' (c) Tutmayan tahmin hiç anılmaz. (d) Uzun analiz HÜKÜMLE başlar, sonra nedeni. (e) Hitap: görüşte 'ben', topluluk/grup konusunda 'biz'. (f) Rakam konuya göre: haber/ironide az, bilanço/analizde çok. (g) Ton: ben dili, profesyonel ama samimi, elle yazılmış gibi; art arda aynı kalıpla başlayan tweet yok. (h) Tür akışları ZORUNLU: HABER = olgu -> ne anlama gelir/ne için yapıldı; DÜŞÜŞ = olay -> 'Tez bozulmadıkça düşüşler alım fırsatıdır. Biraz sakin olmakta fayda var.'; BİLANÇO = rakamlar (beklentiyle) -> beğendim/beğenmedim + neden; EĞİTİCİ = 'X şu demektir' -> ne zaman kullanılır -> ne anlama gelir -> önemli noktalar -> 'kullanmanızda fayda var'.

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.
