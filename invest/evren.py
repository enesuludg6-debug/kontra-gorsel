#!/usr/bin/env python3
"""KURAL 141-D EVREN (Enes 01.12 10:30): sabah analizi yalnız portföy değil, YZ + YZ'yi ilgilendiren + siber güvenlik + uzay hisselerinin HEPSİNİ tarar.
  python3 invest/evren.py tara [uw.json]   -> Yahoo ile tüm evren: fiyat, 1g/5g %, 50g/200g ortalamaya göre konum, 52h tepeden uzaklık -> teknik ön puan 0-3
                                           uw.json (isteğe bağlı): {"T": {"akis": prim$, "havuz": prim$, "yon": "call|put|karisik"}} -> UW ön puan 0-4
                                           çıktı: alt_veri/evren_tarama.json + sıralı tablo; İLK 10 + portföy derin analize (141-B üç ayak) gider
  python3 invest/evren.py liste            -> kategoriler ve hisseler
Yeni hisse eklemek: aşağıdaki E sözlüğüne ekle (Enes'in 'ilgilendiren' dediği her yeni isim)."""
import urllib.request, json, sys, os, time, concurrent.futures as cf
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "alt_veri", "evren_tarama.json")
E = {
 "YZ çip": "NVDA AMD AVGO MU TSM ASML MRVL ARM QCOM INTC ALAB CRDO SITM LSCC AMBA SNDK WDC STX",
 "YZ ekipman": "AMAT LRCX KLAC TER ONTO",
 "YZ ağ/optik": "ANET COHR LITE CIEN AAOI FN CLS",
 "YZ altyapı/bulut": "CRWV NBIS ORCL MSFT GOOGL AMZN META DOCN IREN CIFR WULF APLD SMCI DELL",
 "YZ enerji/güç": "VRT BE OKLO SMR CEG VST GEV ETN CCJ",
 "YZ yazılım": "PLTR SNOW APP NOW CRM DDOG MDB AI PATH SOUN TEM ANT",
 "YZ uygulama/donanım": "TSLA AAPL CBRS",
 "Siber güvenlik": "CRWD PANW ZS FTNT NET S OKTA CYBR TENB QLYS RPD VRNS SAIL RBRK CHKP",
 "Uzay": "RKLB LUNR ASTS PL RDW SPCE IRDM BKSY SATS KRMN FLY",
}
def tum():
    s = []
    for v in E.values():
        for t in v.split():
            if t not in s: s.append(t)
    return s
def kat(t): return next(k for k, v in E.items() if t in v.split())
def g(t):
    try:
        u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1y&interval=1d"
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15))["chart"]["result"][0]
        c = [x for x in d["indicators"]["quote"][0]["close"] if x]
        if len(c) < 60: return None
        p = c[-1]; m50 = sum(c[-50:]) / 50; m200 = sum(c[-200:]) / min(200, len(c)); hi = max(c)
        r = {"t": t, "k": kat(t), "f": round(p, 2), "g1": round((p / c[-2] - 1) * 100, 1), "g5": round((p / c[-6] - 1) * 100, 1),
             "m50": round(m50, 2), "m200": round(m200, 2), "tepe": round((p / hi - 1) * 100, 1)}
        tp = (1 if p > m50 else 0) + (1 if p > m200 else 0) + (1 if r["g5"] > 3 else 0)
        r["tek"] = tp; return r
    except Exception: return None
a = sys.argv[1:] or ["tara"]
if a[0] == "liste":
    for k, v in E.items(): print(f"{k}: {v}")
    print("toplam", len(tum()))
elif a[0] == "tara":
    uw = json.load(open(a[1])) if len(a) > 1 and os.path.exists(a[1]) else {}
    with cf.ThreadPoolExecutor(12) as ex: R = [x for x in ex.map(g, tum()) if x]
    for r in R:
        u = uw.get(r["t"], {}); top = u.get("akis", 0) + u.get("havuz", 0)
        up = (2 if top >= 10e6 else 1 if top >= 2e6 else 0) + (1 if u.get("yon") == "call" else 0) + (1 if u.get("havuz", 0) >= 5e6 else 0)
        r["uw"] = min(up, 4); r["on"] = r["tek"] + r["uw"] + (1 if abs(r["g1"]) >= 5 else 0)
    R.sort(key=lambda r: (-r["on"], -abs(r["g1"])))
    json.dump({"zaman": time.strftime("%Y-%m-%d %H:%M"), "liste": R}, open(OUT, "w"), ensure_ascii=False, indent=1)
    print(f"EVREN {len(R)}/{len(tum())} hisse | sıra: ön puan (teknik 0-3 + UW 0-4 + büyük hareket 1)")
    for i, r in enumerate(R[:25], 1):
        print(f"{i:2}. {r['t']:5} {r['k'][:14]:14} {r['f']:>9} 1g {r['g1']:+5.1f}% 5g {r['g5']:+5.1f}% | 50g {'üst' if r['f']>r['m50'] else 'alt'} 200g {'üst' if r['f']>r['m200'] else 'alt'} | tepeden {r['tepe']:+.0f}% | ön {r['on']}")
