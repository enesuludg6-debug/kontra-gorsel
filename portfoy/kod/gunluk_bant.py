"""Ö-8 (Enes 13.12): günlük beklenen getiri / fiyat bandı kontrolü.
Bant 04 §1d ve veri/degerleme_bandi.csv'deki derin kontrol sürümünden (pahalı, ucuz eşik fiyatları).
pahalı = baz senaryoda 12 ay getirinin %7,5'e indiği fiyat -> baz hedef = pahalı*1,075
ucuz   = ayı senaryoda bile %7,5 veren fiyat               -> ayı hedef = ucuz*1,075
Kullanım: python3 portfoy/kod/gunluk_bant.py [fiyat dosyası=veri/closes.csv]
Uyarı: fiyat ≥ pahalı*0,95 -> PAHALANDI; fiyat ≤ ucuz*1,05 -> UCUZLADI. Tez olasılığı fiyatla değişmez (08 §1-3)."""
import csv, os, sys
D = os.path.dirname(os.path.abspath(__file__))
BANT = {'AMZN': (278, 199), 'AVGO': (476, 312), 'COHR': (304, 182), 'CIEN': (293, 176), 'VRT': (240, 157),
        'DELL': (340, 227), 'SITM': (169, 101), 'ALAB': (235, 135), 'NVT': (144, 98),
        'RKLB': (56.2, 21.8)}  # RKLB 15.12: F/S tabanlı (2028T satış, Iridium dahil; kod/rklb_degerleme.py), diğerleri HBK tabanlı
# bantlar 12.12 derin kontrol; her derin kontrolde güncellenir
f = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, '..', 'veri', 'closes.csv')
R = list(csv.reader(open(f)))
h = R[0]; son = {}
for row in R[1:]:
    for i, v in enumerate(row):
        if i and v: son[h[i]] = (row[0], float(v))
print('hisse tarih fiyat | baz_getiri ayi_getiri | pahaliya% ucuza% | durum')
for t, (p, u) in BANT.items():
    if t not in son: print(t, 'fiyat yok'); continue
    d, x = son[t]; bz = p * 1.075 / x - 1; ay = u * 1.075 / x - 1
    durum = 'PAHALANDI' if x >= p * 0.95 else ('UCUZLADI' if x <= u * 1.05 else 'bant içi')
    print(f"{t} {d} {x:.2f} | {bz:+.1%} {ay:+.1%} | {p/x-1:+.1%} {u/x-1:+.1%} | {durum}")
print('RKLB: bant F/S tabanlı (15.12); baz çarpan 22x yargıdır, 18x-26x arası pahalı eşik 47-65 $')
