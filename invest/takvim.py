#!/usr/bin/env python3
"""TAKVİM (KITAP2 Bölüm 0.2 / 9): işlerin BİR SONRAKİ KESİN zamanı takvim.json'da durur (Europe/Istanbul).
Yeni hesap/sohbet bu zamanları ASLA bugünden yeniden hesaplamaz; yalnız iş bitince 'bitti' sıradakini yazar.
  python3 takvim.py vadesi            -> vakti gelmiş/kaçırılmış işler (sonraki <= şimdi+10dk)
  python3 takvim.py bitti <ad>        -> işi tamamlandı say, kuralına göre sıradaki zamanı yaz (tek seferlikse siler)
  python3 takvim.py ekle <ad> <YYYY-MM-DDTHH:MM> "<açıklama>"   -> tek seferlik iş
  python3 takvim.py liste             -> hepsi
Kurallar: "gunluk HH:MM" | "haftaici HH:MM" | "haftalik <0=Pzt..6=Paz> HH:MM" | "tek"."""
import json, os, sys, datetime as dt
from zoneinfo import ZoneInfo
TZ = ZoneInfo("Europe/Istanbul"); D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, "takvim.json")


def yukle(): return json.load(open(P))


def kaydet(d): json.dump(d, open(P, "w"), ensure_ascii=False, indent=1)


def simdi(): return dt.datetime.now(TZ)


def zaman(s): return dt.datetime.fromisoformat(s).replace(tzinfo=TZ)


def sonraki(kural, onceki):
    p = kural.split(); saat = dt.time.fromisoformat(p[-1]); t = onceki
    while True:
        t = (t + dt.timedelta(days=1)).replace(hour=saat.hour, minute=saat.minute, second=0, microsecond=0)
        if p[0] == "gunluk": ok = True
        elif p[0] == "haftaici": ok = t.weekday() < 5
        elif p[0] == "haftalik": ok = t.weekday() == int(p[1])
        else: return None
        if ok and t > simdi(): return t


if __name__ == "__main__":
    a = sys.argv[1:] or ["liste"]; d = yukle()
    if a[0] == "vadesi":
        s = simdi() + dt.timedelta(minutes=10)
        for k, v in sorted(d["isler"].items(), key=lambda x: x[1]["sonraki"]):
            if zaman(v["sonraki"]) <= s:
                try:
                    import deney; _muaf = deney.sinir()[2]
                except Exception: _muaf = False
                not_ = (" [DENEY 10-12: tweet işiyse SABİT DEĞİL -> `tutma.py <TUR>`; AT ya da ATLA (deney), Claude karar verir. "
                        "RED kararından sonra sabit]") if _muaf else ""
                print(f"VADE {k}\t{v['sonraki']}\t{v['ne']}{not_}")
    elif a[0] == "bitti":
        v = d["isler"][a[1]]
        if v["kural"] == "tek": del d["isler"][a[1]]; print("bitti (tek seferlik silindi)", a[1])
        else:
            n = sonraki(v["kural"], zaman(v["sonraki"])); v["sonraki"] = n.strftime("%Y-%m-%dT%H:%M"); v["son"] = simdi().strftime("%Y-%m-%dT%H:%M")
            print("sıradaki", a[1], v["sonraki"])
        kaydet(d)
    elif a[0] == "ekle":
        d["isler"][a[1]] = {"kural": "tek", "sonraki": a[2], "ne": a[3] if len(a) > 3 else ""}; kaydet(d); print("eklendi", a[1], a[2])
    else:
        for k, v in sorted(d["isler"].items(), key=lambda x: x[1]["sonraki"]): print(f"{v['sonraki']}  {k:22} {v['kural']:16} {v['ne']}")
