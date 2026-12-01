#!/usr/bin/env python3
"""Kural 147-1: Enes'in sildiği/düzelttiği her tweetten çıkan ders enes_duzeltme.json'a regex olarak eklenir; kapı (yayin_kontrol.sh) her tweeti buna göre DURDURUR.
Yeni ders: python3 invest/duzeltme_kontrol.py ekle "<regex>" "<bu varsa sorun yok regex>" "<mesaj>"   | kontrol: stdin tweet"""
import sys, json, re, os, datetime as dt
ONAY = os.environ.get('ENES_ONAY') == '1'
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enes_duzeltme.json"); L = json.load(open(P))
if sys.argv[1:2] == ["ekle"]:
    L.append({"tarih": dt.date.today().isoformat(), "regex": sys.argv[2], "kosul_yok": sys.argv[3], "mesaj": sys.argv[4]}); json.dump(L, open(P, "w"), ensure_ascii=False, indent=1); print("eklendi"); sys.exit()
t = sys.stdin.read().lower(); hata = 0
for d in L:
    if re.search(d["regex"], t) and not (d.get("kosul_yok") and re.search(d["kosul_yok"], t)):
        if ONAY and "KURAL 154" in d["mesaj"]: print("KURAL 154: Enes onayı var (ENES_ONAY=1)"); continue
        print("ENES DÜZELTMESİ İHLALİ:", d["mesaj"]); hata = 1
print("DÜZELTME KONTROL TAMAM" if not hata else "DÜZELTME KONTROL DUR"); sys.exit(hata)
