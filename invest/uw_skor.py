#!/usr/bin/env python3
"""Kural 159-B: Unusual Whales menüsünün tamamından tek hisse "UW sinyal puanı" (0-10).
Veri MCP araçlarıyla toplanır (UW_MENU.md tablosu), buraya ham değer olarak girilir; script normalize eder ve kaydeder.

  python3 invest/uw_skor.py sablon                 -> boş JSON şablonu
  python3 invest/uw_skor.py hesapla <T> <json>     -> puan + kalem dökümü, alt_veri/uw_skor.json'a yazar
  python3 invest/uw_skor.py son <T>                -> son kayıt (sabah analizi / akış puanı / tweet buradan okur)

Kalemler (ham değer -> puan). Bilinmeyen alan boş bırakılır; puan kalan kalemlerin azamisine oranlanır (tahmin yok).
 akis     Flow Feed/Alerts/Net Flow: son 5 seans ask tarafı call primi payı %  (>=70:2, >=60:1.5, >=55:1, <45:0, <35:-1)
 oi       OI Explorer: uzun vadeli/büyük kontratta OI artışı teyidi (1 evet, 0 yok, -0.5 kapanış)
 havuz    Dark Pool Feed: fiyatın %3 altında/içinde seans içi blok birikimi (1 evet, 0 yok, -0.5 fiyatın üstünde dağıtım)
 gex      Market Exposure: fiyat gamma flip üstünde (1), altında (-0.5), bilinmiyor boş
 delta    Delta Flow / Greek Flow: gün içi delta akışı pozitif (0.5) negatif (-0.5)
 analist  Analyst Ratings: son 30 gün yükseltme - düşürme sayısı (>=2:1, 1:0.5, 0:0, <0:-0.5)
 iceriden Insider Trades: son 6 ay net plansız alım (1), nötr/10b5-1 (0), büyük plansız satış (-0.5)
 kurum    Institutions: son 13F net pay artışı (1), azalış (-0.5)
 sezon    Seasonality: bu ay tarihsel ort getiri >0 ve isabet >=%60 (0.5), ort <0 ve isabet <=%40 (-0.5)
 aciga    Short (Stock data): açığa satış oranı % (yüksek >=15 ve akis>=1 ise sıkışma 0.5; >=15 ve akis<=0 ise -0.5)
 iv       IV term / Earnings: beklenen hareket son 8 bilanço ortalamasından düşük (0.5 ucuz), yüksek (0)
 piyasa   Market Tide + Sector Flow: piyasa ve sektör aynı yönde pozitif (0.5), ikisi negatif (-0.5)
 temel    Financials: son çeyrek gelir büyümesi % (>=30:1, >=15:0.5, <0:-0.5)
 bilanco  Earnings Calendar: bilanço <=7 gün (-0.5 belirsizlik cezası), değilse 0
"""
import sys, json, os, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, "alt_veri", "uw_skor.json")
AZAMI = {"akis": 2, "oi": 1, "havuz": 1, "gex": 1, "delta": .5, "analist": 1, "iceriden": 1, "kurum": 1,
         "sezon": .5, "aciga": .5, "iv": .5, "piyasa": .5, "temel": 1, "bilanco": 0}

def puanla(v):
    p = {}
    a = v.get("akis")
    if a not in (None, ""):
        a = float(a); p["akis"] = 2 if a >= 70 else 1.5 if a >= 60 else 1 if a >= 55 else -1 if a < 35 else 0
    for k in ("oi", "havuz", "gex", "delta", "iceriden", "kurum", "sezon", "iv", "piyasa", "bilanco"):
        if v.get(k) not in (None, ""): p[k] = max(-1.0, min(AZAMI[k], float(v[k])))
    if v.get("analist") not in (None, ""):
        n = float(v["analist"]); p["analist"] = 1 if n >= 2 else .5 if n >= 1 else -.5 if n < 0 else 0
    if v.get("aciga") not in (None, ""):
        s = float(v["aciga"]); ak = p.get("akis", 0)
        p["aciga"] = (.5 if ak >= 1 else -.5 if ak <= 0 else 0) if s >= 15 else 0
    if v.get("temel") not in (None, ""):
        g = float(v["temel"]); p["temel"] = 1 if g >= 30 else .5 if g >= 15 else -.5 if g < 0 else 0
    tavan = sum(AZAMI[k] for k in p) or 1
    ham = sum(p.values())
    return round(max(0, min(10, ham / tavan * 10)), 1), p, len(p)

a = sys.argv[1:]
if not a or a[0] == "sablon":
    print(json.dumps({k: "" for k in AZAMI}, indent=1)); sys.exit()
L = json.load(open(P)) if os.path.exists(P) else []
if a[0] == "hesapla":
    v = json.load(open(a[2])) if os.path.exists(a[2]) else json.loads(a[2])
    s, p, n = puanla(v)
    L.append({"g": dt.datetime.now().isoformat(timespec="minutes"), "t": a[1].upper(), "puan": s, "kalem": p, "ham": v})
    json.dump(L[-2000:], open(P, "w"), ensure_ascii=False, indent=1)
    print(f"UW SİNYAL {a[1].upper()}: {s}/10 ({n}/{len(AZAMI)} kalem dolu)")
    for k, x in p.items(): print(f"  {k:9} {x:+}")
    if n < 6: print("  UYARI: 6'dan az kalem; puan zayıf kanıt, tweette tek başına kullanılmaz")
elif a[0] == "son":
    r = [x for x in L if x["t"] == a[1].upper()]
    print(json.dumps(r[-1], ensure_ascii=False) if r else "kayıt yok")
