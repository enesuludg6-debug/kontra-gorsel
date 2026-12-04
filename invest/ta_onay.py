#!/usr/bin/env python3
"""KURAL 171 (Enes 02.12 15:18: 'hiçbir teknik analizi benden onay almadan atma').
Metinde teknik analiz öğesi varsa ENES_ONAY=1 olmadan DUR. Onay: taslak + görsel Enes'e gider, Enes 'at' der, ancak o zaman
ENES_ONAY=1 bash yayin_kontrol.sh ... ile geçilir. Zamanlı/gözetimsiz görev onay alamazsa tweet ATILMAZ, taslak Enes'e gönderilir."""
import sys, re, os
t = sys.stdin.read().lower()
TA = (r"\d+\s*günlük ortalama|hareketli ortalama|\bdestek\b|\bdirenç|kırılırsa|kırılım|kırıldı|trend çizgi|trendi kırd|düşen trend|yükselen trend|"
      r"haftalık kapanış|\brsi\b|\bmacd\b|fibonacci|\bfib\b|formasyon|ikili dip|ikili tepe|omuz baş|bayrak formasyon|üçgen|kanal(ın)? (üst|alt)|"
      r"aşırı alım|aşırı satım|geri çekilme seviyesi|\bmum\b|fitil|boşluk dolu|gap\b|bollinger|vwap|teknik analiz|teknik görünüm")
bul = sorted(set(m.group(0) for m in re.finditer(TA, t)))
# KURAL 201 (Enes 04.12 15:22): taramadan gelen TA, kaynak tweet x_api/ta_kaynak.jsonl'de dogru=true ile kayıtlıysa onaysız geçer
tid = os.environ.get("TA_TARAMA", "")
if bul and tid:
    import json
    try:
        ok = any(json.loads(l).get("id") == tid and json.loads(l).get("dogru") is True
                 for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "x_api/ta_kaynak.jsonl")))
    except FileNotFoundError:
        ok = False
    if ok:
        # KURAL 215 (Enes 04.12 19:04): kaynağın grafiğinin birebir aynısı çizilmez; çerçeve (aralık/zaman dilimi) farklı olmalı
        kay = [json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "x_api/ta_kaynak.jsonl")) if json.loads(l).get("id") == tid][-1]
        kc, bc = kay.get("kaynak_cerceve"), kay.get("bizim_cerceve")
        if not kc or not bc or kc.strip().lower() == bc.strip().lower():
            print(f"TA ONAY DUR (215): ta_kaynak kaydına kaynak_cerceve ve bizim_cerceve yaz, ikisi farklı olsun (örn. kaynak 'günlük 3 ay' -> biz 'haftalık 2 yıl' ya da 'günlük 9 ay'). Birebir kopya grafik yok.")
            sys.exit(1)
        print(f"TA ONAY TAMAM (201: tarama kaynağı {tid} doğrulandı; 215: {kc} -> {bc})"); sys.exit(0)
    print(f"TA ONAY DUR (201): {tid} ta_kaynak.jsonl'de dogru=true kayıtlı değil."); sys.exit(1)
if bul and os.environ.get("ENES_ONAY") != "1":
    print(f"TA ONAY DUR (171): teknik analiz öğesi {bul[:6]} var. Taslak + görseli Enes'e gönder, 'at' demeden atma (onaydan sonra ENES_ONAY=1).")
    sys.exit(1)
print("TA ONAY TAMAM" + (" (Enes onaylı)" if bul else " (TA yok)"))
