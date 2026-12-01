#!/usr/bin/env python3
"""Kural 164: bilanço hükmü rakamla verilir, hisse tepkisinden değil.
hesapla <T> '<json>'  -> şirket hükmü (iyi/karışık/zayıf) + etiketler, alt_veri/bilanco_hukum.json'a yazar
kontrol  (stdin metin) -> hüküm cümlesi içeren bilanço tweetinde, tweetteki $TICKER için bugün hesap yoksa HATA
json alanları: gelir, gelir_tahmin, eps, eps_tahmin, rehber_alt, rehber_ust, rehber_tahmin,
  (ops.) brut_marj, brut_marj_onceki, uzun_marj_alt, faaliyet_marj, faaliyet_marj_onceki, marj_sebep, hisse_hareket
"""
import sys, json, re, os, datetime as d
Y = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alt_veri', 'bilanco_hukum.json')
def fark(a, b): return (a / b - 1) * 100
def etiket(p):  # rehber/sonuç farkı -> kelime
    if p >= 3: return 'net üstünde'
    if p >= 0.5: return 'hafif üstünde'
    if p > -0.5: return 'aynı'
    if p > -3: return 'hafif altında'
    return 'net altında'
def hesapla(t, v):
    out, puan = {}, 0
    g = fark(v['gelir'], v['gelir_tahmin']); out['gelir'] = f"{etiket(g)} (%{g:+.1f})"; puan += (g >= 0.5) - (g <= -0.5)
    e = fark(v['eps'], v['eps_tahmin']); out['eps'] = f"{etiket(e)} (%{e:+.1f})"; puan += (e >= 0.5) - (e <= -0.5)
    orta = (v['rehber_alt'] + v['rehber_ust']) / 2; r = fark(orta, v['rehber_tahmin'])
    out['rehber'] = f"orta nokta {orta:g} vs tahmin {v['rehber_tahmin']:g}: {etiket(r)} (%{r:+.1f})"; puan += 2 * ((r >= 0.5) - (r <= -0.5))
    if 'brut_marj' in v and 'brut_marj_onceki' in v:
        m = v['brut_marj'] - v['brut_marj_onceki']; s = f"{m:+.1f} puan"
        if m < 0:
            if v.get('marj_sebep'): s += f", sebep: {v['marj_sebep']}"
            else: s += ", SEBEP YAZILMADI (yazmadan olumsuz hüküm yok)"
            if 'uzun_marj_alt' in v and v['brut_marj'] >= v['uzun_marj_alt']: s += ", hâlâ uzun vadeli hedefin üstünde"
            else: puan -= 1
        out['brut_marj'] = s
    if 'faaliyet_marj' in v and 'faaliyet_marj_onceki' in v:
        f = v['faaliyet_marj'] - v['faaliyet_marj_onceki']; out['faaliyet_marj'] = f"{f:+.1f} puan"; puan += (f > 0) - (f < -0.5)
    hk = 'iyi' if puan >= 3 else ('zayıf' if puan <= -1 else 'karışık')
    out['sirket_hukmu'] = hk; out['puan'] = puan
    if 'hisse_hareket' in v:
        h = v['hisse_hareket']; out['hisse'] = f"%{h:+.1f}"
        if hk == 'iyi' and h < -3: out['not'] = "Şirket iyi, hisse düştü: sebep BEKLENTİ/FİYAT. 'Beğenmedim' YAZILMAZ; 'iş sağlam, sorun beklentide' çerçevesi."
        if hk == 'zayıf' and h > 3: out['not'] = "Şirket zayıf, hisse yükseldi: sebep konumlanma/kısa kapama olabilir; 'beğendim' YAZILMAZ."
    out['tarih'] = d.date.today().isoformat()
    db = json.load(open(Y)) if os.path.exists(Y) else {}
    db[t.upper()] = out; json.dump(db, open(Y, 'w'), ensure_ascii=False, indent=1)
    for k, x in out.items(): print(f"{k}: {x}")
HUKUM = re.compile(r"(?i)beğen(dim|medim)|bilanço(yu|su)? (iyi|kötü|zayıf|güçlü)|(iyi|kötü|zayıf|güçlü) (bir )?bilanço|rehber (beklenti|tahmin) kadar|sürpriz (çıkarmadı|yok)")
def kontrol():
    t = sys.stdin.read()
    if not HUKUM.search(t): print('HÜKÜM KONTROL TAMAM (hüküm cümlesi yok)'); return 0
    tick = re.findall(r"\$([A-Z]{1,5})\b", t)
    db = json.load(open(Y)) if os.path.exists(Y) else {}
    bugun = {d.date.today().isoformat(), (d.date.today() - d.timedelta(days=1)).isoformat()}
    eksik = [x for x in tick if db.get(x, {}).get('tarih') not in bugun]
    if eksik or not tick:
        print(f"HÜKÜM HATA (kural 164): bilanço hükmü var ama bilanco_hukum.py hesapla yapılmadı: {eksik or 'ticker yok'}"); return 1
    for x in tick:
        h = db[x]['sirket_hukmu']
        if re.search(r"(?i)beğenmedim|bilanço(yu|su)? (kötü|zayıf)", t) and h == 'iyi': print(f"HÜKÜM HATA (164): {x} hesapta 'iyi', tweet olumsuz."); return 1
        if re.search(r"(?i)beğendim|bilanço(yu|su)? (iyi|güçlü)", t) and h == 'zayıf': print(f"HÜKÜM HATA (164): {x} hesapta 'zayıf', tweet olumlu."); return 1
        if re.search(r"(?i)rehber (beklenti|tahmin) kadar", t) and 'aynı' not in db[x]['rehber']: print(f"HÜKÜM HATA (164): {x} rehberi '{db[x]['rehber']}', 'beklenti kadar' denemez."); return 1
    print('HÜKÜM KONTROL TAMAM'); return 0
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'hesapla': hesapla(a[1], json.loads(a[2]))
    elif a and a[0] == 'kontrol': sys.exit(kontrol())
    else: print(__doc__)
