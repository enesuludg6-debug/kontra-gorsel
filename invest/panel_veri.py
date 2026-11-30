#!/usr/bin/env python3
"""PANEL VERİSİ (30.11): Enes'in telefon paneli için 3 JSON dosyası -> alt_veri/panel/. Sabah kontrolü her gün çalıştırır ve panele yükler.
gunluk.json: son 14 günün günlük sistem tweet sayısı ve medyan görüntülenme | bugun.json: bugünkü tweetler | deneyler.json: ölçümü bekleyen değişiklikler"""
import csv, json, os, statistics as st, datetime as dt
from collections import defaultdict
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, "alt_veri", "panel"); os.makedirs(O, exist_ok=True)
R = [r for r in csv.DictReader(open(os.path.join(D, "performans_veri.csv"), encoding="utf-8")) if r.get("kaynak") != "enes"]
bugun = dt.date.today(); ilk = bugun - dt.timedelta(days=13)
g = defaultdict(list); n = defaultdict(int)
for r in R:
    try: d = dt.date.fromisoformat(r["tarih"])
    except Exception: continue
    if d < ilk: continue
    n[d] += 1
    try: v = float(r.get("gorunt") or 0)
    except ValueError: v = 0
    if v > 0: g[d].append(v)
gunluk = [{"tarih": str(ilk + dt.timedelta(days=i)), "tweet": n[ilk + dt.timedelta(days=i)],
           "medyan_goruntulenme": round(st.median(g[ilk + dt.timedelta(days=i)])) if g[ilk + dt.timedelta(days=i)] else None} for i in range(14)]
bug = [{"saat": r["saat"][:5], "tur": r["tur"].replace("*", ""), "konu": (r.get("konu") or "")[:80], "gorsel": r.get("duzen") or "", "goruntulenme": int(float(r["gorunt"])) if r.get("gorunt") else None}
       for r in R if r["tarih"] == str(bugun)]
bug.sort(key=lambda x: x["saat"])
G = json.load(open(os.path.join(D, "alt_veri", "gelistirme_defteri.json"))) if os.path.exists(os.path.join(D, "alt_veri", "gelistirme_defteri.json")) else []
den = [{"id": x.get("id"), "degisiklik": x.get("ad"), "olcut": x.get("olcut"), "beklenen": x.get("beklenen"), "olcum_gunu": x.get("olcum") or x.get("olcum_tarihi") or x.get("tarih"), "sonuc": x.get("sonuc") or "bekliyor"} for x in G][-25:]
for ad, v in (("gunluk", gunluk), ("bugun", bug), ("deneyler", den)): json.dump(v, open(os.path.join(O, ad + ".json"), "w"), ensure_ascii=False)
print("panel verisi:", len(gunluk), "gün,", len(bug), "bugün,", len(den), "deney"); print(json.dumps(den[:1], ensure_ascii=False)[:300])
