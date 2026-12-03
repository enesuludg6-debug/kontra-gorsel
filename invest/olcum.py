#!/usr/bin/env python3
"""KURAL 185 ÖLÇÜM PANOSU (03.12, Enes 'hepsini uygulayalım').
Makaledeki üç şey: doğrulama, karar, öldürme. Bu dosya üçünü sayıya çevirir.

  python3 invest/olcum.py ozet                 # tek satırlık pano (gece özeti, sabah)
  python3 invest/olcum.py geri ekle <tip> <tur> "<not>" [tarih]   # tip: sildi|duzeltti|hata|kural
  python3 invest/olcum.py geri rapor [gun=7]   # GERİ ALMA ORANI: Enes'in sildiği/düzelttiği / sistem tweeti
  python3 invest/olcum.py seri                 # seri karnesi: eşik + karar tarihi; eşik altı seriler kapanmaz, YARIM sıklığa iner (191)
  python3 invest/olcum.py seri ekle <AD> "<tur regex>" [gun=14] [esik=0.8]
  python3 invest/olcum.py stok ekle <id> <tur> <dakika> "<özet>"  # Enes onayı/elle atma bekleyen iş
  python3 invest/olcum.py stok bitti <id> [atildi|iptal]
  python3 invest/olcum.py stok                 # bekleyenler; son kullanma geçen BAYAT (atılmaz)
  python3 invest/olcum.py matris <TUR>         # risk x doğrulama kutusu -> kim karar verir
  python3 invest/olcum.py fikir                # geliştirme defteri: ölçüm tarihi geçen ölçülmemiş fikir KAPANIR
"""
import sys, os, re, json, csv, datetime as dt, statistics as st
B = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(B, "alt_veri")
GERI = os.path.join(A, "geri_alma.csv"); SERI = os.path.join(A, "seriler.json")
STOK = os.path.join(A, "stok.json"); PERF = os.path.join(B, "performans_veri.csv")
FIKIR = os.path.join(A, "gelistirme_defteri.json")
BUGUN = dt.date.today()

def _perf():
    rows = []
    with open(PERF, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            try:
                r["_t"] = dt.date.fromisoformat(r["tarih"]); r["_g"] = float(r["gorunt"]) if r.get("gorunt") not in ("", None) else None
            except Exception:
                continue
            r["_tur"] = norm(r.get("tur", ""))
            rows.append(r)
    return rows

def norm(t):
    """Tür adları dağınık (HABER*, haber, son-dakika, SONDAKIKA...). Tek sözlük."""
    t = (t or "").replace("*", "").split("|")[0].strip().upper().replace("_", "-")
    t = {"SON-DAKIKA": "SONDAKIKA", "BILANCO-RAKAM": "BILANCO", "BILANCO-DETAY": "BILANCO-ANALIZ",
         "BILANCO-DUSUNCE": "BILANCO-ANALIZ", "BILANCO-NEDEN": "BILANCO-ANALIZ", "DETAY": "BILANCO-ANALIZ",
         "BEKLENTI": "BILANCO-BEKLENTI", "GORUS": "BAGLAM-GORUS", "MAKRO-YORUM": "MAKRO"}.get(t, t)
    return t

# ---------- GERİ ALMA ----------
def geri_ekle(tip, tur, notu, tarih=None):
    yeni = not os.path.exists(GERI)
    with open(GERI, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if yeni: w.writerow(["tarih", "tip", "tur", "not"])
        w.writerow([tarih or BUGUN.isoformat(), tip, norm(tur), notu.replace(",", ";")])
    print("geri kaydı:", tip, tur)

def _geri():
    if not os.path.exists(GERI): return []
    with open(GERI, encoding="utf-8") as f: return list(csv.DictReader(f))

def geri_rapor(gun=7, sessiz=False):
    p = _perf(); g = _geri(); out = []
    for i in range(gun - 1, -1, -1):
        d = BUGUN - dt.timedelta(days=i); ds = d.isoformat()
        n = sum(1 for r in p if r["_t"] == d and r.get("kaynak") == "sistem")
        sil = sum(1 for r in g if r["tarih"] == ds and r["tip"] in ("sildi", "duzeltti", "hata"))
        kur = sum(1 for r in g if r["tarih"] == ds and r["tip"] == "kural")
        oran = (sil / n) if n else None
        out.append((ds, n, sil, kur, oran))
    if not sessiz:
        print("tarih       sistem  sildi/düzeltti  yeni-kural  oran")
        for ds, n, s, k, o in out:
            print(f"{ds}  {n:>6}  {s:>14}  {k:>10}  {'-' if o is None else f'%{o*100:.0f}'}")
    # yön: son 3 gün ortalaması önceki 4 günden yüksekse ALARM (makale: sıfır eklerken geri alma tırmanıyorsa bir basamak geri)
    def ort(xs):
        v = [x[2] + x[3] for x in xs]; return sum(v) / len(v) if v else 0
    son, once = ort(out[-3:]), ort(out[:-3])
    alarm = son > once * 1.2 and son >= 3
    if not sessiz:
        print(f"Enes düzeltme yükü (sildi+düzeltti+kural/gün): son 3 gün {son:.1f}, önceki {once:.1f} ->",
              "ALARM: hız artırma yok, önce eksik kontrolü kapıya çevir" if alarm else "normal")
    return out, son, once, alarm

# ---------- SERİLER ----------
def _seriler():
    return json.load(open(SERI, encoding="utf-8")) if os.path.exists(SERI) else []

def seri_karne(yaz=True):
    p = _perf(); S = _seriler(); sonuc = []
    for s in S:
        if s.get("durum") in ("OLDU", "KALDI", "YARIM"): continue
        bas = dt.date.fromisoformat(s["baslangic"]); bit = dt.date.fromisoformat(s["olum_tarihi"])
        pen = [r for r in p if bas <= r["_t"] <= BUGUN and r["_g"] is not None]
        hesap = [r["_g"] for r in pen if r.get("kaynak") == "sistem"]
        bu = [r["_g"] for r in pen if re.search(s["tur_regex"], r["_tur"]) or
              (s.get("konu_regex") and re.search(s["konu_regex"], (r.get("konu") or "") + " " + (r.get("duzen") or "")))]
        med_h = st.median(hesap) if hesap else None; med_s = st.median(bu) if bu else None
        oran = (med_s / med_h) if (med_h and med_s) else None
        karar = "SÜRÜYOR"
        if BUGUN >= bit:
            # KURAL 191 (Enes 03.12 16:56): seri kapanmaz, sıklığı yarıya iner
            if len(bu) < s.get("min_tweet", 4): karar = "YARIM (yeterli tweet yok)"
            elif oran is not None and oran >= s["esik"]: karar = "KALDI"
            else: karar = "YARIM"
            s["durum"] = karar.split()[0]; s["karar_tarihi"] = BUGUN.isoformat(); s["son_oran"] = oran
        sonuc.append((s["ad"], len(bu), med_s, oran, s["esik"], s["olum_tarihi"], karar))
    json.dump(S, open(SERI, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if yaz:
        print("seri            n   medyan  hesaba oran  eşik  öldürme    karar")
        for a, n, m, o, e, t, k in sonuc:
            print(f"{a:<14}{n:>3}  {('-' if m is None else int(m)):>7}  {('-' if o is None else f'{o:.2f}'):>11}  {e:.2f}  {t}  {k}")
        olen = [x[0] for x in sonuc if x[6].startswith("YARIM")]
        if olen:
            print("YARIYA İNDİR (191):", ", ".join(olen), "-> seri KAPANMAZ; görev dosyasının başına 'YARIM SIKLIK (191)' yaz, paylaşım sıklığını yarıya indir (günlük -> gün aşırı, haftada 2 -> 1, haftalık -> 2 haftada 1); Enes'e gece özetinde 1 satır.")
    return sonuc

def seri_ekle(ad, rx, gun=14, esik=0.8):
    S = _seriler(); S = [s for s in S if s["ad"] != ad]
    S.append({"ad": ad, "tur_regex": rx, "baslangic": BUGUN.isoformat(),
              "olum_tarihi": (BUGUN + dt.timedelta(days=int(gun))).isoformat(), "esik": float(esik),
              "min_tweet": 4, "durum": "SURUYOR"})
    json.dump(S, open(SERI, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("seri eklendi:", ad)

# ---------- STOK (bitmiş ama yayınlanmamış iş) ----------
def _stok():
    return json.load(open(STOK, encoding="utf-8")) if os.path.exists(STOK) else []

def stok_ekle(i, tur, dk, ozet):
    S = [s for s in _stok() if s["id"] != i]; now = dt.datetime.now()
    S.append({"id": i, "tur": norm(tur), "ozet": ozet, "eklendi": now.isoformat(timespec="minutes"),
              "son": (now + dt.timedelta(minutes=int(dk))).isoformat(timespec="minutes"), "durum": "BEKLIYOR"})
    json.dump(S, open(STOK, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("stok:", i, "son", S[-1]["son"])

def stok_bitti(i, nasil="atildi"):
    S = _stok(); now = dt.datetime.now()
    for s in S:
        if s["id"] == i:
            s["durum"] = nasil.upper(); s["bitti"] = now.isoformat(timespec="minutes")
            s["karar_dk"] = int((now - dt.datetime.fromisoformat(s["eklendi"])).total_seconds() // 60)
    json.dump(S, open(STOK, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("stok kapandı:", i, nasil)

def stok_kontrol(yaz=True):
    S = _stok(); now = dt.datetime.now(); bek, bayat = [], []
    for s in S:
        if s["durum"] != "BEKLIYOR": continue
        if now > dt.datetime.fromisoformat(s["son"]): s["durum"] = "BAYAT"; bayat.append(s)
        else: bek.append(s)
    json.dump(S, open(STOK, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    kd = [s["karar_dk"] for s in S if s.get("karar_dk") is not None]
    if yaz:
        for s in bek: print("BEKLIYOR", s["id"], s["tur"], "son", s["son"][11:], "-", s["ozet"][:60])
        for s in bayat: print("BAYAT   ", s["id"], s["tur"], "-", s["ozet"][:60], "-> ATILMAZ, Enes'e 'bayatladı, düşürdüm' 1 satır")
        print(f"karar süresi medyanı: {int(st.median(kd)) if kd else '-'} dk ({len(kd)} iş)")
    return bek, bayat, kd

# ---------- RİSK x DOĞRULAMA MATRİSİ ----------
# OTOMATIK  = düşük risk + kolay doğrulanır (veri tweeti: kaynaktan çekilen sayı + sabit görsel) -> kapı GEÇTİ = at
# KUCUK     = düşük risk + zor doğrulanır (yeni biçim/deneme) -> az sayıda at, seri kaydı aç, eşikle ölç
# KANIT     = yüksek risk + kolay doğrulanır (bilanço rakamı, rehber, analist notu) -> kapı + 2 kaynak + rehber_kontrol, sonra at
# ENES      = yüksek risk + zor doğrulanır (görüş/hüküm, TA, kişisel işlem, düzeltme, kişi/kurum iddiası) -> Enes'in zamanı
MATRIS = [
    ("ENES",     r"^(TA|TEKNIK|TA-STIL|KEYLEVELS|PORTFOY|DUZELTME|ENES-|SONUC|NEDEMISTIK)"),
    ("KANIT",    r"^(BILANCO|13F|ANALIST|REVIZYON|ICERIDEN|SONDAKIKA|HABER|K111|AKIS|SEKTOR)"),
    ("OTOMATIK", r"^(KORKU|AAII|VIX|KREDI|GENISLIK|PUTCALL|ACIGA|FED|FEDWATCH|FAIZ|OLAYLAR|VADELI|GEX|KALABALIK|VERI|TABLO|TARIHSEL)"),
]
def matris(tur):
    t = norm(tur); gor = os.environ.get("GORUS") == "1"
    for kutu, rx in MATRIS:
        if re.search(rx, t):
            if gor and kutu in ("KANIT", "OTOMATIK"): kutu = "ENES" if kutu == "KANIT" else "KANIT"  # hüküm cümlesi bir basamak yukarı
            return kutu
    return "KUCUK"

# ---------- FİKİR DEFTERİ ----------
def fikir():
    if not os.path.exists(FIKIR): print("defter yok"); return
    D = json.load(open(FIKIR, encoding="utf-8")); kap = 0; bek = 0
    for f in D:
        if f.get("durum") == "bekliyor" and f.get("olcum") and dt.date.fromisoformat(f["olcum"]) < BUGUN - dt.timedelta(days=2):
            f["durum"] = "kapandi-olculmedi"; f["sonuc"] = "185: ölçüm tarihi geçti, ölçülmedi -> varsayılan kapanış"; kap += 1
        elif f.get("durum") == "bekliyor": bek += 1
    json.dump(D, open(FIKIR, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"fikir: {kap} kapandı (ölçülmedi), {bek} bekliyor. Yeni fikir ancak ölçüt + ölçüm tarihi + eşik ile girer.")

def ozet():
    out, son, once, alarm = geri_rapor(7, sessiz=True)
    s = seri_karne(yaz=False); bek, bayat, kd = stok_kontrol(yaz=False)
    olen = [x[0] for x in s if x[6].startswith("YARIM")]
    print(f"PANO {BUGUN}: Enes düzeltme yükü {son:.1f}/gün (önce {once:.1f}){' ALARM' if alarm else ''} | "
          f"seri {len(s)} izlemede{', yarıya inen: ' + ','.join(olen) if olen else ''} | "
          f"stok {len(bek)} bekliyor, {len(bayat)} bayat | karar medyanı {int(st.median(kd)) if kd else '-'} dk")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "ozet": ozet()
    elif a[0] == "geri" and len(a) > 1 and a[1] == "ekle": geri_ekle(a[2], a[3], a[4], a[5] if len(a) > 5 else None)
    elif a[0] == "geri": geri_rapor(int(a[2]) if len(a) > 2 else 7)
    elif a[0] == "seri" and len(a) > 1 and a[1] == "ekle": seri_ekle(a[2], a[3], *(a[4:6]))
    elif a[0] == "seri": seri_karne()
    elif a[0] == "stok" and len(a) > 1 and a[1] == "ekle": stok_ekle(a[2], a[3], a[4], a[5])
    elif a[0] == "stok" and len(a) > 1 and a[1] == "bitti": stok_bitti(a[2], a[3] if len(a) > 3 else "atildi")
    elif a[0] == "stok": stok_kontrol()
    elif a[0] == "matris": print(matris(a[1]))
    elif a[0] == "fikir": fikir()
    else: print(__doc__)
