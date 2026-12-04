import json, re, sys, os, statistics as st, concurrent.futures as cf
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(__file__)); import xapi
L = json.load(open('x_api/takip.json'))
now = datetime.now(timezone.utc)
def p(t):
    try: return datetime.strptime(t, '%a %b %d %H:%M:%S %z %Y')
    except Exception: return None
def tek(u):
    try: d = xapi.get('/twitter/user/last_tweets', userName=u['userName'], includeReplies='false')
    except Exception as e: return u['userName'], None
    tw = (d.get('data') or {}).get('tweets') or d.get('tweets') or []
    return u['userName'], tw
ham = {}
with cf.ThreadPoolExecutor(10) as ex:
    for n, tw in ex.map(tek, L): ham[n] = tw
json.dump(ham, open('x_api/son_tweetler.json', 'w'), ensure_ascii=False)
fol = {u['userName']: (u.get('followers_count') or 0) for u in L}
satir = []
for n, tw in ham.items():
    if not tw: satir.append((n, fol[n], 0, 0, 0, 0, 0)); continue
    son7 = [t for t in tw if (p(t.get('createdAt','')) or now - timedelta(days=99)) > now - timedelta(days=7)]
    tik = sum(1 for t in tw if re.search(r'\$[A-Z]{1,5}\b', t.get('text','')))/len(tw)
    v = [t.get('viewCount') or 0 for t in tw]; lk = [t.get('likeCount') or 0 for t in tw]
    satir.append((n, fol[n], len(son7), round(tik,2), int(st.median(v)), int(st.median(lk)), round(st.median(v)/max(fol[n],1),2)))
json.dump(satir, open('x_api/hesap_ozet.json','w'))
print('kredi ~', sum(max(len(t or []),1)*15 for t in ham.values()))
