import pandas as pd, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['text.usetex']=False
d=pd.read_pickle('d.pkl').loc['2026-08-03':].copy()
d['vma']=d.v.rolling(20,min_periods=1).mean()
BG='#131722';GR='#1e222d';TX='#b2b5be';UP='#26a69a';DN='#ef5350'
fig=plt.figure(figsize=(16,10),dpi=100,facecolor=BG)
gs=fig.add_gridspec(3,1,height_ratios=[5,1.6,1.3],hspace=0.05,left=0.03,right=0.93,top=0.9,bottom=0.06)
ax=fig.add_subplot(gs[0]);av=fig.add_subplot(gs[1],sharex=ax);ao=fig.add_subplot(gs[2],sharex=ax)
x=range(len(d))
for a in (ax,av,ao):
  a.set_facecolor(BG);a.grid(color=GR,lw=1);a.tick_params(colors=TX,labelsize=12)
  for s in a.spines.values(): s.set_color('#2a2e39')
  a.yaxis.tick_right()
for i,(o,h,l,c) in enumerate(zip(d.o,d.h,d.l,d.c)):
  col=UP if c>=o else DN
  ax.vlines(i,l,h,color=col,lw=1.3); ax.bar(i,abs(c-o) or .3,bottom=min(o,c),color=col,width=.7)
ax.plot(x,d.ema20,color='#2962ff',lw=2.2,label='20 günlük üssel ort.')
ax.plot(x,d.ema50,color='#ff9800',lw=2.2,label='50 günlük üssel ort.')
ax.plot(x,d.sma200,color='#e91e63',lw=2.2,label='200 günlük basit ort.')
ax.axhline(124.5,color='#f0b90b',ls='--',lw=1.8); ax.text(2,126.5,'20 Kasım dibi 124,5 \\$',color='#f0b90b',fontsize=13)
ax.legend(loc='upper right',facecolor=BG,edgecolor='#2a2e39',labelcolor=TX,fontsize=12)
vc=[UP if ch>0 else DN for ch in d.chg]
av.bar(x,d.v/1e6,color=vc,width=.7,alpha=.9); av.plot(x,d.vma/1e6,color='#d1d4dc',lw=1.8)
av.set_ylim(0,900)
av.text(1,790,'Hacim (mn adet) · yeşil: yükseliş günü, kırmızı: düşüş günü · çizgi: 20 günlük ortalama',color=TX,fontsize=11,va='top')
ao.plot(x,d.obv/1e9,color='#b388ff',lw=2.2); ao.axhline(0,color='#2a2e39'); ao.set_ylim(-5,2.2)
ao.text(1,2.0,'Denge hacmi (OBV, milyar adet, 3 Ağustos = 0)',color=TX,fontsize=11,va='top')
idx=[i for i,t in enumerate(d.index) if i==0 or d.index[i-1].month!=t.month]
tr={8:'Ağu',9:'Eyl',10:'Eki',11:'Kas',12:'Ara'}
ao.set_xticks(idx);ao.set_xticklabels([tr[d.index[i].month] for i in idx])
plt.setp(ax.get_xticklabels(),visible=False);plt.setp(av.get_xticklabels(),visible=False)
fig.text(.03,.945,'NVIDIA (NVDA) · Günlük',color='#d1d4dc',fontsize=24,weight='bold')
fig.text(.03,.915,'Kapanış 7 Aralık: 130,87 \\$ · 6 Ekim zirvesi: 239,24 \\$',color=TX,fontsize=14)
fig.text(.97,.945,'@EnesInvestUS',color='#787b86',fontsize=14,ha='right')
ax.set_xlim(-1,len(d)+1)
fig.savefig('/home/claude/kontra-gorsel/invest/g/20261208_nvda_hacim.png',facecolor=BG)
