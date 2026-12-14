"""12 §12 (Enes 12.12) + Ö-14: betaya göre göreceli güç. Girdi veri/closes.csv (günlük kapanış, SPY dahil).
Çıktı veri/goreceli_guc.csv ve ekran özeti. Haftalık getirilerle yukarı/aşağı yakalama ÷ beta;
beta grubu (±0,3) içinde yüzdelik (aşağı/beta düşük iyi, yukarı/beta yüksek iyi). Kullanım: python3 kod/goreceli_guc.py"""
import csv, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(D, '..', 'veri')
R = list(csv.reader(open(os.path.join(V, 'closes.csv'))))
h = R[0]; rows = R[1:]
seri = {t: [] for t in h[1:]}
for r in rows:
    for i, t in enumerate(h[1:], 1):
        seri[t].append(float(r[i]) if i < len(r) and r[i] else None)
tar = [r[0] for r in rows]
def haftalik(x):
    # her 5 işlem gününde bir nokta (son günden geriye)
    idx = list(range(len(x) - 1, -1, -5))[::-1]
    return [x[i] for i in idx]
def getiriler(a, b):
    out = []
    for i in range(1, len(a)):
        if None in (a[i], a[i-1], b[i], b[i-1]): continue
        out.append((a[i]/a[i-1]-1, b[i]/b[i-1]-1))
    return out
def beta(p):
    if len(p) < 10: return None
    xs = [q[1] for q in p]; ys = [q[0] for q in p]; mx, my = st.mean(xs), st.mean(ys)
    v = sum((x-mx)**2 for x in xs); return sum((x-mx)*(y-my) for x, y in zip(xs, ys))/v if v else None
spy = seri['SPY']; S = []
for t in h[1:]:
    if t in ('SPY',): continue
    g = getiriler(seri[t], spy)
    b63, b126, b252 = beta(g[-63:]), beta(g[-126:]), beta(g[-252:])
    w = getiriler(haftalik(seri[t]), haftalik(spy))[-52:]
    up = [q for q in w if q[1] > 0]; dn = [q for q in w if q[1] < 0]
    bb = b126 or b252
    if not bb or len(up) < 5 or len(dn) < 5: continue
    upc = sum(q[0] for q in up)/sum(q[1] for q in up); dnc = sum(q[0] for q in dn)/sum(q[1] for q in dn)
    S.append({'hisse': t, 'beta63': b63, 'beta126': b126, 'beta252': b252, 'yukari_beta': upc/bb, 'asagi_beta': dnc/bb, 'n_hafta': len(w)})
for s in S:
    grp = [x for x in S if abs(x['beta126'] - s['beta126']) <= 0.3]
    s['grup_n'] = len(grp)
    s['asagi_yuzdelik'] = round(100*sum(1 for x in grp if x['asagi_beta'] >= s['asagi_beta'])/len(grp))  # yüksek = daha az düşen
    s['yukari_yuzdelik'] = round(100*sum(1 for x in grp if x['yukari_beta'] <= s['yukari_beta'])/len(grp))
    s['skor'] = round((s['asagi_yuzdelik'] + s['yukari_yuzdelik'])/2)
S.sort(key=lambda s: -s['skor'])
with open(os.path.join(V, 'goreceli_guc.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['tarih','hisse','beta63','beta126','beta252','yukari_beta','asagi_beta','grup_n','asagi_yuzdelik','yukari_yuzdelik','skor'])
    for s in S: w.writerow([tar[-1], s['hisse']] + [round(s[k], 2) if isinstance(s[k], float) else s[k] for k in ['beta63','beta126','beta252','yukari_beta','asagi_beta','grup_n','asagi_yuzdelik','yukari_yuzdelik','skor']])
P = {'AMZN','AVGO','COHR','CIEN','VRT','DELL','RKLB','SITM','ALAB','NVT'}
print(f"göreceli güç ({tar[-1]}, 52 hafta, beta126 grubu ±0,3) · skor = (aşağı + yukarı yüzdelik)/2")
for s in S: print(f"{'*' if s['hisse'] in P else ' '} {s['hisse']:5} β126 {s['beta126']:.2f} yuk/β {s['yukari_beta']:.2f} aş/β {s['asagi_beta']:.2f} grup {s['grup_n']:2} skor {s['skor']}")
