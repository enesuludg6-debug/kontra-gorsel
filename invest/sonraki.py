#!/usr/bin/env python3
"""SABIT GOREV ZINCIRI (kesin kural 29): her sabit gorev bu sohbette send_later zinciridir; calisinca ILK IS bir sonrakini kurar.
Kullanim: python3 invest/sonraki.py <anahtar>   -> send_later 'at' degeri (2026-11-18T18:00:00[Europe/Istanbul]) + ad + mesaj
          python3 invest/sonraki.py hepsi       -> tum gorevlerin sonraki zamani
"""
import sys, datetime as dt
from zoneinfo import ZoneInfo
TZ = ZoneInfo("Europe/Istanbul")
# anahtar: (ad, tur, saat, ek)  tur: gunluk | hafta_ici | seans_ertesi(Sal-Cmt) | haftalik(gun 0=Pzt..6=Paz) | ay_ilk7 | yillik([(ay,gun),...])
G = {
 "sabah":       ("Sabit: sabah kontrolü 09:00", "gunluk", "09:00", None),
 "olaylar":     ("Sabit: günün olayları 10:30", "hafta_ici", "10:30", None),  # kural 166 (Enes 02.12 10:32)
 "keylevels":   ("Sabit: key levels 10:30", "hafta_ici", "11:00", None),  # kural 42: tweet penceresi 11:00
 "radar":       ("Sabit: içeriden alım radarı 14:20", "hafta_ici", "14:20", None),
 "haftalikozet":("Sabit: haftalık özet Cmt 10:55", "haftalik", "10:55", 5),
 "sektor":      ("Sabit: sektör ısı haritası Cmt 13:25", "haftalik", "13:25", 5),
 "ilgisira":    ("Sabit: ilgi listesi sıralama Cmt 16:25", "haftalik", "16:25", 5),
 "analist":     ("Sabit: analist özeti / değerleme Paz 12:25", "haftalik", "12:25", 6),
 "sezon":       ("Sabit: bilanço sezonu karnesi Paz 14:25", "haftalik", "14:25", 6),
 "takvim":      ("Sabit: haftalık takvim Paz 20:00", "haftalik", "20:00", 6),
 "performans":  ("Sabit: performans raporu Paz 21:30", "haftalik", "21:30", 6),
 "karne":       ("Sabit: tutan yorumlar karnesi Cmt 20:25", "haftalik", "20:25", 5),  # kural 86 F-018
 "perfogren":   ("Sabit: performans öğrenme 10:15", "gunluk", "10:15", None),  # kural 57
 "ayinozeti":   ("Sabit: ayın özeti + mevsimsellik 10:55", "ay_ilk7", "10:55", None),
 "korku":       ("Sabit: korku-açgözlülük endeksi 10:40", "seans_ertesi", "10:40", None),  # kural 90 (Enes 26.11 08:40)
 "aaii":        ("Sabit: AAII anketi yeni hafta Per 18:40", "haftalik", "18:40", 3),  # kural 91 (Enes 26.11 08:45)
 "aaii2":       ("Sabit: AAII anketi perspektif Sal 12:40", "haftalik", "12:40", 1),  # kural 91
 "vix": ("Sabit: Korku vade yapısı (VIX/VIX3M) Cum 18:10", "haftalik", "18:10", 4),  # kural 92
 "kredi": ("Sabit: Kredi stresi (HY primi) Çar 12:10", "haftalik", "12:10", 2),  # kural 92
 "genislik": ("Sabit: Nasdaq 100 genişlik Cmt 12:10", "haftalik", "12:10", 5),  # kural 92
 "putcall": ("Sabit: CBOE put/call haftalık Cmt 15:10", "haftalik", "15:10", 5),  # kural 92
 "aciga": ("Sabit: Açığa satış radarı Pzt 12:10", "haftalik", "12:10", 0),  # kural 92
 "fed": ("Sabit: Fed net likidite Cum 12:10", "haftalik", "12:10", 4),  # kural 92
 "iceriden": ("Sabit: Yönetici alım radarı Per 12:10", "haftalik", "12:10", 3),  # kural 92
 "faiz": ("Sabit: Faiz eğrisi + reel faiz Pzt 16:10 (çift hafta)", "haftalik", "16:10", 0),  # kural 92
 "fedwatch": ("Sabit: Fed beklentisi (fon vadelileri) Sal 18:10", "haftalik", "18:10", 1),  # kural 93
 "kuyruk": ("Sabit: Kuyruk riski (SKEW + VVIX) Per 16:10", "haftalik", "16:10", 3),  # kural 93
 "korelasyon": ("Sabit: Hisse-tahvil korelasyonu Çar 16:10 (tek hafta)", "haftalik", "16:10", 2),  # kural 93
 "rotasyon": ("Sabit: Sektör rotasyon haritası Paz 16:10", "haftalik", "16:10", 6),  # kural 93
 "faktor": ("Sabit: Faktör panosu Cum 16:10", "haftalik", "16:10", 4),  # kural 93
 "bakir_altin": ("Sabit: Bakır/altın + 10Y Sal 16:10 (tek hafta)", "haftalik", "16:10", 1),  # kural 93
 "revizyon": ("Sabit: Kâr tahmini revizyonu Pzt 18:10", "haftalik", "18:10", 0),  # kural 93
 "kalabalik": ("Sabit: Kalabalık endeksi Cmt 18:10", "haftalik", "18:10", 5),  # kural 97 (Enes 27.11 12:09)
 "gece":        ("Sabit: gece özeti 01:30", "gunluk", "01:30", None),  # 30.11 Enes onayı
 "sabahanaliz": ("Sabit: sabah analizi 10:20", "gunluk", "10:20", None),  # kural 141 Enes 01.12: her gün 1 kez (hafta sonu dahil)
 "gexbulten": ("Sabit: GEX bülteni 16:45", "hafta_ici", "16:45", None),  # kural 145-3
 "akiskarne": ("Sabit: Akış karnesi Cmt 14:10", "haftalik", "14:10", 5),  # kural 145-1
 "dortgrafik": ("Sabit: Haftanın 4 grafiği Paz 13:40", "haftalik", "13:40", 6),  # kural 148-6
 "vadesonu": ("Sabit: Cuma vade sonu (max pain + GEX) 16:20", "haftalik", "16:20", 4),  # kural 147-13
 "vadeli": ("Sabit: Vadeli eğri Paz 17:10", "haftalik", "17:10", 6),  # kural 145-5
 "nobetci":     ("Sabit: nöbetçi (akış kontrolü)", "coklu", None, ["13:30", "17:30", "21:30", "00:45"]),  # geliştirme 30.11
 "13f":         ("Sabit: 13F serisi başlangıcı 09:05", "yillik", "09:05", [(2, 15), (5, 16), (8, 15), (11, 15)]),
}
def kapali():
    import json, os, datetime as _d
    try:
        j = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt_veri", "kapali.json"), encoding="utf-8"))
        b = _d.date.today().isoformat(); k = set(j["kapali"]) if b >= j["etkin"] else set()
        return k | {x for x, t in j.get("tarihli", {}).items() if b >= t}
    except Exception: return set()
import datetime as _dd
if _dd.date.today().isoformat() >= "2026-12-04":  # KURAL 187 BLOK: günün tek zinciri
    G["blok"] = ("Sabit: blok (187)", "coklu", None, ["10:00", "12:10", "14:30", "16:45", "19:30", "22:00", "00:30"])
KAPALI = kapali()
for _k in list(G):
    if _k in KAPALI: G.pop(_k)
def _seyrek(k):  # kural 136-F: alt_veri/zincir_mod.json 'seyrek' -> iki dönemde bir
    import json, os
    try: return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt_veri", "zincir_mod.json"))).get(k) == "seyrek"
    except Exception: return False
def sonraki(k, simdi=None):
    t = _sonraki(k, simdi)
    if t and _seyrek(k):
        tur = G[k][1]
        while (tur in ("gunluk", "hafta_ici", "seans_ertesi") and t.toordinal() % 2) or (tur in ("haftalik", "coklu") and t.isocalendar()[1] % 2):
            t = _sonraki(k, t)
    return t
def _sonraki(k, simdi=None):
    ad, tur, saat, ek = G[k]; s = simdi or dt.datetime.now(TZ)
    if tur == "coklu":
        A = []
        for i in range(0, 3):
            g = (s + dt.timedelta(days=i)).date()
            for sa in ek:
                h, m = map(int, sa.split(":")); A.append(dt.datetime(g.year, g.month, g.day, h, m, tzinfo=TZ))
        return min(t for t in A if t > s + dt.timedelta(minutes=2))
    h, m = map(int, saat.split(":"))
    for i in range(0, 400):
        g = (s + dt.timedelta(days=i)).date(); t = dt.datetime(g.year, g.month, g.day, h, m, tzinfo=TZ)
        if t <= s + dt.timedelta(minutes=2): continue
        if tur == "gunluk" or (tur == "hafta_ici" and g.weekday() < 5) or (tur == "seans_ertesi" and 1 <= g.weekday() <= 5) or (tur == "haftalik" and g.weekday() == ek) \
           or (tur == "ay_ilk7" and g.day <= 7) or (tur == "yillik" and (g.month, g.day) in ek):
            return t
def mesaj(k, H=None):
    if H is None:
        import re; H = re.search(r"^AKTIF: *(\S+)", open(__file__.rsplit("/",1)[0]+"/AKTIF_HESAP.md").read(), re.M).group(1)
    return (f"HESAP={H}. Önce invest/AKTIF_HESAP.md oku; AKTIF: {H} değilse ya da `python3 invest/oturum.py kontrol <bu sohbetin session_id>` DUR derse hiçbir şey yapma (zincir kurma, tweet ve push yok) ve bu görevi kapat. "
            f"SABİT GÖREV ZİNCİRİ ({G[k][0]}, kesin kural 29). İLK İŞ: `python3 invest/sonraki.py {k}` çalıştır ve verdiği zamana, verdiği ad ve "
            f"BU MESAJIN AYNISIYLA send_later kur (list_triggers'ta aynı adlı VE mesajı HESAP={H}. ile başlayan bekleyen varsa kurma; eski etiketli olanlar sayılmaz). SONRA invest/gorevler/_ORTAK.md ve invest/gorevler/{k}.md dosyalarını oku ve harfiyen uygula. "
            f"Bütün mesajlar bu sohbete (SendUserMessage / SendUserFile).")
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "hepsi"
    if a in KAPALI:
        print(f"KAPALI (186 SADE): '{a}' zinciri kapatıldı, içeriği 'veri' görevinde. ZİNCİR KURMA, görevi yapma; DONGU'ya tek satır yaz ve bitir."); sys.exit(0)
    for k in (G if a == "hepsi" else [a]):
        t = sonraki(k); print(f"{k}\tat={t.strftime('%Y-%m-%dT%H:%M:00')}[Europe/Istanbul]\tad={G[k][0]}")
        if a != "hepsi": print("mesaj=" + mesaj(k))
