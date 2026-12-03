#!/usr/bin/env python3
"""KURAL 172 KREDİ: sabit görev başlangıcı TEK çağrı (eskiden 3-5 ayrı Bash).
Kullanım: python3 invest/gorev_basi.py <sonraki.py anahtarı> <bu sohbetin session_id> [HESAP]
Yapar: git pull -> AKTIF kontrol -> oturum.py kontrol -> DURDUR -> sonraki.py zincir parametreleri (send_later için at/ad)
-> görev dosyası (gorevler/<anahtar>.md) -> _ORTAK.md ÇEKİRDEK -> bugünkü tweet sayısı/son tweet saati.
Çıkış 2 = HİÇBİR ŞEY YAPMA (aktif değil / oturum DUR / DURDUR). Kurallar değişmez; yalnız okumalar birleşir."""
import sys, os, re, subprocess as sp
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
k, sid = sys.argv[1], sys.argv[2]; H = sys.argv[3] if len(sys.argv) > 3 else None
run = lambda c: sp.run(c, shell=True, cwd=R, capture_output=True, text=True)
run("git pull -q --rebase || git pull -q")
akt = re.search(r"^AKTIF: *(\S+)", open(os.path.join(D, "AKTIF_HESAP.md"), encoding="utf-8").read(), re.M).group(1)
if H and akt != H: print(f"!!! AKTIF {akt}, görev HESAP={H} -> HİÇBİR ŞEY YAPMA"); sys.exit(2)
o = run(f"python3 invest/oturum.py kontrol {sid}").stdout.strip()
if "DUR" in o.upper().split(): print(f"!!! oturum.py: {o} -> HİÇBİR ŞEY YAPMA"); sys.exit(2)
if any(l.startswith("DURDUR") for l in open(os.path.join(D, "DONGU.md"), encoding="utf-8").read().splitlines()[-40:]): print("!!! DURDUR -> DUR"); sys.exit(2)
import sonraki as _S
if k in _S.KAPALI: print(f"!!! KAPALI (186 SADE): {k} zinciri kapandı, içeriği 'veri' görevinde -> ZİNCİR KURMA, HİÇBİR ŞEY YAPMA (DONGU'ya tek satır)"); sys.exit(2)
print(f"=== KİLİT: AKTIF {akt} | oturum {o}")
s = run(f"python3 invest/sonraki.py {k}").stdout.strip().splitlines()
print("=== ZİNCİR (send_later: at + ad aynen; mesaj = görevin kendi mesajı)"); print("  " + (s[0] if s else "sonraki.py çıktı yok"))
g = os.path.join(D, "gorevler", f"{k}.md")
print(f"=== GÖREV gorevler/{k}.md"); print(open(g, encoding="utf-8").read().strip() if os.path.exists(g) else "  (dosya yok)")
ok = open(os.path.join(D, "gorevler", "_ORTAK.md"), encoding="utf-8").read()
m = re.search(r"(?s)<!-- CEKIRDEK -->(.*?)<!-- /CEKIRDEK -->", ok)
print("=== _ORTAK ÇEKİRDEK (ayrıntı: grep -n '<kural no>' invest/gorevler/_ORTAK.md)"); print(m.group(1).strip() if m else ok[:3000])
n = run("python3 invest/nobetci.py").stdout.strip().splitlines()
print("=== AKIŞ: " + (n[-1] if n else "?"))
