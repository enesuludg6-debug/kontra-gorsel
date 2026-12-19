#!/usr/bin/env python3
"""ApeWisdom Reddit bahsedilme sıralaması (Enes 19.12).
Kullanım: Apify web-fetch ile https://apewisdom.io/api/v1.0/filter/<all-stocks|wallstreetbets>/page/1 çek
(_save_result_to_file), sonra: python3 invest/apewisdom.py <kaydedilen_dosya> [adet]
Çıktı: sıra, ticker, bahsedilme (24 saat önce -> şimdi, % değişim), sıra değişimi, beğeni; topluluk hissesi ve 2x sıçrama işaretli."""
import sys, json
TOPLULUK = {"NBIS","RKLB","MU","AVGO","MRVL","CRDO","IREN","CRWV","COHR","LITE","NVDA","ANT","SNDK","ASTS"}
def oku(yol):
    s = open(yol).read().split("\n")[0]
    d = json.loads(s); b = d.get("body", d)
    if isinstance(b, str): b = json.loads(b)
    if "text" in b and isinstance(b["text"], str): b = json.loads(b["text"])
    return b
b = oku(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 20
print(f"ApeWisdom | toplam {b.get('count')} ticker")
for r in b.get("results", [])[:n]:
    m, m0 = int(r.get("mentions") or 0), int(r.get("mentions_24h_ago") or 0)
    deg = f"{(m/m0-1)*100:+.0f}%" if m0 else "yeni"
    sira0 = r.get("rank_24h_ago"); sd = f"{int(sira0)-int(r['rank']):+d}" if sira0 else "yeni"
    isaret = (" *TOPLULUK*" if r["ticker"] in TOPLULUK else "") + (" *SIÇRAMA*" if m0 and m >= 2*m0 and m >= 20 else "")
    print(f"{r['rank']:>3} {r['ticker']:<6} {m0:>4}->{m:<4} {deg:>6} sıra {sd:>4} beğeni {r.get('upvotes')}{isaret}")
