#!/usr/bin/env python3
"""kart5 — GRAFİK AĞIRLIKLI kart (Enes 01.12 15:00: 'görsellerimizi hiç beğenmiyorum' -> seçim: grafik ağırlıklı).
Düzen (1080x1350): üst şerit logo + $T + son fiyat/günlük %, YÖN etiketi (kural 149), en çok 2 satır başlık,
kartın yarısından fazlası GERÇEK fiyat grafiği (Yahoo günlük, mum ya da çizgi) + 200g ort. + en çok 2 seviye,
altta 3 kutu (kilit rakamlar), alt şerit kaynak + imza. Tek yazı ailesi (Inter Display / Inter / JetBrains Mono).
Kullanım:
  import kart5 as K5
  K5.grafik("MU", "Büyük para 2027'ye yükseliş oynuyor", "yukari", seviyeler=[(779,"200g ort. · geri alınırsa tez hızlanır")],
            kutular=[("CALL AKIŞI","16 Mn$","Kas 2027 · 1.100$"),...], kaynak="Unusual Whales · Yahoo", out="g/x.jpg", ay=6)
Kartta yazan her rakam tweet metniyle aynı olmalı (kural 136-B)."""
import os, json, urllib.request, datetime as dt
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
for f in os.listdir(os.path.join(D, "fonts")):
    if f.endswith(".ttf"): fm.fontManager.addfont(os.path.join(D, "fonts", f))
for f in ("InterDisplay-Bold.otf", "InterDisplay-SemiBold.otf", "InterDisplay-Medium.otf", "Inter-Regular.otf", "Inter-Medium.otf", "Inter-SemiBold.otf"):
    p = "/usr/share/fonts/opentype/inter/" + f
    if os.path.exists(p): fm.fontManager.addfont(p)
H, B, M = "Inter Display", "Inter", "JetBrains Mono"
BG = "#0B0E14"; PANEL = "#121722"; INK = "#F2F4F8"; MUTED = "#8A93A6"; HAIR = "#222A38"
UP = "#2FD38A"; DOWN = "#FF5A5F"; NEU = "#F5B942"; ACC = "#5B9BFF"
YON = {"yukari": ("YÜKSELİŞ TARAFINDAYIM", UP), "asagi": ("TEMKİNLİYİM", DOWN), "bekle": ("BEKLİYORUM", NEU)}
AY = ["", "Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]

def _tr(v, ond=None):
    if ond is None: ond = 0 if abs(v) >= 1000 else 2
    s = f"{v:,.{ond}f}"; return s.replace(",", "X").replace(".", ",").replace("X", ".")

def veri(t, ay=6):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=2y&interval=1d"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15))["chart"]["result"][0]
    q = r["indicators"]["quote"][0]; ts = r["timestamp"]
    rows = [(dt.datetime.utcfromtimestamp(a).date(), o, h, l, c, v or 0) for a, o, h, l, c, v in zip(ts, q["open"], q["high"], q["low"], q["close"], q["volume"]) if c and o and h and l]
    c = np.array([x[4] for x in rows]); ma200 = np.array([c[max(0, i - 199):i + 1].mean() if i >= 199 else np.nan for i in range(len(c))])
    n = int(ay * 21); rows = rows[-n:]; ma200 = ma200[-n:]
    son = rows[-1][4]
    return rows, ma200, son, (rows[-1][4] / rows[-2][4] - 1) * 100

def grafik(t, baslik, yon, seviyeler=(), kutular=(), kaynak="Yahoo Finance", out=None, ay=6, ad="", tarih=None, mum=True):
    rows, ma, son, gun = veri(t, ay)
    tarih = tarih or dt.date.today()
    fig = plt.figure(figsize=(10.8, 13.5), dpi=100); fig.patch.set_facecolor(BG)
    bg = fig.add_axes([0, 0, 1, 1], zorder=-5); bg.axis("off"); bg.set_xlim(0, 1); bg.set_ylim(0, 1)
    # üst şerit: logo + ticker + fiyat
    lp = os.path.join(D, "logo", f"{t}.png")
    if os.path.exists(lp):
        lg = fig.add_axes([0.056, 0.895, 0.074, 0.059]); lg.imshow(Image.open(lp)); lg.axis("off")
    x0 = 0.15 if os.path.exists(lp) else 0.056
    fig.text(x0, 0.933, f"${t}", font=H, fontweight="bold", fontsize=34, color=INK, va="center")
    fig.text(x0, 0.905, (ad or "").upper() + ("  ·  " if ad else "") + f"{tarih.day} {AY[tarih.month].upper()} {tarih.year}", font=M, fontsize=13, color=MUTED, va="center")
    renk_g = UP if gun >= 0 else DOWN
    fig.text(0.944, 0.935, f"{_tr(son)}$", font=H, fontweight="bold", fontsize=34, color=INK, ha="right", va="center")
    fig.text(0.944, 0.905, f"{'+' if gun >= 0 else ''}{_tr(gun, 1)}% son seans", font=M, fontsize=14, color=renk_g, ha="right", va="center")
    # yön etiketi + başlık
    yt, yr = YON[yon]
    w = 0.0115 * len(yt) + 0.05
    bg.add_patch(FancyBboxPatch((0.056, 0.832), w, 0.034, boxstyle="round,pad=0,rounding_size=0.012", fc=yr, ec="none", alpha=0.16))
    bg.add_patch(Rectangle((0.056, 0.832), 0.006, 0.034, fc=yr, ec="none"))
    fig.text(0.075, 0.849, yt, font=M, fontweight="bold", fontsize=15, color=yr, va="center")
    fig.text(0.056, 0.808, baslik, font=H, fontweight="bold", fontsize=46, color=INK, va="top", wrap=True, linespacing=1.08)
    # grafik
    ax = fig.add_axes([0.056, 0.30, 0.79, 0.40]); ax.set_facecolor("none")
    x = np.arange(len(rows)); o = np.array([r[1] for r in rows]); h = np.array([r[2] for r in rows]); l = np.array([r[3] for r in rows]); c = np.array([r[4] for r in rows])
    if mum:
        up = c >= o
        ax.vlines(x, l, h, color=np.where(up, UP, DOWN), lw=1.1, alpha=0.9)
        ax.bar(x, np.maximum(np.abs(c - o), (h.max() - l.min()) * 0.002), bottom=np.minimum(o, c), width=0.62, color=np.where(up, UP, DOWN), edgecolor="none")
    else:
        ax.plot(x, c, color=ACC, lw=2.6); ax.fill_between(x, c, c.min() * 0.97, color=ACC, alpha=0.10)
    lo, hi = min(l.min(), *(s for s, _ in seviyeler) if seviyeler else [l.min()]), max(h.max(), *(s for s, _ in seviyeler) if seviyeler else [h.max()])
    pad = (hi - lo) * 0.08; ax.set_ylim(lo - (hi - lo) * 0.22, hi + pad)
    if np.isfinite(ma).any():
        mm = np.where(ma >= lo - (hi - lo) * 0.02, ma, np.nan); ax.plot(x, mm, color=NEU, lw=2.0, ls=(0, (5, 3)), alpha=0.9); ax.set_xlim(-1, len(x) + 2)
    for s, etk in seviyeler:
        ax.axhline(s, color=INK, lw=1.0, alpha=0.35, ls=(0, (2, 3)))
        ax.text(1, s, f" {_tr(s)}$", transform=ax.get_yaxis_transform(), font=M, fontsize=13, color=INK, va="center", ha="left", clip_on=False)
        ax.text(len(x) - 1, s + (hi - lo) * 0.018, etk, font=B, fontsize=13, color=INK, va="bottom", ha="right",
                bbox=dict(boxstyle="round,pad=0.35", fc=BG, ec=HAIR, lw=1))
    ax.scatter([x[-1]], [c[-1]], s=90, color=INK, zorder=5, edgecolor=BG, linewidth=2)
    ax.text(1, c[-1], f" {_tr(c[-1])}$", transform=ax.get_yaxis_transform(), font=M, fontweight="bold", fontsize=13, color=BG, va="center", ha="left",
            bbox=dict(boxstyle="round,pad=0.25", fc=INK, ec="none"), clip_on=False)
    ax.text(0.5, 0.52, t, transform=ax.transAxes, font=H, fontweight="bold", fontsize=120, color=INK, alpha=0.04, ha="center", va="center", zorder=0)
    vol = np.array([r[5] for r in rows], float)
    if vol.max() > 0:
        av = ax.inset_axes([0, 0, 1, 0.16], sharex=ax); av.set_facecolor("none")
        av.bar(x, vol, width=0.62, color=np.where(c >= o, UP, DOWN), alpha=0.28); av.set_ylim(0, vol.max() * 1.1); av.axis("off")
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.tick_params(colors=MUTED, length=0, labelsize=12)
    idx = [i for i in range(1, len(rows)) if rows[i][0].month != rows[i - 1][0].month]
    ax.set_xticks(idx); ax.set_xticklabels([AY[rows[i][0].month] for i in idx], font=M, fontsize=12, color=MUTED)
    ax.grid(axis="y", color=HAIR, lw=0.8); ax.yaxis.tick_right(); yt = [v for v in np.linspace(lo, hi, 5) if all(abs(v - z) > (hi - lo) * 0.07 for z in [c[-1]] + [s for s, _ in seviyeler])]; ax.set_yticks(yt); ax.set_yticklabels([_tr(v, 0) for v in yt], font=M, fontsize=12, color=MUTED)
    if np.isfinite(ma).any(): fig.text(0.944, 0.268, "— — 200 günlük ortalama", font=M, fontsize=12, color=NEU, ha="right")
    # kutular
    k = list(kutular)[:3]
    if k:
        gw = (0.888 - 0.024 * (len(k) - 1)) / len(k)
        for i, (ust, deger, alt) in enumerate(k):
            xx = 0.056 + i * (gw + 0.024)
            bg.add_patch(FancyBboxPatch((xx, 0.105), gw, 0.135, boxstyle="round,pad=0,rounding_size=0.014", fc=PANEL, ec=HAIR, lw=1))
            fig.text(xx + 0.022, 0.214, ust, font=M, fontsize=12, color=MUTED, va="center")
            fig.text(xx + 0.022, 0.168, deger, font=H, fontweight="bold", fontsize=36, color=INK, va="center")
            fig.text(xx + 0.022, 0.126, alt, font=B, fontsize=13, color=MUTED, va="center")
    bg.plot([0.056, 0.944], [0.072, 0.072], color=HAIR, lw=1)
    fig.text(0.056, 0.045, f"KAYNAK  {kaynak.upper()}", font=M, fontsize=12, color=MUTED, va="center")
    fig.text(0.944, 0.045, "Enes Uludağ", font=H, fontweight="bold", fontsize=20, color=INK, ha="right", va="center")
    out = out or os.path.join(D, "g", f"{tarih:%Y%m%d}_{t.lower()}_grafik.jpg")
    fig.savefig(out, dpi=100, facecolor=BG, pil_kwargs={"quality": 93}); plt.close(fig); return out

if __name__ == "__main__":
    import sys
    print(grafik(sys.argv[1] if len(sys.argv) > 1 else "MU", "Büyük para 2027'ye yükseliş oynuyor", "yukari",
                 seviyeler=[(779, "200g ort. · geri alınırsa tez hızlanır")],
                 kutular=[("CALL AKIŞI", "16 Mn$", "Kasım 2027 · 1.100$"), ("YILLIK KÂR KATI", "~4,5x", "kâr beklentisi x4"), ("BİLANÇO", "17 Ara", "beklenti 38$ / çeyrek")],
                 kaynak="Unusual Whales · Yahoo", ad="Micron", out="/tmp/k5_mu.jpg"))

def tablo(baslik, yon, sutunlar, satirlar, kaynak, out, ust="", vurgula=(), alt_not="", tarih=None, etiket=None):
    """Bilanço/kıyas tablosu (kart5 çizgisi). satirlar: [(ticker, [değer...], renk_kodu None|'up'|'down')]. vurgula: ticker listesi."""
    tarih = tarih or dt.date.today()
    fig = plt.figure(figsize=(10.8, 13.5), dpi=100); fig.patch.set_facecolor(BG)
    bg = fig.add_axes([0, 0, 1, 1], zorder=-5); bg.axis("off"); bg.set_xlim(0, 1); bg.set_ylim(0, 1)
    fig.text(0.056, 0.935, ust.upper(), font=M, fontsize=14, color=MUTED, va="center")
    fig.text(0.944, 0.935, f"{tarih.day} {AY[tarih.month].upper()} {tarih.year}", font=M, fontsize=14, color=MUTED, ha="right", va="center")
    yt, yr = YON[yon]; yt = etiket or yt; w = 0.0115 * len(yt) + 0.05
    logolu = all(os.path.exists(os.path.join(D, "logo", f"{r[0]}.png")) for r in satirlar)
    bg.add_patch(FancyBboxPatch((0.056, 0.872), w, 0.034, boxstyle="round,pad=0,rounding_size=0.012", fc=yr, ec="none", alpha=0.16))
    bg.add_patch(Rectangle((0.056, 0.872), 0.006, 0.034, fc=yr, ec="none"))
    fig.text(0.075, 0.889, yt, font=M, fontsize=15, color=yr, va="center")
    fig.text(0.056, 0.848, baslik, font=H, fontweight="bold", fontsize=46, color=INK, va="top", linespacing=1.08)
    top = 0.70; xs = [0.20] + [0.20 + (0.744 / (len(sutunlar))) * (i + 1) for i in range(len(sutunlar))]
    for i, s in enumerate(sutunlar):
        fig.text(xs[i + 1], top, s.upper(), font=M, fontsize=12, color=MUTED, ha="right", va="center")
    bg.plot([0.056, 0.944], [top - 0.02, top - 0.02], color=HAIR, lw=1)
    rh = min(0.085, 0.50 / max(1, len(satirlar)))
    for j, (t, vals, rk) in enumerate(satirlar):
        y = top - 0.02 - rh * (j + 0.5)
        if t in vurgula: bg.add_patch(FancyBboxPatch((0.045, y - rh * 0.45), 0.91, rh * 0.9, boxstyle="round,pad=0,rounding_size=0.012", fc=PANEL, ec=yr, lw=1.4))
        lp = os.path.join(D, "logo", f"{t}.png")
        if logolu:
            la = fig.add_axes([0.066, y - 0.022, 0.044, 0.044 * 0.8]); la.imshow(Image.open(lp)); la.axis("off")
        fig.text(0.122 if logolu else 0.07, y, f"${t}", font=H, fontweight="bold", fontsize=26, color=INK, va="center")
        for i, v in enumerate(vals):
            c = INK
            if i == len(vals) - 1 and rk: c = UP if rk == "up" else DOWN
            fig.text(xs[i + 1], y, v, font=H, fontweight="bold" if i == len(vals) - 1 else "medium", fontsize=26, color=c, ha="right", va="center")
        bg.plot([0.056, 0.944], [y - rh / 2, y - rh / 2], color=HAIR, lw=0.8)
    if alt_not: fig.text(0.056, 0.115, alt_not, font=B, fontsize=17, color=MUTED, va="center", wrap=True)
    bg.plot([0.056, 0.944], [0.072, 0.072], color=HAIR, lw=1)
    fig.text(0.056, 0.045, f"KAYNAK  {kaynak.upper()}", font=M, fontsize=12, color=MUTED, va="center")
    fig.text(0.944, 0.045, "Enes Uludağ", font=H, fontweight="bold", fontsize=20, color=INK, ha="right", va="center")
    fig.savefig(out, dpi=100, facecolor=BG, pil_kwargs={"quality": 93}); plt.close(fig); return out
