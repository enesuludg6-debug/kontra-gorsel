#!/usr/bin/env python3
"""GÜNLÜK PLAN + KÜTÜPHANE + KİTLE ARAŞTIRMASI (Enes 16.12 'kur'; ajansız, tek oturum).
  python3 v4/plan.py girdi             -> plan için kısa girdi: tutan tweetler, kullanılmayan fikirler, okur soruları, bugünün serileri
  python3 v4/plan.py yaz <plan.json>   -> 5-6 konuyu denetler, v4/plan.json'a yazar
  python3 v4/plan.py goster            -> bugünün bekleyen konuları (toplu.py tara gösterir)
  python3 v4/plan.py kitle             -> (pazar) X'te Türkçe finans yorumlarından soruları toplar (en çok ~6.000 kredi)
  python3 v4/plan.py kitle_yaz <json>  -> en çok 10 ortak soruyu kütüphaneye ekler
  python3 v4/plan.py push "<mesaj>"    -> commit + push
Kütüphane: v4/kutuphane.json (fikir_havuzu.md'den kendiliğinden beslenir; durum yeni|kullanildi|elendi)."""
import datetime as dt, hashlib, json, os, re, sys, statistics as st
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = os.path.join(D, "v4"); sys.path.insert(0, D)
TZ = dt.timezone(dt.timedelta(hours=3)); simdi = dt.datetime.now(TZ); BUGUN = simdi.strftime("%Y-%m-%d")
PLAN, KUT, HAM = (os.path.join(V, x) for x in ("plan.json", "kutuphane.json", "kitle_ham.json"))
ZORUNLU = ("konu", "tik", "aci", "rakam", "kaynak", "kaynak_tarih", "tur")

def oku(p, v):
    try: return json.load(open(p, encoding="utf-8"))
    except Exception: return v
def yazj(p, x): json.dump(x, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
def kimlik(m): return hashlib.sha1(re.sub(r"\W+", "", m.lower())[:120].encode()).hexdigest()[:8]

def kutuphane():
    """fikir_havuzu.md'deki kullanılmamış fikirleri kütüphaneye ekler; eski durumları korur."""
    K = oku(KUT, []); var = {x["id"] for x in K}
    for l in open(os.path.join(D, "fikir_havuzu.md"), encoding="utf-8"):
        m = re.match(r"- (\d\d)\.(\d\d)(?: \d\d:\d\d)? \|(.+)", l)
        if not m or re.search(r"kullanıldı|elendi|atlandı|görüşüne ters|erişilemedi|bakılmadı", l, re.I): continue
        i = kimlik(m.group(3))
        if i in var: continue
        g, a = int(m.group(1)), int(m.group(2)); y = simdi.year - (1 if a > simdi.month else 0)
        K.append({"id": i, "tur": "fikir", "tarih": f"{y}-{a:02d}-{g:02d}", "metin": m.group(3).strip()[:700], "durum": "yeni"}); var.add(i)
    yazj(KUT, K); return K

def yas(x): return (simdi.date() - dt.date.fromisoformat(x["tarih"])).days

def tutan(n=8, gun=30):
    T = []
    for l in open(os.path.join(D, "alt_veri", "tweet_ogren.jsonl"), encoding="utf-8"):
        try: t = json.loads(l); z = dt.datetime.strptime(t["tarih"], "%a %b %d %H:%M:%S %z %Y")
        except Exception: continue
        if 1 <= (simdi - z).total_seconds() / 86400 <= gun and (t.get("gor") or 0) > 0: T.append((t["gor"], t.get("yer_imi") or 0, t.get("yanit") or 0, z, t["metin"]))
    T.sort(key=lambda x: -x[0]); return T[:n], (st.median(x[0] for x in T) if T else 0), len(T)

def seriler():
    g = simdi.weekday(); out = []
    for ad, x in (oku(os.path.join(D, "takvim.json"), {}).get("isler") or {}).items():
        k = str(x.get("kural", "")).split(); ne = str(x.get("ne", ""))
        if not k or re.search(r"pencere dışı|taslak|rapor|ölçüm|karne|yenileme", ne[:160], re.I): continue
        if k[0] == "gunluk" or (k[0] == "haftaici" and g < 5) or (k[0] == "haftalik" and len(k) > 1 and k[1] == str(g)) or (k[0] == "tek" and str(x.get("sonraki", "")).startswith(BUGUN)):
            if ad.startswith(("seri_", "uzun", "yarin", "tahmin", "iv_", "oi_", "sektor", "bahis", "mevsim")) or k[0] == "tek": out.append(f"{ad}: {ne[:150]}")
    return out

def girdi():
    K = kutuphane(); T, med, n = tutan()
    print(f"== {BUGUN} PLAN GİRDİSİ ==\n\n== TUTAN TWEETLER (30 gün, {n} tweet, ortanca izlenme {med:.0f}) ==")
    for v, b, y, z, m in T: print(f"  {v} izl, {b} yer imi, {y} yanıt | {z.astimezone(TZ):%d.%m} | {' '.join(m.split())[:170]}")
    F = sorted([x for x in K if x["durum"] == "yeni" and x["tur"] == "fikir" and yas(x) <= 30], key=yas)
    print(f"\n== KULLANILMAYAN FİKİRLER ({len(F)}; rakamı bugün yeniden teyit et) ==")
    for x in F[:12]: print(f"  [{x['id']}] {yas(x)} gün | {x['metin'][:420]}")
    S = [x for x in K if x["durum"] == "yeni" and x["tur"] == "soru"]
    print(f"\n== OKUR SORULARI ({len(S)}) ==")
    for x in S[:12]: print(f"  [{x['id']}] {x['metin'][:200]}")
    print("\n== BUGÜNÜN SERİLERİ (isteğe bağlı) ==")
    for s in seriler(): print("  " + s)
    import subprocess
    print("\n== HESAPTA YAYINDA, son 24 saat (bu konular plana GİRMEZ) ==\n" + subprocess.run(["python3", "hesap_kontrol.py", "liste"], cwd=D, capture_output=True, text=True).stdout.rstrip())

def yaz(yol):
    import hesap_kontrol as h
    L = json.load(open(yol, encoding="utf-8")); K = kutuphane(); kid = {x["id"] for x in K}; hata = []; P = []
    try: canli = h.hesap()
    except Exception: canli = []; print("UYARI: hesap okunamadı, çakışma denetlenmedi")
    if not 3 <= len(L) <= 6: hata.append(f"konu sayısı {len(L)}; 3-6 olmalı (hedef 5-6)")
    for i, x in enumerate(L, 1):
        e = [a for a in ZORUNLU if not str(x.get(a, "")).strip()]
        if e: hata.append(f"#{i} eksik alan: {', '.join(e)}"); continue
        if not re.search(r"\d", x["rakam"]): hata.append(f"#{i} 'rakam' alanında rakam yok")
        try:
            g = (simdi.date() - dt.date.fromisoformat(x["kaynak_tarih"])).days
            if g < 0 or g > 45: hata.append(f"#{i} kaynak tarihi uygun değil ({x['kaynak_tarih']})")
        except ValueError: hata.append(f"#{i} kaynak_tarih YYYY-AA-GG olmalı")
        if x.get("kut") and x["kut"] not in kid: hata.append(f"#{i} kütüphane kimliği yok: {x['kut']}")
        tam = f"${x['tik'].lstrip('$')} {x['konu']} {x['aci']} {x['rakam']}"
        for c in canli:
            if h.ayni(tam, c["m"]): hata.append(f"#{i} hesapta yayında ({c['z']}): {c['m'][:60]}"); break
        for q in P:
            if h.ayni(tam, q["_t"]): hata.append(f"#{i}, #{q['no']} ile aynı konu"); break
        P.append({"no": i, **{a: str(x[a]).strip() for a in ZORUNLU}, "kut": x.get("kut", ""), "durum": "bekliyor", "_t": tam})
    if hata: print("PLAN YAZILMADI:\n  " + "\n  ".join(hata)); sys.exit(1)
    for q in P: q.pop("_t")
    yazj(PLAN, {"gun": BUGUN, "isler": P}); print(f"PLAN YAZILDI: {BUGUN}, {len(P)} konu"); goster()

def bekleyen():
    p = oku(PLAN, {}); return [x for x in p.get("isler", []) if x["durum"] == "bekliyor"] if p.get("gun") == BUGUN else []

def goster():
    B = bekleyen()
    print(f"== GÜNÜN PLANI == {len(B)} konu bekliyor" + ("" if B else " (bugün plan yok ya da bitti; yalnız adaylardan yaz)"))
    for x in B: print(f"  PLAN {x['no']} ${x['tik'].lstrip('$')} {x['tur']} | {x['konu']} | AÇI: {x['aci']} | RAKAM: {x['rakam']} | {x['kaynak']} {x['kaynak_tarih']}")

def kullan(no, bid=""):
    p = oku(PLAN, {}); K = oku(KUT, [])
    for x in p.get("isler", []):
        if str(x["no"]) == str(no) and p.get("gun") == BUGUN:
            x["durum"] = "kullanildi"; x["buffer"] = bid
            for k in K:
                if x.get("kut") and k["id"] == x["kut"]: k["durum"] = "kullanildi"; k["kullanildi"] = BUGUN
            yazj(PLAN, p); yazj(KUT, K); return True
    return False

def kitle():
    sys.path.insert(0, os.path.join(D, "x_api")); import xapi, time
    s = int(time.time() - 7 * 86400); U = oku(os.path.join(D, "x_api", "tr_finans.json"), [])
    Q = [f"(to:eufinans OR @eufinans) -from:eufinans since_time:{s}"]
    g = []
    for u in U:
        if len(" OR ".join(g + [f"to:{u}"])) > 380: Q.append(f"({' OR '.join(g)}) lang:tr since_time:{s}"); g = []
        g.append(f"to:{u}")
    if g: Q.append(f"({' OR '.join(g)}) lang:tr since_time:{s}")
    # ABD hisselerini konuşan Türkçe yorumlar: soru kelimesiyle (en verimli kaynak)
    SORU = "(hocam OR mı OR mi OR neden OR nasıl OR sizce OR ne zaman OR alınır)"
    Q = Q[:5] + [f"({tk}) {SORU} lang:tr since_time:{s}" for tk in ("$NVDA OR $MU OR $SNDK OR $AMD OR $AVGO", "$TSLA OR $AMZN OR $GOOGL OR $META OR $AAPL OR $MSFT",
         "$PLTR OR $RKLB OR $ORCL OR $NBIS OR $CRWV OR $HOOD", "Nasdaq OR NVIDIA OR Micron OR Tesla", "\"ABD borsası\" OR \"Amerikan borsası\" OR \"ABD hisseleri\" OR VOO OR QQQ", "Fed OR resesyon OR \"faiz artışı\"")]
    R = {}; KONU = r"\$[A-Z]{1,5}\b|nasdaq|abd|amerika|fed\b|faiz|hisse|bilan[cç]o|opsiyon|çip|bellek|nvidia|apple|tesla|google|amazon|micron|f/k|portföy|temettü|etf|borsa|dolar|piyasa|endeks|yatırım"
    cagri = 0
    for q in Q:
        sayfa = [("Top", ""), ("Latest", "")] if "to:eufinans" not in q else [("Latest", "")]
        tw = []
        for tip, cur in sayfa:
            if cagri >= 20: break   # kredi sınırı: en çok ~6.000
            cagri += 1
            try: tw += xapi.get("/twitter/tweet/advanced_search", query=q, queryType=tip).get("tweets") or []
            except Exception as e: print("HATA", str(e)[:80])
        for t in tw:
            m = re.sub(r"https?://\S+|@\w+", "", t.get("text", "")); m = " ".join(m.split())
            if not ("eufinans" in q or re.search(KONU, m, re.I)): continue
            if 12 <= len(m) <= 300 and ("?" in m or re.search(r"\b(mı|mi|mu|mü|neden|nasıl|hangi|kaç|ne zaman)\b", m, re.I)):
                R[kimlik(m)] = {"m": m, "begeni": t.get("likeCount") or 0, "bize": "eufinans" in q}
    L = sorted(R.values(), key=lambda x: (not x["bize"], -x["begeni"])); yazj(HAM, L)
    print(f"== KİTLE: {len(L)} soru ({sum(x['bize'] for x in L)} tanesi bize) ==")
    for x in L[:70]: print(f"  {'BİZE ' if x['bize'] else ''}{x['begeni']}♥ {x['m'][:170]}")

def kitle_yaz(yol):
    L = json.load(open(yol, encoding="utf-8"))[:10]; K = kutuphane(); var = {x["id"] for x in K}; n = 0
    for x in K:
        if x["tur"] == "soru" and x["durum"] == "yeni" and yas(x) > 28: x["durum"] = "elendi"
    for x in L:
        m = f"{x['soru'].strip()} (benzer {int(x.get('kac', 1))} yorum; {x.get('tik', '')})"; i = kimlik(x["soru"])
        if i not in var: K.append({"id": i, "tur": "soru", "tarih": BUGUN, "metin": m, "durum": "yeni"}); var.add(i); n += 1
    yazj(KUT, K); print(f"{n} soru eklendi")

if __name__ == "__main__":
    a = sys.argv[1:] or [""]
    if a[0] == "girdi": girdi()
    elif a[0] == "yaz": yaz(a[1])
    elif a[0] == "goster": goster()
    elif a[0] == "kullan": print("işaretlendi" if kullan(a[1], *a[2:3]) else "bulunamadı")
    elif a[0] == "kitle": kitle()
    elif a[0] == "kitle_yaz": kitle_yaz(a[1])
    elif a[0] == "push":
        import subprocess; R = os.path.dirname(D)
        subprocess.run(["git", "add", "invest"], cwd=R); subprocess.run(["git", "commit", "-qm", a[1] if len(a) > 1 else "İçerik planı"], cwd=R)
        for _ in range(2):
            subprocess.run(["git", "pull", "-q", "--rebase", "--autostash", "origin", "main"], cwd=R)
            if subprocess.run(["git", "push", "-q", "origin", "HEAD:main"], cwd=R).returncode == 0: print("push tamam"); break
        else: print("PUSH HATA"); sys.exit(1)
    else: print(__doc__)
