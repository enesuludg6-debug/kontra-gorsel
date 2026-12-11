import json, sys, statistics as st

# ---------- 2y Treasury from saved Alpha Vantage file (path passed as argv[1]) ----------
p = sys.argv[1]
s = open(p).read()
d = json.loads(s[s.find('{'):])
rows = {r['date']: r['value'] for r in d['data']}
for k in ['2025-12-31', '2026-02-27', '2026-06-30', '2026-09-15', '2026-09-30', '2026-12-03', '2026-12-08', '2026-12-09']:
    print('2y', k, rows.get(k))
y26 = [(r['date'], float(r['value'])) for r in d['data'] if r['date'].startswith('2026') and r['value'] not in ('.', '')]
print('2y 2026 max', max(y26, key=lambda x: x[1]), 'min', min(y26, key=lambda x: x[1]))

# ---------- S&P level estimate ----------
spx_2025 = 6845.50          # 2025 close implied by AP (7,257.08 - 411.58)
spx_dec8 = 7257.08          # AP close Dec 8, 2026
spy = {'2026-12-10': 703.5, '2026-12-09': 724.75, '2026-12-08': 724.36, 'ytd': 681.92, 'high': 779.09,
       '3m': 757.83, '6m': 725.43}
ratio = spy['2026-12-08'] / spx_dec8
spx_dec10 = spy['2026-12-10'] / ratio
spx_dec9 = spy['2026-12-09'] / ratio
print(f"\nSPY/SPX ratio {ratio:.6f}; SPX est Dec9 {spx_dec9:.0f}, Dec10 {spx_dec10:.0f}")
print(f"S&P YTD (index est) {spx_dec10/spx_2025-1:+.2%}; SPY price YTD {spy['2026-12-10']/spy['ytd']-1:+.2%}; Dec9 YTD {spx_dec9/spx_2025-1:+.2%}")
print(f"SPY from 52w high {spy['2026-12-10']/spy['high']-1:+.2%}; 3m {spy['2026-12-10']/spy['3m']-1:+.2%}; 6m {spy['2026-12-10']/spy['6m']-1:+.2%}")
print(f"S&P record 7818.93 -> {spx_dec10:.0f}: {spx_dec10/7818.93-1:+.2%}")

# ---------- 2026 accuracy test ----------
actual_spx = spx_dec10
actual_ff_mid = 4.125
actual_10y = 4.92
inst = [
    # name, S&P2026 original target, end-2026 fed funds midpoint forecast, end-2026 10y forecast
    ('BofA', 7100, 3.125, 4.25),
    ('SocGen', 7300, None, None),
    ('Barclays', 7400, 3.125, None),
    ('JPMorgan (Global Research)', 7500, 3.625, 4.35),
    ('HSBC', 7500, 3.625, None),
    ('UBS (Global Research)', 7500, None, None),
    ('Goldman Sachs', 7600, 3.125, 4.40),
    ('Citi', 7700, 2.875, None),
    ('Morgan Stanley', 7800, 3.125, None),
    ('Deutsche Bank', 8000, 3.375, None),
    ('JPMAM', None, 3.125, 4.00),
    ('ABN AMRO', None, 2.875, None),
]
print('\n2026 accuracy (S&P err = target/actual-1; Fed err bp = forecast-actual; 10y err bp)')
res = []
for n, t, ff, ty in inst:
    e1 = None if t is None else t / actual_spx - 1
    e2 = None if ff is None else (ff - actual_ff_mid) * 100
    e3 = None if ty is None else (ty - actual_10y) * 100
    res.append((n, e1, e2, e3))
    print(f"{n:28s} S&P {('' if e1 is None else f'{e1:+.1%}'):>7s}  Fed {('' if e2 is None else f'{e2:+.0f}bp'):>7s}  10y {('' if e3 is None else f'{e3:+.0f}bp'):>7s}")

# rank on available metrics (lower abs error better), average rank
def ranks(idx):
    vals = [(r[0], abs(r[idx])) for r in res if r[idx] is not None]
    vals.sort(key=lambda x: x[1])
    out = {}
    for i, (n, v) in enumerate(vals):
        out[n] = i / (len(vals) - 1) if len(vals) > 1 else 0.0  # 0 best .. 1 worst
    return out
r1, r2, r3 = ranks(1), ranks(2), ranks(3)
score = {}
for n, *_ in res:
    parts = [x[n] for x in (r1, r2, r3) if n in x]
    score[n] = sum(parts) / len(parts)
print('\nComposite (0 best, 1 worst), #metrics:')
for n, sc in sorted(score.items(), key=lambda x: x[1]):
    k = sum(1 for x in (r1, r2, r3) if n in x)
    print(f"  {n:28s} {sc:.2f}  ({k})")

# ---------- 2027 targets vs current ----------
t27 = {'Deutsche Bank': 9000, 'Yardeni': 9000, 'UBS': 8900, 'Fundstrat': 8900, 'Goldman Sachs': 8700,
       'Morgan Stanley': 8700, 'Barclays': 8700, 'SocGen': 8500, 'JPMorgan': 8200, 'Wells Fargo': 8200,
       'Ned Davis': 8000, 'BofA': 7800}
print('\n2027 targets implied upside from', round(actual_spx))
for k, v in t27.items():
    print(f"  {k:15s} {v} {v/actual_spx-1:+.1%}")
vals = list(t27.values())
print('  mean', round(st.mean(vals)), 'median', st.median(vals), f"mean upside {st.mean(vals)/actual_spx-1:+.1%}")

# ---------- sector ETF 2026 YTD / 3m (UW snapshot Dec 10 close) ----------
etf = {  # last, ytd_close, three_month_close, six_month_close
    'XLE Enerji': (61.79, 44.71, 64.93, 58.25), 'XLV Sağlık': (179.64, 154.8, 165.66, 152.85),
    'XLP Temel tüketim': (89.91, 77.68, 83.09, 85.49), 'SMH Yarı iletken': (413.49, 360.13, 560.28, 570.91),
    'RSP S&P eşit ağırlık': (212.25, 191.56, 213.17, 206.53), 'IWM Küçük şirket': (264.13, 246.16, 287.7, 282.05),
    'XLK Teknoloji': (154.2, 143.97, 185.22, 176.63), 'XLI Sanayi': (162.46, 155.12, 170.55, 169.66),
    'SPY S&P 500': (703.5, 681.92, 757.83, 725.43), 'QQQ Nasdaq 100': (632.6, 614.31, 708.69, 693.69),
    'XLU Kamu hizmetleri': (42.88, 42.69, 42.52, 44.0), 'XLF Finans': (54.67, 54.77, 56.87, 52.23),
    'XLY İhtiyari tüketim': (114.36, 119.41, 111.96, 113.49), 'XLC İletişim': (109.53, 117.72, 111.5, 111.01),
    'IGV Yazılım': (97.73, 105.69, 101.2, 91.58)}
print('\nETF YTD / 3m')
for k, (l, y, m3, m6) in sorted(etf.items(), key=lambda x: -(x[1][0] / x[1][1])):
    print(f"  {k:22s} YTD {l/y-1:+.1%}  3m {l/m3-1:+.1%}")

# ---------- RKLB independence test (3M daily) ----------
spy3 = [703.5,724.75,724.36,721.14,728.08,739.18,738.86,739.05,732.92,728.32,716.7,718.78,722.29,689.81,715.87,730.2,732.44,739.95,754.37,757.12,759.81,749.92,752.69,735.29,733.0,766.81,754.35,752.1,755.72,769.36,772.31,769.66,765.37,759.97,763.96,773.09,769.05,766.48,763.25,771.79,769.6,778.01,778.1,778.57,773.93,777.22,779.09,774.83,769.64,763.99,762.63,764.2,765.61,771.35,767.18,767.81,773.38,773.5,761.69,762.6,754.05,757.39,760.88,764.29,757.83]
rklb3 = [56.67,58.06,57.14,54.49,55.93,60.13,58.56,58.19,54.27,50.88,47.02,45.98,49.63,45.42,50.99,53.07,55.05,57.37,61.53,64.07,66.15,62.71,58.86,53.07,45.99,52.37,54.43,52.07,54.73,59.1,58.6,58.31,53.82,52.6,51.22,53.67,50.9,51.36,50.84,55.25,59.18,64.22,65.71,68.21,68.4,71.92,75.06,73.02,73.92,70.46,69.68,69.7,72.19,73.95,73.61,70.31,71.98,69.89,64.57,67.82,63.7,63.55,62.55,62.95,61.96]
smh3 = [413.49,435.76,422.91,423.32,440.79,469.17,455.42,467.13,449.22,440.06,422.46,426.75,460.18,400.06,447.48,459.54,460.1,461.9,486.75,501.73,506.96,483.63,487.41,463.96,447.73,504.27,518.52,508.31,522.49,561.67,567.67,557.98,541.62,527.2,523.35,556.7,546.36,548.46,539.79,558.84,564.74,588.12,590.99,603.33,607.27,625.03,632.5,633.9,630.6,617.81,609.0,606.9,600.01,606.56,600.52,601.41,607.46,596.03,573.0,560.61,545.56,542.11,541.5,568.53,560.28]
assert len(spy3) == len(rklb3) == len(smh3) == 65
def rets(a):
    a = a[::-1]  # oldest first
    return [a[i] / a[i-1] - 1 for i in range(1, len(a))]
rs, rr, rm = rets(spy3), rets(rklb3), rets(smh3)
def corr(x, y):
    mx, my = st.mean(x), st.mean(y)
    cov = sum((a-mx)*(b-my) for a, b in zip(x, y)) / (len(x)-1)
    return cov / (st.stdev(x) * st.stdev(y))
def beta(x, m):
    mx, mm = st.mean(x), st.mean(m)
    cov = sum((a-mx)*(b-mm) for a, b in zip(x, m)) / (len(x)-1)
    return cov / st.variance(m)
print(f"\nRKLB 3M daily (n={len(rr)}): corr SMH {corr(rr, rm):.2f}, corr SPY {corr(rr, rs):.2f}; SMH-SPY corr {corr(rm, rs):.2f}")
print(f"  beta RKLB/SPY {beta(rr, rs):.2f}, SMH/SPY {beta(rm, rs):.2f}, RKLB/SMH {beta(rr, rm):.2f}")
# down days of SPY
dn = [i for i, v in enumerate(rs) if v < -0.01]
up = [i for i, v in enumerate(rs) if v > 0.01]
print(f"  SPY <-1% days n={len(dn)}: avg SPY {st.mean([rs[i] for i in dn]):+.2%}, RKLB {st.mean([rr[i] for i in dn]):+.2%}, SMH {st.mean([rm[i] for i in dn]):+.2%}")
print(f"  SPY >+1% days n={len(up)}: avg SPY {st.mean([rs[i] for i in up]):+.2%}, RKLB {st.mean([rr[i] for i in up]):+.2%}, SMH {st.mean([rm[i] for i in up]):+.2%}")

# ---------- Zero multiple-expansion sensitivity (3-year annualised) ----------
def grid(name, ps_now, gs, exits):
    print(f"\n{name}: current multiple {ps_now:.1f}x")
    print('  growth\\exit ' + ' '.join(f"{e:>6}x" for e in exits))
    for g in gs:
        row = [(1+g) * (e/ps_now) ** (1/3) - 1 for e in exits]
        print(f"  {g:>5.0%}      " + ' '.join(f"{r:>+7.1%}" for r in row))
pltr_mcap, pltr_cash, pltr_rev26 = 434.606, 10.4, 8.532
pltr_ev = pltr_mcap - pltr_cash
print(f"\nPLTR EV {pltr_ev:.1f}B; EV/FY26 rev {pltr_ev/pltr_rev26:.1f}x; EV/(Q4 guide x4) {pltr_ev/(2.651*4):.1f}x; P/FCF(4.9B mid-guide est) {pltr_mcap/4.9:.0f}x")
grid('PLTR (EV/Sales on FY26)', pltr_ev/pltr_rev26, [0.30, 0.45, 0.60], [15, 25, 35, round(pltr_ev/pltr_rev26, 1)])
net_mcap, net_cash, net_rev26 = 113.653, 5.1, 2.9635
print(f"\nNET P/S FY26 {net_mcap/net_rev26:.1f}x; P/S (Q4 guide x4) {net_mcap/(0.8455*4):.1f}x; (mcap-cash)/FY26 {(net_mcap-net_cash)/net_rev26:.1f}x; FCF margin Q3 10%")
grid('NET (P/S on FY26)', net_mcap/net_rev26, [0.25, 0.35, 0.45], [10, 15, 25, round(net_mcap/net_rev26, 1)])

# ---------- Portfolio overlaps ----------
C2 = ['AVGO','META','RKLB','AXON','AMZN','CRDO','SPCX','ALAB','CRWD','CBRS','NET','FPS','MU','BE','ASTS']
C3w = {'BE':17.9,'SKH':10.3,'DELL':9.2,'CRDO':8.0,'SNDK':5.5,'MU':4.9,'CIEN':4.9,'FPS':4.7,'VICR':4.7,'COHR':4.5,'RKLB':3.3,'SIMO':2.9,'ASML':2.4,'AMKR':2.3,'SITM':2.2,'VRT':2.1,'MURATA':1.9,'TECHNOPROBE':1.7,'SMTC':1.5,'PENG':1.5,'NVT':1.3,'CLS':0.8,'KAORI':0.7,'HPSA':0.5,'LUXNET':0.3}
C4w = {'AXON':11,'RKLB':10,'PLTR':9,'DOCN':8,'SITM':8,'VRT':7,'META':6,'NBIS':6,'MELI':6,'AMZN':5,'DATA':4,'CBRS':4,'SPCX':4,'NET':4,'TEM':3,'CRWD':3,'ALAB':2}
E = ['CBRS','RKLB','VRT','DOCN','BE','COHR','SITM']
s2, s3, s4 = set(C2), set(C3w), set(C4w)
print('\nAll three:', sorted(s2 & s3 & s4))
print('C2&C4 only:', sorted((s2 & s4) - s3)); print('C2&C3 only:', sorted((s2 & s3) - s4)); print('C3&C4 only:', sorted((s3 & s4) - s2))
print('C3 weight sum', round(sum(C3w.values()), 1), '; non-US weight', round(sum(C3w[k] for k in ['SKH','MURATA','TECHNOPROBE','KAORI','LUXNET']), 1))
print('C4 weight sum', sum(C4w.values()))
capex_dep = ['NBIS','DOCN','SITM','VRT','CBRS','ALAB']
print('C4 AI-capex dependent weight', sum(C4w[k] for k in capex_dep), capex_dep)
for t in E:
    where = [n for n, s_ in (('C2', s2), ('C3', s3), ('C4', s4)) if t in s_]
    print('Enes', t, where)
univ = sorted((s2 | s3 | s4) - {'SKH','MURATA','TECHNOPROBE','KAORI','LUXNET'})
print('US universe count', len(univ))

# ---------- current portfolio names: drawdowns (UW snapshot) ----------
snap = {'DOCN': (75.82, 131.05, 171.47), 'SITM': (135.91, 200.7567, 221.41), 'VRT': (170.46, 248.13, 280.98),
        'RKLB': (56.67, 61.96, 105.05), 'NBIS': (90.23, 228.11, 211.69), 'SPY': (703.5, 757.83, 725.43), 'SMH': (413.49, 560.28, 570.91)}
print('\n3m / 6m returns (UW):')
for k, (l, m3, m6) in snap.items():
    print(f"  {k:5s} 3m {l/m3-1:+.1%}  6m {l/m6-1:+.1%}  3m ratio vs SPY {(l/m3-1)/(703.5/757.83-1):.1f}x")

# ---------- S&P scenario arithmetic ----------
print('\nScenario S&P end-2027 (forward EPS x P/E):')
sc = {'Baz': (415*1.11, 17.5), 'Boğa': (425*1.14, 19.5), 'Ayı': (367*0.97, 16.0)}
for k, (eps, pe) in sc.items():
    lvl = eps * pe
    print(f"  {k:5s} fwdEPS {eps:.0f} x {pe} = {lvl:.0f} ({lvl/actual_spx-1:+.1%})")
probs = {'Baz': 0.50, 'Boğa': 0.20, 'Ayı': 0.30}
ev = sum(probs[k] * sc[k][0] * sc[k][1] for k in sc)
print(f"  prob-weighted {ev:.0f} ({ev/actual_spx-1:+.1%})")
for k in sc:
    chg = sc[k][0]*sc[k][1]/actual_spx-1
    print(f"  beta-3 portfolio naive move in {k}: {3*chg:+.0%}")
print(f"  current fwd P/E approx: {actual_spx/415.82:.1f}x (Nov-5 fwd EPS 415.82), {actual_spx/427.70:.1f}x (CY27 427.70)")
