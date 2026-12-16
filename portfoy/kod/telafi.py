"""Telafi kontrolü (10 §8, Enes 15.12: kredi bittiği için durursan kredi gelince otomatik yap).
Kullanım: python3 kod/telafi.py            -> eksikleri listeler (dosya tabanlı)
          python3 kod/telafi.py ac "<iş>" "<kaynak>"   -> yarım iş kaydı açar, satır no döner
          python3 kod/telafi.py kapat <no> ["not"]       -> kaydı kapatır
Görev tabanlı eksikler (başarısız 'Portföy:' görevleri, kopan motor zinciri) list_triggers ile telafi görevinde bakılır.
Çıktı satırları: 'MOTOR EKSİK', 'YARIM <no>: <iş>', son satır 'TAMAM' ya da 'EKSİK VAR'."""
import csv, os, re, sys, datetime as dt
from zoneinfo import ZoneInfo
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Y = os.path.join(KOK, 'veri', 'yarim_isler.csv')
ALAN = ['no', 'acilis', 'kaynak', 'is', 'durum', 'deneme', 'kapanis', 'not']
simdi = dt.datetime.now(ZoneInfo('Europe/Istanbul'))

def oku():
    return list(csv.DictReader(open(Y))) if os.path.exists(Y) else []

def yaz(rows):
    with open(Y, 'w', newline='') as f:
        w = csv.DictWriter(f, ALAN); w.writeheader(); w.writerows(rows)

a = sys.argv[1:]
if a and a[0] == 'ac':
    rows = oku(); no = str(max([int(r['no']) for r in rows] + [0]) + 1)
    rows.append({'no': no, 'acilis': simdi.strftime('%Y-%m-%d %H:%M'), 'kaynak': a[2] if len(a) > 2 else 'sohbet', 'is': a[1], 'durum': 'acik', 'deneme': '0', 'kapanis': '', 'not': ''})
    yaz(rows); print(no); sys.exit()
if a and a[0] == 'kapat':
    rows = oku()
    for r in rows:
        if r['no'] == a[1]:
            r['durum'] = 'kapali'; r['kapanis'] = simdi.strftime('%Y-%m-%d %H:%M'); r['not'] = a[2] if len(a) > 2 else r['not']
    yaz(rows); print('kapandı', a[1]); sys.exit()
if a and a[0] == 'deneme':  # telafi görevi bir yarım işi yeniden denediğinde
    rows = oku()
    for r in rows:
        if r['no'] == a[1]: r['deneme'] = str(int(r['deneme'] or 0) + 1)
    yaz(rows); sys.exit()

eksik = False
# 1) Günlük motor bugün çalıştı mı? (DURUM.md 'Son güncelleme: GG.AA.YYYY'; 11:00 TSİ'den sonra bakılır)
m = re.search(r'Son güncelleme: (\d\d)\.(\d\d)\.(\d{4})', open(os.path.join(KOK, 'DURUM.md')).read())
if m and simdi.hour >= 11:
    son = dt.date(int(m[3]), int(m[2]), int(m[1]))
    if son < simdi.date():
        print(f'MOTOR EKSİK (DURUM son güncelleme {son}, bugün {simdi.date()})'); eksik = True
# 1b) Hisse hattı (Enes 16.12: günde 4 hisse oturumu; 15:12 görevi) bugün çalıştı mı? 18:00'den sonra bakılır
try:
    import json
    _p = json.load(open(os.path.join(KOK, 'arastirma', 'plan.json'), encoding='utf-8'))
    _kalan = any(_p['durum'].get(h, {}).get('oturum', 0) < 3 for h in _p['hisse_kuyrugu'])
    _f = os.path.join(KOK, 'veri', 'hisse_son.txt'); _s = open(_f).read().strip() if os.path.exists(_f) else ''
    if _kalan and simdi.hour >= 18 and simdi.date() >= dt.date(2026, 12, 17) and _s != simdi.strftime('%Y-%m-%d'):
        print(f"HİSSE HATTI EKSİK (son {_s or 'yok'}): 'Portföy: sektör hattı' görevini çalıştır (16.12'den beri eski hisse hattı)"); eksik = True
except Exception as e: print('hisse hattı kontrolü atlandı:', e)
# 2) Yarım kalan işler (sohbet ya da görev ortasında kesilen)
for r in oku():
    if r['durum'] == 'acik':
        yas = (simdi.replace(tzinfo=None) - dt.datetime.strptime(r['acilis'], '%Y-%m-%d %H:%M')).total_seconds() / 3600
        if r['is'].startswith('HİSSE OTURUMU:') and yas < 2:  # Enes komutu büyük olasılıkla hâlâ çalışıyor (10 §10)
            print(f"SÜRÜYOR {r['no']}: {r['is']}"); continue
        if int(r['deneme'] or 0) >= 3:
            print(f"YARIM {r['no']} (3 deneme doldu, Enes'e bildir): {r['is']}")
        else:
            print(f"YARIM {r['no']}: {r['is']} [{r['kaynak']}, {r['acilis']}]")
        eksik = True
print('EKSİK VAR' if eksik else 'TAMAM')
