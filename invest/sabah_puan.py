#!/usr/bin/env python3
"""Kural 141-C sabah analizi puan defteri.
  python3 invest/sabah_puan.py kaydet <T> <puan> <fiyat> "<tek satır gerekçe>"
  python3 invest/sabah_puan.py rapor          -> bugünün SIRALI listesi + önceki puana göre değişim (▲/▼)
  python3 invest/sabah_puan.py karne          -> geçmiş puanlar sonraki 5 seansta tuttu mu (puan>=7 hisse yükseldi mi); Yahoo fiyat.py ile
"""
import sys, json, os, datetime as dt, subprocess, re
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, "alt_veri", "sabah_puan.json")
v = json.load(open(P)) if os.path.exists(P) else []
bugun = dt.date.today().isoformat(); a = sys.argv[1:]
if a[0] == "kaydet":
    v = [x for x in v if not (x["t"] == a[1] and x["g"] == bugun)]
    v.append({"g": bugun, "t": a[1], "p": float(a[2]), "f": float(a[3]), "n": a[4] if len(a) > 4 else ""})
    json.dump(v, open(P, "w"), ensure_ascii=False, indent=1); print("kaydedildi", a[1])
elif a[0] == "rapor":
    b = sorted([x for x in v if x["g"] == bugun], key=lambda x: -x["p"])
    for i, x in enumerate(b, 1):
        once = [y for y in v if y["t"] == x["t"] and y["g"] < bugun]
        d = f" ({'▲' if x['p'] > once[-1]['p'] else '▼' if x['p'] < once[-1]['p'] else '='}{once[-1]['p']:g})" if once else " (yeni)"
        print(f"{i}. {x['t']} {x['p']:g}/10{d} — {x['n']}")
elif a[0] == "karne":
    for x in v:
        g = dt.date.fromisoformat(x["g"])
        if (dt.date.today() - g).days < 7 or "son" in x: continue
        o = subprocess.run(["python3", os.path.join(D, "fiyat.py"), x["t"]], capture_output=True, text=True).stdout
        m = re.search(r": ([\d.]+)", o)
        if m: x["son"] = float(m.group(1)); x["getiri"] = round((x["son"] / x["f"] - 1) * 100, 1)
    json.dump(v, open(P, "w"), ensure_ascii=False, indent=1)
    s = [x for x in v if "getiri" in x]
    for esik in (7, 5):
        u = [x["getiri"] for x in s if (x["p"] >= 7) == (esik == 7)]
        if u: print(f"puan {'>=7' if esik == 7 else '<7'}: {len(u)} kayıt, ort {sum(u)/len(u):+.1f}%, yükselen {sum(1 for z in u if z > 0)}/{len(u)}")
