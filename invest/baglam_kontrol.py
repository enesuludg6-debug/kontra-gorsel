#!/usr/bin/env python3
"""Kural 210 BAĞLAM/TUTARLILIK KAPISI: tweet kalıcı gerçeklerle (baglam.json) çelişmesin.
stdin: tweet metni. Çıkış: BAĞLAM TAMAM ya da BAĞLAM HATA (exit 1)."""
import sys, re, json, os, datetime as dt
D = os.path.dirname(os.path.abspath(__file__))
t = sys.stdin.read(); hata = 0
M = json.load(open(os.path.join(D, "baglam.json"), encoding="utf-8"))["maddeler"]
oz = open(os.path.join(D, "alt_veri", "arama_ozet.md"), encoding="utf-8").read() if os.path.exists(os.path.join(D, "alt_veri", "arama_ozet.md")) else ""
bugun = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).strftime("%d.%m")
for m in M:
    if not re.search(m["desen"], t): continue
    if m.get("yasak"):
        print(f"BAĞLAM HATA [{m['ad']}]: {m['yasak']} ({m['bilgi']})"); hata = 1
    if m.get("gerek") and os.environ.get("REGRESYON") != "1":  # gerileme testi tarihe bağlı satırı aramaz (Enes 09.12)
        ok = any(m["gerek"] in s and bugun in s for s in oz.splitlines())
        if not ok:
            print(f"BAĞLAM HATA [{m['ad']}]: arama_ozet.md'de bugün ({bugun}) tarihli '{m['gerek']}' satırı yok. Önce güncel beklentiyi ve yönü kaynakla yaz, sonra tweeti yaz. Kalıcı bilgi: {m['bilgi']}"); hata = 1
print("BAĞLAM TAMAM" if not hata else "BAĞLAM DUR"); sys.exit(hata)
