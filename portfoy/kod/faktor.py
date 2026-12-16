"""Makro uyum (30 §6; Enes 16.12: "hangi hisse/sektör makro görüşümüze ne kadar uyuyor").
Kullanım: python3 kod/faktor.py [--yaz]
1) Ölçülmüş duyarlılık: havuz hisseleri ve sektör sepetlerinin (eşit ağırlık, veri/sectors.json) haftalık getirisi,
   2 yıllık haftalık veride makro değişkenlere regresyon: SPY getirisi, yarı iletken fazlası (SMH − SPY), 10y faiz değişimi (bp),
   HY primi değişimi (bp, FRED BAMLH0A0HYM2), dolar (UUP), petrol (USO).
2) Senaryo matrisi (veri/senaryo_matrisi.csv; 12 ay, makro modül günceller): her senaryoda beklenen getiri = Σ duyarlılık × değişken farkı.
3) Uyum puanı (0-10): olasılık ağırlıklı beklenen getiri − 0,5 × (ayı+kuyruk ağırlıklı kayıp), havuz içinde doğrusal ölçek (en iyi 10, en kötü 0).
4) Mekanizma kontrolü: stageA_scores.csv'deki sektör senaryo puanları (baz/ayı/boğa, muhakeme) olasılıkla ağırlıklanır; ölçülmüşle fark >3 ise 'KART' işareti.
Çıktı: veri/makro_uyum_hisse.csv, veri/makro_uyum_sektor.csv, veri/sektor_duyarlilik.csv (--yaz). Fiyat: Yahoo (90 §3-b)."""
import csv, io, json, os, sys, urllib.request
from datetime import datetime, timezone
import numpy as np

K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
V = lambda f: os.path.join(K, "veri", f)
def yahoo(sym):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=2y&interval=1wk"
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=25) as r: res = json.load(r)["chart"]["result"][0]
    except Exception: return {}
    return {datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d"): c for t, c in zip(res.get("timestamp", []), res["indicators"]["quote"][0]["close"]) if c}
def fred(sid):
    try:
        with urllib.request.urlopen(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}", timeout=60) as r: t = r.read().decode()
    except Exception: return {}
    return {x["observation_date"]: float(x[sid]) for x in csv.DictReader(io.StringIO(t)) if x[sid] not in ("", ".")}

SEC = json.load(open(V("sectors.json"))); HAV = [h for h in json.load(open(V("izinli_hisseler.json")))["hisseler"] if isinstance(h, str)]
# Havuz dışı ama Enes'in gönderdiği portföylerde olanlar (kıyas/sektör sinyali; 75 §2, komut §6). Etiket: ek_rakip_abd / ek_abd_disi
EK = {"ANT": "ANT", "GOOGL": "GOOGL", "AMD": "AMD", "INTC": "INTC", "SKHYNIX": "000660.KS", "MURATA": "6981.T", "TECHNOPROBE": "TPRO.MI", "KAORI": "8996.TW", "LUXNET": "4979.TWO"}
YS = {"HPSA": "HPS-A.TO"}; ETK = {h: "havuz" for h in HAV}
for h in ("ANT", "GOOGL", "AMD", "INTC"): ETK[h] = "rakip portföy (C), havuz dışı"
for h in ("SKHYNIX", "MURATA", "TECHNOPROBE", "KAORI", "LUXNET"): ETK[h] = "ABD dışı, yalnız sektör sinyali (komut §6)"
ETK["HPSA"] = "havuz, Kanada (komut §6: ABD'de likit karşılık yok)"; ETK["DATA"] = "havuz, halka açık değil (Databricks 04.12.2026 itibarıyla özel)"
YS.update(EK); HAV = HAV + [h for h in EK if h not in HAV]
F = {"SPY": yahoo("SPY"), "SMH": yahoo("SMH"), "TNX": yahoo("^TNX"), "UUP": yahoo("UUP"), "USO": yahoo("USO")}
hy = fred("BAMLH0A0HYM2")
haf = sorted(F["SPY"])
def deger(seri, d):  # haftanın tarihine en yakın önceki değer
    k = [x for x in seri if x <= d]; return seri[max(k)] if k else None
X, tar = [], []
for a, b in zip(haf[:-1], haf[1:]):
    try:
        spy = F["SPY"][b] / F["SPY"][a] - 1; smh = F["SMH"][b] / F["SMH"][a] - 1
        row = [spy, smh - spy, (F["TNX"][b] - F["TNX"][a]) * 100, (deger(hy, b) - deger(hy, a)) * 100, F["UUP"][b] / F["UUP"][a] - 1, F["USO"][b] / F["USO"][a] - 1]
    except (KeyError, TypeError): continue
    X.append(row); tar.append((a, b))
X = np.array(X); ADI = ["spy", "yariiletken_fazla", "faiz10y_bp", "hy_bp", "dolar", "petrol"]
P = {h: yahoo(YS.get(h, h)) for h in HAV}
def reg(get):
    y, xs = [], []
    for (a, b), x in zip(tar, X):
        r = get(a, b)
        if r is not None: y.append(r); xs.append(x)
    if len(y) < 20: return None, len(y)
    A = np.column_stack([np.ones(len(y)), np.array(xs)]); co, *_ = np.linalg.lstsq(A, np.array(y), rcond=None)
    res = np.array(y) - A @ co; r2 = 1 - res.var() / np.var(y); return (co[1:], r2), len(y)
def yakin(seri, d):  # d'den önceki en yakın kapanış (≤7 gün; ABD dışı borsaların hafta damgası farklı)
    k = [x for x in seri if x <= d]
    if not k: return None
    m = max(k); return seri[m] if (datetime.fromisoformat(d) - datetime.fromisoformat(m)).days <= 7 else None
def hg(h):
    def f(a, b):
        x, y = yakin(P[h], a), yakin(P[h], b); return (y / x - 1) if (x and y) else None
    return f
SM = list(csv.DictReader(open(V("senaryo_matrisi.csv"))))
def senaryo(co):
    o = {}
    for s in SM:
        d = np.array([float(s["spy_pct"]) / 100, float(s["yariiletken_fazla_pct"]) / 100, float(s["faiz10y_bp"]), float(s["hy_bp"]), float(s["dolar_pct"]) / 100, float(s["petrol_pct"]) / 100])
        o[s["senaryo"]] = max(float(co @ d), -0.95)  # doğrusal model uçta −%100'ü aşmasın
    return o
pr = {s["senaryo"]: float(s["olasilik"]) / 100 for s in SM}
def ozet(sen):
    e = sum(pr[s] * sen[s] for s in sen); asagi = sum(pr[s] * min(sen[s], 0) for s in ("ayi", "kuyruk")) / max(pr["ayi"] + pr["kuyruk"], 1e-9)
    return e, e + 0.5 * (pr["ayi"] + pr["kuyruk"]) * asagi
SAT = []
for h in HAV:
    if not P[h]: continue
    rr, n = reg(hg(h))
    if not rr: SAT.append((h, None, n)); continue
    co, r2 = rr; sen = senaryo(co); e, sk = ozet(sen); SAT.append((h, (co, r2, sen, e, sk), n))
SS = []
for s, hs in SEC.items():
    hs = [h for h in hs if P.get(h)]
    def g(a, b, hs=hs):
        v = [P[h][b] / P[h][a] - 1 for h in hs if a in P[h] and b in P[h]]; return float(np.mean(v)) if v else None
    rr, n = reg(g)
    if rr: co, r2 = rr; sen = senaryo(co); e, sk = ozet(sen); SS.append((s, co, r2, sen, e, sk, n))
def olcek(v, lo, hi): return 10 * (v - lo) / (hi - lo) if hi > lo else 5
ok = [x for x in SAT if x[1] and ETK.get(x[0]) == "havuz"]; lo, hi = min(x[1][4] for x in ok), max(x[1][4] for x in ok)
slo, shi = min(x[5] for x in SS), max(x[5] for x in SS)
mek = {}
for r in csv.DictReader(open(V("stageA_scores.csv"))):
    mek[r["sec"]] = (pr["baz"] * float(r["baz"]) + pr["boga"] * float(r["boga"]) + (pr["ayi"] + pr["kuyruk"]) * float(r["ayi"])) / 1.0
sec_of = {h: s for s, hs in SEC.items() for h in hs}
print("SEKTÖR makro uyumu (0-10; ölçülmüş = senaryo matrisi × 2 yıllık duyarlılık · mekanizma = sektör senaryo muhakemesi)")
for s, co, r2, sen, e, sk, n in sorted(SS, key=lambda z: -z[5]):
    m = mek.get(s); o = olcek(sk, slo, shi); bay = " KART" if m is not None and abs(o - m) > 3 else ""
    print(f"  {s:38s} ölçülmüş {o:4.1f} · mekanizma {m if m is None else round(m, 1)} · beklenen 12 ay {e*100:+5.1f}% (baz {sen['baz']*100:+.0f} boğa {sen['boga']*100:+.0f} ayı {sen['ayi']*100:+.0f} kuyruk {sen['kuyruk']*100:+.0f}) · R² {r2:.2f}{bay}")
print("\nHİSSE makro uyumu (0-10, havuz içinde göreli; beklenen 12 ay yalnız makro bileşen, şirkete özgü alfa yok)")
for h, x, n in sorted(SAT, key=lambda z: -(z[1][4] if z[1] else -9)):
    if not x: print(f"  {h:11s} [{ETK.get(h,'')}] veri yok/yetersiz ({n} hafta)"); continue
    co, r2, sen, e, sk = x; m = mek.get(sec_of.get(h)); o = olcek(sk, lo, hi)
    print(f"  {h:11s} [{ETK.get(h,'')[:14]}] {'KISA VERİ ' if n < 52 else ''}{o:4.1f} · beklenen {e*100:+5.1f}% (ayı {sen['ayi']*100:+.0f}, kuyruk {sen['kuyruk']*100:+.0f}) · SPY β {co[0]:.2f} · yarı il. {co[1]:+.2f} · HY {co[3]*100:+.2f}%/100bp · R² {r2:.2f} · sektör mekanizma {m if m is None else round(m, 1)}")
if "--yaz" in sys.argv:
    bug = datetime.now().strftime("%Y-%m-%d")
    with open(V("makro_uyum_hisse.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["tarih", "hisse", "etiket", "sektor", "uyum_0_10", "beklenen_12ay", "baz", "boga", "ayi", "kuyruk"] + ["b_" + a for a in ADI] + ["r2", "hafta"])
        for h, x, n in SAT:
            if x: co, r2, sen, e, sk = x; w.writerow([bug, h, ETK.get(h, ""), sec_of.get(h, ""), round(olcek(sk, lo, hi), 2), round(e, 4)] + [round(sen[s], 4) for s in ("baz", "boga", "ayi", "kuyruk")] + [round(c, 5) for c in co] + [round(r2, 3), n])
            else: w.writerow([bug, h, ETK.get(h, ""), sec_of.get(h, ""), "", "", "", "", "", ""] + [""] * 6 + ["", n])
    with open(V("makro_uyum_sektor.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["tarih", "sektor", "olculmus_0_10", "mekanizma_0_10", "beklenen_12ay", "baz", "boga", "ayi", "kuyruk", "r2"])
        for s, co, r2, sen, e, sk, n in SS: w.writerow([bug, s, round(olcek(sk, slo, shi), 2), round(mek.get(s, float("nan")), 2), round(e, 4)] + [round(sen[x], 4) for x in ("baz", "boga", "ayi", "kuyruk")] + [round(r2, 3)])
    with open(V("sektor_duyarlilik.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["tarih", "sektor"] + ADI + ["r2", "hafta"])
        for s, co, r2, sen, e, sk, n in SS: w.writerow([bug, s] + [round(c, 5) for c in co] + [round(r2, 3), n])
    print("yazildi")
