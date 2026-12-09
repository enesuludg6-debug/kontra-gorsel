# Kural 3.3-A ölçümü (Enes 09.12): anlam/görüş/eylem içeren tweetlerin ±2 gün medyanına oranı. python3 invest/anlam_olcum.py (invest klasöründen)
import json,re,statistics as st,sys
T=[json.loads(l) for l in open('alt_veri/tweet_ogren.jsonl')]
T=[t for t in T if t.get('gor') and t['gor']>0 and t.get('medya')!=None]
K={
 'ANLAM (ne demek/iyi-kötü/tez)': r"\b(demek|anlamına|anlamı|tez(i|e|in)?\b|iyi haber|kötü haber|etkis|bozar|bozmaz|zarar(ı|ı)|lehine|aleyhine)",
 'EYLEM (ne yaptım/yapacağım)': r"\b(aldım|sattım|ekledim|azalttım|pozisyon(um|umu)|portföy(ümde|üme|üm)|tutuyorum|elimde|alacağım|satacağım|ekleyeceğim|bekleyeceğim|ben olsam|benim planım)",
 'GORUS (bence/beğendim)': r"\b(bence|düşünüyorum|beğendim|beğenmedim|görüyorum|bana göre|ben .{0,30}(bakıyorum|izliyorum))",
}
def ozet(xs):
    g=[x['gor'] for x in xs]; e=[ (x['begeni']+x.get('yanit',0)+x.get('rt',0)+x.get('alinti',0)+x.get('yer_imi',0))/x['gor']*1000 for x in xs]
    return len(xs), st.median(g), round(st.mean(g)), round(st.median(e),1)
print("TÜMÜ n=%d medyan gör=%s ort=%s etkileşim/1000 medyan=%s"%ozet(T))
for k,r in K.items():
    a=[t for t in T if re.search(r,t['metin'],re.I)]; b=[t for t in T if not re.search(r,t['metin'],re.I)]
    print(k, "VAR n=%d med=%s ort=%s etk=%s"%ozet(a), "| YOK n=%d med=%s ort=%s etk=%s"%ozet(b))
a=[t for t in T if re.search(K['ANLAM (ne demek/iyi-kötü/tez)'],t['metin'],re.I) and (re.search(K['EYLEM (ne yaptım/yapacağım)'],t['metin'],re.I) or re.search(K['GORUS (bence/beğendim)'],t['metin'],re.I))]
b=[t for t in T if t not in a]
print("ANLAM+GORUS/EYLEM birlikte VAR n=%d med=%s ort=%s etk=%s"%ozet(a),"| diğer n=%d med=%s ort=%s etk=%s"%ozet(b))
print(min(t['tarih'] for t in T), max(t['tarih'] for t in T))
import datetime as dt
for t in T: t['d']=dt.datetime.strptime(t['tarih'],"%a %b %d %H:%M:%S %z %Y")
for t in T:
    kom=[u['gor'] for u in T if abs((u['d']-t['d']).days)<=2]
    t['oran']=t['gor']/st.median(kom)
print("--- gün etkisi düzeltilmiş (±2 gün medyanına oran) ---")
for k,r in list(K.items())+[('ANLAM+GORUS/EYLEM',None)]:
    if r: a=[t for t in T if re.search(r,t['metin'],re.I)]
    else: a=[t for t in T if re.search(K['ANLAM (ne demek/iyi-kötü/tez)'],t['metin'],re.I) and (re.search(K['EYLEM (ne yaptım/yapacağım)'],t['metin'],re.I) or re.search(K['GORUS (bence/beğendim)'],t['metin'],re.I))]
    o=[t['oran'] for t in a]; print(k,"n=%d medyan oran=%.2f, ortalamanın üstünde olan pay=%%%d"%(len(o),st.median(o),100*sum(x>1 for x in o)/len(o)))
print("aralık", min(t['d'] for t in T).date(), max(t['d'] for t in T).date())
