#!/usr/bin/env python3
"""İÇERİK ÖĞRENME (Enes 30.11 20:39 'kur'; ajan listesinden kontrol maddesine çevrilenler).
  python3 invest/icerik_ogren.py hook [20]      -> en çok görüntülenen N sistem tweetinin ilk satırı -> alt_veri/hook_kutuphanesi.md
  python3 invest/icerik_ogren.py basarisiz [7]  -> son N günün en kötü 5 tweeti, tür/saat/düzen medyanlarıyla kıyas (Pazar raporu)
  python3 invest/icerik_ogren.py yeniden        -> 48-120 saat önce atılıp medyanın 2 katını geçen tweetler: farklı açı/biçimle yeniden işleme adayı
Gündem boşluğu (madde 1) tur.md 3 + konu_puan.py --bosluk ile.
"""
import csv, os, sys, statistics as st, datetime as dt
from collections import defaultdict
D = os.path.dirname(os.path.abspath(__file__))
TZ = dt.timezone(dt.timedelta(hours=3))

def veri():
    R = []
    for r in csv.DictReader(open(os.path.join(D, "performans_veri.csv"), encoding="utf-8")):
        if r.get("kaynak", "sistem") == "enes": continue
        try: g = float(r.get("gorunt") or 0)
        except ValueError: g = 0
        if g <= 0: continue
        try: r["_t"] = dt.datetime.strptime(f"{r['tarih']} {r['saat'][:5]}", "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
        except Exception: continue
        r["_g"] = g; R.append(r)
    return R

def ilk_satir(r):
    k = (r.get("konu") or "").strip()
    return k.split("  ")[0][:110]

a = sys.argv[1:] or ["hook"]; R = veri(); med = st.median([r["_g"] for r in R]) if R else 0
if a[0] == "hook":
    n = int(a[1]) if len(a) > 1 else 20
    top = sorted(R, key=lambda r: -r["_g"])[:n]
    out = [f"# HOOK KÜTÜPHANESİ (otomatik, {dt.date.today()}; medyan {med:.0f}). İlk satır yazarken örnek al, KOPYALAMA; yapıyı al (somut rakam, tek iddia, kişisel ses).", ""]
    for r in top: out.append(f"- {int(r['_g'])} | {r['tur']} | {r['saat']} | {ilk_satir(r)}")
    p = os.path.join(D, "alt_veri", "hook_kutuphanesi.md"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out[:8])); print(f"... -> {p}")
elif a[0] == "basarisiz":
    g = int(a[1]) if len(a) > 1 else 7; sinir = dt.datetime.now(TZ) - dt.timedelta(days=g)
    S = [r for r in R if r["_t"] >= sinir and r["_t"] <= dt.datetime.now(TZ) - dt.timedelta(hours=24)]
    if not S: print("veri yok"); sys.exit()
    m = st.median([r["_g"] for r in S]); by = defaultdict(lambda: defaultdict(list))
    for r in S:
        by["tur"][r["tur"]].append(r["_g"]); by["saat"][r["saat"][:2]].append(r["_g"]); by["duzen"][r.get("duzen", "?")].append(r["_g"])
    print(f"SON {g} GÜN medyan {m:.0f} ({len(S)} tweet). EN KÖTÜ 5 ve olası neden:")
    for r in sorted(S, key=lambda r: r["_g"])[:5]:
        neden = [f"{k}={v} (medyan {st.median(by[k][v]):.0f})" for k, v in (("tur", r["tur"]), ("saat", r["saat"][:2]), ("duzen", r.get("duzen", "?"))) if len(by[k][v]) >= 3 and st.median(by[k][v]) < m * 0.8]
        print(f"- {int(r['_g'])} | {r['tarih']} {r['saat']} {r['tur']} | {ilk_satir(r)[:70]} | {'; '.join(neden) or 'tür/saat/düzen normal -> konu veya ilk satır'}")
elif a[0] == "gunluk":
    # 30.11 Enes 20:41: tutan/tutmayan kontrolü HER GÜN -> perfogren bu çıktıyla aynı gün ayar yapar
    n = dt.datetime.now(TZ); gun = 3
    while True:
        son = [r for r in R if n - r["_t"] <= dt.timedelta(days=gun)]
        if len(son) >= 20 or gun >= 7: break
        gun += 1
    ref = [r for r in R if n - r["_t"] <= dt.timedelta(days=14)]
    m = st.median([r["_g"] for r in ref]) if ref else 1
    print(f"GÜNLÜK DÜZENLEME: son {gun} gün {len(son)} olgun tweet, 14 gün medyan {m:.0f}")
    def grup(ad, f):
        G = defaultdict(list)
        for r in son:
            for k in f(r): G[k].append(r["_g"])
        for k, v in sorted(G.items(), key=lambda x: -st.median(x[1])):
            if len(v) < 3: continue
            o = st.median(v) / m
            karar = "ÇOĞALT" if o >= 1.4 else ("AZALT" if o <= 0.7 else "tut")
            print(f"  {ad:6} {k:14} n={len(v):2} medyan {st.median(v):5.0f} ({o:.2f}x) -> {karar}")
    grup("tür", lambda r: [r["tur"].replace("*", "")])
    grup("saat", lambda r: [r["saat"][:2]])
    grup("düzen", lambda r: [r.get("duzen", "?")])
    grup("etiket", lambda r: [e for e in ("KESIF", "ZINCIR", "ACILIS", "YENIDEN", "bosluk", "merak", "UZUN") if e.lower() in (r.get("konu", "") + r.get("tur", "")).lower()])
elif a[0] == "uzunluk":
    import json
    K = json.load(open(os.path.join(D, "kalite_defteri.json")))
    Z = [(k.get("zaman"), k.get("uzunluk")) for k in K]
    p = os.path.join(D, "alt_veri", "uzunluk_arsivi.csv")
    if os.path.exists(p): Z += [tuple(l.strip().split(",")[:2]) for l in open(p, encoding="utf-8") if l.strip()]
    E = {}
    for z, u in Z:
        try: t = dt.datetime.strptime("2026." + z, "%Y.%d.%m %H:%M").replace(tzinfo=TZ); u = int(u)
        except Exception: continue
        c = [r["_g"] for r in R if abs((r["_t"] - t).total_seconds()) <= 1800]
        if c: E[z] = (u, c[0])
    print(f"UZUNLUK KIYASI ({len(E)} eşleşen tweet)")
    for lo, hi in ((0, 280), (280, 500), (500, 900), (900, 1500), (1500, 99999)):
        v = [g for u, g in E.values() if lo <= u < hi]
        if v: print(f"  {lo}-{hi} karakter: {len(v)} tweet, medyan {st.median(v):.0f}")
elif a[0] == "yeniden":
    n = dt.datetime.now(TZ); C = [r for r in R if dt.timedelta(hours=48) <= n - r["_t"] <= dt.timedelta(hours=120) and r["_g"] >= 2 * med]
    print(f"YENİDEN İŞLEME ADAYI (48-120 saat, ≥2x medyan {med:.0f}): {len(C)}")
    for r in sorted(C, key=lambda r: -r["_g"])[:5]:
        print(f"- {int(r['_g'])} | {r['tarih']} {r['saat']} {r['tur']} ({r.get('duzen','?')}) | {ilk_satir(r)[:80]} -> farklı açı + farklı biçim (kartsızsa kart/tablo, haberse 'ne oldu'), yeni veriyle")
