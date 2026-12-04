#!/usr/bin/env python3
"""kart6 — ÖRNEK HESAPLARIN ÇİZGİSİ (Enes 01.12 15:14 ekran kaydı: Wall St Engine, Shay Boloor, Enrich Trades).
Gözlem: bu hesaplar tasarlanmış yazılı kart KULLANMIYOR. Görsel = (1) temiz, beyaz zeminli 'uygulama ekranı' fiyat grafiği
(şirket adı, büyük fiyat, yeşil/kırmızı değişim, çizgi grafik, dönem sekmeleri), (2) haberde şirket logoları yan yana karo,
(3) teknikte beyaz zeminli mum grafik + çizilmiş seviye/trend. Yorum ve yön METİNDE, görselde değil.
Kopya yok: kendi düzenimiz, başka uygulamanın adı/logosu yok.
  app_grafik("BE", aralik="1G"|"1H"|"1A"|"3A"|"6A"|"YB"|"1Y", out=...)
  logo_cift(["CBRS","NVDA"], out=...)
  mum_beyaz("CRWD", ay=6, seviyeler=[(..,"etiket")], trend=[(i0,y0,i1,y1)], out=...)"""
import os, json, urllib.request, datetime as dt
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
for f in ("Inter-Regular.otf", "Inter-Medium.otf", "Inter-SemiBold.otf", "Inter-Bold.otf", "InterDisplay-Bold.otf", "InterDisplay-SemiBold.otf"):
    p = "/usr/share/fonts/opentype/inter/" + f
    if os.path.exists(p): fm.fontManager.addfont(p)
F = "Inter"; FD = "Inter Display"
W = "#FFFFFF"; INK = "#111418"; MUT = "#6B7280"; HAIR = "#ECEEF1"; UP = "#0E9F6E"; DOWN = "#E02424"
ARAL = {"1G": ("1d", "5m"), "1H": ("5d", "30m"), "1A": ("1mo", "60m"), "3A": ("3mo", "1d"), "6A": ("6mo", "1d"), "YB": ("ytd", "1d"), "1Y": ("1y", "1d")}
ADLAR = {"NTSK": "Netskope", "CRDO": "Credo", "MDB": "MongoDB", "GTLB": "GitLab", "MU": "Micron Technology", "NVDA": "NVIDIA", "BE": "Bloom Energy", "CRWD": "CrowdStrike", "MRVL": "Marvell Technology", "OKTA": "Okta",
         "RKLB": "Rocket Lab", "NBIS": "Nebius", "CBRS": "Cerebras", "AVGO": "Broadcom", "AMD": "AMD", "TSLA": "Tesla", "GOOGL": "Alphabet"}

def _tr(v, n=2): return f"{v:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def _yahoo(t, rng, itv):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range={rng}&interval={itv}&includePrePost=false"
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15))["chart"]["result"][0]

def _kaydet_rakam(metinler):
    import time
    p = os.path.join(D, "alt_veri", "kart_rakam.json"); L = json.load(open(p)) if os.path.exists(p) else []
    L = [x for x in L if time.time() - x["t"] < 6 * 3600] + [{"t": time.time(), "metin": metinler}]; json.dump(L, open(p, "w"), ensure_ascii=False)

def _imza(fig, kaynak):
    pass  # kural 157: görselde veri kaynağı yazılmaz
    fig.text(0.94, 0.035, __import__("hesap").KULLANICI, font=F, fontweight="semibold", fontsize=13, color=MUT, ha="right", va="center")

def app_grafik(t, aralik="1G", out=None, ad=None, kaynak="Veri: Yahoo Finance"):
    rng, itv = ARAL[aralik]; r = _yahoo(t, rng, itv)
    c = np.array([x for x in r["indicators"]["quote"][0]["close"] if x is not None], float); m = r["meta"]
    son = m.get("regularMarketPrice", c[-1])
    ref = m.get("chartPreviousClose", c[0]) if aralik == "1G" else c[0]
    deg = son - ref; yz = deg / ref * 100; renk = UP if deg >= 0 else DOWN
    fig = plt.figure(figsize=(10.8, 10.8), dpi=100); fig.patch.set_facecolor(W)
    bg = fig.add_axes([0, 0, 1, 1], zorder=-5); bg.axis("off"); bg.set_xlim(0, 1); bg.set_ylim(0, 1)
    import logo_hq
    im, lr, lt = logo_hq.al(t); x0 = 0.06
    if im is not None:
        im = im.convert("RGBA")
        if lt == "svg":   # beyaz vektör logo -> marka rengine boya (beyaz zeminde görünsün)
            a = np.array(im); rgb = tuple(int(lr[i:i + 2], 16) for i in (1, 3, 5)) if lr.upper() != "#FFFFFF" else (17, 20, 24)
            a[..., 0], a[..., 1], a[..., 2] = rgb; im = Image.fromarray(a)
        a = np.array(im); op = a[a[..., 3] > 200][:, :3]
        acik = len(op) and (op.mean() / 255) > 0.82
        la = fig.add_axes([0.06, 0.885, 0.055, 0.055]); la.axis("off")
        if acik: la.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.2", fc="#111418", ec="none", transform=la.transAxes, zorder=0))
        la.imshow(im, interpolation="lanczos", extent=(0.08, 0.92, 0.08, 0.92) if acik else (0, 1, 0, 1), zorder=1); la.set_xlim(0, 1); la.set_ylim(0, 1); x0 = 0.13
    fig.text(x0, 0.912, ad or ADLAR.get(t, t), font=FD, fontweight="bold", fontsize=34, color=INK, va="center")
    fig.text(0.06, 0.835, "Fiyat", font=F, fontweight="semibold", fontsize=15, color=INK, va="center")
    bg.plot([0.06, 0.115], [0.818, 0.818], color=INK, lw=2.4)
    bg.plot([0.06, 0.94], [0.816, 0.816], color=HAIR, lw=1)
    pb = "" if t.startswith("^") else (" ¥" if t.endswith(".T") else " ₩" if t.endswith((".KS", ".KQ")) else " $")  # 04.12: yerel para birimi
    fig.text(0.06, 0.755, f"{_tr(son)}{pb}", font=FD, fontweight="bold", fontsize=56, color=INK, va="center")
    ok = "↗" if deg >= 0 else "↘"; ne = {"1G": "bugün", "1H": "1 hafta", "1A": "1 ay", "3A": "3 ay", "6A": "6 ay", "YB": "yıl başından beri", "1Y": "1 yıl"}[aralik]
    fig.text(0.06, 0.69, f"{ok} {'+' if deg >= 0 else ''}{_tr(deg)}{pb} ({'+' if deg >= 0 else ''}{_tr(yz)}%) {ne}", font=F, fontweight="semibold", fontsize=19, color=renk, va="center")
    ax = fig.add_axes([0.06, 0.20, 0.88, 0.44]); ax.set_facecolor(W)
    x = np.arange(len(c)); ax.plot(x, c, color=renk, lw=2.6)
    if aralik == "1G": ax.axhline(ref, color=MUT, lw=1.2, ls=(0, (2, 3)))
    lo, hi = min(c.min(), ref), max(c.max(), ref); p = (hi - lo) * 0.08; ax.set_ylim(lo - p, hi + p); ax.set_xlim(0, max(len(c) - 1, 1) if aralik != "1G" else 78)
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_xticks([]); ax.yaxis.tick_right(); ax.tick_params(length=0, labelsize=12, colors=MUT)
    yt = np.linspace(lo, hi, 4); ax.set_yticks(yt); ax.set_yticklabels([_tr(v, 0 if hi > 100 else 2) for v in yt], font=F)
    ax.grid(axis="y", color=HAIR, lw=1)
    sek = ["1G", "1H", "1A", "3A", "6A", "YB", "1Y"]
    for i, s in enumerate(sek):
        xx = 0.06 + i * 0.075
        if s == aralik: bg.add_patch(FancyBboxPatch((xx - 0.008, 0.115), 0.05, 0.035, boxstyle="round,pad=0,rounding_size=0.008", fc="#FDECEC" if deg < 0 else "#E6F6EF", ec="none"))
        fig.text(xx + 0.017, 0.1325, s, font=F, fontweight="semibold", fontsize=13, color=renk if s == aralik else MUT, ha="center", va="center")
    _imza(fig, kaynak); _kaydet_rakam([f"{_tr(son)}", f"{_tr(deg)}", f"{_tr(yz)}"])
    out = out or f"/tmp/k6_{t}_{aralik}.jpg"; fig.savefig(out, dpi=100, facecolor=W, pil_kwargs={"quality": 94}); plt.close(fig); return out

def _baskin(im):
    a = np.array(im.convert("RGBA")).reshape(-1, 4); a = a[a[:, 3] > 200][:, :3]
    if len(a) == 0: return (0.5, 0.5, 0.5)
    return tuple(np.median(a, axis=0) / 255)

def logo_cift(tl, out=None):
    """Resmi logolar yan yana karo (kural 151-C). SVG logo -> marka renginde zemin + beyaz logo; PNG logo -> açık zemin + renkli logo."""
    import logo_hq
    n = len(tl); fig = plt.figure(figsize=(12, 6.75), dpi=100); fig.patch.set_facecolor(W)
    g = 0.010; w = (1 - g * (n - 1)) / n
    for i, t in enumerate(tl):
        im, renk, tur = logo_hq.al(t)
        zemin = renk if tur == "svg" else "#F4F5F7"
        ax = fig.add_axes([i * (w + g), 0, w, 1]); ax.set_facecolor(zemin); ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values(): sp.set_visible(False)
        iw, ih = im.size; oran = ih / iw
        lw = w * (0.46 if tur == "svg" else 0.40); lh = lw * oran * 12 / 6.75
        if lh > 0.5: lh = 0.5; lw = lh / oran * 6.75 / 12
        li = fig.add_axes([i * (w + g) + (w - lw) / 2, (1 - lh) / 2, lw, lh]); li.imshow(im, interpolation="lanczos"); li.axis("off")
    out = out or f"/tmp/k6_logo_{'_'.join(tl)}.jpg"; fig.savefig(out, dpi=100, facecolor=W, pil_kwargs={"quality": 95}); plt.close(fig); return out

def mum_beyaz(t, ay=6, seviyeler=(), trend=(), out=None, kaynak="Veri: Yahoo Finance"):
    r = _yahoo(t, "2y", "1d"); q = r["indicators"]["quote"][0]
    rows = [(o, h, l, c, v or 0) for o, h, l, c, v in zip(q["open"], q["high"], q["low"], q["close"], q["volume"]) if None not in (o, h, l, c)][-int(ay * 21):]
    o, h, l, c, v = map(np.array, zip(*rows)); x = np.arange(len(c)); upm = c >= o
    fig = plt.figure(figsize=(10.8, 10.8), dpi=100); fig.patch.set_facecolor(W)
    ax = fig.add_axes([0.04, 0.10, 0.86, 0.80]); ax.set_facecolor(W)
    ax.vlines(x, l, h, color=np.where(upm, UP, DOWN), lw=1)
    ax.bar(x, np.maximum(abs(c - o), (h.max() - l.min()) * 0.002), bottom=np.minimum(o, c), width=0.65, color=np.where(upm, UP, DOWN))
    lo = min([l.min()] + [s for s, _ in seviyeler]); hi = max([h.max()] + [s for s, _ in seviyeler]); ax.set_ylim(lo - (hi - lo) * 0.22, hi + (hi - lo) * 0.05); ax.set_xlim(-1, len(x) + 4)
    for s, e in seviyeler:
        ax.axhline(s, color="#2563EB", lw=1.4); ax.text(2, s, f" {e}", color="#2563EB", font=F, fontsize=13, va="bottom", bbox=dict(fc=W, ec="none", pad=1.5, alpha=0.85))
    for i0, y0, i1, y1 in trend: ax.plot([i0, i1], [y0, y1], color="#7C3AED", lw=2)
    ax.text(0.01, 0.97, f"{ {'^NDX': 'Nasdaq 100', '^GSPC': 'S&P 500'}.get(t, t)} · Günlük", transform=ax.transAxes, font=F, fontweight="semibold", fontsize=18, color=INK, va="top")
    ax.yaxis.tick_right(); ax.tick_params(length=0, labelsize=12, colors=MUT); ax.set_xticks([])
    ax.grid(color=HAIR, lw=1)
    for s in ax.spines.values(): s.set_visible(False)
    ax.annotate(f"{_tr(c[-1])}", xy=(1, c[-1]), xycoords=("axes fraction", "data"), xytext=(4, 0), textcoords="offset points", font=F, fontweight="bold", fontsize=12, color=W, va="center",
                bbox=dict(boxstyle="square,pad=0.3", fc=UP if c[-1] >= c[-2] else DOWN, ec="none"))
    av = ax.inset_axes([0, 0, 1, 0.15], sharex=ax); av.bar(x, v, width=0.65, color=np.where(upm, UP, DOWN), alpha=0.3); av.axis("off")
    _imza(fig, kaynak)
    out = out or f"/tmp/k6_mum_{t}.jpg"; fig.savefig(out, dpi=100, facecolor=W, pil_kwargs={"quality": 94}); plt.close(fig); return out

if __name__ == "__main__":
    print(app_grafik("MU", "1A")); print(logo_cift(["CBRS", "NVDA"])); print(mum_beyaz("MU", 6, seviyeler=[(779, "200g ort. 779")]))

def iki_cizgi(baslik, s1, ad1, s2, ad2, out, kaynak="Veri: Yahoo Finance", birim2="%"):
    """İki gerçek seri, alt alta beyaz panel (kart6 çizgisi). s: [(tarih, değer)]. Başlık yalnız olgu (yorum metinde)."""
    fig = plt.figure(figsize=(10.8, 10.8), dpi=100); fig.patch.set_facecolor(W)
    fig.text(0.06, 0.93, baslik, font=FD, fontweight="bold", fontsize=30, color=INK, va="center")
    for k, (s, ad, y0, b) in enumerate([(s1, ad1, 0.53, ""), (s2, ad2, 0.12, birim2)]):
        ax = fig.add_axes([0.06, y0, 0.84, 0.30]); v = np.array([x[1] for x in s]); x = np.arange(len(v))
        ref = v[-22] if len(v) > 22 else v[0]; deg = (v[-1] / ref - 1) * 100
        renk = UP if deg >= 0 else DOWN; ax.plot(x, v, color=INK, lw=2.2); ax.plot(x[-22:], v[-22:], color=renk, lw=2.8)
        fig.text(0.06, y0 + 0.345, ad, font=F, fontweight="semibold", fontsize=17, color=INK, va="center")
        fig.text(0.90, y0 + 0.345, f"{_tr(v[-1], 2 if v[-1] < 100 else 0)}{b}   1 ayda {'+' if deg >= 0 else ''}{_tr(deg, 1)}%", font=F, fontweight="bold", fontsize=17, color=renk, ha="right", va="center")
        for sp in ax.spines.values(): sp.set_visible(False)
        ax.yaxis.tick_right(); ax.tick_params(length=0, labelsize=11, colors=MUT); ax.grid(axis="y", color=HAIR)
        idx = [i for i in range(1, len(s)) if s[i][0].month != s[i - 1][0].month]
        ax.set_xticks(idx); ax.set_xticklabels([["", "Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"][s[i][0].month] for i in idx], font=F, fontsize=11, color=MUT)
    _imza(fig, kaynak); fig.savefig(out, dpi=100, facecolor=W, pil_kwargs={"quality": 94}); plt.close(fig); return out

def logo_yan(tl, out, adlar=None, cizgi="#E5533D"):
    """Enes'in beğendiği ortaklık görseli (01.12 16:25, CrowdStrike | AWS örneği): koyu düz zemin, iki şirketin logosu
    yan yana, ortada ince dikey renkli çizgi, başka yazı yok. Logo: logo_hq/<T>_yazi.png (tam yazılı logo) varsa o;
    yoksa logo işareti + şirket adı kalın beyaz yazı (yazılı logo gibi). 16:9."""
    import logo_hq
    fig = plt.figure(figsize=(12.8, 7.2), dpi=100); fig.patch.set_facecolor("#111111")
    bg = fig.add_axes([0, 0, 1, 1]); bg.axis("off"); bg.set_xlim(0, 1); bg.set_ylim(0, 1); bg.set_facecolor("#111111")
    bg.plot([0.5, 0.5], [0.33, 0.67], color=cizgi, lw=2.2)
    for i, t in enumerate(tl[:2]):
        cx = 0.25 if i == 0 else 0.75
        yp = os.path.join(D, "logo_hq", f"{t}_yazi.png")
        if os.path.exists(yp):
            im = Image.open(yp).convert("RGBA"); w, h = im.size; lw = 0.36; lh = lw * h / w * 12.8 / 7.2
            ax = fig.add_axes([cx - lw / 2, 0.5 - lh / 2, lw, lh]); ax.imshow(im, interpolation="lanczos"); ax.axis("off"); continue
        im, renk, tur = logo_hq.al(t)
        ad = (adlar or {}).get(t) or ADLAR.get(t, t)
        if im is not None:
            im = im.convert("RGBA"); a = np.array(im)
            if tur == "svg": pass   # zaten beyaz
            ax = fig.add_axes([cx - 0.19, 0.44, 0.07, 0.07 * 12.8 / 7.2]); ax.imshow(Image.fromarray(a), interpolation="lanczos"); ax.axis("off")
            fig.text(cx - 0.11, 0.5, ad.upper(), font=FD, fontweight="bold", fontsize=34, color="#FFFFFF", va="center", ha="left")
        else:
            fig.text(cx, 0.5, ad.upper(), font=FD, fontweight="bold", fontsize=40, color="#FFFFFF", va="center", ha="center")
    fig.savefig(out, dpi=100, facecolor="#111111", pil_kwargs={"quality": 95}); plt.close(fig); return out

def logo_tek(t, out, ad=None, zemin="#111111"):
    """Kural 161 (Enes 01.12 23:46: 'sürekli grafik yapmışsın, bazen sadece logo koyabilirsin'): tek şirket logo görseli.
    Koyu düz zemin, ortada logo (yazılı logo varsa o, yoksa işaret + şirket adı), başka yazı/rakam yok. 16:9."""
    import logo_hq
    fig = plt.figure(figsize=(12.8, 7.2), dpi=100); fig.patch.set_facecolor(zemin)
    bg = fig.add_axes([0, 0, 1, 1]); bg.axis("off"); bg.set_facecolor(zemin)
    yp = os.path.join(D, "logo_hq", f"{t}_yazi.png")
    if os.path.exists(yp):
        im = Image.open(yp).convert("RGBA"); w, h = im.size; lw = 0.5; lh = lw * h / w * 12.8 / 7.2
        ax = fig.add_axes([0.5 - lw / 2, 0.5 - lh / 2, lw, lh]); ax.imshow(im, interpolation="lanczos"); ax.axis("off")
    else:
        im, renk, tur = logo_hq.al(t); ad = ad or ADLAR.get(t, t)
        if im is not None:
            ax = fig.add_axes([0.5 - 0.09, 0.53, 0.18, 0.18 * 12.8 / 7.2 * 0.6]); ax.imshow(im.convert("RGBA"), interpolation="lanczos"); ax.axis("off")
            fig.text(0.5, 0.36, ad.upper(), font=FD, fontweight="bold", fontsize=40, color="#FFFFFF", ha="center", va="center")
        else:
            fig.text(0.5, 0.5, ad.upper(), font=FD, fontweight="bold", fontsize=56, color="#FFFFFF", ha="center", va="center")
    fig.savefig(out, dpi=100, facecolor=zemin, pil_kwargs={"quality": 95}); plt.close(fig); return out

def logo_sira(tl, out, zemin="#111111"):
    """Kural 160-E: birden fazla şirketin bilançosu tek tweette -> logoları yan yana (yalnız logo + kısa ad), başka yazı yok."""
    import logo_hq
    n = len(tl); fig = plt.figure(figsize=(12.8, 7.2), dpi=100); fig.patch.set_facecolor(zemin)
    bg = fig.add_axes([0, 0, 1, 1]); bg.axis("off"); bg.set_facecolor(zemin)
    w = 0.86 / n
    for i, t in enumerate(tl):
        cx = 0.07 + w * (i + 0.5); im, renk, tur = logo_hq.al(t)
        if im is not None:
            s = min(w * 0.6, 0.13); ax = fig.add_axes([cx - s / 2, 0.5, s, s * 12.8 / 7.2]); ax.imshow(im.convert("RGBA"), interpolation="lanczos"); ax.axis("off")
        fig.text(cx, 0.4, ADLAR.get(t, t).upper() if len(ADLAR.get(t, t)) < 14 else t, font=FD, fontweight="bold", fontsize=18, color="#FFFFFF", ha="center", va="center")
    fig.savefig(out, dpi=100, facecolor=zemin, pil_kwargs={"quality": 95}); plt.close(fig); return out

# KURAL 162: orijinal renkli logo sürümleri (logo_tek / logo_sira / logo_yan bunları kullanır)
def _orj_ciz(fig, t, cx, cy, gen, yuk, ad_goster=True, ad=None, fs=34):
    import logo_orj
    im, tur = logo_orj.al(t)
    if im is None:   # KURAL 179: yazıyla logo taklidi YOK
        raise RuntimeError(f"LOGO YOK (179): {t} için orijinal logo bulunamadı; yazılı yer tutucu yapılmaz. Enes'ten '{t} logosunu at' iste ya da logo_orj/{t}.png ekle")
    w, h = im.size; W, H = fig.get_size_inches()
    lw = gen; lh = lw * h / w * W / H
    if lh > yuk: lh = yuk; lw = lh * w / h * H / W
    ax = fig.add_axes([cx - lw / 2, cy - lh / 2, lw, lh]); ax.imshow(im, interpolation="lanczos"); ax.axis("off")
    return tur

def logo_tek(t, out, ad=None, zemin=None):
    import logo_orj
    im, tur = logo_orj.al(t); z = zemin or (logo_orj.zemin(im) if im is not None else "#FFFFFF")
    yazi = "#FFFFFF" if z == "#111111" else "#111111"
    fig = plt.figure(figsize=(12.8, 7.2), dpi=100); fig.patch.set_facecolor(z)
    if tur == "tam": _orj_ciz(fig, t, 0.5, 0.5, 0.84, 0.62)
    else:
        _orj_ciz(fig, t, 0.5, 0.58, 0.4, 0.56)
        fig.text(0.5, 0.17, (ad or ADLAR.get(t, t)).upper(), font=FD, fontweight="bold", fontsize=40, color=yazi, ha="center", va="center")
    fig.savefig(out, dpi=100, facecolor=z, pil_kwargs={"quality": 95}); plt.close(fig); return out

def logo_sira(tl, out, zemin="#FFFFFF"):
    import logo_orj
    n = len(tl); fig = plt.figure(figsize=(12.8, 7.2), dpi=100); fig.patch.set_facecolor(zemin)
    w = 0.9 / n
    for i, t in enumerate(tl):
        cx = 0.05 + w * (i + 0.5); im, tur = logo_orj.al(t)
        if im is not None and logo_orj.zemin(im) == "#111111":   # açık renkli logo beyaz zeminde kaybolur -> koyu karo
            s = w * 0.86; fig.add_axes([cx - s / 2, 0.5 - s * 12.8 / 7.2 / 2, s, s * 12.8 / 7.2]).add_patch(plt.Rectangle((0, 0), 1, 1, fc="#111111")); plt.gca().axis("off")
        _orj_ciz(fig, t, cx, 0.5, w * 0.9, 0.5)
    fig.savefig(out, dpi=100, facecolor=zemin, pil_kwargs={"quality": 95}); plt.close(fig); return out

def logo_yan(tl, out, adlar=None, cizgi="#E5533D"):
    """162 sürümü: iki şirketin ORİJİNAL renkli logosu yan yana, ortada ince çizgi. Zemin: ikisi de koyu logoysa beyaz, değilse koyu."""
    import logo_orj
    ims = [logo_orj.al(t)[0] for t in tl[:2]]
    z = "#FFFFFF" if all(i is None or logo_orj.zemin(i) == "#FFFFFF" for i in ims) else "#111111"
    fig = plt.figure(figsize=(12.8, 7.2), dpi=100); fig.patch.set_facecolor(z)
    bg = fig.add_axes([0, 0, 1, 1]); bg.axis("off"); bg.set_xlim(0, 1); bg.set_ylim(0, 1); bg.set_facecolor(z)
    bg.plot([0.5, 0.5], [0.33, 0.67], color=cizgi, lw=2.2)
    for i, t in enumerate(tl[:2]):
        _orj_ciz(fig, t, 0.25 if i == 0 else 0.75, 0.5, 0.44, 0.5, ad=(adlar or {}).get(t))
    fig.savefig(out, dpi=100, facecolor=z, pil_kwargs={"quality": 95}); plt.close(fig); return out
