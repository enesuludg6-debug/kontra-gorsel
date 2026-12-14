#!/usr/bin/env python3
"""TWEET TARAFI -> PORTFÖY TARAFI İLETİ KUTUSU (Enes 15.12 02:20: 'tweet atarken öğrendiklerimiz ya da tweet atmasak bile
X taramasında çıkan şeyler portföyü ilgilendiriyorsa ona iletilecek; o tamamen kendi değerlendirecek, tweet tarafı yorum yapmayacak').

Tweet tarafı yalnız HAM bilgi iletir: ne, kim, kaynak, bağlantı. Yorum, öneri, 'ben olsam' YOK.
Kutu: portfoy/gelen/tweet_tarafi.jsonl  (aynı ref ikinci kez yazılmaz)
İlgili hisseler: portfoy/veri/ilgili_tickerlar.json (portföy + 07 izleme listesi B rakip/emsal; portföy tarafı günceller)

OTOMATİK:
  x_api/tara.py her taramanın sonunda `tara` modunu çağırır -> ilgili $TICKER geçen X gönderileri kutuya (tweet atılsın atılmasın).
  kayit.py her tweet kaydında ilgili $TICKER geçiyorsa konu + kaynak satırını kutuya yazar.
ELLE (tweet tarafı araştırmada bulduğu ham bilgi için, ör. bülten rakamı, 8-K, analist notu):
  python3 invest/portfoye_ilet.py ilet --tik ORCL,AMZN --bilgi "<ham olgu, rakamıyla>" --kaynak "<URL ya da belge>"
PORTFÖY TARAFI:
  python3 invest/portfoye_ilet.py oku      -> okunmamışları yazar ve okundu işaretler (portfoy/gelen/.okundu)
  python3 invest/portfoye_ilet.py durum    -> okunmamış sayısı"""
import json, os, re, sys, time, hashlib, datetime as dt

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


def yaz(kayitlar):
    if not kayitlar: return 0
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
    K = []
    for r in T:
        tk = sorted({t.lstrip("$").upper() for t in r.get("tik", [])} & ilgili())
        if not tk: continue
        K.append({"tur": "X-TARAMA", "tik": tk, "bilgi": r.get("metin", "")[:600], "kim": "@" + r.get("hesap", ""),
                  "kaynak": f"https://x.com/{r.get('hesap', '')}/status/{r.get('id', '')}", "ref": "x:" + str(r.get("id", ""))})
    return yaz(K)


def oku():
    try: son = int(open(OKUNDU).read().strip() or 0)
    except Exception: son = 0
    try: L = [l for l in open(KUTU, encoding="utf-8") if l.strip()]
    except FileNotFoundError: L = []
    yeni = L[son:]
    for l in yeni:
        k = json.loads(l)
        print(f"- [{k['z']}] {k['tur']} {','.join(k['tik'])} {k.get('kim', '')}: {k['bilgi'][:400]} | {k.get('kaynak', '')}")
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
        n = yaz([{"tur": "TWEET-ARASTIRMA", "tik": tk, "bilgi": bilgi, "kim": "tweet tarafı", "kaynak": g("--kaynak"),
                  "ref": "m:" + hashlib.sha1(bilgi.encode()).hexdigest()[:16]}])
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
