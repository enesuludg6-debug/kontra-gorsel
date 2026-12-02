#!/usr/bin/env python3
"""KURAL 175 (Enes 03.12 00:25, Snowflake|Microsoft örneği 'bu tasarım daha iyi'): ortaklık/anlaşma görseli.
Zemin ilk şirketin MARKA RENGİ (düz), logolar BEYAZ tek renk yan yana, arada ince beyaz dikey çizgi,
köşelerde ince açık çapraz çizgi deseni + kesik köşeli çerçeve. Başka yazı yok, 16:9.
python3 invest/kart_marka.py SNOW MSFT g/out.jpg [#29B5E8]"""
import os, sys, json, numpy as np
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
W, H = 1280, 720

def _renk(t):
    try: return json.load(open(os.path.join(D, "logo_hq", "renk.json")))[t.upper()]["renk"]
    except Exception: return "#2B2B2B"

def _beyaz(t):
    import logo_orj, logo_hq
    im, _ = logo_orj.al(t)
    if im is not None:
        a = np.array(im.convert("RGBA")).astype(float)
        if a[..., 3].min() < 250:            # şeffaf zeminli: alfa maskesi -> beyaz
            al = a[..., 3]
        else:                                 # opak: zeminden farklı pikselleri maske yap
            bg = a[0, 0, :3]; al = (np.abs(a[..., :3] - bg).sum(-1) > 60) * 255.0
        o = np.zeros(a.shape, np.uint8); o[..., :3] = 255; o[..., 3] = al.astype(np.uint8)
        return Image.fromarray(o)
    x, _, _ = logo_hq.al(t)
    return x.convert("RGBA") if x is not None else None

def ciz(ts, out, renk=None):
    renk = renk or _renk(ts[0]); im = Image.new("RGB", (W, H), renk); d = ImageDraw.Draw(im)
    acik = tuple(int(int(renk[i:i + 2], 16) * 0.65 + 255 * 0.35) for i in (1, 3, 5))
    for k in range(6):                        # köşe çapraz çizgileri
        o = 40 + k * 22
        d.line([(0, o + 120), (o + 120, 0)], fill=acik, width=3)
        d.line([(W, H - o - 120), (W - o - 120, H)], fill=acik, width=3)
    c = 70; d.line([(c, 0), (0, c)], fill=acik, width=3)   # kesik köşe çerçeve izi
    d.line([(W - c, H), (W, H - c)], fill=acik, width=3)
    L = [_beyaz(t) for t in ts]; n = len(L); bw = (W - 160) // n
    for i, lg in enumerate(L):
        if lg is None: continue
        bb = lg.getbbox(); lg = lg.crop(bb) if bb else lg
        s = min((bw - 120) / lg.width, 150 / lg.height); lg = lg.resize((int(lg.width * s), int(lg.height * s)))
        cx = 80 + bw * i + bw // 2; im.paste(lg, (cx - lg.width // 2, H // 2 - lg.height // 2), lg)
        if i < n - 1: x = 80 + bw * (i + 1); d.line([(x, H // 2 - 90), (x, H // 2 + 90)], fill="white", width=3)
    im.save(out, quality=95); return out

if __name__ == "__main__":
    a = sys.argv[1:]; r = a[-1] if a[-1].startswith("#") else None; a = a[:-1] if r else a
    print(ciz(a[:-1], a[-1], r))
