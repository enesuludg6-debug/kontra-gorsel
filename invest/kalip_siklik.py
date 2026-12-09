#!/usr/bin/env python3
"""TEKRAR VE KALIP KAPISI (KITAP2 Bölüm 3; Enes 04.12 22:17 'sürekli aynı cümle ve kelimeler tekrar edilmemeli').
Kontrol: stdin tweet | kaydet: python3 kalip_siklik.py kaydet < tweet
1) Kalıp kapanışlar günde en çok 1 (kural 158).
2) Görüş işaretleri ('bence', 'bana göre', 'düşünüyorum', 'kanımca', 'bence de'): tweet başına en çok 1; aynı işaret son 3 tweette varsa DUR. Günlük sayı tavanı yok.
3) Açılış: ilk 3 kelime (rakam/$TICKER hariç) son 20 tweetten biriyle aynıysa DUR.
4) Tekrar eden 4'lü kelime dizisi (rakam/$TICKER hariç): son 20 tweetin 2+ tanesinde geçtiyse DUR, 1 tanesinde geçtiyse UYARI."""
import sys, json, re, os, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, "alt_veri", "kalip_log.jsonl")
KALIP = {"takip edilmesi gerek": r"takip edilmesi gerek", "kendiniz görünüz": r"kendiniz g[öo]r[üu]n[üu]z",
         "bi sakin ya": r"\bbi sakin ya", "tez bozulmadıkça": r"tez bozulmad[ıi]k[çc]a", "fayda var": r"fayda var"}
GORUS = {"bence": r"\bbence\b", "bana göre": r"\bbana g[öo]re\b", "düşünüyorum": r"d[üu][şs][üu]n[üu]yorum",
         "kanımca": r"\bkan[ıi]mca\b", "kanaatim": r"\bkanaatim\b"}
raw = sys.stdin.read(); t = raw.lower(); bugun = dt.date.today().isoformat()


def kelimeler(s):
    s = re.sub(r"\$[a-z]{1,6}\S*", " ", s.lower())
    return [w for w in re.findall(r"[a-zçğıöşü]+", s) if len(w) > 1]


def dortlu(ws): return {" ".join(ws[i:i + 4]) for i in range(len(ws) - 3)}


bul = [k for k, r in KALIP.items() if re.search(r, t)]
gorus = [k for k, r in GORUS.items() if re.search(r, t)]
if sys.argv[1:2] == ["kaydet"]:
    # Enes 07.12 15:56: aynı tweetin düzeltilmiş hali kaydedilince önceki taslak silinir (taslak kendi kendine 'tekrar' sayılmasın)
    if os.path.exists(P):
        _ws = kelimeler(raw); _d = dortlu(_ws); _L = [json.loads(x) for x in open(P)]; _keep = []; _drop_k = 0
        for x in reversed(_L):
            if x["k"] == "_tweet" and x.get("g") == bugun and x.get("metin"):
                _o = dortlu(kelimeler(x["metin"]))
                _j = len(_d & _o) / max(1, min(len(_d), len(_o)))
                if _j >= 0.4 or (len(_ws) >= 3 and kelimeler(x["metin"])[:3] == _ws[:3]):
                    _drop_k = 1; continue      # eski taslak: at, hemen önündeki kalıp satırlarını da at
                _drop_k = 0
            elif x["k"] != "_tweet" and _drop_k: continue
            else: _drop_k = 0
            _keep.append(x)
        if len(_keep) != len(_L):
            open(P, "w").write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in reversed(_keep)))
    with open(P, "a") as f:
        for k in bul: f.write(json.dumps({"g": bugun, "k": k}, ensure_ascii=False) + "\n")
        f.write(json.dumps({"g": bugun, "z": __import__("datetime").datetime.now().strftime("%H:%M"), "k": "_tweet", "bence": int("bence" in gorus), "gorus": gorus, "metin": raw[:600]}, ensure_ascii=False) + "\n")
    sys.exit()
L = [json.loads(x) for x in open(P)] if os.path.exists(P) else []
hata = 0
for k in bul:
    if any(x["g"] == bugun and x["k"] == k for x in L):
        print(f"KALIP SIKLIK İHLALİ (158): '{k}' bugün zaten kullanıldı. Kapanışı somut görüş/seviye ile bitir."); hata = 1
TW = [x for x in L if x["k"] == "_tweet"]
if len(gorus) > 1 or len(re.findall(GORUS["bence"], t)) > 1:
    print(f"GÖRÜŞ İŞARETİ: tweette birden fazla görüş işareti {gorus}; hükmü işaretsiz yaz."); hata = 1
for g in gorus:
    if any(g in (x.get("gorus") or (["bence"] if x.get("bence") else [])) for x in TW[-3:]):
        print(f"TEKRAR: '{g}' son 3 tweetten birinde var. Başka biçim kullan ya da hükmü işaretsiz yaz."); hata = 1
# Enes 07.12: son 45 dk içinde kaydedilmiş ve bu metinle >=%40 örtüşen kayıt aynı tweetin önceki taslağıdır, karşılaştırmaya girmez
import datetime as _dt
_now = _dt.datetime.now(); _d4 = dortlu(kelimeler(raw))
def _taslak(x):
    if x.get("g") != bugun or not x.get("z"): return False
    try: _t = _dt.datetime.combine(_now.date(), _dt.datetime.strptime(x["z"], "%H:%M").time())
    except Exception: return False
    if (_now - _t).total_seconds() > 2700: return False
    _o = dortlu(kelimeler(x["metin"])); return len(_d4 & _o) / max(1, min(len(_d4), len(_o))) >= 0.4
son = [x for x in TW if x.get("metin") and not _taslak(x)][-20:]
ws = kelimeler(raw)
SABLON = os.environ.get("TUR") in ("BILANCO-RAKAM", "GUNUN-OLAYLARI")  # Enes 09.12: sabit şablonlu türde açılış ve 4'lü tekrar sayılmaz
if SABLON: ws = []
if len(ws) >= 3:
    ac = " ".join(ws[:3])
    if any(" ".join(kelimeler(x["metin"])[:3]) == ac for x in son):
        print(f"TEKRAR: açılış '{ac}' son 20 tweetten birinde aynı. Başka bir girişle başla."); hata = 1
d4 = dortlu(ws); say = {}
for x in son:
    for q in d4 & dortlu(kelimeler(x["metin"])): say[q] = say.get(q, 0) + 1
for q, n in sorted(say.items(), key=lambda z: -z[1]):
    if n >= 2: print(f"TEKRAR: '{q}' son 20 tweetin {n} tanesinde geçti. Farklı söyle."); hata = 1
    else: print(f"TEKRAR UYARI: '{q}' son 20 tweetin birinde geçti.")
print("KALIP SIKLIK TAMAM" if not hata else "KALIP SIKLIK DUR"); sys.exit(hata)
