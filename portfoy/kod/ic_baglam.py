"""Ö-14 (Enes 13.12): oturum başı iç bağlam özeti. DURUM, karar kartları, kural önerileri, bant ve göreceli güç çıktısını derler.
Kullanım: python3 kod/ic_baglam.py  (önce gunluk_bant.py ve goreceli_guc.py çalışmış olmalı; bu betik onları da çağırır)"""
import os, re, subprocess, csv, glob, datetime
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, '..')
def oku(f): return open(os.path.join(P, f)).read()
dur = oku('DURUM.md')
print('== İÇ BAĞLAM', datetime.date.today())
for bas in ['## Portföy (hedef)', '## Senaryolar', '## Tez olasılıkları']:
    i = dur.find(bas); print(dur[i:dur.find('\n## ', i+3)].strip()[:900] if i >= 0 else bas + ' YOK')
print('\n== Açık karar kartları (sonuç boş)')
for f in sorted(glob.glob(os.path.join(P, 'kararlar', 'K-*.md'))):
    s = open(f).read(); kontrol = re.findall(r'\d{2}\.\d{2}\.\d{4}', s.split('Beklenen sonuç')[-1][:300]) if 'Beklenen sonuç' in s else []
    print('-', os.path.basename(f), '· kontrol:', ', '.join(kontrol[:3]))
print('\n== Bekleyen kural önerileri')
for m in re.finditer(r'### (Ö-\d+) · (.*?) · durum: öneri', oku('veri/kural_onerileri.md')): print('-', m.group(1), m.group(2))
print('\n== Vadesi 7 gün içinde gelen tahminler (09)')
bug = datetime.date.today()
for l in oku('09_tahmin_karnesi.md').splitlines():
    c = [x.strip() for x in l.split('|')]
    if len(c) > 6 and re.match(r'\d{2}\.\d{2}\.\d{4}', c[5] or ''):
        d = datetime.datetime.strptime(c[5], '%d.%m.%Y').date()
        if (d - bug).days <= 7 and not c[6]: print(f"- #{c[1]} {c[3]} ({c[4]}) vade {c[5]}")
for f in ['veri/muhakeme_hatalari.csv', 'veri/kaynak_agirlik.csv']:
    print(f'\n== {f}:', 'yok (henüz kayıt yok)' if not os.path.exists(os.path.join(P, f)) else open(os.path.join(P, f)).read()[-600:])
print('\n== Fiyat bandı'); print(subprocess.run(['python3', os.path.join(D, 'gunluk_bant.py')], capture_output=True, text=True).stdout)
print('== Göreceli güç (portföy)')
o = subprocess.run(['python3', os.path.join(D, 'goreceli_guc.py')], capture_output=True, text=True).stdout
print('\n'.join(l for l in o.splitlines() if l.startswith('*') or l.startswith('göreceli')))
