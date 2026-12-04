#!/usr/bin/env python3
"""Günün önemli olayları SABİT görseli (Enes 04.12 22:25 'günün önemli olaylarına özel sabit bir görsel olsun').
Her gün aynı tasarım, yalnız tarih değişir. python3 gorsel_olaylar.py [YYYY-AA-GG] [cikti.jpg]"""
import os, sys, datetime as dt
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, Circle
D = os.path.dirname(os.path.abspath(__file__))
for f in os.listdir(os.path.join(D, "fonts")):
    if f.endswith(".ttf"): fm.fontManager.addfont(os.path.join(D, "fonts", f))
SERIF, MONO = "Instrument Serif", "JetBrains Mono"
AY = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
GUN = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]


def ciz(tarih=None, out=None):
    t = dt.date.fromisoformat(tarih) if tarih else dt.date.today()
    out = out or os.path.join(D, "g", f"olaylar_{t:%Y%m%d}.jpg")
    BG, INK, MUT, ACC = "#111111", "#FFFFFF", "#8C8C8C", "#FFFFFF"
    fig = plt.figure(figsize=(12, 6.75), dpi=100); fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1200); ax.set_ylim(0, 675); ax.axis("off")
    # saat çizgisi: seans saatleri (TSİ) ince bir zaman şeridi
    y0 = 140
    ax.plot([80, 1120], [y0, y0], color="#333333", lw=2)
    for h, x in [("09:00", 80), ("12:00", 340), ("15:00", 600), ("17:30", 825), ("24:00", 1120)]:
        ax.add_patch(Circle((x, y0), 6, color=INK if h == "17:30" else "#444444"))
        ax.text(x, y0 - 34, h, color=MUT, fontsize=13, family=MONO, ha="center")
    ax.text(825, y0 + 22, "ABD açılış", color=INK, fontsize=12, family=MONO, ha="center")
    ax.text(80, 560, "Günün", color=INK, fontsize=92, family=SERIF, va="baseline")
    ax.text(80, 445, "önemli olayları", color=INK, fontsize=92, family=SERIF, style="italic", va="baseline")
    ax.text(80, 330, f"{t.day} {AY[t.month - 1]} {t.year}  ·  {GUN[t.weekday()]}  ·  saatler TSİ", color=MUT, fontsize=17, family=MONO)
    ax.add_patch(Rectangle((82, 385), 70, 3, color="#555555"))
    ax.text(1120, 40, "@eufinans", color=MUT, fontsize=14, family=MONO, ha="right")
    fig.savefig(out, dpi=100, facecolor=BG, pil_kwargs={"quality": 95}); plt.close(fig); return out


if __name__ == "__main__":
    print(ciz(sys.argv[1] if len(sys.argv) > 1 else None, sys.argv[2] if len(sys.argv) > 2 else None))
