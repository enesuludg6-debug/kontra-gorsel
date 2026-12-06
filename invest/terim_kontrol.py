#!/usr/bin/env python3
"""K7 BİR CÜMLELİK ANLAM (Enes 06.12 11:03 kabul): teknik terim geçen her tweette en az bir sade 'yani' cümlesi.
Kullanım: python3 terim_kontrol.py < metin.txt   -> 'TERIM HATA' ya da 'terim tamam'; çıkış kodu 1 = DUR.
Terim listesi aşağıda; yeni terim gelince buraya eklenir. Açıklama işaretleri: yani, demek, anlamına, kısaca,
ölçer, gösterir, denen, bahsi, korunma ya da terimin hemen ardından parantez.
"""
import re, sys

TERIMLER = [
    r"\bGEX\b", r"\bgama\b", r"\bgamma\b", r"max pain", r"\bIV\b", r"IV rank", r"örtük oynaklık", r"put/call",
    r"\bOI\b", r"açık pozisyon", r"\bsweep\b", r"\btheta\b", r"karanlık havuz", r"\bdark pool\b",
    r"\bRPO\b", r"serbest nakit akışı", r"\bFCF\b", r"\bEPS\b", r"\bCDS\b", r"\bPCE\b", r"\bVIX\b", r"\b13F\b",
    r"IV crush", r"short squeeze", r"sıkışma", r"covered call", r"\bcall\b", r"\bput\b", r"kullanım fiyatı", r"\bstrike\b",
]
ISARET = r"\byani\b|\bdemek\b|anlamına|\bkısaca\b|ölçer|gösterir|\bdenen\b|\bdiye bilinen\b|bahsi|korunma"


def kontrol(metin):
    bulunan = sorted({m.group(0) for p in TERIMLER for m in re.finditer(p, metin, re.I)})
    if not bulunan:
        return True, []
    if re.search(ISARET, metin, re.I):
        return True, bulunan
    # terimin hemen ardından parantezli açıklama: "GEX (piyasa yapıcıların ...)"
    for t in bulunan:
        if re.search(re.escape(t) + r"\S*\s*\([^)]{8,}\)", metin, re.I):
            return True, bulunan
    return False, bulunan


if __name__ == "__main__":
    ok, b = kontrol(sys.stdin.read())
    if ok:
        print("  terim tamam" + (f" ({', '.join(b)} açıklanmış)" if b else ""))
        sys.exit(0)
    print(f"  TERIM HATA (K7): {', '.join(b)} geçiyor ama sade açıklama yok. Bir 'yani ...' cümlesi ya da terimden sonra parantez ekle.")
    sys.exit(1)
