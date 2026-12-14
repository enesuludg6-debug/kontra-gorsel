"""v2 tek doğru kaynak: veri/tezler.csv (+ bant, tahvil, bekleyen kararlar, sorular) -> PANO.md ve DURUM.md 'Tez olasılıkları' bölümü.
Kullanım: python3 portfoy/kod/pano.py"""
import csv, os, re, subprocess, datetime
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, '..')
T = list(csv.DictReader(open(os.path.join(P, 'veri', 'tezler.csv'), encoding='utf-8')))
def satir(k):
    return ' · '.join(f"{t['tez'] if k!='hisse' else t['tez']} {t['olasilik']}" + (f" ({t['durum']})" if t['durum'] not in ('—','destekleniyor') else '') for t in T if t['katman']==k)
sen = ' · '.join(f"{t['tez'].split(' (')[0].replace('Senaryo ','').capitalize()} %{t['olasilik']}" for t in T if t['katman']=='senaryo')
blok = f"""## Tez olasılıkları (OTOMATİK: kod/pano.py ← veri/tezler.csv; elle düzenlenmez · eşik: ≥80 artır · 50-80 tut · <50 azalt · <30 çık)
Senaryolar: {sen}
Makro: {satir('makro')}
Sektör: {satir('sektor')}
Hisse: {satir('hisse')}
"""
fd = os.path.join(P, 'DURUM.md'); s = open(fd, encoding='utf-8').read()
s = re.sub(r"## Tez olasılıkları.*?(?=\n## )", blok, s, count=1, flags=re.S)
open(fd, 'w', encoding='utf-8').write(s)
def run(f): return subprocess.run(['python3', os.path.join(D, f)], capture_output=True, text=True).stdout
bk = list(csv.DictReader(open(os.path.join(P, 'veri', 'bekleyen_kararlar.csv'), encoding='utf-8')))
sq = [r for r in csv.DictReader(open(os.path.join(P, 'veri', 'bilanco_sorulari.csv'), encoding='utf-8')) if r['durum']=='acik']
tp = os.path.join(P, 'veri', 'tahvil_panosu.csv')
tahvil = ''.join(f"| {r['gosterge']} | {r['son']} ({r['son_tarih']}) | {r.get('degisim_5g','')} | {r.get('esik','')} | {r.get('esik_asildi','')} |\n" for r in csv.DictReader(open(tp, encoding='utf-8'))) if os.path.exists(tp) else ''
md = f"""# PANO (OTOMATİK · {datetime.datetime.now():%d.%m.%Y %H:%M} · kod/pano.py; elle düzenlenmez)

{blok.replace('## ', '## ')}
## Bekleyen kararlar
| id | konu | tarih | durum |
|---|---|---|---|
""" + ''.join(f"| {r['id']} | {r['konu']} | {r['tarih']} | {r['durum']} |\n" for r in bk) + f"""
## Açık bilanço soruları: {len(sq)} (P1: {sum(r['oncelik']=='P1' for r in sq)}) · ayrıntı veri/bilanco_sorulari.csv

## Tahvil panosu
| gösterge | son | 5g | eşik | aşıldı |
|---|---|---|---|---|
{tahvil}
## Fiyat bandı
```
{run('gunluk_bant.py')}```
"""
open(os.path.join(P, 'PANO.md'), 'w', encoding='utf-8').write(md)
print('PANO.md ve DURUM tez bölümü güncellendi;', len(T), 'tez')
