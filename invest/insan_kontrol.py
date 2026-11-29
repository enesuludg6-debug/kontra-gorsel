#!/usr/bin/env python3
"""Kural 123: insanlaştırıcı çıktısını taslakla karşılaştırır. Rakam/ticker/yüzde/tarih birebir korunmalı.
python3 invest/insan_kontrol.py taslak.txt cikti.txt -> ONAY ya da RED + farklar"""
import re, sys
def ogeler(t):
    return sorted(re.findall(r"\$[A-Z]{1,6}|%\s?\d+(?:[.,]\d+)?|\d+(?:[.,]\d+)*", t))
a, b = open(sys.argv[1]).read(), open(sys.argv[2]).read()
oa, ob = ogeler(a), ogeler(b)
eks = [x for x in oa if oa.count(x) > ob.count(x)]; fazla = [x for x in ob if ob.count(x) > oa.count(x)]
kotu = [w for w in ["#", "http", "👉", "🚀"] if w in b]
if eks or fazla or kotu:
    print("RED", "eksik:", sorted(set(eks)), "fazla:", sorted(set(fazla)), "istenmeyen:", kotu); sys.exit(1)
print("ONAY (rakam/ticker korunmuş) -> şimdi yayin_kontrol.sh ve kural 122 göz kontrolü")
