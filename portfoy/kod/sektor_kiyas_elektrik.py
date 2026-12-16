"""Sektör oturum 4 (elektrik/enerji/soğutma, 16.12.2026): finansal kıyas tablosu.
Girdi: UW çeyreklik gelir/bilanço/nakit akışı (kod/sektor_kiyas_yukle.py ile çıkarılan json; ekrandan elle girilenler aşağıda HAM),
UW get_company_info (fiyat, beta, piyasa değeri; 16.12), AV GEV EPS (16.12), veri/stock_metrics.csv (yakalama), veri/goreceli_guc.csv.
Çıktı: veri/sektor_kiyas_elektrik.csv. Tüm tutarlar mn $. TTM = 2026-09-30'a biten 4 çeyrek."""
import json, csv, sys, os
ham = json.load(open(sys.argv[1])); V = os.path.join(os.path.dirname(__file__), '..', 'veri')
D = ['2025-09-30','2025-12-31','2026-03-31','2026-06-30','2026-09-30']; PY = '2024-09-30'
def mn(x): return None if x in (None,'') else float(x)/1e6
Q = {}
def put(t, d, **k): Q.setdefault(t, {}).setdefault(d, {}).update(k)
# ---- UW kayıtlı dosyalar
for t in ['ETN','PWR','VICR','MOD','NVT','BE','VRT']:
    for kind, dd in ham[t].items():
        for d, r in dd.items():
            if kind=='IS': put(t,d,rev=mn(r['total_revenue']),gp=mn(r['gross_profit']),oi=mn(r['operating_income']),cogs=mn(r['cost_of_revenue']),ni=mn(r['net_income']))
            if kind=='BS': put(t,d,inv=mn(r['inventory']),cash=mn(r['cash_and_short_term_investments']),debt=mn(r['short_long_term_debt_total']),recv=mn(r['current_net_receivables']),sh=mn(r['common_stock_shares_outstanding']))
            if kind=='CF': put(t,d,ocf=mn(r['operating_cashflow']),capex=mn(r['capital_expenditures']),da=mn(r['depreciation_depletion_and_amortization']),sbc=mn(r['stock_based_compensation']))
# ---- elle girilenler (UW ekran çıktısı, 16.12.2026)
def h(t, rows, keys):
    for d, *v in rows: put(t, d, **dict(zip(keys, v)))
IS = ['rev','gp','oi']
h('VRT',[('2024-09-30',2073.5,756.4,371.6),('2025-09-30',2675.8,1010.7,516.7),('2025-12-31',2880.0,1121.4,579.9),('2026-03-31',2649.5,999.7,440.1),('2026-06-30',3274.3,1234.9,637.9),('2026-09-30',4312.8,1643.4,983.8)],IS)
for d,c,x in [('2025-12-31',1758.6,445.6),('2026-03-31',1649.8,390.1),('2026-06-30',2039.4,497.8),('2026-09-30',2669.4,764.5),('2025-09-30',1665.1,398.5),('2024-09-30',1317.1,176.6)]: put('VRT',d,cogs=c,ni=x)
h('VRT',[('2025-12-31',978.9,95.0,88.3),('2026-03-31',766.8,114.0,107.7),('2026-06-30',1099.8,174.5,115.8),('2026-09-30',794.0,139.1,107.9)],['ocf','capex','da'])
h('NVT',[('2024-09-30',782.0,311.1,133.2),('2025-09-30',1054.0,394.7,166.3),('2025-12-31',1066.7,388.9,163.8),('2026-03-31',1242.0,445.6,201.7),('2026-06-30',1471.3,558.0,300.7),('2026-09-30',1514.9,542.9,282.3)],IS)
for d,c,x in [('2025-12-31',677.8,118.8),('2026-03-31',796.4,140.7),('2026-06-30',913.3,215.9),('2026-09-30',972.0,202.4),('2025-09-30',659.3,121.2)]: put('NVT',d,cogs=c,ni=x)
h('GEV',[('2024-09-30',8913,1109,-359),('2025-09-30',9969,1898,366),('2025-12-31',10956,2321,601),('2026-03-31',9339,1781,179),('2026-06-30',11104,2361,655),('2026-09-30',12642,3107,1394)],IS)
for d,c,x in [('2025-12-31',8635,3664),('2026-03-31',7557,4745),('2026-06-30',8743,668),('2026-09-30',9536,1291),('2025-09-30',8071,452)]: put('GEV',d,cogs=c,ni=x)
h('GEV',[('2025-12-31',2480,671,230),('2026-03-31',5188,397,342),('2026-06-30',5492,386,417),('2026-09-30',6057,647,439)],['ocf','capex','da'])
h('GEV',[('2025-09-30',9221,7945,1059),('2026-09-30',13045,16764,2826)],['inv','cash','debt'])
h('BE',[('2024-09-30',330.4,83.6,-9.7),('2025-09-30',519.0,151.7,7.8),('2025-12-31',777.7,239.9,87.5),('2026-03-31',751.1,225.5,72.2),('2026-06-30',1065.4,355.6,182.2),('2026-09-30',1235.8,417.1,225.4)],IS)
for d,c,x in [('2025-12-31',537.8,1.1),('2026-03-31',525.5,70.7),('2026-06-30',709.8,196.3),('2026-09-30',818.7,250.3),('2025-09-30',367.4,-23.1)]: put('BE',d,cogs=c,ni=x)
h('FPS',[('2024-09-30',154.0,66.4,22.6),('2025-09-30',283.3,84.7,31.2),('2025-12-31',296.4,88.2,20.1),('2026-03-31',378.7,117.9,61.8),('2026-06-30',461.7,206.8,69.4),('2026-09-30',478.6,158.3,79.2)],IS)
for d,c,x in [('2025-12-31',208.2,0.2),('2026-03-31',260.9,18.3),('2026-06-30',254.9,53.3),('2026-09-30',320.3,48.2),('2025-09-30',198.5,10.0)]: put('FPS',d,cogs=c,ni=x)
h('FPS',[('2025-12-31',3.3,26.5,16.4),('2026-03-31',29.2,28.2,20.8),('2026-06-30',50.4,31.3,16.5),('2026-09-30',136.1,31.7,13.7)],['ocf','capex','da'])
h('FPS',[('2025-09-30',143.9,81.4,628.1),('2026-09-30',346.2,199.9,703.9)],['inv','cash','debt'])
FIY = {'FPS':'1Y'}
# ---- fiyat / beta / piyasa değeri (UW get_company_info 16.12.2026)
P = {'VRT':(171.5,2.78,64775),'NVT':(109.5,2.17,17664),'ETN':(310.0,1.78,119013),'GEV':(717.0,1.91,186904),'PWR':(589.19,1.80,87590),'BE':(182.6,4.09,52674),'FPS':(21.30,3.50,5743),'VICR':(126.8,3.63,4365),'MOD':(253.75,2.18,13469)}
# ---- ileri EPS (ad, değer, kaynak/not)
EPS = {'VRT':(9.91,'2027 konsensüs (oturum 1-3 notu)'),'NVT':(6.77,'2027 stockanalysis 10.2026 (ESKİ)'),'ETN':(16.47,'2027 konsensüs AV 14.12; şirket düzeltilmiş EPS, satın alma amortismanı zaten hariç'),
 'GEV':(26.25,'2027 konsensüs AV 16.12 (23 analist; 90 gün önce 24.58)'),'PWR':(18.10,'2026 rehberi (2027 yok)'),'BE':(3.25,'2026 rehberi (2027 yok)'),'FPS':(1.37,'FY27 (Haz-27) EPS defter'),'VICR':(None,'doğrulanamadı'),'MOD':(None,'doğrulanamadı')}
org = {'VRT':'Q3 organik +%55','NVT':'2026 organik %38-39 (Q3 toplam +%44)','ETN':'2026 organik %13-15 (Q3 toplam +%28)','GEV':'Q3 organik +%18 (toplam +%27)','PWR':'doğrulanamadı (Q3 toplam +%57)','BE':'organik/satın alma ayrımı yok (tek ürün)','FPS':'doğrulanamadı','VICR':'organik (satın alma yok) ~ toplam','MOD':'DC segmenti +%95; toplam organik doğrulanamadı'}
rows = []
def ttm(t, k):
    v = [Q[t].get(d,{}).get(k) for d in D[1:]]; return None if any(x is None for x in v) else sum(v)
for t in ['VRT','NVT','ETN','GEV','PWR','BE','FPS','VICR','MOD']:
    q3, q3p = Q[t][D[4]], Q[t][D[0]]; q3pp = Q[t][PY]
    g_yoy = (q3['rev']/q3p['rev']-1)*100
    gm, gmp = q3['gp']/q3['rev']*100, q3p['gp']/q3p['rev']*100
    om, omp = q3['oi']/q3['rev']*100, q3p['oi']/q3p['rev']*100
    rev_t = ttm(t,'rev'); gp_t = ttm(t,'gp'); oi_t = ttm(t,'oi')
    # ETN: Q3 D&A eksik -> TTM EBITDA için CF D&A'sı olan çeyrekleri kullan
    da_t = ttm(t,'da'); ebitda = None if da_t is None else oi_t+da_t
    ocf, capex = ttm(t,'ocf'), ttm(t,'capex')
    if t=='GEV':  # 2026 çeyrekleri kümülatif görünüyor (Q1 5188 > Q2'nin artışı); 9A=6057 OCF; Q4'25 2480
        ocf = 2480 + 6057; capex = 671+397+386+647
    fcf = None if ocf is None else ocf-capex
    nd = q3['debt']-q3['cash'] if q3.get('debt') is not None else None
    cogs3, cogs3p = q3['cogs'], q3p['cogs']
    dio = q3['inv']/cogs3*91.25; diop = q3p['inv']/cogs3p*91.25
    inv_rev = q3['inv']/(q3['rev']*4)*100; inv_revp = q3p['inv']/(q3p['rev']*4)*100
    price, beta, mc = P[t]
    ev = mc + (nd if nd is not None else 0)
    pe_ttm = mc/ttm(t,'ni') if ttm(t,'ni') and ttm(t,'ni')>0 else None
    eps, enote = EPS[t]
    rows.append(dict(hisse=t, gelir_Q3_mn=round(q3['rev']), gelir_buyume_yoy_pct=round(g_yoy,1), organik=org[t],
      brut_marj_Q3=round(gm,1), brut_marj_yoy_bp=round((gm-gmp)*100), faaliyet_marj_Q3=round(om,1), faaliyet_marj_yoy_bp=round((om-omp)*100),
      brut_marj_TTM=round(gp_t/rev_t*100,1), faaliyet_marj_TTM=round(oi_t/rev_t*100,1),
      fcf_marj_TTM_pct=None if fcf is None else round(fcf/rev_t*100,1), fcf_TTM_mn=None if fcf is None else round(fcf),
      net_borc_mn=None if nd is None else round(nd), favok_TTM_mn=None if ebitda is None else round(ebitda), net_borc_favok=None if (nd is None or not ebitda) else round(nd/ebitda,2),
      stok_gunu_Q3=round(dio), stok_gunu_yil_once=round(diop), stok_yoy_pct=round((q3['inv']/q3p['inv']-1)*100), stok_satis_pct=round(inv_rev,1), stok_satis_yil_once_pct=round(inv_revp,1),
      fiyat=price, piyasa_degeri_mn=mc, ev_favok_TTM=None if not ebitda else round(ev/ebitda,1), fk_TTM_gaap=None if pe_ttm is None else round(pe_ttm,1),
      ileri_eps=eps, ileri_fk=None if eps is None else round(price/eps,1), eps_not=enote, beta_UW=beta))
# ETN: amortismanı da içeren (GAAP'a yakın) ileri F/K — tahmin: 10-Q'daki 3Ç amortisman 314 mn $ yıllık 1256, vergi %21, 388,5 mn hisse
am_ps = 314*4*(1-0.21)/388.5
for r in rows:
    if r['hisse']=='ETN': r['ileri_fk_amortisman_dahil']=round(310/(16.47-am_ps),1); r['eps_not']+= f'; amortisman dahil EPS tahmini {16.47-am_ps:.2f} (314 mn $/çeyrek x4, vergi %21, bizim hesap)'
# yakalama ve beta (veri/stock_metrics.csv; 3 yıllık yukarı/aşağı yakalama)
sm = {r['']:r for r in csv.DictReader(open(os.path.join(V,'stock_metrics.csv')))}
gg = {r['hisse']:r for r in csv.DictReader(open(os.path.join(V,'goreceli_guc.csv')))}
for r in rows:
    s = sm.get(r['hisse']); g = gg.get(r['hisse'])
    r['yukari_yakalama_3a']=None if not s else round(float(s['upcap_3a']),2); r['asagi_yakalama_3a']=None if not s else round(float(s['dncap_3a']),2)
    r['beta_252g_sistem']=None if not g else g['beta252']; r['goreceli_guc_skor']=None if not g else g['skor']
    r['asagi_yuzdelik']=None if not g else g['asagi_yuzdelik']
# eşdeğer mi?
ESD = {'VRT':'referans','NVT':'kısmen: sıvı soğutma+kasa/ısı çözümü; marj düşüyor, DC segmenti iyi','ETN':'hayır: çok segmentli, kamu hizmeti/endüstri ağırlığı; DC payı dolaylı','GEV':'hayır: üretim/şebeke, uzun döngü','PWR':'hayır: hizmet/EPC, düşük marj',
 'BE':'hayır: yerinde enerji, nakit yakıyor, beta 4','FPS':'kısmen: trafo/şalt (DC güç dağıtımı), yeni halka arz, zayıf geçmiş','VICR':'hayır: bileşen (güç modülü), marj %68','MOD':'kısmen: termal/sıvı soğutma, ama DC payı çeyreklik değişken'}
for r in rows: r['esdeger_mi']=ESD[r['hisse']]
cols = list(rows[0].keys()) + ['ileri_fk_amortisman_dahil']
cols = list(dict.fromkeys(cols))
with open(os.path.join(V,'sektor_kiyas_elektrik.csv'),'w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
for r in rows: print({k:r.get(k) for k in ['hisse','gelir_buyume_yoy_pct','brut_marj_Q3','brut_marj_yoy_bp','faaliyet_marj_Q3','faaliyet_marj_yoy_bp','fcf_marj_TTM_pct','net_borc_favok','stok_gunu_Q3','stok_gunu_yil_once','stok_satis_pct','stok_satis_yil_once_pct','ev_favok_TTM','fk_TTM_gaap','ileri_fk','yukari_yakalama_3a','asagi_yakalama_3a']})
print([ (r['hisse'],r.get('ileri_fk_amortisman_dahil')) for r in rows if r['hisse']=='ETN'])
