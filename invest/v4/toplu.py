#!/usr/bin/env python3
"""V5 HAFİF NABIZ (Enes 16.12: az kredi, günde 20 tweet). Günde 10 nabız x 2 tweet.
  printf %s '<anahtar>' | python3 v4/toplu.py tara     -> kilit + geniş tarama + bugünkü konular (tek çıktı)
  python3 v4/toplu.py hazirla <taslak.json>            -> kapı + logo + saatler; create_post listesi
  python3 v4/toplu.py kaydet <sonuc.json>              -> kayıt + asset önbelleği + push
"""
import os, re, sys, json, subprocess, datetime as dt
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TZ = dt.timezone(dt.timedelta(hours=3)); simdi = dt.datetime.now(TZ)
CACHE = os.path.join(D, "v4", "logo_asset.json")
HAZIR = os.path.join(D, "alt_veri", "toplu_hazir.json")
DENEY = os.path.join(D, "v4", "kaydet_deney.jsonl")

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
    saat = "12" if simdi.hour == 10 else "2"
    r = sh(["python3", "x_api/tara.py", saat], env=dict(os.environ, ZORLA="1"))
    R = oku(os.path.join(D, "x_api", "tarama_son.json"), [])
    if r.returncode or not R:
        # 19.12: X veri servisi (twitterapi.io) kalıcı kapandı (HTTP 410); eski önbellekle tweet atılmaz.
        json.dump([], open(os.path.join(D, "alt_veri", "ortak_son.json"), "w"))
        print("TARAMA HATA:", (r.stdout + r.stderr)[-200:])
        print("DUR: X verisi alınamadı (servis kapalı ya da meşgul olabilir, HTTP 410/429). Eski önbellekten tweet ATMA; bu nabızı bitir ve Enes'e tek satır bildir.")
        return
    R = [x for x in R if not x["metin"].startswith("[ATILDI]")]
    # Enes 19.12 KURAL 221: yalnız takipçiye göre çok etkileşim alan konular atılır (+ portföyden gelen ileti). Genel aday listesi kaldırıldı.
    E = sorted([x for x in R if x.get("etk_oran") and x["yas_s"] >= 0.2], key=lambda x: -x.get("ortak", 0))[:15]
    json.dump([x["id"] for x in E], open(os.path.join(D, "alt_veri", "ortak_son.json"), "w"))
    print(f"== ORTAK SIRA (kural 221, TEK KAYNAK): ortak = kaynakta 1000 takipçi başına etkileşim x bizim sayfada konunun çarpanı; ilk {len(E)} ==")
    print("(boşsa takipçi verisi gelmedi: tweet ATMA, sayı uydurma)" if not E else "")
    for x in E:
        print(f"{x['id']} {x['hesap']} {x['yas_s']}s ortak {x.get('ortak')} (kaynak oran {x['etk_oran']}, bizde x{x.get('agirlik')}) {','.join(x['tik'])} | {x['metin'][:330].strip()}".replace("\n", " "))
    pg = os.path.join(os.path.dirname(D), "portfoy", "gelen", "portfoy_tarafi.jsonl")
    if os.path.exists(pg):
        L = [l for l in open(pg, encoding="utf-8").read().splitlines() if l.strip() and '"atildi": true' not in l][-5:]
        if L:
            print("\n== PORTFÖYDEN GELEN İLETİ (atılabilir; taslakta \"portfoy\": true, kaynak yerine) ==")
            for l in L: print("  " + l[:400])
    g = simdi.strftime("%d.%m")
    n = alinti_say(g)
    print(f"\nBUGÜN ALINTI: {n} (günde en az 1, en fazla {ALINTI_GUNLUK}). " + ("İlk taslağı ALINTI yap (retweet = aday id)." if n == 0 else
          "Alıntı hakkı doldu, retweet boş." if n >= ALINTI_GUNLUK else "Alıntı isteğe bağlı."))
    print("\n== BUGÜN ATILAN (tekrar etme) ==")
    for l in [l for l in dongu()[-150:] if (l.startswith(f"- {g}") or f"({g})" in l) and "Buffer" in l]:
        print("  " + l[:170])

    print("\n== @eufinans HESABINDA YAYINDA, son 24 saat (ENES = elle attığı; bu konulara taslak YAZMA) ==")
    print(sh(["python3", "hesap_kontrol.py", "liste"]).stdout.rstrip())

ALINTI_GUNLUK = 3   # Enes 16.12: günde en fazla 3 alıntı tweeti

def alinti_say(gun):
    """DONGU.md'ye göre o gün (GG.AA) atılan/zamanlanan alıntı sayısı."""
    return sum(1 for l in dongu() if f"({gun})" in l and "(alinti)" in l and "Buffer" in l)

def saatler(n):
    """Enes 19.12: hep :10 olmasın; ilk tweet 3-40 dk sonra, sonrakiler 15-55 dk arayla, saniye de rastgele."""
    import random
    t = simdi + dt.timedelta(minutes=random.randint(3, 40), seconds=random.randint(0, 59))
    out = [t]
    for _ in range(n - 1):
        t = t + dt.timedelta(minutes=random.randint(15, 55), seconds=random.randint(0, 59))
        out.append(t)
    return out

def hazirla(yol):
    T = json.load(open(yol, encoding="utf-8")); cache = oku(CACHE, {}); gecen = []
    kuru = os.environ.get("KURU")
    for i, t in enumerate(T):
        if len(gecen) >= 2: break
        sys.path.insert(0, D); import hesap_kontrol
        ok_ids = oku(os.path.join(D, "alt_veri", "ortak_son.json"), [])
        if not (str(t.get("kaynak", "")) in ok_ids or t.get("portfoy")): print(f"DUR #{i}: KURAL 221: taslak ORTAK SIRA'daki bir adaydan ('kaynak': <aday id>) ya da portföy iletisinden ('portfoy': true) gelmiyor"); continue
        if any(hesap_kontrol.ayni(t["metin"], g["metin"]) for g in gecen): print(f"DUR #{i}: aynı nabızdaki öbür taslakla aynı konu"); continue
        env = dict(os.environ, SAGLAMA=t.get("saglama", ""))
        r = sh(["python3", "v4/kapi.py", t.get("tur", "VIRAL")], input=t["metin"], env=env)
        if r.returncode:
            print(f"DUR #{i}:", " | ".join(l.strip() for l in r.stdout.splitlines() if "DUR  " in l)[:300]); continue
        gecen.append(t)
    z = saatler(len(gecen)); liste = []; yeni = {}
    for t, s in zip(gecen, z):
        gun = s.strftime("%d.%m")
        if t.get("retweet"):
            # günlük sınır ve nabız başına 1; fazlası logolu tweete döner
            if yeni.get("nabiz", 0) >= 1 or alinti_say(gun) + yeni.get(gun, 0) >= ALINTI_GUNLUK:
                t = dict(t, retweet="")
                print("ALINTI SINIRI: logoya çevrildi:", t["metin"][:50])
            else:
                yeni["nabiz"] = 1; yeni[gun] = yeni.get(gun, 0) + 1
        tik = (t.get("tik") or "").lstrip("$").upper(); x = {"metin": t["metin"], "tur": t.get("tur", "VIRAL"), "tik": tik,
             "dueAt": s.strftime("%Y-%m-%dT%H:%M:%S+03:00"), "retweet": t.get("retweet", ""), "asset": "", "dosya": "yok", "kaydet": bool(t.get("kaydet")), "plan": t.get("plan", "")}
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
                "--duzen", "alinti" if x["retweet"] else "logo", "--buffer", bid, "--dosya", x["dosya"], "--dongu", "V5 nabız; zamanlı"])
        if r.returncode: print("KAYIT HATA", i, (r.stdout + r.stderr)[-150:])
        else:
            n += 1
            if x.get("plan"): sh(["python3", "v4/plan.py", "kullan", str(x["plan"]), bid])
            if x.get("kaydet"):
                open(DENEY, "a", encoding="utf-8").write(json.dumps({"gun": x["dueAt"][8:10] + "." + x["dueAt"][5:7], "buffer": bid, "metin": x["metin"]}, ensure_ascii=False) + "\n")
    r = sh(["python3", "v4/nabiz.py", "bitir", f"V5 nabız: {n} tweet zamanlandı"])
    print(n, "kayıt |", r.stdout.strip()[-60:])

if __name__ == "__main__":
    k = sys.argv[1] if len(sys.argv) > 1 else ""
    if k == "tara": tara()
    elif k == "hazirla": hazirla(sys.argv[2])
    elif k == "kaydet": kaydet(sys.argv[2])
    else: print(__doc__)
