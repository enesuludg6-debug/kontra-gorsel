"""80 §1: 09 tahmin karnesinden Brier ve kalibrasyon. Sonuç sütunu: 1/0 ya da tuttu/tutmadı. Kullanım: python3 portfoy/kod/karne.py"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
R = []
for l in open(os.path.join(P, '09_tahmin_karnesi.md'), encoding='utf-8'):
    c = [x.strip() for x in l.split('|')]
    if len(c) > 7 and c[1].isdigit():
        m = re.search(r'(\d+)', c[4]); s = c[6].lower()
        y = 1 if s.startswith(('1', 'tuttu', 'evet', 'doğru')) else 0 if s.startswith(('0', 'tutmad', 'hayır', 'yanlış')) else None
        if m and y is not None: R.append((int(m.group(1)) / 100, y))
if not R: print('Sonuçlanmış tahmin yok (Brier n=0)')
else:
    b = sum((p - y) ** 2 for p, y in R) / len(R); print(f'Brier {b:.3f} (n={len(R)}; 0,25 = yazı tura)')
    for lo, hi in [(0, .4), (.4, .6), (.6, .8), (.8, 1.01)]:
        g = [(p, y) for p, y in R if lo <= p < hi]
        if g: print(f'  %{int(lo*100)}-{int(min(hi,1)*100)}: tahmin ort %{100*sum(p for p,_ in g)/len(g):.0f}, gerçekleşen %{100*sum(y for _,y in g)/len(g):.0f} (n={len(g)})')
