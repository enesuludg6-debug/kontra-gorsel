#!/usr/bin/env python3
"""Kural 102 (Enes 27.11 23:34 'artık her tweet benim sesimle yazılacak'): Enes sesi kapısı.
Enes'in en çok okunan tweetleri kısa, konuşur gibi, süssüz. Bu betik metni stdin'den okur:
- 28 kelimeyi aşan cümle = HATA (Enes'in en uzun cümleleri ~25 kelime)
- cümle ortalaması 18 kelimeyi aşarsa = HATA
- rapor dili kalıpları (söz konusu, ilgili olarak, bu bağlamda, dikkat çekici, önemle, mevcut durumda, ...) = HATA
Çıktı: 'SES TEMIZ' ya da 'SES HATA' + nedenler."""
import sys, re
t = sys.stdin.read()
cumle = [c.strip() for c in re.split(r"(?<=[.!?])\s+|\n+", t) if c.strip() and not c.strip().startswith(("-", "•"))]
uz = [(len(c.split()), c) for c in cumle]
hata = []
for n, c in uz:
    if n > 22: hata.append(f"çok uzun cümle ({n} kelime): '{c[:60]}...' -> böl, Enes kısa konuşur")
if uz and sum(n for n, _ in uz) / len(uz) > 13: hata.append(f"cümle ortalaması {sum(n for n,_ in uz)/len(uz):.1f} kelime > 13 -> kısalt (Enes medyan 8)")
RAPOR = r"gerekçem basit|kısacası|işin özü|söz konusu|ilgili olarak|bu bağlamda|dikkat çekici|(?<!\w)önemle|mevcut durumda|bu çerçevede|göz önünde bulundur|altını çiz|belirtmek gerek|ifade etmek gerek|kayda değer|nitelendir|yadsınamaz|şüphesiz ki|bir yandan .* öte yandan"
for m in set(re.findall(RAPOR, t.lower())): hata.append(f"rapor dili: '{m}' -> Enes böyle konuşmaz")
top = len(t.split()) if not re.search(r"(?m)^•.*Bkl\.", t) else sum(len(c.split()) for c in cumle)  # kural 160: bilanço madde satırları sayılmaz
import os
# Enes 05.12 13:00: 60 kelime sınırı kaldırıldı (öğrenme: >60 kelimelik sistem tweetleri +%82).
# KURAL 180 (Enes 03.12 el düzeltmeleri)
for _r, _m in [(r"(?i)\b(rakam|kısım|nokta|konu|mesele)\s*:", "180-a: iki nokta ile etiket kurma, virgülle akıt"),
               (r"(?im)^(Bedeli de var|İşin öbür tarafı var|Bir de şu var|Madalyonun öbür yüzü var)\.", "180-b: tek başına geçiş cümlesini sil"),
               (r"(?i)\bdönüş yok\b", "180-d: isim yerine fiil ('dönmüyor')")]:
    if re.search(_r, t): hata.append(_m)
if len(re.findall(r"(?i)\b\w+(mış|miş|muş|müş)(tı|ti|tu|tü|sa|se)?\b", t)) > 1: hata.append("180-C: '-mış' aktarımı tweet başına en çok 1, arada bir kullan")
# BEN DİLİ (Enes 06.12 18:08): birinci çoğul yok
_biz = set(m.group(0) for m in re.finditer(r"(?i)(?<!\w)(biz|bizim|bizi|bize|bizce|bizde|bizden|bizler)(?!\w)|(?<!\w)\w+(ıyoruz|iyoruz|uyoruz|üyoruz|acağız|eceğiz|mıştık|miştik|muştuk|müştük)(?!\w)|(?<!\w)(bakalım|görelim|diyelim|hatırlayalım)(?!\w)", t))
if _biz: hata.append("BEN DİLİ (Enes 06.12): 'biz' dili yok -> " + ", ".join(sorted(_biz)) + " yerine 'ben' (görüyorum, bence, bakacağım)")
print("SES TEMIZ" if not hata else "SES HATA (kural 102) -> Enes sesiyle yeniden yaz:\n  - " + "\n  - ".join(hata))
sys.exit(1 if hata else 0)

