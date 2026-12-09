#!/usr/bin/env python3
"""GÜNLÜK KARNE + HAFTALIK SES ÖLÇÜMÜ (Enes 09.12 12:59).

  python3 invest/gunluk_karne.py karne [GG.AA]   dünün (ya da verilen günün) tweetleri: en iyi 3 / en kötü 3,
                                                  ORAN = görüntülenme / önceki 14 günün medyanı (hesap büyümesi dengelenir)
  python3 invest/gunluk_karne.py ses [gün=7]     son N günün tweetlerinden kaçı BUGÜNKÜ yasak.py + ses_kontrol.py'ye takılıyor
                                                  (Enes'in 'çok ai' düzeltmeleri kapıya eklendikçe oran düşmeli)
Veri: alt_veri/tweet_ogren.jsonl (önce `python3 invest/ogren.py topla 2` ile tazelenir). Ek API çağrısı yapmaz."""
import json, os, re, subprocess, sys, statistics as st, datetime as dt

D = os.path.dirname(os.path.abspath(__file__))
TSI = dt.timezone(dt.timedelta(hours=3))


def oku():
    T = []
    for l in open(os.path.join(D, "alt_veri", "tweet_ogren.jsonl")):
        t = json.loads(l)
        if not t.get("gor"): continue
        t["d"] = dt.datetime.strptime(t["tarih"], "%a %b %d %H:%M:%S %z %Y").astimezone(TSI)
        T.append(t)
    return T


def tek(m): return " ".join(m.split())[:110]


def karne(gun):
    T = oku()
    G = [t for t in T if t["d"].date() == gun and not t.get("alintili")]
    if not G:
        print(f"KARNE {gun:%d.%m}: tweet verisi yok (önce ogren.py topla)"); return
    for t in G:
        onc = [u["gor"] for u in T if gun - dt.timedelta(days=14) <= u["d"].date() < gun]
        t["oran"] = t["gor"] / (st.median(onc) if onc else t["gor"])
        t["etk"] = (t.get("begeni", 0) + t.get("yanit", 0) + t.get("rt", 0) + t.get("alinti", 0) + t.get("yer_imi", 0)) / t["gor"] * 1000
    G.sort(key=lambda t: -t["oran"])
    print(f"KARNE {gun:%d.%m} | {len(G)} tweet | medyan oran {st.median(t['oran'] for t in G):.2f} (1,00 = son 14 gün normali)")
    print("EN İYİ 3:")
    for t in G[:3]: print(f"  x{t['oran']:.2f} {t['gor']} gör, {t['etk']:.1f} etk/1000 | {t['d']:%H:%M} | {tek(t['metin'])}")
    print("EN KÖTÜ 3:")
    for t in G[-3:][::-1]: print(f"  x{t['oran']:.2f} {t['gor']} gör, {t['etk']:.1f} etk/1000 | {t['d']:%H:%M} | {tek(t['metin'])}")
    print("NOT: olgun değil, gün içi tweetler 24 saatte büyümeye devam eder; kıyas yalnız aynı gün içinde anlamlı.")


def ses(n):
    T = [t for t in oku() if t["d"] >= dt.datetime.now(TSI) - dt.timedelta(days=n) and not t.get("alintili")]
    tak = 0; ornek = []
    for t in T:
        hit = []
        for kom in ("yasak.py", "ses_kontrol.py"):
            r = subprocess.run([sys.executable, os.path.join(D, kom)], input=re.sub(r"https?://\S+", "", t["metin"]), capture_output=True, text=True, cwd=D, env={**os.environ, "KALIP": "D"})
            hit += [s.strip() for s in r.stdout.splitlines() if re.match(r"\s*-\s", s)]
        if hit: tak += 1; ornek.append((hit[0][:90], tek(t["metin"])[:70]))
    print(f"SES ÖLÇÜMÜ son {n} gün: {len(T)} tweetin {tak}'si (%{100*tak/max(len(T),1):.0f}) bugünkü yasak/ses kapısına takılıyor")
    for h, m in ornek[:5]: print(f"  {h} | {m}")


if __name__ == "__main__":
    a = sys.argv[1:] or ["karne"]
    if a[0] == "karne":
        g = dt.datetime.strptime(a[1] + f".{dt.date.today().year}", "%d.%m.%Y").date() if len(a) > 1 else dt.datetime.now(TSI).date() - dt.timedelta(days=1)
        karne(g)
    elif a[0] == "ses":
        ses(int(a[1]) if len(a) > 1 else 7)
