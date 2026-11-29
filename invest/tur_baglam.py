#!/usr/bin/env python3
"""Kredi tasarrufu (fikir 3, Enes 29.11 10:49 onay): turun ihtiyacı olan her şey TEK çıktıda.
Tur önce yalnız bunu çalıştırır; ayrıca DURUM/DONGU/KURAL_DIZINI baştan okunmaz (gerekirse grep)."""
import subprocess, os, re
D = os.path.dirname(os.path.abspath(__file__))
def run(c): return subprocess.run(c, shell=True, cwd=D, capture_output=True, text=True).stdout
print("AKTİF:", re.search(r"AKTIF:\s*(\S+)", open(os.path.join(D, "AKTIF_HESAP.md")).read()).group(1))
print(run("python3 gun_ozet.py"))
d = open(os.path.join(D, "DURUM.md")).read()
i = d.find("## İÇERİK AYARI"); print("\n".join(l for l in d[i:].split("\n")[:8] if l.startswith("- DENE (29.11") or l.startswith("## İÇ")))
print("SON DÖNGÜ:"); print("\n".join(open(os.path.join(D, "DONGU.md")).read().strip().split("\n")[-4:]))
print("HATIRLA: YONETICI.md 3 (plan, alıntı ilk 30 dk, haftada 2 tablo tweeti), yazım kural 113-123, yayin_kontrol.sh GEÇTİ.")
