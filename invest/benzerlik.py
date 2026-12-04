#!/usr/bin/env python3
"""Kural 193: kaynak tweetle bizim metnimiz arasindaki benzerlik.
kullanim: python3 benzerlik.py kaynak.txt bizim.txt  -> oran ve ortak 4'lu kelime dizileri; oran >= 0.35 ya da ortak 5+ kelimelik dizi varsa DUR (cikis 1)"""
import sys, re, difflib
def kel(t): return re.findall(r"[\w$%.,']+", t.lower())
a, b = (open(f, encoding='utf-8').read() for f in sys.argv[1:3])
ka, kb = kel(a), kel(b)
oran = difflib.SequenceMatcher(None, ka, kb).ratio()
def diz(k, n): return {' '.join(k[i:i+n]) for i in range(len(k)-n+1)}
ortak5 = diz(ka, 5) & diz(kb, 5)
print(f"benzerlik {oran:.2f}; ortak 5'li dizi {len(ortak5)}")
for d in list(ortak5)[:5]: print("  -", d)
if oran >= 0.35 or ortak5: print("DUR: kaynaga fazla benziyor, yapiyi ve kelimeleri degistir"); sys.exit(1)
print("TAMAM")
