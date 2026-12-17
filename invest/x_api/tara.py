"""Saatlik tarama (kural 196/199): liste50 hesaplarının son N saatteki orijinal tweetlerini çeker, puanlar."""
import json, os, sys, time, re, statistics as st
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__)); import xapi
D = os.path.dirname(__file__)
L = json.load(open(f'{D}/liste50.json'))
# HIZLI=1 (Enes 05.12 18:02, 15 dk hızlı tarama): yalnız haber hızı yüksek ilk 12 hesap + büyük haber hesapları
if os.environ.get('HIZLI') == '1':
    L = L[:12] + [h for h in ('KobeissiLetter', 'unusual_whales', 'DeItaone') if h not in L[:12]]
saat = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5
from datetime import datetime as _dt, timezone as _tz, timedelta as _td
if _dt.now(_tz(_td(hours=3))).weekday() >= 5 and saat < 6: saat = 6.0   # Enes 05.12 15:11: hafta sonu X sessiz, tarama 6 saate bakar
since = int(time.time() - saat * 3600)
# hesap medyan görüntülenme (göreli hız için)
ham = json.load(open(f'{D}/son_tweetler.json')) if os.path.exists(f'{D}/son_tweetler.json') else {}  # yeni hesapta yok (gitignore): medyan 1 sayılır
med = {n: (st.median([t.get('viewCount') or 0 for t in ham.get(n)]) if ham.get(n) else 1) or 1 for n in L}
gruplar, g = [], []
for n in L:
    if len(' OR '.join(g + [f'from:{n}'])) > 420: gruplar.append(g); g = []
    g.append(f'from:{n}')
gruplar.append(g)
# KURAL 206-C: ABD açılışından önce (10:00-16:59 TSİ) 2 saatte bir tara (tek saatlerde atla), kredi 2 ay yetsin
_tsi = (datetime.now(timezone.utc).hour + 3) % 24
if 10 <= _tsi <= 16 and _tsi % 2 == 1 and os.environ.get('ZORLA') != '1':
    print(f'SEYREK (206-C): {_tsi}:xx açılış öncesi tek saat, tarama atlandı'); sys.exit(0)
if not xapi.butce_ok():
    print(f'BUTCE DUR (206): bugün {xapi.bugun_kredi()} kredi >= {xapi.gunluk_butce()}; tarama atlandı'); sys.exit(0)
out, kredi = [], 0
for g in gruplar:
    # KREDİ (Enes 05.12 18:39 madde 5): ana sorguda min_faves:20 (çok yeni tweet 20 beğeniye ulaşmamış olabilir; HIZLI taramada uygulanmaz)
    q = f"({' OR '.join(g)}) since_time:{since} -filter:replies -filter:retweets" + ('' if os.environ.get('HIZLI') == '1' else ' min_faves:20')
    cur = None
    for _ in range(5):
        d = xapi.get('/twitter/tweet/advanced_search', query=q, queryType='Latest', cursor=cur)
        tw = d.get('tweets') or []
        kredi += max(len(tw), 1) * 15
        out += tw
        if not d.get('has_next_page') or not tw: break
        cur = d.get('next_cursor')
now = datetime.now(timezone.utc)
R = []
for t in out:
    a = (t.get('author') or {}).get('userName', '?')
    ts = datetime.strptime(t['createdAt'], '%a %b %d %H:%M:%S %z %Y')
    yas = max((now - ts).total_seconds() / 3600, 0.1)
    v = t.get('viewCount') or 0
    hiz = v / max(med.get(a, 1), 1) / min(yas, 1) if yas < 1 else v / max(med.get(a, 1), 1)
    tik = re.findall(r'\$[A-Z]{1,5}\b', t.get('text', ''))
    rakam = len(re.findall(r'\d', t.get('text', ''))) > 3
    _tk = (t.get('author') or {}).get('followers') or 0   # Enes 17.12 madde 16: takipçiye göre etkileşim
    _et = (t.get('likeCount') or 0) + 2 * (t.get('retweetCount') or 0) + (t.get('quoteCount') or 0) + (t.get('replyCount') or 0)
    R.append({'id': t['id'], 'hesap': a, 'yas_s': round(yas, 1), 'gor': v, 'begeni': t.get('likeCount'), 'hiz': round(hiz, 2),
              'takipci': _tk, 'etk': _et, 'etk_oran': round(_et / _tk * 1000, 2) if _tk >= 1000 else 0,
              'tik': sorted(set(tik)), 'rakam': rakam, 'medya': bool((t.get('extendedEntities') or {}).get('media')),
              'metin': t.get('text', '')[:400]})
# çoklu sinyal
from collections import Counter
c = Counter(x for r in R for x in r['tik'])
for r in R:
    r['coklu'] = max([c[x] for x in r['tik']] or [0])
    r['puan'] = round(min(r['hiz'], 5) * 2 + (r['coklu'] >= 2) * 2 + r['rakam'] * 1.5 + bool(r['tik']) * 1, 2)
# KITAP3: son 6 saatte DONGU'da geçen $TICKER'lar 'ATILDI' işaretlenir, puanı yarıya iner (aynı konuyu iki kez atmayalım)
try:
    _dl = open(os.path.join(os.path.dirname(D), 'DONGU.md'), encoding='utf-8').read().splitlines()[-40:]
    _bug = datetime.now().strftime('(%d.%m)'); _saat = datetime.now().hour
    _atilan = set()
    for _l in _dl:
        _m = re.match(r'- (\d\d):\d\d \((\d\d\.\d\d)\)', _l)
        if _m and f'({_m.group(2)})' == _bug and (_saat - int(_m.group(1))) % 24 <= 6:
            _atilan |= set(re.findall(r'\$[A-Z]{1,5}\b', _l.replace('\\$', '$')))
    for r in R:
        if set(r['tik']) & _atilan: r['puan'] = round(r['puan'] / 2, 2); r['metin'] = '[ATILDI] ' + r['metin']
except Exception as _e: print('atilan filtresi okunamadı', _e)
# KONU PUANI (Enes 05.12 18:39 madde 3): alt_veri/konu_agirlik.json (ogren.py konu_agirlik, aylık) -> hisse ya da tür ortalama oranı
try:
    _kw = json.load(open(os.path.join(os.path.dirname(D), 'alt_veri', 'konu_agirlik.json')))
    sys.path.insert(0, os.path.dirname(D)); from ogren import KONU as _KONU
    for r in R:
        w = max([_kw['ticker'][t] for t in r['tik'] if t in _kw['ticker']] or [0])
        if not w:
            _k = [n for n, rx in _KONU.items() if re.search(rx, r['metin'].lower())]
            w = _kw['tur'].get(_k[0] if _k else 'diğer', 1)
        r['agirlik'] = w; r['puan'] = round(r['puan'] + max(-1.5, min(2.0, (w - 1) * 2)), 2)
except Exception as _e: print('konu_agirlik okunamadı', _e)
# ORTAK PUAN (Enes 17.12 madde 16): kaynak hesapta takipçiye göre etkileşim x bizim sayfada o konunun tuttuğu çarpan (konu_agirlik, en çok 4)
for r in R: r['ortak'] = round(r.get('etk_oran', 0) * min(max(r.get('agirlik', 1), 0.3), 4), 2)
R.sort(key=lambda r: -r['puan'])
json.dump(R, open(f'{D}/tarama_son.json', 'w'), ensure_ascii=False)
open(f'{D}/kredi_log.txt', 'a').write(f"{now.isoformat()} tarama {len(R)} tweet ~{kredi} kredi{' HIZLI' if os.environ.get('HIZLI') == '1' else ' mf20'} {saat}s\n")
print(f'{len(R)} tweet, ~{kredi} kredi, çoklu: {c.most_common(8)}')
# HIZ KURALI (Enes 05.12 18:34): yaşı < 1 saat ve çoklu sinyali >= 3 (aynı $TICKER'ı 3+ hesap konuşuyor) -> nabzı beklemeden hemen yaz, shareNow
_hemen = [r for r in R if r['yas_s'] < 1 and r['coklu'] >= 3 and not r['metin'].startswith('[ATILDI]')]
for r in _hemen: print('HEMEN', r['tik'], r['hesap'], r['yas_s'], 's |', r['metin'][:160].replace('\n', ' '))
if not _hemen: print('HEMEN yok')
# PORTFÖYE İLET (Enes 15.12): ilgili $TICKER geçen gönderiler ham haliyle portföy kutusuna (yorum yok)
try: import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(D), 'portfoye_ilet.py'), 'tara'], timeout=30)
except Exception as _e: print('portföye iletilemedi', _e)
# YANIT TASLAĞI (Enes 05.12 18:39 madde 7): favori 4 + medyanı en yüksek 10 hesap, 15 dk içinde bizim alanda paylaşım -> Enes'e 2-3 yanıt taslağı (Enes atar)
_buyuk = ['StockSavvyShay', 'aleabitoreddit', 'Venu_7_', 'DSAkdag'] + [n for n, _ in sorted(med.items(), key=lambda x: -x[1])[:10]]
for r in R:
    if r['hesap'] in _buyuk and r['yas_s'] <= 0.25 and (r['tik'] or re.search(r'yapay zeka|\bai\b|chip|gpu|memory|dram|nand|data ?center|quantum|semis?', r['metin'].lower())):
        print('YANIT', r['hesap'], r['id'], r['yas_s'], 's |', r['metin'][:160].replace('\n', ' '))
for r in R[:25]:
    print(r['puan'], r['hesap'], r['yas_s'], 's', r['gor'], 'hiz', r['hiz'], r['tik'], '|', r['metin'][:230].replace('\n', ' '))

# KURAL 216 (Enes 04.12 19:34 'teknikleri sen bulma, ben atıcam sen yapıcan'): TA taraması kapalı. Açmak için TA_TARA=1.
if os.environ.get('TA_TARA') == '1':
    # KURAL 205: teknik analiz havuzu (grafikli tweetler), ayrı sorgu
    if not xapi.butce_ok(500):
        print('BUTCE (206): TA sorgusu atlandı'); TA = None
    TA = json.load(open(f'{D}/ta_hesaplar.json'))
    q = f"({' OR '.join('from:'+n for n in TA)}) since_time:{since} filter:media -filter:replies -filter:retweets"
    d = xapi.get('/twitter/tweet/advanced_search', query=q, queryType='Latest')
    tw = d.get('tweets') or []; kr = max(len(tw), 1) * 15
    TAR = [{'id': t['id'], 'hesap': (t.get('author') or {}).get('userName'), 'begeni': t.get('likeCount'), 'gor': t.get('viewCount'),
            'tik': sorted(set(re.findall(r'\$[A-Z]{1,5}\b', t.get('text', '')))),
            'medya': [m.get('media_url_https') for m in ((t.get('extendedEntities') or {}).get('media') or [])],
            'metin': t.get('text', '')[:400]} for t in tw]
    TAR.sort(key=lambda r: -(r['begeni'] or 0))
    json.dump(TAR, open(f'{D}/ta_aday.json', 'w'), ensure_ascii=False)
    open(f'{D}/kredi_log.txt', 'a').write(f"{now.isoformat()} ta {len(TAR)} tweet ~{kr} kredi\n")
    print(f'\nTA ADAY {len(TAR)} (~{kr} kredi)')
    for r in TAR[:10]: print(r['begeni'], r['hesap'], r['tik'], '|', r['metin'][:160].replace('\n', ' '))
else:
    print('\nTA taraması kapalı (216): TA fikirlerini Enes gönderir')

try:
    bk = xapi.bakiye(); gun = bk / max(xapi.bugun_kredi(), 1)
    open(f'{D}/kredi_log.txt', 'a').write(f"{now.isoformat()} BAKIYE {bk}\n")
    _h = xapi.gercek_hiz() or xapi.bugun_kredi()
    print(f'BAKIYE {bk} kredi | bugün tarama {xapi.bugun_kredi()} | gerçek günlük harcama (son 48 s, tüm araçlar) ~{_h} | bu hızla ~{int(bk/max(_h,1))} gün' + ('  !!! 60 GÜN ALTI' if bk / max(_h, 1) < 60 else ''))
except Exception as e: print('bakiye okunamadı', e)

# KURAL 207: ekler (yanıtlar, TR finans, gündem; 12:00 ve 22:00 performans + takipçi)
import subprocess; subprocess.run([sys.executable, os.path.join(D, 'ekler.py'), 'tur'])
