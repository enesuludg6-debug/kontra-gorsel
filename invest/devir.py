#!/usr/bin/env python3
"""DEVİR ARACI (Enes 30.11 22:18 onayı: hiçbir görev kaybolmasın).
  python3 invest/devir.py kaydet "<ad>" "<at>" "<mesaj>"   -> her send_later'dan SONRA: işi tam mesajıyla alt_veri/zamanli_isler.json'a yaz
  python3 invest/devir.py hazirla <YENI_ETIKET> [--kilit]  -> kurulacak HER şeyin listesi (alt_veri/devir_listesi.json): 33+ sabit zincir,
                                                             bekleyen tek seferlik işler (etiket değiştirilmiş tam mesajla), tur zinciri. --kilit AKTIF_HESAP'ı da çevirir.
  python3 invest/devir.py dogrula < list_triggers.json     -> beklenen her iş kurulu mu, etiketi doğru mu; eksik/yanlış listesi
  python3 invest/devir.py eski < list_triggers.json        -> eski etiketli, hâlâ etkin görevler (devre dışı bırakılacak)
Hız sınırı: send_later ~10 kurulumdan sonra 30-45 sn bekletir; liste 10'luk gruplar halinde verilir."""
import json, os, re, sys, datetime as dt
from zoneinfo import ZoneInfo
D = os.path.dirname(os.path.abspath(__file__)); TZ = ZoneInfo("Europe/Istanbul")
Z = os.path.join(D, "alt_veri", "zamanli_isler.json"); L = os.path.join(D, "alt_veri", "devir_listesi.json")
sys.path.insert(0, D)
def aktif(): return re.search(r"^AKTIF: *(\S+)", open(os.path.join(D, "AKTIF_HESAP.md")).read(), re.M).group(1)
def yukle(p): return json.load(open(p)) if os.path.exists(p) else []
def kaydet(p, v): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(v, open(p, "w"), ensure_ascii=False, indent=1)
def zaman(at):
    m = re.match(r"(\d{4}-\d\d-\d\dT\d\d:\d\d)", at); return dt.datetime.fromisoformat(m.group(1)).replace(tzinfo=TZ)
a = sys.argv[1:]
if not a: print(__doc__); sys.exit()
if a[0] == "kaydet":
    v = [x for x in yukle(Z) if not (x["ad"] == a[1] and x["at"] == a[2])]
    v.append({"ad": a[1], "at": a[2], "mesaj": a[3]}); kaydet(Z, v); print("kaydedildi:", a[1], a[2])
elif a[0] == "hazirla":
    E = a[1]; eski = aktif()
    if "--kilit" in a:
        p = os.path.join(D, "AKTIF_HESAP.md"); s = open(p).read()
        s = re.sub(r"^AKTIF: *\S+", f"AKTIF: {E}", s, count=1, flags=re.M)
        s += f"- {dt.datetime.now(TZ):%d.%m.%Y %H:%M} {E} devraldı (devir.py).\n"; open(p, "w").write(s)
    import sonraki
    out = []
    for k in sonraki.G:
        t = sonraki.sonraki(k); out.append({"ad": sonraki.G[k][0], "at": t.strftime("%Y-%m-%dT%H:%M:00") + "[Europe/Istanbul]", "mesaj": sonraki.mesaj(k, E), "tur": "zincir"})
    simdi = dt.datetime.now(TZ)
    for x in yukle(Z):
        if zaman(x["at"]) > simdi and x["ad"] not in {o["ad"] for o in out}:
            m = re.sub(rf"HESAP={re.escape(eski)}\.", f"HESAP={E}.", x["mesaj"]).replace(f"AKTIF: {eski} değilse", f"AKTIF: {E} değilse")
            out.append({"ad": x["ad"], "at": x["at"], "mesaj": m, "tur": "is"})
    t = simdi + dt.timedelta(minutes=10)
    if not (t.hour >= 11 or t.hour < 2): t = t.replace(hour=11, minute=5) + (dt.timedelta(days=1) if t.hour >= 2 and t.hour < 11 and False else dt.timedelta(0))
    tid = f"TUR-{t:%d%m}-{t:%H%M}"
    out.append({"ad": "Otomatik paylaşım turu", "at": t.strftime("%Y-%m-%dT%H:%M:00") + "[Europe/Istanbul]", "tur": "tur",
                "mesaj": f"HESAP={E}. Önce invest/AKTIF_HESAP.md oku; AKTIF: {E} değilse hiçbir şey yapma (tweet ve push yok) ve bu görevi kapat. OTOMATİK PAYLAŞIM TURU ({tid}). git pull, sonra invest/gorevler/tur_kisa.md dosyasını oku ve uygula (ayrıntı gorevler/tur.md); durum `python3 invest/durum.py`. Not: hesap devri sonrası ilk tur. Bütün mesajlar bu sohbete (SendUserMessage / SendUserFile)."})
    kaydet(L, out)
    print(f"DEVİR {eski} -> {E}: {len(out)} kurulum ({sum(o['tur']=='zincir' for o in out)} zincir, {sum(o['tur']=='is' for o in out)} iş, 1 tur). Liste: {L}")
    for i, o in enumerate(out):
        if i and i % 10 == 0: print("  -- 40 sn bekle (hız sınırı) --")
        print(f"  {i+1:2}. {o['at'][:16]}  {o['ad']}")
elif a[0] in ("dogrula", "eski"):
    T = json.load(sys.stdin); T = T.get("data", T) if isinstance(T, dict) else T
    E = aktif(); ak = [t for t in T if t.get("enabled")]
    pr = lambda t: (t.get("derived_state") or {}).get("prompt", "")
    if a[0] == "eski":
        e = [t for t in ak if re.match(r"HESAP=(\S+)\.", pr(t)) and not pr(t).startswith(f"HESAP={E}.")]
        print(f"ESKİ ETİKETLİ ETKİN GÖREV: {len(e)}"); [print(f"  {t['id']}  {t['name']}  ({pr(t)[:10]})") for t in e]; sys.exit()
    import sonraki
    beklenen = [sonraki.G[k][0] for k in sonraki.G] + ["Otomatik paylaşım turu"]
    simdi = dt.datetime.now(TZ)
    beklenen += [x["ad"] for x in yukle(Z) if zaman(x["at"]) > simdi]
    eksik = [b for b in dict.fromkeys(beklenen) if not any(t["name"] == b and pr(t).startswith(f"HESAP={E}.") for t in ak)]
    yanlis = [t["name"] for t in ak if t["name"] in beklenen and not pr(t).startswith(f"HESAP={E}.") and re.match(r"HESAP=", pr(t))]
    print(f"DEVİR DOĞRULAMA (AKTIF {E}): beklenen {len(set(beklenen))}, eksik {len(eksik)}, eski etiketli {len(yanlis)}")
    for b in eksik: print("  EKSİK:", b)
    for b in yanlis: print("  ESKİ ETİKET (yeni etiketli kopyası yoksa eksik sayılır):", b)
    print("DEVİR TAMAM" if not eksik else "DEVİR EKSİK -> eksikleri devir_listesi.json'dan kur")
