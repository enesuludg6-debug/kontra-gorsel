#!/usr/bin/env python3
"""KURAL 136-F (Enes 30.11 onayı): zayıf sabit zinciri seyreltme.
  isaretle <zincir_anahtari> <buffer_id>  -> sabit görev tweet atınca (_ORTAK.md)
  rapor                                   -> Pazar karnesi: son 21 gün, zincir ort. görüntülenme / genel ort.; <0,7 ve >=3 tweet -> SEYREK önerisi
  uygula                                  -> rapordaki SEYREK'leri alt_veri/zincir_mod.json'a yazar (sonraki.py iki dönemde bire düşürür); >=1,0 olanı geri açar"""
import sys, os, csv, json, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, "alt_veri"); Z = os.path.join(A, "zincir_tweet.csv"); M = os.path.join(A, "zincir_mod.json")
a = sys.argv[1:]
if a[:1] == ["isaretle"]:
    open(Z, "a").write(f"{dt.date.today()},{a[1]},{a[2]}\n"); print("işaretlendi"); sys.exit()
P = {r["buffer_id"]: r for r in csv.DictReader(open(os.path.join(D, "performans_veri.csv"), encoding="utf-8"))}
def g(r):
    try: return float(r.get("gorunt") or 0)
    except: return 0
son = str(dt.date.today() - dt.timedelta(days=21)); T = [g(r) for r in P.values() if r["tarih"] >= son and r.get("kaynak") != "enes" and g(r) > 0]
ort = sum(T) / len(T) if T else 0; Zr = {}
if os.path.exists(Z):
    for t, k, b in csv.reader(open(Z)):
        if t >= son and b in P and g(P[b]) > 0: Zr.setdefault(k, []).append(g(P[b]))
mod = json.load(open(M)) if os.path.exists(M) else {}; karar = {}
print(f"genel ort {ort:.0f} (21 gün, {len(T)} tweet)")
for k, v in sorted(Zr.items()):
    o = sum(v) / len(v) / ort if ort else 0; d = "SEYREK" if o < 0.7 and len(v) >= 3 else ("AÇ" if o >= 1.0 else "-")
    karar[k] = d; print(f"  {k:14} {len(v)} tweet  {o:.2f}x  {d}  (şu an {mod.get(k, 'normal')})")
if a[:1] == ["uygula"]:
    for k, d in karar.items():
        if d == "SEYREK": mod[k] = "seyrek"
        elif d == "AÇ": mod.pop(k, None)
    json.dump(mod, open(M, "w"), indent=1); print("zincir_mod.json:", mod)
