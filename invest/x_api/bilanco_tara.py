"""Kural 204: bilanço anında X taraması. Kullanım: python3 bilanco_tara.py TICKER [dakika_geri]
İzlenen listeye ek olarak herkesin $TICKER bilanço tweetlerini çeker (rakam/beklenti/rehber), beğeniye göre sıralar."""
import json, os, sys, time, re
sys.path.insert(0, os.path.dirname(__file__)); import xapi
D = os.path.dirname(__file__)
T = sys.argv[1].upper().lstrip('$'); dk = int(sys.argv[2]) if len(sys.argv) > 2 else 15
since = int(time.time() - dk * 60)
q = f'${T} (EPS OR revenue OR guidance OR "Q1" OR "Q2" OR "Q3" OR "Q4" OR beat OR miss OR estimates) since_time:{since} -filter:replies -filter:retweets'
out, cur, kredi = [], None, 0
for _ in range(3):
    d = xapi.get('/twitter/tweet/advanced_search', query=q, queryType='Top', cursor=cur)
    tw = d.get('tweets') or []; kredi += max(len(tw), 1) * 15; out += tw
    if not d.get('has_next_page') or not tw: break
    cur = d.get('next_cursor')
L = set(json.load(open(f'{D}/liste50.json')))
R = sorted(({'id': t['id'], 'hesap': (t.get('author') or {}).get('userName'), 'takipci': (t.get('author') or {}).get('followers'),
             'listede': (t.get('author') or {}).get('userName') in L, 'begeni': t.get('likeCount') or 0, 'gor': t.get('viewCount') or 0,
             'metin': t.get('text', '')[:500]} for t in out), key=lambda r: (-r['listede'], -r['begeni']))
json.dump(R, open(f'{D}/bilanco_{T}.json', 'w'), ensure_ascii=False)
open(f'{D}/kredi_log.txt', 'a').write(f"{time.strftime('%Y-%m-%dT%H:%M')} bilanco {T} {len(R)} tweet ~{kredi} kredi\n")
print(f'{T}: {len(R)} tweet ~{kredi} kredi')
for r in R[:15]: print(r['listede'] and '*' or ' ', r['hesap'], r['takipci'], r['begeni'], '|', r['metin'][:220].replace('\n', ' '))
