#!/usr/bin/env python3
"""Kural 144: Unusual Whales formatlarının dönüşümü. `oner` -> en uzun süredir kullanılmayan 3 format; `kaydet <KOD>` -> tweet atılınca."""
import sys, os, json, datetime as dt
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt_veri", "uw_format.json")
K = ["KARANLIK","GEX","TIDE","MAXPAIN","BILANCO-BEKLENTI","ICERIDEN","ACIGA","SEZON","ANALIST","OI","SEKTOR-ETF","TAHMIN",
     "INTERVAL","0DTE","MULTI","SICAK","LIT","GREEK","IV","PC","HARITA","KORELASYON","TEMEL","KURUM","GECMIS-BILANCO","PERFORMANS","VADELI","NETAKIS","OI-TEYIT","BILANCO-KART","AKIS-KARNE",
     "ALARM","IKINCI-GORUS","KONTRAT","NETFLOW","GUN-OZET","SEKTOR-AKIS","FISKAL","DELTA","EXPOSURE","FDA","EKONOMI","TARAMA","ZINCIR","HESAP","ACIGA"]
d = json.load(open(F)) if os.path.exists(F) else {}
if sys.argv[1:2] == ["kaydet"]:
    d[sys.argv[2].upper()] = str(dt.date.today()); json.dump(d, open(F, "w"), indent=1); print("kaydedildi", sys.argv[2])
else:
    s = sorted(K, key=lambda k: d.get(k, "2000-01-01"))
    print("ÖNERİ (en uzun süredir kullanılmayan):", ", ".join(f"{k} ({d.get(k,'hiç')})" for k in s[:3]))
    eski = [k for k in K if (dt.date.today() - dt.date.fromisoformat(d.get(k, "2000-01-01"))).days > 14]
    print(f"14 günü aşan format: {len(eski)}/{len(K)}")
