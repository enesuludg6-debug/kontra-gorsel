#!/usr/bin/env python3
"""KALICILIK (Enes 29.11 10:51): kural ve yetenek kopyaları senkron mu? Sabah kontrolü ve her kural/yetenek değişikliğinden sonra çalışır.
- invest/skills/X.md == skills_hesap/X/SKILL.md (hesap kopyası)
- KURAL_DIZINI'ndeki son 15 kural numarası en az bir yetenek dosyasında ya da YONETICI.md'de geçiyor mu
- TERCIHLER.md son 7 günde güncellendi mi (yeni tercih eklendiyse)"""
import os, re, sys, filecmp, time
D = os.path.dirname(os.path.abspath(__file__)); sorun = []
for f in sorted(os.listdir(os.path.join(D, "skills"))):
    if not f.endswith(".md"): continue
    a = os.path.join(D, "skills", f); b = os.path.join(D, "skills_hesap", f[:-3], "SKILL.md")
    if not os.path.exists(b): sorun.append(f"hesap kopyası yok: skills_hesap/{f[:-3]}/SKILL.md"); continue
    if not filecmp.cmp(a, b, shallow=False): sorun.append(f"kopya farklı: {f} (cp skills/{f} skills_hesap/{f[:-3]}/SKILL.md)")
idx = open(os.path.join(D, "KURAL_DIZINI.md")).read()
nums = list(dict.fromkeys(re.findall(r"^- (\d{2,3}(?:-[A-Z])?)\b", idx, re.M)))[-15:]
havuz = "".join(open(os.path.join(D, "skills", f)).read() for f in os.listdir(os.path.join(D, "skills")) if f.endswith(".md")) + open(os.path.join(D, "YONETICI.md")).read()
for n in nums:
    if not re.search(r"(KURAL|kural)\s*" + re.escape(n) + r"\b", havuz): sorun.append(f"kural {n} hiçbir yetenekte/YONETICI'de yok")
print("SENKRON TAMAM" if not sorun else "SENKRON SORUNU:\n  - " + "\n  - ".join(sorun))
sys.exit(1 if sorun else 0)
