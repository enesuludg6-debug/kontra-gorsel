"""Portföy korelasyon riski (80 §7-ek, Ö-21). Kullanım: python3 kod/korelasyon.py
Hedef hisselerin günlük getirilerinden ortalama ikili korelasyon (20/60/250 gün). Çıktı: veri/korelasyon.csv'ye bir satır ekler."""
import os, csv, re
import numpy as np, pandas as pd
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c = pd.read_csv(os.path.join(KOK, 'veri', 'closes.csv'), index_col=0, parse_dates=True)
# hedef hisseler: 04 §1 yerine DURUM'daki hedef satırı (tek satır, kod okur)
satir = next(l for l in open(os.path.join(KOK, 'DURUM.md')) if re.match(r'^[A-Z]{2,5} \d+ ·', l))
h = [x for x in re.findall(r'([A-Z]{2,5}) \d+', satir) if x in c.columns]
r = c[h].pct_change(fill_method=None).dropna(how='all')
def ort(w):
    m = r.tail(w).corr().values
    return round(float(np.nanmean(m[np.triu_indices(len(h), 1)])), 2)
k20, k60, k250 = ort(20), ort(60), ort(250)
uyari = 'çeşitlendirme yok (20g>0,7)' if k20 > 0.7 else '-'
yol = os.path.join(KOK, 'veri', 'korelasyon.csv')
yeni = not os.path.exists(yol)
with open(yol, 'a', newline='') as f:
    w = csv.writer(f)
    if yeni: w.writerow(['son_fiyat_tarihi', 'hisse_sayisi', 'kor_20g', 'kor_60g', 'kor_250g', 'uyari'])
    w.writerow([r.index[-1].date(), len(h), k20, k60, k250, uyari])
print(f'{r.index[-1].date()} n={len(h)} 20g {k20} · 60g {k60} · 250g {k250} · {uyari}')
