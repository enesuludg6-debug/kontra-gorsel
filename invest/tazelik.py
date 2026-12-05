"""Kuyruk tazelik kontrolü (Enes 05.12 18:02 onayı, madde 6).
Kullanım: python3 tazelik.py < tweet.txt
Metindeki $TICKER'ların canlı fiyatını ve metindeki rakamları yan yana basar; metindeki bir fiyat
canlı fiyattan %3'ten fazla saparsa SAPMA yazar. Sapma varsa tweet atılmadan önce metin düzeltilir
(yeni metin kapıdan bir kez geçer, Buffer edit_post)."""
import re, sys
import tv_grafik as t
M = sys.stdin.read()
EK = {"BTC": "BTC-USD", "ETH": "ETH-USD", "SOL": "SOL-USD"}
sayi = lambda x: float(x.replace(".", "").replace(",", "."))
rak = [sayi(r) for r in re.findall(r"\d{1,3}(?:\.\d{3})*(?:,\d+)?", M)]
bin_ = [sayi(r) * 1000 for r in re.findall(r"(\d+(?:,\d+)?) bin dolar", M)]
durum = "TAMAM"
for tk in sorted(set(re.findall(r"\$([A-Z]{1,6})\b", M))):
    try:
        r = t.yahoo(EK.get(tk, tk), "5d", "1h"); c = r[-1]["close"]
    except Exception as e:
        print(f"{tk}: fiyat alınamadı ({e})"); continue
    yakin = [x for x in rak + bin_ if 0.7 * c <= x <= 1.3 * c]
    kotu = [x for x in yakin if abs(x / c - 1) > 0.03]
    print(f"{tk}: canlı {c:,.2f} | metindeki yakın rakamlar {yakin}" + (f" | SAPMA {kotu}" if kotu else ""))
    if kotu: durum = "SAPMA"
print(durum)
