"""Tahvil panosu (12 §2 Adım 1, Ö-9). Kullanım: python3 kod/tahvil_panosu.py [pano_tarihi]

Girdi: veri/tahvil_girdi.csv  (tarih,gosterge,deger,kaynak)  -- gözlemler elle ya da başka araçla eklenir
       (UW get_yield_curve, FRED seri sayfası, haber/X teyidi). Önce FRED CSV denenir; erişilemezse girdi dosyası.
Çıktı: veri/tahvil_panosu.csv  (pano_tarihi,gosterge,son_tarih,son,onceki_tarih,onceki,degisim_5g,birim,esik,esik_asildi,kaynak)
5 günlük değişim: son gözlemden 5-8 takvim günü önceki en yakın gözlemle (yoksa '-').
"""
import csv, sys, os, urllib.request, io
from datetime import date, datetime, timedelta

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GIRDI = os.path.join(KOK, 'veri', 'tahvil_girdi.csv')
CIKTI = os.path.join(KOK, 'veri', 'tahvil_panosu.csv')

# gosterge: (birim, esik, yon, FRED kodu)
TANIM = {
    '2y':      ('%', None, None, 'DGS2'),
    '10y':     ('%', 5.0, '>', 'DGS10'),
    '2y10y':   ('bp', None, None, None),     # 10y-2y, bp
    '2y5y':    ('bp', None, None, None),     # 5y-2y, bp (negatif = ters)
    'HY_OAS':  ('%', 4.0, '>', 'BAMLH0A0HYM2'),
    'CCC_OAS': ('bp', 1500, '>', 'BAMLH0A3HYC'),  # FRED yüzde verir, x100 bp
    'MOVE':    ('puan', 130, '>', None),
    'reel10y': ('%', None, None, 'DFII10'),
    'CRWV_getiri': ('%', 20.0, '>', None),
}


def fred(kod):
    try:
        u = f'https://fred.stlouisfed.org/graph/fredgraph.csv?id={kod}&cosd={(date.today()-timedelta(days=40)).isoformat()}'
        t = urllib.request.urlopen(u, timeout=15).read().decode()
        out = []
        for r in csv.DictReader(io.StringIO(t)):
            v = list(r.values())
            if v[1] not in ('.', ''):
                out.append((v[0], float(v[1])))
        return out
    except Exception:
        return None


def oku():
    g = {}
    if os.path.exists(GIRDI):
        for r in csv.DictReader(open(GIRDI)):
            g.setdefault(r['gosterge'], {})[r['tarih']] = (float(r['deger']), r['kaynak'])
    for ad, (_, _, _, kod) in TANIM.items():
        if not kod:
            continue
        s = fred(kod)
        if s:
            for t, v in s:
                g.setdefault(ad, {})[t] = (v * 100 if ad == 'CCC_OAS' else v, 'FRED csv')
    # türetilmiş eğimler (aynı gün 2y,10y,5y varsa)
    for t in set(g.get('2y', {})) & set(g.get('10y', {})):
        g.setdefault('2y10y', {}).setdefault(t, (round((g['10y'][t][0] - g['2y'][t][0]) * 100, 1), 'türetildi'))
    for t in set(g.get('2y', {})) & set(g.get('5y', {})):
        g.setdefault('2y5y', {}).setdefault(t, (round((g['5y'][t][0] - g['2y'][t][0]) * 100, 1), 'türetildi'))
    return g


def main():
    pano = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
    g = oku(); satir = []
    for ad, (birim, esik, yon, _) in TANIM.items():
        s = g.get(ad, {})
        if not s:
            satir.append([pano, ad, '-', '-', '-', '-', '-', birim, esik or '-', 'veri yok', 'erişilemedi']); continue
        tl = sorted(s); son_t = tl[-1]; son, kay = s[son_t]
        d0 = datetime.fromisoformat(son_t).date()
        aday = [t for t in tl if 5 <= (d0 - datetime.fromisoformat(t).date()).days <= 8]
        if aday:
            on_t = aday[-1]; on = s[on_t][0]
            fark = son - on
            dg = f'{fark*100:+.0f} bp' if birim == '%' else f'{fark:+.1f} {birim}'
        else:
            on_t, on, dg = '-', '-', '-'
        asildi = '-' if esik is None else ('EVET' if (son > esik if yon == '>' else son < esik) else 'hayır')
        satir.append([pano, ad, son_t, son, on_t, on, dg, birim, esik if esik is not None else '-', asildi, kay])
    yeni = not os.path.exists(CIKTI)
    eski = [] if yeni else [r for r in csv.reader(open(CIKTI))][1:]
    eski = [r for r in eski if r and r[0] != pano]
    with open(CIKTI, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['pano_tarihi', 'gosterge', 'son_tarih', 'son', 'onceki_tarih', 'onceki', 'degisim_5g', 'birim', 'esik', 'esik_asildi', 'kaynak'])
        w.writerows(eski + satir)
    for r in satir:
        print(f'{r[1]:12s} {str(r[3]):>7} ({r[2]})  5g: {r[6]:>9}  eşik {r[8]} → {r[9]}  [{r[10]}]')
    if any(r[9] == 'EVET' for r in satir):
        print('UYARI: EŞİK AŞILDI → makro muhakeme kartı zorunlu')


if __name__ == '__main__':
    main()
