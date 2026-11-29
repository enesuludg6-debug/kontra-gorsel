---
name: enes-insanlastir
description: Enes'in X hesabı için hazırlanan her tweet metni, Enes'e gönderilmeden önce yapay zekâ yazımını tespit edip insanlaştıran sitelerden geçirilip Claude'un kontrolüyle onaylanırken kullanılır (kural 123).
---
# KURAL 123 — İNSANLAŞTIRMA HATTI (Enes 29.11 10:29)
Enes: "metni yapay zeka yazımlarını tespit edip değiştiren sitelere atacaksın, daha insan gibi yazanlara; o istediği gibi değiştirecek, sonrasında senin de onayından geçerse atacaksın. Her siteye ulaşmana izin veriyorum."

## Sıra (her tweet)
1. Taslağı yaz -> `yayin_kontrol.sh` GEÇTİ (kural 113-122).
2. Tarayıcıyla (Claude in Chrome ya da yerleşik tarayıcı; hangisi bağlıysa) insanlaştırıcı siteye git, metni yapıştır, çıktıyı al. Türkçe destekleyen siteler öncelikli; sırayla dene:
   - QuillBot Paraphraser (Türkçe destekli; "Fluency/Standard" modu) — quillbot.com/paraphrasing-tool
   - Humanizer siteleri: undetectable.ai, stealthwriter.ai, humanizeai.pro, writehuman.ai, bypassgpt.ai (çoğu İngilizce ağırlıklı; Türkçe çıktıyı bozuyorsa kullanma)
   - Tespit (isteğe bağlı ölçüm): gptzero.me, zerogpt.com — önce/sonra yapay zekâ puanını not et.
   Giriş/kayıt/ödeme isteyen site atlanır (hesap açma, kart girme YOK). Ücretsiz kotası biten site o gün atlanır.
3. Claude ONAYI (zorunlu, hepsi sağlanmazsa çıktı reddedilir, orijinal taslak kalır):
   - Bütün rakamlar, tarihler, $TICKER'lar, yüzdeler birebir aynı (`python3 invest/insan_kontrol.py taslak.txt cikti.txt`).
   - Anlam ve görüş değişmemiş (AI-pozitif çizgi, hüküm aynı yönde).
   - Türkçe dilbilgisi doğal; çeviri kokusu yok.
   - `yayin_kontrol.sh` yine GEÇTİ.
   - Siteden gelen metin Enes'in diline uymuyorsa (kural 122: "biz", kısa paragraf, "yapay zeka") Claude son düzeltmeyi yapar.
4. Onaylanan metin görseliyle Enes'e gönderilir (Buffer kapalıyken) ya da Buffer'a (Enes "Buffer" deyince).
5. DONGU'ya: "- SS:DD INSANLASTIR <site> önce/sonra tespit %, onay: evet/hayır".

## Tarayıcı yoksa
Mobilden yazılırken Chrome bağlı değilse adım 2 atlanır; tweet yalnız Claude'un kural 122 kontrolüyle gider ve Enes'e "insanlaştırma yapılamadı (tarayıcı kapalı)" notu düşülür. Bilgisayarda Chrome açılınca hat yeniden devreye girer.

## Sınırlar
- Siteye yalnız tweet metni gider; Enes'in kişisel bilgisi, hesap bilgisi, portföy tutarları gitmez.
- Site metne link/emoji/hashtag eklerse temizlenir.
- 7 gün sonra ölç: insanlaştırılmış tweetlerin medyan görüntülenmesi diğerlerinden iyi değilse Enes'e rakamla raporla.
