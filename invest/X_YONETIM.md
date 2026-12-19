> ARŞİV (Enes 19.12.2026): bu dosya artık kural kaynağı DEĞİL. Tek geçerli dosya invest/ENES_CALISMA.md. Okuma, uygulama.

# X HESAP YÖNETİMİ ARAŞTIRMASI (29.11.2026)
Kaynaklar: xai-org/x-algorithm (Ocak 2026 Grok tabanlı Phoenix; varsayılan ağırlıklar 13.08.2026'dan beri repoda), postinstantly.com/guides/x-algorithm (Kasım 2026 ağırlık tablosu), buffer.com/resources/twitter-timeline-algorithm (2026), opentweet.io, xpert.so, terezatizkova.com.

## Ağırlıklar (Kasım 2026 varsayılan, olasılık çarpanı)
like 0,708 | reply 5,0 (+15 karşılıklı takip) | repost 1,0 | quote 5,0 | dwell 0,05 | profil tık 0 | post tık 0,274 | link açma 0,2 | follow 4,0 | link kopyalayarak paylaşım 20,0 | DM paylaşım 5,0 | genel paylaşım 2,118 | video 0 | foto büyütme 0,05 | ilgilenmiyorum -53,07 | sessize alma -58,8 | engel -31,2 | şikâyet -234.
2023 eski sıralayıcı (hâlâ referans): yazarın yanıtladığı yanıt +75 (beğeninin 150 katı), yanıt +13,5 (27 kat).

## Mekanizma
- Yazar çeşitliliği: aynı yazarın ilk postundan sonraki her postu azalan çarpanla (taban değere kadar) düşürülür.
- Takip edilmeyenlerin yanıt/repostları öneriden filtrelenir; 48 saatten eski postlar düşer; ağ dışı postlar <1 çarpanla.
- Görünürlük filtresi: engelleme/şikâyet/spam oranı hesabın etiketini düşürür (göster, uyarı, gizle, düşür).
- Dağıtım: önce takipçilerin ~%5-15'i; ilk saat güçlüyse takipçiye, sonra ilgili takip etmeyenlere.
- Premium: Buffer'ın 18,8 milyon post analizine göre post başına ~10x erişim.
- Biçim: metin medyan etkileşimi %3,56, görsel %3,40, video %2,96, link %2,25 (Buffer). Kasım 2026 kodunda link cezası yok; ürün başkanı linkleri yanıta koymaya gerek olmadığını söylemiş.
- Hashtag: çok sayıda hashtag zarar verebilir (X açıklaması).

## Bizim verimizle birleşim (29.11)
- Hacim kovaları (son 21 gün): 21-35 tweet/gün tweet başı medyan 434, günlük toplam 17.016; 36+ tweet: 352 / 26.309; 13-20: 374 / 6.707. Yüksek hacim toplamı artırıyor ama tweet başı düşüyor (yazar çeşitliliği cezası) -> yonetici_plan.py ikisini birlikte tartar.
- En iyi türler: vadeli, derin analiz, son dakika, teknik, portföy, eğitici ("X ile Y farkı").
- Saat: 06-09 (az veri ama yüksek), 21-24, 12-15, 18-21.
