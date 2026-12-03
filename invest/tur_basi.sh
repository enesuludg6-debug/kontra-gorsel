#!/bin/bash
# TUR BASI TEK CAGRI (kesin kural 28, tasarruf). Kurallari DEGISTIRMEZ; tur basinda tek tek yapilan okumalari tek ciktida toplar.
# Kullanim: bash invest/tur_basi.sh [A]   (hesap etiketi, varsayilan A)
cd "$(dirname "$0")" || exit 1
H=${1:-A}
git pull -q --rebase 2>/dev/null || git pull -q
echo "=== KILIT: $(grep -m1 '^AKTIF:' AKTIF_HESAP.md) (bu gorev HESAP=$H)"
grep -qE "^AKTIF: $H[[:space:]]*$" AKTIF_HESAP.md || { echo "!!! AKTIF $H DEGIL -> HICBIR SEY YAPMA, GOREVI KAPAT"; exit 2; }
tail -n 40 DONGU.md | grep -q '^DURDUR' && { echo "!!! DURDUR VAR -> DUR"; exit 3; }
echo "=== SAAT (TSI): $(TZ=Europe/Istanbul date '+%d.%m %a %H:%M')"
# KURAL 186/187 SADE MOD (04.12'den, sade_gecis.ok varsa): eski tur zinciri kapalı, yalnız BLOK çağırır; uzun dosyalar basılmaz
if [ -f alt_veri/sade_gecis.ok ]; then
  [ "${BLOK:-0}" = 1 ] || { echo "!!! KAPALI (187): 'Otomatik paylaşım turu' zinciri kapandı, turlar BLOK içinde -> sonraki turu KURMA, hiçbir şey yapma"; exit 3; }
  d=$(TZ=Europe/Istanbul date +%Y%m%d); h=$(md5sum SADE.md | cut -c1-10)
  if [ "$(cat alt_veri/.okundu_SADE 2>/dev/null)" != "$d-$h" ]; then echo "=== SADE.md"; cat SADE.md; echo "$d-$h" > alt_veri/.okundu_SADE; else echo "=== SADE.md bugün okundu, değişmedi (gerekirse: grep -n <konu> invest/SADE.md)"; fi
  echo "=== DONGU son 8"; tail -n 8 DONGU.md | cut -c1-220
  python3 gun_ozet.py | head -4; exit 0
fi
# KURAL 172 KREDİ: KURAL_DIZINI ve DURUM yalnız DEĞİŞTİYSE ya da günün ilk çağrısında tam basılır; aksi halde son satırlar (tam metin dosyada, grep ile).
_tam() { f=$1; d=$(TZ=Europe/Istanbul date +%Y%m%d); h=$(md5sum "$f" | cut -c1-10); s="alt_veri/.okundu_$(basename "$f")"; if [ "${TAM:-0}" = 1 ] || [ "$(cat "$s" 2>/dev/null)" != "$d-$h" ]; then cat "$f"; echo "$d-$h" > "$s"; else echo "  (değişmedi, bugün tam basıldı; tam metin: cat invest/$f | grep ile ara) son $2 satır:"; tail -n "$2" "$f" | cut -c1-300; fi; }
echo "=== KURAL_DIZINI.md (TEK kural listesi; tam metin KURALLAR_TAM.md, skill dosyalarini bastan OKUMA)"; _tam KURAL_DIZINI.md 4
echo "=== DURUM.md"; _tam DURUM.md 6
echo "=== DONGU son 15"; tail -n 15 DONGU.md | cut -c1-300
echo "=== SON OTOMATIK/ENES PAYLASIM"; grep -E '^- [0-9]{2}:[0-9]{2} \([0-9.]+\) (AUTO|ENES-ISTEGI)' DONGU.md | tail -n 3 | cut -c1-120
echo "=== DERSLER (aktif + operasyon basliklari)"; sed -n '/^## AKTİF DERSLER/,/^## Gözlemler/p' DERSLER.md | grep -E '^(D|O)-0' | cut -c1-140
echo "=== BUGUN SISTEM TWEETI (kural 42)"; python3 - <<'P'
import csv,datetime as dt
n=dt.datetime.now(dt.timezone(dt.timedelta(hours=3))); g=n-dt.timedelta(hours=2)
b=g.strftime("%Y-%m-%d")
R=[r for r in csv.DictReader(open("performans_veri.csv",encoding="utf-8")) if (r["tarih"]==b and int(r["saat"][:2])>=2) or (r["tarih"]==(g+dt.timedelta(days=1)).strftime("%Y-%m-%d") and int(r["saat"][:2])<2)]
R=[r for r in R if r.get("kaynak","sistem")!="enes"]
pazar=g.weekday()>=5; alt=0 if pazar else 15; ust=8 if pazar else 20
son=(g.replace(hour=0,minute=0,second=0)+dt.timedelta(days=1,hours=2)); kalan_dk=max(0,int((son-n).total_seconds()//60))
eksik=max(0,alt-len(R)); tempo=(kalan_dk//eksik) if eksik else None
ak=sum(1 for r in R if 18<=int(r["saat"][:2])<21)
print(f"  bugun {len(R)} tweet | hedef {'hafta sonu: ust 8' if pazar else '15-20 (kural 98: yalniz guclu konu)'}{' | UST SINIR DOLDU -> tweet atma' if len(R)>=ust else ''} | kalan sure {kalan_dk} dk | {'ortalama gereken ~'+str(tempo)+' dk (aralik serbest)' if tempo else 'alt sinir tamam'}")
P
echo "=== IS DEFTERI (kural 43)"; python3 isler.py kontrol; python3 isler.py liste 2>/dev/null | head -8
echo "=== OPSIYON KONTROL (kural 39)"; python3 - <<'P'
import re,datetime as dt
n=dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
gun=[(n+dt.timedelta(days=k)).strftime("%d.%m") for k in (0,1)]
dongu=open("DONGU.md",encoding="utf-8").read()
for l in open("takvim.md",encoding="utf-8"):
    if l.startswith("|") and any(l[1:].strip().startswith(g) for g in gun) and "bilanço" in l:
        m=re.search(r"\(([A-Z]{1,5})\)",l)
        if m and not re.search(r"OPSIYON: "+m.group(1)+r"\b",dongu) and not re.search(r"\(BILANCO[^\n]*\b"+m.group(1)+r"\b",dongu): print("  EKSIK OPSIYON:",m.group(1),"->",l.split("|")[1].strip())
P
echo "=== CAGRI KONTROL (kural 40)"; python3 - <<'P'
import re,datetime as dt
n=dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
gun=[(n+dt.timedelta(days=k)).strftime("%d.%m") for k in (-1,0)]
dongu=open("DONGU.md",encoding="utf-8").read()
for l in open("takvim.md",encoding="utf-8"):
    if l.startswith("|") and any(l[1:].strip().startswith(g) for g in gun) and "bilanço" in l:
        m=re.search(r"\(([A-Z]{1,5})\)",l)
        if m and not re.search(r"CAGRI: "+m.group(1)+r"\b",dongu): print("  EKSIK CAGRI:",m.group(1),"->",l.split("|")[1].strip())
P
echo "=== DETAY KONTROL (kural 41)"; python3 - <<'P'
import re,datetime as dt
n=dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
gun=[(n+dt.timedelta(days=k)).strftime("%d.%m") for k in (-1,0)]
dongu=open("DONGU.md",encoding="utf-8").read()
for l in open("takvim.md",encoding="utf-8"):
    if l.startswith("|") and any(l[1:].strip().startswith(g) for g in gun) and "bilanço" in l:
        m=re.search(r"\(([A-Z]{1,5})\)",l)
        if m and len(re.findall(r"DETAY: "+m.group(1)+r"\b",dongu))<2: print("  EKSIK DETAY:",m.group(1),"->",l.split("|")[1].strip())
P
echo "=== ENES TASLAK (kural 69): bugun $(grep -c "($(TZ=Europe/Istanbul date +%d.%m)) ENES-TASLAK" DONGU.md)/2 (12-15 ve 21-24 dilimlerinin ilk turu gonderir; Pazar 1)"
echo "=== GELISTIRME FIKIRLERI (kural 68)"; grep -E "\| (gonderildi|oneri|kabul) \|" gelistirme_fikirleri.md | cut -c1-160; echo "  cevapsiz: $(grep -c "| gonderildi |" gelistirme_fikirleri.md)/3 | bugun gonderilen: $(grep -c "| $(TZ=Europe/Istanbul date +%d.%m) .*| gonderildi |" gelistirme_fikirleri.md)/6"
echo "=== PERIYOT"; python3 periyot.py durum | grep -E 'YAPILMALI|BEKLE' | head -n 12
echo "=== TAKVIM (bugun/yarin)"; D1=$(TZ=Europe/Istanbul date +%d.%m); D2=$(TZ=Europe/Istanbul date -d tomorrow +%d.%m); grep -E "$D1|$D2" takvim.md | head -n 15 | cut -c1-200
echo "=== GUNDEM (son 5)"; tail -n 5 gundem.md | cut -c1-250
echo "=== PIYASA (Yahoo)"; python3 - <<'E'
import urllib.request, json
for t in ["ES=F","NQ=F","^TNX","DX-Y.NYB","^GSPC","^NDX"]:
    try:
        m = json.load(urllib.request.urlopen(urllib.request.Request(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?interval=5m&range=1d", headers={"User-Agent": "Mozilla/5.0"}), timeout=10))["chart"]["result"][0]["meta"]
        p, pc = m["regularMarketPrice"], m.get("chartPreviousClose") or m.get("previousClose")
        print(f"  {t:9} {p:>10} ({(p/pc-1)*100:+.2f}%)")
    except Exception as e: print("  ", t, "hata", e)
E

# KURAL 85 ayrışma ölçüsü
{ [ -f ayrisma.py ] && python3 ayrisma.py --sessiz; } || { [ -f invest/ayrisma.py ] && python3 invest/ayrisma.py --sessiz; }

# Fiyat alarmları (teknik_ek.py, Enes 25.11 22:16)
{ [ -f teknik_ek.py ] && python3 teknik_ek.py alarm kontrol; } 2>/dev/null || { [ -f invest/teknik_ek.py ] && python3 invest/teknik_ek.py alarm kontrol; } 2>/dev/null
{ [ -f tarama.py ] && timeout 120 python3 tarama.py alarm kontrol; } 2>/dev/null || { [ -f invest/tarama.py ] && timeout 120 python3 invest/tarama.py alarm kontrol; } 2>/dev/null
