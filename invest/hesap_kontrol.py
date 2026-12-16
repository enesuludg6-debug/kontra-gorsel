#!/usr/bin/env python3
"""ENES'İN TWEETİYLE ÇAKIŞMA KONTROLÜ (Enes 16.12: '$UNH'de ben atmıştım, sistem de atmış, iki tweet oldu; bu yanlışlık olmasın').
tekrar_kontrol.py yalnız sistemin kendi kayıtlarını görür; Enes'in elle attığını görmez. Bu betik @eufinans hesabının
CANLI son tweetlerine (son 24 saat, yanıtlar hariç) bakar.
  python3 invest/hesap_kontrol.py < metin      -> aynı konu hesapta varsa DUR (çıkış 1)
  python3 invest/hesap_kontrol.py liste        -> son 24 saatte hesapta yayında olanlar (kısa)
Aynı konu: ortak $TICKER + (2 ortak rakam | 1 ortak rakam + 3 ortak kelime | kelime örtüşmesi >= %40);
           $TICKER yoksa 1 ortak rakam + kelime örtüşmesi >= %50.
Aşma: ENES_ONAY=1 (Enes bu metne açıkça 'at' dedi). DEVAM=1 yalnız eski tweet SİSTEMİN tweetiyse geçerlidir; Enes'in tweetine devam yazılmaz.
X okunamazsa yayını durdurmaz, UYARI yazar. Okuma 3 dakika önbelleklenir (çağrı ~300 kredi)."""
import datetime as dt, json, os, re, sys, tempfile, time
D = os.path.dirname(os.path.abspath(__file__))
ON = os.path.join(tempfile.gettempdir(), "eufinans_son.json")
DUR_K = set("milyar milyon dolar dolarlik icin kadar olan olarak daha sonra bence gibi yeni sirket yuzde kendi buna bunun karsi gore ayni uzere hisse tarafi tarafinda".split())

def duz(t):
    t = re.sub(r"https?://\S+", " ", t)
    return t.replace("İ", "i").replace("I", "ı").lower().translate(str.maketrans("çğıöşüâîû", "cgiosuaiu"))

def oz(t):
    t = re.sub(r"https?://\S+", " ", t)
    tik = set(re.findall(r"\$([A-Z]{1,5})\b", t))
    ray = {re.sub(r"[.,]0+$", "", r).replace(",", ".") for r in re.findall(r"(?<![A-Za-z])\d+(?:[.,]\d+)*", t)} - {"1", "2", "3"}
    kel = {w[:5] for w in re.findall(r"[a-z]{4,}", duz(t)) if w not in DUR_K} - {x.lower()[:5] for x in tik}
    return tik, ray, kel

def ayni(a, b):
    (ta, ra, ka), (tb, rb, kb) = oz(a), oz(b)
    r, k = ra & rb, ka & kb
    ort = len(k) / max(1, min(len(ka), len(kb)))
    if ta and tb:
        if not ta & tb: return None
        ok = len(r) >= 2 or (r and len(k) >= 3) or (len(k) >= 4 and ort >= .40)
    else: ok = bool(r) and len(k) >= 4 and ort >= .50
    return (sorted(ta & tb), sorted(r), sorted(k)) if ok else None

def hesap():
    if os.path.exists(ON) and time.time() - os.path.getmtime(ON) < 180: return json.load(open(ON, encoding="utf-8"))
    sys.path.insert(0, os.path.join(D, "x_api")); import xapi
    d = xapi.get("/twitter/user/last_tweets", userName="eufinans"); x = d.get("data") or {}
    tw = (x.get("tweets") if isinstance(x, dict) else None) or d.get("tweets")
    if tw is None: raise RuntimeError(str(d.get("msg"))[:80])
    sinir = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=24); L = []
    for t in tw:
        z = dt.datetime.strptime(t["createdAt"], "%a %b %d %H:%M:%S %z %Y")
        if z >= sinir and not t.get("isReply"): L.append({"id": t["id"], "z": z.astimezone(dt.timezone(dt.timedelta(hours=3))).strftime("%d.%m %H:%M"), "m": t.get("text", "")})
    json.dump(L, open(ON, "w", encoding="utf-8"), ensure_ascii=False); return L

def sistemin(m):
    """Metnin başı sistem kayıtlarında (kapi_gecen / son_metinler / performans.md) varsa sistem atmıştır; yoksa Enes atmıştır."""
    n = lambda s: re.sub(r"[^a-z0-9]", "", duz(s)); bas = n(m)[:35]
    for f in ("performans.md", "DONGU.md", os.path.join("alt_veri", "son_metinler.jsonl"), os.path.join("alt_veri", "kapi_gecen.jsonl")):
        try:
            for l in open(os.path.join(D, f), encoding="utf-8").read().splitlines()[-200:]:
                if f.endswith("jsonl"):
                    try: l = json.loads(l)["m"]
                    except Exception: continue
                if bas and bas in n(l): return True
        except FileNotFoundError: pass
    return False

if __name__ == "__main__":
    liste = sys.argv[1:2] == ["liste"]; metin = "" if liste else sys.stdin.read()
    try: L = hesap()
    except Exception as e:
        print(f"UYARI: @eufinans okunamadı ({str(e)[:80]}); Enes'in tweetleriyle çakışma KONTROL EDİLEMEDİ"); sys.exit(0)
    if liste:
        for x in L: print(f"  {x['z']} {'sistem' if sistemin(x['m']) else 'ENES  '} {re.sub(chr(10), ' ', x['m'])[:130]}")
        sys.exit(0)
    if os.environ.get("ENES_ONAY") == "1": print("HESAP KONTROL: ENES_ONAY"); sys.exit(0)
    for x in L:
        a = ayni(metin, x["m"])
        if not a: continue
        bizim = sistemin(x["m"])
        if bizim and os.environ.get("DEVAM") == "1": print(f"HESAP UYARI (DEVAM=1): {x['z']} sistem tweetinin devamı; aynı cümle tekrarlanmasın"); continue
        print(f"ÇAKIŞMA DUR: hesapta zaten var ({x['z']}, {'sistem' if bizim else 'büyük olasılıkla ENES attı'}, id {x['id']}); ortak {' '.join('$' + t for t in a[0])} {', '.join(a[1][:4])}. Bu konuyu bırak, sıradaki taslağa geç."); sys.exit(1)
    print("HESAP KONTROL TAMAM")
