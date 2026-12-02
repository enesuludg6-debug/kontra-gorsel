#!/usr/bin/env python3
"""KURAL 170 UZMAN TARAMASI KAPISI (Enes 02.12 13:45: 'seviyeyi yükseltmemiz lazım').
Derin türlerde (bilanço/görüşme/uzun/tez/derin) tweetteki ilk $TICKER için alt_veri/arama_ozet.md'de bugün
'UZMAN-TARAMA $T' bloğu aranır. Blokta 5 başlık zorunlu: transkript:, manşet:, iyimser:, kötümser:, ikinci derece:
ve en az 3 farklı kaynak (satırlarda geçen alan adı ya da @hesap). Yoksa DUR.
Kullanım: python3 uzman_kontrol.py <TUR> < metin"""
import sys, re, os, datetime as dt
D = os.path.dirname(os.path.abspath(__file__))
DERIN = ("BILANCO", "CAGRI", "UZUN", "TEZ", "DERIN", "DETAY")
tur = (sys.argv[1] if len(sys.argv) > 1 else "").upper()
t = sys.stdin.read()
if not tur.startswith(DERIN): print("UZMAN KONTROL: tür muaf"); sys.exit(0)
tk = re.findall(r"\$([A-Z]{1,5})\b", t)
tk = [x for x in tk if x not in ("QQQ", "SPY", "NDX", "SPX", "IWM", "DIA")]
if not tk: print("UZMAN KONTROL: hisse yok, muaf"); sys.exit(0)
T = tk[0]; g = dt.datetime.now().strftime("%d.%m")
oz = open(os.path.join(D, "alt_veri", "arama_ozet.md"), encoding="utf-8").read()
m = re.search(rf"(?ms)^## {re.escape(g)}[^\n]*UZMAN-TARAMA \${T}\b.*?(?=^## |\Z)", oz)
if not m:
    print(f"UZMAN KONTROL DUR (170): arama_ozet.md'de bugün '## {g} SS:DD UZMAN-TARAMA ${T}' bloğu yok. Transkript + UZMAN_LISTESI hesapları + analist/haber taranmadan derin tweet atılmaz."); sys.exit(1)
b = m.group(0).lower(); eksik = [k for k in ("transkript:", "manşet:", "iyimser:", "kötümser:", "ikinci derece:") if k not in b]
kay = set(re.findall(r"@\w+|\b[\w-]+\.(?:com|net|org|io|ai)\b", b))
if eksik or len(kay) < 3:
    print(f"UZMAN KONTROL DUR (170): ${T} bloğunda eksik başlık {eksik} / kaynak {len(kay)} (en az 3)."); sys.exit(1)
print(f"UZMAN KONTROL TAMAM (${T}, {len(kay)} kaynak)")
