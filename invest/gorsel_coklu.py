#!/usr/bin/env python3
"""Çoklu hisse / ortaklık görseli (Enes 04.12 22:28 onay): bütün logolar TEK renk, zemin TEK renk, aralarında ince çizgi.
Varsayılan siyah zemin + beyaz logolar (--beyaz: beyaz zemin + siyah logolar).
python3 gorsel_coklu.py AMD META OPENAI [--beyaz] --out g/x.jpg"""
import os, sys, argparse
import numpy as np
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))


def yol(t):
    for k in ("logo_orj", "logo_hq"):
        p = os.path.join(D, k, f"{t.upper()}.png")
        if os.path.exists(p): return p
    raise SystemExit(f"LOGO YOK: {t} (logo_orj/logo_hq). Yazıyla logo çizilmez; logoyu bul ya da Enes'ten iste.")


def siluet(p, renk):
    a = np.array(Image.open(p).convert("RGBA"))
    if (a[..., 3] < 250).mean() < 0.05:  # opak logo: beyaz arka planı at
        a[..., 3] = np.where(a[..., :3].mean(-1) > 235, 0, 255)
    im = Image.fromarray(a); im = im.crop(im.getbbox()); a = np.array(im)
    a[..., 0], a[..., 1], a[..., 2] = renk
    return Image.fromarray(a)


def ciz(tl, out, beyaz=False, W=1200, H=675):
    bg, fg = ((255, 255, 255), (17, 17, 17)) if beyaz else ((17, 17, 17), (255, 255, 255))
    L = [siluet(yol(t), fg) for t in tl]; n = len(L); gap = 90
    maxw = (W - 160 - gap * (n - 1)) / n; maxh = H * (0.30 if n > 2 else 0.36)
    L = [l.resize((int(l.width * min(maxw / l.width, maxh / l.height)), int(l.height * min(maxw / l.width, maxh / l.height))), Image.LANCZOS) for l in L]
    c = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(c); x = (W - (sum(l.width for l in L) + gap * (n - 1))) // 2
    ara = tuple(int(v * 0.5 + b * 0.5) for v, b in zip(fg, bg))
    for i, l in enumerate(L):
        c.paste(l, (x, (H - l.height) // 2), l); x += l.width
        if i < n - 1: d.line([(x + gap // 2, H * 0.36), (x + gap // 2, H * 0.64)], fill=ara, width=2); x += gap
    c.save(out, quality=95); return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("t", nargs="+"); a.add_argument("--beyaz", action="store_true"); a.add_argument("--out", required=True)
    x = a.parse_args(); print(ciz(x.t, x.out, x.beyaz))
