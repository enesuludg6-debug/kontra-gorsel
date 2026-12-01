import kart6 as K, numpy as np, datetime as dt, matplotlib.pyplot as plt
from matplotlib.patches import Polygon
r=K._yahoo("TSLA","6y","1wk"); q=r["indicators"]["quote"][0]
rows=[(dt.datetime.utcfromtimestamp(t).date(),o,h,l,c,v or 0) for t,o,h,l,c,v in zip(r["timestamp"],q["open"],q["high"],q["low"],q["close"],q["volume"]) if None not in (o,h,l,c)]
d=[x[0] for x in rows]; o,h,l,c,v=[np.array([x[i] for x in rows],float) for i in range(1,6)]
ma200=np.array([c[max(0,i-199):i+1].mean() if i>=199 else np.nan for i in range(len(c))])
ma10=np.array([c[max(0,i-9):i+1].mean() for i in range(len(c))])
s=[i for i,x in enumerate(d) if x>=dt.date(2021,6,1)][0]
d,o,h,l,c,v,ma200,ma10=d[s:],o[s:],h[s:],l[s:],c[s:],v[s:],ma200[s:],ma10[s:]
x=np.arange(len(c)); n=len(c)
def ix(y,m): return min(range(n),key=lambda i:abs((d[i]-dt.date(y,m,15)).days))
W,INK,MUT,HAIR,UP,DN="#FFFFFF","#111418","#6B7280","#ECEEF1","#22AB94","#F23645"
fig=plt.figure(figsize=(12,6.75),dpi=100); fig.patch.set_facecolor(W)
ax=fig.add_axes([0.03,0.26,0.88,0.70]); av=fig.add_axes([0.03,0.07,0.88,0.17],sharex=ax)
# cup: rim and arc
rim=414.0; i0=ix(2021,11); i1=ix(2025,10); xm=(i0+i1)/2; bottom=72
arcx=np.linspace(i0-6,i1+8,200); a=(rim-bottom)/((i0-6-xm)**2); arcy=bottom+a*(arcx-xm)**2
ax.add_patch(Polygon(np.column_stack([np.r_[arcx,arcx[::-1]],np.r_[np.minimum(arcy,rim),np.full(200,rim)]]),closed=True,fc="#C7C9F5",ec="none",alpha=0.55,zorder=0))
ax.plot(arcx,arcy,color="#5B4FD6",lw=2.2,zorder=2)
# candles
up=c>=o; col=np.where(up,UP,DN)
ax.vlines(x,l,h,color=col,lw=0.9,zorder=3); ax.bar(x,np.maximum(abs(c-o),1),bottom=np.minimum(o,c),width=0.7,color=col,zorder=3)
ax.plot(x,ma10,color="#7B61FF",lw=1.1,zorder=4); ax.plot(x,ma200,color="#F7A23B",lw=1.6,zorder=4)
# descending channel
j0=ix(2025,12); j1=n-3; yh0=h[j0-2:j0+3].max(); jj0=j0-2+int(np.argmax(h[j0-2:j0+3]))
cand=[i for i in range(jj0+8,n-3)]
jj1=max(cand,key=lambda i:(h[i]-yh0)/(i-jj0)); slope=(h[jj1]-yh0)/(jj1-jj0)
xs=np.array([jj0-2,n+1]); ax.plot(xs,yh0+slope*(xs-jj0),color="#5B4FD6",lw=1.8,zorder=5)
k=ix(2026,7); lo=l[k-3:k+4].min(); kk=k-3+int(np.argmin(l[k-3:k+4])); off=lo-(yh0+slope*(kk-jj0))
xs2=np.array([ix(2025,9),n+1]); ax.plot(xs2,yh0+slope*(xs2-jj0)+off,color="#5B4FD6",lw=1.8,zorder=5)
for sp in ax.spines.values(): sp.set_visible(False)
ax.yaxis.tick_right(); ax.tick_params(length=0,labelsize=11,colors=MUT); ax.grid(color=HAIR,lw=0.8); ax.set_ylim(40,560); ax.set_xlim(-2,n+4)
yrs=[i for i in range(1,n) if d[i].year!=d[i-1].year]; ax.set_xticks(yrs); ax.set_xticklabels([str(d[i].year) for i in yrs],fontsize=11,color=MUT)
ax.axhline(c[-1],color=UP,lw=0.8,ls=(0,(1,2)))
ax.annotate(f"{c[-1]:.2f}".replace(".",","),xy=(1,c[-1]),xycoords=("axes fraction","data"),xytext=(4,0),textcoords="offset points",fontsize=11,fontweight="bold",color=W,va="center",bbox=dict(boxstyle="square,pad=0.3",fc=UP,ec="none"))
ax.annotate(f"{ma200[-1]:.2f}".replace(".",","),xy=(1,ma200[-1]),xycoords=("axes fraction","data"),xytext=(4,0),textcoords="offset points",fontsize=11,fontweight="bold",color=W,va="center",bbox=dict(boxstyle="square,pad=0.3",fc="#F7A23B",ec="none"))
ax.text(0.01,0.97,"TSLA · Haftalık",transform=ax.transAxes,fontsize=15,fontweight="bold",color=INK,va="top")
av.bar(x,v,width=0.7,color=col,alpha=0.35); av.axis("off")
fig.text(0.97,0.02,__import__("hesap").KULLANICI,fontsize=12,fontweight="bold",color=MUT,ha="right")
fig.savefig("g/20261201_1835_tsla_kulp.jpg",dpi=100,facecolor=W,pil_kwargs={"quality":94})
print(round(c[-1],2), d[jj1], round(h[jj1],1), "çizgi şimdi", round(yh0+slope*(n-1-jj0),1))
