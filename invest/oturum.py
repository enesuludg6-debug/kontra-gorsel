#!/usr/bin/env python3
"""Kural 146 OTURUM KİLİDİ (Enes 01.12): aynı hesapta yeni sohbete geçince eski sohbetin görevleri çift iş yapmasın.
  python3 invest/oturum.py al <session_id>      -> yeni sohbet devralır (AKTIF_HESAP.md 'OTURUM:' satırı), sonra push
  python3 invest/oturum.py kontrol <session_id> -> 'DEVAM' ya da 'DUR' (DUR ise görev hiçbir şey yapmaz, push yok)
session_id: bu sohbetin kimliği; commit atıf satırındaki 'Claude-Session: https://claude.ai/code/<session_id>' (sistem hatırlatmasında yazar)."""
import sys, os, re, datetime as dt
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "AKTIF_HESAP.md")
s = open(P, encoding="utf-8").read(); a = sys.argv[1:]
m = re.search(r"^OTURUM: *(\S+)", s, re.M); cur = m.group(1) if m else None
if a[:1] == ["al"]:
    s = re.sub(r"^OTURUM: *\S+\n?", "", s, flags=re.M); s = re.sub(r"^(AKTIF: *\S+.*\n)", rf"\1OTURUM: {a[1]}\n", s, count=1, flags=re.M)
    s += f"- {dt.datetime.now():%d.%m.%Y %H:%M} oturum devri: {cur} -> {a[1]}\n"; open(P, "w", encoding="utf-8").write(s); print("OTURUM", a[1])
elif a[:1] == ["kontrol"]:
    if cur is None or cur == a[1]: print("DEVAM")
    else: print(f"DUR: aktif oturum {cur}, bu oturum {a[1]} -> bu sohbetteki görev hiçbir şey yapmaz (tweet/push yok), kendi zincirini de kurmaz."); sys.exit(3)
