#!/usr/bin/env python3
"""Kural 168: vadelilerin ANLIK görüntüsü. Önce Claude in Chrome ile gerçek ekran görüntüsü (gorevler/_ORTAK.md 168);
Chrome yoksa bu script: Yahoo canlı vadeli verisiyle (ES NQ YM RTY, seans içi 5 dk) ekran görüntüsü görünümlü panel.
python3 vadeli_panel.py <out.jpg>  -> panel + stdout'a rakamlar (tweetteki rakamlar bunlarla aynı olmalı)"""
import sys, json, urllib.request, datetime as dt, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
V = [('ES=F', 'S&P 500'), ('NQ=F', 'Nasdaq 100'), ('YM=F', 'Dow Jones'), ('RTY=F', 'Russell 2000')]
def al(t):
    u = f'https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1d&interval=1m&includePrePost=true'
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20))['chart']['result'][0]
    m = r['meta']; c = [x for x in r['indicators']['quote'][0]['close'] if x]
    tsl = [t for t, x in zip(r['timestamp'], r['indicators']['quote'][0]['close']) if x]
    return c[-1], m['chartPreviousClose'], c[::5] if len(c) > 80 else c, tsl[-1]
def tr(v, n=2): return f"{v:,.{n}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
def ciz(out):
    BG, INK, MUT, UP, DN, LN = '#0E1117', '#E6E8EB', '#8B93A1', '#21C17A', '#F0524A', '#222833'
    fig = plt.figure(figsize=(12.8, 7.2), dpi=100); fig.patch.set_facecolor(BG)
    veri = [(ad, *al(t)) for t, ad in V]; ts = max(v[4] for v in veri)
    saat = dt.datetime.fromtimestamp(ts, dt.timezone(dt.timedelta(hours=3)))
    fig.text(0.05, 0.92, 'ABD VADELİLERİ', fontsize=24, fontweight='bold', color=INK, va='center')
    fig.text(0.95, 0.92, saat.strftime('%d.%m.%Y  %H:%M TSİ'), fontsize=17, color=MUT, ha='right', va='center', family='DejaVu Sans Mono')
    for i, h in enumerate(['Endeks', 'Son', 'Değişim', '%', 'Gün içi']):
        fig.text([0.05, 0.46, 0.61, 0.75, 0.80][i], 0.82, h.upper(), fontsize=13, color=MUT, va='center', ha='left' if i in (0, 4) else 'right')
    satirlar = []
    for k, (ad, p, o, c, _) in enumerate(veri):
        y = 0.70 - k * 0.16; ch = p - o; pc = ch / o * 100; rk = UP if ch >= 0 else DN
        fig.add_artist(plt.Line2D([0.05, 0.95], [y + 0.08, y + 0.08], color=LN, lw=1))
        fig.text(0.05, y, ad, fontsize=24, fontweight='bold', color=INK, va='center')
        fig.text(0.46, y, tr(p), fontsize=26, color=INK, va='center', ha='right', family='DejaVu Sans Mono')
        fig.text(0.61, y, ('+' if ch >= 0 else '') + tr(ch), fontsize=24, color=rk, va='center', ha='right', family='DejaVu Sans Mono')
        fig.text(0.75, y, ('+' if pc >= 0 else '') + tr(pc) + '%', fontsize=24, color=rk, va='center', ha='right', fontweight='bold', family='DejaVu Sans Mono')
        ax = fig.add_axes([0.79, y - 0.055, 0.16, 0.11]); ax.axis('off'); ax.set_facecolor(BG)
        ax.plot(c, color=rk, lw=2.2); ax.axhline(o, color=MUT, lw=0.8, ls=':'); ax.set_xlim(0, max(len(c) - 1, 1)); lo, hi = min(min(c), o), max(max(c), o); ax.set_ylim(lo - (hi - lo) * 0.1, hi + (hi - lo) * 0.1)
        satirlar.append(f"{ad}: {tr(p)} ({'+' if pc >= 0 else ''}{tr(pc)}%)")
    fig.savefig(out, facecolor=BG, pil_kwargs={'quality': 95}); plt.close(fig)
    print(saat.strftime('%H:%M TSİ')); print('\n'.join(satirlar))
if __name__ == '__main__': ciz(sys.argv[1])
