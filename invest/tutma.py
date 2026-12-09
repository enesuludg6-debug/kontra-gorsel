#!/usr/bin/env python3
"""TUTMA İHTİMALİ (Enes 09.12 14:04): günde 10-12 tweet atılırken yalnız tutma ihtimali en yüksek olanlar atılır.
  python3 invest/tutma.py tablo            -> tür bazında son 30 gün: n, medyan oran (görüntülenme / önceki 14 gün medyanı), beğeni oranı
  python3 invest/tutma.py <TUR> [--viral X] -> bu aday için puan + AT / ATLA önerisi
Puan = tür medyan oranı (veri ≥5 tweet, yoksa 1,0) x viral çarpanı (viral_bul oranı ≥5 ve bizde tutacak gibi -> x1,5)
  + son dakika / bilanço rakamı her zaman AT (zamana duyarlı). Puan < 0,90 ve özel sinyal yoksa ATLA (deney süresince).
Ölçü bizim kendi verimiz (alt_veri/tweet_ogren.jsonl + performans_veri.csv tür eşlemesi, ses_ornek.py ile aynı)."""
import sys, statistics as st, datetime as dt
from collections import defaultdict
import ses_ornek

HER_ZAMAN = ("SONDAKIKA", "BILANCO-RAKAM", "BILANCO-ANALIZ", "FED")


def tablo():
    T = ses_ornek.oku(); G = defaultdict(list)
    for t in T:
        if t["tur"]: G[t["tur"].upper().rstrip("*")].append(t)
    S = {k: (len(v), st.median(x["oran"] for x in v), st.median(x.get("begeni", 0) / x["gor"] * 100 for x in v)) for k, v in G.items()}
    return S


def puan(tur, viral=None):
    tur = tur.upper(); S = tablo()
    if any(tur.startswith(h) for h in HER_ZAMAN): return None, "AT (zamana duyarlı tür)"
    n, med, lr = S.get(tur, (0, 1.0, 0))
    p = med if n >= 5 else 1.0
    if viral and viral >= 5: p *= 1.5
    karar = "AT" if p >= 0.90 else "ATLA (deney: tutma ihtimali düşük; DONGU'ya 'ATLANDI (deney)')"
    return p, f"{karar} | tür {tur}: n={n} medyan x{med:.2f}{' (veri az, 1,0 sayıldı)' if n < 5 else ''}{f' | viral x{viral}' if viral else ''}"


if __name__ == "__main__":
    a = sys.argv[1:] or ["tablo"]
    if a[0] == "tablo":
        for k, (n, m, lr) in sorted(tablo().items(), key=lambda x: -x[1][1]):
            if n >= 3: print(f"{k:18s} n={n:3d} medyan x{m:.2f} beğeni %{lr:.2f}")
    else:
        v = float(a[a.index("--viral") + 1]) if "--viral" in a else None
        p, s = puan(a[0], v); print(f"  TUTMA: {'' if p is None else f'puan {p:.2f} | '}{s}")
