#!/usr/bin/env python3
"""Kural 165: görüşme alıntı kartı (Enes 02.12 örneği). Kişi fotoğrafı yok (151-C f): şirket logosu.
python3 alinti_kart.py <T> <out> '<ad>' '<unvan>' '<tarih>' '<kırmızı kısım>' ['<siyah devam>']"""
import sys, textwrap, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import kart6
def ciz(t, out, ad, unvan, tarih, kirmizi, siyah=''):
    fig = plt.figure(figsize=(12.8, 7.2), dpi=100); fig.patch.set_facecolor('#FFFFFF')
    import logo_orj
    im, tur = logo_orj.al(t)
    if im is not None and logo_orj.zemin(im) == '#111111':
        from matplotlib.patches import FancyBboxPatch
        fig.patches.append(FancyBboxPatch((0.05, 0.70), 0.16, 0.24, boxstyle='round,pad=0,rounding_size=0.02', transform=fig.transFigure, facecolor='#111111', edgecolor='none', zorder=-5))
        kart6._orj_ciz(fig, t, 0.13, 0.82, 0.13, 0.17, ad_goster=False)
    else:
        kart6._orj_ciz(fig, t, 0.13, 0.82, 0.18, 0.22, ad_goster=False)
    fig.text(0.25, 0.86, ad, fontsize=30, fontweight='bold', color='#111111', va='center')
    fig.text(0.25, 0.78, f"{unvan} · {kart6.ADLAR.get(t, t)}", fontsize=19, color='#666666', va='center')
    fig.text(0.95, 0.86, tarih, fontsize=17, color='#888888', ha='right', va='center')
    fig.add_artist(plt.Line2D([0.05, 0.95], [0.69, 0.69], color='#E5E5E5', lw=1.5))
    toplam = len(kirmizi) + len(siyah)
    gen, fs = (44, 36) if toplam < 160 else (52, 31) if toplam < 260 else (62, 25)
    sat_k = textwrap.wrap('“' + kirmizi + ('' if siyah else '”'), gen)
    sat_s = textwrap.wrap(siyah + '”', gen) if siyah else []
    y = 0.61; ad_y = fs / 100 * 0.29
    for s in sat_k:
        fig.text(0.06, y, s, fontsize=fs, color='#E5533D', va='top', fontweight='bold'); y -= ad_y
    for s in sat_s:
        fig.text(0.06, y, s, fontsize=fs, color='#222222', va='top'); y -= ad_y
    fig.savefig(out, facecolor='#FFFFFF'); plt.close(fig)
if __name__ == '__main__':
    a = sys.argv[1:]; ciz(a[0], a[1], a[2], a[3], a[4], a[5], a[6] if len(a) > 6 else '')
