#!/usr/bin/env python3
"""TWEET TARAFI -> PORTFÖY TARAFI İLETİ KUTUSU (Enes 15.12 02:20: 'tweet atarken öğrendiklerimiz ya da tweet atmasak bile
X taramasında çıkan şeyler portföyü ilgilendiriyorsa ona iletilecek; o tamamen kendi değerlendirecek, tweet tarafı yorum yapmayacak').

Tweet tarafı yalnız HAM bilgi iletir: ne, kim, kaynak, bağlantı. Yorum, öneri, 'ben olsam' YOK.
Kutu: portfoy/gelen/tweet_tarafi.jsonl  (aynı ref ikinci kez yazılmaz)
ÜST SINIR: günde X-TARAMA 10, TWEET 3, TWEET-ARASTIRMA 10 (en önemliler önce: portföy hissesi > rakamlı/yüksek puan > çoklu sinyal).
İlgili hisseler: portfoy/veri/ilgili_tickerlar.json (portföy + 07 izleme listesi B rakip/emsal; portföy tarafı günceller)

OTOMATİK:
  x_api/tara.py her taramanın sonunda `tara` modunu çağırır -> ilgili $TICKER geçen X gönderileri kutuya (tweet atılsın atılmasın).
  kayit.py her tweet kaydında ilgili $TICKER geçiyorsa konu + kaynak satırını kutuya yazar.
ELLE (tweet tarafı araştırmada bulduğu ham bilgi için, ör. bülten rakamı, 8-K, analist notu):
  python3 invest/portfoye_ilet.py ilet --tik ORCL,AMZN --bilgi "<ham olgu, rakamıyla>" --kaynak "<URL ya da belge>" [--cikarim "<etki yolu>"] [--soru ".."]
  (Enes 16.12 19:44) Haberdeki şirket portföyde/listede olmasa da portföyü dolaylı etkiliyorsa iletilir: --tik'e etkilenen portföy/ilgili hisseleri yaz, --cikarim'a kısa etki yolu.
PORTFÖY TARAFI:
  python3 invest/portfoye_ilet.py oku      -> okunmamışları yazar ve okundu işaretler (portfoy/gelen/.okundu)
  python3 invest/portfoye_ilet.py durum    -> okunmamış sayısı"""
import json, os, re, sys, time, hashlib, datetime as dt
sys.exit(0)   # PORTFÖY KAPATILDI (Enes 19.12.2026): hiçbir şey yazmaz, hiçbir şey iletmez

D = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(D)
KUTU = os.path.join(R, "portfoy", "gelen", "tweet_tarafi.jsonl")
OKUNDU = os.path.join(R, "portfoy", "gelen", ".okundu")
LISTE = os.path.join(R, "portfoy", "veri", "ilgili_tickerlar.json")


def ilgili():
    try:
        j = json.load(open(LISTE, encoding="utf-8"))
        return {t.upper() for grup in j.values() if isinstance(grup, list) for t in grup}
    except Exception:
        return set()


def mevcut_refler():
    try:
        return {json.loads(l).get("ref") for l in open(KUTU, encoding="utf-8") if l.strip()}
    except FileNotFoundError:
        return set()


# ÜST SINIR (Enes 15.12 02:40: 'en önemlileri at, krediyi az yiyecek sınırda tut'; en düşük paket, haftalık limit 3 gün yetmedi)
GUNLUK = {"X-TARAMA": 10, "TWEET": 3, "TWEET-ARASTIRMA": 10}   # Enes 15.12 (sonra): araştırma iletisinde günlük üst sınır 10


def bugun_sayi(tur):
    g = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).strftime("%Y-%m-%d")
    try:
        return sum(1 for l in open(KUTU, encoding="utf-8") if l.strip() and json.loads(l).get("tur") == tur and json.loads(l).get("z", "").startswith(g))
    except FileNotFoundError:
        return 0


def portfoy():
    try: return {t.upper() for t in json.load(open(LISTE, encoding="utf-8")).get("portfoy", [])}
    except Exception: return set()


def yaz(kayitlar):
    if not kayitlar: return 0
    kayitlar = [k for k in kayitlar if k["ref"] not in mevcut_refler()]
    tur = kayitlar[0]["tur"] if kayitlar else ""
    kalan = GUNLUK.get(tur, 3) - bugun_sayi(tur)
    if kalan <= 0: return 0
    kayitlar = kayitlar[:kalan]
    os.makedirs(os.path.dirname(KUTU), exist_ok=True)
    var = mevcut_refler(); n = 0
    with open(KUTU, "a", encoding="utf-8") as f:
        for k in kayitlar:
            if k["ref"] in var: continue
            k["z"] = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).strftime("%Y-%m-%d %H:%M")
            f.write(json.dumps(k, ensure_ascii=False) + "\n"); var.add(k["ref"]); n += 1
    return n


def tickerlar(metin):
    return sorted({t.upper() for t in re.findall(r"\$([A-Za-z]{1,6})\b", metin)} & ilgili())


def tara():
    try:
        T = json.load(open(os.path.join(D, "x_api", "tarama_son.json"), encoding="utf-8"))
    except Exception:
        return 0
    K = []; P = portfoy()
    for r in T:
        tk = sorted({t.lstrip("$").upper() for t in r.get("tik", [])} & ilgili())
        if not tk: continue
        # YALNIZ ÖNEMLİ: portföy hissesi ve rakamlı ya da puanı yüksek; rakip/emsal hissede yalnız rakamlı + puan >= 12 ya da 3+ hesap aynı anda
        if r.get("metin", "").startswith("[ATILDI]"): continue
        pf = bool(set(tk) & P); pu = r.get("puan", 0)
        if not ((pf and (r.get("rakam") or pu >= 10)) or (r.get("rakam") and pu >= 12) or r.get("coklu", 0) >= 3): continue
        r["_o"] = (2 if pf else 0) + pu / 10 + r.get("coklu", 0)
        K.append({"tur": "X-TARAMA", "tik": tk, "bilgi": r.get("metin", "")[:600], "kim": "@" + r.get("hesap", ""),
                  "kaynak": f"https://x.com/{r.get('hesap', '')}/status/{r.get('id', '')}", "ref": "x:" + str(r.get("id", "")), "_o": r["_o"]})
    K.sort(key=lambda k: -k.pop("_o"))
    return yaz(K)


def oku():
    try: son = int(open(OKUNDU).read().strip() or 0)
    except Exception: son = 0
    try: L = [l for l in open(KUTU, encoding="utf-8") if l.strip()]
    except FileNotFoundError: L = []
    yeni = L[son:]
    for l in yeni:
        k = json.loads(l)
        print(f"- [{k['z']}] {k['tur']} {','.join(k['tik'])} {k.get('kim', '')}: {k['bilgi'][:400]} | {k.get('kaynak', '')}" + (f"\n    TWEET TARAFI ÇIKARIMI (doğrula, karar sende): {k['cikarim']}" if k.get('cikarim') else "") + (f"\n    ARAŞTIRILACAK SORU/KUŞKU: {k['soru']}" if k.get('soru') else ""))
    if not yeni: print("İLETİ KUTUSU: yeni kayıt yok")
    os.makedirs(os.path.dirname(OKUNDU), exist_ok=True); open(OKUNDU, "w").write(str(len(L)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    if a[0] == "tara":
        print(f"portföye iletildi: {tara()} X kaydı")
    elif a[0] == "ilet":
        g = lambda k: a[a.index(k) + 1] if k in a else ""
        tk = [t.strip().lstrip("$").upper() for t in g("--tik").split(",") if t.strip()]
        bilgi = g("--bilgi")
        if re.search(r"(?i)\b(bence|ben olsam|öneri|al\b|sat\b|azalt|artır)", bilgi):
            sys.exit("İLET HATA: yalnız ham bilgi (Enes 15.12: tweet tarafı yorum yapmaz). Yorum/öneri kelimesini çıkar.")
        soru = g("--soru")   # Enes 15.12: piyasadaki kuşku / açık soru da iletilir, portföy tarafı araştırır (yorum değil, soru)
        if re.search(r"(?i)\b(bence|ben olsam|öneri|al\b|sat\b|azalt|artır)", soru):
            sys.exit("İLET HATA: --soru yalnız soru/kuşku olmalı, öneri/yorum değil.")
        kayit = {"tur": "TWEET-ARASTIRMA", "tik": tk, "bilgi": bilgi, "kim": "tweet tarafı", "kaynak": g("--kaynak"),
                 "ref": "m:" + hashlib.sha1((bilgi + soru).encode()).hexdigest()[:16]}
        if soru: kayit["soru"] = soru
        # Enes 16.12 19:44: portföyde/izleme listesinde OLMAYAN şirketin haberi de, portföyü dolaylı etkiliyorsa iletilir; çıkarım (--cikarim) kısa ve gerekçeli yazılır
        # (hangi portföy/ilgili hisseyi neden etkiler). Al/sat/ağırlık önerisi YOK; karar ve değerlendirme portföy tarafında.
        cikarim = g("--cikarim")
        if re.search(r"(?i)\b(ben olsam|öneri|al\b|sat\b|azalt|artır)", cikarim):
            sys.exit("İLET HATA: --cikarim yalnız etki yolu olmalı (hangi hisse, neden); al/sat/ağırlık önerisi yok.")
        if cikarim: kayit["cikarim"] = cikarim; kayit["ref"] = "m:" + hashlib.sha1((bilgi + soru + cikarim).encode()).hexdigest()[:16]
        n = yaz([kayit])
        print("portföye iletildi" if n else "zaten iletilmiş")
    elif a[0] == "kayit":  # kayit.py çağırır: konu + kaynak satırı
        konu, dongu = a[1], a[2] if len(a) > 2 else ""
        tk = tickerlar(konu + " " + dongu)
        if tk:
            yaz([{"tur": "TWEET", "tik": tk, "bilgi": konu[:300], "kim": "tweet tarafı (atılan tweet)", "kaynak": dongu[:600],
                  "ref": "t:" + hashlib.sha1(konu.encode()).hexdigest()[:16]}])
    elif a[0] == "oku":
        oku()
    elif a[0] == "durum":
        try: son = int(open(OKUNDU).read().strip() or 0)
        except Exception: son = 0
        try: n = sum(1 for l in open(KUTU, encoding="utf-8") if l.strip())
        except FileNotFoundError: n = 0
        print(f"ileti kutusu: {n - son} okunmamış")
