"""Günlük profil ziyareti tahmini (Enes 13.12): yeni takipçi / dönüşüm oranı.
Oran alt_veri/profil_ziyaret.csv'deki gerçek haftalık verilerden (Enes'in X ekran görüntüsü) güncellenir; yoksa 0,12.
Kullanım: python3 invest/profil_tahmin.py            -> son günlerin tahmini
          python3 invest/profil_tahmin.py gercek <tarih_baslangic> <tarih_bitis> <ziyaret> <yeni_takip>
"""
import json, sys, os, csv, datetime as dt
K = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(K, "x_api/takipci_log.jsonl"); CSV = os.path.join(K, "alt_veri/profil_ziyaret.csv")
def oran():
    if not os.path.exists(CSV): return 0.12
    R = list(csv.DictReader(open(CSV)))[-4:]
    z = sum(float(r["ziyaret"]) for r in R); t = sum(float(r["yeni_takip"]) for r in R)
    return t / z if z else 0.12
if len(sys.argv) > 1 and sys.argv[1] == "gercek":
    yeni = not os.path.exists(CSV)
    with open(CSV, "a", newline="") as f:
        w = csv.writer(f)
        if yeni: w.writerow(["baslangic", "bitis", "ziyaret", "yeni_takip", "oran"])
        w.writerow(sys.argv[2:6] + [round(float(sys.argv[5]) / float(sys.argv[4]), 3)])
    print("kaydedildi, güncel oran", round(oran(), 3)); sys.exit()
L = [json.loads(l) for l in open(LOG)]
TZ = dt.timezone(dt.timedelta(hours=3)); gun = {}
for x in L:
    d = dt.datetime.fromisoformat(x["zaman"]).astimezone(TZ).date(); gun[d] = x["takipci"]
ks = sorted(gun); o = oran()
print(f"dönüşüm oranı {o:.3f}")
for a, b in zip(ks, ks[1:]):
    n = (b - a).days; f = (gun[b] - gun[a]) / n
    print(f"{b}  yeni takip/gün {f:5.1f}  tahmini profil ziyareti/gün {f / o:6.0f}")
