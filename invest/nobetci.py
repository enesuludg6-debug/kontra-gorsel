#!/usr/bin/env python3
"""NÖBETÇİ (geliştirme 30.11, Enes 'yönetim sende'): paylaşım akışı koptu mu?
30.11 dersi: D hesabının son tweeti 29.11 19:50, 30.11 boyunca hiç tweet yok, kimse fark etmedi.
Kullanım: python3 invest/nobetci.py   -> 'NOBETCI OK ...' ya da 'NOBETCI ALARM: ...' satırları
Ölçüt: yayın penceresi 11:00-02:00 TSİ; son sistem tweetinden (zamanlanmış dahil) bu yana >180 dk ise ALARM.
"""
import csv, os, datetime as dt
from zoneinfo import ZoneInfo
D = os.path.dirname(os.path.abspath(__file__)); TZ = ZoneInfo("Europe/Istanbul")
ESIK_DK = 180
n = dt.datetime.now(TZ)
R = []
for r in csv.DictReader(open(os.path.join(D, "performans_veri.csv"), encoding="utf-8")):
    if r.get("kaynak", "sistem") == "enes": continue
    try: R.append(dt.datetime.strptime(f"{r['tarih']} {r['saat'][:5]}", "%Y-%m-%d %H:%M").replace(tzinfo=TZ))
    except Exception: pass
gecmis = sorted(t for t in R if t <= n); ileri = sorted(t for t in R if t > n)
son = gecmis[-1] if gecmis else None
gun_bas = (n - dt.timedelta(hours=2)).replace(hour=2, minute=0, second=0, microsecond=0)
bugun = sum(1 for t in gecmis if t >= gun_bas)
pencere = n.hour >= 11 or n.hour < 2
fark = int((n - son).total_seconds() // 60) if son else 99999
alarm = []
if pencere and fark > ESIK_DK and not ileri:
    alarm.append(f"son sistem tweeti {son:%d.%m %H:%M} ({fark} dk önce), zamanlanmış tweet yok")
if pencere and n.hour >= 15 and bugun == 0:
    alarm.append("bugün 15:00'e kadar hiç sistem tweeti yok")
print(f"NOBETCI {'ALARM: ' + ' | '.join(alarm) if alarm else 'OK'}  (bugün {bugun} tweet, son {son:%d.%m %H:%M} , ileri {len(ileri)})" if son else "NOBETCI ALARM: kayıt yok")
