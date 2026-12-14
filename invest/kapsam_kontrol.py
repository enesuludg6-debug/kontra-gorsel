#!/usr/bin/env python3
"""KAPSAM KONTROLÜ (kural 212, Enes 14.12 21:45).
Olay: 14.12 15:45 tweetinde 'NAND spot fiyatları 7 haftada %45,8 düştü' yazıldı. Rakam yalnız TrendForce'un
512Gb TLC wafer SPOT fiyatıydı (tek ürün). Prof. Özgür Demirtaş düzeltti; Enes: 'bu tarz yanlış analizler yapmayalım'.
Kök neden: kaynak notunda (arama_ozet) ürün adı 'NAND spot' diye kısaltılmıştı, tweet alt kalemi bütün gibi yazdı.

Kural: fiyat/ölçü cümlesindeki her yüzde rakamı, KAPSAMI ile birlikte yazılır:
  NE (ürün/segment/bölge), ÖLÇÜ TÜRÜ (spot/sözleşme/ortalama satış fiyatı/tahmin), DÖNEM.
Yazmadan önce alt_veri/arama_ozet.md'nin bugünkü (ya da dünkü) bir bloğuna her rakam için satır:
    KAPSAM <rakam>: <ne> | <ölçü türü> | <dönem> | <kaynak>
    örnek: KAPSAM 45,8: 512Gb TLC wafer | spot | 19.10-08.12 | TrendForce haftalık
Kapı şunları DURDURUR:
  1) fiyat cümlesindeki % rakamı için KAPSAM satırı yok,
  2) KAPSAM satırındaki NE'den hiçbir ayırt edici kelime tweetin o paragrafında yok (alt kalem bütün gibi yazılmış),
  3) ölçü türü spot/sözleşme/ortalama/tahmin ise o kelime paragrafta yok.
Kullanım: python3 kapsam_kontrol.py < metin   (çıkış 1 = DUR)
"""
import re, sys, os, datetime as dt

D = os.path.dirname(os.path.abspath(__file__))
t = sys.stdin.read()

FIYAT = r"(fiyat|spot|sözleşme|kontrat|ASP|ortalama satış|endeks|sepet)"
OLCU = {  # KAPSAM satırındaki ölçü türü -> tweette aranacak ifade
    "spot": r"spot",
    "sözleşme": r"(sözleşme|kontrat)", "kontrat": r"(sözleşme|kontrat)",
    "ortalama": r"(ortalama|ASP)", "asp": r"(ortalama|ASP)",
    "tahmin": r"(bekl|tahmin|öngör|hedef)",
}
DUZ = str.maketrans({".": ",", " ": ""})
YUZDE = r"%\s?(\d+(?:[.,]\d+)?(?:\s?[-–]\s?\d+(?:[.,]\d+)?)?)"
BOS = {"ve", "ile", "için", "the", "of", "toplam", "genel", "fiyat", "fiyatı", "fiyatları", "ürün", "ürünü"}

paragraflar = [p for p in re.split(r"\n\s*\n", t) if p.strip()]
isler = []  # (paragraf, cümle, rakam)
for p in paragraflar:
    for c in re.split(r"(?<=[.!?])\s+|\n+", p):
        if re.search(FIYAT, c, re.I):
            for r in re.findall(YUZDE, c):
                isler.append((p, c.strip(), r.translate(DUZ)))
if not isler:
    print("KAPSAM KONTROL: fiyat cümlesinde yüzde yok, muaf"); sys.exit(0)

simdi = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
gunler = {simdi.strftime("%d.%m"), (simdi - dt.timedelta(days=1)).strftime("%d.%m")}
try:
    oz = open(os.path.join(D, "alt_veri", "arama_ozet.md"), encoding="utf-8").read()
except FileNotFoundError:
    oz = ""
satirlar = []
for blok in re.split(r"\n(?=## )", oz):
    if blok[3:8] in gunler:
        satirlar += [l for l in blok.splitlines() if re.search(r"\bKAPSAM\b", l)]
kayit = {}
for l in satirlar:
    m = re.search(r"KAPSAM\s+%?\s?([\d.,]+(?:\s?[-–]\s?[\d.,]+)?)\s*:\s*(.+)", l)
    if m:
        alan = [a.strip() for a in m.group(2).split("|")]
        kayit[m.group(1).translate(DUZ)] = alan

hata = 0
for p, c, r in isler:
    if r not in kayit:
        print(f"  KAPSAM HATA (kural 212): '%{r}' için arama_ozet'te bugünün KAPSAM satırı yok -> "
              f"'KAPSAM {r}: <ne: ürün/segment> | <spot/sözleşme/ortalama/tahmin> | <dönem> | <kaynak>' yaz, sonra cümleyi ona göre kur.")
        print(f"    cümle: {c[:120]}"); hata = 1; continue
    alan = kayit[r]
    ne = alan[0] if alan else ""
    jeton = [j for j in re.findall(r"[\wçğıöşüÇĞİÖŞÜ$]+", ne) if j.lower() not in BOS and (len(j) >= 3 or re.search(r"\d", j))]
    if jeton and not any(re.search(re.escape(j), p, re.I) for j in jeton):
        print(f"  KAPSAM HATA (kural 212): '%{r}' kaynağa göre '{ne}' için; tweet bunu söylemiyor (alt kalem bütün gibi yazılmış). "
              f"Cümleye kapsamı yaz (ör. '{ne}').")
        print(f"    cümle: {c[:120]}"); hata = 1
    olcu = (alan[1].lower() if len(alan) > 1 else "")
    for k, rx in OLCU.items():
        if k in olcu and not re.search(rx, p, re.I):
            print(f"  KAPSAM HATA (kural 212): '%{r}' bir {k} rakamı; paragrafta '{k}' geçmiyor. Spot/sözleşme/tahmin ayrımını yaz.")
            print(f"    cümle: {c[:120]}"); hata = 1
            break
print("KAPSAM KONTROL TAMAM" if not hata else "KAPSAM KONTROL DUR"); sys.exit(hata)
