#!/usr/bin/env python3
"""Kural 148-4 HİKÂYE ZİNCİRİ: bir fikrin her devamı bir öncekini ALINTILAR (orijinal -> OI teyidi -> bilanço -> karne).
  python3 invest/hikaye.py ekle <hikaye_id> <buffer_id> [x_id] "<özet>"   -> zincire halka ekler (x_id yoksa sonra get_post ile doldur)
  python3 invest/hikaye.py son <hikaye_id>                                -> alıntılanacak son halka (x_id); metin sonuna https://x.com/i/status/<x_id> (148-4-C; retweet metadata YASAK)
  python3 invest/hikaye.py liste                                           -> açık hikâyeler
Hikâye id örneği: MU-1100C-2711, BE-SPACEX, NDX-DIP."""
import sys, json, os, datetime as dt
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt_veri", "hikaye.json")
H = json.load(open(P)) if os.path.exists(P) else {}; a = sys.argv[1:]
if a[0] == "ekle":
    x = a[3] if len(a) > 4 else ""; oz = a[-1]
    H.setdefault(a[1], []).append({"t": dt.datetime.now().strftime("%Y-%m-%d %H:%M"), "buffer": a[2], "x": x, "oz": oz}); json.dump(H, open(P, "w"), ensure_ascii=False, indent=1); print("eklendi", a[1], len(H[a[1]]))
elif a[0] == "son":
    h = H.get(a[1], []); print(h[-1] if h else "YOK")
else:
    for k, v in H.items(): print(k, len(v), "halka | son:", v[-1]["t"], v[-1]["oz"][:60])
