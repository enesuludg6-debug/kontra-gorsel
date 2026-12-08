#!/usr/bin/env python3
"""ogren.py — TWEET ÖĞRENME (Enes 05.12 12:49: "ne tarz tweetler tutuyor bak; konuşma dili, uzunluk, konu, görüş,
görsel... zamanla öğrensin ve bana kural teklif etsin").

  python3 invest/ogren.py topla [sayfa=5]   X'ten kendi tweetlerimizi tam metin + metrikle çeker, alt_veri/tweet_ogren.jsonl günceller
  python3 invest/ogren.py analiz            olgun tweetlerde (>=24 saat) her özelliğin etkisini ölçer -> alt_veri/ogrenme_aday.md
  python3 invest/ogren.py meta <buffer_id> <tur> <kalip> <gorsel_tur>   yayın anında tweetin türünü kaydeder (görsel türü X'ten bilinmez)

Ölçü: ham görüntülenme değil, hesabın büyümesini dengelemek için ORAN = görüntülenme / o tarihten önceki 14 günün medyanı.
Bir özellik grubu (ör. 'görüş var') en az MIN_N olgun tweette, oran medyanı diğer gruba göre +%40 / -%30 farklıysa ADAY olur.
Aday iki ayrı haftalık kontrolde (Pazar rüya) aynı yönde kalırsa Enes'e KURAL TEKLİFİ gider; kural kendiliğinden uygulanmaz.
"""
import json, os, re, sys, statistics as st
from datetime import datetime, timedelta, timezone
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, 'alt_veri')
sys.path.insert(0, os.path.join(D, 'x_api'))
VERI = os.path.join(A, 'tweet_ogren.jsonl'); META = os.path.join(A, 'tweet_meta.jsonl'); ADAY = os.path.join(A, 'ogrenme_aday.md')
BEN = 'eufinans'; TSI = timezone(timedelta(hours=3)); MIN_N = 6

def oku(p):
    return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []

def topla(sayfa=5):
    import xapi
    eski = {r['id']: r for r in oku(VERI)}; cur = None; n = 0
    for _ in range(int(sayfa)):
        p = dict(userName=BEN, includeReplies='false')
        if cur: p['cursor'] = cur
        d = xapi.get('/twitter/user/last_tweets', **p)
        tw = (d.get('data') or {}).get('tweets') or d.get('tweets') or []
        for t in tw:
            if t.get('isRetweet') or t.get('retweeted_tweet'): continue
            m = (t.get('extendedEntities') or {}).get('media') or []
            r = eski.get(t['id'], {}); r.update(id=t['id'], tarih=t.get('createdAt'), metin=t.get('text', ''),
                gor=t.get('viewCount') or 0, begeni=t.get('likeCount') or 0, yanit=t.get('replyCount') or 0,
                rt=t.get('retweetCount') or 0, alinti=t.get('quoteCount') or 0, yer_imi=t.get('bookmarkCount') or 0,
                medya=(m[0].get('type') if m else 'yok'), alintili=bool(t.get('isQuote')), olcum=datetime.now(TSI).isoformat(timespec='minutes'))
            eski[t['id']] = r; n += 1
        open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'x_api', 'kredi_log.txt'), 'a').write(f"{datetime.now(TSI).astimezone().isoformat()} ogren_topla {len(tw)} ~{max(len(tw), 1) * 15} kredi\n")   # 08.12: eskiden loglanmıyordu
        if not d.get('has_next_page') or not d.get('next_cursor'): break
        cur = d['next_cursor']
    with open(VERI, 'w') as f:
        for r in sorted(eski.values(), key=lambda r: r['id']): f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(f'topla: {n} tweet okundu, toplam {len(eski)} kayıt')

KONU = {'kuantum': r'kuantum|kübit|p ?= ?bqp|\$(ionq|rgti|qbts|laes|arqq)', 'kripto': r'\$(btc|eth|mstr|ibit)|bitcoin|kripto',
        'cip/yz': r'\$(nvda|amd|avgo|tsm|mu|intc|mrvl|crdo|alab)|yapay zeka|gpu|veri merkezi|çip', 'makro/fed': r'fed|faiz|enflasyon|istihdam|ism|tarım dışı|cpi|pce',
        'bilanco': r'bilanço|çeyre|rehber|hisse başı kâr|beklenti', 'opsiyon': r'call|put|kontrat|prim|opsiyon', 'piyasa': r'\$(qqq|spy)|endeks|vix|korku|nasdaq|s&p',
        'yazilim': r'\$(orcl|crm|snow|now|adbe|msft|googl|meta)|yazılım|bulut'}
GORUS = r'\b(bence|bana göre|düşünüyorum|kanımca|beğendim|beğenmedim|olumlu|olumsuz|gerek yok|izliyoruz|bakacağız|önemli)\b'
SADE = r'\b(basitçe|kısaca|yani|şöyle düşünün|örneğin)\b'

def ozellik(r):
    t = r['metin']; l = t.lower(); w = len(t.split()); p = len([x for x in re.split(r'\n\s*\n', t) if x.strip()])
    dt = datetime.strptime(r['tarih'], '%a %b %d %H:%M:%S %z %Y').astimezone(TSI)
    f = {'uzunluk': 'kısa (<=30)' if w <= 30 else 'orta (31-60)' if w <= 60 else 'uzun (>60)',
         'paragraf': f'{min(p, 4)}{"+" if p >= 4 else ""} paragraf', 'gorus': 'görüş var' if re.search(GORUS, l) else 'görüş yok',
         'sade_dil': 'sade anlatım' if re.search(SADE, l) else 'düz', 'rakam': 'rakamsız' if not re.search(r'\d', t) else ('1-2 rakam' if len(re.findall(r'\d+[.,]?\d*', t)) <= 2 else '3+ rakam'),
         'ticker': f'{min(len(set(re.findall(r"\$[A-Za-z]{1,5}", t))), 3)} ticker', 'gorsel': {'photo': 'görselli', 'video': 'video', 'animated_gif': 'gif'}.get(r.get('medya'), 'görselsiz'),
         'saat': f'{dt.hour // 3 * 3:02d}-{dt.hour // 3 * 3 + 3:02d} TSİ', 'gun': 'hafta sonu' if dt.weekday() >= 5 else 'hafta içi',
         'ilk_satir': 'ilk satır rakamla' if re.match(r'\s*[\d$%]', t) else 'ilk satır sözle', 'alinti': 'alıntı' if r.get('alintili') else 'kendi tweeti'}
    k = [n for n, rx in KONU.items() if re.search(rx, l)]; f['konu'] = k[0] if k else 'diğer'
    m = META_D.get(r['id']) or {}
    if m: f['tur'] = m.get('tur', '?'); f['gorsel_tur'] = m.get('gorsel_tur', '?')
    return f, dt

META_D = {}
def _norm(t): return re.sub(r'https?://\S+|\s+', ' ', t).strip().lower()[:60]
def kaynak_ekle(R):
    """Enes'in elle attığı (Buffer via=network / eski csv kaynak=enes) ile sistem tweetini ayırır; görsel türünü dosya adından çıkarır."""
    import csv
    bk = {_norm(b['metin']): b for b in oku(os.path.join(A, 'buffer_kaynak.jsonl')) if b.get('metin')}
    eski = {}
    pv = os.path.join(D, 'performans_veri.csv')
    if os.path.exists(pv):
        for c in csv.DictReader(open(pv)):
            if c.get('kaynak') in ('enes', 'sistem'): eski[f"{c['tarih']} {c['saat']}"] = c['kaynak']
    for r in R:
        b = bk.get(_norm(r['metin']))
        if b:
            r['_kaynak'] = 'enes' if b['via'] == 'network' else 'sistem'; g = b.get('gorsel', '').lower()
            r['_gtur'] = ('grafik' if any(k in g for k in ('tv', 'btc', 'mstr', 'grafik', 'korku', 'vadeli')) else 'logo' if any(k in g for k in ('logo', 'kuantum', 'openai', 'pqc', 'nvda', 'tsm', 'baslik')) else 'diğer görsel') if g else 'görselsiz'
            continue
        dt = r['_dt']; k = None
        for dk in (0, -1, 1, -2, 2):
            k = eski.get((dt + timedelta(minutes=dk)).strftime('%Y-%m-%d %H:%M'))
            if k: break
        r['_kaynak'] = k or 'bilinmiyor'

def analiz():
    global META_D
    META_D = {m.get('tweet_id') or m.get('buffer_id'): m for m in oku(META)}
    R = oku(VERI); simdi = datetime.now(TSI)
    if not R: print('veri yok: önce topla'); return
    for r in R: r['_f'], r['_dt'] = ozellik(r)
    kaynak_ekle(R)
    for r in R:
        r['_f']['kaynak'] = r['_kaynak']
        if r.get('_gtur'): r['_f']['gorsel_turu'] = r['_gtur']
    import collections; print('kaynak:', dict(collections.Counter(r['_kaynak'] for r in R)))
    R.sort(key=lambda r: r['_dt'])
    for i, r in enumerate(R):   # büyümeye karşı normalize: önceki 14 günün medyanı
        once = [x['gor'] for x in R[:i] if r['_dt'] - timedelta(days=14) <= x['_dt'] < r['_dt']]
        r['_oran'] = r['gor'] / max(st.median(once), 1) if len(once) >= 3 else None
        r['_etk'] = (r['begeni'] + r['rt'] + r['yanit'] + r['alinti'] + r['yer_imi']) / max(r['gor'], 1)
    O = [r for r in R if r['_oran'] is not None and simdi - r['_dt'] >= timedelta(hours=24) and r['_kaynak'] == 'sistem']
    E = [r for r in R if r['_oran'] is not None and r['_kaynak'] == 'enes']
    sat = [f'# ÖĞRENME ADAYLARI (ogren.py, {simdi:%d.%m %H:%M}) — {len(O)} olgun SİSTEM tweeti (>=24 saat), ölçü: görüntülenme / önceki 14 gün medyanı (tüm hesap)', '',
           f"Enes'in elle attıkları ayrı tutuldu: {len(E)} tweet, oran medyanı {st.median([r['_oran'] for r in E]) if E else 0:.2f} (karşılaştırma için; sistemin hedefi bu ses).", '']
    if len(O) < 2 * MIN_N:
        sat.append(f'Veri az ({len(O)} olgun tweet; anlamlı karşılaştırma için en az {2 * MIN_N}). Toplama sürüyor.'); open(ADAY, 'w').write('\n'.join(sat) + '\n'); print('\n'.join(sat)); return
    genel = st.median(r['_oran'] for r in O); bul = []
    for ad in sorted({k for r in O for k in r['_f']}):
        gr = {}
        for r in O: gr.setdefault(r['_f'].get(ad, '?'), []).append(r)
        for deger, L in gr.items():
            dis = [r for r in O if r['_f'].get(ad) != deger]
            if len(L) < MIN_N or len(dis) < MIN_N: continue
            a, b = st.median(r['_oran'] for r in L), st.median(r['_oran'] for r in dis)
            fark = a / b - 1 if b else 0; etk = st.median(r['_etk'] for r in L) / max(st.median(r['_etk'] for r in dis), 1e-9) - 1
            bul.append((fark, ad, deger, len(L), a, etk))
    bul.sort(key=lambda x: -abs(x[0]))
    sat += ['| özellik | grup | n | oran medyanı | diğerlerine göre | etkileşim farkı | durum |', '|---|---|---|---|---|---|---|']
    for fark, ad, deger, n, a, etk in bul[:20]:
        durum = 'ADAY+' if fark >= 0.40 else 'ADAY-' if fark <= -0.30 else 'izle'
        sat.append(f'| {ad} | {deger} | {n} | {a:.2f} | {fark:+.0%} | {etk:+.0%} | {durum} |')
    en = sorted(O, key=lambda r: -r['_oran'])
    sat += ['', 'EN İYİ 3 (oran): ' + ' / '.join(f"{r['_oran']:.1f}x {r['metin'][:50]!r}" for r in en[:3]),
            'EN KÖTÜ 3 (oran): ' + ' / '.join(f"{r['_oran']:.1f}x {r['metin'][:50]!r}" for r in en[-3:]),
            '', f'Genel oran medyanı {genel:.2f}. ADAY satırları Pazar rüyasında önceki haftayla karşılaştırılır; iki hafta aynı yönde kalan Enes\'e KURAL TEKLİFİ olarak gider (kendiliğinden uygulanmaz).']
    open(ADAY, 'w').write('\n'.join(sat) + '\n'); print('\n'.join(sat))

def meta(bid, tur, kalip, gtur, tweet_id=''):
    open(META, 'a').write(json.dumps({'buffer_id': bid, 'tweet_id': tweet_id, 'tur': tur, 'kalip': kalip, 'gorsel_tur': gtur,
                                      'zaman': datetime.now(TSI).isoformat(timespec='minutes')}, ensure_ascii=False) + '\n'); print('meta kaydı', bid)


def konu_agirlik():
    """(Enes 05.12 18:39 madde 3) Hisse ve tweet türü başına ortalama görüntülenme oranı -> alt_veri/konu_agirlik.json (aylık).
    Oran = görüntülenme / önceki 14 günün medyanı (hesap büyümesi dengelenir); yalnız sistem tweetleri. tara.py puanına eklenir."""
    global META_D
    META_D = {m.get('tweet_id') or m.get('buffer_id'): m for m in oku(META)}
    R = oku(VERI)
    for r in R: r['_f'], r['_dt'] = ozellik(r)
    kaynak_ekle(R); R = [r for r in R if r['_kaynak'] != 'enes']; R.sort(key=lambda r: r['_dt'])
    import statistics, collections
    for i, r in enumerate(R):
        once = [x['gor'] for x in R[:i] if (r['_dt'] - x['_dt']).days <= 14]
        r['_oran'] = r['gor'] / (statistics.median(once) or 1) if len(once) >= 5 else None
    T, K = collections.defaultdict(list), collections.defaultdict(list)
    for r in R:
        if r['_oran'] is None: continue
        for t in set(re.findall(r'\$[A-Z]{1,5}\b', r['metin'])): T[t].append(r['_oran'])
        K[r['_f']['konu']].append(r['_oran'])
    out = {'tarih': datetime.now(TSI).strftime('%Y-%m-%d'), 'n': sum(1 for r in R if r['_oran']),
           'ticker': {t: round(statistics.mean(v), 2) for t, v in T.items() if len(v) >= 2},
           'tur': {k: round(statistics.mean(v), 2) for k, v in K.items() if len(v) >= 3}}
    json.dump(out, open(os.path.join(A, 'konu_agirlik.json'), 'w'), ensure_ascii=False, indent=1)
    print('konu_agirlik:', out['n'], 'tweet;', 'tür', out['tur']); print('ticker (ilk 10):', sorted(out['ticker'].items(), key=lambda x: -x[1])[:10])

def tr(gun=7, n=10):
    """G11 (Enes 05.12): x_api/tr_finans.json hesaplarının son 7 günde en çok görüntülenen 10 tweetinin BİÇİMİ.
    İçerik kopyalanmaz; yalnız uzunluk, paragraf, görsel, ilk satır, saat, ticker. Sonuç ogrenme_aday.md sonuna."""
    import xapi, concurrent.futures as cf, collections
    H = json.load(open(os.path.join(D, 'x_api', 'tr_haftalik.json')))['hesaplar']  # Enes 07.12: 20 hesap (eski tr_finans 60)
    sinir = datetime.now(TSI) - timedelta(days=int(gun))
    def tek(u):
        try: d = xapi.get('/twitter/user/last_tweets', userName=u, includeReplies='false')
        except Exception: return []
        return (d.get('data') or {}).get('tweets') or d.get('tweets') or []
    R = []
    with cf.ThreadPoolExecutor(8) as ex:
        for u, tw in zip(H, ex.map(tek, H)):
            for t in tw:
                if t.get('isRetweet') or t.get('retweeted_tweet'): continue
                try: dt = datetime.strptime(t['createdAt'], '%a %b %d %H:%M:%S %z %Y')
                except Exception: continue
                if dt < sinir: continue
                m = (t.get('extendedEntities') or {}).get('media') or []
                R.append({'id': t['id'], 'u': u, 'tarih': t['createdAt'], 'metin': t.get('text', ''), 'gor': t.get('viewCount') or 0,
                          'medya': (m[0].get('type') if m else 'yok'), 'alintili': bool(t.get('isQuote'))})
    R.sort(key=lambda r: -r['gor']); top = R[:int(n)]
    if not top: print('tr: veri yok'); return
    say = collections.defaultdict(collections.Counter)
    for r in top:
        f, _ = ozellik(r)
        for k in ('uzunluk', 'paragraf', 'gorsel', 'ilk_satir', 'saat', 'ticker', 'konu', 'alinti'): say[k][f[k]] += 1
    out = [f"\n## TR HESAPLAR — onlarda ne tuttu ({datetime.now(TSI):%d.%m %H:%M}; {len(H)} hesap, son {gun} gün {len(R)} tweet, en çok görüntülenen {len(top)})",
           'Yalnız biçim; içerik kopyalanmaz (G11). Bizim ADAY satırlarıyla yan yana okunur.', '']
    for k, c in say.items(): out.append(f"- {k}: " + ', '.join(f"{a} {b}/{len(top)}" for a, b in c.most_common()))
    out.append(f"- görüntülenme aralığı: {top[-1]['gor']:,} - {top[0]['gor']:,}; hesaplar: " + ', '.join(sorted(set('@' + r['u'] for r in top))))
    open(os.path.join(D, 'alt_veri', 'ogrenme_aday.md'), 'a', encoding='utf-8').write('\n'.join(out) + '\n')
    print('\n'.join(out)); print('kredi ~', len(H) * 20 * 15)

if __name__ == '__main__':
    a = sys.argv[1:] or ['analiz']
    if a[0] == 'topla': topla(*a[1:2])
    elif a[0] == 'analiz': analiz()
    elif a[0] == 'meta': meta(*a[1:6])
    elif a[0] == 'konu_agirlik': konu_agirlik()
    elif a[0] == 'tr': tr(*a[1:3])
