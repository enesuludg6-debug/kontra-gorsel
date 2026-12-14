#!/usr/bin/env python3
"""KURAL 177 (Enes 03.12 00:33): iyi/kötü, beğendim/beğenmedim, karışık, 'bence', 'olumlu/olumsuz' gibi GÖRÜŞ içeren
HER tweetten önce X'te o hisse için kim ne diyor taraması yapılır (WebSearch allowed_domains x.com/twitter.com,
'$T earnings', '$T guidance', '$T' + konu; Shay/Serenity/Venu/Akdağ + UZMAN_LISTESI hesapları önce).
Sonuç alt_veri/arama_ozet.md'ye '## GG.AA SS:DD X-GORUS $T' bloğu: 'iyimser:' ve 'kötümser:' satırları + en az 2 X kaynağı (@hesap).
Kapı: görüş kalıbı + $TICKER varsa ve bugün o ticker için X-GORUS ya da UZMAN-TARAMA bloğu (en az 2 @hesap) yoksa DUR."""
import sys, re, os, datetime as dt
D = os.path.dirname(os.path.abspath(__file__))
G = r"\b(beğendim|beğenmedim|karışık buldum|bence|bana göre|olumlu|olumsuz|iyi bir|kötü bir|zayıf bir|güçlü bir|abartılı|haksız|mantıklı değil)\b"
t = sys.stdin.read()
if not re.search(G, t, re.I): print("X-GÖRÜŞ: görüş yok, muaf"); sys.exit(0)
tk = [x for x in re.findall(r"\$([A-Z]{1,5})\b", t) if x not in ("QQQ", "SPY", "NDX", "SPX", "IWM", "DIA", "VIX")]
if not tk: print("X-GÖRÜŞ: hisse yok, muaf"); sys.exit(0)
T = tk[0]; g = dt.datetime.now().strftime("%d.%m")
oz = open(os.path.join(D, "alt_veri", "arama_ozet.md"), encoding="utf-8").read()
for m in re.finditer(rf"(?ms)^## {re.escape(g)}[^\n]*(X-GORUS|UZMAN-TARAMA) \${T}\b.*?(?=^## |\Z)", oz):
    if len(set(re.findall(r"@\w+", m.group(0)))) >= 2:
        if not re.search(r"(?mi)^- *karşı-tez:", m.group(0)):  # Enes 15.12: görüş yayından önce sınanır
            print(f"X-GÖRÜŞ DUR (Enes 15.12 sağlama): ${T} bloğunda '- karşı-tez: <en güçlü karşı görüş + rakamı> | cevabım: <neden yine de böyle düşünüyorum, veriyle>' satırı yok."); sys.exit(1)
        print(f"X-GÖRÜŞ TAMAM (${T})"); sys.exit(0)
print(f"X-GÖRÜŞ DUR (177): görüş tweeti ama bugün '## {g} SS:DD X-GORUS ${T}' bloğu (iyimser/kötümser + en az 2 @hesap) yok. Önce X'i tara."); sys.exit(1)
