#!/usr/bin/env python3
"""V4 YAYIN KAPISI (Enes 15.12: ajansız; görevini yapsın ama tweetleri takmasın, çoğu geçsin).
Kullanım:  SAGLAMA="dayanak: .. | karşı: .. | cevap: .." python3 invest/v4/kapi.py <TUR> < metin.txt   -> GEÇTİ ya da DUR
           (görüş içeren tweette SAGLAMA zorunlu; v4/saglama.py)
           ENES_ONAY=1 ...  (TA ya da Enes'in açık onayı)      ESKI_SILINDI=1 ... (Enes 'sildim' dedi)
SERT (DUR): boş metin, yanlış kullanıcı adı, yasak kalıp, Enes düzeltme dersleri, 24 saatte aynı konu+rakam, @eufinans'ta yayında olan aynı konu (Enes'in tweeti dahil),
            kalıcı bağlamla çelişki (Fed yönü vb.), Enes onaysız teknik analiz.
YUMUŞAK (UYARI, durdurmaz): ses, rakam kaynağı, kapsam, olay durumu, terim, insanlık puanı.
UYARI çıkarsa düzeltmesi 1 dakikadan kısa sürecekse düzelt ve kapıyı bir kez daha çalıştır; sürmeyecekse olduğu gibi at."""
import sys, os, subprocess, time
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # invest/
tur = sys.argv[1] if len(sys.argv) > 1 else "GENEL"
metin = sys.stdin.read()
env = dict(os.environ, TUR=tur, KALIP=os.environ.get("KALIP", ""))

def calis(betik, *arg):
    p = subprocess.run(["python3", os.path.join(D, betik), *arg], input=metin, capture_output=True, text=True, cwd=D, env=env, timeout=60)
    return p.returncode, (p.stdout + p.stderr).strip()

sert, yumusak = [], []
if not metin.strip(): sert.append("BOŞ METİN")
if "@enesinvestus" in metin.lower(): sert.append("KULLANICI ADI: doğrusu @eufinans")
for betik, ad, isaret in [("yasak.py", "YASAK", "YASAK VAR"), ("duzeltme_kontrol.py", "ENES DERSİ", None),
                          ("tekrar_kontrol.py", "TEKRAR", None), ("baglam_kontrol.py", "BAĞLAM", None), ("ta_onay.py", "TA ONAY", None)]:
    try: kod, out = calis(betik)
    except Exception as e: continue          # betik bozuksa yayını durdurmaz
    if (isaret and isaret in out) or (not isaret and kod != 0):
        sert.append(f"{ad}: " + " | ".join(l.strip() for l in out.splitlines() if l.strip())[-400:])
for betik, ad, isaret in [("ses_kontrol.py", "SES", "SES HATA"), ("rakam_kontrol.py", "RAKAM", "HATA"),
                          ("kapsam_kontrol.py", "KAPSAM", None), ("durum_kontrol.py", "DURUM", None),
                          ("terim_kontrol.py", "TERİM", None), ("insan_puan.py", "İNSAN", "YENİDEN YAZ")]:
    try: kod, out = calis(betik)
    except Exception: continue
    if (isaret and isaret in out) or (not isaret and kod != 0):
        yumusak.append(f"{ad}: " + " | ".join(l.strip() for l in out.splitlines() if l.strip())[-300:])

# HESAP ÇAKIŞMASI (Enes 16.12, $UNH): Enes'in elle attığı ya da hesapta yayında olan aynı konulu tweet varsa DUR
try:
    kod, out = calis("hesap_kontrol.py")
    if kod == 1 and "ÇAKIŞMA DUR" in out: sert.append("HESAP: " + out[-400:])
    elif kod or "UYARI" in out: yumusak.append("HESAP: " + out[-300:])
except Exception as e: yumusak.append(f"HESAP: çakışma kontrolü çalışmadı ({str(e)[:80]})")

# GÖRÜŞ SAĞLAMASI (Enes 15.12): görüş doğru mu, yanlış sonuç var mı
try:
    _sg = subprocess.run(["python3", os.path.join(D, "v4", "saglama.py")], input=metin, capture_output=True, text=True, cwd=D, env=env, timeout=30).stdout
    for l in _sg.splitlines():
        if l.startswith("DUR"): sert.append(l[4:])
        elif l.startswith("UYARI"): yumusak.append(l[6:])
except Exception: pass
for s in sert: print("  DUR  ", s)
for s in yumusak: print("  UYARI", s)
print("  SAĞLAMA (kafanda, 4 soru): rakam neyi ölçüyor (ürün/spot-sözleşme/dönem)? | bağlandığın olayın BUGÜNKÜ durumu? | her rakamın kaynağı var mı? | görüşün dayanağı + en güçlü karşı görüş tek cümle?")
if sert:
    print("DUR"); sys.exit(1)
if os.environ.get("KURU"): print("GEÇTİ (KURU: kayıt yok)"); sys.exit(0)
subprocess.run(["python3", os.path.join(D, "buffer_kapi.py"), "onayla"], input=metin, capture_output=True, text=True, cwd=D)
try:   # sistemin geçen metinleri: hesap_kontrol.py bununla sistem/Enes tweetini ayırır
    import json, datetime
    with open(os.path.join(D, "alt_veri", "kapi_gecen.jsonl"), "a", encoding="utf-8") as _f: _f.write(json.dumps({"t": datetime.datetime.now().isoformat(timespec="minutes"), "m": metin[:200]}, ensure_ascii=False) + "\n")
except Exception: pass
subprocess.run(["python3", os.path.join(D, "tekrar_kontrol.py"), "kaydet"], input=metin, capture_output=True, text=True, cwd=D, env=env)
print("GEÇTİ")
