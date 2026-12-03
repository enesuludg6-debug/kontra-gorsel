#!/usr/bin/env python3
"""KURAL 181 (Enes 03.12 11:07): Korku-Açgözlülük görseli = yarım daire gösterge (ibre), çizgi grafik değil.
Açık zemin, 5 dilim (AŞIRI KORKU 0-25, KORKU 25-45, NÖTR 45-55, AÇGÖZLÜLÜK 55-75, AŞIRI AÇGÖZLÜLÜK 75-100),
değerin dilimi turuncu-pembe vurgulu, siyah ibre, ortada büyük sayı, 0/25/50/75/100 ölçek. Başka yazı yok.
Kullanım: python3 invest/kart_gosterge.py 32.4 g/out.jpg"""
import sys, math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, FancyBboxPatch
def ciz(v, out):
    fig = plt.figure(figsize=(12.8, 6.8), dpi=100); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(-1.25, 1.25); ax.set_ylim(-0.25, 1.13); ax.axis("off")
    fig.patch.set_facecolor("white")
    ax.add_patch(FancyBboxPatch((-1.2, -0.2), 2.4, 1.3, boxstyle="round,pad=0,rounding_size=0.06", fc="white", ec="#E6E6E6", lw=2))
    dil = [(0, 25, "AŞIRI\nKORKU"), (25, 45, "KORKU"), (45, 55, "NÖTR"), (55, 75, "AÇGÖZ-\nLÜLÜK"), (75, 100, "AŞIRI\nAÇGÖZLÜLÜK")]
    a = lambda x: 180 - x * 1.8
    for lo, hi, ad in dil:
        aktif = lo <= v < hi or (v == 100 and hi == 100)
        ax.add_patch(Wedge((0, 0), 1.0, a(hi) + 0.6, a(lo) - 0.6, width=0.36, fc="#FBDCD0" if aktif else "#F2F2F2", ec="#C7661F" if aktif else "white", lw=2 if aktif else 3))
        m = math.radians((a(lo) + a(hi)) / 2); r = 0.82
        ax.text(r * math.cos(m), r * math.sin(m), ad, rotation=(a(lo) + a(hi)) / 2 - 90, ha="center", va="center", fontsize=15, fontweight="bold", color="#444", linespacing=0.9)
    for k in range(0, 101, 5):
        m = math.radians(a(k)); r = 0.58
        if k % 25 == 0: ax.text(r * math.cos(m), r * math.sin(m), str(k), ha="center", va="center", fontsize=15, color="#555")
        else: ax.plot(0.6 * math.cos(m), 0.6 * math.sin(m), "o", ms=2.5, color="#999")
    m = math.radians(a(v)); ax.plot([0, 0.74 * math.cos(m)], [0, 0.74 * math.sin(m)], color="#111", lw=7, solid_capstyle="round")
    ax.add_patch(Circle((0, 0), 0.17, fc="white", ec="#EEE", lw=1, zorder=5))
    ax.text(0, -0.02, f"{round(v)}", ha="center", va="center", fontsize=52, fontweight="bold", color="#111", zorder=6)
    fig.savefig(out, dpi=100, facecolor="white"); plt.close(fig)
if __name__ == "__main__": ciz(float(sys.argv[1]), sys.argv[2]); print("gösterge:", sys.argv[2])
