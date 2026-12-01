#!/usr/bin/env python3
"""Kural 148-1 TL BAZLI GETİRİ: python3 invest/tl.py <baslangic YYYY-MM-DD> <bitis YYYY-MM-DD> T1 T2 ...
Dolar getirisi + USD/TRY değişimi -> TL getirisi = (1+r$)(1+rkur)-1. Kaynak Yahoo (TRY=X); ikinci kaynak TCMB/haber kuru ile kur kontrol edilir."""
import sys, json, urllib.request, datetime as dt
def seri(t):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(t)}?range=1y&interval=1d"
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15))["chart"]["result"][0]
    return [(dt.datetime.fromtimestamp(a, dt.timezone.utc).date(), b) for a, b in zip(d["timestamp"], d["indicators"]["quote"][0]["close"]) if b]
def kapanis(s, g): return [b for a, b in s if a <= g][-1]
b, e = dt.date.fromisoformat(sys.argv[1]), dt.date.fromisoformat(sys.argv[2]); kur = seri("TRY=X")
k0, k1 = kapanis(kur, b), kapanis(kur, e); rk = k1 / k0 - 1
print(f"USD/TRY {k0:.2f} -> {k1:.2f} ({rk*100:+.1f}%)")
for t in sys.argv[3:]:
    s = seri(t); r = kapanis(s, e) / kapanis(s, b) - 1
    print(f"{t:6} $ {r*100:+6.1f}% | TL {((1+r)*(1+rk)-1)*100:+6.1f}%")
