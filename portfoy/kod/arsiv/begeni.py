"""Beğeni sırası (Enes 16.12: 'hangi hisseyi daha çok beğeniyorsun, sırala, neden'). Kullanım: python3 portfoy/kod/begeni.py
Puan = tez olasılığı + 0,25 x (baz 12 ay getirisi + ayı getirisi), getiriler yüzde puan. Yani önce tezin tutma ihtimali, sonra bugünkü fiyatın verdiği pay.
Getiriler veri/closes.csv son fiyatı ve gunluk_bant.py bandından. Puan >=74 güçlü, 60-74 orta, <60 zayıf (etiket; 70 §3 eşiklerinin yerine geçmez).
Adaylar 3 oturumu bitip veri/tezler.csv'ye girince ve bandı kurulunca listeye girer; o zamana kadar yalnız 11.12 ön uygunluk puanı (/50) gösterilir."""
import csv, io, json, os, re, contextlib
D = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(D, '..', 'veri')
with contextlib.redirect_stdout(io.StringIO()):
    import importlib.util; s = importlib.util.spec_from_file_location('b', os.path.join(D, 'gunluk_bant.py')); b = importlib.util.module_from_spec(s); s.loader.exec_module(b)
tez = {r['tez']: r for r in csv.DictReader(open(os.path.join(V, 'tezler.csv'), encoding='utf-8')) if r['katman'] == 'hisse'}
p = json.load(open(os.path.join(D, '..', 'arastirma', 'plan.json'), encoding='utf-8'))
ot = lambda h: p['durum'].get(h, {}).get('oturum', 0); R = []
for h, t in tez.items():
    if h not in b.BANT or h not in b.son: continue
    gun, x = b.son[h]; pa, uc = b.BANT[h]; bz = (pa * 1.075 / x - 1) * 100; ay = (uc * 1.075 / x - 1) * 100
    R.append((int(t['olasilik']) + .25 * (bz + ay), h, t, gun, x, bz, ay))
print('sıra hisse puan etiket | tez% | baz/ayı 12 ay | inceleme | fiyat (tarih)')
for i, (q, h, t, g, x, bz, ay) in enumerate(sorted(R, reverse=True), 1):
    print(f"{i}. {h} {q:.0f} {'GÜÇLÜ' if q >= 74 else 'ORTA' if q >= 60 else 'ZAYIF'} | {t['olasilik']} {t['durum']} | {bz:+.0f}/{ay:+.0f} | {min(ot(h), 3)}/3 | {x:.2f} ({g})")
A = []
for l in open(os.path.join(D, '..', '03_hisse_karnesi.md'), encoding='utf-8'):
    m = re.match(r'\| \d+ \| ([A-Z]+) \| ([^|]+) \|.*\| ([\d.]+) \|\s*$', l)
    if m and m[1] not in tez: A.append((float(m[3]), m[1], m[2].strip()))
print('ADAY ön sırası (inceleme bitmedi): ' + ' · '.join(f"{h} {q:.1f} ({min(ot(h), 3)}/3)" for q, h, _ in sorted(A, reverse=True)[:6]))
