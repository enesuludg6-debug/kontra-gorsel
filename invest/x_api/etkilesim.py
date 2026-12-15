#!/usr/bin/env python3
"""ETKİLEŞİM TARAMASI (Enes 15.12): ilgi alanımızdaki konularda son 1,5 saatte takipçi sayısına göre
AŞIRI etkileşim almış tweetleri bulur. Hesap listesi yok; konu (tickerlar + kelimeler) üzerinden genel arama.
Kullanım: python3 invest/x_api/etkilesim.py [saat=1.5] [adet=8]    (anahtar ~/.gizli/twitterapi_key)
Puan = (beğeni + 2*RT + 2*alıntı + yanıt) / takipçi * 1000.  Çıktı: x_api/etkilesim_son.json + özet satırları.
Kredi: öğe başı ~15; konu grubu başına tek sayfa. Bütçe xapi.butce_ok() ile korunur."""
import json, os, re, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import xapi
D = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(f'{D}/etkilesim_konular.json'))
saat = float(sys.argv[1]) if len(sys.argv) > 1 else C['pencere_saat']
adet = int(sys.argv[2]) if len(sys.argv) > 2 else 8
# KREDİ KORUMASI (Enes 15.12: tüm X kredisi, portföy dahil, en az 2 ay yetsin; bakiye/62 gün)
from datetime import timedelta
_tsi = datetime.now(timezone(timedelta(hours=3)))
if _tsi.weekday() >= 5 and _tsi.hour not in C['hafta_sonu_saatleri_tsi'] and os.environ.get('ZORLA') != '1':
    print(f"HAFTA SONU: {_tsi:%H}:xx taraması atlandı (yalnız {C['hafta_sonu_saatleri_tsi']} saatleri)"); sys.exit(0)
_bugun = 0
try:
    _g = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    for _l in open(f'{D}/kredi_ham.log'):
        _p = _l.rstrip('\n').split('\t')
        if len(_p) >= 5 and _p[0][:10] == _g and _p[1] == 'etkilesim.py': _bugun += int(_p[4])
except FileNotFoundError: pass
if _bugun >= C['gunluk_tweet_kredi_tavan']:
    print(f"TWEET KREDİ TAVANI: bugün etkilesim {_bugun} >= {C['gunluk_tweet_kredi_tavan']}; tarama atlandı"); sys.exit(0)
_eco = False
try:
    _bk = xapi.bakiye(); _hiz = max(xapi.gercek_hiz(48), 1)
    if _bk / _hiz < C['hedef_gun']: _eco = True    # bu hızla 62 günden az yetiyor: ekonomi modu (eşik 2x, tek sorgu)
    print(f"BAKİYE {_bk} | son 48 s günlük ~{_hiz} (tüm araçlar) | ~{int(_bk/_hiz)} gün" + (' | EKONOMİ MODU' if _eco else ''))
except Exception as _e: print('bakiye okunamadı', str(_e)[:60])
if not xapi.butce_ok():
    print(f'BUTCE DUR: bugün {xapi.bugun_kredi()} kredi >= {xapi.gunluk_butce()}; tarama atlandı'); sys.exit(0)
since = int(time.time() - saat * 3600)
terimler = [f'${t}' for t in C['tickerlar']] + [f'"{k}"' if ' ' in k else k for k in C['kelimeler']]
gruplar, g = [], []
for x in terimler:
    if len(' OR '.join(g + [x])) > 330: gruplar.append(g); g = []
    g.append(x)
if g: gruplar.append(g)
ham, kredi = {}, 0
if _eco: gruplar = gruplar[:1]
for g in gruplar:
    if kredi >= C['tarama_basi_kredi_tavan']: print('tarama başı kredi tavanı, kalan gruplar atlandı'); break
    q = f"({' OR '.join(g)}) since_time:{since} min_faves:{C['min_begeni'] * (2 if _eco else 1)} lang:en -filter:replies -filter:retweets"
    try: d = xapi.get('/twitter/tweet/advanced_search', query=q, queryType='Top')
    except Exception as e: print('arama hatası', str(e)[:80]); continue
    tw = d.get('tweets') or []
    kredi += max(len(tw), 1) * 15
    for t in tw: ham[t['id']] = t
now = datetime.now(timezone.utc); R = []
for t in ham.values():
    a = t.get('author') or {}
    f = a.get('followers') or a.get('followersCount') or 0
    if f < C['min_takipci']: continue
    if re.search('|'.join(C.get('gurultu', [])), t.get('text', ''), re.I) and C.get('gurultu'): continue
    ts = datetime.strptime(t['createdAt'], '%a %b %d %H:%M:%S %z %Y')
    yas = (now - ts).total_seconds() / 3600
    if yas > saat + 0.1: continue
    e = (t.get('likeCount') or 0) + 2 * (t.get('retweetCount') or 0) + 2 * (t.get('quoteCount') or 0) + (t.get('replyCount') or 0)
    p = e / f * 1000
    if p < C['en_az_etkilesim_1000']: continue
    R.append({'id': t['id'], 'hesap': a.get('userName', '?'), 'takipci': f, 'yas_s': round(yas, 2), 'begeni': t.get('likeCount'),
              'rt': t.get('retweetCount'), 'alinti': t.get('quoteCount'), 'gor': t.get('viewCount'), 'puan': round(p, 1),
              'tik': sorted(set(re.findall(r'\$[A-Za-z]{1,5}\b', t.get('text', '')))),
              'url': t.get('url') or f"https://x.com/{a.get('userName','i')}/status/{t['id']}",
              'metin': t.get('text', '')[:500]})
R.sort(key=lambda r: -r['puan'])
json.dump(R, open(f'{D}/etkilesim_son.json', 'w'), ensure_ascii=False, indent=1)
print(f"ETKİLEŞİM: {len(gruplar)} sorgu, {len(ham)} tweet, ~{kredi} kredi, eşik üstü {len(R)} (son {saat} saat)")
for r in R[:adet]:
    m = ' '.join(r['metin'].split())[:260]
    print(f"{r['puan']:6.1f}/1000 | @{r['hesap']} {r['takipci']} tk | {r['begeni']} beğeni {r['rt']} RT {r['alinti']} alıntı | yaş {r['yas_s']} s | id {r['id']}\n   {m}")
