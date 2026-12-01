#!/usr/bin/env python3
"""Kural 148-5 TÜR KOTASI: son 14 günün tür başına medyan görüntülenmesine göre haftalık günlük kota.
python3 invest/tur_kota.py  -> alt_veri/tur_kota.json + tablo. Kural: medyan ≥ genel medyanın 1,5 katı -> günde +1 (en çok 3); ≤ 0,7 katı -> günde -1 (en az 0, zorunlu veri zincirleri hariç). En az 3 ölçümü olan türler."""
import csv, json, os, statistics as st, datetime as dt, collections
D = os.path.dirname(os.path.abspath(__file__)); son = dt.date.today() - dt.timedelta(days=14)
R = [r for r in csv.DictReader(open(os.path.join(D, "performans_veri.csv"))) if r.get("tarih", "") >= son.isoformat()]
g = collections.defaultdict(list)
for r in R:
    try: v = float(r["gorunt"] or 0)
    except ValueError: v = 0
    if v > 0: g[r["tur"].upper().rstrip("*")].append(v)
tum = [v for l in g.values() for v in l]; m = st.median(tum) if tum else 1
K = {}
for t, l in g.items():
    if len(l) < 3: continue
    o = st.median(l) / m; K[t] = {"medyan": int(st.median(l)), "oran": round(o, 2), "kota": "+1" if o >= 1.5 else "-1" if o <= 0.7 else "0"}
json.dump({"tarih": dt.date.today().isoformat(), "genel_medyan": int(m), "turler": K}, open(os.path.join(D, "alt_veri", "tur_kota.json"), "w"), ensure_ascii=False, indent=1)
for t, k in sorted(K.items(), key=lambda x: -x[1]["oran"]): print(f"{t:16} medyan {k['medyan']:5} x{k['oran']:<5} kota {k['kota']}")
