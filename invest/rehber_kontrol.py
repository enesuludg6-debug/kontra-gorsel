#!/usr/bin/env python3
"""KURAL 178 (Enes 03.12 00:40, CRM toplu tweet hatası: yıllık rehber yükselmişken 'Farkı rehber yarattı' + yalnız çeyrek rehberi yazıldı).
Tweette 'rehber' geçen HER cümle hangi rehber olduğunu söylemeli (çeyrek / yıllık / yıl / mali yıl).
Aynı şirket için çeyrek ve yıllık rehber ters yönlüyse (biri yukarı biri beklenti altı) ikisi de yazılmalı: bunu kontrol için
arama_ozet'teki 'REHBER-YON $T: yillik=<yukari|asagi|ayni> ceyrek=<ustunde|altinda|ayni>' satırı kullanılır."""
import sys, re, os, datetime as dt
t = sys.stdin.read(); hata = []
for c in re.split(r'(?<=[.!?\n])\s*', t):
    if re.search(r'rehber', c, re.I) and not re.search(r'çeyrek|yıllık|\byıl|mali|FY|\d\. ?ç', c, re.I):
        hata.append(f"belirsiz rehber cümlesi: '{c.strip()[:70]}' (çeyrek mi yıllık mı yaz)")
D = os.path.dirname(os.path.abspath(__file__)); g = dt.datetime.now().strftime("%d.%m")
try: oz = open(os.path.join(D, "alt_veri", "arama_ozet.md"), encoding="utf-8").read()
except Exception: oz = ""
for T in set(re.findall(r"\$([A-Z]{1,5})\b", t)):
    m = re.search(rf"REHBER-YON \${T}: yillik=(\w+) ceyrek=(\w+)", oz)
    if not m or not re.search(r'rehber', t, re.I): continue
    y, c = m.groups()
    ters = (y == "yukari" and c == "altinda") or (y == "asagi" and c == "ustunde")
    satir = " ".join(l for l in t.split("\n") if f"${T}" in l) or t
    if ters and not (re.search(r'yıllık|\byıl', satir, re.I) and re.search(r'çeyrek', satir, re.I)):
        hata.append(f"${T}: yıllık rehber {y}, çeyrek rehberi beklentinin {c}; ikisi de yazılmalı")
if hata: print("REHBER DUR (178):\n  - " + "\n  - ".join(hata)); sys.exit(1)
print("REHBER TAMAM")
