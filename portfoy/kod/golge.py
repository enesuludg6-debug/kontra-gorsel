#!/usr/bin/env python3
"""Gölge portföy getirileri. Kullanım: python3 portfoy/kod/golge.py [closes.csv yolu]
Fiyatlar: veri/closes.csv (tarih indeksli, sütun = hisse). Önce Unusual Whales ile güncel kapanışlar eklenir.
Getiri: başlangıç kapanışında alınıp tutulan (yeniden dengelenmeyen) portföy."""
import json, sys, os, pandas as pd
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
px = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, 'veri', 'closes.csv'), index_col=0, parse_dates=True)
g = json.load(open(os.path.join(D, 'veri', 'golge_portfoyler.json')))
b = pd.Timestamp(g['baslangic']); son = px.index[-1]
p0 = px.loc[:b].iloc[-1]; p1 = px.iloc[-1]
print(f"Başlangıç {b.date()} → son {son.date()}")
for ad, w in g['portfoyler'].items():
    w = {k: v for k, v in w.items() if not k.startswith('_')}
    eksik = [k for k in w if k not in px.columns or pd.isna(p1.get(k)) or pd.isna(p0.get(k))]
    r = sum(v / 100 * (p1[k] / p0[k] - 1) for k, v in w.items() if k not in eksik)
    print(f"{ad:28s} {r*100:+7.2f}%" + (f"  (veri yok: {','.join(eksik)})" if eksik else ""))
