"""X araması (twitterapi.io). Kullanım: python3 xara.py "<sorgu>" [saat=72] [min_faves=20] [ad=etiket]
   ya da: python3 xara.py --tweet <id,id>   (tam metin)   |   --yanit <id>   (yanıtlar)
Kredi invest/x_api/kredi_log.txt'e yazılır."""
import sys, re, os
from datetime import datetime, timezone, timedelta
sys.path.insert(0, '/home/claude/kontra-gorsel/invest/x_api'); import xapi
def log(k, ad): open('/home/claude/kontra-gorsel/invest/x_api/kredi_log.txt','a').write(f"{datetime.now(timezone.utc).isoformat()} portfoy_gunluk_{ad} ~{k} kredi\n")
a = sys.argv[1:]
if not a or a[0].startswith('-h') or a[0] in ('--help','') or (a[0] not in ('--tweet','--yanit') and len(a[0].strip())<3):
    print(__doc__); sys.exit(1)  # Enes 16.12 kredi: bos/yardim sorgusu kredi harcamaz
if a[0] == '--tweet':
    d = xapi.get('/twitter/tweets', tweet_ids=a[1]); tw = d.get('tweets', [])
    for t in tw: print(f"=== @{t['author']['userName']} {t.get('likeCount')}♥ {t.get('createdAt','')[:16]} id{t['id']}\n{t.get('text','')[:4000]}\n")
    log(15*max(len(tw),1), 'tweet'); sys.exit()
if a[0] == '--yanit':
    d = xapi.get('/twitter/tweet/replies', tweetId=a[1]); tw = d.get('tweets') or d.get('replies') or []
    for t in tw[:15]: print(f"- @{(t.get('author') or {}).get('userName')} {t.get('likeCount')}♥: {re.sub(r'\s+',' ',t.get('text',''))[:300]}")
    log(15*max(len(tw),1), 'yanit'); sys.exit()
q = a[0]; saat = float(a[1]) if len(a) > 1 else 72; mf = a[2] if len(a) > 2 else '20'; ad = a[3] if len(a) > 3 else 'ara'
since = int((datetime.now(timezone.utc) - timedelta(hours=saat)).timestamp())
d = xapi.get('/twitter/tweet/advanced_search', query=f"{q} since_time:{since} -filter:retweets lang:en min_faves:{mf}", queryType='Top')
tw = d.get('tweets') or []; tw.sort(key=lambda t: -((t.get('likeCount') or 0) * (1 + min(len(t.get('text','')), 2000)/1000)))
print(f"### {q} ({len(tw)} tweet)")
for t in tw[:8]:
    print(f"- @{t['author']['userName']} ({t['author'].get('followers')}) {t.get('likeCount')}♥ {t.get('createdAt','')[4:16]} id{t['id']} len{len(t.get('text',''))}: {re.sub(r'\s+',' ',t.get('text',''))[:350]}")
log(15*max(len(tw),1), ad)
