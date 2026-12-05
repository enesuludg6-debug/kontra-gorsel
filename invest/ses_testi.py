#!/usr/bin/env python3
"""Ses testi (Enes 05.12 18:34): Enes'in elle düzelttiği tweetlerden örnek seti (alt_veri/ses_testi.jsonl, hedef 30).
Pazar performans işinde: `sec 5` -> 5 örneğin SİSTEM metni (Enes'in hali gösterilmez); her birini kurallara göre
yeniden yaz, dosyaya kaydet; `karsilastir <id> <dosya>` -> Enes'in haliyle benzerlik + bi̇çim farkları; sapma
ogrenilen.md'ye '[ses testi]' satırı olarak yazılır. Yeni el düzeltmesi: `ekle "<sistem>" "<enes>" "<kaynak>"`."""
import sys, json, random, re, difflib, datetime as dt, os
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, "alt_veri", "ses_testi.jsonl"); O = os.path.join(D, "ogrenilen.md")
def oku(): return [json.loads(l) for l in open(F) if l.strip()]
def ozellik(t):
    c = [x for x in re.split(r"(?<=[.!?])\s+", t.strip()) if x]
    return {"kelime": len(t.split()), "cumle_ort": round(sum(len(x.split()) for x in c) / max(len(c), 1), 1), "iki_nokta": t.count(":"),
            "mis": len(re.findall(r"\w+m[ıiuü]ş\b", t)), "bence": len(re.findall(r"\bbence\b", t.lower())), "rakam": len(re.findall(r"\d", t))}
k = sys.argv[1] if len(sys.argv) > 1 else "sec"
if k == "sec":
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 5; L = oku()
    print(f"set {len(L)}/30 örnek")
    for r in random.sample(L, min(n, len(L))): print(f"[{r['id']}] SİSTEM: {r['sistem']}")
elif k == "karsilastir":
    i = int(sys.argv[2]); yeni = open(sys.argv[3]).read().strip(); r = [x for x in oku() if x["id"] == i][0]
    b = round(difflib.SequenceMatcher(None, yeni.lower(), r["enes"].lower()).ratio() * 100)
    fy, fe = ozellik(yeni), ozellik(r["enes"]); fark = {a: (fy[a], fe[a]) for a in fy if fy[a] != fe[a]}
    satir = f"- [ses testi {dt.date.today():%d.%m}] örnek {i} ({r['kural']}): Enes'e benzerlik %{b}; fark (bizim, Enes): {fark or 'yok'} [doğrulanmadı]"
    open(O, "a").write(satir + "\n"); print(satir); print("ENES:", r["enes"])
elif k == "ekle":
    L = oku(); r = {"id": max([x["id"] for x in L] + [0]) + 1, "kural": dt.date.today().strftime("%d%m"), "sistem": sys.argv[2], "enes": sys.argv[3], "kaynak": sys.argv[4] if len(sys.argv) > 4 else ""}
    open(F, "a").write(json.dumps(r, ensure_ascii=False) + "\n"); print("eklendi", r["id"], f"set {len(L) + 1}/30")
