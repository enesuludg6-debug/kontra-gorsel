#!/usr/bin/env python3
"""HAREKET RADARI (Enes 30.11 20:56 onay): yapay zeka sepetinde gün içi >=%5 hareket eden hisseler -> konu adayı.
Kullanım: python3 invest/hareket_radari.py [esik=5]   (Yahoo v8, arama kredisi yok; sonuç alt_veri/hareket.json, 20 dk önbellek)"""
import urllib.request, json, sys, os, time, concurrent.futures as cf
D = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(D, "alt_veri", "hareket.json")
T = "NVDA AMD AVGO MU TSM ASML MRVL ARM SMCI ORCL MSFT GOOGL META AMZN TSLA PLTR CRWV NBIS VRT ANET SNOW SNDK INTC QCOM LRCX AMAT ALAB COHR LITE APP CRDO IREN CIFR RKLB LUNR ASTS OKLO SMR HOOD COIN".split()
esik = float(sys.argv[1]) if len(sys.argv) > 1 else 5
if os.path.exists(C) and time.time() - os.path.getmtime(C) < 1200:
    R = json.load(open(C))
else:
    def g(t):
        try:
            u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=5d&interval=1d"
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=12))["chart"]["result"][0]
            c = [x for x in d["indicators"]["quote"][0]["close"] if x]; p = d["meta"]["regularMarketPrice"]
            return [t, round(p, 2), round((p / c[-2] - 1) * 100, 2)]
        except Exception: return None
    with cf.ThreadPoolExecutor(10) as ex: R = [r for r in ex.map(g, T) if r]
    os.makedirs(os.path.dirname(C), exist_ok=True); json.dump(R, open(C, "w"))
H = sorted([r for r in R if abs(r[2]) >= esik], key=lambda r: -abs(r[2]))
print(f"HAREKET RADARI (>=%{esik:g}): {len(H)} hisse" + ("" if H else " -> aday yok"))
for t, p, ch in H: print(f"  ${t:5} {p:9.2f}  {ch:+.1f}%")
