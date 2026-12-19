"""X veri istemcisi. 19.12.2026: twitterapi.io kalıcı kapandı (HTTP 410) -> GetXAPI (api.getxapi.com, Bearer). Anahtar ~/.gizli/twitterapi_key (dosya adı eski, içi artık GetXAPI anahtarı; depoya GIRMEZ).
GetXAPI uyarlaması: advanced_search query->q, queryType->product, has_more->has_next_page; user/last_tweets = from:<kullanıcı> araması. Diğer uçlar (followings, user/info) doğrulanmadı."""
import json, os, sys, time, urllib.request, urllib.parse
_kf = os.path.expanduser('~/.gizli/twitterapi_key')
KEY = open(_kf).read().strip() if os.path.exists(_kf) else os.environ.get('TWITTERAPI_KEY', '')  # yoksa anahtarsız: bulut ağ sırrı ekler
BASE = 'https://api.getxapi.com'
def _kaydet(path, d):
    """MERKEZİ KREDİ KAYDI (Enes 09.12 12:59): her çağrı x_api/kredi_ham.log'a script + uç + dönen öğe sayısı + tahmini kredi.
    Tahmin: twitterapi.io öğe başı ~15 kredi, çağrı başı en az 15 (bakiye çağrısı ücretsiz sayılır)."""
    try:
        import datetime as _d
        if path.startswith('/oapi/my'): return
        n = 0
        if isinstance(d, dict):
            ic = d.get('data') if isinstance(d.get('data'), dict) else {}
            for k in ('tweets', 'followings', 'followers', 'users', 'replies'):
                for v in (d.get(k), ic.get(k)):
                    if isinstance(v, list): n = max(n, len(v))
            if isinstance(d.get('data'), list): n = max(n, len(d['data']))
        kr = max(15, 15 * n)
        betik = os.path.basename(sys.argv[0] or '?')
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kredi_ham.log'), 'a') as f:
            f.write(f"{_d.datetime.now(_d.timezone.utc).isoformat(timespec='seconds')}\t{betik}\t{path}\t{n}\t{kr}\n")
    except Exception:
        pass
def get(path, **p):
    son = None
    if path == '/twitter/user/last_tweets':   # GetXAPI'de ayrı uç doğrulanmadı: aynı arama ucu
        son = 'son'
        q = 'from:' + p.pop('userName') + (' -filter:replies' if p.pop('includeReplies', None) == 'false' else '')
        p = {'query': q, 'queryType': 'Latest'}; path = '/twitter/tweet/advanced_search'
    if path == '/twitter/tweet/advanced_search':
        p = dict(p); p['q'] = p.pop('query', None); p['product'] = p.pop('queryType', 'Latest')
    u = BASE + path + '?' + urllib.parse.urlencode({k: v for k, v in p.items() if v is not None})
    for i in range(8):
        try:
            r = urllib.request.Request(u, headers=({'Authorization': 'Bearer ' + KEY} if KEY else {}))
            d = json.load(urllib.request.urlopen(r, timeout=30))
            if isinstance(d, dict):
                if 'has_more' in d and 'has_next_page' not in d: d['has_next_page'] = d['has_more']
                if son: d = {'data': {'tweets': d.get('tweets') or []}, 'tweets': d.get('tweets') or []}
            _kaydet(path, d)
            return d
        except Exception as e:
            if getattr(e, 'code', 0) in (401, 402, 410) or i == 7: raise
            if getattr(e, 'code', 0) == 429:   # GetXAPI: {"retry_after": sn}; kibarca bekle
                try: w = int(json.loads(e.read()).get('retry_after', 2))
                except Exception: w = 2
                time.sleep(min(max(w, 1), 20) + 1)
            else: time.sleep(2)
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


# KURAL 206 KREDİ BÜTÇESİ (Enes 04.12 15:40): kalan kredi EN AZ 3 AY gitmeli.
# KURAL 206-C (Enes 04.12 22:13): sabit tavan YOK; kural 'kredi en az 2 ay yetsin'. Günlük bütçe = bakiye / (hedef bitiş tarihine kalan gün).
# Hedef bitiş = son yükleme tarihi + 60 gün; yeni yükleme olunca HEDEF_BITIS güncellenir.
HEDEF_BITIS = '2027-02-02'
def gunluk_butce():
    import datetime as _d, json as _j
    kalan_gun = max((_d.date.fromisoformat(HEDEF_BITIS) - _d.date.today()).days, 1)
    try:
        bak = [l for l in open(os.path.join(os.path.dirname(__file__), 'kredi_log.txt')) if 'BAKIYE' in l][-1]
        b = int(bak.split('BAKIYE')[1].split()[0])
    except Exception:
        b = 1_800_000
    return int(b / kalan_gun)
def bugun_kredi():
    import datetime as _d
    g = _d.datetime.now(_d.timezone.utc).strftime('%Y-%m-%d'); s = 0
    try:
        for l in open(os.path.join(os.path.dirname(__file__), 'kredi_log.txt')):
            if l.startswith(g) and '~' in l: s += int(l.split('~')[1].split()[0])
    except FileNotFoundError: pass
    return s
def gercek_hiz(saat=48):
    """Bakiye kaydından gerçek günlük harcama (tüm araçlar dahil). Enes 07.12: eski 'bu hızla' yalnız tara.py çağrılarını sayıyordu."""
    import datetime as _d
    R = []
    for l in open(os.path.join(os.path.dirname(__file__), 'kredi_log.txt')):
        if 'BAKIYE' in l:
            try: R.append((_d.datetime.fromisoformat(l.split()[0]), int(l.split('BAKIYE')[1].split()[0])))
            except Exception: pass
    if len(R) < 2: return None
    son = R[-1]; sinir = son[0] - _d.timedelta(hours=saat)
    ilk = next((r for r in R if r[0] >= sinir), R[0])
    gun = (son[0] - ilk[0]).total_seconds() / 86400
    return int((ilk[1] - son[1]) / gun) if gun > 0.2 and ilk[1] > son[1] else None
def bakiye():
    try:
        d = get('/oapi/my/info'); return (d.get('recharge_credits') or 0) + (d.get('total_bonus_credits') or 0)
    except Exception: return 0   # GetXAPI'de bakiye ucu doğrulanmadı
def butce_ok(ek=0):
    """Günlük tavan ve kalan gün kontrolü. False dönerse ek tarama (TA genişletme vb.) yapılmaz."""
    b = bugun_kredi(); return b + ek <= gunluk_butce()
