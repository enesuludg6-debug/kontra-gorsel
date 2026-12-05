"""Kredi önce-sonra (Enes 05.12 18:39 madde 5): kredi_log'daki normal tarama satırlarının ortalama kredisi, min_faves:20 öncesi ve sonrası."""
import re, os, statistics as st
L = open(os.path.join(os.path.dirname(__file__), 'kredi_log.txt')).read().splitlines()
once = [int(m.group(1)) for l in L if ' tarama ' in l and 'mf20' not in l and 'HIZLI' not in l for m in [re.search(r'~(\d+) kredi', l)] if m]
sonra = [int(m.group(1)) for l in L if ' tarama ' in l and 'mf20' in l for m in [re.search(r'~(\d+) kredi', l)] if m]
f = lambda x: f"{len(x)} tarama, ort {st.mean(x):.0f}" if x else "veri yok"
print("ÖNCE (filtresiz):", f(once[-48:])); print("SONRA (min_faves:20):", f(sonra))
if once and sonra: print(f"fark %{(st.mean(sonra) / st.mean(once[-48:]) - 1) * 100:+.0f}")
