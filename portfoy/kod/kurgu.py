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
k = arg("--k", 8.0)  # B12: puan aralığı genişlediği için 4→8 (17.12; dağılım eskiyle benzer kalsın)
# B12 (Enes 17.12 00:54): güveni de göreceli gücü de yüksek (ikisi ≥7) hisselerde yoğunlaşma cezası %40 düşük → daha yüksek ağırlık alabilir
def _f(t, c):
    try: return float(U[t].get(c) or 0)
    except ValueError: return 0.0
GG = np.array([1.0 if _f(t, "enes_guveni") >= 7 and _f(t, "goreceli_guc") >= 7 else 0.0 for t in T])
KI = k * (1 - 0.4 * GG)
NMIN, NMAX, WMIN = 8, 12, 0.03  # B9 (Enes 17.12 00:49): her portföy en az 8, en çok 12 pozisyon; her pozisyon ≥%3
def coz(hb, tol, dus_kisit=True):
    DUS = np.array([1.0 if U[t]["guven"] == "düşük" else 0.0 for t in T])
    def tek(lo):
        cons = [{"type": "eq", "fun": lambda w: w.sum() - 1}, {"type": "ineq", "fun": lambda w: tol - abs(B @ w - hb)}]
        if dus_kisit: cons.append({"type": "ineq", "fun": lambda w: 0.20 - DUS @ w})
        ac = np.array([1.0 if h > 0 else 0.0 for _, h in BND]); x0 = ac / ac.sum()
        return minimize(lambda w: -(F @ w - (KI * w) @ w), x0, bounds=BND, constraints=cons, method="SLSQP", options={"maxiter": 800})
    global BND
    BND = [(0, 1)] * len(T); r = tek(None); w = r.x
    for _ in range(6):
        sec = [i for i in np.argsort(-w) if w[i] >= 0.01][:NMAX]
        if len(sec) < NMIN:  # eksikse harmanı en yüksek dışarıdakilerle tamamla, beta hedefine en az zarar verenden
            dis = sorted([i for i in range(len(T)) if i not in sec], key=lambda i: -(F[i] - 0.5 * abs(B[i] - hb)))
            sec += dis[:NMIN - len(sec)]
        BND = [(WMIN, 1) if i in sec else (0, 0) for i in range(len(T))]
        r = tek(None); w2 = r.x
        if r.success and sum(1 for v in w2 if v >= WMIN - 1e-4) == len(sec): w = w2; break
        w = w2
    w = w.copy(); w[w < WMIN - 1e-3] = 0; w = w / w.sum(); w = np.round(w * 200) / 2; w[np.argmax(w)] += 100 - w.sum()
    return r, w
BND = None
# B23 (Enes 17.12 01:06): her portföyde her hissenin rolü, avantajları ve dezavantajları
import re as _re
_sg = [r for r in csv.DictReader(open(V("uyum_gecmis.csv"))) if r["tur"] == "sektor"]
_sson = max(r["tarih"] for r in _sg) if _sg else ""
SRK = {r["ad"]: int(r["sira"]) for r in _sg if r["tarih"] == _sson}; NS = max(SRK.values()) if SRK else 0
def aciklama(t, v, hb):
    u = U[t]; i = T.index(t); g = _f(t, "enes_guveni"); rs = _f(t, "goreceli_guc"); hm = _f(t, "hisse_makro"); ay = _f(t, "ayi"); bon = _f(t, "bonus")
    no = u.get("notlar", ""); m = _re.search(r"(\d) rakipte \(([A-Z/]+)", no); nr, kim = (int(m.group(1)), m.group(2)) if m else (0, "")
    sk = u["sektor"]; sr = SRK.get(sk)
    rol = []
    if v >= 15: rol.append("çekirdek")
    elif v <= 3.5: rol.append("tamamlayıcı")
    else: rol.append("ana pozisyon")
    if B[i] >= hb + 0.8: rol.append("betayı yukarı taşıyor")
    elif B[i] <= hb - 0.8: rol.append("betayı düşürüp dengeliyor")
    if nr == 0 and float(u["uyum_0_10"]) >= 5.5: rol.append("farklılaştırıcı (rakiplerde yok)")
    art, eks = [], []
    if nr >= 2 and "genişlik avantajı geri alındı" not in no: art.append(f"{nr} rakipte ({kim})")
    if g >= 7 and "tek rakipte" not in no: art.append(f"güven yüksek {g:.1f}")
    if "tek rakipte" in no: eks.append(f"yalnız 1 rakipte ({kim}), güven 7'de tavanlı")
    elif nr == 0: eks.append("hiçbir rakipte yok")
    elif g <= 4: eks.append(f"güven düşük {g:.1f}" + (f" ({nr} rakipte ama küçük pozisyon)" if nr >= 2 else ""))
    if rs >= 7: art.append(f"göreceli güç yüksek {rs:.1f}")
    elif rs <= 4: eks.append(f"göreceli güç zayıf {rs:.1f}")
    if bon >= 0.2: art.append("güven ve güç birlikte yüksek (bonus)")
    if hm >= 6.5: art.append(f"makroya uyuyor {hm:.1f}")
    elif hm <= 4: eks.append(f"makroya uymuyor {hm:.1f}")
    if sr and sr <= 3: art.append(f"en iyi sektörlerden ({sk}, {sr}.)")
    elif sr and sr >= NS - 2: eks.append(f"sektörü zayıf ({sk}, {sr}./{NS})")
    if ay >= -0.25: art.append(f"ayıda dayanıklı {ay*100:+.0f}%")
    elif ay <= -0.55: eks.append(f"ayıda sert düşer {ay*100:+.0f}%")
    if u["guven"] == "düşük": eks.append("ölçüm güveni düşük (makro ilişkisi zayıf ölçülmüş)")
    if "KALABALIK" in no: eks.append("kalabalık işlem: çok rakipte ama makro-sektör harmanı zayıf")
    if "fiyat doğrulamıyor" in no: eks.append("rakipler tutuyor, fiyat doğrulamıyor")
    if "finansman riski" in no: eks.append("finansman/nakit yakımı riski")
    if "SAĞLAM:" in no: art.append("sıralaması sağlam (ağırlıklar değişse de üstte)")
    if "KIRILGAN:" in no: eks.append("sıralaması kırılgan (ağırlık varsayımına bağlı)")
    if "aşırı uzama" in no: eks.append("son 4 haftada aşırı yükseldi (geri çekilme riski)")
    return rol, art, eks
if "--cok" in a:  # 70 §12 K10 (Enes 17.12): her gün 1,5 / 2 / 2,5 / 3 / 3,5 betalı en iyi portföyler
    out = {}; DET = {}
    for hb in (1.5, 2.0, 2.5, 3.0, 3.5):
        r_, w = coz(hb, 0.015); wf = w / 100
        ok_ = r_.success and abs(B @ wf - hb) <= 0.07
        sec_ = sorted([(w[i], T[i]) for i in range(len(T)) if w[i] > 0], reverse=True)
        dus = sum(v for v, t in sec_ if U[t]["guven"] == "düşük")
        print(f"\nBETA {hb} · {'tamam' if ok_ else 'ULAŞILAMADI'} · gerçek beta {B @ wf:.2f} · uyum {F @ wf:.2f} · ayıda {AY @ wf * 100:+.0f}% · {len(sec_)} hisse · düşük güvenli %{dus:.0f}{' UYARI' if dus > 20 else ''}")
        print("  " + " · ".join(f"{t} %{v:g}" for v, t in sec_))
        DET.setdefault(str(hb), {})
        for v, t in sec_:
            rol, art, eks = aciklama(t, v, hb); DET[str(hb)][t] = {"agirlik": float(v), "rol": rol, "avantaj": art, "dezavantaj": eks}
            if "--kisa" not in a: print(f"    {t} %{v:g} · {', '.join(rol)}\n      + {' · '.join(art) or '—'}\n      − {' · '.join(eks) or '—'}")
        out[str(hb)] = {t: float(v) for v, t in sec_}
    json.dump(out, open("/home/claude/scratch/kurgu_cok.json", "w")); json.dump(out, open(V("kurgu_gunluk.json"), "w"), indent=1); json.dump(DET, open(V("kurgu_gunluk_detay.json"), "w"), indent=1, ensure_ascii=False)
    sys.exit()
hedef = arg("--beta", round(bh, 2))
n = len(T); x0 = np.ones(n) / n
res, w = coz(hedef, 0.02, dus_kisit=False)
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
