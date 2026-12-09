#!/usr/bin/env python3
"""Kredi raporu (Enes 09.12): kredi_ham.log'dan script bazında harcama + bakiye düşüşüyle kıyas.
python3 invest/x_api/kredi_rapor.py [saat=24]"""
import os, sys, datetime as dt, collections as c
D = os.path.dirname(os.path.abspath(__file__)); saat = float(sys.argv[1]) if len(sys.argv) > 1 else 24
sinir = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=saat)
k = c.Counter(); n = c.Counter()
try:
    for l in open(os.path.join(D, 'kredi_ham.log')):
        t, betik, yol, adet, kr = l.rstrip('\n').split('\t')
        if dt.datetime.fromisoformat(t) >= sinir: k[betik] += int(kr); n[betik] += 1
except FileNotFoundError:
    print('kredi_ham.log yok (henüz çağrı yapılmadı)')
top = sum(k.values())
print(f'SON {saat:g} SAAT tahmini harcama {top} kredi')
for b, v in k.most_common(): print(f'  {b:22} {v:8}  %{100*v/max(top,1):.0f}  ({n[b]} çağrı)')
