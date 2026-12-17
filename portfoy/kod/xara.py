"""X araması (twitterapi.io) · verimli sürüm (Enes 17.12 10:50, 90 §3-c).
Kullanım:
  python3 xara.py "<sorgu>" [saat] [min_faves|auto] [etiket]     arama (varsayılan: saat etikete göre, min_faves auto)
  python3 xara.py --hesap <grup> "<konu>" [saat] [etiket]          kaliteli hesap listesinden arama (veri/x_hesaplar.json)
  python3 xara.py --tweet <id,id>   tam metin (önbellekte olanlar kredi harcamaz)
  python3 xara.py --yanit <id> [n]  yanıtlar (en çok n, varsayılan 10)
  python3 xara.py --kullan <id,id>  bu tweetler deftere kaynak olarak girdi (verim ölçümü)
  python3 xara.py --rapor           bugünkü kredi, sorgu verimi ve bütçe
  python3 xara.py --jukan          @jukan05'in son kontrolden bu yana bütün paylaşımları (her X taramasında zorunlu, 90 §3-c X10)
  --taze                            önbelleği atla (yalnız gerekçeyle)
Kurallar (asgari arama SAYILARI değişmez, her arama daha ucuz ve daha isabetli olur):
  1. Önce önbellek: tweet tarafının taraması (invest/x_api/tarama_son.json) ve kendi önbelleğimiz (veri/x_onbellek.jsonl)
     aranır; pencere içinde ≥5 eşleşme varsa API çağrılmaz ve arama "önbellekten" diye sayılır (asgari sayıya girer).
  2. Kredi dönen tweet başına (~15): min_faves 'auto' önce 80 dener, <4 sonuç gelirse bir kez 25 ile tekrarlar.
  3. Pencere etikete göre: makro/haber 24 saat (pazartesi 72), diğerleri 72 saat.
  4. Aynı gün aynı sorgu ikinci kez API'ye gitmez (önbellekten verilir).
  5. Bütçe: sabah motoru ~12.000, sektör hattı ~7.000 kredi (10 §5); %80'de uyarı, aşınca yalnız --taze ile.
Kredi invest/x_api/kredi_log.txt'e, verim veri/x_verim.csv'ye yazılır."""
import sys, re, os, json, csv
from datetime import datetime, timezone, timedelta
sys.path.insert(0, '/home/claude/kontra-gorsel/invest/x_api')
K = '/home/claude/kontra-gorsel/portfoy'; ONB = f'{K}/veri/x_onbellek.jsonl'; VER = f'{K}/veri/x_verim.csv'
LOG = '/home/claude/kontra-gorsel/invest/x_api/kredi_log.txt'; TWT = '/home/claude/kontra-gorsel/invest/x_api/tarama_son.json'
BUTCE = {'sabah': 12000, 'hat': 7000}
simdi = datetime.now(timezone.utc); bugun = simdi.strftime('%Y-%m-%d')
def log(k, ad): open(LOG, 'a').write(f"{simdi.isoformat()} portfoy_gunluk_{ad} ~{k} kredi\n")
def oturum(): return 'hat' if 9 <= (simdi.hour) < 16 else 'sabah'  # UTC: sektör hattı 12:12 UTC civarı
def harcanan():
    t = 0
    for l in open(LOG):
        if l.startswith(bugun) and 'portfoy_gunluk_' in l:
            m = re.search(r'~(\d+) kredi', l); t += int(m.group(1)) if m else 0
    return t
def onb_oku():
    o = {}
    if os.path.exists(ONB):
        for l in open(ONB):
            try: t = json.loads(l); o[t['id']] = t
            except Exception: pass
    try:
        for t in json.load(open(TWT)):
            o.setdefault(str(t['id']), {'id': str(t['id']), 'yazar': t.get('hesap'), 'metin': t.get('metin', ''), 'begeni': t.get('begeni'),
                                        'zaman': (simdi - timedelta(hours=float(t.get('yas_s') or 0))).isoformat(), 'kaynak': 'tweet_tarafi'})
    except Exception: pass
    return o
def onb_yaz(tw, q):
    with open(ONB, 'a') as f:
        for t in tw:
            f.write(json.dumps({'id': str(t['id']), 'yazar': (t.get('author') or {}).get('userName'), 'takipci': (t.get('author') or {}).get('followers'),
                                'metin': t.get('text', ''), 'begeni': t.get('likeCount'), 'zaman': t.get('createdAt', ''), 'sorgu': q, 'gun': bugun}, ensure_ascii=False) + '\n')
def verim(q, ad, donen, kredi, kaynak):
    yeni = not os.path.exists(VER)
    with open(VER, 'a', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        if yeni: w.writerow(['tarih', 'etiket', 'sorgu', 'donen', 'kredi', 'kaynak', 'kullanilan'])
        w.writerow([bugun, ad, q, donen, kredi, kaynak, ''])
def eslesir(t, q, saat):
    kel = [k.lower().strip('"()') for k in re.split(r'\s+OR\s+|\s+', q) if len(k.strip('"()')) > 2 and not k.startswith(('from:', 'min_', 'lang:', '-'))]
    if not kel: return False
    try: z = datetime.fromisoformat(t['zaman'].replace('Z', '+00:00')) if 'T' in t.get('zaman', '') else datetime.strptime(t['zaman'], '%a %b %d %H:%M:%S %z %Y')
    except Exception: z = simdi
    if simdi - z > timedelta(hours=saat): return False
    m = t.get('metin', '').lower(); return sum(1 for k in kel if k in m) >= max(1, (len(kel) + 1) // 2)
def yaz(tw, n=8):
    for t in tw[:n]:
        a = t.get('author') or {}; yz = a.get('userName') or t.get('yazar'); tk = a.get('followers') or t.get('takipci')
        print(f"- @{yz} ({tk}) {t.get('likeCount', t.get('begeni'))}♥ {str(t.get('createdAt', t.get('zaman', '')))[4:16]} id{t['id']} len{len(t.get('text', t.get('metin', '')))}: {re.sub(r'\s+', ' ', t.get('text', t.get('metin', '')))[:350]}")
a = [x for x in sys.argv[1:] if x != '--taze']; taze = '--taze' in sys.argv
if not a or a[0].startswith('-h') or a[0] in ('--help', '') or (not a[0].startswith('--') and len(a[0].strip()) < 3):
    print(__doc__); sys.exit(1)  # boş/yardım sorgusu kredi harcamaz
if a[0] == '--rapor':
    h = harcanan(); print(f"Bugün portföy X kredisi: {h} (sabah bütçe {BUTCE['sabah']}, hat {BUTCE['hat']})")
    if os.path.exists(VER):
        R = [r for r in csv.DictReader(open(VER)) if r['tarih'] == bugun]
        api = [r for r in R if r['kaynak'] == 'api']; onb = [r for r in R if r['kaynak'] == 'onbellek']
        print(f"Arama: {len(R)} (API {len(api)}, önbellek {len(onb)}) · dönen tweet {sum(int(r['donen']) for r in R)} · kullanılan {sum(len([x for x in r['kullanilan'].split(';') if x]) for r in R)}")
    sys.exit()
import xapi
if a[0] == '--kullan':
    ids = set(a[1].split(',')); O = onb_oku(); R = list(csv.DictReader(open(VER))) if os.path.exists(VER) else []
    for r in R:
        if r['tarih'] == bugun:
            q = r['sorgu']; uy = [i for i in ids if i in O and O[i].get('sorgu') == q]
            if uy: r['kullanilan'] = ';'.join(sorted(set(filter(None, r['kullanilan'].split(';'))) | set(uy)))
    if R:
        with open(VER, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(R[0]), lineterminator='\n'); w.writeheader(); w.writerows(R)
    print(f"işaretlendi: {len(ids)}"); sys.exit()
if a[0] == '--tweet':
    O = onb_oku(); ids = a[1].split(','); var = [i for i in ids if i in O and len(O[i].get('metin', '')) >= 270]; yok = [i for i in ids if i not in var]
    for i in var: print(f"=== @{O[i].get('yazar')} {O[i].get('begeni')}♥ id{i} (önbellek)\n{O[i]['metin'][:4000]}\n")
    if yok:
        d = xapi.get('/twitter/tweets', tweet_ids=','.join(yok)); tw = d.get('tweets', []); onb_yaz(tw, '--tweet')
        log(15 * max(len(tw), 1), 'tweet')
        for t in tw: print(f"=== @{t['author']['userName']} {t.get('likeCount')}♥ {t.get('createdAt', '')[:16]} id{t['id']}\n{t.get('text', '')[:4000]}\n")
    sys.exit()
if a[0] == '--yanit':
    n = int(a[2]) if len(a) > 2 else 10
    d = xapi.get('/twitter/tweet/replies', tweetId=a[1]); tw = (d.get('tweets') or d.get('replies') or [])
    tw.sort(key=lambda t: -(t.get('likeCount') or 0)); log(15 * max(len(tw), 1), 'yanit')
    for t in tw[:n]: print(f"- @{(t.get('author') or {}).get('userName')} {t.get('likeCount')}♥: {re.sub(r'\s+', ' ', t.get('text', ''))[:300]}")
    sys.exit()
if a[0] == '--jukan':  # X10 (Enes 17.12 10:56): jukan05 her X taramasında; yalnız son kontrolden bu yana yenileri (ucuz)
    SON = f'{K}/veri/x_jukan_son.txt'
    try: son = datetime.fromisoformat(open(SON).read().strip())
    except Exception: son = simdi - timedelta(hours=72)
    son = max(son, simdi - timedelta(hours=72))
    d = xapi.get('/twitter/tweet/advanced_search', query=f"from:jukan05 since_time:{int(son.timestamp())} -filter:retweets", queryType='Latest')
    tw = d.get('tweets') or []; onb_yaz(tw, 'from:jukan05'); k = 15 * max(len(tw), 1); log(k, 'jukan'); verim('from:jukan05', 'jukan', len(tw), k, 'api')
    open(SON, 'w').write(simdi.isoformat())
    print(f"### @jukan05 · {son.strftime('%d.%m %H:%M')} UTC'den beri {len(tw)} paylaşım · {k} kredi"); yaz(sorted(tw, key=lambda t: t.get('createdAt', '')), 50); sys.exit()
if a[0] == '--hesap':
    H = json.load(open(f'{K}/veri/x_hesaplar.json')); grup = H[a[1]]
    q = f"({' OR '.join('from:' + h for h in grup)}) {a[2]}" if a[2].strip() else f"({' OR '.join('from:' + h for h in grup)})"
    a = [q] + a[3:] + ([] if len(a) > 4 else []); mf_v = '0'
else: mf_v = None
q = a[0]; ad = a[3] if len(a) > 3 else 'ara'
saat_v = 24 * (3 if simdi.weekday() == 0 else 1) if re.match(r'(mak|haber|mk)', ad) else 72
saat = float(a[1]) if len(a) > 1 and a[1] not in ('', 'auto') else saat_v
mf = mf_v or (a[2] if len(a) > 2 else 'auto')
O = onb_oku()
if not taze:
    es = [t for t in O.values() if eslesir(t, q, saat)]
    ayni = [t for t in O.values() if t.get('sorgu') == q and t.get('gun') == bugun]
    if len(es) >= 5 or ayni:
        es = ayni or sorted(es, key=lambda t: -(t.get('begeni') or 0))
        print(f"### {q} ({len(es)} tweet · ÖNBELLEKTEN, 0 kredi)"); yaz(es); verim(q, ad, len(es), 0, 'onbellek'); sys.exit()
h = harcanan(); b = BUTCE[oturum()]
if h >= b and not taze: print(f"BÜTÇE DOLDU ({h}/{b} kredi): yalnız --taze ile ve gerekçesi deftere yazılarak"); sys.exit(2)
if h >= 0.8 * b: print(f"uyarı: bütçenin %{100*h/b:.0f}'i kullanıldı")
since = int((simdi - timedelta(hours=saat)).timestamp())
def ara(m):
    d = xapi.get('/twitter/tweet/advanced_search', query=f"{q} since_time:{since} -filter:retweets lang:en" + (f" min_faves:{m}" if m != '0' else ''), queryType='Top')
    return d.get('tweets') or []
if mf == 'auto':
    tw = ara('80'); k = 15 * max(len(tw), 1)
    if len(tw) < 4: tw2 = ara('25'); k += 15 * max(len(tw2), 1); tw = {t['id']: t for t in tw + tw2}.values(); tw = list(tw)
else: tw = ara(mf); k = 15 * max(len(tw), 1)
tw.sort(key=lambda t: -((t.get('likeCount') or 0) * (1 + min(len(t.get('text', '')), 2000) / 1000)))
onb_yaz(tw, q); log(k, ad); verim(q, ad, len(tw), k, 'api')  # önce kayıt: çıktı kesilse de kredi ve önbellek tutulur
print(f"### {q} ({len(tw)} tweet · {k} kredi)"); yaz(tw)
