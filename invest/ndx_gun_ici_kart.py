import sys; sys.path.insert(0,'.')
from kart6 import _yahoo,_imza,_tr,F,W,UP,DOWN,INK,MUT,HAIR
import numpy as np, matplotlib.pyplot as plt, datetime as dt
r=_yahoo("^NDX","5d","30m"); q=r["indicators"]["quote"][0]; ts=r["timestamp"]
rows=[(t,o,h,l,c) for t,o,h,l,c in zip(ts,q["open"],q["high"],q["low"],q["close"]) if None not in (o,h,l,c) and h>l]
gun=sorted({dt.datetime.utcfromtimestamp(t).date() for t,*_ in rows})[-2:]
rows=[x for x in rows if dt.datetime.utcfromtimestamp(x[0]).date() in gun]
t,o,h,l,c=map(np.array,zip(*rows)); x=np.arange(len(c)); up=c>=o
for row in rows: print(dt.datetime.utcfromtimestamp(row[0]).strftime('%m-%d %H:%M'),*[round(v,1) for v in row[1:]])
fig=plt.figure(figsize=(10.8,10.8),dpi=100); fig.patch.set_facecolor(W)
ax=fig.add_axes([0.04,0.10,0.86,0.80]); ax.set_facecolor(W)
ax.vlines(x,l,h,color=np.where(up,UP,DOWN),lw=1.4)
ax.bar(x,np.maximum(abs(c-o),(h.max()-l.min())*0.002),bottom=np.minimum(o,c),width=0.65,color=np.where(up,UP,DOWN))
d0=[k for k in range(1,len(t)) if dt.datetime.utcfromtimestamp(t[k]).date()!=dt.datetime.utcfromtimestamp(t[k-1]).date()][0]
lo,hi=min(l.min(),27200),h.max(); ax.set_ylim(lo-(hi-lo)*0.12,hi+(hi-lo)*0.08); ax.set_xlim(-1,len(x)+4)
ax.axhline(27200,color="#2563EB",lw=1.4); ax.text(len(x)-3.6,27200,"Kırılan trend / test bölgesi 27.200",color="#2563EB",font=F,fontsize=13,va="bottom",ha="right",bbox=dict(fc=W,ec="none",pad=1.5,alpha=0.85))
i=d0+int(np.argmin(l[d0:])); ax.annotate(f"Gün içi dip {_tr(l[i])}",xy=(i,l[i]),xytext=(i+1.2,l[i]-(hi-lo)*0.08),font=F,fontsize=13,fontweight="semibold",color=INK,ha="left",arrowprops=dict(arrowstyle="-",color=MUT))
d=[k for k in range(1,len(t)) if dt.datetime.utcfromtimestamp(t[k]).date()!=dt.datetime.utcfromtimestamp(t[k-1]).date()]
for k in d: ax.axvline(k-0.5,color=HAIR,lw=1.5,ls="--")
ax.set_xticks([0,d[0]] if d else [0]); ax.set_xticklabels(["1 Aralık","2 Aralık"][:len(ax.get_xticks())])
ax.text(0.01,0.97,"Nasdaq 100 · 30 dakikalık",transform=ax.transAxes,font=F,fontweight="semibold",fontsize=18,color=INK,va="top")
ax.yaxis.tick_right(); ax.tick_params(length=0,labelsize=12,colors=MUT); ax.grid(color=HAIR,lw=1); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_visible(False)
ax.annotate(_tr(c[-1]),xy=(1,c[-1]),xycoords=("axes fraction","data"),xytext=(4,0),textcoords="offset points",font=F,fontweight="bold",fontsize=12,color=W,va="center",bbox=dict(boxstyle="square,pad=0.3",fc=UP if c[-1]>=o[-1] else DOWN,ec="none"))
_imza(fig,"Veri: Yahoo Finance"); fig.savefig("g/ndx_30d_0212.jpg",dpi=100,facecolor=W,pil_kwargs={"quality":94})
