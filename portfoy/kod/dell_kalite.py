"""DELL kazanc kalitesi, nakit ve risk olculeri (40 §4-1; 16.12.2026 oturum 1).
Kaynak: Unusual Whales ceyreklik gelir/bilanco/nakit akisi (16.12.2026 cekildi), Dell Q3 FY27 gorusme/basin bulteni,
Q1 FY27 10-Q (finansman alacagi), 10-K FY26 ozeti (sec-api). Tutarlar mn $. Etiket: mali ceyregin bittigi takvim ceyregi
(Oca 2025 = 2025Q1 ... 30.10.2026 = 2026Q4). Kullanim: python3 dell_kalite.py [--yaz]"""
import csv, fcntl, sys
Q=["2025Q1","2025Q2","2025Q3","2025Q4","2026Q1","2026Q2","2026Q3","2026Q4"]
# UW: 2025-01..2026-10
rev=[23806,23378,29776,27005,33379,43842,46971,54937]
gp=[5485,4937,5447,5593,6730,7782,9830,11559]
cogs=[18321,18441,24329,21412,26649,36060,37141,43378]
oi=[2159,1232,1773,2168,3145,3656,5472,7442]
ni=[1533,965,1164,1548,2259,3438,4133,5673]
cfo=[585,2796,2543,1172,4674,4081,2225,4459]
capex=[735,568,675,669,721,963,1239,985]
sbc=[186,190,179,165,189,189,184,184]
buy=[751,2332,945,1269,1468,1628,3796,4391]
div=[311,396,366,351,346,464,405,398]
inv=[6716,7415,7211,6949,10437,15052,21290,29444]
rec=[15602,15166,20975,18148,26043,34091,35723,42130]
debt=[24567,28781,29479,31243,31503,31161,34466,37697]
cash=[3633,7700,8291,9569,11528,11578,11569,13553]
eq=[-1482,-3024,-2766,-2620,-2470,-1404,-1427,-456]
ap=[20832,25349,27463,23794,33630,45261,49723,57799]
ta=[79746,86869,89176,87479,101286,114913,127393,145212]
tl=[81133,89893,91942,90099,103756,116317,128820,145668]
ca=[36229,42925,45512,43102,57602,70607,80547,98295]
cl=[46527,50422,54862,50516,63269,74598,83703,93667]
re_=[-1160,-567,231,1420,3325,6343,10065,15332]
ebt=[1972,1083,1440,1941,2799,3948,5131,7087]
sh=[713,702,702,680,670,656,652,643]
# finansman alacagi (kisa vade, mn $): bilinen noktalar (10-K Oca26 8458; 10-Q Nis26 8237; 10-Q Eki26 13200 Bernstein/10-Q)
fin_st={"2026Q1":8458,"2026Q2":8237,"2026Q4":13200}
# segment/AI (mn $; gorusme, basin bulteni, 10-Q)
ai_rev={"2026Q1":9000,"2026Q2":16132,"2026Q3":16400,"2026Q4":22030}
ai_ord={"2026Q1":34100,"2026Q2":24400,"2026Q3":60900,"2026Q4":60200}
ai_bl={"2026Q1":43000,"2026Q2":51300,"2026Q3":95000,"2026Q4":132300}
rows=[]
def add(q,o,v): rows.append(("DELL",q,o,round(v,4) if isinstance(v,float) else v))
for i,q in enumerate(Q):
    d=91
    add(q,"gelir_mn",rev[i]); add(q,"brut_marj_gaap",gp[i]/rev[i]); add(q,"faaliyet_marji_gaap",oi[i]/rev[i])
    add(q,"isletme_nakdi_mn",cfo[i]); add(q,"capex_mn",capex[i]); add(q,"fcf_mn",cfo[i]-capex[i])
    add(q,"sbc_gelir",sbc[i]/rev[i]); add(q,"fcf_sbc_sonrasi_mn",cfo[i]-capex[i]-sbc[i])
    add(q,"stok_gun",inv[i]/cogs[i]*d); add(q,"dso_gun_toplam_alacak",rec[i]/rev[i]*d)
    add(q,"dpo_gun",ap[i]/cogs[i]*d); add(q,"nakit_donusum_gun_toplam",rec[i]/rev[i]*d+inv[i]/cogs[i]*d-ap[i]/cogs[i]*d)
    add(q,"borc_mn",debt[i]); add(q,"net_borc_mn",debt[i]-cash[i]); add(q,"hisse_mn",sh[i])
    add(q,"geri_alim_mn",buy[i]); add(q,"temettu_mn",div[i]); add(q,"ozkaynak_mn",eq[i]); add(q,"stok_mn",inv[i])
    if q in fin_st: add(q,"dso_gun_yalniz_ticari",(rec[i]-fin_st[q])/rev[i]*d)
    if q in ai_rev: add(q,"ai_sunucu_gelir_mn",ai_rev[q]); add(q,"ai_siparis_mn",ai_ord[q]); add(q,"ai_birikmis_siparis_mn",ai_bl[q])
def s(x,i,n): return sum(x[i-n+1:i+1])
for n,lab in ((4,"ttm"),(8,"8c")):
    add("2026Q4",f"ocf_net_kar_{lab}",s(cfo,7,n)/s(ni,7,n))
    add("2026Q4",f"fcf_net_kar_{lab}",(s(cfo,7,n)-s(capex,7,n))/s(ni,7,n))
for i in range(3,8): add(Q[i],"ocf_net_kar",s(cfo,i,4)/s(ni,i,4))
# tahakkuk orani (NI-CFO)/ort varlik, TTM
acc=(s(ni,7,4)-s(cfo,7,4))/((ta[7]+ta[3])/2); add("2026Q4","tahakkuk_orani_ttm",acc)
# Altman Z (orijinal, piyasa degeri: fiyat 301 x 643 = ...); Z'' (defter)
wc=ca[7]-cl[7]; ebit=s(oi,7,4)
mc=311.0*643  # 16.12 sabah ~311 $ x 643 mn hisse
z_pazar=1.2*wc/ta[7]+1.4*re_[7]/ta[7]+3.3*ebit/ta[7]+0.6*mc/tl[7]+1.0*s(rev,7,4)/ta[7]
zpp=6.56*wc/ta[7]+3.26*re_[7]/ta[7]+6.72*ebit/ta[7]+1.05*eq[7]/tl[7]
add("2026Q4","altman_z_piyasa",z_pazar); add("2026Q4","altman_zpp_defter",zpp)
# Piotroski F (2026Q4 TTM vs 2025Q4 TTM)
def ttm(x,i): return s(x,i,4)
roa=ttm(ni,7)/ta[3] ; roa0=ttm(ni,3)/ta[0] if False else None
# onceki yil TTM icin 8 ceyrek yok (2025Q4 icin 4 ceyrek: 2025Q1..Q4) 
roa_t=ttm(ni,7)/((ta[7]+ta[3])/2); roa_p=ttm(ni,3)/ta[3]
f=[]
f.append(ttm(ni,7)>0); f.append(ttm(cfo,7)>0); f.append(roa_t>roa_p); f.append(ttm(cfo,7)>ttm(ni,7))
lev_t=debt[7]/ta[7]; lev_p=debt[3]/ta[3]; f.append(lev_t<lev_p)
cr_t=ca[7]/cl[7]; cr_p=ca[3]/cl[3]; f.append(cr_t>cr_p)
f.append(sh[7]<=sh[3])
gm_t=ttm(gp,7)/ttm(rev,7); gm_p=ttm(gp,3)/ttm(rev,3); f.append(gm_t>gm_p)
at_t=ttm(rev,7)/ta[3+0] ; at_p=ttm(rev,3)/ta[0]; f.append(at_t>at_p)
add("2026Q4","piotroski_f",sum(f))
# Beneish M (SG&A bilgisi eksik -> SGAI=1, DEPI=1; yaklasik)
Rt,Rp=ttm(rev,7),ttm(rev,3); 
dsri=(rec[7]/Rt)/(rec[3]/Rp); gmi=gm_p/gm_t; aqi=1.0 # varlik kalitesi icin ayrintı yok
sgi=Rt/Rp; lvgi=((cl[7]+debt[7])/ta[7])/((cl[3]+debt[3])/ta[3]); tata=(ttm(ni,7)-ttm(cfo,7))/ta[7]
m=-4.84+0.92*dsri+0.528*gmi+0.404*aqi+0.892*sgi+0.115*1-0.172*1+4.679*tata-0.327*lvgi
add("2026Q4","beneish_m_yaklasik",m); add("2026Q4","beneish_dsri",dsri); add("2026Q4","beneish_sgi",sgi)
# Nscale maruziyeti (kodla)
add("2026Q4","nscale_dfs_kira_toplam_mn",2540)
add("2026Q4","nscale_kira_dfs_net_finansman_alacagi_orani",2540/20900)
add("2026Q4","nscale_kira_son_ceyrek_ai_gelir_orani",2540/22030)
add("2026Q4","dfs_net_finansman_alacagi_mn",20900); add("2026Q4","dfs_alacak_artisi_9ay_oran",20900/14300-1)
add("2026Q4","ai_backlog_yillik_ai_gelir_kati",132300/78000)
add("2026Q4","ai_siparis_ttm_mn",34100+24400+60900+60200)
print("\n".join(f"{r[1]:7s} {r[2]:42s} {r[3]}" for r in rows if r[1]=="2026Q4"))
print("Piotroski bilesenleri",f)
if "--yaz" in sys.argv:
    with open("/home/claude/kontra-gorsel/portfoy/veri/temel_kalite.csv","a",newline="") as fh:
        fcntl.flock(fh,fcntl.LOCK_EX); w=csv.writer(fh); w.writerows(rows); fcntl.flock(fh,fcntl.LOCK_UN)
    print("yazildi",len(rows))
