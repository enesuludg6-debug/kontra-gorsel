#!/usr/bin/env python3
"""VİRAL BENZER (Enes 09.12 11:40): son X taramasında takipçiye göre en çok etkileşim alan tweetleri sıralar.
Ek kredi harcamaz: x_api/tarama_son.json (tara.py çıktısı) + x_api/hesap_ozet.json (takipçi) kullanır.
Puan = beğeni / takipçi * 1000 (asıl ölçü) ve görüntülenme / takipçi (yayılma).
Kullanım: python3 invest/viral_bul.py [adet=5]   (invest klasöründen ya da repo kökünden)"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
tw = json.load(open(os.path.join(D, "x_api", "tarama_son.json")))
tak = {r[0].lower(): r[1] for r in json.load(open(os.path.join(D, "x_api", "hesap_ozet.json"))) if r and r[1]}
n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
satir = []
for t in tw:
    f = tak.get(t.get("hesap", "").lower())
    if not f or f < 1000:
        continue
    satir.append((t.get("begeni", 0) / f * 1000, t.get("gor", 0) / f, f, t))
satir.sort(key=lambda x: -x[0])
if not satir:
    print("VİRAL: takipçisi bilinen tweet yok (önce tara.py)"); sys.exit(0)
for b, g, f, t in satir[:n]:
    m = " ".join(t.get("metin", "").split())[:240]
    print(f"{b:6.1f} beğeni/1000 takipçi | gör/takipçi {g:.2f} | @{t['hesap']} {f} takipçi | {t.get('begeni',0)} beğeni {t.get('gor',0)} gör | yaş {t.get('yas_s')} s | id {t['id']}\n   {m}")
