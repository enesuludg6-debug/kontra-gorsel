import pandas as pd, numpy as np, json
M=pd.read_csv('data/sector_metrics.csv',index_col=0)
px=pd.read_csv('data/closes.csv',index_col=0,parse_dates=True)
r=px.pct_change(fill_method=None)
SECT=json.load(open('data/sectors.json'))
bask=pd.DataFrame({k:r[v].mean(axis=1,skipna=True) for k,v in SECT.items()})
for b in ['SMH','IGV','QQQ']: bask['ETF '+b]=r[b]
spy=r['SPY']
lvl=(1+bask.fillna(0)).cumprod(); ml=(1+spy.fillna(0)).cumprod()
peak=pd.Timestamp('2026-10-06')
pre=ml.loc[:peak].iloc[-210:]
low=pre.idxmin(); print('SPY low before peak:',low.date(), 'SPY up-leg',round(ml[peak]/ml[low]-1,4))
out=pd.DataFrame(index=bask.columns)
b=M['beta_med'].astype(float)
out['beta_med']=b
out['win_ge3']=(M[['beta_1a','beta_2a','beta_3a','beta_5a','beta_7a','beta_10a']].astype(float)>=3).sum(axis=1)
out['up_norm_10a']=M['upcap_10a'].astype(float)/b
out['dn_norm_10a']=M['dncap_10a'].astype(float)/b
out['up_norm_3a']=M['upcap_3a'].astype(float)/b
out['dn_norm_3a']=M['dncap_3a'].astype(float)/b
upleg=lvl.loc[peak]/lvl.loc[low]-1; spyup=ml[peak]/ml[low]-1
out['upleg_ret']=upleg; out['upleg_exc']=upleg-b*spyup
out['dnleg_ret']=M['ret_zirve'].astype(float); out['dnleg_exc']=M['exc_zirve'].astype(float)
out['maxdd']=M['maxdd'].astype(float)
pd.set_option('display.width',250)
print(out.round(2).to_string())
out.to_csv('data/sector_extra.csv')
# Dec 10 day
print('Dec10 returns:'); print((bask.loc['2026-12-10']*100).round(1).to_string()); print('SPY',round(spy.loc['2026-12-10']*100,2))
# short-history stocks: common window from 2026-06-12
s0='2026-06-12'
for t in ['CBRS','SPCX','FPS']:
    d=pd.concat([r[t].loc[s0:],spy.loc[s0:]],axis=1).dropna()
    print(t,len(d),'beta since',s0,round(np.cov(d.iloc[:,0],d.iloc[:,1])[0,1]/d.iloc[:,1].var(),2))
