"""Beta merdiveni: dört okumayla sağlamlık (70 §19, Enes 17.12 09:43: "1,5 beta nasıl geçsin diğer portföyleri").
Kullanım: python3 kod/merdiven.py [--kur]   (--kur: önce kurgu.py --cok çalıştırır)
Her basamak ve bugünkü gerçek portföy için ilk-2 olasılığı dört okumayla:
  bizim  = --beklenti (bizim makro senaryolarımız)
  uzlasi = --uzlasi   (S&P için strateji ekiplerinin uzlaşısı, hisse farkları bizim modelden; veri/uzlasi.json)
  yonsuz = --drift0   (yön yok: her hissenin bileşik büyümesi sıfır; yalnız oynaklık ve korelasyon)
  gecmis = (seçeneksiz) son 1 yılın gidişi sürerse
Sağlam seçim (B27): en kötü okumadaki olasılığı en yüksek basamak; en kötü okumada 5 puandan yakın basamaklar eşit sayılır, aralarından ortalaması yüksek olan seçilir.
Okumalar arası fark ≥15 puan → "görüşe bağlı" (B26).
Çıktı: veri/merdiven_gunluk.json, ekrana tablo."""
import json, os, re, subprocess, sys

K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
S = "/home/claude/scratch"; os.makedirs(S, exist_ok=True)
MOD = [("bizim", ["--beklenti"]), ("uzlasi", ["--uzlasi"]), ("yonsuz", ["--drift0"]), ("gecmis", [])]
if "--kur" in sys.argv:
    subprocess.run(["python3", "kod/kurgu.py", "--cok", "--kisa"], cwd=K, capture_output=True)
lad = json.load(open(os.path.join(S, "kurgu_cok.json")))
def oku(aday, mod):
    o = subprocess.run(["python3", "kod/yaris.py", "olasilik"] + mod + (["--aday", aday] if aday else []), cwd=K, capture_output=True, text=True).stdout
    m = re.search(r"ADAY ağırlık: İLK-2 %(\d+) \(1\.lik %(\d+), medyan ([+-][\d.]+)%", o) if aday else re.search(r"bugünkü ağırlık %(\d+) \(1\.lik %(\d+), medyan getiri ([+-][\d.]+)%", o)
    return (int(m.group(1)), int(m.group(2)), float(m.group(3))) if m else (None, None, None)
SON = {}
adaylar = [("gercek", None)] + [(b, os.path.join(S, f"k_{b}.json")) for b in lad]
for b, w in lad.items(): json.dump(w, open(os.path.join(S, f"k_{b}.json"), "w"))
for ad, yol in adaylar:
    SON[ad] = {m: oku(yol, f) for m, f in MOD}
print("İLK-2 OLASILIĞI · dört okuma (kurum senaryoları · kurum S&P medyanı · yön yok · son 1 yıl sürerse)")
sat = []
for ad in [x for x, _ in adaylar]:
    v = [SON[ad][m][0] for m, _ in MOD]
    if None in v: print(f"  {ad}: okunamadı {v}"); continue
    mn, ort, fark = min(v), sum(v) / len(v), max(v) - min(v)
    SON[ad]["ozet"] = {"en_kotu": mn, "ortalama": round(ort, 1), "fark": fark, "gorus_bagli": fark >= 15}
    etiket = "Gerçek portföy" if ad == "gercek" else f"Beta {ad}"
    print(f"  {etiket:15s} senaryo %{v[0]:<3d} uzlaşı %{v[1]:<3d} yön yok %{v[2]:<3d} geçmiş %{v[3]:<3d} · en kötü %{mn} · ort %{ort:.0f}{' · GÖRÜŞE BAĞLI' if fark >= 15 else ''}")
    if ad != "gercek": sat.append((mn, ort, ad))
if sat:
    eniyi = max(z[0] for z in sat)
    yakin = [z for z in sat if eniyi - z[0] <= 5]  # en kötü okumada 5 puandan yakınlar eşit sayılır (D-P3 bandı); aralarında ortalaması yüksek olan
    sec = max(yakin, key=lambda z: (z[1], z[0]))
    print(f"SAĞLAM SEÇİM (B27): beta {sec[2]} · en kötü okumada %{sec[0]}, ortalama %{sec[1]:.0f}")
    SON["sec"] = sec[2]
json.dump(SON, open(os.path.join(K, "veri", "merdiven_gunluk.json"), "w"), ensure_ascii=False, indent=1)
