#!/usr/bin/env python3
"""KURAL 124 — HESAP YÖNETİCİSİ günlük planı (Enes 29.11 10:41: "artık sayfayı sen yöneteceksin, sınırsız yetki").
Kendi verimizden (performans_veri.csv) bugünün planını çıkarır: kaç tweet, hangi saatler, hangi türler, kaç alıntı.
  python3 invest/yonetici_plan.py            -> planı yazdırır ve alt_veri/gunluk_plan.json'a kaydeder
  python3 invest/yonetici_plan.py --goster   -> kayıtlı bugünkü planı gösterir
Mantık (X algoritması, YONETICI.md 'ALGORİTMA'): aynı yazarın art arda postları azalan çarpanla ezilir, sessize alma
(-58,8) ve 'ilgilenmiyorum' (-53) ağır cezalı -> hacim, tweet başına erişimi ve günlük toplamı birlikte en yüksek
yapan seviyeye çekilir; %20 keşif payı yeni tür/saat dener."""
import csv, json, os, sys, random, statistics as st, datetime as dt
from collections import defaultdict

D = os.path.dirname(os.path.abspath(__file__))
PLAN = os.path.join(D, "alt_veri", "gunluk_plan.json")
bugun = dt.date.today()

def oku(gun=21):
    R = []
    for r in csv.DictReader(open(os.path.join(D, "performans_veri.csv"))):
        try:
            g = float(r["gorunt"]); t = dt.date.fromisoformat(r["tarih"])
        except Exception:
            continue
        if (bugun - t).days <= gun and g > 0: R.append({**r, "g": g, "t": t})
    return R

def plan():
    R = oku()
    if len(R) < 20: return {"not": "veri az, varsayılan plan", "hedef": 11, "enes_araligi": "10-12"}
    gunluk = defaultdict(list)
    for r in R: gunluk[r["t"]].append(r["g"])
    # hacim kovaları: o gün kaç tweet -> tweet başı medyan ve günlük toplam
    kova = defaultdict(list)
    for t, v in gunluk.items():
        n = len(v); k = "2-6" if n <= 6 else "7-12" if n <= 12 else "13-20" if n <= 20 else "21-35" if n <= 35 else "36+"
        kova[k].append((st.median(v), sum(v)))
    kv = {k: (st.median(x[0] for x in v), st.median(x[1] for x in v), len(v)) for k, v in kova.items()}
    # hedef: günlük toplamı en yüksek kova; eşitse tweet başı medyanı yüksek olan; veri <2 gün olan kova keşif
    aday = sorted(kv.items(), key=lambda kvp: (kvp[1][2] >= 2, kvp[1][1] * 0.6 + kvp[1][0] * 8), reverse=True)
    secilen = aday[0][0]
    orta = {"2-6": 5, "7-12": 10, "13-20": 16, "21-35": 26, "36+": 40}[secilen]
    if random.random() < 0.2:  # keşif: komşu kova
        sira = ["2-6", "7-12", "13-20", "21-35", "36+"]; i = sira.index(secilen)
        secilen = random.choice([sira[max(0, i - 1)], sira[min(4, i + 1)]]); orta = {"2-6": 5, "7-12": 10, "13-20": 16, "21-35": 26, "36+": 40}[secilen]
    import deney as _dn; _a, _u, _ = _dn.sinir(); orta = max(_a, min(_u, orta))  # Enes 09.12 DENEY 10-12 / RED -> 20-30 (deney.py sinir)
    # saatler: 3 saatlik dilim medyanı
    dil = defaultdict(list)
    for r in R:
        try: h = int(r["saat"][:2])
        except Exception: continue
        dil[h // 3 * 3].append(r["g"])
    saat = sorted(((f"{h:02d}-{h+3:02d}", round(st.median(v)), len(v)) for h, v in dil.items() if len(v) >= 3), key=lambda x: -x[1])
    # türler
    tur = defaultdict(list)
    for r in R: tur[r["tur"].upper().rstrip("*").split("-")[0]].append(r["g"])
    turs = sorted(((k, round(st.median(v)), len(v)) for k, v in tur.items() if len(v) >= 3 and k not in ("?", "")), key=lambda x: -x[1])
    iyi = [t[0] for t in turs[:6]]; zayif = [t[0] for t in turs[-4:]]
    return {"tarih": str(bugun), "hedef": orta, "kova": secilen,
            "kova_veri": {k: {"tweet_basi_medyan": round(v[0]), "gunluk_toplam_medyan": round(v[1]), "gun": v[2]} for k, v in kv.items()},
            "en_iyi_saatler": saat[:4], "en_zayif_saatler": saat[-2:], "oncelikli_turler": iyi, "azalt": zayif,
            "alinti": max(1, orta // 6), "aralik_dk": max(10, int(16 * 60 / max(orta, 1))),
            "kesif_payi": "%20: her gün en az 1 tweet yeni tür/saat/biçim dener ve konuya [KESIF] yazılır"}

if __name__ == "__main__":
    if "--goster" in sys.argv and os.path.exists(PLAN):
        print(open(PLAN).read()); sys.exit()
    p = plan(); os.makedirs(os.path.dirname(PLAN), exist_ok=True)
    json.dump(p, open(PLAN, "w"), ensure_ascii=False, indent=1)
    print(json.dumps(p, ensure_ascii=False, indent=1))
