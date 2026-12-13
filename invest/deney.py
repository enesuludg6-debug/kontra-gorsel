#!/usr/bin/env python3
"""DENEY 10-12 (Enes 09.12 13:57 + 13:58). Günde 10-12 tweet, 09.12-23.12 (2 hafta). Hangi hesap / hangi sohbet olursa olsun
bu dosya + alt_veri/deney_10_12.json durumu taşır. Her nabız ve her yayın kapısı `deney.py durum` çalıştırır.

KOTA MUAFİYETİ (Enes 09.12 13:59 + 14:04): deney süresince günlük kota/seri kurallarına ve SABİT TWEETLERE (VIX/korku endeksi,
günaydın, vadeli, günün olayları, GEX, seri işleri, içerik_11/13/15, AÇIKLAYICI, ENES-TASLAK, UZUN en az 2 vb.) uyulmayabilir:
her gün atıp atmamaya Claude `tutma.py <TUR>` puanıyla karar verir (ör. KORKU x0,57 düşük); yalnız tutma ihtimali en yüksekler atılır: az tutacağı düşünülen tweet atlanır, DONGU'ya 'ATLANDI (deney): <iş> <neden>'.
ONAY -> 10-12 ve muafiyet kalıcı. RED -> sinir() otomatik 20-30'a döner, tüm kota ve seri kuralları eskisi gibi uygulanır.
KURAL (Enes): 2 haftanın sonunda gözle görülür iyileşme YOKSA daha sık tweete dönülür. AMA karar vermeden önce
MUTLAKA Enes'e sorulur. Cevap gelmezse her nabızda (en az 1 saat arayla) yeniden sorulur, EN FAZLA 20 KEZ.
Enes cevap verene kadar 10-12 sürer; Claude kendi başına sıklığı değiştirmez.

  python3 invest/deney.py durum            -> deney sürüyor mu / rapor zamanı mı / soru sırası mı (kısa, kapıda görünür)
  python3 invest/deney.py rapor            -> ÇOK DETAYLI kıyas (deney dönemi vs önceki 2 hafta), alt_veri/deney_10_12_rapor.md
  python3 invest/deney.py sordum           -> Enes'e sorulduğunu kaydet (sayaç +1, en fazla 20)
  python3 invest/deney.py karar "<Enes'in cevabı>"  -> kararı kaydet; sıklık ancak bundan sonra değişir

Önce: `python3 invest/ogren.py topla 3` (tweet verisi tazelenir; deney dönemi tam ölçülsün)."""
import json, os, sys, datetime as dt, statistics as st, csv

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, "alt_veri", "deney_10_12.json")
TZ = dt.timezone(dt.timedelta(hours=3))
VARSAYILAN = {"ad": "DENEY 10-12", "baslangic": "2026-12-09T14:00", "bitis": "2026-12-23T14:00",
              "onceki_bas": "2026-11-25T00:00", "onceki_bit": "2026-12-09T14:00",
              "kural": "günde 10-12 sistem tweeti; gözle görülür iyileşme yoksa daha sık tweete dönülür, karar Enes'e sorulmadan verilmez",
              "rapor_yapildi": None, "soru_sayisi": 0, "son_soru": None, "karar": None}


def sinir():
    """(alt, üst, kota_muaf). Deney sürerken ve karar beklerken 10-12 + kota muafiyeti; Enes ONAY -> kalıcı 10-12 + muafiyet;
    Enes RED -> eski düzen 20-30, tüm günlük kota/seri kuralları eskisi gibi (Enes 09.12 13:59)."""
    d = yukle(); k = (d.get("karar_tur") or "").upper()
    bugun = (simdi() - dt.timedelta(hours=1)).date().isoformat()  # paylaşım günü 01:00'de biter
    if bugun in (d.get("gun_istisna") or {}): u = d["gun_istisna"][bugun]; return min(10, u), u, False
    if simdi() < t(d["baslangic"]): return 20, 30, False
    if k == "RED": return 20, 30, False
    if k == "HIBRIT": return 20, 24, True  # Enes 13.12 09:52: viral benzer günde 4 -> 20-24  # Enes 12.12 20:23: kalite kapıları aynen, günde 18-22, ek tweetler keşif türlerinden
    return 10, 12, True


ONEMLI_PAY = 5  # Enes 09.12 23:33: tweet hakkı dolmuşsa önemli konuda sınır 3-5 tweet geçilebilir


def onemli(n, ust, sebep):
    """Sınır doluyken (n >= ust) atılabilir mi: (izin, mesaj). Sebep yazılmadan ya da ust+5 dolunca izin yok."""
    if n < ust: return True, f"sınır dolmadı ({n}/{ust})"
    if n >= ust + ONEMLI_PAY: return False, f"günlük üst sınır + önemli konu payı doldu ({n}/{ust}+{ONEMLI_PAY})"
    if len(sebep.strip()) < 10: return False, f"günlük üst sınır doldu ({n}/{ust}); konu ÖNEMLİyse ONEMLI=\"<sebep>\" ile yeniden çalıştır"
    return True, f"ÖNEMLİ KONU PAYI {n - ust + 1}/{ONEMLI_PAY} ({sebep.strip()}); sebebi DONGU'ya yaz"


def yukle():
    try: return {**VARSAYILAN, **json.load(open(P))}
    except FileNotFoundError: return dict(VARSAYILAN)


def yaz(d): json.dump(d, open(P, "w"), ensure_ascii=False, indent=1)
def t(s): return dt.datetime.fromisoformat(s).replace(tzinfo=TZ)
def simdi(): return dt.datetime.now(TZ)


def durum():
    d = yukle(); n = simdi()
    if d["karar"]: print(f"  DENEY 10-12: KARAR VERİLDİ ({d['karar'][:60]})"); return
    if n < t(d["baslangic"]):
        print(f"  DENEY 10-12 henüz başlamadı ({d['baslangic'][:16]} başlar); bugün sınır {sinir()[1]} (Enes 09.12 15:06)"); return
    if n < t(d["bitis"]):
        kalan = (t(d["bitis"]) - n).days
        print(f"  DENEY 10-12 sürüyor ({kalan} gün kaldı, bitiş {d['bitis'][:10]}): günde 10-12 tweet, sıklık DEĞİŞMEZ"); return
    if not d["rapor_yapildi"]:
        print("  DENEY 10-12 BİTTİ -> ŞİMDİ: `python3 invest/ogren.py topla 3 && python3 invest/deney.py rapor`, "
              "raporu Enes'e gönder ve SOR (SendUserMessage + PushNotification), sonra `deney.py sordum`"); return
    if d["soru_sayisi"] >= 20:
        print("  DENEY 10-12: 20 kez soruldu, cevap yok. Sıklık DEĞİŞMEDİ (10-12 sürer); Enes dönünce ilk iş yine sor."); return
    son = t(d["son_soru"]) if d["son_soru"] else None
    if son is None or n - son >= dt.timedelta(hours=1):
        print(f"  DENEY 10-12 KARAR BEKLİYOR -> Enes'e YENİDEN SOR ({d['soru_sayisi'] + 1}/20): rapor özeti + 'daha sık tweete dönelim mi?' "
              "(SendUserMessage + PushNotification), sonra `deney.py sordum`. Cevap gelene kadar 10-12 sürer.")
    else:
        print(f"  DENEY 10-12 karar bekliyor ({d['soru_sayisi']}/20 soruldu, sonraki soru {(son + dt.timedelta(hours=1)):%H:%M}); 10-12 sürer")


def tweetler():
    T = []
    for l in open(os.path.join(D, "alt_veri", "tweet_ogren.jsonl")):
        x = json.loads(l)
        if not x.get("gor"): continue
        x["d"] = dt.datetime.strptime(x["tarih"], "%a %b %d %H:%M:%S %z %Y").astimezone(TZ); T.append(x)
    return T


def takipci(a, b):
    L = []
    for l in open(os.path.join(D, "x_api", "takipci_log.jsonl")):
        x = json.loads(l); z = dt.datetime.fromisoformat(x["zaman"]).astimezone(TZ)
        if a <= z <= b: L.append((z, x["takipci"]))
    if len(L) < 2: return None
    gun = max((L[-1][0] - L[0][0]).total_seconds() / 86400, 0.5)
    return L[-1][1] - L[0][1], (L[-1][1] - L[0][1]) / gun, L[-1][1]


def takipci_seri():
    L = []
    for l in open(os.path.join(D, "x_api", "takipci_log.jsonl")):
        x = json.loads(l); L.append((dt.datetime.fromisoformat(x["zaman"]).astimezone(TZ), x["takipci"]))
    return sorted(L)


def takipci_an(L, z):
    """Tweet anındaki takipçi (doğrusal ara değer; uçlarda en yakın)."""
    if not L: return 2221
    if z <= L[0][0]: return L[0][1]
    for (a, fa), (b, fb) in zip(L, L[1:]):
        if a <= z <= b: return fa + (fb - fa) * ((z - a).total_seconds() / max((b - a).total_seconds(), 1))
    return L[-1][1]


def mw(a, b):
    """Mann-Whitney U, normal yaklaşımı -> iki yönlü p (scipy yoksa)."""
    try:
        from scipy.stats import mannwhitneyu; return mannwhitneyu(a, b, alternative="two-sided").pvalue
    except Exception:
        import math
        r = sorted([(v, 0) for v in a] + [(v, 1) for v in b]); rk = {}
        i = 0
        while i < len(r):
            j = i
            while j < len(r) and r[j][0] == r[i][0]: j += 1
            for k in range(i, j): rk.setdefault(k, (i + j + 1) / 2)
            i = j
        R1 = sum(rk[k] for k, (v, g) in enumerate(r) if g == 0); n1, n2 = len(a), len(b)
        U = R1 - n1 * (n1 + 1) / 2; mu = n1 * n2 / 2; sd = math.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
        z = (U - mu) / sd if sd else 0; return math.erfc(abs(z) / math.sqrt(2))


def ozet(T, a, b, ad):
    X = [x for x in T if a <= x["d"] < b and not x.get("alintili")]
    if X: a = max(a, min(x["d"] for x in X).replace(hour=0, minute=0))  # veri başlangıcından say
    gunler = max((b - a).total_seconds() / 86400, 1)
    if not X: return {"ad": ad, "n": 0}
    v = [x["gor"] for x in X]; lr = [x.get("begeni", 0) / x["gor"] * 100 for x in X]
    tk = takipci(a, b); TL = takipci_seri()
    gt = [x["gor"] / takipci_an(TL, x["d"]) for x in X]  # TAKİPÇİYE GÖRE (Enes 09.12 14:04): hesap büyüdükçe görüntülenme doğal artar
    bas_tk = takipci_an(TL, a)
    return {"ad": ad, "n": len(X), "gunluk_tweet": len(X) / gunler, "medyan_gor": st.median(v), "ort_gor": st.mean(v),
            "gunluk_toplam_gor": sum(v) / gunler, "medyan_begeni_orani": st.median(lr),
            "begeni_orani_1_5_ustu": sum(1 for z in lr if z >= 1.5) / len(X) * 100,
            "yanit_alan": sum(1 for x in X if x.get("yanit", 0) > 0) / len(X) * 100,
            "yer_imi_toplam_gunluk": sum(x.get("yer_imi", 0) for x in X) / gunler,
            "takipci_ustu_tweet": sum(1 for x in v if x > (tk[2] if tk else 2221)),
            "en_iyi": max(v), "takipci_artis": tk[0] if tk else None, "gunluk_takipci_artis": tk[1] if tk else None,
            "medyan_gor_takipci": st.median(gt), "gunluk_toplam_gor_takipci": sum(v) / gunler / bas_tk,
            "gunluk_takipci_artis_yuzde": (tk[1] / bas_tk * 100) if tk else None,
            "gor": v, "lr": lr, "gt": gt, "X": X}


def rapor():
    d = yukle(); T = tweetler()
    A = ozet(T, t(d["onceki_bas"]), t(d["onceki_bit"]), "ÖNCE (25.11-09.12, ~25/gün)")
    if A.get("n") and not d.get("onceki_ozet"):
        d["onceki_ozet"] = {k: v for k, v in A.items() if k not in ("gor", "lr", "gt", "X")}; yaz(d)
    B = ozet(T, t(d["baslangic"]), min(t(d["bitis"]), simdi()), "DENEY (09.12-23.12, 10-12/gün)")
    sat = [f"# DENEY 10-12 RAPORU ({simdi():%d.%m.%Y %H:%M})", "", f"Kural: {d['kural']}", "",
           "| ölçü | önce | deney | fark |", "|---|---|---|---|"]
    for k, ad in [("medyan_gor_takipci", "TWEET BAŞI GÖRÜNTÜLENME / TAKİPÇİ (ana ölçü)"),
                  ("gunluk_toplam_gor_takipci", "GÜNLÜK TOPLAM GÖRÜNTÜLENME / TAKİPÇİ"),
                  ("gunluk_takipci_artis_yuzde", "GÜNLÜK TAKİPÇİ ARTIŞI % (takipçi sayısına göre)"),
                  ("gunluk_tweet", "günlük tweet"), ("medyan_gor", "tweet başı medyan görüntülenme"), ("ort_gor", "tweet başı ortalama"),
                  ("gunluk_toplam_gor", "GÜNLÜK TOPLAM görüntülenme"), ("gunluk_takipci_artis", "GÜNLÜK TAKİPÇİ ARTIŞI"),
                  ("medyan_begeni_orani", "medyan beğeni oranı %"), ("begeni_orani_1_5_ustu", "beğeni oranı ≥%1,5 olan tweet %"),
                  ("yanit_alan", "yanıt alan tweet %"), ("yer_imi_toplam_gunluk", "günlük yer imi"),
                  ("takipci_ustu_tweet", "takipçi sayısını aşan tweet (keşif işareti)"), ("en_iyi", "en iyi tweet")]:
        a, b = A.get(k), B.get(k)
        f = f"{(b / a - 1) * 100:+.0f}%" if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a else "-"
        sat.append(f"| {ad} | {a if a is None else round(a, 2)} | {b if b is None else round(b, 2)} | {f} |")
    if A.get("n") and B.get("n"):
        sat += ["", f"Takipçiye göre tweet başı görüntülenme farkı p: {mw(A['gt'], B['gt']):.3f} (<0,05 anlamlı)",
                f"Tweet başı görüntülenme farkı anlamlı mı (Mann-Whitney p): {mw(A['gor'], B['gor']):.3f} (<0,05 anlamlı)",
                f"Beğeni oranı farkı p: {mw(A['lr'], B['lr']):.3f}"]
        sat += ["", "Not: piyasa gündemi (Fed, bilanço sezonu, düşüş günleri) iki dönemde farklıysa görüntülenme bundan da etkilenir; "
                "rapor yazılırken iki dönemin büyük olayları yan yana yazılır ve emsal hesapların (x_api/hesap_ozet.json, sec50.py) aynı "
                "dönemdeki değişimiyle kıyaslanır (piyasa geneli mi, bizim değişikliğimiz mi)."]
        for X, ad in [(A["X"], "ÖNCE en iyi 5"), (B["X"], "DENEY en iyi 5")]:
            sat += ["", f"## {ad}"] + [f"- {x['gor']} gör, {x.get('begeni', 0)} beğeni | {x['d']:%d.%m %H:%M} | {' '.join(x['metin'].split())[:110]}"
                                        for x in sorted(X, key=lambda x: -x["gor"])[:5]]
    sat += ["", "## KARAR ÖLÇÜTÜ (Enes'e sunulur, karar Enes'in)",
            "Tüm kıyas TAKİPÇİ SAYISINA GÖRE yapılır (Enes 09.12 14:04): hesap büyüdükçe görüntülenme kendiliğinden artar, ham sayı yanıltır. "
            "Gözle görülür iyileşme = tweet başı görüntülenme/takipçi ve beğeni oranı belirgin artmış (p<0,05 ya da %+30 üstü) VE günlük takipçi "
            "artışı % ile günlük toplam görüntülenme/takipçi önceki döneme göre düşmemiş. Yoksa öneri: daha sık tweete dönüş. Karar Enes'in."]
    yol = os.path.join(D, "alt_veri", "deney_10_12_rapor.md"); open(yol, "w").write("\n".join(sat) + "\n")
    d["rapor_yapildi"] = simdi().isoformat(timespec="minutes"); yaz(d)
    print("\n".join(sat[:22])); print(f"\n-> {yol}")


if __name__ == "__main__":
    a = sys.argv[1:] or ["durum"]
    if not os.path.exists(P): yaz(VARSAYILAN)
    if a[0] == "durum": durum()
    elif a[0] == "onemli":  # deney.py onemli <bugünkü tweet> "<sebep>" (kapı çağırır)
        izin, m = onemli(int(a[1]), sinir()[1], a[2] if len(a) > 2 else ""); print("  " + m); sys.exit(0 if izin else 1)
    elif a[0] == "rapor": rapor()
    elif a[0] == "taban":  # önceki dönemi bugün dondur (veri sonradan kaybolsa da kıyas yapılabilsin)
        d = yukle(); A = ozet(tweetler(), t(d["onceki_bas"]), t(d["onceki_bit"]), "ÖNCE")
        d["onceki_ozet"] = {k: v for k, v in A.items() if k not in ("gor", "lr", "gt", "X")}; yaz(d); print(d["onceki_ozet"])
    elif a[0] == "sordum":
        d = yukle(); d["soru_sayisi"] = min(20, d["soru_sayisi"] + 1); d["son_soru"] = simdi().isoformat(timespec="minutes"); yaz(d)
        print(f"soru {d['soru_sayisi']}/20 kaydedildi")
    elif a[0] == "karar":  # deney.py karar ONAY|RED "<Enes'in cevabı>"
        if len(a) < 2 or a[1].upper() not in ("ONAY", "RED", "HIBRIT"): print("kullanım: deney.py karar ONAY|RED|HIBRIT \"<Enes'in cevabı>\""); sys.exit(1)
        d = yukle(); d["karar_tur"] = a[1].upper(); d["karar"] = f"{simdi():%d.%m %H:%M} {a[1].upper()} Enes: " + " ".join(a[2:]); yaz(d)
        print("karar kaydedildi:", d["karar"], "| yeni sınır:", sinir()[:2], "| kota muaf:", sinir()[2])
    else: print(__doc__)
