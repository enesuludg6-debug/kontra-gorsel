import pandas as pd,numpy as np,json
m=pd.read_csv('data/stageA_meas.csv',index_col=0); s=pd.read_csv('data/survival.csv',index_col=0); o=json.load(open('data/fund2.json'))
G=pd.read_csv('data/hisse_senaryo_puan.csv',index_col=1)[['sec','baz','ayi','boga']]
adj={'COHR':('ayi',4,3,'Q1 FY27 işletme nakdi −92,7 mn $, yatırım harcaması 775,5 mn $, borç 4,35 mr $: büyümeyi dış finansmanla taşıyor (Quartr, UW)'),
     'PENG':('ayi',3,2,'Son 12 ay net kâr +181 mn $ iken işletme nakdi −152 mn $ (kırmızı bayrak 1), borç 0,85 mr $ > nakit 0,65 mr $ (UW, AV)')}
for t,(k,a,b,_) in adj.items(): G.loc[t,k]=b
G['uyg']=5*(.5*G.baz+.3*G.ayi+.2*G.boga)
C=m.index.tolist(); rows=[]
for t in C:
    v=o.get(t,{}); x=s.loc[t] if t in s.index else None
    g=v.get('rev_g'); ni=v.get('ni_ttm'); rev=v.get('rev_ttm'); ocf=v.get('ocf_ttm') or v.get('av_ocf4')
    q=0
    q+= 4 if g and g>.5 else 3 if g and g>.3 else 2 if g and g>.15 else (2 if g is None else 1)
    mg=ni/rev if ni and rev else None
    q+= 4 if mg and mg>.25 else 3 if mg and mg>.12 else 2 if mg and mg>.05 else (1 if mg and mg>0 else (2 if mg is None and t in('FPS','CLS') else 0))
    cc=ocf/ni if ocf and ni and ni>0 else None
    q+= 4 if cc and cc>1.1 else 3 if cc and cc>.8 else 2 if cc and cc>.5 else (2 if cc is None and ocf and ocf>0 else 0)
    debt=x['debt_B'] if x is not None else 0; cash=x['cash_B'] if x is not None else 0
    big=t in('AMZN','META','AVGO','MELI')  # borç verisi yok, yatırım notu
    q+= 4 if (debt<=cash) or big and t!='MELI' else (3 if t=='MELI' else (2 if debt<=cash+ (ocf or 0)/1e9*2 else 0))
    dil=x['dil2y'] if x is not None else None
    q+= 4 if dil is not None and dil<.03 else 3 if dil is not None and dil<.08 else 2 if dil is not None and dil<.15 else (1 if dil is not None and dil<.3 else 0)
    mc=x['mc_B'] if x is not None else None
    earn=(ni or 0)/1e9 if ni and ni>0 else None
    pe=mc/earn if mc and earn else (mc/(ocf/1e9) if mc and ocf and ocf>0 else None)
    peg=pe/(g*100) if pe and g and g>0 else None
    p= 3 if pe is None else (20 if peg and peg<.5 else 15 if peg and peg<1 else 10 if peg and peg<1.5 else 6 if peg and peg<2.5 else 2 if peg else 8)
    rows.append(dict(t=t,kalite=q,fiyat=p,pe=round(pe,1) if pe else None,peg=round(peg,2) if peg else None))
F=pd.DataFrame(rows).set_index('t'); F['temel']=F.kalite+F.fiyat
D=m.join(F).join(G)
rk=lambda c: D[c].rank(pct=True)
D['asym_s']=(.5*rk('dn_leg')+.25*rk('asym10')+.25*rk('asym3'))
D['rs_s']=pd.concat([rk('rs1'),rk('rs3'),rk('rs6')],axis=1).mean(axis=1)
D['bilesik']=100*(.4*D.uyg/50+.3*D.temel/40+.2*D.asym_s+.1*D.rs_s)
D=D.sort_values('bilesik',ascending=False)
print(D[['sec','uyg','kalite','fiyat','temel','pe','peg','asym_s','rs_s','bilesik','beta','beta_up','beta_dn']].round(2).to_string())
D.to_csv('data/stageA_scores.csv'); json.dump({k:list(v) for k,v in adj.items()},open('data/adj.json','w'),ensure_ascii=False)
