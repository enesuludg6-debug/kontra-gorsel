#!/usr/bin/env python3
"""brif/sabah.py — sabah dörtlüsü brifi (Enes 05.12 18:34): günaydın, günün olayları, korku-açgözlülük, VIX
tek komutla, en çok 15 satır. sabah_dortlu takvim işi önce bunu çalıştırır.
Kullanım: python3 invest/brif/sabah.py [--korku 40.0] [--kripto 12]
- CNN korku endeksi ve kripto korku endeksi kabuktan açılmıyor (vekil engeli): değeri WebFetch ile al,
  --korku / --kripto ile ver; verilen değer alt_veri/korku_seri.csv ve alt_veri/kripto_korku.csv'ye yazılır.
- VIX ve BTC Yahoo'dan. Hafta sonu (Cmt/Paz): korku yerine haftalık değişim, VIX yerine kripto korku (gunluk-isler 5.1)."""
import sys, os, json, datetime as dt, argparse
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, D)
import tv_grafik as tg
GUN = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
def bolge(v): return "aşırı korku" if v < 25 else "korku" if v < 45 else "nötr" if v <= 55 else "açgözlülük" if v <= 75 else "aşırı açgözlülük"
def seri_oku(p):
    if not os.path.exists(p): return []
    out = {}
    for l in open(p):
        l = l.strip()
        if l and l[0].isdigit():
            t, v = l.split(",")[:2]; out[t] = float(v)
    return sorted(out.items())
def seri_yaz(p, t, v):
    s = dict(seri_oku(p)); s[t] = v
    open(p, "w").write("".join(f"{k},{x}\n" for k, x in sorted(s.items())))
a = argparse.ArgumentParser(); a.add_argument("--korku", type=float); a.add_argument("--kripto", type=float); x = a.parse_args()
bugun = dt.date.today(); hs = bugun.weekday() >= 5
KS, KK = os.path.join(D, "alt_veri", "korku_seri.csv"), os.path.join(D, "alt_veri", "kripto_korku.csv")
if x.korku is not None: seri_yaz(KS, (bugun - dt.timedelta(days=max(0, bugun.weekday() - 4))).isoformat(), x.korku)
if x.kripto is not None: seri_yaz(KK, bugun.isoformat(), x.kripto)
L = []
L.append(f"TARİH {bugun:%d.%m.%Y} {GUN[bugun.weekday()]} | {'HAFTA SONU: borsa kapalı' if hs else 'borsa günü (23/5: gece seansı 05:00 TSİ, normal 17:30-00:00)'}")
L.append("GÜNAYDIN 10:05: kısa selam, en çok 12 kelime, rakam/$TICKER/link yok, görselsiz, kapı türü GUNAYDIN; dünkü günaydınla aynı ilk kelime yok")
# olaylar: takvimde bugün olan işler
try:
    I = json.load(open(os.path.join(D, "takvim.json")))["isler"]
    bug = sorted((v["sonraki"][11:16], k) for k, v in I.items() if v.get("sonraki", "")[:10] == bugun.isoformat() and k != "sabah_dortlu")
    L.append("OLAYLAR (takvim): " + (", ".join(f"{s} {k}" for s, k in bug[:10]) or "takvimde iş yok"))
except Exception as e:
    L.append(f"OLAYLAR: takvim okunamadı ({e})")
L.append("OLAYLAR (tamamla): UW get_market_events + get_upcoming_earnings (bugün/yarın sabah) -> 10:30 sabit görsel gorsel_olaylar.py")
# korku
s = seri_oku(KS)
if s:
    t, v = s[-1]; once = [v2 for t2, v2 in s if t2 <= (dt.date.fromisoformat(t) - dt.timedelta(days=7)).isoformat()]
    h = once[-1] if once else None
    taze = (bugun - dt.date.fromisoformat(t)).days <= (3 if bugun.weekday() == 0 else 1) or hs
    L.append(f"KORKU-AÇGÖZLÜLÜK {v:.0f} ({bolge(v)}) [{t}]" + (f" | 1 hafta önce {h:.0f} ({bolge(h)}), değişim {v - h:+.0f}" if h is not None else "") + ("" if taze else " | ESKİ: WebFetch CNN ile güncelle, --korku ver"))
    if hs: L.append(f"  HAFTA SONU 10:40: haftalık değişim tweeti ({h:.0f} -> {v:.0f}); aynı rakam tekrar atılmaz" if h is not None else "  HAFTA SONU 10:40: haftalık değişim için 1 hafta önceki değer yok")
else:
    L.append("KORKU-AÇGÖZLÜLÜK: seri yok -> WebFetch CNN, --korku ver")
# VIX
try:
    r = tg.yahoo("^VIX", "1y", "1d"); c = r[-1]["close"]; p = r[-2]["close"]; w = r[-6]["close"] if len(r) > 5 else p
    yuzd = sum(1 for z in r if z["close"] <= c) / len(r) * 100
    L.append(f"VIX {c:.2f} ({r[-1]['time']}) | günlük {(c / p - 1) * 100:+.1f}% | haftalık {(c / w - 1) * 100:+.1f}% | 1 yılın %{yuzd:.0f} dilimi" + (" | HAFTA SONU: VIX tweeti yok" if hs else ""))
except Exception as e:
    L.append(f"VIX alınamadı ({e})")
# kripto
try:
    r = tg.yahoo("BTC-USD", "10d", "1d"); c = r[-1]["close"]; p = r[-2]["close"]; w = r[-8]["close"]
    L.append(f"BTC {c:,.0f} $ | 24 s {(c / p - 1) * 100:+.1f}% | 7 gün {(c / w - 1) * 100:+.1f}%")
except Exception as e:
    L.append(f"BTC alınamadı ({e})")
k = seri_oku(KK)
if k:
    t, v = k[-1]; L.append(f"KRİPTO KORKU {v:.0f} [{t}]" + ("" if t == bugun.isoformat() else " | ESKİ: WebFetch alternative.me/crypto/fear-and-greed-index, --kripto ver"))
elif hs:
    L.append("KRİPTO KORKU: veri yok -> WebFetch alternative.me, --kripto ver (hafta sonu 10:50 tweeti bu)")
# vadeliler (hafta içi)
if not hs:
    try:
        r = tg.yahoo("NQ=F", "5d", "1h"); c = r[-1]["close"]; p = [z for z in r if z["time"] < r[-1]["time"]][-1]["close"]
        L.append(f"NASDAQ VADELİ {c:,.0f} | önceki güne {(c / p - 1) * 100:+.2f}%")
    except Exception:
        pass
L.append("SIRA: 10:05 günaydın · 10:30 olaylar · 10:40 " + ("korku haftalık" if hs else "korku") + " · 10:50 " + ("kripto korku" if hs else "VIX") + " (Buffer customScheduled)")
print("\n".join(L[:15]))
