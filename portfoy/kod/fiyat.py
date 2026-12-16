"""Günlük kapanışları veri/closes.csv'ye ekler (Enes 16.12: Unusual Whales kapanıyor; fiyat UW'ye bağlı kalmaz).
Kullanım: python3 kod/fiyat.py [TICKER,TICKER...]   (boşsa closes.csv'deki bütün sütunlar)
          python3 kod/fiyat.py --elle TICKER=FIYAT,... [--tarih YYYY-AA-GG]   (yedek: AV/WebFetch'ten alınan kapanışı yazar)
Sıra (90 §3-b): 1) Yahoo chart v8 (query1.finance.yahoo.com; stooq tarayıcı doğrulaması istediği için 16.12'de bırakıldı) -> 2) Alpha Vantage TIME_SERIES_DAILY
(model çağırır; günde en çok 6 portföy hissesi, kalan AV bütçesi tweet tarafının) -> 3) WebFetch ile şirket/borsa sayfası, --elle.
Çıktı sonunda 'EKSIK:' satırı, alınamayan hisseleri listeler; o hisselerde fiyata dayalı ölçü 'veri yok' diye geçer (olumsuz puan değil)."""
import csv, io, json, os, sys, urllib.request, urllib.error
from datetime import datetime, timezone

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "veri", "closes.csv")
R = list(csv.reader(open(P))); H = R[0]; satir = {r[0]: r for r in R[1:]}
def yaz():
    ts = sorted(satir)
    with open(P, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(H); [w.writerow(satir[t] + [""] * (len(H) - len(satir[t]))) for t in ts]
def koy(tarih, t, v):
    if t not in H: H.append(t); [r.append("") for r in satir.values()]
    r = satir.setdefault(tarih, [tarih] + [""] * (len(H) - 1)); r += [""] * (len(H) - len(r)); r[H.index(t)] = str(round(float(v), 4))
a = sys.argv[1:]
if a and a[0] == "--elle":
    tarih = a[a.index("--tarih") + 1] if "--tarih" in a else sorted(satir)[-1]
    for kv in a[1].split(","): t, v = kv.split("="); koy(tarih, t.upper(), v)
    yaz(); print("yazildi", tarih, a[1]); sys.exit()
liste = a[0].upper().split(",") if a else [h for h in H[1:] if h]
son = sorted(satir)[-1]; eksik = []; yeni = 0
now_ny = datetime.now(timezone.utc).timestamp() - 5 * 3600  # New York (EST; yaz saatinde 1 saat erken kapatır, güvenli taraf)
bugun_ny = datetime.fromtimestamp(now_ny, timezone.utc).strftime('%Y-%m-%d'); acik = datetime.fromtimestamp(now_ny, timezone.utc).hour * 60 + datetime.fromtimestamp(now_ny, timezone.utc).minute < 16 * 60 + 20
erisim = True
for t in liste:
    if not erisim: eksik.append(t); continue
    try:
        u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1mo&interval=1d"
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r: j = json.load(r)
        res = j["chart"]["result"][0]; off = res["meta"].get("gmtoffset", -18000)
        for ts, c in zip(res["timestamp"], res["indicators"]["quote"][0]["close"]):
            if c is None: continue
            dt = datetime.fromtimestamp(ts + off, timezone.utc).strftime("%Y-%m-%d")
            if dt == bugun_ny and acik: continue  # seans sürüyor: gün içi fiyat kapanış diye yazılmaz
            bos = dt not in satir or t not in H or not (satir[dt] + [""] * len(H))[H.index(t)]
            if bos and dt >= "2025-10-01": koy(dt, t, c); yeni += 1
    except urllib.error.URLError as e:
        eksik.append(t); erisim = "403" not in str(e) and "refused" not in str(e).lower()
    except Exception:
        eksik.append(t)
if yeni: yaz()
print(f"yahoo: {len(liste) - len(eksik)}/{len(liste)} hisse, {yeni} yeni değer; son tarih {sorted(satir)[-1]}")
if eksik: print("EKSIK:", ",".join(eksik), "-> 90 §3-b: önce portföy hisseleri AV TIME_SERIES_DAILY (compact, günde en çok 6), sonra --elle")
