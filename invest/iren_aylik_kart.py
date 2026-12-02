import sys; sys.path.insert(0,'.')
from kart3 import kart_rakam
from kart6 import _yahoo,_imza,_tr,F,W,UP,DOWN,INK,MUT,HAIR
import numpy as np, matplotlib.pyplot as plt, datetime as dt, pandas as pd
r=_yahoo("IREN","5y","1mo"); q=r["indicators"]["quote"][0]
rows={}
for t,o,h,l,c in zip(r["timestamp"],q["open"],q["high"],q["low"],q["close"]):
    if None in (o,h,l,c): continue
    d=dt.datetime.utcfromtimestamp(t); rows[(d.year,d.month)]=(o,h,l,c)   # aynı ayın son satırı (güncel) kalır
keys=[k for k in sorted(rows) if k>=(2022,6)]
o,h,l,c=map(np.array,zip(*[rows[k] for k in keys])); x=np.arange(len(c)); up=c>=o
# RSI 14 aylık (tüm veri)
allc=pd.Series([rows[k][3] for k in sorted(rows)]); dlt=allc.diff(); g=dlt.clip(lower=0).ewm(alpha=1/14).mean(); s=(-dlt.clip(upper=0)).ewm(alpha=1/14).mean()
print("RSI", round((100-100/(1+g/s)).iloc[-1],1), "Kasım", round((100-100/(1+g/s)).iloc[-2],1))
fig=plt.figure(figsize=(10.8,10.8),dpi=100); fig.patch.set_facecolor(W)
ax=fig.add_axes([0.04,0.10,0.86,0.80]); ax.set_facecolor(W); ax.set_yscale("log")
ix={k:i for i,k in enumerate(keys)}
# ikili tepe bölgesi
ax.axhspan(68,77,xmin=0,xmax=1,color="#FCE7F3",zorder=0); ax.text(ix[(2025,10)]-0.5,79,"İkili tepe 68-77 \\$",font=F,fontsize=12,color="#BE185D")
# boyun çizgisi
ax.hlines(29.5,ix[(2025,12)],len(x)-1,color="#BE185D",lw=1.6,ls="--"); ax.text(ix[(2025,12)],31.5,"Boyun 29-31 \\$ (Ekim'de kırıldı)",font=F,fontsize=12,color="#BE185D",va="bottom",bbox=dict(fc=W,ec="none",pad=1.5,alpha=0.9),zorder=5)
# yeşil destek bölgesi
ax.axhspan(14,16,color="#DCFCE7",zorder=0); ax.text(1,16.4,"Destek bölgesi 14-16 \\$  ·  %38,2 geri çekilme 14,8 \\$",font=F,fontsize=12.5,color="#15803D")
# yükselen destek çizgisi: Ara 2022 dibi 1,02 ile Nis 2025 dibi 5,12
i0=ix[(2022,12)]; i1=ix[(2025,4)]; y0=rows[(2022,12)][2]; y1=rows[(2025,4)][2]
k=(np.log(y1)-np.log(y0))/(i1-i0); xs=np.array([i0,len(x)+1]); ax.plot(xs,y0*np.exp(k*(xs-i0)),color="#15803D",lw=2)
ax.vlines(x,l,h,color=np.where(up,UP,DOWN),lw=1.3,zorder=2)
ax.bar(x,np.maximum(abs(c-o),c*0.01),bottom=np.minimum(o,c),width=0.65,color=np.where(up,UP,DOWN),zorder=3)
n=ix[(2026,11)]; ax.annotate(f"Kasım dibi {_tr(l[n])} \\$, kapanış {_tr(c[n])} \\$",xy=(n,l[n]),xytext=(n+0.5,2.4),font=F,fontsize=12.5,fontweight="semibold",color=INK,ha="right",arrowprops=dict(arrowstyle="-",color=MUT))
ax.set_ylim(0.8,110); ax.set_xlim(-1,len(x)+5)
ax.set_yticks([1,2,4,8,15,30,60,100]); ax.set_yticklabels(["1","2","4","8","15","30","60","100"])
yrs=[i for i,kk in enumerate(keys) if kk[1]==1]; ax.set_xticks(yrs); ax.set_xticklabels([str(keys[i][0]) for i in yrs])
ax.text(0.01,0.97,"IREN · Aylık (log ölçek)",transform=ax.transAxes,font=F,fontweight="semibold",fontsize=18,color=INK,va="top")
ax.yaxis.tick_right(); ax.tick_params(length=0,labelsize=12,colors=MUT); ax.grid(color=HAIR,lw=1); ax.set_axisbelow(True)
ax.minorticks_off()
for s_ in ax.spines.values(): s_.set_visible(False)
ax.annotate(_tr(c[-1]),xy=(1,c[-1]),xycoords=("axes fraction","data"),xytext=(4,0),textcoords="offset points",font=F,fontweight="bold",fontsize=12,color=W,va="center",bbox=dict(boxstyle="square,pad=0.3",fc=UP if c[-1]>=o[-1] else DOWN,ec="none"))
ax.hlines(12.5,ix[(2026,6)],len(x)+1,color="#BE185D",lw=1.4,ls=":"); ax.text(ix[(2026,6)]-0.3,12.5,"İkili tepe ölçülen hedefi 12-13 \\$",font=F,fontsize=12,color="#BE185D",ha="right",va="center",bbox=dict(fc=W,ec="none",pad=1.5,alpha=0.9),zorder=5);
_imza(fig,"Veri: Yahoo Finance"); kart_rakam(fig,"g/iren_aylik_0212.jpg"); fig.savefig("g/iren_aylik_0212.jpg",dpi=100,facecolor=W,pil_kwargs={"quality":94})
print("destek çizgisi şimdi", round(y0*np.exp(k*(len(x)-1-i0)),2))
