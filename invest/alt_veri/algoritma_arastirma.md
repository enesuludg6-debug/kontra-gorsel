# X ALGORİTMASI ARAŞTIRMASI (09.12.2026, Enes 13:49 "aşırı görüntülenmenin yolu")
Kaynak: github.com/xai-org/x-algorithm (son commit b69f594, 09.12 08:11 UTC) doğrudan okundu + X taraması + kendi 268 tweetimiz + 9 emsal hesap.
KARAR ENES'TE: aşağıdaki kural önerileri henüz kurala eklenmedi.

## 1. Koddan kesin bulgular
- Ağırlıklar (home-mixer/params/param.rs): link kopyalama 20, yanıt 5, alıntı 5, DM ile paylaşım 5, takip 4, paylaşım 2.1, RT 1, beğeni 0.708, tıklama 0.27, gönderiye girip okuma süresi 0.385 (akışta okuma 0.0075'in 50 katı), profil tıklama 0.
  Negatif: ilgilenmiyorum -55.7, sessize alma -58.8, engelleme -31.2, şikâyet -234. Tek "ilgilenmiyorum" ≈ 79 beğeniyi siler.
- Ortak takip (karşılıklı takip) yanıt ağırlığı x15 (BidirectionalFollowReplyWeightBoost, Temmuz 2026).
- Yazar çeşitliliği: aynı yenilemede 2. gönderi x0.625, 3. x0.44, taban x0.25 (decay 0.5 floor 0.25).
- Takip etmeyene gösterim x0.75.
- YENİ GÖNDERİ KEŞFİ (author_cold_start.rs): ≤50.000 takipçili hesabın, yanıt/RT olmayan, ≤2 saatlik ve <200 akış görüntülenmeli gönderisi Thompson örneklemeyle akışın 15-16. sırasına sokulur. Ödül = BEĞENİ / AKIŞ GÖRÜNTÜLENMESİ, ön varsayım %1,5. İlk 2 saatte beğeni oranı %1,5'i geçen gönderi keşfe girer. Bizim medyan beğeni oranımız %0,59; 268 tweetin yalnız 5'i %1,5 üstünde.
- llm_slop_user (abuse-enforcement-service/rules/enforcement_user.yaml): yüksek takipçili / yüksek itibarlı hesaplar kontrolden muaf; küçük hesap bu etiketi alırsa 7 gün SpamHighRecall -> visibility-filtering: gönderileri TAKİP ETMEYENLERE GÖSTERİLMEZ, bildirimlerden düşer. Takipçi ve yazar görmeye devam eder. Model: UserEmbeddingPostSpamBot (gönderi gömmeleri + davranış).
- llm_slop_post: yanıt gönderisine 30 gün RiskyHighVizReply.
- Grox "banger" sınıflandırıcı: her gönderiye dil modeliyle slop_score, isHighQuality, konu etiketi (istem gizli).
- Etkileşim yemi etiketleri PROMOTES_REPLIES / SHARES / CLICKS: etiketli gönderi o etkileşimden puan almaz ("yorumlara yazın", "RT'le").
- Olumsuz duygu etiketi var (düşürme şimdilik kapalı).
- Premium sıralamada yok (yalnız izleyici tarafı).

## 2. Kendi verimiz (268 olgun tweet, 28.11-08.12; oran = görüntülenme / önceki 14 gün medyanı)
- Görüntülenme/takipçi x0,28 (620 / 2.221). Emsaller x0,7-2,2. Görüntülenmemiz ≈ yalnız takipçi kitlesi; dış keşif zayıf.
- Medyan yanıt oranı %0,000 (emsal %0,04-0,12). ≥2 yanıt alan 21 tweet x2,44.
- Görselli x0,91 / görselsiz x1,10 (görselimiz %80; emsaller %0-45).
- >1000 karakter x1,37 (n=7); ≤280 x1,06.
- Saat: 19-22 x1,24, 12-16 x1,11, 16-19 x1,04, 22-01 x0,94, 09-12 x0,78, 01-09 x0,69.
- Günlük sayı (15.11-02.12): sayı arttıkça tweet başı medyan düşüyor (r=-0,42), günlük toplam artıyor (r=+0,85).
- Aramada görünüyoruz (from:eufinans 20/20), kesin bir kısıt kanıtı yok.

## 3. Emsaller (kendi tweetleri, RT hariç)
Lion__1905007 x2,22 (kısa, keskin, kişisel gözlem, yerel konu) | shallowdives1 x1,88 (cüretli tahmin, ilk tekil) |
AkannBerkant x1,38 (2.900 kr uzun yazı, birinci tekil, kavgalı başlık, yer imi %0,16) | burhan_yilmazz x1,06 (soru + iddia) |
CetinTar x0,91 (uzun yazı) | VanquishTrader x0,85 (4.800 kr uzun rapor).
TR'de son 1 haftanın en yüksek oranlıları: kişisel ders hikâyesi (3,7k takipçi 120k gör), tanınan birine karşı görüş, "büyük iddia bırakıyorum",
işe yarar araç/kaynak (yer imi yüksek), basit gerçek soru ("Yarın tavan yapacak hisse var mı?" 51 yanıt). Neredeyse hepsi görselsiz, birinci tekil.
