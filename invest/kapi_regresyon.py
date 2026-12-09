#!/usr/bin/env python3
"""K5 GERİLEME TESTİ (Enes 06.12 11:06 kabul): yayımlanmış 30 altın tweet, kural değişikliğinden sonra kapıdan yeniden geçer.
Önce GEÇEN, şimdi KALAN tweet varsa değişiklik push edilmez, Enes'e sorulur (pre-push kancası bunu zorlar).

  python3 invest/kapi_regresyon.py            -> kontrol; çıkış 1 = GERİLEME
  python3 invest/kapi_regresyon.py olustur    -> son_metinler.jsonl'ın son 30'u + bugünkü sonuçlar = taban (yalnız ilk kurulum)
  python3 invest/kapi_regresyon.py kabul      -> Enes onayından SONRA tabanı yeniler (bilerek sıkılaştırılan kural)

Yalnız zamana bağlı olmayan denetimler çalışır (rakam_kontrol son 3 saate bağlı, sayaçlar günlük; onlar dışarıda).
"""
import json, os, subprocess, sys

D = os.path.dirname(os.path.abspath(__file__))
ALTIN = os.path.join(D, "alt_veri", "altin_30.jsonl")
DENETIM = {  # ad: (komut, hata işareti; None = çıkış kodu)
    "yasak": (["yasak.py"], "YASAK VAR"),
    "ses": (["ses_kontrol.py"], "SES HATA"),
    "insan": (["insan_puan.py"], "YENİDEN YAZ"),
    "duzeltme": (["duzeltme_kontrol.py"], None),
    "rehber": (["rehber_kontrol.py"], None),
    "baglam": (["baglam_kontrol.py"], None),
    "terim": (["terim_kontrol.py"], None),
}


def calistir(metin):
    sonuc = {}
    for ad, (kom, isaret) in DENETIM.items():
        r = subprocess.run([sys.executable, os.path.join(D, kom[0])] + kom[1:], input=metin, capture_output=True,
                           text=True, cwd=D, env={**os.environ, "KALIP": "D", "REGRESYON": "1"})
        sonuc[ad] = (isaret not in r.stdout) if isaret else (r.returncode == 0)
    return sonuc


def oku():
    return [json.loads(s) for s in open(ALTIN) if s.strip()]


def yaz(liste):
    with open(ALTIN, "w") as f:
        for x in liste:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "olustur":
        son = [json.loads(s) for s in open(os.path.join(D, "alt_veri", "son_metinler.jsonl")) if s.strip()][-30:]
        yaz([{"t": x["t"], "m": x["m"], "taban": calistir(x["m"])} for x in son])
        print(f"altın set: {len(son)} tweet -> {ALTIN}"); sys.exit(0)
    liste = oku()
    if a and a[0] == "kabul":
        for x in liste:
            x["taban"] = calistir(x["m"])
        yaz(liste); print("taban yenilendi (Enes onayıyla)"); sys.exit(0)
    gerileme = []
    for x in liste:
        simdi = calistir(x["m"])
        for ad, once in x["taban"].items():
            if once and not simdi.get(ad, True):
                gerileme.append((x["t"], ad, x["m"].splitlines()[0][:60]))
    gecen = sum(all(v for v in x["taban"].values()) for x in liste)
    print(f"GERİLEME TESTİ: {len(liste)} altın tweet, tabanda tam geçen {gecen}")
    for t, ad, ilk in gerileme:
        print(f"  ÖNCE GEÇTİ, ŞİMDİ KALDI [{ad}] {t}: {ilk}")
    if gerileme:
        print("GERİLEME VAR -> push yok, Enes'e sor (onaylarsa: kapi_regresyon.py kabul)"); sys.exit(1)
    print("GERİLEME YOK")
