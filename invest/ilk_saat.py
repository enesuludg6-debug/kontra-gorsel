#!/usr/bin/env python3
"""İLK SAAT ÖLÇÜMÜ (Enes 30.11 20:31 onayı). Tur başında 50-90 dk önce atılmış sistem tweetleri için Buffer get_post (metrikler) ->
  python3 invest/ilk_saat.py kaydet <buffer_id> <gorunt> <dakika>
  python3 invest/ilk_saat.py rapor   -> tür/düzen başına ilk saat ortancası; ortancanın 0,5x altındaki tweet ZAYIF (o konuya gün içinde dönme, düzeni değiştir), 2x üstü GÜÇLÜ (aynı konuda devam/alıntı adayı)"""
import sys, os, csv, statistics as st, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, "alt_veri", "ilk_saat.csv")
a = sys.argv[1:]
if a[:1] == ["kaydet"]:
    yeni = not os.path.exists(F)
    with open(F, "a", newline="") as f:
        w = csv.writer(f); yeni and w.writerow(["zaman", "buffer_id", "gorunt", "dk"]); w.writerow([dt.datetime.now().strftime("%Y-%m-%d %H:%M"), a[1], a[2], a[3]])
    print("kaydedildi"); sys.exit()
P = {r["buffer_id"]: r for r in csv.DictReader(open(os.path.join(D, "performans_veri.csv"), encoding="utf-8"))}
R = list(csv.DictReader(open(F))) if os.path.exists(F) else []
if not R: print("ilk saat verisi yok"); sys.exit()
v = [float(r["gorunt"]) for r in R]; o = st.median(v); print(f"ilk saat ortanca {o:.0f} ({len(R)} tweet)")
T = {}
for r in R:
    p = P.get(r["buffer_id"], {}); T.setdefault(p.get("tur", "?"), []).append(float(r["gorunt"]))
for k, x in sorted(T.items(), key=lambda z: -st.median(z[1])): print(f"  {k:12} {len(x)} tweet ortanca {st.median(x):.0f} ({st.median(x)/o:.2f}x)")
for r in R[-5:]:
    g = float(r["gorunt"]); d = "GÜÇLÜ" if g >= 2 * o else ("ZAYIF" if g <= 0.5 * o else "-")
    print(f"  son: {r['buffer_id'][:8]} {g:.0f} {d} | {P.get(r['buffer_id'], {}).get('konu', '')[:60]}")
