#!/usr/bin/env python3
"""KURAL 141-E UZUN VADE POTANSİYEL PUANI (Enes 01.12 10:37: "uzun vade portföy için en potansiyel verenleri bul").
Veri: alt_veri/uzun_vade_veri.json (Bigdata.com company_tearsheet: analyst_estimates 8 çeyrek gelir/EPS/net kâr, analyst_ratings hedef+dağılım, short_interest ORTEX)
      + alt_veri/evren_tarama.json (Yahoo: fiyat, 200g, 52h tepe, 5g) + UW akıllı para notu (uw 0-5: uzun vadeli call akışı, seans içi karanlık havuz birikimi).
Puan 100: Büyüme 25 (2. yıl gelir büyümesi) + Değerleme 20 (2. yıl F/K ÷ büyüme = PEG) + Kârlılık 10 (2. yıl net marj) + Analist 15 (hedef potansiyeli + al oranı)
          + Akıllı para 15 (açığa satış seviyesi ve 1 aylık yönü + UW) + Uzun vade teknik 10 + Tema 5. Açığa satış >%15: -3. Birleşme hedefi listeye alınmaz.
  python3 invest/uzun_vade.py        -> sıralı tablo + alt_veri/uzun_vade_sira.json"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(D, "alt_veri", "uzun_vade_veri.json")))
E = {r["t"]: r for r in json.load(open(os.path.join(D, "alt_veri", "evren_tarama.json")))["liste"]}
def b(x, esik):  # basamak
    for e, p in esik:
        if x >= e: return p
    return esik[-1][1] if False else 0
if sys.argv[1:2] == ["yenile"]:  # kural 147-7
    import datetime as _dt
    port = ["DOCN","RKLB","SITM","CBRS","VRT","NBIS","TSLA","COHR"]; bug = _dt.date.today()
    eski = [t for t in V if isinstance(V[t], dict) and (bug - _dt.date.fromisoformat(V[t].get("g", "2000-01-01"))).days >= 2 and t not in port]
    print("BUGÜN YENİLE (portföy her gün):", " ".join(port)); print("2 GÜNÜ DOLAN:", " ".join(eski) or "-"); sys.exit()
if sys.argv[1:2] == ["eksik"]:
    import evren
    ev = evren.tum(); var = [t for t in V if isinstance(V[t], dict)]
    yok = [t for t in ev if t not in var]
    eski = sorted(var, key=lambda t: V[t].get("g", V["tarih"]))
    print("VERİSİ YOK (sıradaki 10):", " ".join(yok[:10]), f"| toplam eksik {len(yok)}/{len(ev)}")
    print("EN ESKİ VERİ:", " ".join(eski[:5])); sys.exit()
out = []
for t, d in V.items():
    if not isinstance(d, dict) or t not in E: continue
    e = E[t]; f = e["f"]
    y1, y2 = sum(d["rev"][:4]), sum(d["rev"][4:8]); g = (y2 / y1 - 1) * 100
    eps2 = sum(d["eps"][4:8]); pe2 = f / eps2 if eps2 > 0 else None
    peg = pe2 / g if pe2 and g > 0 else None
    m2 = sum(d["ni"][4:8]) / y2 * 100
    up = (d["hedef"] / f - 1) * 100; alo = d["al"] / max(1, d["al"] + d["tut"] + d["sat"]) * 100
    P = {}
    P["büyüme"] = b(g, [(60, 25), (40, 21), (25, 16), (15, 10), (5, 5), (-99, 2)])
    P["değerleme"] = 0 if peg is None else (20 if peg <= .5 else 16 if peg <= 1 else 12 if peg <= 1.5 else 7 if peg <= 2.5 else 3 if peg <= 4 else 0)
    P["kârlılık"] = 10 if m2 >= 30 else 7 if m2 >= 15 else 4 if m2 >= 5 else 2 if m2 > 0 else 0
    P["analist"] = (10 if up >= 40 else 8 if up >= 25 else 5 if up >= 10 else 2 if up >= 0 else 0) + (5 if alo >= 80 else 3 if alo >= 65 else 1)
    # Kural 141-F: akıllı para = açığa satış 0-5 + UW opsiyon/akış detayı 0-10 (uw_detay yoksa eski uw 0-5 notu x2)
    ud = d.get("uw_detay")
    uwp = min(10, sum(ud.values())) if ud else d.get("uw", 2) * 2
    P["akıllı para"] = (3 if d["si"] < 3 else 2 if d["si"] < 8 else 0) + (2 if d["si1a"] <= -5 else 1 if d["si1a"] <= 5 else 0) + uwp
    # Kural 141-G: teknik puan X'teki TA hesaplarından ("xta" 0-10, kaynak "xta_kaynak"); yoksa geçici olarak fiyat konumu (raporda "X TA yok" yazılır)
    P["teknik"] = d["xta"] if "xta" in d else (5 if f > e["m200"] else 0) + (3 if -40 <= e["tepe"] <= -10 or e["tepe"] > -10 else 0) + (2 if e["g5"] > 0 else 0)
    P["tema"] = d["tema"]
    top = sum(P.values()) - (3 if d["si"] > 15 else 0)
    out.append({"t": t, "puan": top, "p": P, "f": f, "büyüme%": round(g, 1), "F/K2": round(pe2, 1) if pe2 else None, "PEG": round(peg, 2) if peg else None,
                "marj2%": round(m2, 1), "hedef%": round(up, 1), "al%": round(alo), "si%": d["si"], "si1a%": d["si1a"]})
out.sort(key=lambda x: -x["puan"])
json.dump({"tarih": V["tarih"], "liste": out}, open(os.path.join(D, "alt_veri", "uzun_vade_sira.json"), "w"), ensure_ascii=False, indent=1)
print("UZUN VADE POTANSİYEL (100) | büyüme=2. yıl gelir artışı, F/K2=2 yıl sonrası kâra göre, PEG=F/K2/büyüme, hedef=analist ort. potansiyel")
for i, x in enumerate(out, 1):
    print(f"{i:2}. {x['t']:5} {x['puan']:3} | büyüme %{x['büyüme%']:>5} F/K2 {str(x['F/K2']):>6} PEG {str(x['PEG']):>5} marj %{x['marj2%']:>5} hedef %{x['hedef%']:>6} al %{x['al%']:>3} açığa %{x['si%']} ({x['si1a%']:+}) | {x['p']}")
