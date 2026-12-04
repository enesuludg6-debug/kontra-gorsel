#!/usr/bin/env python3
"""Logo bandı + grafik (gorsel.md 4.2: sert hareket, bilanço tepkisi, tek şirket analizi).
Üstte beyaz bantta şirketin renkli logosu, altta koyu dikey grafik; toplam 1080x1350.
python3 invest/logo_bant.py MSTR --ay 3 [--seviye "301.68:Etiket"] [--ema 20,50] --out g/x.jpg"""
import argparse, os, tempfile
from PIL import Image
import tv_grafik, gorsel_coklu
W, H, BH = 1080, 1350, 300
a = argparse.ArgumentParser(); a.add_argument("t"); a.add_argument("--ay", type=float, default=3)
a.add_argument("--seviye", action="append", default=[]); a.add_argument("--ema", default=""); a.add_argument("--out", required=True)
x = a.parse_args()
sv = [(float(s.split(":", 1)[0]), s.split(":", 1)[1] if ":" in s else "") for s in x.seviye]
g = tv_grafik.ciz(x.t, x.ay, seviyeler=sv, emalar=[int(e) for e in x.ema.split(",") if e], out=tempfile.mktemp(suffix=".jpg"), w=W, h=H - BH, fs=22)
L = Image.open(gorsel_coklu.yol(x.t)).convert("RGBA"); L = L.crop(L.getbbox())
s = min(W * .55 / L.width, BH * .62 / L.height); L = L.resize((int(L.width * s), int(L.height * s)), Image.LANCZOS)
c = Image.new("RGB", (W, H), "white"); c.paste(L, ((W - L.width) // 2, (BH - L.height) // 2), L)
c.paste(Image.open(g).convert("RGB").resize((W, H - BH)), (0, BH)); os.remove(g)
c.save(x.out, quality=94); print(x.out)
