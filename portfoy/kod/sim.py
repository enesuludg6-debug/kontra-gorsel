import pandas as pd,numpy as np,json,sys
rng=np.random.default_rng(42)
px=pd.read_csv('/home/claude/data/closes.csv',index_col=0,parse_dates=True)
S=pd.read_csv('/home/claude/data/stageA_scores.csv',index_col=0)
START=sys.argv[1] if len(sys.argv)>1 else '2026-02-05'; MODE=sys.argv[2] if len(sys.argv)>2 else 'main'
U=['ALAB','CRDO','SITM','SMTC','COHR','CIEN','VRT','BE','FPS','VICR','NVT','AVGO','CBRS','DELL','CLS','PENG','AMZN','META','MELI']
p=px.loc[START:,U+['SPY']].copy()
r=p.pct_change(fill_method=None).iloc[1:]
proxied=[]
for t in U:
    if r[t].isna().any():
        b=S.loc[t,'beta']; src='AVGO' if t=='CBRS' else None
        fill=r[src]*b/S.loc[src,'beta']
        r[t]=r[t].fillna(fill); proxied.append(t)
spy=r['SPY']; R=r[U].values; T=len(r)
wkr=(1+r).resample('W-FRI').prod()-1; wkr=wkr.iloc[1:]
WK=wkr[U].values; ws=wkr['SPY'].values
# linear building blocks
def betas(n):
    x=R[-n:]; s=spy.values[-n:]; sc=s-s.mean(); return (x-x.mean(0)).T@sc/(sc@sc)
WIN=[21,42,63,105,147,T]; B=np.stack([betas(n) for n in WIN],1)
def capvec(WKs,wss):
    up=wss>0; dn=wss<0
    return WKs[up].mean(0)/wss[up].mean(), WKs[dn].mean(0)/wss[dn].mean()
UPc,DNc=capvec(WK,ws); UP3,DN3=capvec(WK[-13:],ws[-13:])
def legret(a,b):
    a=max(pd.Timestamp(a),p.index[0]); pa=p.loc[:a].iloc[-1]; pb=p.loc[:b].iloc[-1]
    rr=(pb[U]/pa[U]-1).values.copy()
    for t in proxied:  # use proxy-filled cumulative
        i=U.index(t); rr[i]=(1+r[t].loc[a:b].iloc[1:]).prod()-1
    return rr,(pb['SPY']/pa['SPY']-1)
UPL,UPLs=legret('2026-03-30','2026-10-06'); DNL,DNLs=legret('2026-10-06','2026-12-10')
uyg=S.loc[U,'uyg'].values/50; tem=S.loc[U,'temel'].values/40
bu=S.loc[U,'beta_up'].values; bd=S.loc[U,'beta_dn'].values
SC={'baz':.14,'boga':.34,'ayi':-.19}; PR={'baz':.5,'boga':.2,'ayi':.3}
scen={k:(bu if v>0 else bd)*v for k,v in SC.items()}
corr=pd.DataFrame(WK,columns=U).corr().values
hi_pairs=[(i,j) for i in range(len(U)) for j in range(i+1,len(U)) if corr[i,j]>0.8]
idx={t:i for i,t in enumerate(U)}
SECT={'bag':['ALAB','CRDO','SITM','SMTC'],'opt':['COHR','CIEN'],'ele':['VRT','BE','FPS','VICR','NVT'],'ai':['AVGO','CBRS'],'sun':['DELL','CLS','PENG'],'pla':['AMZN','META','MELI']}
SMALL={'VICR','PENG','FPS'}
def spec(kind):
    if kind=='b':
        tg={'bag':20,'opt':20,'ele':18,'ai':16,'sun':15,'pla':11}; ex=set(); lo,hi=4,20; cnt=(7,12); cash=0
    else:
        ex={'COHR','PENG','FPS','CBRS'}; add=6/64
        tg={'bag':20*(1+add),'opt':10,'ele':18*(1+add),'ai':10,'sun':15*(1+add),'pla':11*(1+add)}; lo,hi=2,10; cnt=(8,20); cash=10
    return tg,ex,lo,hi,cnt,cash
def project(w,mask,lo,hi,T_):
    # w rows sum to T_ over mask; enforce lo<=w<=hi on mask
    for _ in range(30):
        w=np.where(mask,np.clip(w,lo,hi),0)
        res=T_-w.sum(1,keepdims=True)
        free=mask&(((res>0)&(w<hi))|((res<0)&(w>lo)))
        fs=np.where(free,w,0).sum(1,keepdims=True)
        add=np.where(free, res*np.where(fs>0,w/np.maximum(fs,1e-12),0),0)
        w=w+add
        if np.abs(res).max()<1e-6: break
    return w
def gen(kind,N):
    tg,ex,lo,hi,cnt,cash=spec(kind); out=[]
    HI=np.array([ (4 if t=='CBRS' else (8 if t in SMALL else hi)) for t in U],float)
    LO=np.array([ (4 if t=='CBRS' else lo) for t in U],float)
    got=0
    while got<N:
        n=N*2; W=np.zeros((n,len(U)))
        for s,names in SECT.items():
            names=[x for x in names if x not in ex]; ii=[idx[x] for x in names]; T_=tg[s]
            k_ok=[k for k in range(1,len(ii)+1) if k*lo<=T_+1e-9 and sum(sorted(HI[ii])[-k:])>=T_-1e-9]
            ks=rng.choice(k_ok,n)
            sc=rng.random((n,len(ii))); rank=np.argsort(np.argsort(sc,1),1)
            mask=rank<ks[:,None]
            d=rng.gamma(1.0,1.0,(n,len(ii)))*mask; d=d/d.sum(1,keepdims=True)*T_
            d=project(d,mask,LO[ii][None,:],HI[ii][None,:],T_)
            W[:,ii]=d
        c=(W>1e-9).sum(1); ok=(c>=cnt[0])&(c<=cnt[1])
        ok&=np.all((W<=HI+1e-6)&((W<1e-9)|(W>=LO-1e-6)),1)
        for i,j in hi_pairs: ok&=(W[:,i]+W[:,j])<=25+1e-6
        rej=n-ok.sum(); out.append(W[ok]); got+=ok.sum()
    W=np.vstack(out)[:N]/100; return W,cash/100,rej
def metrics(W):
    bmed=np.median(W@B,1)
    up=W@UPc; dn=W@DNc; up3=W@UP3; dn3=W@DN3
    upl=W@UPL-bmed*UPLs; dnl=W@DNL-bmed*DNLs
    inv=W.sum(1)
    u=(W@uyg)/inv; te=(W@tem)/inv
    sc={k:W@v for k,v in scen.items()}; exp=sum(PR[k]*sc[k] for k in sc)
    mdd=np.empty(len(W))
    for a in range(0,len(W),20000):
        P=W[a:a+20000]@R.T; cum=np.cumprod(1+P,1); mdd[a:a+20000]=(cum/np.maximum.accumulate(cum,1)-1).min(1)
    return dict(beta=bmed,upb=up/bmed,dnb=dn/bmed,asym=up/dn,asym3=up3/dn3,upleg=upl,dnleg=dnl,uyg=u*50,temel=te*40,baz=sc['baz'],boga=sc['boga'],ayi=sc['ayi'],exp=exp,mdd=mdd)
nz=lambda x:(x-x.min())/(x.max()-x.min()+1e-12)
OBJ=sys.argv[3] if len(sys.argv)>3 else 'orig'
def score(m):
    if OBJ=='robust': return .55*nz(m['uyg'])+.45*nz(m['temel'])
    return .40*nz(m['uyg'])+.25*(.5*nz(m['asym'])+.5*nz(m['dnleg']))+.20*nz(m['temel'])+.15*nz(m['ayi'])
res={}
for kind in (['a','b'] if MODE=='main' else ['b']):
    W,cash,rej=gen(kind,200000); m=metrics(W); s=score(m)
    passc=(m['upb']>=.9)&(m['dnb']<=.9)
    order=np.argsort(-s)
    top=order[passc[order]][:2000] if OBJ=='robust' else order[:2000]
    freq=(W[top]>0).mean(0); avgw=W[top].mean(0)
    inout=[s[W[:,i]>0].mean()-s[W[:,i]==0].mean() if (W[:,i]==0).any() and (W[:,i]>0).any() else np.nan for i in range(len(U))]
    # recommended: mean of top1% among passing if enough
    toppass=[i for i in top if passc[i]]
    rec=avgw.copy()
    tg,ex,lo,hi,cnt,cash_=spec(kind)
    # drop tiny, renormalize within sector
    for sname,names in SECT.items():
        ii=[idx[x] for x in names if x not in ex]; v=rec[ii].copy(); keep=v>=lo/100*0.75
        HIs=np.array([(4 if U[i]=='CBRS' else (8 if U[i] in SMALL else hi)) for i in ii],float)
        LOs=np.array([(4 if U[i]=='CBRS' else lo) for i in ii],float)
        vv=np.where(keep,v,0); vv=vv/vv.sum()*tg[sname]
        vv=project(vv[None,:],keep[None,:],LOs[None,:],HIs[None,:],tg[sname])[0]
        rec[ii]=vv/100
    rec=np.round(rec*200)/200
    mr=metrics(rec[None,:]); 
    # split test (half1 select by half1 metrics, evaluate half2)
    h=T//2; 
    def half_metrics(W,sl):
        x=R[sl]; s_=spy.values[sl]; sc_=s_-s_.mean(); b_=W@((x-x.mean(0)).T@sc_/(sc_@sc_))
        wk_idx=wkr.index; d0,d1=r.index[sl][0],r.index[sl][-1]; msk=(wk_idx>=d0)&(wk_idx<=d1)
        u_,d_=capvec(WK[msk],ws[msk]); return W@u_/b_, W@d_/b_, b_
    u1,d1,b1=half_metrics(W,slice(0,h)); u2,d2,b2=half_metrics(W,slice(h,T))
    s1=.4*nz(m['uyg'])+.2*nz(m['temel'])+.4*(.5*nz(u1)+.5*nz(-d1))
    t1=np.argsort(-s1)[:2000]
    res[kind]=dict(n=len(W),rejected_last_batch=int(rej),cash=cash,pass_share=float(passc.mean()),
      top=dict(freq=dict(zip(U,freq.round(3))),avgw=dict(zip(U,(avgw*100).round(2))),inout=dict(zip(U,np.round(inout,4)))),
      top_stats={k:float(np.mean(v[top])) for k,v in m.items()},all_stats={k:float(np.mean(v)) for k,v in m.items()},
      top_pass_share=float(np.mean(passc[top])),
      rec=dict(zip(U,(rec*100).round(2))),rec_stats={k:float(v[0]) for k,v in mr.items()},
      split=dict(top_h1_upb_h2=float(u2[t1].mean()),all_upb_h2=float(u2.mean()),top_h1_dnb_h2=float(d2[t1].mean()),all_dnb_h2=float(d2.mean()),
                 top_h1_upb_h1=float(u1[t1].mean()),top_h1_dnb_h1=float(d1[t1].mean())),
      dist=dict(beta=np.percentile(m['beta'],[5,25,50,75,95]).round(2).tolist()))
    samp=rng.choice(len(W),4000,replace=False)
    np.savez(f'/home/claude/sim/{MODE}_{kind}_{OBJ}.npz',upb=m['upb'][samp],dnb=m['dnb'][samp],tupb=m['upb'][top],tdnb=m['dnb'][top],rec=rec)
res['meta']=dict(start=str(r.index[0].date()),end=str(r.index[-1].date()),days=T,weeks=len(ws),proxied=proxied,hi_pairs=[(U[i],U[j],round(corr[i,j],2)) for i,j in hi_pairs])
json.dump(res,open(f'/home/claude/sim/res_{MODE}_{OBJ}.json','w'),indent=1,default=float)
print(json.dumps(res['meta'])); 
for k in res:
    if k=='meta': continue
    print(k,res[k]['n'],'pass',round(res[k]['pass_share'],3),'toppass',res[k]['top_pass_share']); print(' rec',{a:b for a,b in res[k]['rec'].items() if b>0}); print(' recstats',{a:round(b,3) for a,b in res[k]['rec_stats'].items()}); print(' top',{a:round(b,3) for a,b in res[k]['top_stats'].items()}); print(' all',{a:round(b,3) for a,b in res[k]['all_stats'].items()}); print(' split',{a:round(b,3) for a,b in res[k]['split'].items()}); print(' freq',res[k]['top']['freq']); print(' inout',res[k]['top']['inout'])
