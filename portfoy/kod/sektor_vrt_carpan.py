"""Enes sorusu (16.12.2026): VRT çarpan düşüşü sektör/tema düşüşüyle aynı mı? Fiyat değişimi veri/closes.csv (+ETN/GEV UW 1Y kapanış, elle), EPS revizyonu AV (90 gün önce -> şimdi).
Çarpan değişimi = (1+fiyat getirisi)/(1+EPS revizyonu)-1  (ileri F/K'nın yaklaşık değişimi; EPS revizyonu yalnız VRT/ETN/GEV için var)."""
import csv, os
V = os.path.join(os.path.dirname(__file__), '..', 'veri')
rows = list(csv.DictReader(open(os.path.join(V,'closes.csv'))))
px = {t:{r['']:float(r[t]) for r in rows if r.get(t)} for t in rows[0] if t}
px['ETN'] = {'2026-05-14':408.10,'2026-09-16':397.80,'2026-12-14':317.45,'2026-08-12':459.96}
px['GEV'] = {'2026-05-14':1090.53,'2026-09-16':925.09,'2026-12-14':703.58,'2026-06-30':1174.86}
EPSREV = {'VRT':(9.10,9.91,'oturum 1 notu 90 gün'),'ETN':(16.1327,16.4665,'AV 16.12'),'GEV':(24.583,26.2471,'AV 16.12')}
def r(t,a,b): return (px[t][b]/px[t][a]-1)*100 if a in px[t] and b in px[t] else None
out=[]
for t in ['VRT','NVT','ETN','GEV','BE','VICR','CIEN','COHR','AVGO','DELL','SMH','QQQ','SPY']:
    for (a,b,ad) in [('2026-05-14','2026-12-14','zirveden bugune (14.05-14.12)'),('2026-09-16','2026-12-14','son 90 gun (16.09-14.12)')]:
        pr = r(t,a,b)
        if pr is None: continue
        e = EPSREV.get(t)
        eps = None if (e is None or ad.startswith('zirve')) else (e[1]/e[0]-1)*100
        mult = None if eps is None else ((1+pr/100)/(1+eps/100)-1)*100
        out.append(dict(hisse=t,pencere=ad,fiyat_getiri_pct=round(pr,1),eps2027_revizyon_pct=None if eps is None else round(eps,1),ileri_fk_degisim_pct=None if mult is None else round(mult,1)))
with open(os.path.join(V,'sektor_vrt_carpan_kiyas.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for o in out: print(o)
# VRT'nin kendi tepesi: 376.23 (14.05 kapanış, Trefis) -> 171.5; peer ortalaması (VRT hariç AI donanım/elektrik)
import statistics
for pen in ['zirveden bugune (14.05-14.12)','son 90 gun (16.09-14.12)']:
    g=[o['fiyat_getiri_pct'] for o in out if o['pencere']==pen and o['hisse'] in ('NVT','ETN','GEV','BE','VICR','CIEN','COHR','AVGO','DELL')]
    print(pen,'peer medyan',round(statistics.median(g),1),'n',len(g))
# VRT'nin beta ile beklenen düşüş: SPY ve SMH düşüşü x beta
for t,b in [('VRT',2.8)]:
    for pen,(a,c) in {'zirve':('2026-05-14','2026-12-14'),'90g':('2026-09-16','2026-12-14')}.items():
        print(pen,'SPY',round(r('SPY',a,c),1),'SMH',round(r('SMH',a,c),1),'QQQ',round(r('QQQ',a,c),1),'VRT',round(r('VRT',a,c),1))
