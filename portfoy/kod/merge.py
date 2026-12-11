import json
o=json.load(open('data/fund2.json')); M=1e6
o['CBRS']=dict(date='2026-09-30',ta=11938.4*M,tl=2779.5*M,ca=8865.7*M,cash=3074.8*M,sh_now=160.08*M,sh_2y=92.13*M,ni_ttm=None)
o['SPCX']=dict(date='2026-09-30',ta=254045*M,tl=77277*M,ca=100975*M,cash=(51294+38561)*M,sh_now=8246.5*M,sh_2y=7696.3*M)
a=o.setdefault('ALAB',{}); a.update(date='2026-09-30',ta=2300.3*M,tl=300.9*M,ca=1955.2*M,cl=243.6*M,re=426.7*M,debt=0,cash=(209.4+1168.8)*M,rev_ttm=(584.9+392.4+308.4+270.6)*M,rev_g=(584.9+392.4+308.4+270.6)/(230.6+191.9+159.4+141.1)-1,ni_ttm=(182.9+153.1+80.3+45.0)*M,ocf_ttm=(341.5+319.3-224.0)*M,sh_now=174.78*M,sh_2y=164.9*M)
f=o.setdefault('FPS',{}); f.update(date='2026-09-30',ta=2685.8*M,ca=1069.9*M,cl=731.7*M,re=127.6*M,debt=575.3*M,cash=199.9*M,ocf_ttm=(136.1+50.4+29.2+3.3)*M,sh_now=274.07*M)
c=o.setdefault('CLS',{}); c.update(rev_ttm=(3654.9+4047.0+4698.6+5829.7)*M,rev_g=(3654.9+4047+4698.6+5829.7)/(2648.6+2893.4+3194.0+3654.9)-1,sh_now=126.1*M,sh_2y=115*M,cash=3961.3*M)
json.dump(o,open('data/fund2.json','w'),indent=0)
