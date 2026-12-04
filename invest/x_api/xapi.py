"""twitterapi.io istemcisi. Anahtar ~/.gizli/twitterapi_key (depoya GIRMEZ)."""
import json, os, sys, time, urllib.request, urllib.parse
KEY = open(os.path.expanduser('~/.gizli/twitterapi_key')).read().strip()
BASE = 'https://api.twitterapi.io'
def get(path, **p):
    u = BASE + path + '?' + urllib.parse.urlencode({k: v for k, v in p.items() if v is not None})
    for i in range(3):
        try:
            r = urllib.request.Request(u, headers={'x-api-key': KEY})
            return json.load(urllib.request.urlopen(r, timeout=30))
        except Exception as e:
            if i == 2: raise
            time.sleep(2)
def takip(user='eufinans'):
    out, cur = [], None
    while True:
        d = get('/twitter/user/followings', userName=user, pageSize=200, cursor=cur)
        out += d.get('followings', [])
        if not d.get('has_next_page') or not d.get('next_cursor'): break
        cur = d['next_cursor']
    return out
if __name__ == '__main__':
    if sys.argv[1] == 'test':
        d = get('/twitter/user/info', userName='eufinans'); print(d.get('status'), d.get('data',{}).get('userName'))
    if sys.argv[1] == 'takip':
        L = takip()
        json.dump(L, open(os.path.join(os.path.dirname(__file__), 'takip.json'), 'w'), ensure_ascii=False)
        print(len(L))
