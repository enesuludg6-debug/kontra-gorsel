#!/usr/bin/env python3
"""Kural 160/157: bilanço beklenti | gerçekleşen kartı. python3 invest/bilanco_kart.py <T> '<json satırlar>' 
satırlar: [["Gelir","3,15 Mr $","3,21 Mr $"],["Hisse başı kâr","1,10 $","1,14 $"],["Q4 rehber","3,75 Mr $","3,80 Mr $"]]"""
import sys, json, kart5
t = sys.argv[1].upper(); R = json.loads(sys.argv[2])
S = []
for ad, bkl, ger in R:
    try:
        f = lambda s: float(s.replace("~","").split()[0].replace(",", "."))
        r = "up" if f(ger) >= f(bkl) else "down"
    except Exception: r = None
    S.append((ad, [bkl, ger], r))
kart5.tablo(f"${t} bilançosu", "bekle", ["Beklenti", "Gerçekleşen"], S, "", out=f"g/bilanco_{t.lower()}_sonuc.jpg", ust="Bilanço", etiket="BEKLENTİ vs SONUÇ")
print(f"g/bilanco_{t.lower()}_sonuc.jpg")
