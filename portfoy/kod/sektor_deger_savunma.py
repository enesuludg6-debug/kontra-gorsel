#!/usr/bin/env python3
"""Savunma ve kamu güvenliği sepeti değerleme (30 §8 S6; sektör oturumu 2, 18.12.2026).
Girdi: /home/claude/scratch/sv2/px_<T>.json (Yahoo aylık 5y), cf_<T>.json (SEC companyfacts).
Çıktı: veri/sektor_deger_savunma.csv. İleri EPS konsensüsü elle (stockanalysis, tarihleri aşağıda).
Ölçüler: (1) ileri F/K = fiyat / 2027 konsensüs EPS (non-GAAP); (2) 5 yıllık GAAP F/K aralığı = çeyrek sonu fiyatı / TTM seyreltilmiş GAAP EPS
(ileri F/K geçmişi kamuya açık değil; bu yüzden aralık GAAP-TTM'dir ve ileri F/K ile aynı ölçü DEĞİLDİR); (3) ters DCF: ters_dcf.py'nin deger/ima işlevleri."""
import json, csv, sys, os, statistics as st
from datetime import date, datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ters_dcf import ima
S = '/home/claude/scratch/sv2'; V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'veri')
T = ["LMT","NOC","RTX","GD","LHX","HII","KTOS","AVAV","AXON","MSI"]
# konsensüs non-GAAP EPS (stockanalysis.com/forecast; sayfa tarihi parantezde): (EPS2026, EPS2027 ya da FY2027 AVAV/KTOS notu)
EPS = {"LMT":(30.68,33.33,"06.12"),"NOC":(29.81,30.00,"26.10"),"RTX":(7.25,7.87,"22.10"),"GD":(17.35,18.95,"10.11"),"LHX":(12.33,13.65,"23.11"),
       "HII":(18.50,21.01,"14.10"),"KTOS":(0.81,None,"22.10"),"AVAV":(3.26,None,"22.10 (FY27, nisan 2027 sonu)"),"AXON":(7.11,9.44,"09.11"),"MSI":(17.72,19.43,"20.10")}
def seri(F, ad, birim="USD"):
    for ns in ("us-gaap","dei"):
        if ad in F.get(ns,{}) and birim in F[ns][ad]["units"]: return F[ns][ad]["units"][birim]
    return []
def ceyrek(F, adlar, birim="USD"):
    """çeyreklik akış: (80-100 gün) kayıtlar; 4. çeyrek = yıl - 9 ay yok -> yıllık kayıttan 3 çeyrek çıkar."""
    for ad in adlar:
        v = [x for x in seri(F, ad, birim) if "start" in x and x.get("form") in ("10-Q","10-K")]
        if not v: continue
        son = {}
        for x in v: son[(x["start"], x["end"])] = x["val"]
        q = {}; yil = {}
        for (s,e),val in son.items():
            g = (date.fromisoformat(e)-date.fromisoformat(s)).days
            if 80<=g<=100: q[e]=val
            elif 350<=g<=380: yil[e]=(s,val)
        for e,(s,val) in yil.items():
            onceki = sorted([k for k in q if date.fromisoformat(s)<date.fromisoformat(k)<date.fromisoformat(e)])
            if e not in q and len(onceki)==3: q[e]=val-sum(q[k] for k in onceki)
        if q: return ad, q
    return None, {}

def kayitlar(F, adlar, birim="USD"):
    for ad in adlar:
        v = [x for x in seri(F, ad, birim) if "start" in x and x.get("form") in ("10-Q","10-K","10-K/A","10-Q/A")]
        if v:
            son = {}
            for x in sorted(v, key=lambda x: x.get("filed","")): son[(x["start"], x["end"])] = x["val"]
            return son
    return {}
def gun(a, b): return (date.fromisoformat(b)-date.fromisoformat(a)).days
def ttm_as(F, adlar, birim="USD", asof="9999-12-31"):
    """asof ve öncesindeki en son dönem sonunda TTM = son yıllık + güncel YTD - önceki yıl aynı YTD (YTD yoksa yıllık)."""
    k = kayitlar(F, adlar, birim)
    ends = sorted({e for (s,e) in k if e<=asof})
    for E in reversed(ends):
        # güncel dönem: E'de biten en uzun kayıt <= 290 gün ya da yıllık
        cand = [(s,e) for (s,e) in k if e==E]
        yil = [(s,e) for (s,e) in cand if 350<=gun(s,e)<=380]
        if yil: return k[yil[0]], E
        ytd = sorted([(gun(s,e),s,e) for (s,e) in cand if 80<=gun(s,e)<=290], reverse=True)
        if not ytd: continue
        d,s,e = ytd[0]
        fy = [(a,b) for (a,b) in k if 350<=gun(a,b)<=380 and abs(gun(b,s)-1)<=3]
        py = [(a,b) for (a,b) in k if abs(gun(b,e)-365)<=12 and abs(gun(a,s)-365)<=12]
        if fy and py: return k[fy[0]] + k[(s,e)] - k[py[0]], E
    return None, None

def ttm(q, ucu=None):
    ks = sorted(q); 
    if ucu: ks=[k for k in ks if k<=ucu]
    return sum(q[k] for k in ks[-4:]) if len(ks)>=4 else None, ks[-1] if ks else None
R = []
for t in T:
    F = json.load(open(f"{S}/cf_{t}.json"))["facts"]; P = json.load(open(f"{S}/px_{t}.json"))
    fiy = P["meta"]["regularMarketPrice"]; tz = datetime.fromtimestamp(P["meta"]["regularMarketTime"], timezone.utc).strftime("%Y-%m-%d")
    px = {datetime.fromtimestamp(a_, timezone.utc).strftime("%Y-%m"): c for a_,c in zip(P["ts"],P["c"]) if c}
    kk = kayitlar(F, ["EarningsPerShareDiluted"], "USD/shares")
    ends = sorted({e for (s_,e) in kk if e>="2021-12-31" and (80<=gun(s_,e)<=100 or 350<=gun(s_,e)<=380)})
    pe = []
    for e in ends:
        tt,_ = ttm_as(F, ["EarningsPerShareDiluted"], "USD/shares", e)
        fyt = px.get(e[:7])
        if tt and tt>0 and fyt: pe.append((e, fyt/tt))
    pes = [p for _,p in pe]
    REV = ["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","SalesRevenueNet","RevenueFromContractWithCustomerIncludingAssessedTax"]
    cands = [ttm_as(F, [a_]) for a_ in REV]; cands = [c for c in cands if c[0]]
    rev, son_ay = max(cands, key=lambda c: (c[1], c[0])) if cands else (None, None)
    ocf,_ = ttm_as(F, ["NetCashProvidedByUsedInOperatingActivities"])
    cap,_ = ttm_as(F, ["PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets"])
    eps_ttm,_ = ttm_as(F, ["EarningsPerShareDiluted"], "USD/shares")
    fcf = (ocf - (cap or 0)) if ocf is not None else None
    # pay sayısı (dei: EntityCommonStockSharesOutstanding son), net borç son bilanço
    sh = sorted(seri(F,"EntityCommonStockSharesOutstanding","shares"), key=lambda x:x["end"])[-1]["val"]/1e6
    def bil(ad):
        v = sorted([x for x in seri(F,ad) if x.get("form") in ("10-Q","10-K")], key=lambda x:(x["end"],x.get("filed","")))
        return (v[-1]["val"], v[-1]["end"]) if v else (None,None)
    nakit,ne = bil("CashAndCashEquivalentsAtCarryingValue")
    borc = 0.0
    for ad in ("LongTermDebtNoncurrent","LongTermDebtCurrent","ShortTermBorrowings","DebtCurrent","LongTermDebt"):
        v,e = bil(ad)
        if v and e==ne and ad!="LongTermDebt": borc += v
    if borc==0:
        v,e = bil("LongTermDebt"); borc = v or 0
    netborc = (borc - (nakit or 0))/1e6
    e26,e27,tarih = EPS[t]; ileri27 = fiy/e27 if e27 else None; ileri26 = fiy/e26
    marj0 = fcf/rev if (fcf is not None and rev) else None
    R.append(dict(t=t, fiyat=round(fiy,2), fiyat_tarih=tz, ileri_fk_2026=round(ileri26,1), ileri_fk_2027=round(ileri27,1) if ileri27 else "", eps_tarih=tarih,
                  gaap_fk_simdi=round(fiy/eps_ttm,1) if eps_ttm and eps_ttm>0 else "", gaap_fk_5y_min=round(min(pes),1) if pes else "", gaap_fk_5y_med=round(st.median(pes),1) if pes else "", gaap_fk_5y_max=round(max(pes),1) if pes else "",
                  ttm_gelir_mn=round(rev/1e6) if rev else "", ttm_fcf_mn=round(fcf/1e6) if fcf is not None else "", fcf_marj=round(marj0*100,1) if marj0 is not None else "", pay_mn=round(sh,1), net_borc_mn=round(netborc), son_ceyrek=son_ay, bilanco=ne))
# ters DCF: iskonto %9, 10 yıl, uç büyüme %3; başlangıç = TTM FCF marjı (negatifse 0), uç FCF marjı %8 ve %12 (SBC sonrası kabul; ters_dcf.py modeli)
for r in R:
    if r["ttm_gelir_mn"] != "":
        ev = r["fiyat"]*r["pay_mn"] + r["net_borc_mn"]; m0 = max(r["fcf_marj"],0)/100 if r["fcf_marj"]!="" else 0.0
        r["ev_mn"] = round(ev); r["ev_gelir"] = round(ev/r["ttm_gelir_mn"],2)
        for ad, mt in (("ima_buyume_uc8", 0.08), ("ima_buyume_uc12", 0.12), ("ima_buyume_ucmevcut", max(m0, 0.08))):
            g = ima(ev, r["ttm_gelir_mn"], m0, mt, 0.09, 0.03, 10); r[ad] = round(g*100,1) if g is not None else ">200"
NOT = {"LHX":"SEC gelir etiketi eski (TTM 2025-10-03'e kadar): ters DCF için 2026 konsensüs geliri $23,66 mr kullanıldı","HII":"SEC borç etiketi eski (2024-03): net borç kaba, ters DCF zayıf","GD":"SEC çeyreklik EPS yok: 5y aralık yalnız yıllık nokta (5)","KTOS":"2027 konsensüs yok (ücretli); GAAP F/K anlamsız","AVAV":"FY nisan sonu; FY2027 EPS 3,26; GAAP F/K anlamsız"}
for r in R:
    r["not"] = NOT.get(r["t"],"")
    if r["t"]=="LHX":
        ev = r["fiyat"]*r["pay_mn"] + r["net_borc_mn"]; m0 = r["fcf_marj"]/100
        for ad, mt in (("ima_buyume_uc8", 0.08), ("ima_buyume_uc12", 0.12), ("ima_buyume_ucmevcut", max(m0, 0.08))): r[ad] = round(ima(ev, 23660, m0, mt, 0.09, 0.03, 10)*100,1)
        r["ev_gelir"] = round(ev/23660,2)
f27 = {r["t"]: r["ileri_fk_2027"] for r in R if r["ileri_fk_2027"] != ""}
prim = [f27[t] for t in ("LMT","NOC","RTX","GD","LHX","HII")]
tum27 = list(f27.values()); tum26 = [r["ileri_fk_2026"] for r in R]
MED = dict(prim_2027=round(st.median(prim),1), sekiz_2027=round(st.median(tum27),1), on_2026=round(st.median(tum26),1))
print("MEDYAN", MED); R.append(dict(t="MEDYAN", **{"not": json.dumps(MED)}))
flds = list(R[0].keys()); 
for r in R:
    for k in r:
        if k not in flds: flds.append(k)
with open(f"{V}/sektor_deger_savunma.csv","w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=flds, lineterminator="\n"); w.writeheader(); w.writerows(R)
for r in R[:-1]: print({k:r.get(k) for k in ("t","fiyat","ileri_fk_2026","ileri_fk_2027","gaap_fk_simdi","gaap_fk_5y_min","gaap_fk_5y_med","gaap_fk_5y_max","ttm_gelir_mn","fcf_marj","net_borc_mn","ima_buyume_uc8","ima_buyume_uc12","ima_buyume_ucmevcut")})
