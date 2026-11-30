#!/usr/bin/env python3
"""GÜN DURUMU (30.11, Anthropic 'yapılandırılmış ilerleme dosyası, JSON'): her tur İLK bunu okur.
  python3 invest/durum.py            -> alt_veri/gun_durumu.json'u yeniden kur ve kısa özet bas
  python3 invest/durum.py hata "<metin>"   -> açık hata ekle   |  python3 invest/durum.py kapat <n>  -> hatayı kapat
Kaynak: performans_veri.csv (bugünkü sistem tweetleri, ileri zamanlı), DONGU.md değil."""
import csv, json, os, sys, datetime as dt
from zoneinfo import ZoneInfo
D = os.path.dirname(os.path.abspath(__file__)); TZ = ZoneInfo("Europe/Istanbul"); F = os.path.join(D, "alt_veri", "gun_durumu.json")
n = dt.datetime.now(TZ); gb = (n - dt.timedelta(hours=2)).date()
eski = json.load(open(F)) if os.path.exists(F) else {}
a = sys.argv[1:]
if a and a[0] == "hata": eski.setdefault("acik_hatalar", []).append({"t": n.strftime("%d.%m %H:%M"), "hata": a[1]})
if a and a[0] == "kapat": eski.get("acik_hatalar", []).pop(int(a[1]))
T = []
for r in csv.DictReader(open(os.path.join(D, "performans_veri.csv"), encoding="utf-8")):
    if r.get("kaynak") == "enes": continue
    try: t = dt.datetime.strptime(f"{r['tarih']} {r['saat'][:5]}", "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
    except Exception: continue
    if (t - dt.timedelta(hours=2)).date() == gb: T.append({"saat": r["saat"][:5], "tur": r["tur"], "konu": (r.get("konu") or "")[:70], "duzen": r.get("duzen", ""), "durum": "atıldı" if t <= n else "zamanlı"})
d = {"gun": str(gb), "guncelleme": n.strftime("%d.%m %H:%M"), "sistem_tweet": len([x for x in T if x["durum"] == "atıldı"]),
     "zamanli": [x for x in T if x["durum"] == "zamanlı"], "bugun": T, "turler": sorted({x["tur"] for x in T}),
     "duzenler_son5": [x["duzen"] for x in T][-5:], "acik_hatalar": eski.get("acik_hatalar", [])}
os.makedirs(os.path.dirname(F), exist_ok=True); json.dump(d, open(F, "w"), ensure_ascii=False, indent=1)
print(f"GÜN {d['gun']}: {d['sistem_tweet']} atıldı, {len(d['zamanli'])} zamanlı | türler {','.join(d['turler'])} | son 5 düzen {d['duzenler_son5']}")
for x in T[-6:]: print(f"  {x['saat']} {x['tur']:10} {x['duzen']:10} {x['durum']:7} {x['konu'][:55]}")
for i, h in enumerate(d["acik_hatalar"]): print(f"  AÇIK HATA {i}: {h['t']} {h['hata']}")
