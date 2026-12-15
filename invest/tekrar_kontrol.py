#!/usr/bin/env python3
"""Kural 150 (Enes 01.12 14:58): aynı konuyu Enes eskisini sildiğini DOĞRULAMADAN yeniden atmak yasak.
stdin tweet metni. Son 24 saatte kapıdan geçen metinlerle aynı $TICKER + en az 2 ortak rakam varsa DUR.
Yalnız Enes sohbette 'sildim' dediyse: ESKI_SILINDI=1 bash invest/yayin_kontrol.sh ...
Geçen metin alt_veri/son_metinler.jsonl'e eklenir (yayin_kontrol GEÇTİ olunca 'kaydet' ile)."""
import sys, json, re, os, datetime as dt
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt_veri", "son_metinler.jsonl")
def oz(t): return set(re.findall(r"\$[A-Z]{1,5}", t)), set(re.findall(r"\d[\d.,]*", t)) - {"1","2","3"}
def oku():
    L = []
    if os.path.exists(P):
        for s in open(P):
            try: L.append(json.loads(s))
            except: pass
    return L
simdi = dt.datetime.now(); t = "" if sys.argv[1:2] == ["atildi"] else sys.stdin.read()
A = P.replace("son_metinler", "son_metin_aday")
if sys.argv[1:2] == ["kaydet"]:   # kapıdan geçen metin ADAY olur (henüz atılmadı)
    open(A, "w").write(json.dumps({"t": simdi.isoformat(timespec="minutes"), "m": t}, ensure_ascii=False)); sys.exit(0)
if sys.argv[1:2] == ["atildi"]:   # kayit.py çağırır: son aday gerçekten atıldı -> geçmişe
    if os.path.exists(A): open(P, "a").write(open(A).read().strip() + "\n"); os.remove(A)
    sys.exit(0)
import re as _re
if _re.search(r'(?m)^•.*vs Bkl\.', t):  # kural 160: bilanço SONUÇ tweeti beklenti tweetiyle aynı beklenti rakamlarını taşır; tekrar sayılmaz
    print('TEKRAR KONTROL TAMAM (160 sonuç formatı)'); sys.exit(0)
tk, rk = oz(t)
for e in oku():
    if simdi - dt.datetime.fromisoformat(e["t"]) > dt.timedelta(hours=24): continue
    a, b = oz(e["m"])
    # 5.13 (Enes 09.12 19:24 + 22:09): BILANCO-ANALIZ, 15 dk önceki rakam tweetinin devamıdır; yalnız aynı hissenin rakam tweeti tekrar sayılmaz, başka analiz/haber metni yine DUR
    if os.environ.get("TUR") == "BILANCO-ANALIZ" and re.match(r"\$[A-Z]{1,5} MALİ \d{4} \d\. ÇEYREK BİLANÇOSU", e["m"].strip()): continue
    if (tk & a) and len(rk & b) >= 2 and os.environ.get("DEVAM") == "1":   # Enes 15.12 13:00: aynı şirketin yeni açı/yeni kaynak devam tweeti (çağrı, güncelleme) Enes'e sorulmadan atılabilir
        print(f"TEKRAR UYARI (DEVAM=1): {e['t']} tweetiyle aynı $TICKER; yeni açı/kaynak olmalı, eski cümleyi tekrarlama."); continue
    if (tk & a) and len(rk & b) >= 2 and os.environ.get("ESKI_SILINDI") != "1":
        print(f"TEKRAR DUR (kural 150): {e['t']} metniyle aynı konu ({', '.join(tk & a)}; ortak rakam {', '.join(sorted(rk & b)[:4])}). Enes eskisini sildiğini sohbette söylemeden atma; önce taslağı Enes'e gönder."); sys.exit(1)
print("TEKRAR KONTROL TAMAM")
