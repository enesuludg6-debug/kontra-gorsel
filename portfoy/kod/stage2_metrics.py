import json, numpy as np, pandas as pd

raw = json.load(open('/home/claude/data/ohlc.json'))
close = {}
for t, rows in raw.items():
    s = pd.Series({pd.Timestamp(r['date']): float(r['close']) for r in rows if r['close'] is not None}).sort_index()
    close[t] = s
px = pd.DataFrame(close).sort_index()
px.to_csv('/home/claude/data/closes.csv')

# split / data-error check
r = px.pct_change(fill_method=None)
flags = r.where((r < -0.45) | (r > 0.9)).stack().dropna()
print('Large daily moves (check splits):'); print(flags.round(3).to_string() if len(flags) else ' none')

SECT = {
 'AI hesaplama ve özel çip': ['AVGO', 'CBRS'],
 'Bağlantı çipleri': ['ALAB', 'CRDO', 'SITM', 'SMTC'],
 'Bellek ve depolama': ['MU', 'SNDK', 'SIMO'],
 'Yarı iletken ekipman ve paketleme': ['ASML', 'AMKR'],
 'Optik ağ': ['COHR', 'CIEN'],
 'Elektrik, enerji, soğutma': ['VRT', 'BE', 'FPS', 'VICR', 'NVT'],
 'Sunucu ve üretim hizmeti': ['DELL', 'CLS', 'PENG'],
 'Neocloud': ['NBIS', 'DOCN'],
 'Büyük platformlar': ['AMZN', 'META', 'MELI'],
 'Yazılım ve siber güvenlik': ['PLTR', 'NET', 'CRWD'],
 'Sağlıkta AI': ['TEM'],
 'Savunma ve kamu güvenliği': ['AXON'],
 'Uzay': ['RKLB', 'ASTS', 'SPCX'],
}
json.dump(SECT, open('/home/claude/data/sectors.json', 'w'), ensure_ascii=False)
bask = pd.DataFrame({k: r[v].mean(axis=1, skipna=True) for k, v in SECT.items()})
for b in ['SMH', 'IGV', 'QQQ']:
    bask['ETF ' + b] = r[b]
spy = r['SPY']
last = px.index[-1]

def beta(x, m):
    d = pd.concat([x, m], axis=1).dropna()
    if len(d) < 15: return np.nan
    return np.cov(d.iloc[:, 0], d.iloc[:, 1])[0, 1] / d.iloc[:, 1].var()

W = {'1a': 21, '2a': 42, '3a': 63, '5a': 105, '7a': 147, '10a': 210}
def wk(series_ret):
    lvl = (1 + series_ret.fillna(0)).cumprod()
    return lvl.resample('W-FRI').last().pct_change()
spyw_all = wk(spy)

def metrics(x):
    out = {}
    bs = {}
    for k, n in W.items():
        bs[k] = beta(x.iloc[-n:], spy.iloc[-n:])
    for k in ['5a', '7a', '10a']:
        n = W[k]; xs = x.iloc[-n:]; ms = spy.iloc[-n:]
        out['beta_w_' + k] = beta(wk(xs), wk(ms))
    vals = [v for v in bs.values() if not np.isnan(v)]
    out.update({'beta_' + k: v for k, v in bs.items()})
    out['beta_med'] = float(np.median(vals))
    out['beta_rng_pct'] = (max(vals) - min(vals)) / out['beta_med'] if out['beta_med'] else np.nan
    # weekly capture 10m and 3m
    for lab, n in [('10a', 210), ('3a', 63)]:
        xw = wk(x.iloc[-n:]); mw = wk(spy.iloc[-n:])
        d = pd.concat([xw, mw], axis=1).dropna(); d.columns = ['x', 'm']
        up = d[d.m > 0]; dn = d[d.m < 0]
        out['upcap_' + lab] = up.x.mean() / up.m.mean()
        out['dncap_' + lab] = dn.x.mean() / dn.m.mean()
        out['asym_' + lab] = out['upcap_' + lab] / out['dncap_' + lab]
    # daily capture check 10m
    d = pd.concat([x.iloc[-210:], spy.iloc[-210:]], axis=1).dropna(); d.columns = ['x', 'm']
    out['upcap_d'] = d[d.m > 0].x.mean() / d[d.m > 0].m.mean()
    out['dncap_d'] = d[d.m < 0].x.mean() / d[d.m < 0].m.mean()
    out['big_up'] = d[d.m > 0.01].x.mean(); out['big_dn'] = d[d.m < -0.01].x.mean()
    # excess vs beta-implied
    lvl = (1 + x.fillna(0)).cumprod(); ml = (1 + spy.fillna(0)).cumprod()
    peak_date = ml.iloc[-210:].idxmax()
    for lab, start in [('zirve', peak_date), ('20g', ml.index[-21]), ('3a', ml.index[-64])]:
        a = lvl.iloc[-1] / lvl.loc[start] - 1; m = ml.iloc[-1] / ml.loc[start] - 1
        out['ret_' + lab] = a; out['spy_' + lab] = m
        out['exc_' + lab] = a - out['beta_med'] * m
    # drawdown 10m
    l10 = lvl.iloc[-210:]; dd = l10 / l10.cummax() - 1
    out['maxdd'] = dd.min(); tr = dd.idxmin(); pk = l10.loc[:tr].idxmax()
    rec = l10.loc[tr:][l10.loc[tr:] >= l10.loc[pk]]
    out['recov_days'] = (len(l10.loc[tr:rec.index[0]]) - 1) if len(rec) else None
    xr = x.iloc[-210:].dropna(); neg = xr[xr < 0]
    out['sortino'] = xr.mean() / np.sqrt((neg ** 2).mean()) * np.sqrt(252) if len(neg) else np.nan
    out['ret_10a'] = lvl.iloc[-1] / lvl.iloc[-211] - 1
    out['peak_date'] = str(peak_date.date())
    return out

M = pd.DataFrame({k: metrics(bask[k]) for k in bask.columns}).T
M.to_csv('/home/claude/data/sector_metrics.csv')
pd.set_option('display.width', 250)
cols1 = ['beta_1a', 'beta_2a', 'beta_3a', 'beta_5a', 'beta_7a', 'beta_10a', 'beta_med', 'beta_rng_pct', 'beta_w_10a']
print('\nBETAS'); print(M[cols1].astype(float).round(2).to_string())
cols2 = ['upcap_10a', 'dncap_10a', 'asym_10a', 'upcap_3a', 'dncap_3a', 'asym_3a', 'upcap_d', 'dncap_d', 'big_up', 'big_dn']
print('\nCAPTURE'); print(M[cols2].astype(float).round(2).to_string())
cols3 = ['ret_10a', 'ret_zirve', 'exc_zirve', 'ret_20g', 'exc_20g', 'ret_3a', 'exc_3a', 'maxdd', 'recov_days', 'sortino']
print('\nRS / DD'); print(M[cols3].apply(pd.to_numeric, errors='coerce').round(3).to_string())
print('SPY:', M.loc['Uzay', ['spy_zirve', 'spy_20g', 'spy_3a', 'peak_date']].to_dict())

# individual stock metrics for later stages
S = pd.DataFrame({t: metrics(r[t]) for t in px.columns if t not in ('SPY',)}).T
S.to_csv('/home/claude/data/stock_metrics.csv')
print('\nStocks with median beta >= 3:', S[S.beta_med.astype(float) >= 3].index.tolist())
print(S[['beta_med', 'upcap_10a', 'dncap_10a', 'asym_10a', 'maxdd']].astype(float).round(2).sort_values('beta_med', ascending=False).to_string())

# weekly correlation of baskets (10m)
bw = pd.DataFrame({k: wk(bask[k].iloc[-210:]) for k in list(SECT)}).dropna()
C = bw.corr()
C.to_csv('/home/claude/data/sector_corr.csv')
infra = ['AI hesaplama ve özel çip', 'Bağlantı çipleri', 'Bellek ve depolama', 'Yarı iletken ekipman ve paketleme', 'Optik ağ', 'Elektrik, enerji, soğutma', 'Sunucu ve üretim hizmeti', 'Neocloud']
ci = C.loc[infra, infra].values; print('\nAvg pairwise weekly corr among AI-infra baskets:', round(ci[np.triu_indices(len(infra), 1)].mean(), 2))
others = [c for c in SECT if c not in infra]
print('Avg corr infra vs others:'); print(C.loc[infra, others].mean().round(2).to_string())
print('Corr others among themselves:'); print(C.loc[others, others].round(2).to_string())
