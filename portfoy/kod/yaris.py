"""Portföy yarışı (00 §2, Enes 16.12: TEK AMAÇ = getiride rakip portföyler arasında İLK 2).
Kullanım:
  python3 kod/yaris.py durum                       # baz tarihten bu yana her portföyün getirisi ve sıra
  python3 kod/yaris.py olasilik [--gun 63] [--aday aday.json] [--n 4000]
        # ilk-2 olasılığı (geçmiş 1 yılın günlük getirilerinden ortak bootstrap; rakipler al-tut)
        # --aday: {"AMZN":15,...,"NAKIT":10} biçiminde bizim için alternatif ağırlık; ikisi yan yana yazılır
  python3 kod/yaris.py marjinal [--gun 63]
  --drift0: geçmiş yılın ortalama getirisini sıfırlar (yalnız oynaklık/korelasyon).
  --beklenti: ANA OKUMA. Yön = bizim makro görüşümüz (veri/makro_uyum_hisse.csv beklenen 12 ay; havuz dışı hisse 0); oynaklık/korelasyon geçmişten.
  Karar için üçü birlikte okunur (geçmiş, sıfır, beklenti); öneri --beklenti'ye dayanır, diğer ikisi ters sınamadır.         # havuzdaki her hisseye nakitten +5 puan verince ilk-2 olasılığı ne olur
Fiyat: Yahoo chart v8 (90 §3-b), yerel para → USD (kur). veri/rakip_fiyat.csv önbellek (günde bir çekilir).
Sınırlar (raporda yazılır): rakipler ekran görüntüsü anındaki ağırlıkla al-tut sayılır; yeni görüntü gelince güncellenir.
Fiyatı olmayan hisse ('fiyat_yok') sabit sayılır. Bootstrap geçmiş oynaklığı ve korelasyonu varsayar; tahmin değil, karar yardımıdır."""
import csv, json, os, sys, urllib.request
from datetime import datetime, timezone
import numpy as np

K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = json.load(open(os.path.join(K, "veri/rakip_portfoyler.json")))
ON = os.path.join(K, "veri/rakip_fiyat.csv")
a = sys.argv[1:] or ["durum"]; kom = a[0]
arg = lambda k, v: (type(v)(a[a.index(k) + 1]) if k in a else v)

def son(p): return J["portfoyler"][p]["anliklar"][-1]
def norm(w):
    w = {k: float(v) for k, v in w.items()}; t = sum(w.values()); return {k: v / t for k, v in w.items()}
POR = {p: norm(son(p)["agirlik"]) for p in J["portfoyler"]}
HAVUZ = json.load(open(os.path.join(K, "veri/izinli_hisseler.json")))["hisseler"]
TIK = sorted({t for w in POR.values() for t in w if t != "NAKIT"} | set(h for h in HAVUZ if isinstance(h, str)))
ys = lambda t: J["yahoo"].get(t, t)

def cek(sym):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=1y&interval=1d"
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r: res = json.load(r)["chart"]["result"][0]
    except Exception: return {}
    off = res["meta"].get("gmtoffset", 0)
    return {datetime.fromtimestamp(ts + off, timezone.utc).strftime("%Y-%m-%d"): c for ts, c in zip(res.get("timestamp", []), res["indicators"]["quote"][0]["close"]) if c}

def fiyatlar():
    bugun = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if os.path.exists(ON) and open(ON).readline().startswith("#" + bugun):
        R = list(csv.reader(open(ON)))[1:]; H = R[0]; return {H[i]: {r[0]: float(r[i]) for r in R[1:] if r[i]} for i in range(1, len(H))}
    P, eksik = {}, []
    kurlar = {k: cek(v) for k, v in {s: J["kur"][s] for s in J["kur"]}.items()}
    for t in TIK:
        if t in J.get("fiyat_yok", []): continue
        s = ys(t); d = cek(s)
        if not d: eksik.append(t); continue
        if s in J["kur"]:
            kx = kurlar[s]; kd = sorted(kx)
            def kur(dt):
                k = [x for x in kd if x <= dt]; return kx[k[-1]] if k else None
            d = {dt: (c * kur(dt) if J["kur"][s] == "EURUSD=X" else c / kur(dt)) for dt, c in d.items() if kur(dt)}
        P[t] = d
    tar = sorted({dt for d in P.values() for dt in d})
    with open(ON, "w", newline="") as f:
        f.write(f"#{bugun} yaris.py önbelleği (USD)\n"); w = csv.writer(f, lineterminator="\n"); w.writerow(["tarih"] + list(P))
        for dt in tar: w.writerow([dt] + [round(P[t][dt], 6) if dt in P[t] else "" for t in P])
    if eksik: print("FIYAT ALINAMADI:", ",".join(eksik), file=sys.stderr)
    return P

P = fiyatlar()
def px(t, dt):
    d = P.get(t);
    if not d: return None
    k = [x for x in d if x <= dt]; return d[max(k)] if k else None

def getiri(w, bas, bit):
    g, iz = 0.0, []
    for t, v in w.items():
        if t == "NAKIT": continue
        p0, p1 = px(t, bas), px(t, bit)
        if p0 and p1: g += v * (p1 / p0 - 1)
        else: iz.append(t)
    return g, iz

if kom == "durum":
    son_t = max(max(d) for d in P.values())
    print(f"YARIŞ · baz {J['baz_tarih']} kapanış → {son_t} (al-tut, USD)")
    sat = []
    for p in POR:
        # anlıklar zincirlenir: her ağırlık kendi tarihinden bir sonraki anlığa kadar işler (yeni portföy gelince eski getiri kaybolmaz)
        an = J["portfoyler"][p]["anliklar"]; g, iz = 1.0, []
        for k_, x in enumerate(an):
            b0 = max(J["baz_tarih"], x["tarih"]); b1 = an[k_ + 1]["tarih"] if k_ + 1 < len(an) else son_t
            if b1 <= b0: continue
            gg, ii = getiri(norm(x["agirlik"]), b0, b1); g *= 1 + gg; iz += ii
        g -= 1
        sat.append((g, p, iz))
    for i, (g, p, iz) in enumerate(sorted(sat, reverse=True), 1):
        print(f"{i}. {p:4s} {g*100:+6.2f}%  {J['portfoyler'][p]['ad']}" + (f"  [sabit sayılan: {','.join(iz)}]" if iz else ""))
    print("Nakit payı: " + " · ".join(f"{p} %{POR[p].get('NAKIT', 0)*100:.0f}" for p in POR))
    sys.exit()

# --- bootstrap ---
TAKMA = {"SKHYNIX": "000660", "MURATA": "MUR1", "TECHNOPROBE": "TPRO", "KAORI": "8996", "LUXNET": "4979"}
H = arg("--gun", 63); N = arg("--n", 4000); rng = np.random.default_rng(16)
tar = sorted({dt for d in P.values() for dt in d})[-253:]
cols = sorted(P); M = np.full((len(tar), len(cols)), np.nan)
for j, t in enumerate(cols):
    for i, dt in enumerate(tar):
        if dt in P[t]: M[i, j] = P[t][dt]
for j in range(len(cols)):  # ileri doldur
    for i in range(1, len(tar)):
        if np.isnan(M[i, j]): M[i, j] = M[i - 1, j]
R = M[1:] / M[:-1] - 1; R = np.nan_to_num(R)
if "--drift0" in a or "--beklenti" in a or "--uzlasi" in a:  # B29: geçmiş yön bileşik (log) ölçüde çıkarılır; beklenti medyan büyüme olarak eklenir. Aritmetik sıfır yüksek oynaklığı medyanda cezalandırırdı (17.12 düzeltmesi)
    _L = np.log1p(np.clip(R, -0.99, None)); R = np.expm1(_L - _L.mean(axis=0))  # geçmiş yılın yönünü (momentum) çıkar
BEK = {}
if "--beklenti" in a:  # 16.12 22:28'den beri: bizim MAKRO görüşümüz (faktor.py: senaryo matrisi x ölçülmüş duyarlılık); 75 §3-2
    _sm0 = list(csv.DictReader(open(os.path.join(K, "veri/senaryo_matrisi.csv")))); _biz0 = sum(float(r["olasilik"]) / 100 * float(r["spy_pct"]) / 100 for r in _sm0)
    for r in csv.DictReader(open(os.path.join(K, "veri/makro_uyum_hisse.csv"))):
        h = TAKMA.get(r["hisse"], r["hisse"])
        if h in cols and r["beklenen_12ay"]: e = float(r["beklenen_12ay"]); BEK[h] = e; R[:, cols.index(h)] += (1 + e) ** (1 / 252) - 1
    for h in cols:  # B28: beklentisi olmayan rakip hissesi (yabancı, yeni halka arz) piyasa betası 1 sayılır: bizim senaryoların S&P getirisi
        if h not in BEK: R[:, cols.index(h)] += (1 + _biz0) ** (1 / 252) - 1
    print("Beklenti (12 ay, makro görüşümüzden; faktor.py): " + " · ".join(f"{h} {v*100:+.0f}%" for h, v in sorted(BEK.items(), key=lambda z: -z[1])))
if "--uzlasi" in a:  # B27 (Enes 17.12 09:43): piyasa uzlaşısı okuması = bizim hisse beklentisi + b_spy × (uzlaşı S&P getirisi − bizim senaryoların ima ettiği S&P getirisi)
    _uz = json.load(open(os.path.join(K, "veri/uzlasi.json")))["spy_12ay"]
    _sm = list(csv.DictReader(open(os.path.join(K, "veri/senaryo_matrisi.csv"))))
    _biz = sum(float(r["olasilik"]) / 100 * float(r["spy_pct"]) / 100 for r in _sm)
    _var = set()
    for r in csv.DictReader(open(os.path.join(K, "veri/makro_uyum_hisse.csv"))):
        h = TAKMA.get(r["hisse"], r["hisse"])
        if h in cols and r["beklenen_12ay"]:
            e = float(r["beklenen_12ay"]) + float(r.get("b_spy") or 1.0) * (_uz - _biz); R[:, cols.index(h)] += (1 + max(e, -0.95)) ** (1 / 252) - 1; _var.add(h)
    for h in cols:
        if h not in _var: R[:, cols.index(h)] += (1 + _uz) ** (1 / 252) - 1  # B28: beklentisi olmayan hisse piyasa betası 1
    print(f"Uzlaşı okuması: S&P 12 ay bizim senaryolar {_biz*100:+.1f}% → uzlaşı {_uz*100:+.0f}%")
idx = rng.integers(0, len(R), size=(N, H)); kum = np.prod(1 + R[idx], axis=1) - 1  # N x hisse
ci = {t: j for j, t in enumerate(cols)}
def sim(w): return sum(v * kum[:, ci[t]] for t, v in w.items() if t in ci)
RAK = {p: sim(POR[p]) for p in POR if p != "BIZ"}
def ilk2(wbiz):
    b = sim(wbiz); ust = sum((r > b).astype(int) for r in RAK.values()); return (ust <= 1).mean(), np.median(b), (ust == 0).mean()
if kom == "olasilik":
    o, m, b1 = ilk2(POR["BIZ"]); print(f"İLK-2 OLASILIĞI ({H} işlem günü, n={N}, geçmiş 1 yıl bootstrap): bugünkü ağırlık %{o*100:.0f} (1.lik %{b1*100:.0f}, medyan getiri {m*100:+.1f}%)")
    for p, r in RAK.items(): print(f"  {p}: medyan {np.median(r)*100:+.1f}%  · bizi geçme olasılığı %{(r > sim(POR['BIZ'])).mean()*100:.0f}")
    if "--aday" in a:
        w = norm(json.load(open(a[a.index("--aday") + 1]))); o2, m2, b2 = ilk2(w)
        print(f"ADAY ağırlık: İLK-2 %{o2*100:.0f} (1.lik %{b2*100:.0f}, medyan {m2*100:+.1f}%) · fark {(o2-o)*100:+.0f} puan")
    print("Uyarı: geçmiş oynaklık ve korelasyon varsayımı; rakip ağırlıkları ekran görüntüsünden sabit. Karar yardımıdır, tahmin değildir.")
elif kom == "marjinal":
    o, _, _ = ilk2(POR["BIZ"]); print(f"Taban İLK-2 %{o*100:.0f}. Nakitten +5 puan → (havuz hissesi: İLK-2 farkı)")
    out = []
    for t in HAVUZ:
        if not isinstance(t, str) or t not in ci: continue
        w = dict(POR["BIZ"]);
        if w.get("NAKIT", 0) < 0.05: break
        w["NAKIT"] -= 0.05; w[t] = w.get(t, 0) + 0.05; out.append((ilk2(w)[0] - o, t))
    print("  " + " · ".join(f"{t} {d*100:+.1f}" for d, t in sorted(out, reverse=True)))
