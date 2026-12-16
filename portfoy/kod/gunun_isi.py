"""v2 motor (10 §2-3): bugünün modülleri ve bilginin değerine göre iş sırası. Kullanım: python3 portfoy/kod/gunun_isi.py [YYYY-MM-DD]"""
import csv, json, os, sys, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, '..')
bug = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date.today()
oku = lambda f: list(csv.DictReader(open(os.path.join(P, 'veri', f), encoding='utf-8')))
plan = json.load(open(os.path.join(P, 'arastirma', 'plan.json'), encoding='utf-8'))
def is_gunu_fark(a, b):
    n, d = 0, a
    while d < b:
        d += dt.timedelta(days=1)
        if d.weekday() < 5: n += 1
    return n
mod = ['Makro (her gün)', 'Haber ve tez sağlığı (her gün)']
bt = oku('bilanco_takvimi.csv'); tk = oku('takvim.csv')
havuz = set(plan.get('hisse_kuyrugu', []))
for r in bt:
    t = dt.date.fromisoformat(r['tarih']); g = (t - bug).days
    if r['tur'] == 'havuz' and 0 <= is_gunu_fark(bug, t) <= 10 and g >= 2: mod.append(f"Bilanço hazırlığı: {r['hisse']} ({r['tarih']})")
    if 0 <= (bug - t).days <= 2 and (bug - t).days >= (1 if r['saat'] != 'acilis_oncesi' else 0) and g <= 0:
        mod.append(f"{'Bilanço günü/sonrası' if r['tur']=='havuz' else 'Rakip bilançosu'}: {r['hisse']} ({r['tarih']})")
for r in tk:
    t = dt.date.fromisoformat(r['tarih'])
    if r['tur'] == 'veri' and 0 < (bug - t).days <= 1: mod.append(f"Veri günü (ertesi sabah): {r['olay']}")
    if r['tur'] in ('modul', 'olay') and t == bug: mod.append(f"Takvim: {r['olay']}")
    if r['olay_gorevi'] == 'evet' and 0 <= (t - bug).days <= 3: mod.append(f"OLAY GÖREVİ kurulu mu kontrol et: {r['olay']} ({r['tarih']} {r['saat_tsi']})")
if bug.weekday() == 0: mod.append('Haftalık modül (pazartesi)')
son_derin = dt.date.fromisoformat(plan.get('son_derin', '2026-12-12'))
if (bug - son_derin).days >= 14: mod.append(f'Derin modül (son: {son_derin})')
pay = [r for r in oku('enes_paylasimlari.csv') if r['durum'] == 'bekliyor']
if pay: mod.append(f'Paylaşım işleme: {len(pay)} bekliyor')
print(f'== {bug} modüller'); [print('-', m) for m in mod]
# bilginin değeri
tez = {r['tez']: int(r['olasilik']) for r in oku('tezler.csv') if r['olasilik'].isdigit()}
agirlik = {'AMZN': 18, 'AVGO': 15, 'COHR': 10, 'CIEN': 10, 'VRT': 10, 'DELL': 10, 'RKLB': 10, 'SITM': 7, 'ALAB': 5, 'NVT': 5}
btar = {r['hisse']: dt.date.fromisoformat(r['tarih']) for r in bt}
puan = {}
for q in oku('bilanco_sorulari.csv'):
    if q['durum'] != 'acik': continue
    h = q['hisse']; onem = {'P1': 3, 'P2': 2, 'P3': 1}.get(q['oncelik'], 1)
    gun = (btar.get(h, bug + dt.timedelta(days=90)) - bug).days
    yak = 14 / (14 + max(gun, 0)); p = tez.get(h, 60)
    esik = 1.5 if min(abs(p - 30), abs(p - 50), abs(p - 80)) < 10 else 1.0
    puan[h] = puan.get(h, 0) + onem * yak * esik * (agirlik.get(h, 5) / 10)
for k in plan.get('hisse_kuyrugu', []):
    d = plan['durum'].get(k, {})
    if 0 < d.get('oturum', 0) < 3: puan[k] = puan.get(k, 0) * 1.3 + 1.0
    elif d.get('oturum', 0) == 0: puan[k] = puan.get(k, 0) + 0.2  # havuzda hiç çalışılmamış hisse sıraya girebilsin
for k in list(puan):  # 3 oturumu bitmiş ve son 30 günde tam analizi yapılmış hisse yalnız tetikleyiciyle açılır (10 §3-4, 40 §1)
    d = plan['durum'].get(k, {})
    if d.get('oturum', 0) >= 3 and d.get('son_tam_analiz') and (bug - dt.date.fromisoformat(d['son_tam_analiz'])).days < 30 and d.get('tez_sagligi') not in ('sarsıldı', 'bozuldu'): del puan[k]
zorunlu = [m.split(': ')[1].split(' ')[0] for m in mod if m.startswith('Bilanço hazırlığı')]
sira = sorted(puan.items(), key=lambda x: -x[1])
# Seçim (Enes 16.12: günde 4 hisse oturumu = sabah 2 + hisse hattı 2; herkese 3 oturum): önce zorunlu, sonra portföy, yarım kalan, puan
kuyruk = plan.get('hisse_kuyrugu', []); K = lambda h: plan['durum'].get(h, {})
# Şu an başka oturumda çalışılan hisse (yarim_isler.csv'de açık 'HİSSE OTURUMU: A, B' kaydı) seçilmez (10 §10)
import csv as _csv, os as _os, re as _re
_y = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), 'veri', 'yarim_isler.csv')
mesgul = set()
for _r in (_csv.DictReader(open(_y)) if _os.path.exists(_y) else []):
    _m = _re.match(r'HİSSE OTURUMU: ([A-Z, ]+)', _r['is'])
    if _r['durum'] == 'acik' and _m: mesgul |= {x.strip() for x in _m[1].split(',')}
aday = [h for h in kuyruk if K(h).get('oturum', 0) < 3 and K(h).get('oturum_tarih') != bug.isoformat() and h not in mesgul]
zor = lambda h: h in zorunlu or str(K(h).get('tez_sagligi', '')).startswith(('sarsıldı', 'bozuldu'))
aday.sort(key=lambda h: (not zor(h), h not in agirlik, K(h).get('oturum', 0) == 0, -puan.get(h, 0), kuyruk.index(h)))
kalan = sum(3 - min(K(h).get('oturum', 0), 3) for h in kuyruk)
if plan.get('hisse_analizi') is False:
    print('\n== HİSSE ANALİZİ KALDIRILDI (Enes 16.12 22:28): hisse oturumu yok; yerine sektör oturumu (10 §9-10) ==')
    aday = []; zorunlu = []
else: print('\n== HİSSE SEÇİMİ (bu oturumda bu 2 hisse) ==')
for h in zorunlu:
    if h not in aday: print(f'- {h}: ZORUNLU bilanço hazırlığı (50 §1; seçimden birinin yerine)')
for h in aday[:2]: print(f"- {h}: oturum {K(h).get('oturum', 0) + 1}/3" + (' · ZORUNLU' if zor(h) else '') + f" · puan {puan.get(h, 0):.2f} · tez {tez.get(h, '-')}")
if plan.get('hisse_analizi') is not False: print(f"sıradaki: {', '.join(aday[2:8]) or 'yok'} | kalan {kalan} oturum, günde 4 ile {-(-kalan // 4)} gün")
if not aday and plan.get('hisse_analizi') is not False:  # 10 §11 (eski) derinleşme modu (Enes 16.12: tarama bitince hisse oturumları boş geçmez)
    son_is = {h: K(h).get('derin', {}) for h in kuyruk}  # durum.<T>.derin = {"<iş türü>": "YYYY-AA-GG"}
    def taze(h, t):
        d = son_is[h].get(t); return d and (bug - datetime.date.fromisoformat(d)).days < 7
    IS = ['kafa kafaya kıyas', 'rakip farkı', 'kırmızı takım', 'bilanço öncesi derin hazırlık', 'tedarik zinciri', 'değerleme/senaryo güncellemesi', 'kör yeniden puanlama', 'karne/hata', 'şok testi', 'bakım']
    ol = []
    for h in kuyruk:
        if h in mesgul or K(h).get('oturum_tarih') == bug.isoformat(): continue
        w = agirlik.get(h, 0) or 5  # portföy ağırlığı; aday 5
        for i, t in enumerate(IS):
            if taze(h, t): continue
            ol.append((w * (1.5 if zor(h) else 1) * (1.3 if (h in agirlik) == (t in ('kırmızı takım', 'bilanço öncesi derin hazırlık', 'değerleme/senaryo güncellemesi')) else 1) / (1 + 0.1 * i), h, t))
    ol.sort(reverse=True); sec, gor = [], set()
    for q, h, t in ol:
        if h not in gor: sec.append((h, t, q)); gor.add(h)
        if len(sec) == 2: break
    print('\n== DERİNLEŞME MODU (10 §11; ilk tarama bitti) ==')
    for h, t, q in sec: print(f"- {h}: {t} · puan {q:.1f} (yarış etkisini `yaris.py marjinal --beklenti` ile doğrula; seçimi değiştirirsen gerekçe yaz)")
    print("Kayıt: plan.json durum.<T>.derin['<iş türü>'] = bugün")
sk = plan.get('sektor_kuyrugu', [])
yarim = [s for s in sk if 0 < plan['durum'].get(s, {}).get('oturum', 0) < 5]
print('\n== Sektör: ' + (f'{yarim[0]} (yarım, sürer)' if yarim else (sk[0] if sk else 'bakım döngüsü (30 §5)')))
