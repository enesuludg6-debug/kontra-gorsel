#!/usr/bin/env python3
"""KURAL 136-A/B (Enes 30.11 22:22 onayı). Kapı içinde çalışır (yayin_kontrol.sh).
A) Tweetteki her anlamlı rakam bir kaynakta geçmeli: alt_veri/arama_ozet.md, son 3 saatin kart rakamları (alt_veri/kart_rakam.json),
   fiyat önbelleği (alt_veri/fiyat_onbellek, hareket.json). Yoksa RAKAM HATA. Kaynağı başka yerdeyse önce arama_ozet.md'ye kaynağıyla yaz.
   Bilinçli istisna: RAKAM_ONAY="12,5;sebep" (alt_veri/rakam_onay.log'a düşer).
B) Kart ile metin: metindeki rakama %0,3-%6 yakın ama eşit olmayan kart rakamı varsa ve kartta eşiti yoksa KART-METİN HATA (ör. 5,5 / 5,4)."""
import re, sys, os, json, glob, time
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, "alt_veri")
def sayilar(s):
    s = re.sub(r"\b\d{1,2}[:.]\d{2}\s*(TSİ|TSI|ET)\b", " ", s); s = re.sub(r"\b\d{1,2}:\d{2}\b", " ", s)
    s = re.sub(r"\$[A-Z]{1,5}\b|https?://\S+", " ", s); out = []
    for m in re.finditer(r"(?<![\w.,])\d{1,3}(?:\.\d{3})+(?:,\d+)?|(?<![\w.,])\d+(?:[.,]\d+)?", s):
        t = m.group(0)
        if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", t): v = float(t.replace(".", "").replace(",", "."))
        else: v = float(t.replace(",", "."))
        out.append((t, v))
    return out
def anlamli(t, v, metin, i):
    if 2015 <= v <= 2035 and "," not in t and "." not in t: return False   # yıl
    if v < 10 and not re.search(r"[.,]", t) and not re.match(r"\s*(%|x|kat|mr|milyar|milyon|bin|\$)", metin[i:i+8]): return False
    return True
def havuz():
    tx = []
    for f in [os.path.join(A, "arama_ozet.md"), os.path.join(A, "hareket.json")] + glob.glob(os.path.join(A, "fiyat_onbellek", "*.json")):
        if os.path.exists(f) and time.time() - os.path.getmtime(f) < 30 * 3600: tx.append(open(f, encoding="utf-8").read())
    kart = []
    try:
        L = [k for k in json.load(open(os.path.join(A, "kart_rakam.json"))) if time.time() - k["t"] < 3 * 3600]
        if L: kart.append(" ".join(max(L, key=lambda k: k["t"])["metin"]))   # yalnız EN SON kart (bu tweetin kartı)
    except Exception: pass
    return " ".join(tx), " ".join(kart)
def esit(a, b): return abs(a - b) <= max(0.051, abs(b) * 0.006)
if __name__ == "__main__":
    m = re.sub(r"https?://\S+", "", sys.stdin.read()); kay, kart = havuz()   # linkler rakam sayılmaz (148-4-C)
    K = [v for _, v in sayilar(kay)]; KK = [v for _, v in sayilar(kart)]
    # kaynak tarafında 1.234,5 / 1,234.5 ve $12.5B gibi biçimler: iki okumayı da ekle
    K += [float(x.replace(",", "")) for x in re.findall(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", kay)] + [float(x) for x in re.findall(r"\d+\.\d+", kay)]
    onay = [x.split(";")[0].strip() for x in os.environ.get("RAKAM_ONAY", "").split("|") if x.strip()]
    hata = []; kh = []
    for mt in re.finditer(r"(?<![\w.,])\d{1,3}(?:\.\d{3})+(?:,\d+)?|(?<![\w.,])\d+(?:[.,]\d+)?", m):
        t = mt.group(0); v = sayilar(t)[0][1] if sayilar(t) else None
        if v is None or not anlamli(t, v, m, mt.end()) or t in onay: continue
        if not any(esit(v, k) for k in K + KK): hata.append(t)
        # 30.11 düzeltme: yalnız kesirli rakamlarda (5,5 / 5,4); 230 ile 232 gibi ayrı tam sayı seviyeler çelişki sayılmaz
        yakin = [k for k in KK if 0.003 < abs(v - k) / max(abs(k), 1e-9) < 0.03 and (v % 1 or k % 1)]
        if KK and not any(esit(v, k) for k in KK) and yakin: kh.append(f"{t} (kartta {yakin[:2]})")
    if onay: open(os.path.join(A, "rakam_onay.log"), "a").write(time.strftime("%d.%m %H:%M ") + os.environ["RAKAM_ONAY"] + "\n")
    if hata: print("  RAKAM HATA (kural 136-A): kaynakta yok ->", ", ".join(hata[:8]), "| arama_ozet.md'ye kaynağıyla yaz ya da RAKAM_ONAY")
    if kh: print("  KART-METİN HATA (kural 136-B):", "; ".join(kh[:4]))
    if not hata and not kh: print("  rakam kontrol tamam")
