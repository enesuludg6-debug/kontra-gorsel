"""Kural 207 ekleri: performans, yanitlar, tr, gundem, takipci. Kullanım: python3 ekler.py <komut> | tur (tarama sonunda otomatik)"""
import json, os, sys, time, re
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__)); import xapi
D = os.path.dirname(__file__); BEN = 'eufinans'
def log(ad, n, kr): open(f'{D}/kredi_log.txt', 'a').write(f"{datetime.now(timezone.utc).isoformat()} {ad} {n} ~{kr} kredi\n")
def kaydet(ad, veri): json.dump(veri, open(f'{D}/{ad}.json', 'w'), ensure_ascii=False, indent=0)

def performans():
    d = xapi.get('/twitter/user/last_tweets', userName=BEN, includeReplies='false')
    tw = (d.get('data') or {}).get('tweets') or d.get('tweets') or []
    R = [{'id': t['id'], 'tarih': t.get('createdAt'), 'gor': t.get('viewCount'), 'begeni': t.get('likeCount'), 'yanit': t.get('replyCount'),
          'rt': t.get('retweetCount'), 'alinti': t.get('quoteCount'), 'yer_imi': t.get('bookmarkCount'), 'metin': t.get('text', '')[:140]} for t in tw]
    kaydet('performans', R); log('performans', len(R), max(len(R), 1) * 15)
    for r in sorted(R, key=lambda r: -(r['gor'] or 0))[:5]: print('PERF', r['gor'], r['begeni'], r['yanit'], '|', r['metin'][:80].replace('\n', ' '))
    return R

def yanitlar(saat=3):
    since = int(time.time() - saat * 3600)
    d = xapi.get('/twitter/tweet/advanced_search', query=f'(to:{BEN} OR @{BEN} OR url:{BEN}) since_time:{since} -from:{BEN}', queryType='Latest')
    tw = d.get('tweets') or []
    R = [{'id': t['id'], 'hesap': (t.get('author') or {}).get('userName'), 'takipci': (t.get('author') or {}).get('followers'),
          'cevap_verilen': t.get('inReplyToId'), 'begeni': t.get('likeCount'), 'metin': t.get('text', '')[:300]} for t in tw]
    eski = {r['id'] for r in json.load(open(f'{D}/yanitlar.json'))} if os.path.exists(f'{D}/yanitlar.json') else set()
    yeni = [r for r in R if r['id'] not in eski]
    kaydet('yanitlar', (json.load(open(f'{D}/yanitlar.json')) if eski else []) + yeni); log('yanitlar', len(tw), max(len(tw), 1) * 15)
    for r in yeni[:10]: print('YANIT', r['hesap'], r['takipci'], '|', r['metin'][:150].replace('\n', ' '))
    return yeni

def tr(saat=1.5):
    L = json.load(open(f'{D}/tr_finans.json')); since = int(time.time() - saat * 3600); out = []; kr = 0
    g = []; gruplar = []
    for n in L:
        if len(' OR '.join(g + [f'from:{n}'])) > 420: gruplar.append(g); g = []
        g.append(f'from:{n}')
    gruplar.append(g)
    for g in gruplar:
        d = xapi.get('/twitter/tweet/advanced_search', query=f"({' OR '.join(g)}) since_time:{since} -filter:replies -filter:retweets", queryType='Latest')
        tw = d.get('tweets') or []; kr += max(len(tw), 1) * 15; out += tw
    from collections import Counter
    c = Counter(x for t in out for x in set(re.findall(r'\$[A-Z]{1,5}\b', t.get('text', ''))))
    R = {'zaman': datetime.now(timezone.utc).isoformat(), 'tweet': len(out), 'tickerlar': c.most_common(25),
         'en_iyi': [{'hesap': (t.get('author') or {}).get('userName'), 'begeni': t.get('likeCount'), 'gor': t.get('viewCount'), 'metin': t.get('text', '')[:200]}
                    for t in sorted(out, key=lambda t: -(t.get('likeCount') or 0))[:10]]}
    kaydet('tr_gundem', R); log('tr', len(out), kr)
    print('TR', len(out), 'tweet | konuşulan:', c.most_common(10))
    return R

def gundem():
    R = {}
    for ad, w in (('TR', 23424969), ('US', 23424977)):
        try:
            d = xapi.get('/twitter/trends', woeid=w, count=30)
            R[ad] = [x.get('name') or (x.get('trend') or {}).get('name') for x in (d.get('trends') or [])]
        except Exception as e: R[ad] = [f'HATA {e}']
    kaydet('gundem', R); log('gundem', 2, 30)
    print('GUNDEM US:', R.get('US', [])[:12]); print('GUNDEM TR:', R.get('TR', [])[:12])
    return R

def takipci():
    d = xapi.get('/twitter/user/info', userName=BEN)['data']
    satir = {'zaman': datetime.now(timezone.utc).isoformat(), 'takipci': d.get('followers'), 'tweet': d.get('statusesCount')}
    open(f'{D}/takipci_log.jsonl', 'a').write(json.dumps(satir) + '\n'); log('takipci', 1, 18)
    print('TAKIPCI', satir); return satir

if __name__ == '__main__':
    k = sys.argv[1] if len(sys.argv) > 1 else 'tur'
    if k == 'tur':   # her saatlik taramanın sonunda
        if not xapi.butce_ok(1500): print('BUTCE (206): ekler atlandı'); sys.exit(0)
        # Enes 07.12 20:38: yanıtlar ve gündem sorguları kapatıldı ('bunları yapma')
        from datetime import timezone, timedelta
        h = datetime.now(timezone(timedelta(hours=3))).hour
        # Enes 07.12 20:29: Türkçe tarama günde yalnız 2 kez (TSİ 12:xx ve 22:xx ilk tur), son 3 saat
        _tr_d = f'{D}/tr_son.txt'; _anahtar = datetime.now(timezone(timedelta(hours=3))).strftime('%Y-%m-%d') + f'-{h}'
        if h in (12, 22) and (not os.path.exists(_tr_d) or open(_tr_d).read().strip() != _anahtar):
            tr(3); open(_tr_d, 'w').write(_anahtar)
        else: print('TR tarama atlandı (Enes 07.12: günde 2 kez, 12:xx ve 22:xx)')   # TSİ (05.12 düzeltme: eskiden UTC'ye bakıyordu, 15:00/01:00'de çalışıyordu)
        # 08.12 düzeltme: blok saatte yalnız 1 kez (eskiden 12:xx/22:xx'teki her turda tekrar çalışıyordu, tur başına ~1.250 kredi)
        _pf_d = f'{D}/perf_son.txt'
        if (h in (12, 22) and (not os.path.exists(_pf_d) or open(_pf_d).read().strip() != _anahtar)) or not os.path.exists(f'{D}/performans.json'):
            open(_pf_d, 'w').write(_anahtar); performans(); takipci()
            import subprocess, sys as _s   # Enes 05.12 12:49: öğrenme modülü (ogren.py) her 12:00 ve 22:00
            subprocess.run([_s.executable, os.path.join(os.path.dirname(D), 'ogren.py'), 'topla', '3'])
            subprocess.run([_s.executable, os.path.join(os.path.dirname(D), 'ogren.py'), 'analiz'])
    else: globals()[k]()
