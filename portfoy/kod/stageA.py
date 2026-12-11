import pandas as pd,numpy as np,json
px=pd.read_csv('data/closes.csv',index_col=0,parse_dates=True)
C=['ALAB','CRDO','SITM','SMTC','COHR','CIEN','VRT','BE','FPS','VICR','NVT','AVGO','CBRS','DELL','CLS','PENG','AMZN','META','MELI']
r=px.pct_change(fill_method=None); spy=r['SPY']
wk=(1+r.fillna(0)).cumprod().resample('W-FRI').last().pct_change().iloc[1:]
# mask weeks before listing
first={t:px[t].first_valid_index() for t in C}
sm=pd.read_csv('data/stock_metrics.csv',index_col=0)
out=[]
for t in C:
    w=wk[t][wk.index>first[t]+pd.Timedelta(days=7)]; m=wk['SPY'].loc[w.index]
    up=m>0; dn=m<0
    bu=np.polyfit(m[up],w[up],1)[0]; bd=np.polyfit(m[dn],w[dn],1)[0]
    l=px[t]; 
    def leg(a,b):
        if l[:a].dropna().empty: return np.nan
        ra=l[b]/l[a]-1; rm=px['SPY'][b]/px['SPY'][a]-1; return ra-sm.loc[t,'beta_med']*rm
    out.append(dict(t=t,start=str(first[t].date()),n_w=len(w),beta=sm.loc[t,'beta_med'],beta_up=bu,beta_dn=bd,asym10=sm.loc[t,'asym_10a'],asym3=sm.loc[t,'asym_3a'],
      dn_leg=leg('2026-10-06','2026-12-10'),up_leg=leg('2026-03-30','2026-10-06'),maxdd=sm.loc[t,'maxdd'],
      rs1=l.iloc[-1]/l.iloc[-22]-1-(px['SPY'].iloc[-1]/px['SPY'].iloc[-22]-1)*sm.loc[t,'beta_med'],
      rs3=l.iloc[-1]/l.iloc[-64]-1-(px['SPY'].iloc[-1]/px['SPY'].iloc[-64]-1)*sm.loc[t,'beta_med'],
      rs6=(l.iloc[-1]/l.iloc[-127]-1-(px['SPY'].iloc[-1]/px['SPY'].iloc[-127]-1)*sm.loc[t,'beta_med']) if l.iloc[-127:].notna().all() else np.nan))
d=pd.DataFrame(out).set_index('t'); d.to_csv('data/stageA_meas.csv'); print(d.round(2).to_string())
