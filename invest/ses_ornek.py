#!/usr/bin/env python3
"""SES ÖRNEK BANKASI (Enes 09.12 13:43 '1-2 yap', fikir 2).
Kendi en çok tutan tweetlerimiz = yazarken bakılacak ses örneği. Kural yasakla değil iyi örnekle beslenir.

  python3 invest/ses_ornek.py kur [n=30]        -> alt_veri/ses_ornekleri.md (son 90 gün, oran = görüntülenme / önceki 14 gün medyanı)
  python3 invest/ses_ornek.py getir <TUR> [n=3] -> yazmadan ÖNCE aynı gruptan en iyi n örnek (grup boşsa genel en iyiler)

Gruplar: BILANCO, HABER, MAKRO, EGITICI, VERI, PORTFOY, DIGER. Alıntı tweetler ve şablon tweetler
(BILANCO-RAKAM, GUNUN-OLAYLARI) dışarıda: şablonun sesi olmaz. Ek API çağrısı yok; veri ogren.py topla ile tazelenir.
Haftalık yenilenir (takvim ses_olcum işinde)."""
import csv, json, os, re, sys, statistics as st, datetime as dt

D = os.path.dirname(os.path.abspath(__file__))
TSI = dt.timezone(dt.timedelta(hours=3))
CIKTI = os.path.join(D, "alt_veri", "ses_ornekleri.md")


def grup(tur, metin=""):
    t = (tur or "").upper()
    if any(k in t for k in ("BILANCO", "BEKLENTI", "CAGRI", "DETAY", "13F")): return "BILANCO"
    if any(k in t for k in ("HABER", "SONDAKIKA", "SON-DAKIKA", "VIRAL")): return "HABER"
    if any(k in t for k in ("MAKRO", "FED", "TUFE", "BAGLAM")): return "MAKRO"
    if "EGITICI" in t: return "EGITICI"
    if any(k in t for k in ("TEKNIK", "AKIS", "UW", "VERI", "GEX", "ANALIST", "SEKTOR")): return "VERI"
    if "PORTFOY" in t: return "PORTFOY"
    m = metin.lower()
    if re.search(r"çeyrek|bilanço|rehber", m): return "BILANCO"
    if re.search(r"\bfed\b|faiz|enflasyon|tüfe|tahvil", m): return "MAKRO"
    if re.search(r" nedir|ne demek\?", m): return "EGITICI"
    return "DIGER"


def norm(s): return re.sub(r"[^\w]", "", (s or "").lower())[:25]


def turler():
    """performans_veri.csv -> [(zaman, tur, konu)] ; tweet ile ±4 dk zaman eşleşmesi (konu metnin başı değil, özet olabiliyor)."""
    E = []
    for r in csv.DictReader(open(os.path.join(D, "performans_veri.csv"))):
        try: z = dt.datetime.fromisoformat(f"{r['tarih']}T{r['saat']}").replace(tzinfo=TSI)
        except Exception: continue
        E.append((z, r.get("tur", ""), norm(r.get("konu"))))
    return E


def tur_bul(E, t):
    best = None
    for z, tur, k in E:
        f = abs((t["d"] - z).total_seconds())
        if f <= 240 and (best is None or f < best[0]): best = (f, tur)
    if best: return best[1]
    k = norm(t["metin"])
    for z, tur, kk in E:
        if len(kk) >= 12 and kk == k: return tur
    return ""


def oku():
    T = []
    for l in open(os.path.join(D, "alt_veri", "tweet_ogren.jsonl")):
        t = json.loads(l)
        if not t.get("gor") or t.get("alintili"): continue
        t["d"] = dt.datetime.strptime(t["tarih"], "%a %b %d %H:%M:%S %z %Y").astimezone(TSI)
        T.append(t)
    E = turler()
    simdi = dt.datetime.now(TSI)
    for t in T:
        tur = tur_bul(E, t)
        t["tur"] = tur
        t["grup"] = grup(tur, t["metin"])
        onc = [u["gor"] for u in T if t["d"] - dt.timedelta(days=14) <= u["d"] < t["d"] - dt.timedelta(hours=1)]
        t["oran"] = t["gor"] / st.median(onc) if len(onc) >= 5 else None
        # 24 saatten genç tweetin görüntülenmesi henüz olgun değil
        t["olgun"] = (simdi - t["d"]) > dt.timedelta(hours=24)
    sablon = re.compile(r"ÇEYREK BİLANÇOSU|Bugünün önemli olayları", re.I)
    return [t for t in T if t["oran"] and t["olgun"] and not sablon.search(t["metin"])
            and t["d"] > simdi - dt.timedelta(days=90)]


def kur(n=30):
    T = sorted(oku(), key=lambda t: -t["oran"])[:n]
    with open(CIKTI, "w") as f:
        f.write(f"# SES ÖRNEKLERİ ({dt.datetime.now(TSI):%d.%m.%Y %H:%M}, ses_ornek.py kur)\n"
                "Kendi en çok tutan tweetlerimiz. Yazmadan önce `ses_ornek.py getir <TUR>` ile aynı gruptan 2-3 örneğe bakılır: "
                "uzunluk, ilk satır, rakam yoğunluğu ve kapanış bu tonda. KOPYA YOK; cümle değil ses alınır.\n\n")
        for t in T:
            f.write(f"## x{t['oran']:.2f} | {t['grup']} | {t['d']:%d.%m %H:%M} | {t['gor']} gör\n{t['metin'].strip()}\n\n")
    from collections import Counter
    print(f"{len(T)} örnek -> {CIKTI}")
    print("gruplar:", dict(Counter(t["grup"] for t in T)))


def getir(tur, n=3):
    g = grup(tur)
    T = sorted(oku(), key=lambda t: -t["oran"])
    S = [t for t in T if t["grup"] == g][:n]
    if len(S) < n: S += [t for t in T if t not in S][: n - len(S)]
    print(f"SES ÖRNEĞİ ({g}): yazmadan önce oku; ilk satır, uzunluk, kapanış bu tonda. Cümle kopyalanmaz.\n")
    for t in S:
        print(f"--- x{t['oran']:.2f} {t['grup']} {t['d']:%d.%m %H:%M} ({len(t['metin'])} kr)\n{t['metin'].strip()}\n")


if __name__ == "__main__":
    a = sys.argv[1:] or ["kur"]
    if a[0] == "kur": kur(int(a[1]) if len(a) > 1 else 30)
    elif a[0] == "getir": getir(a[1] if len(a) > 1 else "", int(a[2]) if len(a) > 2 else 3)
    else: print(__doc__)
