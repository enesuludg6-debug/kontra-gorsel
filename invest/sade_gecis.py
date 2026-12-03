#!/usr/bin/env python3
"""KURAL 186 SADE geçişi. 04.12 sabah kontrolünde BİR KEZ çalışır (tekrar çalışırsa hiçbir şey yapmaz).
- gorevler/tur_kisa.md -> arsiv/tur_kisa_0312.md, gorevler/tur_sade.md -> gorevler/tur_kisa.md
- _ORTAK.md ÇEKİRDEK bloğu -> SADE.md'ye yönlendiren kısa blok (eski blok arsiv/ortak_cekirdek_0312.md)
- DURUM.md ve _ORTAK.md'deki BUGÜNLÜK KURAL 03.12 / 03.12-B blokları kaldırılır (arsive yazılır)
Sonra: `python3 invest/sonraki.py veri` ile veri zinciri send_later kurulur (yoksa)."""
import os, re, shutil, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); AR = os.path.join(D, "arsiv"); os.makedirs(AR, exist_ok=True)
isaret = os.path.join(D, "alt_veri", "sade_gecis.ok")
if os.path.exists(isaret): print("SADE geçişi zaten yapılmış:", open(isaret).read().strip()); raise SystemExit
if dt.date.today().isoformat() < "2026-12-04": print("SADE geçişi 04.12'de çalışır (bugün değil)."); raise SystemExit
g = os.path.join(D, "gorevler")
shutil.copy(os.path.join(g, "tur_kisa.md"), os.path.join(AR, "tur_kisa_0312.md"))
shutil.copy(os.path.join(g, "tur_sade.md"), os.path.join(g, "tur_kisa.md"))
o = open(os.path.join(g, "_ORTAK.md"), encoding="utf-8").read()
m = re.search(r"(?s)<!-- CEKIRDEK -->(.*?)<!-- /CEKIRDEK -->", o)
if m:
    open(os.path.join(AR, "ortak_cekirdek_0312.md"), "w", encoding="utf-8").write(m.group(1))
    yeni = ("\n# ÇEKİRDEK (KURAL 186 SADE, 04.12): kurallar invest/SADE.md (tek sayfa) + TANIM.md. Bu dosyanın geri kalanı ARŞİVDİR, okunmaz; gerekirse grep.\n"
            "1. BAŞLA: `python3 invest/gorev_basi.py <anahtar> <session_id> <HESAP>`; çıkış 2 -> hiçbir şey yapma (kilit/DURDUR/KAPALI).\n"
            "2. Görev dosyasındaki adımları yap; tweet çıkarsa SADE.md + kapı (yayin_kontrol.sh) + KUTU yolu.\n"
            "3. Enes düzeltirse `python3 invest/olcum.py geri ekle ...`; iş bitince commit + push.\n")
    o = o.replace(m.group(0), "<!-- CEKIRDEK -->" + yeni + "<!-- /CEKIRDEK -->")
def bugunluk_sil(yol):
    t = open(yol, encoding="utf-8").read()
    bl = re.findall(r"(?m)^> BUGÜNLÜK KURAL 03\.12.*$", t)
    if bl:
        open(os.path.join(AR, "bugunluk_0312.md"), "a", encoding="utf-8").write("\n".join(bl) + "\n")
        t = re.sub(r"(?m)^> BUGÜNLÜK KURAL 03\.12.*\n?", "", t)
    return t
open(os.path.join(g, "_ORTAK.md"), "w", encoding="utf-8").write(o)
t1 = bugunluk_sil(os.path.join(g, "_ORTAK.md")); open(os.path.join(g, "_ORTAK.md"), "w", encoding="utf-8").write(t1)
t2 = bugunluk_sil(os.path.join(D, "DURUM.md")); open(os.path.join(D, "DURUM.md"), "w", encoding="utf-8").write(t2)
tu = os.path.join(g, "tur.md"); tt = open(tu, encoding="utf-8").read()
open(tu, "w", encoding="utf-8").write("> !!! KURAL 187 (04.12): 'Otomatik paylaşım turu' zinciri KAPALI. Bu dosyayı bir tur mesajıyla açtıysan HİÇBİR ŞEY YAPMA, sonraki turu KURMA; DONGU'ya tek satır yaz, bitir. Turlar artık gorevler/blok.md içinde.\n\n" + tt)
open(isaret, "w").write(dt.datetime.now().isoformat(timespec="minutes"))
print("SADE GEÇİŞİ TAMAM. Şimdi: `python3 invest/sonraki.py blok` -> send_later (list_triggers'ta 'Sabit: blok' yoksa) + devir.py kaydet. Kapalı zincirler ve eski tur ilk tetiklenişinde kendini kapatır.")
