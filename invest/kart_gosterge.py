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
    from matplotlib.patches import Shadow
    fig = plt.figure(figsize=(12.8, 6.8), dpi=100); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(-1.22, 1.22); ax.set_ylim(-0.2, 1.1); ax.axis("off")
    fig.patch.set_facecolor("white"); ax.set_aspect("equal")
    ax.add_patch(FancyBboxPatch((-1.17, -0.15), 2.34, 1.21, boxstyle="round,pad=0,rounding_size=0.07", fc="white", ec="#E4E4E4", lw=2.5))
    a = lambda x: 180 - x * 1.8
    R1, R0 = 1.0, 0.64            # bant dış/iç yarıçap
    dil = [(0, 25, "AŞIRI\nKORKU"), (25, 45, "KORKU"), (45, 55, "NÖTR"), (55, 75, "AÇGÖZLÜLÜK"), (75, 100, "AŞIRI\nAÇGÖZLÜLÜK")]
    for lo, hi, ad in dil:
        aktif = lo <= v < hi or (v >= 100 and hi == 100)
        # açık gri bant + dış kenarda daha açık şerit (derinlik)
        ax.add_patch(Wedge((0, 0), R1, a(hi) + 0.8, a(lo) - 0.8, width=R1 - R0, fc="#FBD9CC" if aktif else "#F1F1F1",
                           ec="#C8691E" if aktif else "none", lw=2.2, zorder=2))
        if not aktif: ax.add_patch(Wedge((0, 0), R1, a(hi) + 0.8, a(lo) - 0.8, width=0.05, fc="#F7F7F7", ec="none", zorder=3))
        orta = (a(lo) + a(hi)) / 2; m = math.radians(orta); r = (R1 + R0) / 2 + 0.02
        fs = 17 if "\n" not in ad else 15
        ax.text(r * math.cos(m), r * math.sin(m), ad, rotation=orta - 90, ha="center", va="center", fontsize=fs, fontweight="bold",
                color="#3A3A3A", linespacing=0.95, zorder=4, family="DejaVu Sans Condensed" if False else None)
    # iç ölçek halkası: her 5 birimde nokta, 0-25-50-75-100 rakam
    rr = 0.55
    for k in range(0, 101, 5):
        m = math.radians(a(k))
        if k % 25 == 0:
            ax.text(rr * math.cos(m), rr * math.sin(m) + (0.0 if 0 < k < 100 else 0.0), str(k), ha="center", va="center", fontsize=17, color="#4A4A4A", zorder=4)
        else:
            ax.plot(rr * math.cos(m), rr * math.sin(m), "o", ms=3.2, color="#8A8A8A", zorder=4)
    # iç beyaz disk (çok hafif gri halka)
    ax.add_patch(Wedge((0, 0), 0.47, 0, 180, fc="#FCFCFC", ec="none", zorder=1))
    # ibre: merkezden kalın, uca doğru incelen siyah
    m = math.radians(a(v)); L = 0.74; w = 0.028
    px, py = -math.sin(m), math.cos(m)
    ucx, ucy = L * math.cos(m), L * math.sin(m)
    ax.fill([w * px, ucx + 0.35 * w * px, ucx - 0.35 * w * px, -w * px], [w * py, ucy + 0.35 * w * py, ucy - 0.35 * w * py, -w * py], color="#111", zorder=6)
    ax.add_patch(Circle((ucx, ucy), 0.35 * w, color="#111", zorder=6))
    # merkez: gölgeli beyaz daire + büyük sayı
    for i_, al in enumerate([0.05, 0.035, 0.02]):
        ax.add_patch(Circle((0, -0.005), 0.165 + 0.012 * (i_ + 1), fc="#000", alpha=al, ec="none", zorder=6.5))
    ax.add_patch(Circle((0, 0), 0.165, fc="white", ec="none", zorder=7))
    ax.text(0, -0.005, f"{round(v)}", ha="center", va="center", fontsize=54, fontweight="bold", color="#111", zorder=8)
    fig.savefig(out, dpi=100, facecolor="white"); plt.close(fig)
if __name__ == "__main__": ciz(float(sys.argv[1]), sys.argv[2]); print("gösterge:", sys.argv[2])
