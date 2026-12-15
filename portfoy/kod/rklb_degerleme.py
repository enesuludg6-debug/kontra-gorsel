#!/usr/bin/env python3
"""RKLB oturum 3 (15.12.2026): senaryo değerlemesi, bant, duyarlılık, portföye katkı. Kullanım: python3 kod/rklb_degerleme.py
Değerleme tarihi Aralık 2027; ileri gelir = 2028T. Iridium 2027 ortasında kapanmış varsayılır. Çarpanlar yargıdır, ölçüm değildir."""
import csv, os, statistics as st
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'veri')
F, PF = 56.92, 722.6                      # 14.12 kapanış (UW); 680,1 + 42,5 mn hisse
# ad: olasılık, RKLB 2028 geliri mr$, F/S, Iridium FAVÖK mr$, çarpan, net borç mr$, ek seyrelme
S = {'boga': (.25, 2.2, 32, .52, 14, .4, .02), 'baz': (.45, 1.8, 22, .50, 12, .6, .03), 'ayi': (.30, 1.5, 10, .48, 9, 1.0, .08)}
def hb(g, c, e, ec, nb, s): return (g*c + e*ec - nb)*1000/(PF*(1+s))
H = {k: hb(*v[1:]) for k, v in S.items()}
for k, v in S.items(): print(f"{k}: p {v[0]:.0%} hedef {H[k]:.1f} $ getiri {H[k]/F-1:+.1%}")
R = {k: H[k]/F-1 for k in S}; bek = sum(S[k][0]*R[k] for k in S); yuk = sum(S[k][0]*max(R[k],0) for k in S)
print(f"beklenen {bek:+.1%} · ağırlıklı yukarı {yuk:.1%} / ayı kaybı {-R['ayi']:.1%} = {yuk/-R['ayi']:.2f}x · / ağırlıklı kayıp = {yuk/(S['ayi'][0]*-R['ayi']):.2f}x")
print(f"bant: pahalı {H['baz']/1.075:.1f} · ucuz {H['ayi']/1.075:.1f}")
print('baz duyarlılık (satır 2028 gelir, sütun F/S 14 18 22 26 30), hedef $:')
for g in (1.5, 1.8, 2.1): print(g, [round(hb(g, c, .5, 12, .6, .03), 1) for c in (14, 18, 22, 26, 30)])
# portföye katkı: ortak günler, günlük sabit ağırlık (evalp.py'nin ana ölçüleri; evalp girdi klasörü bu ortamda yok)
rows = list(csv.reader(open(os.path.join(V, 'closes.csv')))); h = rows[0]
A = {'AMZN':18,'AVGO':15,'COHR':10,'CIEN':10,'VRT':10,'DELL':10,'RKLB':10,'SITM':7,'ALAB':5,'NVT':5}
B = dict(A, RKLB=5, AMZN=20.5, CIEN=12.5); C = {k: v/90*100 for k, v in A.items() if k != 'RKLB'}
col = {t: h.index(t) for t in list(A)+['SPY']}
P = [(r[0], {t: float(r[i]) for t, i in col.items()}) for r in rows[1:] if r[0] >= '2026-02-05' and all(i < len(r) and r[i] for i in col.values())]
G = [{t: b[1][t]/a[1][t]-1 for t in col} for a, b in zip(P, P[1:])]
def cov(x, y): mx, my = st.mean(x), st.mean(y); return sum((a-mx)*(b-my) for a, b in zip(x, y))/(len(x)-1)
W = [P[i] for i in range((len(P)-1) % 5, len(P), 5)]; GW = [{t: b[1][t]/a[1][t]-1 for t in col} for a, b in zip(W, W[1:])]
spy = [g['SPY'] for g in G]; print(f"portföy ölçüsü {P[0][0]}..{P[-1][0]} n={len(G)} gün, {len(GW)} hafta")
for ad, w in (('RKLB %10', A), ('RKLB %5 (AMZN+CIEN)', B), ('RKLB %0', C)):
    pr = [sum(w[t]*g[t] for t in w)/100 for g in G]; b = cov(pr, spy)/cov(spy, spy)
    pw = [(sum(w[t]*g[t] for t in w)/100, g['SPY']) for g in GW]
    up = st.mean(p for p, s in pw if s > 0)/st.mean(s for p, s in pw if s > 0); dn = st.mean(p for p, s in pw if s < 0)/st.mean(s for p, s in pw if s < 0)
    c = z = 1; m = 0
    for x in pr: c *= 1+x; z = max(z, c); m = min(m, c/z-1)
    print(f"{ad}: beta {b:.2f} · yükseliş/beta {up/b:.2f} · düşüş/beta {dn/b:.2f} · en derin düşüş {m:.1%} · dönem {c-1:+.1%}")
wo = [sum(C[t]*g[t] for t in C)/100 for g in G]; rk = [g['RKLB'] for g in G]
print(f"RKLB ile kalan portföy korelasyonu {cov(rk, wo)/(cov(rk, rk)*cov(wo, wo))**.5:.2f} · RKLB beta {cov(rk, spy)/cov(spy, spy):.2f}")
