#!/usr/bin/env python3
"""KURAL 182 SEKTÖR AKIŞI + 'BEN DEMİŞTİM' (Enes 03.12 12:17).
Her işlem günü UW get_market_sector_tide ile TÜM sektörler taranır, günün en dikkat çekici sektörü (net call/put primi ile ETF fiyatı arasındaki
ayrışma ya da en büyük net prim) için 1 tweet. 10 işlem günü (2 hafta) sonra sektör ETF'i, o ETF'in 5 yıllık 'iyi 2 hafta' ortalamasını
(pozitif 10 günlük getirilerin ortalaması, alt_veri/sektor_esik.json) aşarsa ilk tweet ALINTILANARAK 'ben demiştim' tweeti atılır.
Aşmazsa tweet YOK (kural 23: tutmayan paylaşılmaz), yalnız karneye yazılır.
  python3 invest/sektor_akis.py esik                 -> ETF eşik tablosu
  python3 invest/sektor_akis.py kaydet <ETF> <yon yukari|asagi> <fiyat> <buffer|ENES-ELLE> [x_status_id] "<özet>"
  python3 invest/sektor_akis.py xid <ETF> <tarih> <x_status_id>   -> Enes elle attıysa X linki sonradan
  python3 invest/sektor_akis.py kontrol              -> vadesi gelen kayıtlar: TUTTU (alıntı tweeti hazırla) / TUTMADI (sessiz)"""
import sys, os, json, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, "alt_veri", "sektor_akis.json"); ES = json.load(open(os.path.join(D, "alt_veri", "sektor_esik.json")))
SEKTOR = {"Technology": "XLK", "Communication Services": "XLC", "Consumer Cyclical": "XLY", "Consumer Defensive": "XLP", "Energy": "XLE",
          "Financial Services": "XLF", "Healthcare": "XLV", "Industrials": "XLI", "Basic Materials": "XLB", "Utilities": "XLU", "Real Estate": "XLRE"}
def yukle(): return json.load(open(P)) if os.path.exists(P) else {"kayit": []}
def kaydet_(d): json.dump(d, open(P, "w"), ensure_ascii=False, indent=1)
def fiyatlar(e):
    import kart6 as K
    r = K._yahoo(e, "3mo", "1d"); return [(dt.datetime.utcfromtimestamp(t).date(), c) for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c]
a = sys.argv[1:]
if not a or a[0] == "esik":
    for e, v in ES["etf"].items(): print(f"{e:5} iyi 2 hafta ort. +%{v['ort_pozitif']}  (medyan {v['medyan_pozitif']}, 2 haftaların %{v['pozitif_oran']}'i artı)")
elif a[0] == "kaydet":
    d = yukle(); d["kayit"].append({"etf": a[1], "yon": a[2], "fiyat": float(a[3]), "buffer": a[4], "x": a[5] if len(a) > 6 else "", "ozet": a[-1],
                                    "tarih": dt.date.today().isoformat(), "esik": ES["etf"][a[1]]["ort_pozitif"], "durum": "acik"}); kaydet_(d); print("kaydedildi", a[1])
elif a[0] == "xid":
    d = yukle()
    for k in d["kayit"]:
        if k["etf"] == a[1] and k["tarih"] == a[2]: k["x"] = a[3]
    kaydet_(d); print("x id yazıldı")
elif a[0] == "kontrol":
    d = yukle(); bug = dt.date.today()
    for k in d["kayit"]:
        if k["durum"] != "acik": continue
        F = fiyatlar(k["etf"]); sonra = [x for x in F if x[0] > dt.date.fromisoformat(k["tarih"])]
        if len(sonra) < 10: print(f"BEKLE {k['etf']} {k['tarih']}: {len(sonra)}/10 işlem günü"); continue
        son = sonra[9][1]; deg = (son / k["fiyat"] - 1) * 100 * (1 if k["yon"] == "yukari" else -1)
        k["sonuc_fiyat"] = round(son, 2); k["degisim"] = round(deg, 2)
        if deg >= k["esik"]:
            k["durum"] = "tuttu"; print(f"TUTTU {k['etf']} {k['tarih']}: {k['fiyat']} -> {son:.2f} (%{deg:.1f} >= eşik %{k['esik']}) -> BEN DEMİŞTİM tweeti, alıntı x.com/i/status/{k['x'] or '<X_ID_EKSİK>'}")
        else:
            k["durum"] = "tutmadi"; print(f"TUTMADI {k['etf']} {k['tarih']}: %{deg:.1f} < eşik %{k['esik']} -> tweet yok")
    kaydet_(d)
