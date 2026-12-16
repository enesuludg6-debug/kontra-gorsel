#!/usr/bin/env python3
"""V5 TOPLU ÜRETİM (Enes 16.12: az kredi, günde 20 tweet). Günde 2 oturum x 10 tweet, Buffer'a zamanlı.
  printf %s '<anahtar>' | python3 v4/toplu.py tara     -> kilit + geniş tarama + bugünkü konular (tek çıktı)
  python3 v4/toplu.py hazirla <taslak.json>            -> kapı + logo + saatler; create_post listesi
  python3 v4/toplu.py kaydet <sonuc.json>              -> kayıt + asset önbelleği + push
"""
import os, re, sys, json, subprocess, datetime as dt
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TZ = dt.timezone(dt.timedelta(hours=3)); simdi = dt.datetime.now(TZ)
CACHE = os.path.join(D, "v4", "logo_asset.json")
HAZIR = os.path.join(D, "alt_veri", "toplu_hazir.json")

def oku(p, v):
    try: return json.load(open(p, encoding="utf-8"))
    except Exception: return v

def sh(args, **kw):
    return subprocess.run(args, cwd=D, capture_output=True, text=True, timeout=300, **kw)

def dongu():
    return open(os.path.join(D, "DONGU.md"), encoding="utf-8").read().splitlines()

def tara():
    k = "" if sys.stdin.isatty() else sys.stdin.read().strip()
    if len(k) >= 16:
        p = os.path.expanduser("~/.gizli/twitterapi_key"); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(k); os.chmod(p, 0o600)
    ak = open(os.path.join(D, "AKTIF_HESAP.md"), encoding="utf-8").read()
    ben = os.environ.get("CLAUDE_CODE_ACCOUNT_UUID", ""); m = re.search(r"^HESAP_ID: *(\S+)", ak, re.M)
    if m and ben and m.group(1) != ben:
        print("DUR: aktif hesap başka. Hiçbir şey yapma."); return
    saat = "12" if simdi.hour < 14 else "7"
    r = sh(["python3", "x_api/tara.py", saat], env=dict(os.environ, ZORLA="1"))
    R = oku(os.path.join(D, "x_api", "tarama_son.json"), [])
    if r.returncode or not R: print("TARAMA HATA:", (r.stdout + r.stderr)[-400:])
    R = [x for x in R if not x["metin"].startswith("[ATILDI]")][:30]
    print(f"== ADAYLAR ({len(R)}, son {saat} saat) ==")
    for x in R:
        print(f"{x['id']} {x['hesap']} {x['yas_s']}s {','.join(x['tik'])} | {x['metin'][:330].strip()}".replace("\n", " "))
    g = simdi.strftime("%d.%m")
    print("\n== BUGÜN ATILAN (tekrar etme) ==")
    for l in [l for l in dongu()[-150:] if (l.startswith(f"- {g}") or f"({g})" in l) and "Buffer" in l]:
        print("  " + l[:170])

def saatler(n):
    bas = simdi + dt.timedelta(minutes=3)
    bit = simdi.replace(hour=16 if simdi.hour < 16 else 23, minute=50, second=0, microsecond=0)
    if bit <= bas: return []
    ara = max(dt.timedelta(minutes=12), (bit - bas) / max(n - 1, 1))
    return [t for t in (bas + ara * i for i in range(n)) if t <= bit + dt.timedelta(minutes=1)]

def hazirla(yol):
    T = json.load(open(yol, encoding="utf-8")); cache = oku(CACHE, {}); gecen = []
    kuru = os.environ.get("KURU")
    for i, t in enumerate(T):
        if len(gecen) >= 10: break
        env = dict(os.environ, SAGLAMA=t.get("saglama", ""))
        r = sh(["python3", "v4/kapi.py", t.get("tur", "VIRAL")], input=t["metin"], env=env)
        if r.returncode:
            print(f"DUR #{i}:", " | ".join(l.strip() for l in r.stdout.splitlines() if "DUR  " in l)[:300]); continue
        gecen.append(t)
    z = saatler(len(gecen)); liste = []
    for t, s in zip(gecen, z):
        tik = (t.get("tik") or "").lstrip("$").upper(); x = {"metin": t["metin"], "tur": t.get("tur", "VIRAL"), "tik": tik,
             "dueAt": s.strftime("%Y-%m-%dT%H:%M:00+03:00"), "retweet": t.get("retweet", ""), "asset": "", "dosya": "yok"}
        if not x["retweet"] and tik:
            x["asset"] = cache.get(tik, "")
            x["dosya"] = f"g/v5_{tik}.jpg"
            if not x["asset"] and not kuru:
                if not os.path.exists(os.path.join(D, x["dosya"])):
                    sys.path.insert(0, D); import kart6; kart6.logo_tek(tik, os.path.join(D, x["dosya"]))
                y = sh(["bash", "yayinla_gorsel.sh", x["dosya"]], env=dict(os.environ, GORSEL_TUR="LOGO"))
                m = re.search(r"OK (\S+)", y.stdout)
                if not m: print("GÖRSEL HATA", tik, y.stdout[-150:]); continue
                x["url"] = m.group(1)
        if not x["retweet"] and not tik: print("ATLANDI (ne alıntı ne logo):", x["metin"][:50]); continue
        liste.append(x)
    json.dump(liste, open(HAZIR, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"\n== HAZIR {len(liste)} ==")
    for n, x in enumerate(liste):
        ek = f"retweet={x['retweet']}" if x["retweet"] else (f"asset={x['asset']}" if x["asset"] else f"yükle={x.get('url')}")
        print(f"#{n} {x['dueAt']} {x['tik']} {ek}")

def kaydet(yol):
    s = json.load(open(yol, encoding="utf-8")); L = oku(HAZIR, []); cache = oku(CACHE, {})
    cache.update(s.get("asset", {})); json.dump(cache, open(CACHE, "w"))
    n = 0
    for i, bid in s.get("post", {}).items():
        x = L[int(i)]
        r = sh(["python3", "kayit.py", "--saat", x["dueAt"][11:16], "--tur", x["tur"], "--konu", x["metin"][:60],
                "--duzen", "alinti" if x["retweet"] else "logo", "--buffer", bid, "--dosya", x["dosya"], "--dongu", "V5 toplu; zamanlı"])
        if r.returncode: print("KAYIT HATA", i, (r.stdout + r.stderr)[-150:])
        else: n += 1
    r = sh(["python3", "v4/nabiz.py", "bitir", f"V5 toplu: {n} tweet zamanlandı"])
    print(n, "kayıt |", r.stdout.strip()[-60:])

if __name__ == "__main__":
    k = sys.argv[1] if len(sys.argv) > 1 else ""
    if k == "tara": tara()
    elif k == "hazirla": hazirla(sys.argv[2])
    elif k == "kaydet": kaydet(sys.argv[2])
    else: print(__doc__)
