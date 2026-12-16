"""VRT kazanç kalitesi (40 §4-1, §7) ve takip göstergeleri. Kaynak: UW gelir/bilanço/nakit akışı tabloları (16.12.2026),
Q3 2026 basın bülteni ve 10-Q (8-K Ex.99.1, vrt-20260930.htm), Q1 basın bülteni, Q2/Q4 görüşme dökümleri.
Tutarlar mn $. Çeyrek = takvim çeyreği. Yalnız veri/temel_kalite.csv ve kpi_takip.csv'ye satır EKLER (kilitli)."""
import csv, fcntl, os, math
Q=["2024Q4","2025Q1","2025Q2","2025Q3","2025Q4","2026Q1","2026Q2","2026Q3"]
rev=[2346.4,2036.0,2638.1,2675.8,2880.0,2649.5,3274.3,4312.8]
cogs=[1476.2,1349.5,1741.5,1665.1,1758.6,1649.8,2039.4,2669.4]
opi=[459.0,290.7,442.4,516.7,579.9,440.1,637.9,983.8]   # GAAP faaliyet kârı
ni=[147.0,164.5,324.2,398.5,445.6,390.1,497.8,764.5]
sga=[361.6,346.3,395.6,414.3,461.6,456.7,494.4,556.9]
da=[71.0,71.6,73.3,75.4,88.3,107.7,115.8,107.9]  # nakit akışı tablosu amortisman
ocf=[425.2,303.3,322.9,508.7,978.9,766.8,1099.8,794.0]
capex=[63.4,38.8,45.9,46.7,95.0,114.0,174.5,139.1]
sbc=[8.8,11.2,13.3,14.2,7.2,17.0,13.8,19.7]
inv=[1244.4,1383.5,1413.3,1437.1,1456.5,1834.6,2522.7,3288.4]
ar=[2362.7,2310.5,2831.0,2810.7,3109.0,3148.7,3750.3,4379.7]
ap=[1316.4,1407.1,1605.1,1718.9,1756.4,1951.7,2473.1,3244.7]
ta=[9132.5,9451.1,10406.2,10816.3,12212.4,13400.1,15900.9,18174.5]
tca=[5101.8,5461.7,6302.0,6549.2,6819.5,7984.6,9984.9,12123.3]
tcl=[3097.0,3184.0,3614.5,3576.8,4407.0,5343.2,7243.0,8710.7]
tl=[6698.2,6784.7,7280.8,7307.6,8271.1,9155.2,11143.3,12672.5]
gw=[1321.1,1339.8,1374.1,1444.2,2033.7,2023.7,2283.3,2279.6]
intang=[1487.1,1462.7,1454.1,1507.8,1894.8,1806.0,1800.8,1736.1]
ltd=[2907.2,2904.1,2900.5,2897.6,2892.1,2922.2,2939.8,2925.1]
eq=[2434.3,2666.4,3125.4,3508.7,3941.3,4244.9,4757.6,5502.0]
re_=[-238.3,-88.0,222.0,606.3,1027.9,1394.1,1868.0,2608.5]
cash=[1227.6,1467.3,1640.8,1396.0,1728.4,2150.6,2810.6,3512.9]
shares=[386.5,390.1,389.8,390.3,391.7,392.1,392.7,392.7]
gaap_adj_gap=[None,None,None,None,None,110.8,100.1,103.1]  # düzeltilmiş - GAAP faaliyet kârı
adj_op=[None,None,None,595.6,None,550.9,738.0,1086.9]
adj_marj={ "2025Q1":0.165,"2025Q2":0.185,"2025Q3":0.223,"2026Q1":0.208,"2026Q2":0.226,"2026Q3":0.252}
org={ "2025Q4":0.19,"2026Q1":0.226,"2026Q2":0.18,"2026Q3":0.55}
rows=[]
def r(q,o,v): rows.append((q,o,v))
for i,q in enumerate(Q):
    r(q,"gelir_mn",rev[i]); r(q,"brut_marj_gaap",round((rev[i]-cogs[i])/rev[i],4))
    r(q,"faaliyet_marji_gaap",round(opi[i]/rev[i],4))
    r(q,"isletme_nakdi_mn",ocf[i]); r(q,"capex_mn",capex[i]); r(q,"fcf_mn",round(ocf[i]-capex[i],1))
    r(q,"ocf_net_kar",round(ocf[i]/ni[i],2)); r(q,"sbc_gelir",round(sbc[i]/rev[i],4))
    r(q,"fcf_sbc_sonrasi_mn",round(ocf[i]-capex[i]-sbc[i],1))
    r(q,"dso_gun",round(ar[i]/rev[i]*91,1)); r(q,"stok_gun",round(inv[i]/cogs[i]*91,1)); r(q,"dpo_gun",round(ap[i]/cogs[i]*91,1))
    r(q,"net_borc_mn",round(ltd[i]-cash[i],1))  # kaba: uzun vadeli borç - nakit (kısa vadeli yatırım hariç)
    r(q,"dilue_hisse_mn",shares[i])
    if q in adj_marj: r(q,"faaliyet_marji_duzeltilmis",adj_marj[q])
    if q in org: r(q,"organik_buyume",org[q])
    if gaap_adj_gap[i]: r(q,"gaap_duzeltilmis_fark_gelir",round(gaap_adj_gap[i]/rev[i],4))
def S(x,a,b): return sum(x[a:b+1])
for tag,a,b in [("TTM_2026Q3",4,7),("8C_2026Q3",0,7),("TTM_2025Q3",0,3)]:
    if tag=="TTM_2025Q3": continue
    r(tag,"ocf_net_kar",round(S(ocf,a,b)/S(ni,a,b),2))
    r(tag,"fcf_mn",round(S(ocf,a,b)-S(capex,a,b),1))
    r(tag,"sbc_gelir",round(S(sbc,a,b)/S(rev,a,b),4))
    r(tag,"fcf_sbc_sonrasi_mn",round(S(ocf,a,b)-S(capex,a,b)-S(sbc,a,b),1))
r("TTM_2026Q3","tahakkuk_orani",round((S(ni,4,7)-S(ocf,4,7))/((ta[3]+ta[7])/2),4))
r("TTM_2026Q3","capex_gelir",round(S(capex,4,7)/S(rev,4,7),4))
# stok nakit etkisi (UW): son 3 çeyrek -383.2? -> kaynaktan
inv_cf={"2026Q1":-384.2,"2026Q2":-663.8,"2026Q3":-766.9}
for k,v in inv_cf.items(): r(k,"stok_nakit_etkisi_mn",v)
r("9A_2026","stok_nakit_etkisi_mn",round(sum(inv_cf.values()),1))
# Beneish M (8 değişken), TTM 2026Q3 (t) / TTM 2025Q3 (t-1), dönem sonu bakiyeler; PPE yaklaşığı = TA - TCA - GW - intang
def ttm(x,k): return S(x,k-3,k)
t,p=7,3
sales_t,sales_p=ttm(rev,t),S(rev,0,3) if False else None
# t-1 TTM için 2024Q4..2025Q3 = indeks 0..3
sales_p=S(rev,0,3); sales_t=S(rev,4,7)
cogs_t,cogs_p=S(cogs,4,7),S(cogs,0,3)
gm_t,gm_p=(sales_t-cogs_t)/sales_t,(sales_p-cogs_p)/sales_p
dsri=(ar[t]/sales_t)/(ar[p]/sales_p)
gmi=gm_p/gm_t
ppe=lambda i: ta[i]-tca[i]-gw[i]-intang[i]
aqi=((1-(tca[t]+ppe(t))/ta[t])/(1-(tca[p]+ppe(p))/ta[p]))
sgi=sales_t/sales_p
dep_t=S(da,4,7)/(S(da,4,7)+ppe(t)); dep_p=S(da,0,3)/(S(da,0,3)+ppe(p)); depi=dep_p/dep_t
sgai=(S(sga,4,7)/sales_t)/(S(sga,0,3)/sales_p)
lvgi=((tcl[t]+ltd[t])/ta[t])/((tcl[p]+ltd[p])/ta[p])
tata=(S(ni,4,7)-S(ocf,4,7))/ta[t]
M=-4.84+0.920*dsri+0.528*gmi+0.404*aqi+0.892*sgi+0.115*depi-0.172*sgai+4.679*tata-0.327*lvgi
for n,v in [("beneish_dsri",dsri),("beneish_gmi",gmi),("beneish_aqi",aqi),("beneish_sgi",sgi),("beneish_depi",depi),("beneish_sgai",sgai),("beneish_lvgi",lvgi),("beneish_tata",tata),("beneish_m",M)]:
    r("TTM_2026Q3",n,round(v,3))
# Altman Z (üretim şirketi, piyasa değerli) 2026Q3
price=170.58; mve=price*392.7
ebit=S(opi,4,7)
Z=1.2*(tca[t]-tcl[t])/ta[t]+1.4*re_[t]/ta[t]+3.3*ebit/ta[t]+0.6*mve/tl[t]+1.0*sales_t/ta[t]
Zd=1.2*(tca[t]-tcl[t])/ta[t]+1.4*re_[t]/ta[t]+3.3*ebit/ta[t]+0.6*eq[t]/tl[t]+1.0*sales_t/ta[t]
r("2026Q3","altman_z_piyasa",round(Z,2)); r("2026Q3","altman_z_defter",round(Zd,2))
# Piotroski F (TTM t vs t-1)
roa_t=S(ni,4,7)/ta[t]; roa_p=S(ni,0,3)/ta[p]
F=0; det=[]
def chk(n,c):
    global F; F+=1 if c else 0; det.append((n,int(bool(c))))
chk("roa>0",roa_t>0); chk("ocf>0",S(ocf,4,7)>0); chk("droa>0",roa_t>roa_p); chk("ocf>ni",S(ocf,4,7)>S(ni,4,7))
chk("dlev<0",ltd[t]/ta[t]<ltd[p]/ta[p]); chk("dcurrent>0",tca[t]/tcl[t]>tca[p]/tcl[p]); chk("hisse_artmadi",shares[t]<=shares[p])
chk("dgm>0",gm_t>gm_p); chk("dturn>0",sales_t/ta[t]>sales_p/ta[p])
r("2026Q3","piotroski_f",F)
print(det,F)
print("DSRI",dsri,"GMI",gmi,"AQI",aqi,"SGI",sgi,"DEPI",depi,"SGAI",sgai,"LVGI",lvgi,"TATA",tata,"M",M,"Z",Z,Zd)
print("ocf/ni TTM",S(ocf,4,7)/S(ni,4,7),"8C",S(ocf,0,7)/S(ni,0,7),"FCF TTM",S(ocf,4,7)-S(capex,4,7))
for i,q in enumerate(Q): print(q,round(ocf[i]/ni[i],2),round(ar[i]/rev[i]*91,1),round(inv[i]/cogs[i]*91,1),round(ap[i]/cogs[i]*91,1),round((rev[i]-cogs[i])/rev[i],4),round(opi[i]/rev[i],4))

# Müşteri avansı (ertelenmiş gelir) bağımlılığı: 10-Q 30.09.2026 ve 10-K 2025; 3Ç25 değeri %264 artıştan türetildi (4120,5/3,64)
dr={"2024Q4":1063.3,"2025Q3":round(4120.5/3.64,1),"2025Q4":1814.7,"2026Q3":4120.5}
for k,v in dr.items(): r(k,"ertelenmis_gelir_mn",v)
ttm_ocf=S(ocf,4,7); d_dr=dr["2026Q3"]-dr["2025Q3"]
r("TTM_2026Q3","ertelenmis_gelir_artisi_mn",round(d_dr,1))
r("TTM_2026Q3","ocf_avans_haric_mn",round(ttm_ocf-d_dr,1))
r("TTM_2026Q3","ocf_net_kar_avans_haric",round((ttm_ocf-d_dr)/S(ni,4,7),2))
r("2026Q3","stok_artisi_yoy_mn",round(inv[7]-inv[3],1))
r("2026Q3","ertelenmis_gelir_stok_orani",round(dr["2026Q3"]/inv[7],2))
# satın alma hariç büyüme (10-Q: 3Ç satın alma kaynaklı satış 156,9; 9A 383,0)
r("2026Q3","buyume_satin_alma_haric",round((4312.8-156.9)/2675.8-1,4))
r("9A_2026","buyume_satin_alma_haric",round((10236.6-383.0)/(10236.6/1.393)-1,4))
r("2026Q3","hizmet_organik_buyume",0.181); r("2026Q3","ekipman_organik_buyume",0.636)
r("2026Q3","bolge_americas_gelir_payi",round(2988.8/4312.8,3))
r("2026Q3","kopru_amortisman_mn",65.3); r("2026Q3","kopru_earnout_mn",34.1); r("2026Q3","kopru_ma_maliyet_mn",3.7)
r("2026Q2","kopru_earnout_mn",28.8); r("2026Q1","kopru_earnout_mn",33.2)
r("9A_2026","kopru_earnout_mn",96.1)
r("2026Q3","net_nakit_mn",783.2); r("2026Q3","uig_nakit_odeme_mn",1450.0)
r("2026Q3","ebit_ttm_gaap_mn",round(ebit,1))

# yıllık büyüme ve satın alma hariç
yoy=[None]*4+[rev[i]/rev[i-4]-1 for i in range(4,8)]
print("yoy",[None if v is None else round(v,3) for v in yoy])
def append(path,header,data):
    with open(path,"a",newline="") as f:
        fcntl.flock(f,fcntl.LOCK_EX); f.seek(0,2); w=csv.writer(f)
        if f.tell()==0: w.writerow(header)
        w.writerows(data); fcntl.flock(f,fcntl.LOCK_UN)
if __name__=="__main__" and os.environ.get("YAZ")=="1":
    base=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","veri")
    append(os.path.join(base,"temel_kalite.csv"),["hisse","ceyrek","olcu","deger"],[("VRT",)+x for x in rows])
    print("yazildi",len(rows))
