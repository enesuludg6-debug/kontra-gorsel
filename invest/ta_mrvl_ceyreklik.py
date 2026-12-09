import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as md
from matplotlib import font_manager as fm
for f in ["font/InterDisplay-Medium.otf","font/InterDisplay-Bold.otf"]:
    try: fm.fontManager.addfont(f)
    except Exception: pass
plt.rcParams["font.family"]="Inter Display"
BG,FG,MU="#0d0f14","#e6e6ea","#8a8f9c"; YE,KI,AL,MA,MO="#2ecc71","#e5484d","#d4af69","#4c8dff","#c792ea"
d=pd.read_csv("alt_veri/mrvl_aylik_av.csv",parse_dates=["timestamp"]).sort_values("timestamp").set_index("timestamp")
f=pd.Series(1.0,index=d.index)
f[d.index<"2004-06-01"]=4; f[(d.index>="2004-07-01")&(d.index<"2006-07-01")]=2
for c in ["open","high","low","close"]: d[c]=d[c]/f
d.loc["2004-06-30",["open","high"]]/=2; d.loc["2006-07-31",["open","high"]]/=2
d["volume"]=d["volume"]*f
q=d.resample("QE").agg({"open":"first","high":"max","low":"min","close":"last","volume":"sum"}).dropna()
q["s8"]=q.close.rolling(8).mean(); q["s20"]=q.close.rolling(20).mean()
dl=q.close.diff(); up=dl.clip(lower=0).ewm(alpha=1/14,adjust=False).mean(); dn=(-dl.clip(upper=0)).ewm(alpha=1/14,adjust=False).mean()
q["rsi"]=100-100/(1+up/dn)
# boyun çizgisi: 2000 Eyl tepe ve 2025 Oca tepe (log ölçek)
t1,p1=pd.Timestamp("2000-09-15"),d.loc["2000-09-29","high"]; t2,p2=pd.Timestamp("2025-01-15"),d.loc["2025-01-31","high"]
yil=lambda t:(t-t1).days/365.25; k=np.log(p2/p1)/yil(t2)
neck=lambda t:p1*np.exp(k*yil(t))
print("p1",round(p1,2),"p2",p2,"boyun bugün",round(neck(pd.Timestamp("2026-12-09")),2),"2006-01",round(neck(pd.Timestamp("2006-01-15")),2),"2021-12",round(neck(pd.Timestamp("2021-12-15")),2))
print(q.tail(6)[["close","s8","s20","rsi"]].round(2))
fig=plt.figure(figsize=(12,6.75),facecolor=BG)
ax=fig.add_axes([0.06,0.36,0.86,0.52],facecolor=BG); ar=fig.add_axes([0.06,0.21,0.86,0.13],facecolor=BG,sharex=ax); av=fig.add_axes([0.06,0.08,0.86,0.11],facecolor=BG,sharex=ax)
w=60
for t,r in q.iterrows():
    c=YE if r.close>=r.open else KI
    ax.vlines(t,r.low,r.high,color=c,lw=1); ax.bar(t,abs(r.close-r.open) or r.close*0.004,bottom=min(r.open,r.close),width=w,color=c)
    av.bar(t,r.volume,width=w,color=c,alpha=.55)
ax.plot(q.index,q.s8,color=MA,lw=1.4,label="2 yıllık ort. (8 çeyrek)"); ax.plot(q.index,q.s20,color=MO,lw=1.4,label="5 yıllık ort. (20 çeyrek)")
tt=pd.date_range("2000-07-01","2027-09-30",freq="QE"); ax.plot(tt,[neck(t) for t in tt],color=KI,lw=2)
ax.text(pd.Timestamp("2010-06-30"),neck(pd.Timestamp("2010-06-30"))*1.2,"Boyun çizgisi (2000 → 2006 → 2025 tepeleri)",color=KI,fontsize=11,rotation=4.5)
nb=neck(pd.Timestamp("2026-12-09"))
ax.axhspan(nb*0.95,nb*1.05,xmin=0.9,xmax=1,color=AL,alpha=.18)
ax.annotate(f"Şimdi 146,79 $\nboyun ≈ {nb:.0f} $ (geri test)",xy=(pd.Timestamp("2026-12-31"),146.79),xytext=(pd.Timestamp("2015-06-01"),250),color=AL,fontsize=11,arrowprops=dict(arrowstyle="->",color=AL))
ax.annotate("Tepe 329,88 $ (Haz 2026)",xy=(pd.Timestamp("2026-06-30"),329.88),xytext=(pd.Timestamp("2018-06-01"),560),color=FG,fontsize=10,arrowprops=dict(arrowstyle="->",color=MU))
ax.annotate("Kasım dibi 117,80 $",xy=(pd.Timestamp("2026-12-31"),117.80),xytext=(pd.Timestamp("2021-06-01"),24),color=FG,fontsize=10,arrowprops=dict(arrowstyle="->",color=MU))
ax.set_yscale("log"); ax.set_ylim(1.2,900)
ax.set_yticks([2,5,10,20,50,100,200,500]); ax.set_yticklabels(["2","5","10","20","50","100","200","500"])
ar.plot(q.index[8:],q.rsi[8:],color=AL,lw=1.3); ar.axhline(70,color=MU,ls="--",lw=.7); ar.axhline(50,color=MU,lw=.5,alpha=.5); ar.axhline(30,color=MU,ls="--",lw=.7); ar.set_ylim(10,95)
ar.text(0.005,0.82,f"RSI 14 (çeyreklik): {q.rsi.iloc[-1]:.0f}",transform=ar.transAxes,color=AL,fontsize=9.5)
av.text(0.005,0.8,"Hacim (çeyreklik)",transform=av.transAxes,color=MU,fontsize=9.5); av.set_yticks([])
for a in (ax,ar,av):
    a.tick_params(colors=MU,labelsize=9); [s.set_color("#22252e") for s in a.spines.values()]; a.grid(color="#1a1d25",lw=.6)
plt.setp(ax.get_xticklabels(),visible=False); plt.setp(ar.get_xticklabels(),visible=False)
av.xaxis.set_major_locator(md.YearLocator(3)); av.xaxis.set_major_formatter(md.DateFormatter("%Y"))
ax.legend(loc="upper left",facecolor=BG,edgecolor="#22252e",labelcolor=FG,fontsize=9.5)
fig.text(0.06,0.93,"$MRVL  ·  Çeyreklik grafik, logaritmik ölçek",color=FG,fontsize=17,weight="bold")
fig.text(0.06,0.895,"26 yıllık boyun çizgisi kırıldı, fiyat şimdi tepeden %55 aşağıda çizgiyi yeniden test ediyor",color=MU,fontsize=11.5)
fig.text(0.92,0.02,"Veri: Alpha Vantage aylık (bölünmeye göre düzeltilmiş) · @eufinans",color=MU,fontsize=8.5,ha="right")
fig.savefig("g/ta/20261209_1630_mrvl_ceyreklik.jpg",dpi=150,facecolor=BG)
