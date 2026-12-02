#!/usr/bin/env python3
"""KURAL 123-B (Enes 29.11 10:32 "pc'de açamam, çözüm bul"): tarayıcısız iç insanlaştırma ölçüsü.
Taslağı Enes'in gerçek tweetlerinin (SES_ORNEKLERI.md) biçem ölçüleriyle kıyaslar; yapay zekâ izlerini sayar.
  python3 invest/insan_puan.py < metin   -> PUAN 0-100 + düzeltme listesi (70 altı: yeniden yaz)"""
import re, sys, statistics as st, os

D = os.path.dirname(os.path.abspath(__file__))

def cumleler(t):
    return [c.strip() for c in re.split(r'(?<=[.!?])\s+|\n+', t) if len(c.strip().split()) >= 2]

def olc(t):
    cs = cumleler(t); n = [len(c.split()) for c in cs] or [0]
    l = t.lower()
    return dict(
        ort=st.mean(n), sapma=st.pstdev(n) if len(n) > 1 else 0, uzun=sum(x > 22 for x in n),
        isimfiil=len(re.findall(r'\w+(ması|mesi|ılması|ilmesi|ulması|ülmesi)\b', l)) / max(len(t.split()), 1) * 100,
        parantez=t.count('('), noktalivirgul=t.count(';'), iki_nokta=len(re.findall(r'\w:\s', t)),
        biz=len(re.findall(r'\b(biz|bizi|bizim|gördük|görmüştük|bakalım|ben|bence)\b|\w+(dük|dık|duk|dik|tük|tık|tuk|tik)\b', l)),
        n=len(cs))

def enes_taban():
    try:
        s = open(os.path.join(D, 'SES_ORNEKLERI.md')).read()
        orn = re.findall(r'\]\s*(.+)', s)
        return olc('\n'.join(orn)) if orn else None
    except Exception:
        return None

t = sys.stdin.read(); m = olc(t); b = enes_taban() or dict(ort=12, sapma=6)
puan, oneri = 100, []
if m['ort'] > b['ort'] * 1.35: puan -= 20; oneri.append(f"cümleler uzun (ort {m['ort']:.1f} kelime, Enes {b['ort']:.1f}); böl")
if m['n'] >= 4 and m['sapma'] < 3: puan -= 15; oneri.append(f"cümle boyları tekdüze (sapma {m['sapma']:.1f}); bir kısa vurucu cümle ekle (2-5 kelime)")
if m['uzun']: puan -= 8 * m['uzun']; oneri.append(f"{m['uzun']} cümle 22 kelimeyi aşıyor")
if m['isimfiil'] > 3: puan -= 10; oneri.append(f"'-ması/-mesi' isim-fiil yoğun (%{m['isimfiil']:.1f}); fiille kur ('düşürülmesi bekleniyor' -> 'düşürecekler')")
if m['parantez'] > 2: puan -= 8; oneri.append(f"{m['parantez']} parantez; en çok 1-2 terim açıklaması")
if m['noktalivirgul']: puan -= 6 * m['noktalivirgul']; oneri.append("noktalı virgül yazı dili; nokta ya da 've' kullan")
if m['iki_nokta'] > 1: puan -= 6; oneri.append("iki nokta ile sunum; düz cümle kur")
if m['biz'] == 0 and m['n'] >= 3: puan -= 10; oneri.append("okurla bağ yok: 'gördük', 'bizi ilgilendiren', 'ben' gibi insan öznesi yok ('bence' kural 169 ile sınırlı)")
puan = max(0, puan)
print(f"İNSAN PUANI {puan}/100 (ort {m['ort']:.1f} kelime, sapma {m['sapma']:.1f}, cümle {m['n']})")
for o in oneri: print("  -", o)
print("GEÇTİ" if puan >= 70 else "YENİDEN YAZ (kural 123-B)")
sys.exit(0 if puan >= 70 else 1)
