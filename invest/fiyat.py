#!/usr/bin/env python3
"""KURAL 136-G ortak fiyat önbelleği (Enes 30.11 onayı): python3 invest/fiyat.py NVDA [TSLA ...]
Yahoo v8, 20 dk önbellek alt_veri/fiyat_onbellek/<T>.json. Son, günlük %, 50/200 gün ort., 52h yüksek/düşük. Bütün turlar buradan okur."""
import sys, os, json, time, urllib.request
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt_veri", "fiyat_onbellek"); os.makedirs(D, exist_ok=True)
def al(t):
    f = os.path.join(D, t.replace("^", "_") + ".json")
    if os.path.exists(f) and time.time() - os.path.getmtime(f) < 1200: return json.load(open(f)), "önbellek"
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1y&interval=1d"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=12))["chart"]["result"][0]
    c = [x for x in r["indicators"]["quote"][0]["close"] if x]; mt = r["meta"]; son = mt.get("regularMarketPrice", c[-1])
    o = {"t": t, "son": round(son, 2), "onceki": round(c[-2], 2), "gun_yuzde": round((son / c[-2] - 1) * 100, 2),
         "ort50": round(sum(c[-50:]) / 50, 2), "ort200": round(sum(c[-200:]) / min(200, len(c)), 2),
         "yuksek52": round(max(c), 2), "dusuk52": round(min(c), 2), "zaman": time.strftime("%d.%m %H:%M")}
    json.dump(o, open(f, "w")); return o, "yeni"
for t in sys.argv[1:]:
    try: o, k = al(t.upper()); print(f"{o['t']}: {o['son']} ({o['gun_yuzde']:+}%) | 50g {o['ort50']} 200g {o['ort200']} | 52h {o['dusuk52']}-{o['yuksek52']} [{k} {o['zaman']}]")
    except Exception as e: print(t, "HATA", e)
