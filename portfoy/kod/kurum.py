"""Kurum takibi hesapları (27_KURUM §4). Kullanım:
  python3 kod/kurum.py            → her kurumun tahmini seçimleri + harman (veri/kurum_secim.csv)
  python3 kod/kurum.py --sira     → bugün kontrol edilecek 5 kurum (en eski kontrol önce, KR4)
Çıkarım puanı (0-10) = 0,35 hisse kanıtı + 0,45 sektör+tema kanıtı + 0,20 makro kanıtı (hisse kanıtı yoksa 0,70/0,30);
makro kanıtı kurumun uzlaşıdan sapmasına göre (göreli), böylece yalnız beta sıralanmaz;
kurum içi çelişkide puan 5'e yarı yarıya çekilir (KR9). Kurum uyumu puana GİRMEZ (KR15)."""
import csv, json, os, sys
from datetime import date, datetime, timedelta
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); V = lambda f: os.path.join(K, "veri", f)
G = list(csv.DictReader(open(V("kurum_gorus.csv"))))
if "--sira" in sys.argv:
    for r in sorted(G, key=lambda r: r["tarih"])[:5]: print(f"{r['kurum']} ({r['birim']}) · son kontrol {r['tarih']} · beklenen yayın {r['sonraki_yayin']}")
    sys.exit()
H = {x["hisse"]: x for x in csv.DictReader(open(V("makro_uyum_hisse.csv"))) if x["etiket"] == "havuz" and x["uyum_0_10"] and x["hisse"] not in ("HPSA", "DATA")}
SPOT = 6974.0; US10 = 4.90; UZ = json.load(open(V("uzlasi.json")))["spy_12ay"]
def f(x, d=0.0):
    try: return float(x)
    except (TypeError, ValueError): return d
def yuzde(d):  # havuz içi yüzdelik 0-10
    v = sorted(d.values()); return {k: 10 * sum(1 for z in v if z <= x) / len(v) for k, x in d.items()}
sinir = (date.today() - timedelta(days=90)).isoformat()
_C = list(csv.reader(open(V("closes.csv")))); FIY = {t: float(_C[-1][i]) for i, t in enumerate(_C[0]) if i and i < len(_C[-1]) and _C[-1][i]}
KH = [r for r in csv.DictReader(open(V("kurum_hisse.csv"))) if r["tarih"] >= sinir and r["tur"] != "cikarim"]
cikti, OZ = [], {h: {"ilk5": [], "kac": [], "puan": []} for h in H}
# KR10: her kurum hareketinin kurumun kendi sektör ve makro görüşüne uyumu (boş alanlar doldurulur)
GK = {}
for g in G: GK.setdefault(g["kurum"], []).append(g)
_tum = list(csv.DictReader(open(V("kurum_hisse.csv")))); _deg = 0
for r in _tum:
    if r["makro_uyum"] and r["sektor_uyum"]: continue
    gs = GK.get(r["kurum"], []); sek = H.get(r["hisse"], {}).get("sektor", "")
    art = any(sek in g["sektor_artir"] for g in gs); az = any(sek in g["sektor_azalt"] for g in gs)
    y = r["yon"]
    r["sektor_uyum"] = ("evet" if (art and y == "+") or (az and y == "-") else "hayir" if (art and y == "-" and "sell" in r["not_sonra"].lower()) or (az and y == "+") else "kismen" if (art or az) else "kurum sektöre görüş vermedi")
    sp = [f(g["sp_hedef"]) for g in gs if f(g["sp_hedef"])]; iyim = (sum(sp) / len(sp) / SPOT - 1 > UZ) if sp else None
    r["makro_uyum"] = ("veri yok" if iyim is None else "evet" if (iyim and y == "+") or ((not iyim) and y == "-") else "kismen" if y == "0" else "hayir")
    _deg += 1
if _deg:
    with open(V("kurum_hisse.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(_tum[0]), lineterminator="\n"); w.writeheader(); w.writerows(_tum)
    print(f"KR10: {_deg} hareketin uyumu işaretlendi")
# KR11-1 tema kanıtı: kurumun tema sözcükleri → havuz hisseleri (+1,5) ya da kaçınılanlar (−1,5); harita 27_KURUM §4, Enes onayıyla genişler
TEMA = {"hiper ölçekli": ["META", "AMZN"], "darboğaz": ["COHR", "VRT", "NVT", "SITM", "CIEN"], "kullanıcı": ["PLTR", "NET", "CRWD", "TEM", "META"],
        "şebeke": ["VRT", "NVT", "BE"], "siber": ["CRWD", "NET"], "savunma": ["AXON"], "sağlık": ["TEM"], "altyapı": ["VRT", "NVT", "COHR"],
        "yarı iletken": ["AVGO", "SITM", "MU", "CRDO", "ALAB"], "kalite": ["META", "AVGO", "AXON", "AMZN"], "bilanço": ["META", "AMZN", "AXON", "MELI"],
        "fiyatlama gücü": ["AVGO", "COHR", "SITM"], "tüketici": ["MELI", "AMZN"], "yazılım": ["PLTR", "NET", "CRWD"], "değer": ["MELI", "AXON", "NVT"]}
KACIN = {"neocloud": ["NBIS", "DOCN"], "spekülatif": ["NBIS", "DOCN"], "borçlu": ["NBIS", "DOCN", "PENG", "VICR"]}
for g in G:
    ad = f"{g['kurum']} ({g['birim']})" if g["birim"] else g["kurum"]
    art, az = set(filter(None, g["sektor_artir"].split(";"))), set(filter(None, g["sektor_azalt"].split(";")))
    spy = ((f(g["sp_hedef"]) / SPOT - 1) if f(g["sp_hedef"]) else UZ) - UZ  # göreli: uzlaşıdan sapma
    dfaiz = (f(g["us10y"]) - US10) * 100 if f(g["us10y"]) else 0.0
    mak = {h: f(x["b_spy"]) * spy + f(x["b_faiz10y_bp"]) * dfaiz for h, x in H.items()}; MK = yuzde(mak)
    puan = {}
    for h, x in H.items():
        sk = 7.5 if x["sektor"] in art else 2.5 if x["sektor"] in az else 5.0
        metin = (g["tema"] + " " + g["senaryo_notu"]).lower()
        sk += sum(1.5 for k, v in TEMA.items() if k in metin and h in v) - sum(1.5 for k, v in KACIN.items() if (k in metin or k in g["sektor_azalt"].lower()) and h in v)
        sk = max(0.0, min(10.0, sk))
        hk = sorted([r for r in KH if r["kurum"] == g["kurum"] and r["hisse"] == h], key=lambda r: r["tarih"])
        if hk:
            # KR11-3 hisse kanıtı: son not seviyesi (+1/0/−1) + son hedefin bugünkü fiyata göre getirisi + 90 günlük değişim yönü (KR18: değişim önemli)
            son = hk[-1]; nt = (son["not_sonra"] or "").lower()
            sev = 1 if any(k in nt for k in ("buy", "overweight", "outperform", "positive")) else -1 if any(k in nt for k in ("sell", "underweight", "underperform", "reduce")) else 0
            hed = next((f(r["hedef_sonra"]) for r in reversed(hk) if f(r["hedef_sonra"])), None)
            yuk = (hed / FIY[h] - 1) if hed and FIY.get(h) else 0.0
            y = sum(1 if r["yon"] == "+" else -1 if r["yon"] == "-" else 0 for r in hk)
            hs = max(0.0, min(10.0, 5 + 1.5 * sev + 6 * max(min(yuk, 0.6), -0.4) + 0.75 * max(min(y, 2), -2)))
            p = 0.35 * hs + 0.45 * sk + 0.20 * MK[h]
        else: p = 0.70 * sk + 0.30 * MK[h]
        if not g.get("tutarlilik", "tutarlı").startswith("tutarlı"): p = 5 + 0.5 * (p - 5)  # KR9
        puan[h] = p
    s = sorted(puan, key=lambda h: -puan[h])
    for h in H: OZ[h]["puan"].append(puan[h])
    for h in s[:5]: OZ[h]["ilk5"].append(ad)
    for h in s[-3:]: OZ[h]["kac"].append(ad)
    print(f"{ad:32s} ilk 5: {', '.join(s[:5])} · kaçınma: {', '.join(s[-3:])}" + ("" if g.get("tutarlilik", "").startswith("tutarlı") else " · ÇELİŞKİ (yarım)"))
print("\nHARMAN (kurum uyumu 0-10 = 0,5 × ort. çıkarım + 0,5 × (ilk-5 oranı − kaçınma oranı) ölçekli) · bizim puan · rakip güveni · grup (KR16)")
N = len(G)
with open(V("kurum_secim.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n"); w.writerow(["tarih", "hisse", "ilk5_sayi", "kacinma_sayi", "ort_cikarim", "kurum_uyumu", "bizim_puan", "rakip_guveni", "grup"])
    for h in sorted(H, key=lambda h: -(sum(OZ[h]["puan"]) / N)):
        o = OZ[h]; ort = sum(o["puan"]) / N; net = (len(o["ilk5"]) - len(o["kac"])) / N
        ku = 0.5 * ort + 0.5 * (5 + 5 * net); bp = f(H[h]["uyum_0_10"]); rg = f(H[h]["enes_guveni"])
        grup = "1 uzlaşı çekirdeği" if ku >= 5.5 and bp >= 6 else "2 kurumlar seviyor, biz düşük" if ku >= 5.5 else "3 rakipler seviyor, kurumlar temkinli" if rg >= 7 and ku < 5 else "4 kimse sevmiyor" if ku < 4.5 and bp < 4.5 else "—"
        w.writerow([date.today().isoformat(), h, len(o["ilk5"]), len(o["kac"]), round(ort, 2), round(ku, 2), bp, rg, grup])
        print(f"  {h:5s} uyum {ku:4.1f} · ilk5 {len(o['ilk5']):2d} · kaçınma {len(o['kac']):2d} · bizim {bp:.1f} · rakip {rg:.1f} · {grup}")
