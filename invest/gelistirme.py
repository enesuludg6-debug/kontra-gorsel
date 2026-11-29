#!/usr/bin/env python3
"""KURAL 124-E (Enes 29.11 10:56 "sistemi geliştirmeyi de geliştirmemiz lazım"): geliştirme defteri.
Her değişikliğin beklenen etkisi, ölçütü ve ölçüm tarihi yazılır; sonra ölçülür. Haftalık rapor hangi fikir
kaynağının/türünün işe yaradığını gösterir ve süreci ayarlar.
  python3 invest/gelistirme.py ekle "<ad>" "<tür: içerik|zamanlama|algoritma|kredi|kalite|süreç>" "<ölçüt, ör. medyan görüntülenme EGITICI>" "<beklenen, ör. +%20>" <gün=7> "<kaynak: veri|Enes|araştırma|deneme>"
  python3 invest/gelistirme.py olc <id> "<sonuç rakamla>" tuttu|tutmadi|belirsiz
  python3 invest/gelistirme.py bekleyen     -> ölçüm tarihi gelmişler
  python3 invest/gelistirme.py rapor        -> isabet oranı tür ve kaynağa göre + süreç önerisi"""
import json, os, sys, datetime as dt
from collections import Counter
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt_veri", "gelistirme_defteri.json")
def yukle(): return json.load(open(F)) if os.path.exists(F) else []
def kaydet(d): os.makedirs(os.path.dirname(F), exist_ok=True); json.dump(d, open(F, "w"), ensure_ascii=False, indent=1)
a = sys.argv[1:]; d = yukle(); bugun = dt.date.today()
if a and a[0] == "ekle":
    ad, tur, olcut, beklenen, gun, kaynak = (a[1:] + ["", "", "", "", "7", "veri"])[:6]
    d.append(dict(id=len(d) + 1, tarih=str(bugun), ad=ad, tur=tur, olcut=olcut, beklenen=beklenen, kaynak=kaynak,
                  olcum=str(bugun + dt.timedelta(days=int(gun))), sonuc=None, durum="bekliyor")); kaydet(d); print("eklendi", len(d))
elif a and a[0] == "olc":
    x = d[int(a[1]) - 1]; x.update(sonuc=a[2], durum=a[3]); kaydet(d); print("ölçüldü", x["ad"], a[3])
elif a and a[0] == "bekleyen":
    for x in d:
        if x["durum"] == "bekliyor" and x["olcum"] <= str(bugun): print(x["id"], x["ad"], "|", x["olcut"], "| beklenen", x["beklenen"])
else:
    o = [x for x in d if x["durum"] in ("tuttu", "tutmadi")]
    def oran(key):
        c = Counter(); t = Counter()
        for x in o: c[x[key]] += x["durum"] == "tuttu"; t[x[key]] += 1
        return {k: f"{c[k]}/{t[k]}" for k in t}
    print(f"defter {len(d)} | ölçülen {len(o)} | bekleyen {sum(x['durum']=='bekliyor' for x in d)}")
    print("isabet tür:", oran("tur")); print("isabet kaynak:", oran("kaynak"))
    if len(o) >= 6:
        isabet = sum(x["durum"] == "tuttu" for x in o) / len(o)
        print("SÜREÇ ÖNERİSİ:", "keşif payını %30'a çıkar, daha cesur dene" if isabet > 0.6 else "keşif payını %15'e indir, ölçütleri sıkılaştır, en isabetli kaynağa ağırlık ver" if isabet < 0.3 else "süreci koru")
