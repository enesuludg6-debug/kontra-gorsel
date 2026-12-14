#!/usr/bin/env python3
"""HESAP NÖBETÇİSİ (Enes 14.12 22:35: 'başka hesaba geçtiğimde de devir otomatik olsun').
Her Claude hesabında bir kez kurulan 'Hesap nöbetçisi (KITAP3)' sabit görevi 2 saatte bir YENİ oturumda bunu çalıştırır.
  python3 invest/hesap_nobet.py        -> BEKLE | DEVRAL | ONAR   (son satır karar)
  python3 invest/hesap_nobet.py gece   -> DEVAM | DUR             (Gece devri görevi: yalnız aktif hesap yeniler)
Mantık:
  - AKTIF_HESAP.md 'HESAP_ID:' = zincirleri yürüten Claude hesabı (devral.sh yazar). Bu hesap = $CLAUDE_CODE_ACCOUNT_UUID.
  - DONGU.md'nin son kaydı SESSIZ_DK'dan eskiyse ve saat 10:00-01:00 (TSİ) arasındaysa zincir ölmüş sayılır
    (kullanım sınırı dolan hesap, kapanan sohbet...).
  - Zincir ölü + aktif hesap başka hesap  -> DEVRAL (bu hesap yeni etiketle (oto) devralır)
  - Zincir ölü + aktif hesap bu hesap     -> ONAR   (aynı etiketle yeni oturum, zinciri yeniden kurar)
  - Zincir canlı                          -> BEKLE  (hiçbir şey yapma, mesaj yok)
"""
import os, re, sys, datetime as dt

D = os.path.dirname(os.path.abspath(__file__))
TZ = dt.timezone(dt.timedelta(hours=3))
SESSIZ_DK = 150  # hafta sonu nabız 2 saatte bir; 150 dk sessizlik = ölü
simdi = dt.datetime.now(TZ)
ben = os.environ.get("CLAUDE_CODE_ACCOUNT_UUID", "")
ak = open(os.path.join(D, "AKTIF_HESAP.md"), encoding="utf-8").read()
m = re.search(r"^HESAP_ID: *(\S+)", ak, re.M); aktif_hesap = m.group(1) if m else ""
etiket = (re.search(r"^AKTIF: *(\S+)", ak, re.M) or [None, "?"])[1]

if sys.argv[1:2] == ["gece"]:
    # Gece devri yalnız zincirleri yürüten hesapta çalışır; eski hesap kilidi geri almasın.
    print("DEVAM" if (not aktif_hesap or aktif_hesap == ben) else f"DUR: aktif hesap başka ({aktif_hesap[:8]}), bu hesap {ben[:8]}")
    sys.exit(0)

son = None
for l in reversed(open(os.path.join(D, "DONGU.md"), encoding="utf-8").read().splitlines()[-60:]):
    a = re.match(r"^- (\d\d)\.(\d\d) (\d\d):(\d\d)", l) or None
    b = None if a else re.match(r"^- (\d\d):(\d\d) \((\d\d)\.(\d\d)\)", l)
    if a: g, ay, s, d = a.groups()
    elif b: s, d, g, ay = b.groups()
    else: continue
    t = dt.datetime(simdi.year, int(ay), int(g), int(s), int(d), tzinfo=TZ)
    if t > simdi + dt.timedelta(days=1): t = t.replace(year=simdi.year - 1)
    son = t if son is None or t > son else son
    break
dk = int((simdi - son).total_seconds() // 60) if son else 99999
pencere = simdi.hour >= 10 or simdi.hour < 1
print(f"aktif etiket {etiket}, aktif hesap {aktif_hesap[:8] or '-'}, bu hesap {ben[:8] or '-'}, son kayıt {dk} dk önce, pencere {'içi' if pencere else 'dışı'}")
if not pencere or dk < SESSIZ_DK:
    print("BEKLE")
elif aktif_hesap and aktif_hesap != ben:
    print("DEVRAL")
else:
    print("ONAR")
