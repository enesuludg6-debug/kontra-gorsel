#!/usr/bin/env python3
"""Kural 141 sabah analizi yardımcı: `sec` -> bugünün 3 portföy hissesi (sırayla döner). Portföy ENES_GORUS_PROFILI.md 'Portföy:' satırından."""
import os, re, json, datetime as dt, sys
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, "alt_veri", "sabah_analiz", "sira.json")
s = open(os.path.join(D, "ENES_GORUS_PROFILI.md"), encoding="utf-8").read()
P = [{"TSLL": "TSLA"}.get(x, x) for x in re.findall(r"\b[A-Z]{2,5}\b", re.search(r"Portföy:([^\n(]*)", s).group(1))]  # TSLL -> TSLA
st = json.load(open(F)) if os.path.exists(F) else {"i": 0, "tarih": ""}
bugun = str(dt.date.today())
if st["tarih"] != bugun: st = {"i": (st["i"] + (3 if st["tarih"] else 0)) % len(P), "tarih": bugun}; json.dump(st, open(F, "w"))
print("PORTFÖY:", " ".join(P)); print("BUGÜN:", " ".join((P * 2)[st["i"]:st["i"] + 3]))
