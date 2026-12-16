"""DELL: AI sunucu marji ima analizi ve Nscale senaryolari (oturum 1, 16.12.2026). --yaz: veri/temel_kalite.csv'ye ekler."""
import csv, fcntl, sys
rows=[]
def add(q,o,v): rows.append(("DELL",q,o,round(v,4)))
# ISG: (gelir, faaliyet kari, AI gelir) mn $ ; kaynaklar: Q4FY26 gorusme, Q1FY27 nasdaq/10-Q, Q3FY27 basin bulteni
D={"2026Q1":(19600,2900,9000),"2026Q2":(29000,0.105*29000,16132),"2026Q4":(42000,7100,22030)}
for q,(isg,oi,ai) in D.items():
    non=isg-ai
    add(q,"isg_marj",oi/isg); add(q,"isg_ai_disi_gelir_mn",non)
    add(q,"ai_disi_isg_marj_ima_ai_marji_5pct",(oi-0.05*ai)/non)   # mgmt: AI faaliyet marji 'orta tek hane'
    for nm in (0.15,0.20,0.25):
        add(q,f"ai_marji_ima_ai_disi_marj_{int(nm*100)}pct",(oi-nm*non)/ai)
# Nscale senaryo: DFS kira 2.54 mr $ (basliga, baslangic donemi kira toplami; bakiye degil). Kayip = kira x (1-kurtarma)
ni_ttm=2259+3438+4133+5673; sh=643
for rec in (0.9,0.7,0.5):
    loss=2540*(1-rec); add("2026Q4",f"nscale_senaryo_kayip_mn_kurtarma_{int(rec*100)}",loss)
    add("2026Q4",f"nscale_senaryo_eps_etkisi_kurtarma_{int(rec*100)}",loss*0.8/sh)  # %20 vergi
    add("2026Q4",f"nscale_senaryo_kayip_net_kar_ttm_orani_kurtarma_{int(rec*100)}",loss*0.8/ni_ttm)
# Gelir riski: FY28 %12; FY28 gelir tahmini 202 x 1.15..1.30 (varsayim) ; AI marji %5 vs %15
for g in (1.15,1.30):
    rev28=202000*g; r=0.12*rev28
    for m in (0.05,0.15):
        add("2026Q4",f"nscale_gelir_riski_op_kar_mn_fy28gelir_x{g}_marj{int(m*100)}",r*m)
print("\n".join(f"{r[1]:8s}{r[2]:60s}{r[3]}" for r in rows))
if "--yaz" in sys.argv:
    with open("/home/claude/kontra-gorsel/portfoy/veri/temel_kalite.csv","a",newline="") as fh:
        fcntl.flock(fh,fcntl.LOCK_EX); csv.writer(fh).writerows(rows); fcntl.flock(fh,fcntl.LOCK_UN)
    print("yazildi",len(rows))
