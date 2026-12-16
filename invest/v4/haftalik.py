#!/usr/bin/env python3
"""HAFTALIK RAPOR (Enes 16.12 'kur'): son 7 günün kendi tweetleri. python3 v4/haftalik.py  (yalnız okur; çıktı v4/haftalik_son.txt'ye de yazılır)."""
import os, sys, json, datetime as dt
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(D, "x_api")); import xapi
TZ = dt.timezone(dt.timedelta(hours=3)); simdi = dt.datetime.now(TZ)
def zaman(t): return dt.datetime.strptime(t["createdAt"], "%a %b %d %H:%M:%S %z %Y").astimezone(TZ)
def anahtar(m): return " ".join(m.split())[:50]
L, cur = {}, ""
q = f"from:eufinans -filter:replies since:{(simdi - dt.timedelta(days=7)):%Y-%m-%d}"
for _ in range(15):
    d = xapi.get("/twitter/tweet/advanced_search", query=q, queryType="Latest", cursor=cur)
    for t in d.get("tweets", []):
        if not t.get("text", "").startswith("RT @"): L[t["id"]] = t
    cur = d.get("next_cursor")
    if not d.get("has_next_page") or not cur: break
T = [t for t in L.values() if simdi - zaman(t) >= dt.timedelta(hours=12)]   # 12 saatten genç tweet ölçülmez
deney = set()
p = os.path.join(D, "v4", "kaydet_deney.jsonl")
if os.path.exists(p): deney = {anahtar(json.loads(l)["metin"]) for l in open(p, encoding="utf-8") if l.strip()}
def v(t, k): return t.get(k) or 0
def ozet(ad, G):
    if not G: return print(f"{ad}: 0 tweet")
    g = sorted(v(t, "viewCount") for t in G); n = len(G); top = sum(g) or 1
    bin_ = lambda k: 1000 * sum(v(t, k) for t in G) / top
    print(f"{ad}: {n} tweet | izlenme medyan {g[n//2]} | 1000 izlenmede yer imi {bin_('bookmarkCount'):.2f}, yanıt {bin_('replyCount'):.2f}, "
          f"RT+alıntı {bin_('retweetCount') + bin_('quoteCount'):.2f}, beğeni {bin_('likeCount'):.2f}")
class Cikti:
    def __init__(s, f): s.f = f
    def write(s, x): sys.__stdout__.write(x); s.f.write(x)
    def flush(s): sys.__stdout__.flush()
sys.stdout = Cikti(open(os.path.join(D, "v4", "haftalik_son.txt"), "w", encoding="utf-8"))
print(f"== HAFTALIK {simdi:%d.%m.%Y} (ölçülen {len(T)} / çekilen {len(L)}) ==")
ozet("HEPSİ", T)
K = [t for t in T if anahtar(t["text"]) in deney]
ozet("KAYDET denemesi", K); ozet("Diğerleri", [t for t in T if t not in K])
ozet("Alıntı", [t for t in T if t.get("quoted_tweet")]); ozet("Alıntısız", [t for t in T if not t.get("quoted_tweet")])
ozet("$ ile başlayan", [t for t in T if t["text"].startswith("$")]); ozet("Rakam/kelime ile başlayan", [t for t in T if not t["text"].startswith("$")])
s = sorted(T, key=lambda t: v(t, "viewCount"), reverse=True)
for ad, G in (("EN İYİ 3", s[:3]), ("EN KÖTÜ 3", s[-3:])):
    print(f"\n{ad}")
    for t in G:
        print(f"- {zaman(t):%d.%m %H:%M} | izlenme {v(t,'viewCount')} | yer imi {v(t,'bookmarkCount')} | {' '.join(t['text'].split())[:140]}")
try:
    simdiki = xapi.get("/twitter/user/info", userName="eufinans")["data"]["followers"]
    R = [json.loads(l) for l in open(os.path.join(D, "x_api", "takipci_log.jsonl")) if l.strip()]
    es = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=7)
    once = [r for r in R if dt.datetime.fromisoformat(r["zaman"]) <= es]
    r = once[-1] if once else R[0]
    print(f"\nTAKİPÇİ: {simdiki} ({r['zaman'][:10]} tarihinde {r['takipci']}, fark {simdiki - r['takipci']:+d})")
except Exception as e:
    print("\nTAKİPÇİ okunamadı:", e)
