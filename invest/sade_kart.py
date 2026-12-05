#!/usr/bin/env python3
"""Sade kartlar (Enes 04.12 23:52 onay): bilanço beklentisi, opsiyon akışı (akış ekranı görünümü), blok işlem.
KURAL: görselde veri/kaynak yazısı YOK (alt satır yalnız tarih + @eufinans).
python3 sade_kart.py bilanco AVGO "9 Aralık · kapanış sonrası" "Gelir=34,9 Mr $" "Hisse başı kâr=3,83 $" --out x.jpg
python3 sade_kart.py opsiyon NVDA "4 Aralık" "138,27 $" '[["23:02","17.06.2027","145","C","4.050","7,70 mn $","%99"]]' --out z.jpg
python3 sade_kart.py akis NVDA "BLOK İŞLEM · KARANLIK HAVUZ" "97,3 mn $" "700.000 hisse · tek işlem" "Fiyat=139,07 $" "Saat=19:38 TSİ" --alt "4 Aralık" --out y.jpg
"""
import sys, os, argparse
from PIL import Image, ImageDraw, ImageFont

LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo_orj")
MONO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "JetBrainsMono[wght].ttf")
W, H = 1080, 1350
BG, INK, MUT, LINE, ACC = "#111111", "#FFFFFF", "#8C8C8C", "#2A2A2A", "#F7C548"
FD = "/usr/share/fonts/opentype/inter/"
def f(w, s): return ImageFont.truetype(FD + {"b": "Inter-Bold.otf", "s": "Inter-SemiBold.otf", "r": "Inter-Regular.otf", "m": "Inter-Medium.otf"}[w], s)

def zemin(t):
    """Enes 04.12 23:54: arka plan şirketin logo rengi; renk bilinmiyorsa (yok ya da beyaz) siyah."""
    import json
    try: r = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo_hq", "renk.json")))[t.upper()]["renk"]
    except Exception: r = None
    if not r or r.upper() in ("#FFFFFF", "#FFF"): r = BG
    rgb = tuple(int(r[i:i + 2], 16) for i in (1, 3, 5))
    acik = (0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]) / 255 > 0.62
    ink = (17, 17, 17) if acik else (255, 255, 255)
    mut = tuple(int(c * .75 + k * .25) for c, k in zip(ink, rgb))
    return r, ink, mut

def siluet(t, renk):
    """Tek renk logo; logonun içindeki beyaz boşluklar (ör. Broadcom dalgası) delik olarak kalır."""
    import numpy as np, gorsel_coklu
    a = np.array(Image.open(gorsel_coklu.yol(t)).convert("RGBA"))
    a[..., 3] = np.where(a[..., :3].min(-1) > 225, 0, a[..., 3])
    L = Image.fromarray(a); L = L.crop(L.getbbox()); a = np.array(L)
    a[..., 0], a[..., 1], a[..., 2] = renk
    return Image.fromarray(a)

def logo_plaka(im, d, t, y, h=230):
    """Logo zeminde düz, tek renk (yazı rengiyle); beyaz kutu kullanılmaz (4.3)."""
    import gorsel_coklu
    ink = zemin(t)[1]
    L = siluet(t, ink)
    s = min((W - 300) / L.width, (h * .62) / L.height); L = L.resize((int(L.width * s), int(L.height * s)), Image.LANCZOS)
    im.paste(L, (80, y + (h - L.height) // 2), L)
    return y + h

def bilanco(t, zaman, satirlar, out, alt):
    BG, INK, MUT = zemin(t); LINE = MUT
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    y = logo_plaka(im, d, t, 90)
    d.text((80, y + 80), "Bilanço beklentisi", font=f("b", 64), fill=INK)
    d.text((80, y + 165), zaman, font=f("r", 36), fill=MUT)
    y += 290
    for i, s in enumerate(satirlar):
        ad, deg = s.split("=", 1)
        d.line((80, y, W - 80, y), fill=LINE, width=2)
        d.text((80, y + 40), ad, font=f("m", 38), fill=MUT)
        d.text((80, y + 95), deg, font=f("b", 96), fill=INK)
        y += 250
    d.text((80, H - 90), alt, font=f("r", 28), fill=MUT)
    d.text((W - 80, H - 90), "@eufinans", font=f("r", 28), fill=MUT, anchor="ra")
    im.save(out, quality=94); open(out + ".sade", "w").write("sade_kart\n"); return out

def akis(t, etiket, buyuk, alt_baslik, satirlar, out, alt):
    BG, INK, MUT = zemin(t); LINE = MUT
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.text((80, 95), etiket, font=f("s", 32), fill=INK)
    y = logo_plaka(im, d, t, 160)
    d.text((80, y + 70), buyuk, font=f("b", 150), fill=INK)
    d.text((80, y + 255), alt_baslik, font=f("m", 40), fill=INK)
    y += 370
    d.line((80, y, W - 80, y), fill=LINE, width=2)
    sw = (W - 160) // max(len(satirlar), 1)
    for i, s in enumerate(satirlar):
        ad, deg = s.split("=", 1); x = 80 + i * sw
        d.text((x, y + 40), ad, font=f("r", 30), fill=MUT)
        d.text((x, y + 85), deg, font=f("b", 52), fill=INK)
    d.text((80, H - 90), alt, font=f("r", 28), fill=MUT)
    d.text((W - 80, H - 90), "@eufinans", font=f("r", 28), fill=MUT, anchor="ra")
    im.save(out, quality=94); open(out + ".sade", "w").write("sade_kart\n"); return out

def opsiyon(t, tarih, spot, rows, out):
    """Akış ekranı görünümü: başlık + sütunlu satırlar; en büyük prim üstte ve vurgulu."""
    BG2, INK, MU2 = zemin(t); BRD = MU2
    GRN, RED = "#2BD67B", "#FF5A5F"
    im = Image.new("RGB", (W, H), BG2); d = ImageDraw.Draw(im, "RGBA")
    def m(s): return ImageFont.truetype(MONO, s)
    # başlık: küçük logo plakası + ticker
    import gorsel_coklu
    L = siluet(t, INK); s = min(340 / L.width, 100 / L.height)
    L = L.resize((int(L.width * s), int(L.height * s)), Image.LANCZOS); im.paste(L, (70, 140 - L.height // 2), L)
    d.text((W - 70, 88), f"${t}", font=f("b", 64), fill=INK, anchor="ra")
    d.text((W - 70, 168), f"Hisse {spot}", font=m(30), fill=MU2, anchor="ra")
    d.text((70, 260), "OPSİYON AKIŞI", font=f("s", 30), fill=INK)
    d.text((W - 70, 260), tarih, font=f("r", 30), fill=MU2, anchor="ra")
    # toplam
    def say(p): return float(p.split()[0].replace(".", "").replace(",", "."))
    top = sum(say(r[5]) for r in rows); cp = {r[3] for r in rows}
    from decimal import Decimal, ROUND_HALF_UP
    tops = str(Decimal(str(top)).quantize(Decimal("0.01") if top < 10 else Decimal("0.1"), ROUND_HALF_UP)).replace(".", ",")
    d.text((70, 330), tops + " mn $", font=f("b", 120), fill=INK)
    d.text((70, 480), ("Call" if cp == {"C"} else "Put" if cp == {"P"} else "Toplam") + " primi", font=f("m", 36), fill=MU2)
    # tablo
    X = [70, 215, 455, 635, 1010]; HD = ["SAAT", "VADE", "KULLANIM", "ADET", "PRİM"]
    y = 580; d.line((70, y, W - 70, y), fill=BRD, width=2)
    for x, h in zip(X, HD): d.text((x, y + 24), h, font=f("s", 24), fill=MU2, anchor="ra" if h == "PRİM" else "la")
    y += 80
    for i, (saat, vade, k, cpx, adet, prim, ask) in enumerate(rows):
        renk = GRN if cpx == "C" else RED; rh = 150
        d.rounded_rectangle((60, y, W - 60, y + rh - 14), 16, fill=(0, 0, 0, 150 if i == 0 else 105))
        d.rectangle((60, y + 14, 66, y + rh - 28), fill=renk)
        cy = y + 42
        W1, M1 = "#FFFFFF", "#9AA0A6"
        d.text((X[0] + 20, cy), saat, font=m(34), fill=W1)
        d.text((X[1], cy), vade, font=m(34), fill=W1)
        d.text((X[2], cy), k, font=m(34), fill=W1)
        kw = d.textlength(k, font=m(34)); d.rounded_rectangle((X[2] + kw + 14, cy - 2, X[2] + kw + 64, cy + 42), 8, fill=renk)
        d.text((X[2] + kw + 39, cy + 20), cpx, font=f("b", 28), fill="#111111", anchor="mm")
        d.text((X[3], cy), adet, font=m(34), fill=W1)
        d.text((X[4], cy - 8), prim, font=f("b", 40), fill=renk, anchor="ra")
        d.text((X[4], cy + 44), f"ask {ask}", font=m(24), fill=M1, anchor="ra")
        y += rh
    d.text((W - 70, H - 90), "@eufinans", font=f("r", 28), fill=MU2, anchor="ra")
    im.save(out, quality=94); open(out + ".sade", "w").write("sade_kart\n"); return out

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("tur"); a.add_argument("t"); a.add_argument("arg", nargs="+")
    a.add_argument("--alt", default=""); a.add_argument("--out", required=True); x = a.parse_args()
    import json
    if x.tur == "bilanco": print(bilanco(x.t, x.arg[0], x.arg[1:], x.out, x.alt or "Analist ortalaması"))
    elif x.tur == "opsiyon": print(opsiyon(x.t, x.arg[0], x.arg[1], json.loads(x.arg[2]), x.out))
    else: print(akis(x.t, x.arg[0], x.arg[1], x.arg[2], x.arg[3:], x.out, x.alt))
