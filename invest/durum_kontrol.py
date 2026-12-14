#!/usr/bin/env python3
"""DURUM KONTROLÜ (kural 211, Enes 14.12 17:07: NVDA tweetinde '10-Q temiz gelirse' yazıldı, 10-Q 9.12'de çoktan
açıklanmıştı -> 'bidaha böyle hatalar istemiyorum').

Tweet bekleyen/gelecek bir olaya bağlı koşul ya da bekleme cümlesi kuruyorsa (10-Q/10-K/8-K, karar, onay, açıklama,
dava, anlaşma, ihale, satın alma, listeleme, rehber...), o olayın BUGÜNKÜ durumu kaynakla doğrulanmış olmalı:
alt_veri/arama_ozet.md'de bugünün tarihli satırı:
    DURUM-KONTROL $TICKER <olay>: BEKLİYOR|OLDU <tarih> <kaynak>
Olay zaten olduysa tweet onu 'gelirse/netleşmeden' diye yazamaz; olanı yaz (ne geldi, ne zaman).
Kullanım: python3 durum_kontrol.py < metin   (çıkış 1 = DUR)
"""
import re, sys, os, datetime as dt

D = os.path.dirname(os.path.abspath(__file__))
t = sys.stdin.read()

# Gelecek/bekleyen olay işaretleri: olay sözcüğü + koşul/bekleme eki aynı cümlede
OLAY = r"(10-?Q|10-?K|8-?K|S-1|dosyala|bildirim|karar|onay|açıkla|duyur|ihale|sözleşme|anlaşma|satın alma|birleşme|dava|soruşturma|listelen|halka arz|rehber|tahmin revizyon|faiz|tarife|yaptırım|ihracat kısıt|lisans|FDA|teslimat|lansman|sonuç)"
KOSUL = r"(gelirse|gelmezse|gelince|gelene kadar|gelmeden|açıklanırsa|açıklanmazsa|açıklanınca|açıklanana kadar|açıklanmadan|netleşirse|netleşmeden|netleşene kadar|onaylanırsa|onaylanmazsa|onaylanana kadar|çıkarsa|çıkmazsa|sonuçlanırsa|sonuçlanmadan|bekleniyor|beklemede|hâlâ gelmedi|hala gelmedi|henüz gelmedi|henüz açıklanmadı|geciken|gecikmiş|gecikmesi|ertelenen)"

cumleler = re.split(r"(?<=[.!?])\s+|\n+", t)
supheli = [c for c in cumleler if re.search(OLAY, c, re.I) and re.search(KOSUL, c, re.I)]
if not supheli:
    print("DURUM KONTROL: bekleyen olay koşulu yok, muaf"); sys.exit(0)

tk = sorted(set(re.findall(r"\$([A-Z]{1,6})", t)))
g = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).strftime("%d.%m")
try:
    oz = open(os.path.join(D, "alt_veri", "arama_ozet.md"), encoding="utf-8").read()
except FileNotFoundError:
    oz = ""
# bugünün bloklarındaki DURUM-KONTROL satırları
bugun = []
for blok in re.split(r"\n(?=## )", oz):
    if blok.startswith(f"## {g} "):
        bugun += [l for l in blok.splitlines() if "DURUM-KONTROL" in l]
eksik = [x for x in (tk or ["GENEL"]) if not any((f"${x}" in l) or x == "GENEL" for l in bugun)]
if bugun and not eksik:
    # OLDU yazılmışsa tweet hâlâ 'gelirse/netleşmeden' diyemez
    oldu = [l for l in bugun if re.search(r"\bOLDU\b", l)]
    if oldu:
        print("DURUM DUR (211): arama_ozet'te olay 'OLDU' kayıtlı ama tweet onu bekleniyormuş gibi yazıyor:")
        for c in supheli: print("   -", c.strip()[:160])
        for l in oldu: print("   kayıt:", l.strip()[:160])
        print("   Olanı yaz (ne geldi, ne zaman, içinde ne vardı); 'gelirse/netleşmeden' kullanma. Gerçekten ikinci bir olay bekleniyorsa satırı BEKLİYOR ile ayrı yaz.")
        sys.exit(1)
    print(f"DURUM KONTROL TAMAM ({', '.join(tk) or 'genel'})"); sys.exit(0)

print("DURUM DUR (211): tweet bekleyen/gelecek bir olaya bağlı koşul kuruyor:")
for c in supheli: print("   -", c.strip()[:160])
print(f"   Önce olayın BUGÜNKÜ durumunu kaynakla kontrol et (WebSearch, şirket bülteni, SEC EDGAR) ve arama_ozet.md'de bugünün bloğuna yaz:")
print(f"   DURUM-KONTROL ${(tk or ['TICKER'])[0]} <olay>: BEKLİYOR|OLDU <tarih> <kaynak>")
print("   Olay olduysa cümleyi olana göre yeniden yaz. (Enes 14.12: NVDA 10-Q 9.12'de açıklanmıştı, tweet 'gelirse' dedi.)")
sys.exit(1)
