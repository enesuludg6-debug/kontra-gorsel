"""Sektör oturum 4 (elektrik/enerji/soğutma): UW çeyreklik tablolarından ham veri çıkarır (kayıtlı JSON dosyaları -> kompakt json).
Kullanım: python3 -I sektor_kiyas_yukle.py <tool-results dizini> <çıktı json>"""
import json, glob, os, sys
d, out = sys.argv[1], sys.argv[2]
res = {}
for f in sorted(glob.glob(os.path.join(d, '*.txt'))):
    try: j = json.load(open(f, encoding='utf-8'))['result']
    except Exception: continue
    if not j: continue
    r = j[0]; t = r.get('ticker')
    k = 'IS' if 'gross_profit' in r and 'operating_income' in r else 'BS' if 'total_assets' in r else 'CF' if 'operating_cashflow' in r else None
    if not k: continue
    res.setdefault(t, {})[k] = {x['fiscal_date_ending']: x for x in j if x['fiscal_date_ending'] >= '2024-06-30'}
json.dump(res, open(out, 'w'))
print({t: {k: len(v) for k, v in d_.items()} for t, d_ in res.items()})
