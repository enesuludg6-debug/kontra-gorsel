#!/usr/bin/env python3
"""Balina yön tahmini (Enes 06.12 11:03): büyük opsiyon işlemi yönlü bahis mi, korunma mı, belirsiz mi?

Girdi: UW get_flow_alerts JSON listesi (aynı kontratın o günkü uyarıları), stdin.
  python3 balina_yon.py [--id <uyarı id>] [--oi-sonraki <ertesi gün OI>] < uyarilar.json
  python3 balina_yon.py takip <TICKER> <option_chain> <giris_prim_usd> <buffer_id> <ETIKET> [YYYY-MM-DD]
      -> K8: 7 gün sonrası 'o bahis ne oldu' takvim işi + alt_veri/bahis_takip.jsonl kaydı

Çıktı son satırı: ETIKET=YONLU_GUCLU | YONLU_ZAYIF | KORUNMA_OLASI | BELIRSIZ
Kesinlik yok: en iyi durumda 'gibi duruyor'. Etiketin tweet dili kitap3/gunluk-isler.md 5.10'da.
"""
import json, sys, datetime as dt, subprocess, os

D = os.path.dirname(os.path.abspath(__file__))


def f(x, v=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return v


def taraf(a):
    top = f(a.get("total_premium")) or 1.0
    return f(a.get("total_ask_side_prem")) / top, f(a.get("total_bid_side_prem")) / top


def zaman(a):
    return f(a.get("start_time")) / 1000.0


def analiz(liste, aid=None, oi_sonraki=None):
    if not liste:
        return "BELIRSIZ", ["veri yok"], {}
    ana = next((a for a in liste if a.get("id") == aid), None) if aid else None
    ana = ana or max(liste, key=lambda a: f(a.get("total_premium")))
    tip = ana.get("type")  # call / put
    ask, bid = taraf(ana)
    size = f(ana.get("total_size"))
    neden, engel, skor, korunma = [], [], 0, False

    # 1) Taraf: kim agresif?
    if ask >= 0.7:
        yon = "yükseliş" if tip == "call" else "düşüş"; skor += 2
        neden.append(f"alış tarafı %{ask*100:.0f}")
    elif bid >= 0.7:
        yon = "düşüş ya da yatay" if tip == "call" else "yükseliş ya da yatay"; skor += 1
        neden.append(f"satış tarafı %{bid*100:.0f} (opsiyon satılmış)")
    else:
        yon = None; engel.append(f"taraf karışık (alış %{ask*100:.0f}, satış %{bid*100:.0f})")

    # 2) Çok bacaklı: spread / korunmalı yapı
    if ana.get("has_multileg") and not ana.get("has_singleleg"):
        engel.append("çok bacaklı işlem (spread olabilir)")

    # 3) Eşleşme: aynı kontratta ±5 dk içinde ters tarafta benzer büyüklük -> el değiştirme / kapanış
    for b in liste:
        if b is ana or b.get("option_chain") != ana.get("option_chain"):
            continue
        ba, bb = taraf(b)
        ters = (ask >= 0.7 and bb >= 0.7) or (bid >= 0.7 and ba >= 0.7)
        if ters and abs(zaman(b) - zaman(ana)) <= 300 and size and abs(f(b.get("total_size")) - size) / size <= 0.3:
            engel.append(f"eşleşik ters işlem ({abs(zaman(b)-zaman(ana)):.0f} sn arayla, {f(b.get('total_size')):.0f} kontrat): pozisyon el değiştirmiş olabilir, 'alım' denmez")
            break

    # 4) Açılış mı?
    if ana.get("all_opening_trades"):
        skor += 2; neden.append("işlemlerin hepsi açılış")
    elif oi_sonraki is not None:
        d_oi = oi_sonraki - f(ana.get("open_interest"))
        if size and d_oi >= 0.6 * size:
            skor += 2; neden.append(f"ertesi gün açık pozisyon +{d_oi:.0f} (yeni pozisyon)")
        elif d_oi <= 0:
            engel.append(f"ertesi gün açık pozisyon artmadı ({d_oi:+.0f}): kapanış olabilir")
        else:
            neden.append(f"açık pozisyon kısmen arttı ({d_oi:+.0f})")
    else:
        neden.append("açılış teyitsiz (ertesi gün OI bekleniyor)")

    # 5) Aciliyet
    if ana.get("has_sweep"):
        skor += 1; neden.append("sweep (birden çok borsada acele alım)")

    # 6) Vade / kullanım fiyatı profili
    try:
        dte = (dt.date.fromisoformat(ana["expiry"]) - dt.datetime.fromtimestamp(zaman(ana), dt.timezone.utc).date()).days
    except Exception:
        dte = None
    spot, strike, delta = f(ana.get("underlying_price")), f(ana.get("strike")), abs(f(ana.get("delta")))
    otm = (tip == "call" and strike > spot) or (tip == "put" and strike < spot)
    if dte is not None and otm and dte <= 60 and ask >= 0.7:
        skor += 1; neden.append(f"kısa vadeli ({dte} gün) ve paranın dışında: spekülatif bahis profili")
    nxt = ana.get("next_earnings_date")
    if nxt and dte is not None:
        try:
            if 0 <= (dt.date.fromisoformat(nxt) - dt.datetime.fromtimestamp(zaman(ana), dt.timezone.utc).date()).days <= dte:
                skor += 1; neden.append(f"vade bilançoyu ({nxt}) kapsıyor")
        except Exception:
            pass
    # Korunma profili: alınan put, büyük şirket, uzun vade ya da derin paranın içi
    if tip == "put" and ask >= 0.7 and f(ana.get("marketcap")) >= 2e11 and ((dte or 0) >= 180 or delta >= 0.7):
        korunma = True; neden.append("büyük şirkette uzun vadeli/derin put: elde hisse varsa korunma olabilir")
    # Satılan call: elde hisse + call satışı (covered call) çok yaygın
    if tip == "call" and bid >= 0.7:
        korunma = True; neden.append("satılan call çoğu zaman eldeki hisseye ek gelir (covered call) içindir")

    if engel or yon is None:
        etiket = "BELIRSIZ"
    elif korunma:
        etiket = "KORUNMA_OLASI"
    elif skor >= 4:
        etiket = "YONLU_GUCLU"
    elif skor >= 2:
        etiket = "YONLU_ZAYIF"
    else:
        etiket = "BELIRSIZ"
    uzak = (strike / spot - 1) * 100 if spot else None
    bilgi = {"kontrat": ana.get("option_chain"), "prim": f(ana.get("total_premium")), "yon": yon, "skor": skor, "dte": dte, "uzaklik": uzak}
    return etiket, neden + engel, bilgi


def takip(a):
    t, kontrat, prim, bid_, etiket = a[:5]
    gun = dt.date.fromisoformat(a[5]) if len(a) > 5 else dt.date.today()
    hedef = gun + dt.timedelta(days=7)
    while hedef.weekday() >= 5:  # hafta sonu ise Pazartesi
        hedef += dt.timedelta(days=1)
    kayit = {"tarih": gun.isoformat(), "ticker": t, "kontrat": kontrat, "giris_prim": float(prim),
             "buffer": bid_, "yon_etiketi": etiket, "takip": hedef.isoformat()}
    with open(os.path.join(D, "alt_veri", "bahis_takip.jsonl"), "a") as fh:
        fh.write(json.dumps(kayit, ensure_ascii=False) + "\n")
    acik = (f"K8 O BAHİS NE OLDU: ${t} {kontrat} ({gun:%d.%m} balina kartı, Buffer {bid_}, giriş primi {float(prim):,.0f} $, "
            f"yön etiketi {etiket}). UW'den bugünkü değer + açık pozisyon; kazanç da kayıp da yazılır, sade_kart opsiyon "
            f"(giriş/bugün). Yön tahmini tuttu mu -> alt_veri/bahis_takip.jsonl 'sonuc' alanı. Kapanmış/eşleşikse 'pozisyon kapanmış görünüyor' yazılır.")
    subprocess.run([sys.executable, os.path.join(D, "takvim.py"), "ekle", f"bahis_{t.lower()}_{gun:%m%d}",
                    f"{hedef.isoformat()}T19:30", acik], check=True)
    print(f"takip kuruldu: {hedef:%d.%m} 19:30 ${t}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "takip":
        takip(a[1:]); sys.exit(0)
    aid = a[a.index("--id") + 1] if "--id" in a else None
    oi = float(a[a.index("--oi-sonraki") + 1]) if "--oi-sonraki" in a else None
    veri = json.load(sys.stdin)
    if isinstance(veri, dict):
        veri = veri.get("data", [veri])
    etiket, nedenler, bilgi = analiz(veri, aid, oi)
    print(f"{bilgi.get('kontrat')}  prim {bilgi.get('prim', 0):,.0f} $  yön adayı: {bilgi.get('yon')}  skor {bilgi.get('skor')}")
    if bilgi.get("uzaklik") is not None:  # T3 (Enes 06.12 11:12): bahsin iddiası tek bakışta
        print(f"  KART/METİN: kullanım fiyatı hissenin %{bilgi['uzaklik']:+.1f} {'üstünde' if bilgi['uzaklik']>0 else 'altında'}, vade {bilgi.get('dte')} gün")
    for n in nedenler:
        print("  -", n)
    print(f"ETIKET={etiket}")
