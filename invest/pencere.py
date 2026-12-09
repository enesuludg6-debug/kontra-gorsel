#!/usr/bin/env python3
"""G (Enes 09.12 13:57): acil olmayan tweet yalnız 12:00-16:00 ve 19:00-22:00 TSİ arasında yayınlanır.
Veri: 268 tweet, 19-22 x1,24, 12-16 x1,11, 09-12 x0,78, 01-09 x0,69 (alt_veri/algoritma_arastirma.md).
  python3 invest/pencere.py <TUR>   -> 'PENCERE İÇİ' ya da 'PENCERE DIŞI -> dueAt <ISO>' (Buffer customScheduled)
Muaf (zamana duyarlı): SONDAKIKA, BILANCO-*, BEKLENTI, FED*, GUNUN-OLAYLARI."""
import sys, datetime as dt
TZ = dt.timezone(dt.timedelta(hours=3))
PENCERE = [(12, 16), (19, 22)]
MUAF = ("SONDAKIKA", "BILANCO", "BEKLENTI", "FED", "GUNUN-OLAYLARI", "CAGRI", "DETAY")
def sonraki(n):
    for gun in range(3):
        d = (n + dt.timedelta(days=gun)).date()
        for a, b in PENCERE:
            bas = dt.datetime(d.year, d.month, d.day, a, 5, tzinfo=TZ); son = dt.datetime(d.year, d.month, d.day, b, 0, tzinfo=TZ)
            if son > n: return max(bas, n + dt.timedelta(minutes=2))
if __name__ == "__main__":
    tur = (sys.argv[1] if len(sys.argv) > 1 else "").upper(); n = dt.datetime.now(TZ)
    if any(tur.startswith(m) for m in MUAF): print("  PENCERE: muaf tür, hemen"); sys.exit(0)
    s = sonraki(n)
    if s <= n + dt.timedelta(minutes=2): print("  PENCERE İÇİ (12-16 / 19-22)")
    else: print(f"  PENCERE DIŞI (G) -> Buffer customScheduled dueAt {s.isoformat(timespec='minutes')} (bayatlayacaksa atlanır)")
