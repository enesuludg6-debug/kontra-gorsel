#!/usr/bin/env python3
"""KURAL 136-E (Enes 30.11 onayı): Enes sohbette doğrudan tweet/iş isteyince ÖNCE `python3 invest/enes_aktif.py` (zaman damgası).
Otomatik tur başında `python3 invest/enes_aktif.py kontrol`: son 20 dk içinde Enes aktifse ERTELE -> turu 30 dk sonraya kur, başka şey yapma."""
import sys, os, time
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt_veri", "enes_aktif.txt")
if sys.argv[1:2] == ["kontrol"]:
    g = (time.time() - float(open(F).read())) / 60 if os.path.exists(F) else 999
    print(f"ERTELE: Enes {g:.0f} dk önce aktifti -> turu 30 dk sonraya kur, tweet atma" if g < 20 else "devam"); sys.exit(4 if g < 20 else 0)
open(F, "w").write(str(time.time())); print("Enes aktif işaretlendi")
