#!/usr/bin/env python3
"""Kural 158 (Enes 01.12 19:58 'Takip edilmesi gerekiyor -> bunu çok sık kullanıyorsun'):
kalıp kapanışlar günde en çok 1 kez. Kontrol: stdin tweet | kaydet: python3 kalip_siklik.py kaydet < tweet"""
import sys, json, re, os, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, "alt_veri", "kalip_log.jsonl")
KALIP = {"takip edilmesi gerek": r"takip edilmesi gerek", "kendiniz görünüz": r"kendiniz g[öo]r[üu]n[üu]z",
         "bi sakin ya": r"\bbi sakin ya", "tez bozulmadıkça": r"tez bozulmad[ıi]k[çc]a", "fayda var": r"fayda var"}
t = sys.stdin.read().lower(); bugun = dt.date.today().isoformat()
bul = [k for k, r in KALIP.items() if re.search(r, t)]
BENCE = len(re.findall(r"\bbence\b", t))  # kural 169 (Enes 02.12 12:11 'sürekli bence yazmışsın')
if sys.argv[1:2] == ["kaydet"]:
    with open(P, "a") as f:
        for k in bul: f.write(json.dumps({"g": bugun, "k": k}, ensure_ascii=False) + "\n")
        f.write(json.dumps({"g": bugun, "k": "_tweet", "bence": BENCE}, ensure_ascii=False) + "\n")
    sys.exit()
L = [json.loads(x) for x in open(P)] if os.path.exists(P) else []
hata = 0
for k in bul:
    if any(x["g"] == bugun and x["k"] == k for x in L):
        print(f"KALIP SIKLIK İHLALİ (158): '{k}' bugün zaten kullanıldı. Kapanışı somut görüş/seviye ile bitir."); hata = 1
TW = [x for x in L if x["k"] == "_tweet"]
if BENCE > 1: print("BENCE İHLALİ (169): tweette birden fazla 'bence'."); hata = 1
if BENCE:
    if sum(1 for x in TW if x["g"] == bugun and x.get("bence")) >= 3: print("BENCE İHLALİ (169): bugün 3 tweette 'bence' kullanıldı (tavan). Hükmü işaretsiz yaz: 'Hissenin önündeki risk bu.'"); hata = 1
    if any(x.get("bence") for x in TW[-3:]): print("BENCE İHLALİ (169): son 3 tweetten birinde 'bence' var. Hükmü doğrudan yaz ya da 'bana göre / düşünüyorum' gibi başka biçim kullan."); hata = 1
print("KALIP SIKLIK TAMAM" if not hata else "KALIP SIKLIK DUR"); sys.exit(hata)
