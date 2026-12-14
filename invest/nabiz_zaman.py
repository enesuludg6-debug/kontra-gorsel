#!/usr/bin/env python3
"""Nabız zamanı (Enes 15.12 01:45: 'nabız taramayı 1.5 saatte bir yap ama hepsinde kesinlikle bir tweet atmak zorundasın').
Her gün (hafta sonu dahil) 90 dk arayla: 10:05 11:35 13:05 14:35 16:05 17:35 19:05 20:35 22:05 23:35 (TSİ); 23:35'ten sonra ertesi gün 10:05.
  python3 invest/nabiz_zaman.py         -> sıradaki nabız zamanı (YYYY-AA-GGTSS:DD:00[Europe/Istanbul])
  python3 invest/nabiz_zaman.py liste   -> günlük saatler"""
import sys, datetime as dt
from zoneinfo import ZoneInfo
SAAT = ["10:05", "11:35", "13:05", "14:35", "16:05", "17:35", "19:05", "20:35", "22:05", "23:35"]
if sys.argv[1:] == ["liste"]: print(" ".join(SAAT)); sys.exit()
z = ZoneInfo("Europe/Istanbul"); simdi = dt.datetime.now(z) + dt.timedelta(minutes=2)
for g in range(3):
    gun = (simdi + dt.timedelta(days=g)).date()
    for s in SAAT:
        t = dt.datetime.combine(gun, dt.time(*map(int, s.split(":"))), z)
        if t > simdi: print(t.strftime("%Y-%m-%dT%H:%M:00") + "[Europe/Istanbul]"); sys.exit()
