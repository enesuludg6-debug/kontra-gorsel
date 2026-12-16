"""Serbest ağırlıklı portföy kurgusu (70 §12, Enes 17.12: "ağırlıkları serbest yap").
Kullanım: python3 kod/kurgu.py [--beta 2.99] [--k 4] [--yaz]
Amaç: Σ w·uyum − k·Σ w² en büyük (uyum = güven ayarlı bileşik puan, makro_uyum_hisse.csv; k = yoğunlaşma cezası, sabit sınır yok),
koşul: Σ w = 1, w ≥ 0, ağırlıklı beta = hedef (±0,02; varsayılan bugünkü gerçek portföyün betası). Yalnız önerilebilir havuz hisseleri (U13).
k büyüdükçe daha dağınık, küçüldükçe daha yoğun; varsayılan k Enes onayıyla değişir. %2'nin altındaki ağırlık atılır, kalan 0,5 puana yuvarlanır."""
import csv, json, os, sys
import numpy as np
from scipy.optimize import minimize

K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
V = lambda f: os.path.join(K, "veri", f)
a = sys.argv[1:]; arg = lambda k_, v: type(v)(a[a.index(k_) + 1]) if k_ in a else v
U = {x["hisse"]: x for x in csv.DictReader(open(V("makro_uyum_hisse.csv"))) if x["etiket"] == "havuz" and x["uyum_0_10"] and x["hisse"] not in ("HPSA", "DATA")}
R = list(csv.reader(open(V("closes.csv")))); H = R[0]; rows = R[1:]
def ser(t):
    i = H.index(t); return {r[0]: float(r[i]) for r in rows if i < len(r) and r[i]}
spy = ser("SPY"); dd = sorted(spy)[-253:]
def beta(t):
    if t not in H: return None
    s = ser(t); x = [q for q in dd if q in s]
    if len(x) < 120: return None
    p = np.array([s[q] for q in x]); b = np.array([spy[q] for q in x]); rp = p[1:] / p[:-1] - 1; rb = b[1:] / b[:-1] - 1
    return float(np.cov(rp, rb)[0, 1] / rb.var())
T = [t for t in U if beta(t) is not None]; B = np.array([beta(t) for t in T]); F = np.array([float(U[t]["uyum_0_10"]) for t in T]); AY = np.array([float(U[t]["ayi"]) for t in T])
# hedef beta: varsayılan son gerçek portföy
G = [r for r in csv.reader(open(V("gercek_agirliklar.csv")))][1:]; son = max(r[0] + r[1] for r in G)
gw = {r[2]: float(r[6]) for r in G if r[0] + r[1] == son and r[2] != "NAKIT" and r[6]}
bh = sum(gw[t] * (beta(t) or 0) for t in gw) / max(sum(gw.values()), 1e-9)
k = arg("--k", 4.0)
if "--cok" in a:  # 70 §12 K10 (Enes 17.12): her gün 1,5 / 2 / 2,5 / 3 / 3,5 betalı en iyi portföyler
    out = {}
    for hb in (1.5, 2.0, 2.5, 3.0, 3.5):
        DUS = np.array([1.0 if U[t]["guven"] == "düşük" else 0.0 for t in T])
        cons = [{"type": "eq", "fun": lambda w: w.sum() - 1}, {"type": "ineq", "fun": lambda w, hb=hb: 0.015 - abs(B @ w - hb)}, {"type": "ineq", "fun": lambda w: 0.20 - DUS @ w}]  # B6 düşük ölçüm güvenli toplam ≤%20
        r_ = minimize(lambda w: -(F @ w - k * (w @ w)), np.ones(len(T)) / len(T), bounds=[(0, 1)] * len(T), constraints=cons, method="SLSQP", options={"maxiter": 500})
        w = r_.x.copy(); w[w < 0.02] = 0; w = w / w.sum(); w = np.round(w * 200) / 2; w[np.argmax(w)] += 100 - w.sum(); wf = w / 100
        ok_ = r_.success and abs(B @ wf - hb) <= 0.07
        sec_ = sorted([(w[i], T[i]) for i in range(len(T)) if w[i] > 0], reverse=True)
        dus = sum(v for v, t in sec_ if U[t]["guven"] == "düşük")
        print(f"\nBETA {hb} · {'tamam' if ok_ else 'ULAŞILAMADI'} · gerçek beta {B @ wf:.2f} · uyum {F @ wf:.2f} · ayıda {AY @ wf * 100:+.0f}% · {len(sec_)} hisse · düşük güvenli %{dus:.0f}{' UYARI' if dus > 20 else ''}")
        print("  " + " · ".join(f"{t} %{v:g}" for v, t in sec_))
        out[str(hb)] = {t: float(v) for v, t in sec_}
    json.dump(out, open("/home/claude/scratch/kurgu_cok.json", "w")); json.dump(out, open(V("kurgu_gunluk.json"), "w"), indent=1)
    sys.exit()
hedef = arg("--beta", round(bh, 2))
n = len(T); x0 = np.ones(n) / n
cons = [{"type": "eq", "fun": lambda w: w.sum() - 1}, {"type": "ineq", "fun": lambda w: 0.02 - abs(B @ w - hedef)}]
res = minimize(lambda w: -(F @ w - k * (w @ w)), x0, bounds=[(0, 1)] * n, constraints=cons, method="SLSQP", options={"maxiter": 500})
w = res.x; w[w < 0.02] = 0; w = w / w.sum(); w = np.round(w * 200) / 2; w[np.argmax(w)] += 100 - w.sum()
sec = sorted([(w[i], T[i]) for i in range(n) if w[i] > 0], reverse=True)
wf = w / 100
print(f"SERBEST KURGU · hedef beta {hedef} (gerçek portföy {bh:.2f}) · k={k} · {len(sec)} hisse")
print(f"uyum {F @ wf:.2f} · beta {B @ wf:.2f} · ayıda {AY @ wf * 100:+.1f}% · en büyük ağırlık %{max(w):.1f} · HHI {(wf @ wf):.3f}")
for v, t in sec:
    i = T.index(t); print(f"  {t:5s} %{v:5.1f} · uyum {F[i]:.1f} ({U[t]['guven']}) · beta {B[i]:.2f} · ayı {AY[i]*100:+.0f}% · {U[t]['sektor']}")
sw = {}
for v, t in sec: sw[U[t]["sektor"]] = sw.get(U[t]["sektor"], 0) + v
print("Sektörler: " + " · ".join(f"{s} %{v:.0f}" for s, v in sorted(sw.items(), key=lambda z: -z[1])))
if "--yaz" in a:
    json.dump({t: float(v) for v, t in sec}, open("/home/claude/scratch/kurgu.json", "w")); print("aday: /home/claude/scratch/kurgu.json (yaris.py --aday ile sına)")
