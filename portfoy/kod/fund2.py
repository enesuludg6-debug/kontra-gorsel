import json,glob,re,sys
sys.path.insert(0,'/home/claude')
D='/tmp/claude-tool-results/f67f3445-3776-52fc-9bc0-4255c5d7385b/'
def load(p):
    s=open(p).read()
    if p.endswith('.json'):
        try: s=json.loads(s)[0]['text']
        except Exception: pass
    i=s.find('{'); 
    try: return json.loads(s[i:])
    except Exception: return None
BD={}; AV={}
for p in glob.glob(D+'*'):
    if 'Docs' in p or 'ohlc' in p or 'TREASURY' in p or p.endswith('.png'): continue
    d=load(p)
    if not isinstance(d,dict): continue
    if 'general' in d and d['general']:
        BD[d['general'][0]['ticker']]=d
    elif 'symbol' in d and d.get('quarterlyReports'):
        q=d['quarterlyReports'][0]
        if 'totalAssets' in q: AV[(d['symbol'],'bal')]=d
        elif 'operatingCashflow' in q: AV[(d['symbol'],'cf')]=d
json.dump({'bd':sorted(BD),'av':sorted(map(list,AV))},open('/tmp/idx.json','w'))
f=lambda x: float(x) if x not in (None,'None','') else None
def ttm(rows,key):
    rows=[r for r in rows if r.get(key) not in (None,'')]
    if not rows: return None
    L=rows[-1]; 
    if L['formtype'].startswith('10-K'): return f(L[key])
    from datetime import date
    ld=date.fromisoformat(L['report_period_end_date'])
    K=[r for r in rows if r['formtype'].startswith('10-K') and r['report_period_end_date']<L['report_period_end_date']]
    if not K: return None
    K=K[-1]
    P=[r for r in rows if abs((date.fromisoformat(r['report_period_end_date'])-ld).days+365)<20]
    if not P: return None
    return f(L[key])+f(K[key])-f(P[0][key])
out={}
for t,d in BD.items():
    g=sorted([r for r in d['general'] if r.get('report_period_end_date')],key=lambda r:r['report_period_end_date'])
    L=g[-1]
    rev=[r for r in d['rev_breakdown'] if r['members']==[] and r['period_months']==3]
    rq={}
    for r in rev: rq[r['report_date']]=f(r['value'])
    ks=sorted(rq)[-8:]
    rev4=sum(rq[k] for k in ks[-4:]) if len(ks)>=4 else None
    revp=sum(rq[k] for k in ks[-8:-4]) if len(ks)>=8 else None
    ni4=sum(f(r['net_income_loss']) for r in g[-4:] if r.get('net_income_loss')) if len(g)>=4 else None
    sh=[f(r['shares_outstanding']) for r in g if r.get('shares_outstanding')]
    ppe=[(r['report_period_end_date'],f(r['property_plant_and_equipment'])) for r in g if r.get('property_plant_and_equipment')]
    o=dict(date=L['report_period_end_date'],ta=f(L['total_assets']),tl=f(L['total_liabilities']),ca=f(L['total_current_assets']),
           cash=(f(L.get('cash_and_cash_equivalents')) or 0)+(f(L.get('short_term_investments')) or 0),
           rev_ttm=rev4,rev_g=(rev4/revp-1) if rev4 and revp else None,lastq=ks[-1] if ks else None,
           ni_ttm=ni4,ocf_ttm=ttm(g,'net_cash_provided_by_operating_activities'),da_ttm=ttm(g,'depreciation_and_amortization'),
           sh_now=sh[-1] if sh else None,sh_2y=sh[-9] if len(sh)>=9 else (sh[0] if sh else None),
           ppe_now=ppe[-1][1] if ppe else None,ppe_1y=ppe[-5][1] if len(ppe)>=5 else None,price=f(L.get('share_price')))
    out[t]=o
for (t,k),d in AV.items():
    if k!='bal': continue
    q=d['quarterlyReports'][0]
    out.setdefault(t,{}).update(av_date=q['fiscalDateEnding'],cl=f(q['totalCurrentLiabilities']),re=f(q['retainedEarnings']),
      debt=f(q.get('shortLongTermDebtTotal')) or ((f(q.get('longTermDebt')) or 0)+(f(q.get('shortTermDebt')) or 0)),
      av_ta=f(q['totalAssets']),av_tl=f(q['totalLiabilities']),av_ca=f(q['totalCurrentAssets']),
      av_cash=f(q.get('cashAndShortTermInvestments')),eq=f(q['totalShareholderEquity']))
for (t,k),d in AV.items():
    if k!='cf': continue
    qs=d['quarterlyReports'][:4]
    try:
        out.setdefault(t,{}).update(av_ocf4=sum(f(q['operatingCashflow']) for q in qs),av_capex4=sum(f(q['capitalExpenditures']) for q in qs),av_cf_date=qs[0]['fiscalDateEnding'])
    except Exception as e: pass
if __name__=="__main__": json.dump(out,open('/home/claude/data/fund2.json','w'),indent=0)
print(sorted(BD)); print(sorted(set(t for t,k in AV)))
