#!/usr/bin/env python3
"""Günlük motor çift çalışma kilidi (Enes 15.12 kredi): motor yeni oturumlu sabit görevle çalışır.
  python3 portfoy/kod/motor_kilit.py al     -> bugün çalıştıysa 'DUR: bugün çalıştı', değilse tarihi yazar 'DEVAM'
  python3 portfoy/kod/motor_kilit.py durum  -> 'CALISTI <tarih>' ya da 'CALISMADI'
  ikinci parametre 'hisse' -> öğleden sonraki hisse hattının ayrı kilidi (Enes 16.12)"""
import os, sys, datetime as dt
from zoneinfo import ZoneInfo
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "veri", "hisse_son.txt" if sys.argv[2:3] == ["hisse"] else "motor_son.txt")
bugun = dt.datetime.now(ZoneInfo("Europe/Istanbul")).strftime("%Y-%m-%d")
son = open(P).read().strip() if os.path.exists(P) else ""
if sys.argv[1:2] == ["durum"]:
    print(f"CALISTI {son}" if son == bugun else "CALISMADI"); sys.exit()
if son == bugun: print("DUR: bugün zaten çalıştı"); sys.exit()
open(P, "w").write(bugun); print("DEVAM")
