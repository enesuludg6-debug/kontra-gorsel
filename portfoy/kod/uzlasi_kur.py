"""Kurum uzlaşı çerçevesi (27_KURUM §7, Enes 17.12 11:23: "bizim ne düşündüğümüz önemli değil; kurumların ortak noktası").
Kullanım: python3 kod/uzlasi_kur.py [--yaz]
1. Uzlaşı makro: kurumların büyüme, Fed, 10 yıllık ve S&P hedeflerinin medyanı + ortak temalar.
2. Uzlaşı sektörleri: her sektör için (artır − azalt) sayısı; uzlaşı makrosuyla uyumu sektör duyarlılıklarından ölçülür.
   Uyumsuzsa sektör listede kalır ama "(makroyla uyumsuz: neden)" notu alır.
3. Uzlaşı hisseleri: uzlaşı sektörlerinin içinde kurum uyumu (kurum.py) en yüksek hisseler.
--yaz: veri/uzlasi.json (S&P), veri/uzlasi_cerceve.json, veri/senaryo_matrisi.csv (kurum senaryolarından) yazılır."""
import csv, json, os, sys, statistics as st
from datetime import date
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); V = lambda f: os.path.join(K, "veri", f)
def f(x):
    try: return float(str(x).split("-")[0]) if x not in ("", None) else None
    except ValueError: return None
G = list(csv.DictReader(open(V("kurum_gorus.csv"))))
# her kurum bir oy: aynı kurumun birimleri sektör sayımında ayrı, makro medyanında tek (KR23)
kurum_tek = {}
for g in G: kurum_tek.setdefault(g["kurum"], []).append(g)
def med(alan):
    v = [f(g[alan]) for g in G if f(g[alan]) is not None]; return (st.median(v), len(v)) if v else (None, 0)
SPOT, US10 = 6974.0, 4.90
sp, n_sp = med("sp_hedef"); bu, n_bu = med("buyume_abd"); us, n_us = med("us10y")
fed = [g["fed_son"] for g in G if g["fed_son"]]
MAK = {"sp_hedef_medyan": sp, "sp_getiri_12ay": round(sp / SPOT - 1, 3) if sp else None, "n_sp": n_sp, "buyume_abd_medyan": bu, "n_buyume": n_bu,
       "us10y_medyan": us, "us10y_degisim_bp": round((us - US10) * 100) if us else None, "n_10y": n_us, "fed_gorusleri": fed}
TEMA = {}
for g in G:
    for k in ["AI", "kullanıcı", "darboğaz", "hiper ölçekli", "kalite", "çeşitlendir", "seçici", "şebeke", "savunma", "sağlık", "tahvil", "finansman"]:
        if k.lower() in (g["tema"] + " " + g["senaryo_notu"]).lower(): TEMA[k] = TEMA.get(k, 0) + 1
# sektörler
SEK = {}
for g in G:
    for s in filter(None, g["sektor_artir"].split(";")): SEK.setdefault(s, [0, 0, []])[0] += 1; SEK[s][2].append(g["kurum"])
    for s in filter(None, g["sektor_azalt"].split(";")): SEK.setdefault(s, [0, 0, []])[1] += 1
DUY = {r["sektor"]: r for r in csv.DictReader(open(V("sektor_duyarlilik.csv")))}
spy = MAK["sp_getiri_12ay"] or 0.17; dfa = MAK["us10y_degisim_bp"] or 0
bek = {s: float(r["spy"]) * spy + float(r["faiz10y_bp"]) * dfa for s, r in DUY.items()}
md = st.median(bek.values()) if bek else 0
CER = []
for s in sorted(set(SEK) | set(DUY), key=lambda s: -((SEK.get(s, [0, 0])[0]) - (SEK.get(s, [0, 0])[1]))):
    a, z, kim = SEK.get(s, [0, 0, []]); net = a - z
    uy = None
    if s in DUY:
        r = DUY[s]; e = bek[s]
        neden = []
        if float(r["faiz10y_bp"]) < -0.0005 and dfa > 0: neden.append("faize duyarlı, uzlaşı faiz artışı görüyor")
        if float(r["hy_bp"]) < -0.0003: neden.append("kredi primine duyarlı")
        uy = "uyumlu" if e >= md or not neden else "uyumsuz: " + ", ".join(neden)
        if e < md and not neden: uy = "uyumlu (beklenen getiri medyan altı ama mekanizma çelişkisi yok)"
    CER.append({"sektor": s, "artir": a, "azalt": z, "net": net, "kurumlar": sorted(set(kim)), "makro_uyum": uy or "duyarlılık yok"})
# hisseler
KS = {r["hisse"]: r for r in csv.DictReader(open(V("kurum_secim.csv")))} if os.path.exists(V("kurum_secim.csv")) else {}
HS = {x["hisse"]: x["sektor"] for x in csv.DictReader(open(V("makro_uyum_hisse.csv"))) if x["etiket"] == "havuz" and x["uyum_0_10"] and x["hisse"] not in ("HPSA", "DATA")}
uz_sek = [c["sektor"] for c in CER if c["net"] >= 2]
HIS = sorted([(float(KS[h]["kurum_uyumu"]), h, s) for h, s in HS.items() if s in uz_sek and h in KS], reverse=True)
print(f"UZLAŞI MAKRO · S&P medyan {sp:.0f} ({n_sp} kurum, 12 ay {spy*100:+.0f}%) · ABD büyüme {bu} ({n_bu}) · 10y {us} ({n_us}; {dfa:+d} bp) · Fed: {'; '.join(fed)}")
print("Ortak temalar: " + ", ".join(f"{k} {v}" for k, v in sorted(TEMA.items(), key=lambda z: -z[1])))
print("\nUZLAŞI SEKTÖRLERİ (artır − azalt; makro uyumu)")
for c in CER: print(f"  {c['net']:+d}  {c['sektor']:36s} ({c['artir']} artır / {c['azalt']} azalt) · {c['makro_uyum']}")
print("\nUZLAŞI HİSSELERİ (net ≥2 sektörler içinde, kurum uyumu)")
for u, h, s in HIS: print(f"  {h:5s} {u:4.1f} · {s}")
if "--yaz" in sys.argv:
    json.dump({"tarih": date.today().isoformat(), "makro": MAK, "tema": TEMA, "sektorler": CER, "hisseler": [{"hisse": h, "kurum_uyumu": u, "sektor": s} for u, h, s in HIS]},
              open(V("uzlasi_cerceve.json"), "w"), ensure_ascii=False, indent=1)
    uz = json.load(open(V("uzlasi.json"))); uz.update({"spy_12ay": round(spy, 3), "tarih": date.today().isoformat(), "kaynak": f"kurum_gorus.csv medyanı ({n_sp} kurum)"}); json.dump(uz, open(V("uzlasi.json"), "w"), ensure_ascii=False, indent=1)
    print("yazıldı: uzlasi_cerceve.json, uzlasi.json")
