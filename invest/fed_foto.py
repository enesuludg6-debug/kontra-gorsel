#!/usr/bin/env python3
"""KURAL 184 (Enes 03.12 12:49): makro/kişi konulu tweetlerde (Fed, Hazine, CEO açıklaması) görsel = Enes'in verdiği fotoğraf
üzerine yazı: alt yarıda koyu degrade, sarı küçük üst etiket, büyük beyaz başlık, 1-2 satır alt bilgi, sağ altta hesap adı.
Kullanım: python3 invest/fed_foto.py <foto> <out> "<ETİKET>" "<başlık>" "<satır1>" ["<satır2>"]"""
import sys, glob
from PIL import Image, ImageDraw, ImageFont
def F(ad, s): return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/{ad}.otf", s)
def ciz(foto, out, etiket, baslik, s1, s2=""):
    im = Image.open(foto).convert("RGB"); W = 1280; im = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS); H = im.height
    g = Image.new("L", (1, H))
    for y in range(H): g.putpixel((0, y), int(min(1, max(0, (y - H * 0.40) / (H * 0.55))) ** 1.2 * 238))
    im = Image.composite(Image.new("RGB", (W, H), (8, 10, 14)), im, g.resize((W, H))); d = ImageDraw.Draw(im); x = 56
    y = H - (300 if s2 else 250)
    d.text((x, y), etiket, font=F("Inter-Bold", 30), fill=(245, 197, 66)); y += 48
    d.text((x, y), baslik, font=F("Inter-Bold", 66), fill=(242, 244, 248)); y += 92
    d.text((x, y), s1, font=F("Inter-Medium", 36), fill=(222, 226, 232)); y += 52
    if s2: d.text((x, y), s2, font=F("Inter-Medium", 32), fill=(165, 172, 182))
    d.text((W - 56, H - 44), "@eufinans", font=F("Inter-SemiBold", 24), fill=(140, 146, 156), anchor="rs")
    im.save(out, quality=93)
if __name__ == "__main__": ciz(*sys.argv[1:]); print("ok", sys.argv[2])
