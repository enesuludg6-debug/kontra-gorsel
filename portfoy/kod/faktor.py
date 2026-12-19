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
    except Exception:
        # FRED kapalıysa (19.12: 403) son başarılı indirmenin önbelleği; yoksa boş
        try: return {k: float(v) for k, v in json.load(open(V(f"fred_{sid}.json"))).items()}
        except Exception: return {}
    d = {x["observation_date"]: float(x[sid]) for x in csv.DictReader(io.StringIO(t)) if x[sid] not in ("", ".")}
    try: json.dump(d, open(V(f"fred_{sid}.json"), "w"))
    except Exception: pass
    return d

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
if not hy:
    # FRED ulaşılamıyor ve önbellek yok: kredi primi vekili = HYG/IEF göreli getirisinden türetilmiş prim düzeyi (süre ~3,5 → 1% göreli düşüş ≈ +29 bp); yüzde puan cinsinden
    _h, _i = yahoo("HYG"), yahoo("IEF"); _ort = sorted(set(_h) & set(_i)); _sev = 3.5; hy = {}
    if _ort:
        _b = _h[_ort[0]] / _i[_ort[0]]
        for _d in _ort: hy[_d] = 3.5 - (_h[_d] / _i[_d] / _b - 1) / _sev * 100
        print("UYARI: FRED HY OAS alınamadı; HYG/IEF vekili kullanıldı")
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
def reg(get, idx=None):
    """OLS + standart hata. idx: yalnız bu hafta indeksleri (alt dönem sınaması)."""
    y, xs, sp = [], [], []
    for i, ((a, b), x) in enumerate(zip(tar, X)):
        if idx is not None and i not in idx: continue
        r = get(a, b)
        if r is not None: y.append(r); xs.append(x); sp.append(x[0])
    if len(y) < 20: return None, len(y)
    y = np.array(y); A = np.column_stack([np.ones(len(y)), np.array(xs)]); co, *_ = np.linalg.lstsq(A, y, rcond=None)
    res = y - A @ co; r2 = 1 - res.var() / np.var(y); dof = max(len(y) - A.shape[1], 1)
    se = np.sqrt(np.diag(np.linalg.pinv(A.T @ A)) * (res @ res) / dof)
    sp = np.array(sp); kt = sp <= np.quantile(sp, 0.1)  # SPY'nin en kötü %10 haftası
    stres = float(y[kt].mean() / sp[kt].mean()) if kt.sum() >= 4 else None
    return {"b": co[1:], "t": co[1:] / np.where(se[1:] > 0, se[1:], 1e9), "r2": r2, "n": len(y), "stres": stres}, len(y)
def yakin(seri, d):  # d'den önceki en yakın kapanış (≤7 gün; ABD dışı borsaların hafta damgası farklı)
    k = [x for x in seri if x <= d]
    if not k: return None
    m = max(k); return seri[m] if (datetime.fromisoformat(d) - datetime.fromisoformat(m)).days <= 7 else None
def hg(h):
    def f(a, b):
        x, y = yakin(P[h], a), yakin(P[h], b); return (y / x - 1) if (x and y) else None
    return f
SM = list(csv.DictReader(open(V("senaryo_matrisi.csv"))))
pr = {s["senaryo"]: float(s["olasilik"]) / 100 for s in SM}
DV = {s["senaryo"]: np.array([float(s["spy_pct"]) / 100, float(s["yariiletken_fazla_pct"]) / 100, float(s["faiz10y_bp"]), float(s["hy_bp"]), float(s["dolar_pct"]) / 100, float(s["petrol_pct"]) / 100]) for s in SM}
def senaryo(b): return {k: max(float(b @ d), -0.95) for k, d in DV.items()}
def ozet(sen):
    e = sum(pr[s] * sen[s] for s in sen); asagi = sum(pr[s] * min(sen[s], 0) for s in ("ayi", "kuyruk")) / max(pr["ayi"] + pr["kuyruk"], 1e-9)
    return e, e + 0.5 * (pr["ayi"] + pr["kuyruk"]) * asagi
YARI = set(range(0, len(tar) // 2)); YARI2 = set(range(len(tar) // 2, len(tar)))

# ---------- U1-U4: sektör sepeti (eşit ağırlık) ----------
SR = {}
for s, hs in SEC.items():
    hs = [h for h in hs if P.get(h)]
    def g(a, b, hs=hs):
        v = [hg(h)(a, b) for h in hs]; v = [x for x in v if x is not None]; return float(np.mean(v)) if v else None
    r, n = reg(g)
    if r:
        r["b_ham"] = r["b"].copy(); r["b"] = r["b"] * (r["t"] ** 2 / (r["t"] ** 2 + 1))  # U1 sektörde de zayıf etkiyi küçült
        SR[s] = r
sec_of = {h: s for s, hs in SEC.items() for h in hs}
sec_of.update({"GOOGL": "Büyük platformlar", "AMD": "AI hesaplama ve özel çip", "INTC": "AI hesaplama ve özel çip", "ANT": "AI hesaplama ve özel çip", "SKHYNIX": "Bellek ve depolama", "MURATA": "Bağlantı çipleri", "TECHNOPROBE": "Yarı iletken ekipman ve paketleme", "KAORI": "Elektrik, enerji, soğutma", "LUXNET": "Optik ağ"})  # havuz dışı: yalnız kıyas için sektör eşlemesi
# ---------- mekanizma tablosu (U3) ----------
PE = {r["t"]: float(r["pe"]) for r in csv.DictReader(open(V("stageA_scores.csv"))) if r["pe"]}
SURV = {r["t"]: r for r in csv.DictReader(open(V("survival.csv")))}
TEZ = {r["tez"]: r for r in csv.DictReader(open(V("tezler.csv"), encoding="utf-8")) if r["katman"] == "hisse"}
def finansman_riski(h):
    s_ = SURV.get(h)
    if s_ and s_["ocf_B"] not in ("", None) and float(s_["ocf_B"]) < 0: return "işletme nakdi eksi (survival.csv)"
    if h in TEZ and "finansman" in TEZ[h]["durum"]: return "tezler.csv finansman riski"
    if h == "RKLB": return "nakit yakımı (rklb_asagi_yon.csv)"
    return None
SEKTOR_GORUS = {}
ss = json.load(open(os.path.join(K, "arastirma", "plan.json")))["sektor_secimi"]
for ad, kal, mu in ss["uyumlu_sira"]: SEKTOR_GORUS[ad] = (kal / 3.0, "kalite /30")
for ad in ss.get("uyumlu_puanlanmadi", []): SEKTOR_GORUS[ad] = (5.0, "puanlanmadı (nötr)")
for ad in ss.get("uyumsuz_izleme", []): SEKTOR_GORUS[ad if ad in SEC else "Yazılım ve siber güvenlik" if ad.startswith("Yazılım") else ad] = (3.0, "uyumsuz/izleme")
# ---------- hisseler ----------
SAT = []
for h in HAV:
    if not P[h]: SAT.append((h, None, 0, [])); continue
    r, n = reg(hg(h))
    if not r: SAT.append((h, None, n, [])); continue
    notlar = []; b = r["b"].copy(); t = r["t"]; sec = sec_of.get(h)
    # U1 anlamlılık + U2 sektöre çekme (kısmi havuzlama)
    w = t ** 2 / (t ** 2 + 4); bs = SR[sec]["b"] if sec in SR else np.zeros(6)
    b = w * b + (1 - w) * bs
    # U5 alt dönem istikrarı: iki yarıda işaret değişiyorsa ve ikisi de zayıfsa yarıya indir
    r1, _ = reg(hg(h), YARI); r2_, _ = reg(hg(h), YARI2)
    if r1 and r2_:
        for k in range(6):
            if np.sign(r1["b"][k]) != np.sign(r2_["b"][k]) and abs(r1["t"][k]) < 2 and abs(r2_["t"][k]) < 2: b[k] *= 0.5
    # U3 mekanizma işaret kısıtları
    if b[3] > 0: notlar.append("kredi primine + tepki mekanizmaya ters → 0"); b[3] = 0.0
    if b[4] > 0: notlar.append("güçlü dolara + tepki mekanizmaya ters → 0"); b[4] = 0.0
    pe = PE.get(h)
    if pe and pe > 40 and b[2] > 0: notlar.append(f"F/K {pe:.0f}: faize + tepki → 0"); b[2] = 0.0
    sen = senaryo(b)
    # U6 stres davranışı: SPY'nin en kötü haftalarındaki gerçek beta ile ayı/kuyruk harmanı
    if r["stres"] is not None:
        for k, spy in (("ayi", DV["ayi"][0]), ("kuyruk", DV["kuyruk"][0])): sen[k] = max(0.5 * sen[k] + 0.5 * r["stres"] * spy, -0.95)
    # U7 değerleme: F/K > 50 → ayı ve kuyrukta ek çarpan daralması
    if pe and pe > 50: sen["ayi"] -= 0.05; sen["kuyruk"] -= 0.08; notlar.append(f"F/K {pe:.0f}: ayıda ek −5 puan")
    # U8 finansman riski: ayı/kuyrukta ek kayıp
    fr = finansman_riski(h)
    if fr: sen["ayi"] -= 0.08; sen["kuyruk"] -= 0.12; notlar.append("finansman riski: " + fr)
    sen = {k: max(v, -0.95) for k, v in sen.items()}
    e, sk = ozet(sen)
    guv = "yüksek" if (r["r2"] >= 0.4 and n >= 104) else "orta" if (r["r2"] >= 0.25 and n >= 52) else "düşük"
    SAT.append((h, {"b": b, "r2": r["r2"], "sen": sen, "e": e, "sk": sk, "guv": guv, "stres": r["stres"]}, n, notlar))
SS = []
for s, r in SR.items():
    sen = senaryo(r["b"]); e, sk = ozet(sen); SS.append((s, r["b"], r["r2"], sen, e, sk, r["n"]))
def olcek(v, lo, hi): return min(max(10 * (v - lo) / (hi - lo), 0), 10) if hi > lo else 5
ok = [x for x in SAT if x[1] and ETK.get(x[0]) == "havuz"]; lo, hi = min(x[1]["sk"] for x in ok), max(x[1]["sk"] for x in ok)
slo, shi = min(x[5] for x in SS), max(x[5] for x in SS)
mek = {}
for r in csv.DictReader(open(V("stageA_scores.csv"))):
    mek[r["sec"]] = pr["baz"] * float(r["baz"]) + pr["boga"] * float(r["boga"]) + (pr["ayi"] + pr["kuyruk"]) * float(r["ayi"])
SMU = {}
for s, b, r2, sen, e, sk, n in SS:
    o = olcek(sk, slo, shi); m = mek.get(s); SMU[s] = (o + m) / 2 if m is not None else o  # U9 sektör uyumu = ölçülmüş + mekanizma ortalaması
# ---------- P1-P4 sektör performans puanı (Enes 17.12: "bu makro ortamda hangi sektörler en iyi performansı verir") ----------
son_h = haf[-1]
def mom(hs, k=13):  # 13 haftalık sepet getirisi − SPY (göreceli güç, fiyatın doğrulaması)
    a_ = haf[-1 - k] if len(haf) > k else haf[0]; v = [hg(h)(a_, son_h) for h in hs if P.get(h)]; v = [x for x in v if x is not None]
    return (float(np.mean(v)) - (F["SPY"][son_h] / F["SPY"][a_] - 1)) if v else None
MOM = {s: mom(hs) for s, hs in SEC.items()}; mv = [v for v in MOM.values() if v is not None]
MOMP = {s: (olcek(v, min(mv), max(mv)) if v is not None else 5.0) for s, v in MOM.items()}
HAB = {s: 0.0 for s in SEC}  # 25: son 14 gün haber kartları (sinyal ±1, rejim ±2)
try:
    from datetime import timedelta
    sinir = (datetime.now() - timedelta(days=14)).strftime("%Y-%m-%d")
    for r in csv.DictReader(open(V("haber_kartlari.csv"), encoding="utf-8")):
        if r["tarih"] < sinir or r["sinif"] not in ("sinyal", "rejim"): continue
        w_ = 2 if r["sinif"] == "rejim" else 1; yon = 1 if r["yon"].strip().startswith("+") else -1 if r["yon"].strip().startswith("-") else 0
        for s_ in [x.strip() for x in r["sektorler"].split(";")]:
            if s_ in HAB: HAB[s_] += w_ * yon
except FileNotFoundError: pass
HABP = {s: 5 + max(min(v, 5), -5) for s, v in HAB.items()}
SPP, SPG = {}, {}
for s, b, r2, sen, e, sk, n in SS:
    g_ = SEKTOR_GORUS.get(s, (5.0, "yok"))[0]
    ham = 0.40 * SMU[s] + 0.30 * g_ + 0.15 * HABP.get(s, 5) + 0.15 * MOMP.get(s, 5)
    gv = "yüksek" if r2 >= 0.4 else "orta" if r2 >= 0.25 else "düşük"
    if mek.get(s) is None and gv == "yüksek": gv = "orta"
    SPG[s] = gv; SPP[s] = 5 + {"yüksek": 1.0, "orta": 0.7, "düşük": 0.4}[gv] * (ham - 5)
print("SEKTÖR PERFORMANS PUANI (0-10; P2) = 0,40 makro uyum + 0,30 sektör görüşü + 0,15 haber akışı (14 gün) + 0,15 göreceli güç (13 hafta), güven ayarlı")
for i, (s, v) in enumerate(sorted(SPP.items(), key=lambda z: -z[1]), 1):
    print(f"  {i:2d}. {s:36s} {v:4.1f} · makro {SMU[s]:.1f} · görüş {SEKTOR_GORUS.get(s,(5.0,))[0]:.1f} · haber {HABP.get(s,5):.1f} · güç {MOMP.get(s,5):.1f} ({(MOM.get(s) or 0)*100:+.0f}% vs SPY) · güven {SPG[s]}")
print()
print("SEKTÖR (0-10) · makro uyum = (ölçülmüş + mekanizma)/2 · görüş = sektör seçimi kalite/30")
for s, b, r2, sen, e, sk, n in sorted(SS, key=lambda z: -SMU[z[0]]):
    m = mek.get(s); o = olcek(sk, slo, shi); g = SEKTOR_GORUS.get(s, (5.0, "yok"))
    print(f"  {s:36s} uyum {SMU[s]:4.1f} (ölçülmüş {o:.1f}, mekanizma {m if m is None else round(m,1)}{' KART' if m is not None and abs(o-m)>3 else ''}) · görüş {g[0]:.1f} ({g[1]}) · 12 ay {e*100:+.1f}% · ayı {sen['ayi']*100:+.0f}% · R² {r2:.2f}")
# ---------- E1-E6 Enes güveni (portföy ağırlıklarından; 70 §13) ----------
from datetime import date as _d
RP = json.load(open(V("rakip_portfoyler.json")))
# B16-B20 (Enes 17.12 01:00): birden çok rakipte olmak avantaj sağlar ama azalan getiriyle ve tavanlı; yanlış güveni önleyen korumalar
ESIK = 2.0  # B17: portföyün %2'sinin altındaki pozisyon "tutuyor" sayılmaz
PF = {}
for pk, pv in RP["portfoyler"].items():
    if pk == "BIZ": continue  # E2: kendi portföyü katılmaz
    an = pv["anliklar"][-1]; w_ = {t: float(v) for t, v in an["agirlik"].items() if t != "NAKIT"}
    if not w_: continue
    top_ = sum(w_.values()); w_ = {{"000660": "SKHYNIX", "MUR1": "MURATA", "TPRO": "TECHNOPROBE", "8996": "KAORI", "4979": "LUXNET"}.get(t, t): 100 * v / top_ for t, v in w_.items()}
    yas = (_d.today() - _d.fromisoformat(an["tarih"])).days
    guv_ = (0.5 if yas > 30 else 1.0) * (0.75 if "piksel" in an.get("kaynak", "") or "tahmin" in an.get("kaynak", "") else 1.0)  # E3 eski görüntü yarım; B19 tahmini ağırlık (ısı haritası) 0,75
    PF[pk] = {"w": w_, "mx": max(w_.values()), "g": guv_, "tut": {t for t, v in w_.items() if v >= ESIK}}
def jac(a_, b_): return len(PF[a_]["tut"] & PF[b_]["tut"]) / max(len(PF[a_]["tut"] | PF[b_]["tut"]), 1)
EGD = {}  # hisse -> (derinlik, etkin rakip sayısı, ham sayı, tutanlar)
for t in set().union(*[set(v["w"]) for v in PF.values()]) if PF else []:
    tut = [pk for pk, v in PF.items() if t in v["tut"]]
    if not tut: continue
    der = sum(PF[pk]["g"] * PF[pk]["w"][t] / PF[pk]["mx"] for pk in tut) / sum(PF[pk]["g"] for pk in tut)  # B16 derinlik: tutanların ortalama inancı (küçük pozisyon çoğalınca güven şişmez)
    ne = sum(PF[pk]["g"] for pk in tut)
    if len(tut) >= 2:  # B18 benzer portföyler bağımsız sayılmaz: ortalama örtüşmenin yarısı kadar indirim
        cif = [jac(a_, b_) for i_, a_ in enumerate(tut) for b_ in tut[i_ + 1:]]; ne *= 1 - 0.5 * float(np.mean(cif))
    EGD[t] = (der, ne, len(tut), tut)
def carpan(ne):  # B16 genişlik çarpanı: 1 rakip 0,70 · 2 ≈0,87 · 3 ≈0,96 · 4 = 1,00 (en çok +%43, azalan getiri, tavanlı)
    if ne <= 1: return 0.7 * ne
    return min(0.7 + 0.3 * (1 - 0.5 ** (ne - 1)) / 0.875, 1.0)
EG_tam = {t: d[0] * carpan(d[1]) for t, d in EGD.items()}
EG_tek = {t: d[0] * 0.7 * min(PF and max(PF[pk]["g"] for pk in d[3]), 1) for t, d in EGD.items()}  # genişlik avantajı kaldırılmış hâli (B20 korumalarında kullanılır)
_hv = sorted(v for t, v in EG_tam.items() if ETK.get(t) == "havuz" and v > 0)
def _yuz(v): return (10 * sum(1 for x in _hv if x <= v) / len(_hv)) if v > 0 and _hv else 0.0  # B2 yüzdelik ölçek
EG = {t: _yuz(v) for t, v in EG_tam.items()}; EG1 = {t: _yuz(v) for t, v in EG_tek.items()}
ES = len(PF)
# ---------- B10-B11 hisse göreceli gücü (Enes 17.12 00:54: "göreceli güçlerine de genel olarak bakılsın") ----------
XB = {h: x["b"] for h, x, n, notlar in SAT if x}
def rs_ham(h):
    if not P.get(h): return None
    b_ = XB.get(h)
    def ex(k):
        if len(haf) <= k: return None, None
        a_ = haf[-1 - k]; g = hg(h)(a_, son_h)
        if g is None: return None, None
        sp = F["SPY"][son_h] / F["SPY"][a_] - 1; sm = F["SMH"][son_h] / F["SMH"][a_] - 1
        alf = (g - float(b_[0]) * sp - float(b_[1]) * (sm - sp)) if b_ is not None else None  # D-R1 betadan ve yarı iletken etkisinden arındırılmış fazla getiri
        return g - sp, alf
    (e4, a4), (e13, a13), (e26, a26) = ex(4), ex(13), ex(26)
    if e13 is None: return None
    v = 0.2 * (e4 if e4 is not None else e13) + 0.4 * e13 + 0.4 * (e26 if e26 is not None else e13)
    al = None if a13 is None else 0.2 * (a4 if a4 is not None else a13) + 0.4 * a13 + 0.4 * (a26 if a26 is not None else a13)
    ma = [yakin(P[h], d) for d in haf[-40:]]; ma = [m for m in ma if m]; son = yakin(P[h], son_h)
    trend = (son > float(np.mean(ma))) if (ma and son) else None
    return v, trend, al, e4
RSH = {h: rs_ham(h) for h, x, n, notlar in SAT if x}
_rv = sorted(v[0] for h, v in RSH.items() if v and ETK.get(h) == "havuz")
_ra = sorted(v[2] for h, v in RSH.items() if v and v[2] is not None and ETK.get(h) == "havuz")
RS, UZ = {}, {}
for h, v in RSH.items():
    if not v or not _rv: RS[h] = 5.0; continue
    r_ = 10 * sum(1 for z in _rv if z <= v[0]) / len(_rv)
    if v[2] is not None and _ra: r_ = 0.5 * r_ + 0.5 * 10 * sum(1 for z in _ra if z <= v[2]) / len(_ra)  # D-R1: ham güç ile betadan arındırılmış güç eşit ağırlık (yüksek betalı hisse yükselen piyasada güçlü görünmesin)
    if v[1] is False: r_ = max(r_ - 1.5, 0)  # 40 haftalık ortalamanın altındaysa trend cezası
    RS[h] = r_; UZ[h] = v[3] is not None and v[3] > 0.40  # D-R3 4 haftada SPY'yi %40'tan fazla geçti: aşırı uzama
_ust = [h for h, v in RSH.items() if v and ETK.get(h) == "havuz" and v[1]]
_hv2 = [h for h, v in RSH.items() if v and ETK.get(h) == "havuz"]
print(f"\nGÖRECELİ GÜÇ GENEL (B13): havuzun %{100*len(_ust)/max(len(_hv2),1):.0f}'i 40 haftalık ortalamasının üstünde · en güçlü sektörler: " + ", ".join(f"{s_} {MOMP[s_]:.1f}" for s_ in sorted(MOMP, key=lambda z: -MOMP[z])[:4]) + " · en zayıf: " + ", ".join(f"{s_} {MOMP[s_]:.1f}" for s_ in sorted(MOMP, key=lambda z: MOMP[z])[:3]))
# UZ1 kurum uzlaşısı girdileri (uzlasi_kur.py, kurum.py)
UZS, UZH, UZN = {}, {}, {}
try:
    _c = json.load(open(V("uzlasi_cerceve.json")))
    for c in _c["sektorler"]:
        UZS[c["sektor"]] = max(0.0, min(10.0, 5 + 0.625 * c["net"]))
        if str(c["makro_uyum"]).startswith("uyumsuz"): UZN[c["sektor"]] = "kurumların kendi makrosuyla " + c["makro_uyum"]
    for r in csv.DictReader(open(V("kurum_secim.csv"))): UZH[r["hisse"]] = float(r["kurum_uyumu"])
    # K2 (18.12): uzlaşı kurumlarından (kurum_gorus.csv) hiçbiri son 180 günde hisse için not/hedef yazmadıysa hisse kısmı en çok 5 (nötr): yalnız tema çıkarımıyla kurum favorisi sayılmaz
    _KG = {r["kurum"] for r in csv.DictReader(open(V("kurum_gorus.csv")))}
    import datetime as _dtm; _sin = (_dtm.date.today() - _dtm.timedelta(days=180)).isoformat()
    KAPSAM = {r["hisse"] for r in csv.DictReader(open(V("kurum_hisse.csv"))) if r["kurum"] in _KG and r["tarih"] >= _sin and r.get("tur") != "cikarim"}
    for _h in list(UZH):
        if _h not in KAPSAM and UZH[_h] > 5: UZH[_h] = 5.0
except FileNotFoundError: pass
SON = []
for h, x, n, notlar in SAT:
    if not x: SON.append((None, h, x, n, notlar, None, None)); continue
    sec = sec_of.get(h); hm = olcek(x["sk"], lo, hi)
    if x["guv"] == "düşük" and sec in SMU: hm = 0.5 * hm + 0.5 * SMU[sec]; notlar = notlar + ["güven düşük: hisse puanı sektöre %50 çekildi"]
    smu = SMU.get(sec, hm); sg = SEKTOR_GORUS.get(sec, (5.0, "yok"))[0]
    top = 0.5 * hm + 0.5 * SPP.get(sec, 0.5 * smu + 0.5 * sg)  # P3 (17.12): 0,5 hisse makro + 0,5 sektör performans puanı
    top = 5 + {"yüksek": 1.0, "orta": 0.7, "düşük": 0.4}[x["guv"]] * (top - 5)  # U21 güven ayarı: güvenmediğimiz puan nötre (5) çekilir
    harman = top
    eg, rs = EG.get(h, 0.0), RS.get(h, 5.0)
    d_ = EGD.get(h)
    if d_: notlar = notlar + [f"{d_[2]} rakipte ({'/'.join(d_[3])} · etkin {d_[1]:.1f} · derinlik {d_[0]:.2f})"]
    kalabalik = bool(d_ and d_[2] >= 3 and harman < 5)
    if d_ and d_[2] == 1 and eg > 7.0:  # B21 tek rakibin inancı tek başına "yüksek güven" sayılmaz: tavan 7
        notlar = notlar + [f"tek rakipte: güven {eg:.1f} → 7,0 tavan"]; eg = 7.0
    if d_ and d_[2] >= 2 and (rs <= 3 or kalabalik):  # B20 genişlik avantajı fiyat ya da makro doğrulamıyorsa geri alınır
        eg = EG1.get(h, eg); notlar = notlar + ["genişlik avantajı geri alındı: " + ("KALABALIK İŞLEM (≥3 rakip, harman <5)" if kalabalik else f"fiyat doğrulamıyor (güç {rs:.1f})")]
    # B10 (Enes 17.12 00:54): güven puanı en önemli gösterge → 0,35 rakip güveni + 0,45 harman + 0,20 hisse göreceli gücü
    # UZ1 (Enes 17.12 11:23: "bizim ne düşündüğümüz önemli değil; kurumların ortak noktası"): harman artık KURUM UZLAŞISI =
    # 0,5 × sektörün kurum uzlaşı puanı + 0,5 × hissenin kurum uyumu (kurum.py). Bizim makro-sektör harmanı yalnız bilgi sütunu.
    if UZS and h in UZH: harman = 0.5 * UZS.get(sec, 5.0) + 0.5 * UZH[h]; notlar = notlar + ([] if h in KAPSAM else ["uzlaşı kurumlarından kapsayan yok: hisse kısmı 5 tavan (K2)"]) + [f"kurum uzlaşısı: sektör {UZS.get(sec, 5.0):.1f}, hisse {UZH[h]:.1f}" + (f" ({UZN[sec]})" if UZN.get(sec) else "")]
    # K1 (Enes 18.12 09:09: "güven olayını kaldır, sadece kurumlara odaklanmıştık"): hisse puanı YALNIZ kurum uzlaşısı.
    # Rakip güveni ve göreceli güç puana girmez, yalnız bilgi notu olarak yazılır; bonus yok.
    top = harman
    if not (UZS and h in UZH): top = 0.5 * UZS.get(sec, 5.0) + 0.5 * 5.0 if UZS else harman; notlar = notlar + ["kurum hisse kanıtı yok: hisse kısmı nötr 5"]
    # B11 ortak güç bonusu: güven de göreceli güç de yüksekse ek puan (en çok +1,0); güven yüksek ama güç çok zayıfsa bonus yok ve uyarı
    bon = 0.0 if kalabalik else 0.04 * max(eg - 5, 0) * max(rs - 5, 0)
    if eg >= 7 and rs >= 7: notlar = notlar + [f"GÜVEN+GÜÇ: rakip güveni {eg:.1f}, göreceli güç {rs:.1f} → bonus +{bon:.2f}"]
    if eg >= 7 and rs <= 3: notlar = notlar + [f"güven yüksek ama göreceli güç zayıf ({rs:.1f}): rakipler tutuyor, fiyat doğrulamıyor"]
    if eg == 0 and rs <= 3: bon -= 0.5; notlar = notlar + ["kimse tutmuyor ve göreceli güç zayıf: −0,5"]
    if UZ.get(h): bon *= 0.5; notlar = notlar + ["aşırı uzama: 4 haftada SPY'yi %40'tan fazla geçti, bonus yarıya indi (D-R3)"]
    bon = 0.0  # K1: bonus kaldırıldı
    top = min(top, 10)
    if False: top = 0.8 * top + 0.2 * EG.get(h, 0.0)  # eski B1: 0,4 hisse makro + 0,4 sektör performansı + 0,2 rakip güveni (B2 ölçekli); E1-E6 (Enes 17.12): gönderdiği portföylerdeki ağırlıklar = Enes'in güven seviyesi
    if sec in SMU and abs(hm - SMU[sec]) > 3: notlar = notlar + [f"sektörüyle çelişki (hisse {hm:.1f} / sektör {SMU[sec]:.1f}) → sektör oturumunda kart"]
    SON.append((top, h, x, n, notlar, (hm, smu, sg, eg), (round(harman, 2), round(rs, 2), round(bon, 2))))
# D-P2 ağırlık duyarlılığı: bileşen ağırlıkları ±0,10 oynatılınca ilk 10'da kalma oranı → sağlam / kırılgan
_sv = [(t_, h_, ek_) for t_, h_, x_, n_, no_, pa_, ek_ in SON if t_ is not None and ETK.get(h_) == "havuz" and h_ not in ("HPSA", "DATA")]
_eg = {h_: pa_[3] for t_, h_, x_, n_, no_, pa_, ek_ in SON if t_ is not None}
_say, _N = {}, 0
for ws in (0.3, 0.4, 0.5, 0.6, 0.7):  # K1: duyarlılık = kurum uzlaşısında sektör/hisse payı oynatılınca
    for _ in (0,):
        _N += 1; sira = sorted(_sv, key=lambda z: -(ws * UZS.get(sec_of.get(z[1]), 5.0) + (1 - ws) * UZH.get(z[1], 5.0)))[:10]
        for z in sira: _say[z[1]] = _say.get(z[1], 0) + 1
SAGLAM = {h_: _say.get(h_, 0) / max(_N, 1) for _, h_, _ in _sv}
SON = [(t_, h_, x_, n_, (no_ + [("SAĞLAM: ağırlıklar oynatılınca ilk 10'da %{:.0f}" if SAGLAM[h_] >= 0.8 else "KIRILGAN: ağırlıklar oynatılınca ilk 10'da yalnız %{:.0f}").format(100 * SAGLAM[h_])] if h_ in SAGLAM and SAGLAM[h_] > 0 else no_), pa_, ek_) for t_, h_, x_, n_, no_, pa_, ek_ in SON]
print("\nHİSSE PUANI (0-10; K1 Enes 18.12) = YALNIZ KURUM UZLAŞISI: 0,5 × sektörün kurum uzlaşı puanı + 0,5 × hissenin kurum uyumu (not, hedef, yazı). Rakip güveni ve göreceli güç yalnız bilgi.")
for top, h, x, n, notlar, parca, ek in sorted(SON, key=lambda z: -(z[0] if z[0] is not None else -9)):
    if top is None: print(f"  {h:11s} [{ETK.get(h,'')}] veri yok/yetersiz ({n} hafta)"); continue
    print(f"  {h:11s} {top:4.1f} (harman {ek[0]:.1f} · rakip güveni {parca[3]:.1f} · göreceli güç {ek[1]:.1f} · bonus {ek[2]:+.2f} · hisse {parca[0]:.1f} · sektör {parca[1]:.1f}) · güven {x['guv']}{' · KISA VERİ' if n < 52 else ''} · 12 ay {x['e']*100:+.1f}% · ayı {x['sen']['ayi']*100:+.0f}% · [{ETK.get(h,'')[:22]}]" + ("\n      ↳ " + "; ".join(notlar) if notlar else ""))
if "--yaz" in sys.argv:
    bug = datetime.now().strftime("%Y-%m-%d")
    with open(V("makro_uyum_hisse.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["tarih", "hisse", "etiket", "sektor", "uyum_0_10", "hisse_makro", "sektor_makro", "sektor_gorus", "enes_guveni", "guven", "beklenen_12ay", "baz", "boga", "ayi", "kuyruk"] + ["b_" + a for a in ADI] + ["r2", "hafta", "notlar", "harman", "goreceli_guc", "bonus"])
        for top, h, x, n, notlar, parca, ek in SON:
            if top is None: w.writerow([bug, h, ETK.get(h, ""), sec_of.get(h, "")] + [""] * 21 + [n, "", "", "", ""]); continue
            w.writerow([bug, h, ETK.get(h, ""), sec_of.get(h, ""), round(top, 2)] + [round(v, 2) for v in parca] + [x["guv"], round(x["e"], 4)] + [round(x["sen"][k], 4) for k in ("baz", "boga", "ayi", "kuyruk")] + [round(c, 5) for c in x["b"]] + [round(x["r2"], 3), n, "; ".join(notlar)] + list(ek))
    with open(V("makro_uyum_sektor.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["tarih", "sektor", "uyum_0_10", "olculmus_0_10", "mekanizma_0_10", "gorus_0_10", "beklenen_12ay", "baz", "boga", "ayi", "kuyruk", "r2"])
        for s, b, r2, sen, e, sk, n in SS: w.writerow([bug, s, round(SMU[s], 2), round(olcek(sk, slo, shi), 2), round(mek.get(s, float("nan")), 2), round(SEKTOR_GORUS.get(s, (5.0,))[0], 2), round(e, 4)] + [round(sen[k], 4) for k in ("baz", "boga", "ayi", "kuyruk")] + [round(r2, 3)])
    with open(V("sektor_duyarlilik.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["tarih", "sektor"] + ADI + ["r2", "hafta"])
        for s, b, r2, sen, e, sk, n in SS: w.writerow([bug, s] + [round(c, 5) for c in b] + [round(r2, 3), n])
    G = V("uyum_gecmis.csv"); yeni = not os.path.exists(G)
    onceki = {}
    if not yeni:
        for r in csv.DictReader(open(G, encoding="utf-8")):
            if r["tarih"] < bug: onceki[(r["tur"], r["ad"])] = (r["tarih"], float(r["puan"]), int(r["sira"]))
    satir = [(bug, "sektor", s, round(v, 2), i) for i, (s, v) in enumerate(sorted(SPP.items(), key=lambda z: -z[1]), 1)]
    hs_ = [(t, h) for t, h, x, n, no, pa, _ek in SON if t is not None and ETK.get(h) == "havuz" and h not in ("HPSA", "DATA")]
    satir += [(bug, "hisse", h, round(t, 2), i) for i, (t, h) in enumerate(sorted(hs_, reverse=True), 1)]
    eski = [r for r in csv.DictReader(open(G, encoding="utf-8"))] if not yeni else []
    with open(G, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["tarih", "tur", "ad", "puan", "sira"])
        for r in eski:
            if r["tarih"] != bug: w.writerow([r["tarih"], r["tur"], r["ad"], r["puan"], r["sira"]])
        w.writerows(satir)
    deg = [(abs(si - onceki[(tu, ad)][2]), tu, ad, onceki[(tu, ad)][2], si, pu - onceki[(tu, ad)][1]) for _, tu, ad, pu, si in satir if (tu, ad) in onceki and (abs(si - onceki[(tu, ad)][2]) >= 3 or abs(pu - onceki[(tu, ad)][1]) >= 0.5)]
    if deg: print("DEĞİŞENLER (P5; önceki gün → bugün): " + " · ".join(f"{ad} {o}.→{y}. ({d:+.1f})" for _, tu, ad, o, y, d in sorted(deg, reverse=True)[:8]))
    print("yazildi")
