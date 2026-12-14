#!/usr/bin/env python3
"""BAĞIMSIZ DOĞRULUK DENETÇİSİ (kural 221, Enes 14.12 21:49: 'yetmez, genel analizlerimizde yanlış olmamalı').
Kör okur SESİ denetler; bu araç İÇERİĞİ denetler. Her analiz (tweet, uzun yazı, yanıt taslağı, Enes'e analiz notu,
portföy notu) yayından/gönderimden önce yazım sürecini HİÇ görmemiş ayrı bir Agent'a gider. Agent her iddiayı
kaynak notlarına ve gerekirse web'e karşı sınar. Geçmiş hata sınıflarımız (HATA_GUNLUGU) denetim listesidir.

  python3 invest/denetci.py istem < metin           -> Agent'a (general-purpose, YENİ, bağlamsız) verilecek istem
  python3 invest/denetci.py kaydet "<Agent çıktısı>" < metin -> Agent'ın ÇIKTISI AYNEN kaydedilir (özetlenmez, düzeltilmez)
  python3 invest/denetci.py kontrol < metin         -> yayin_kontrol.sh çağırır: bu metin için 3 saat içinde TEMIZ kayıt yoksa DUR

AKIŞ: taslak -> ONKONTROL=1 yayin_kontrol.sh (ajansız kurallar önce) -> denetci istem -> Agent -> işaretli iddia varsa: kaynakla DÜZELT ya da cümleyi SİL -> değişen metin
YENİDEN denetlenir (kayıt metnin özetine bağlı; metin değişince eski kayıt geçmez) -> kaydet -> kör okur -> kapı.
Denetçinin görmediği metne kayıt yazılmaz. En çok 2 düzeltme turu; geçmezse konu atlanır ya da Enes'e taslak gider.
Muaf: REGRESYON=1 (gerileme testi); şablon türleri HAFIF (BILANCO-RAKAM, GUNUN-OLAYLARI, BEKLENTI, KEYLEVELS, VADELI; Enes 14.12 21:58)."""
import hashlib, json, os, re, sys, time, datetime as dt

D = os.path.dirname(os.path.abspath(__file__))
KAYIT = os.path.join(D, "alt_veri", "denetci.jsonl")
# Enes 14.12 21:58 "tut": veri aracından gelen şablon tweetler tam denetimden muaf (rakam_kontrol + kapsam_kontrol yine çalışır)
HAFIF = {"BILANCO-RAKAM", "GUNUN-OLAYLARI", "BEKLENTI", "KEYLEVELS", "VADELI"}
ETIKET = ["YANLIS", "DESTEKSIZ", "KAPSAM", "ESKI", "ETIKET", "BIRIM", "CIKARIM", "BAGLAM", "TEK-KAYNAK", "GORUS"]


def ozet(t): return hashlib.sha256(re.sub(r"\s+", " ", t).strip().encode()).hexdigest()[:20]


def kaynak_notlari(metin, gun=2, sinir=14000):
    """Bugünün ve dünün arama_ozet bloklarından tweetteki $TICKER'ları ya da anahtar kelimeleri içerenler."""
    try:
        oz = open(os.path.join(D, "alt_veri", "arama_ozet.md"), encoding="utf-8").read()
    except FileNotFoundError:
        return "(kaynak notu yok)"
    simdi = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
    gunler = {(simdi - dt.timedelta(days=i)).strftime("%d.%m") for i in range(gun)}
    tk = set(re.findall(r"\$[A-Z]{1,6}", metin))
    kel = {w.lower() for w in re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]{6,}", metin)}
    sec = []
    for blok in re.split(r"\n(?=## )", oz):
        if blok[3:8] not in gunler: continue
        b = blok.lower()
        if any(t.lower() in b for t in tk) or sum(1 for w in kel if w in b) >= 3:
            sec.append(blok.strip())
    s = "\n\n".join(sec[-12:])
    return s[-sinir:] if s else "(bu konuda bugün/dün kaynak notu yok — her iddiayı web'de sına)"


def kalici_baglam():
    try:
        j = json.load(open(os.path.join(D, "baglam.json"), encoding="utf-8"))
        return "\n".join(f"- {m['ad']}: {m.get('bilgi', '')}" for m in j.get("maddeler", []) if m.get("bilgi"))
    except Exception:
        return "(yok)"


def istem(metin):
    bugun = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).strftime("%d.%m.%Y %H:%M TSİ")
    return f"""Sen bağımsız bir doğruluk denetçisisin. Bir Türkçe borsa hesabının yayından önceki metnini denetliyorsun.
Metni sen yazmadın; yazanın gerekçesini bilmiyorsun. Görevin metindeki HER olgu iddiasını ve HER rakamı sınamak.
Ses/üslup YARGILAMA; yalnız doğruluk. Bugün: {bugun}.

Elinde: (1) yazarın kaynak notları, (2) hesabın kalıcı bağlam bilgileri. Notta olmayan ya da notla çelişen her iddiayı
WebSearch/WebFetch ile birincil ya da güvenilir kaynakta kontrol et (şirket açıklaması, SEC, kurumun kendi raporu,
Reuters/Bloomberg/CNBC, veri sağlayıcının kendi sayfası). Notlara körü körüne güvenme: notun kendisi de yanlış ya da
kısaltılmış olabilir (geçmişte 'NAND spot' notu aslında yalnız 512Gb TLC wafer spotuydu).

HESABIN GEÇMİŞ HATALARI (bunlara özellikle bak):
- KAPSAM: alt kalemin rakamı bütün gibi yazıldı (tek ürünün spot fiyatı 'NAND fiyatları' diye; bir segment şirket
  geliri gibi; bir bölge dünya gibi; tek kurumun tahmini 'beklenti/konsensüs' gibi; spot = sözleşme gibi).
- ESKI: olmuş bir olay hâlâ bekleniyor gibi yazıldı ('10-Q gelirse' ama 10-Q çoktan verilmişti); eski haberin
  ifadesi bugünün durumu sanıldı. Bekleyen/olan her olayın BUGÜNKÜ durumunu kontrol et.
- BAGLAM: makro yön ters yazıldı (Fed artırım döngüsündeyken 'faiz indirimini kolaylaştırır').
- ETIKET: GAAP/düzeltilmiş, yıllık/çeyreklik, tahmin/gerçekleşen, nominal/reel, mali yıl/takvim yılı karıştı.
- CIKARIM: tek kapanış 'teyit' sayıldı; korelasyon neden gibi yazıldı; rakam sonucu taşımıyor; kıyas tabanı yanlış.
- Kaynak satırında gerçekte okunmamış kaynak.

DENETİM LİSTESİ (her iddia için):
YANLIS     rakam/olgu kaynakla çelişiyor
DESTEKSIZ  ne notta ne güvenilir kaynakta bulundu
KAPSAM     rakam doğru ama ölçtüğü şeyden geniş/dar yazılmış (ürün, segment, bölge, spot/sözleşme, kurum vs konsensüs)
ESKI       olayın bugünkü durumu farklı (oldu/iptal/değişti) ya da rakam güncellendi
ETIKET     GAAP/düzeltilmiş, YoY/QoQ, tahmin/gerçekleşen, dönem, para birimi karışık
BIRIM      milyon/milyar, %/puan, bp, acre/dönüm, aritmetik hata (hesapları kendin yap)
CIKARIM    sonuç cümlesi rakamlardan çıkmıyor ya da aşırı genelliyor
BAGLAM     kalıcı bağlamla çelişiyor (aşağıda)
TEK-KAYNAK söylenti/iddia doğrulanmış gibi yazılmış; tek ve zayıf kaynağa dayanıyor
GORUS      (Enes 15.12) görüş/hüküm cümlesi ('Bence', 'beğendim', 'zayıf', 'X'e oynanıyor') yanlış bakış açısıyla kurulmuş:
           metindeki ya da notlardaki rakamlarla çelişiyor; notlardaki en güçlü karşı veri (iyimser/kötümser satırları) görüşü
           açıkça çürütüyor ama yok sayılmış; asıl belirleyici kalem atlanıp ikincil kaleme hüküm verilmiş; ya da hüküm hisse
           tepkisinden çıkarılmış. Görüşe katılmaman yetmez: yalnız veriyle gösterilebilen hatayı yaz, doğrusunu tek cümleyle öner.

KALICI BAĞLAM (doğru kabul et; değiştiğine dair güçlü kaynak bulursan BAGLAM ile belirt):
{kalici_baglam()}

YAZARIN KAYNAK NOTLARI (bugün/dün):
<<<NOT
{kaynak_notlari(metin)}
NOT>>>

DENETLENECEK METİN:
<<<
{metin.strip()}
>>>

Cevap biçimi (başka bir şey yazma). Sorun yoksa ilk satır tek kelime: TEMIZ
Sorun varsa her biri için bir satır:
<ETİKET>: <metindeki ilgili ifade> | <doğrusu ya da eksik olan, kaynağıyla, en çok 25 kelime>
Son satır: KONTROL EDİLEN: <kaç iddia> | WEB: <kaç arama>"""


def kayitlar():
    try:
        return [json.loads(l) for l in open(KAYIT, encoding="utf-8") if l.strip()]
    except FileNotFoundError:
        return []


def kaydet_sonuc(sonuc, metin):
    sonuc = sonuc.strip()
    temiz = sonuc.upper().startswith("TEMIZ") and not any(re.match(rf"^\s*{e}\s*:", l) for l in sonuc.splitlines() for e in ETIKET)
    os.makedirs(os.path.dirname(KAYIT), exist_ok=True)
    with open(KAYIT, "a", encoding="utf-8") as f:
        f.write(json.dumps({"z": time.time(), "ozet": ozet(metin), "temiz": temiz, "sonuc": sonuc, "metin": metin.strip()[:1500]}, ensure_ascii=False) + "\n")
    print("denetçi kaydı", ozet(metin), "TEMIZ" if temiz else "SORUNLU")
    return temiz


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit()
    metin = sys.stdin.read()
    if a[0] == "istem":
        print(istem(metin))
    elif a[0] == "kaydet":
        sonuc = a[1].strip()
        temiz = sonuc.upper().startswith("TEMIZ") and not any(re.match(rf"^\s*{e}\s*:", l) for l in sonuc.splitlines() for e in ETIKET)
        os.makedirs(os.path.dirname(KAYIT), exist_ok=True)
        with open(KAYIT, "a", encoding="utf-8") as f:
            f.write(json.dumps({"z": time.time(), "ozet": ozet(metin), "temiz": temiz, "sonuc": sonuc, "metin": metin.strip()[:1500]}, ensure_ascii=False) + "\n")
        print("denetçi kaydı", ozet(metin), "TEMIZ" if temiz else "SORUNLU")
    elif a[0] == "kontrol":
        if os.environ.get("REGRESYON") == "1":
            print("DENETÇİ: gerileme testi, muaf"); sys.exit(0)
        if os.environ.get("TUR", "").upper() in HAFIF:
            print(f"DENETÇİ: {os.environ['TUR']} şablon türü, hafif yol (rakam + kapsam kontrolü)"); sys.exit(0)
        o = ozet(metin); son = [k for k in kayitlar() if k["ozet"] == o and time.time() - k["z"] < 3 * 3600]
        if not son:
            print("  DENETÇİ HATA (kural 221): bu metin bağımsız doğruluk denetçisinden geçmedi. "
                  "python3 invest/denetci.py istem < metin -> yeni Agent -> kaydet. Metin değiştiyse yeniden denetlet."); sys.exit(1)
        k = son[-1]
        if not k["temiz"]:
            print("  DENETÇİ HATA (kural 221): denetçi sorun buldu, düzelt ve yeniden denetlet:")
            for l in k["sonuc"].splitlines():
                if any(l.strip().startswith(e) for e in ETIKET): print("   ", l.strip()[:220])
            sys.exit(1)
        print("DENETÇİ TAMAM"); sys.exit(0)
