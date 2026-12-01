#!/usr/bin/env python3
"""Kural 145-1 AKIŞ KARNESİ (Enes 01.12 onayı). Her AKIS/UW akış tweeti atılınca:
  python3 invest/akis_karne.py ekle <TICKER> <yon:yukari|asagi> <giris_fiyati> <buffer_id> "<kontrat/özet>"
  python3 invest/akis_karne.py guncelle   -> 5 ve 20 işlem günü dolanların sonucunu Yahoo (fiyat.py önbelleği) ile yazar
  python3 invest/akis_karne.py rapor      -> isabet oranı, ortalama hareket; Cumartesi tweeti ve panel için alt_veri/panel/akis_karne.json
Tutma ölçütü: yön yukarı ise 5/20 günde hisse getirisi > 0 (asagi ise < 0). Tutmayanlar da karnede (şeffaflık); tek tek tutmayan tahmin tweetlenmez, toplam isabet yazılır."""
import sys, os, json, datetime as dt, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, "alt_veri", "akis_karne.json"); P = os.path.join(D, "alt_veri", "panel", "akis_karne.json")
L = json.load(open(F)) if os.path.exists(F) else []
def kapanislar(t, bas):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=3mo&interval=1d"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15))["chart"]["result"][0]
    return [(dt.date.fromtimestamp(ts), c) for ts, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c and dt.date.fromtimestamp(ts) > bas]
a = sys.argv[1:]
if a[:1] == ["ekle"]:
    L.append({"t": a[1].upper(), "yon": a[2], "giris": float(a[3]), "id": a[4], "ozet": a[5] if len(a) > 5 else "", "tarih": str(dt.date.today()), "g5": None, "g20": None})
    json.dump(L, open(F, "w"), ensure_ascii=False, indent=1); print("eklendi", a[1]); sys.exit()
if a[:1] == ["guncelle"]:
    for x in L:
        if x["g20"] is not None: continue
        try: K = kapanislar(x["t"], dt.date.fromisoformat(x["tarih"]))
        except Exception as e: print(x["t"], "veri yok", e); continue
        for n, k in ((5, "g5"), (20, "g20")):
            if x[k] is None and len(K) >= n: x[k] = round((K[n - 1][1] / x["giris"] - 1) * 100, 2)
    json.dump(L, open(F, "w"), ensure_ascii=False, indent=1)
def isabet(k):
    v = [x for x in L if x[k] is not None]; t = [x for x in v if (x[k] > 0) == (x["yon"] == "yukari")]
    return len(v), len(t), (round(sum(abs(x[k]) * (1 if (x[k] > 0) == (x["yon"] == "yukari") else -1) for x in v) / len(v), 2) if v else 0)
n5, t5, o5 = isabet("g5"); n20, t20, o20 = isabet("g20")
R = {"toplam": len(L), "g5": {"n": n5, "tutan": t5, "ort_yonlu_getiri": o5}, "g20": {"n": n20, "tutan": t20, "ort_yonlu_getiri": o20}, "son": L[-10:]}
os.makedirs(os.path.dirname(P), exist_ok=True); json.dump(R, open(P, "w"), ensure_ascii=False)
print(f"AKIŞ KARNESİ: {len(L)} kayıt | 5 gün {t5}/{n5} ({(t5/n5*100 if n5 else 0):.0f}%) ort {o5}% | 20 gün {t20}/{n20} ({(t20/n20*100 if n20 else 0):.0f}%) ort {o20}%")
