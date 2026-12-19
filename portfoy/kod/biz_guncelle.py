#!/usr/bin/env python3
"""Enes'in güncel portföyünü yarışa (rakip_portfoyler.json BIZ anlıkları) ve gercek_agirliklar.csv'ye yazar.
Kullanım: python3 portfoy/kod/biz_guncelle.py <YYYY-MM-DD> "<kaynak>" AVGO=10.09 SITM=10.40 ...   (aynı tarih varsa üzerine yazar)
Tweet tarafının portfoy_rapor.py'si görseli ürettiğinde bunu çağırır (Enes 19.12 13:11)."""
import json, os, sys, datetime as D
V = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "veri")
gun, kaynak = sys.argv[1], sys.argv[2]
W = {a.split("=")[0].upper(): round(float(a.split("=")[1]), 2) for a in sys.argv[3:]}
assert abs(sum(W.values()) - 100) < 0.5, f"toplam {sum(W.values())}"
p = os.path.join(V, "rakip_portfoyler.json"); d = json.load(open(p, encoding="utf-8"))
b = d["portfoyler"]["BIZ"]; b["anliklar"] = [x for x in b["anliklar"] if x["tarih"] != gun] + [{"tarih": gun, "kaynak": kaynak, "nakit_dahil": "NAKIT" in W, "agirlik": W}]
b["anliklar"].sort(key=lambda x: x["tarih"]); json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ga = os.path.join(V, "gercek_agirliklar.csv"); L = open(ga, encoding="utf-8").read().splitlines()
L = [l for l in L if not l.startswith(gun + ",")]; saat = D.datetime.now().strftime("%H:%M")
L += [f"{gun},{saat},{t},,,,{v:.2f},," for t, v in W.items()]
open(ga, "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"BIZ güncellendi: {gun}, {len(W)} hisse")
