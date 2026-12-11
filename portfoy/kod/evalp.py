import pandas as pd,numpy as np,json
rng=np.random.default_rng(7)
px=pd.read_csv('/home/claude/data/closes.csv',index_col=0,parse_dates=True).loc['2026-02-05':]
sm=pd.read_csv('/home/claude/data/stock_metrics.csv',index_col=0)
r=px.pct_change(fill_method=None).iloc[1:]
r['CBRS']=r['CBRS'].fillna(r['AVGO']*sm.loc['CBRS','beta_med']/sm.loc['AVGO','beta_med'])
spy=r['SPY']; wk=(1+r).resample('W-FRI').prod()-1; wk=wk.iloc[1:]
S=pd.read_csv('/home/claude/data/stageA_scores.csv',index_col=0)
def stats(w):
    w=pd.Series(w)/100; t=list(w.index); cash=1-w.sum()
    pr=(r[t]*w).sum(1); pw=(wk[t]*w).sum(1); ws=wk['SPY']
    def beta(n):
        a=pr.iloc[-n:]; b=spy.iloc[-n:]; return np.cov(a,b)[0,1]/b.var()
    bm=np.median([beta(n) for n in (21,42,63,105,147,len(pr))])
    up=pw[ws>0].mean()/ws[ws>0].mean(); dn=pw[ws<0].mean()/ws[ws<0].mean()
    cum=(1+pr).cumprod(); mdd=(cum/cum.cummax()-1).min()
    def leg(a,b):
        x=(1+pr.loc[a:b].iloc[1:]).prod()-1; m=(1+spy.loc[a:b].iloc[1:]).prod()-1; return x-bm*m, x
    ul,ux=leg('2026-03-30','2026-10-06'); dl,dx=leg('2026-10-06','2026-12-10')
    bu=pd.Series({k:S.loc[k,'beta_up'] if k in S.index else sm.loc[k,'beta_med'] for k in t}); bd=pd.Series({k:S.loc[k,'beta_dn'] if k in S.index else sm.loc[k,'beta_med'] for k in t})
    sc={'baz':(w*bu).sum()*.14,'boga':(w*bu).sum()*.34,'ayi':(w*bd).sum()*-.19}
    # bootstrap 52w, 4w blocks
    P=pw.values; n=len(P); paths=[]
    for _ in range(10000):
        st=rng.integers(0,n-3,13); seq=np.concatenate([P[s:s+4] for s in st]); paths.append(seq)
    paths=np.array(paths); tot=np.prod(1+paths,1)-1
    cp=np.cumprod(1+paths,1); dd=(cp/np.maximum.accumulate(cp,1)-1).min(1)
    return dict(beta=bm,upb=up/bm,dnb=dn/bm,asym=up/dn,mdd=mdd,upleg_exc=ul,upleg=ux,dnleg_exc=dl,dnleg=dx,**sc,
                exp=.5*sc['baz']+.2*sc['boga']+.3*sc['ayi'],idx_m10=bm*-.10,
                boot_pct=np.percentile(tot,[5,25,50,75,95]).round(3).tolist(),p_dd40=float((dd<-.40).mean()))
P={
 'a_rec':{'ALAB':10,'CRDO':9.5,'SITM':2.5,'CIEN':10,'VRT':10,'VICR':2,'NVT':8,'AVGO':10,'DELL':8.5,'CLS':8,'AMZN':5,'META':5.5,'MELI':2},
 'b_rec':{'ALAB':13,'CRDO':7,'COHR':4,'CIEN':16,'VRT':12.5,'NVT':5.5,'AVGO':16,'DELL':10.5,'CLS':4.5,'AMZN':6,'META':5},
 'mevcut':{k:100/7 for k in ['CBRS','RKLB','VRT','DOCN','BE','COHR','SITM']},
 'esit_hedef':{**{k:5 for k in ['ALAB','CRDO','SITM','SMTC']},**{k:10 for k in ['COHR','CIEN']},**{k:3.6 for k in ['VRT','BE','FPS','VICR','NVT']},'AVGO':12,'CBRS':4,**{k:5 for k in ['DELL','CLS','PENG']},**{k:11/3 for k in ['AMZN','META','MELI']}},
}
out={k:stats(v) for k,v in P.items()}
json.dump(out,open('evalp.json','w'),indent=1,default=float)
for k,v in out.items(): print(k,{a:(round(b,3) if isinstance(b,float) else b) for a,b in v.items()})
# risk contribution & corr for recs
for k in ('a_rec','b_rec'):
    w=pd.Series(P[k])/100; C=r[w.index].cov()*252; pv=w@C@w; rc=w*(C@w)/pv
    print(k,'riskkatkı',(rc*100).round(1).sort_values(ascending=False).head(5).to_dict())
    cr=wk[w.index].corr(); pairs=sorted([(cr.iloc[i,j],cr.index[i],cr.columns[j]) for i in range(len(cr)) for j in range(i+1,len(cr))],reverse=True)[:5]
    print(k,'korr',[(a,b,round(c,2)) for c,a,b in pairs])
