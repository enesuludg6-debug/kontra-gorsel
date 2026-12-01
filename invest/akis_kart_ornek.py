import kart6 as K, numpy as np, datetime as dt, matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
r=K._yahoo("AMD","1d","5m"); q=r["indicators"]["quote"][0]
ts=[dt.datetime.utcfromtimestamp(t)-dt.timedelta(hours=5) for t in r["timestamp"]]; c=q["close"]
P=[(t,x) for t,x in zip(ts,c) if x]
BG="#0F1115"; CARD="#17191F"; INK="#F2F4F8"; MUT="#8A8F98"; GRN="#3DDC84"; RED="#FF5A5F"; YEL="#F5C542"
fig=plt.figure(figsize=(10.8,10.8),dpi=100); fig.patch.set_facecolor(BG)
bg=fig.add_axes([0,0,1,1]); bg.axis("off"); bg.set_xlim(0,1); bg.set_ylim(0,1)
bg.add_patch(FancyBboxPatch((0.04,0.10),0.92,0.82,boxstyle="round,pad=0,rounding_size=0.025",fc=CARD,ec="none"))
F="Inter"
fig.text(0.08,0.87,"AMD 580 Call",font=F,fontweight="bold",fontsize=40,color=GRN,va="center")
fig.text(0.08,0.825,"Vade 17.12.2027",font=F,fontweight="semibold",fontsize=20,color=MUT,va="center")
fig.text(0.92,0.87,"79,00 $",font=F,fontweight="bold",fontsize=36,color=INK,ha="right",va="center")
fig.text(0.92,0.825,"kontrat fiyatı",font=F,fontsize=17,color=MUT,ha="right",va="center")
y1=0.77
for x,lab,val,col in [(0.08,"Ask","5,65 Mn $",GRN),(0.33,"Bid","0,17 Mn $",RED),(0.52,"Hacim","1.161",INK),(0.72,"Önceki OI","305",INK)]:
    fig.text(x,y1,lab+": ",font=F,fontsize=18,color=col if lab in("Ask","Bid") else MUT,va="center")
    fig.text(x+0.012*len(lab)+0.03,y1,val,font=F,fontweight="bold",fontsize=18,color=INK,va="center")
for x,lab,val in [(0.17,"Prim","5,8 Mn $"),(0.43,"Fiyata uzaklık","%26"),(0.73,"Hisse","461,67 $")]:
    fig.text(x,0.725,f"{lab}: ",font=F,fontsize=18,color=MUT,va="center")
    fig.text(x+0.0115*len(lab)+0.03,0.725,val,font=F,fontweight="bold",fontsize=18,color=INK,va="center")
ax=fig.add_axes([0.09,0.20,0.78,0.48]); ax.set_facecolor(CARD)
t0=dt.datetime(ts[0].year,ts[0].month,ts[0].day,9,30); mins=[(t-t0).total_seconds()/60 for t,_ in P]
ax2=ax.twinx()
ax.bar([(dt.datetime(t0.year,t0.month,t0.day,11,25)-t0).total_seconds()/60],[5.82],width=6,color=GRN,zorder=3)
ax.set_ylim(0,6.6); ax.set_ylabel("")
ax2.plot(mins,[x for _,x in P],color=YEL,lw=2.4)
for a in (ax,ax2):
    for s in a.spines.values(): s.set_visible(False)
    a.tick_params(length=0,colors=MUT,labelsize=13)
ax.set_yticks([0,2,4,6]); ax.set_yticklabels(["0","2 Mn $","4 Mn $","6 Mn $"])
ax.grid(axis="y",color="#262A33",lw=1,ls=(0,(1,3)))
ax.set_xlim(0,390); xt=[30,90,150,210,270,330]; ax.set_xticks(xt); ax.set_xticklabels(["10:00","11:00","12:00","13:00","14:00","15:00"])
ax2.yaxis.tick_right()
fig.text(0.09,0.155,"Yeşil: alınan prim (11:25 ET)   Sarı: AMD hisse fiyatı",font=F,fontsize=14,color=MUT)
fig.text(0.92,0.06,__import__("hesap").KULLANICI,font=F,fontweight="bold",fontsize=15,color=MUT,ha="right")
fig.savefig("g/20261201_1955_amd_akis.jpg",dpi=100,facecolor=BG,pil_kwargs={"quality":94}); print("ok", len(P))
