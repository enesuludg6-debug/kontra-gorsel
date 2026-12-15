#!/usr/bin/env python3
"""Ters değerleme ızgarası (40 §13). Fiyatın ima ettiği yıllık gelir büyümesi, iskonto x uç FCF marjı ızgarasında.
  python3 kod/ters_dcf.py <ad> --fiyat P --hisse N(mn) --netborc D(mn $) --gelir G(mn $, son 4Ç) --marj0 m0 --marj 0.15,0.20,0.25 --isk 0.09,0.11,0.13 [--yil 10] [--uc 0.03] [--seyrelme 0.0]
Model: gelir yıl boyunca sabit g ile büyür; FCF marjı marj0'dan hedefe doğrusal gider; uç değer Gordon; hisse sayısı yılda 'seyrelme' kadar artar.
SBC nakit değildir: marj girdisi SBC sonrası yazılmalı. Kendi sınaması: python3 kod/ters_dcf.py test"""
import sys, argparse
def deger(g, G, m0, m1, r, uc, N):
    pv = 0.0
    for t in range(1, N + 1):
        G *= 1 + g; f = G * (m0 + (m1 - m0) * t / N); pv += f / (1 + r) ** t
    return pv + f * (1 + uc) / (r - uc) / (1 + r) ** N
def ima(hedef, *a):
    lo, hi = -0.5, 2.0
    if deger(hi, *a) < hedef: return None
    for _ in range(100):
        m = (lo + hi) / 2
        if deger(m, *a) < hedef: lo = m
        else: hi = m
    return lo
if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        # büyüme=uç, marj sabit -> Gordon: G*(1+g)*m/(r-g)
        assert abs(deger(.03, 100, .2, .2, .1, .03, 10) - 100 * 1.03 * .2 / .07) < 1e-6
        assert abs(ima(deger(.25, 100, 0, .2, .1, .03, 10), 100, 0, .2, .1, .03, 10) - .25) < 1e-9
        print("test tamam"); sys.exit()
    p = argparse.ArgumentParser(); p.add_argument("ad")
    for k in ("fiyat", "hisse", "netborc", "gelir", "marj0"): p.add_argument("--" + k, type=float, required=True)
    p.add_argument("--marj", required=True); p.add_argument("--isk", required=True)
    p.add_argument("--yil", type=int, default=10); p.add_argument("--uc", type=float, default=.03); p.add_argument("--seyrelme", type=float, default=0.)
    a = p.parse_args(); ms = [float(x) for x in a.marj.split(",")]; rs = [float(x) for x in a.isk.split(",")]
    ev = a.fiyat * a.hisse * (1 + a.seyrelme) ** a.yil + a.netborc
    print(f"{a.ad}: EV (seyrelme dahil) {ev:,.0f} mn $ · EV/gelir {ev/a.gelir:.1f}x · {a.yil} yıl ima edilen yıllık büyüme")
    print("iskonto\\uç marj " + " ".join(f"{m:>7.0%}" for m in ms))
    for r in rs:
        v = [ima(ev, a.gelir, a.marj0, m, r, a.uc, a.yil) for m in ms]
        print(f"{r:>14.1%}  " + " ".join(f"{x:>7.1%}" if x is not None else "   >200%" for x in v))
