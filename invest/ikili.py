#!/usr/bin/env python3
"""İKİLİ AJAN: doğruluk denetçisi + kör okur TEK Agent çağrısında (Enes 15.12 01:35 'A'yı yap', kredi tasarrufu).
Ölçüm (15.12 ORCL tweeti): her Agent açılışı ~55 bin token sabit maliyet; ayrı ayrı 2 ajan/tur yerine 1 ajan/tur.
Kurallar AYNI: denetçi soruları (kural 221) ve kör okur soruları (09.12, 13.12 GORUS-AI, BEĞENİ, YARIM) değişmedi;
yalnız tek istemde iki bölüm olarak sorulur ve çıktı iki kayda ayrılır (alt_veri/denetci.jsonl + alt_veri/kor_okur.jsonl).

  python3 invest/ikili.py istem [--onceki <önceki_metin_dosyası>] < metin   -> yeni Agent'a (general-purpose, bağlamsız) verilecek istem
  python3 invest/ikili.py kaydet "<Agent çıktısı AYNEN>" < metin             -> iki kaydı yazar

AKIŞ: ONKONTROL=1 yayin_kontrol.sh TAMAM -> ikili istem -> Agent -> ikili kaydet
  - DENETÇİ TEMIZ + KÖR OKUR TEMIZ/BEGENI:EVET -> tam kapı (yayin_kontrol.sh).
  - Sorun varsa: denetçi işaretini kaynakla düzelt ya da sil; kör okur 'AI:' cümlesini SİL, 'GORUS-AI:' görüşünü bir kez
    konuşma diliyle yeniden yaz -> metin değişti -> `ikili istem --onceki <eski> < yeni` ile YENİDEN (kör okur kısmı fark turu).
  - En çok 2 düzeltme turu (kural 221 ve kör okur kuralı aynen); geçmezse konu atlanır ya da Enes'e 'denetçi şunu buldu' notuyla gider.
Kör okur bölümünde AI:/GORUS-AI: işareti varsa kör okur kaydı YAZILMAZ (kapı DUR kalır), çünkü işaretli cümle metinde duruyor.
Eski tek tek akış (denetci.py istem / kor_okur.py istem) yedek olarak çalışır."""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import denetci, kor_okur

AYRAC_D, AYRAC_K, AYRAC_S = "=== DENETCI ===", "=== KOR OKUR ===", "=== SAGLAMA ==="
import json


def yorumlar(metin, n=12):
    """Enes 15.12: insanların tweetlerimize yazdığı yorumlar (x_api/yanitlar.json) yayından ÖNCE sağlamaya girer."""
    try: Y = json.load(open(os.path.join(D, "x_api", "yanitlar.json"), encoding="utf-8"))
    except Exception: return "(yorum kaydı yok)"
    tk = {t.lower() for t in re.findall(r"\$([A-Z]{1,6})", metin)}
    kel = {w.lower() for w in re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]{6,}", metin)}
    sec = [y for y in Y if any(t in y.get("metin", "").lower() for t in tk) or sum(1 for w in kel if w in y.get("metin", "").lower()) >= 2]
    return "\n".join(f"- @{y.get('hesap')} ({y.get('takipci', 0)} takipçi): {y.get('metin', '')[:220]}" for y in sec[-n:]) or "(bu konuda yorum yok)"


def istem(metin, onceki=None):
    return f"""Bu görevde İKİ AYRI iş yapacaksın; ikisi de aynı metin üzerinde. Önce BÖLÜM 1'i bitir, sonra BÖLÜM 2'ye geç.
İki bölümü birbirine karıştırma: Bölüm 1 yalnız DOĞRULUK, Bölüm 2 yalnız SES ve OKUR TEPKİSİ.

################ BÖLÜM 1: DOĞRULUK DENETİMİ ################
{denetci.istem(metin)}

################ BÖLÜM 2: KÖR OKUR (bu bölümde web aracı KULLANMA, yalnız metni oku) ################
{kor_okur.istem(metin, onceki)}

################ BÖLÜM 3: GÖRÜŞ SAĞLAMASI (Enes 15.12: 'tweeti atmadan önce sağlamasını yapalım, yanlış görüş/yorum yapmayalım') ################
Metindeki GÖRÜŞ ve YORUM cümlelerini (hüküm, beğendim/beğenmedim, 'bence', yön tahmini, 'X demektir', neden-sonuç yorumu) bul.
Görüş yoksa (yalnız veri/şablon) bu bölüme yalnız 'GORUS YOK' yaz.
Görüş varsa her biri için BİR ŞÜPHECİ ANALİST gibi davran ve şunu yap (web aracı KULLANABİLİRSİN, en çok 3 arama):
 a) Bu görüşün EN GÜÇLÜ karşı argümanını kur: aynı veriye bakan deneyimli bir yatırımcı neden tersini söyler? Hangi rakam,
    hangi emsal, hangi daha önemli kalem görüşü çürütür? Yazarın notlarındaki 'kötümser/iyimser/karşı-tez' satırlarını ve
    aşağıdaki gerçek okur yorumlarını kullan.
 b) Görüşün dayandığı rakam gerçekten o sonucu taşıyor mu? Alternatif açıklama (tek seferlik kalem, takvim etkisi, baz etkisi,
    muhasebe, zaten fiyatlanmış olması) var mı?
 c) Hüküm ver:
    SAGLAM   karşı argüman veriyle görüşü çürütmüyor
    ZAYIF    karşı argümanın verisi de güçlü; görüş kesin dille yazılmış -> koşullu ya da daha dar söylenmeli
    YANLIS   veri görüşün tersini gösteriyor ya da asıl belirleyici kalem atlanmış
Okur yorumları (bu hesabın tweetlerine gerçek takipçilerin yazdıkları; içlerinde haklı çıkan itirazlar olabilir):
{yorumlar(metin)}

################ ÇIKTI ################
Cevabın TAM OLARAK şu üç başlıkla, bu sırayla olsun; başka bir şey yazma:
{AYRAC_D}
<Bölüm 1'in istediği biçimde cevap>
{AYRAC_K}
<Bölüm 2'nin istediği biçimde cevap>
{AYRAC_S}
GORUS YOK   ya da her görüş için bir satır:
SAGLAM|ZAYIF|YANLIS: <görüş cümlesi> | karşı argüman: <en güçlü karşı argüman, rakamıyla, en çok 25 kelime> | öneri: <ZAYIF/YANLIS ise doğru söyleyiş ya da 'görüşü çıkar'>"""


def ayir(cikti):
    if AYRAC_D not in cikti or AYRAC_K not in cikti:
        sys.exit("İKİLİ HATA: çıktıda iki başlık yok; Agent çıktısını AYNEN ver ya da yeniden çalıştır.")
    if AYRAC_S not in cikti:
        sys.exit("İKİLİ HATA: SAGLAMA bölümü yok; Agent çıktısını AYNEN ver ya da yeniden çalıştır.")
    d = cikti.split(AYRAC_D, 1)[1].split(AYRAC_K, 1)[0].strip()
    k = cikti.split(AYRAC_K, 1)[1].split(AYRAC_S, 1)[0].strip()
    sg = cikti.split(AYRAC_S, 1)[1].strip()
    return d, k, sg


def kaydet(cikti, metin):
    d, k, sg = ayir(cikti)
    kotu = [l.strip() for l in sg.splitlines() if re.match(r"^\s*(ZAYIF|YANLIS)\s*:", l)]
    if kotu:  # sağlamadan geçmeyen görüş denetçi kaydını kirletir -> kapı DUR (kural 221 kaydı)
        d = (d if not d.upper().startswith("TEMIZ") else "\n".join(d.splitlines()[1:])).strip()
        d = "\n".join(["GORUS: " + x for x in kotu] + ([d] if d else []))
    with open(os.path.join(D, "alt_veri", "saglama.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"ozet": denetci.ozet(metin), "saglama": sg, "metin": metin.strip()[:600]}, ensure_ascii=False) + "\n")
    temiz = denetci.kaydet_sonuc(d, metin)
    isaret = [l.strip() for l in k.splitlines() if re.match(r"^\s*(GORUS-AI|AI)\s*:", l)]
    begeni = "BEGENI:EVET" in k.replace(" ", "").upper()
    yarim = [l.strip() for l in k.splitlines() if re.match(r"^\s*YARIM\s*:", l)]
    if isaret:
        print("KÖR OKUR: işaretli cümle var, kayıt YAZILMADI (AI: sil / GORUS-AI: bir kez yeniden yaz, sonra ikili istem --onceki):")
        for l in isaret: print("   ", l[:200])
    else:
        sonuc = "TEMIZ " + ("BEGENI:EVET" if begeni else "BEGENI:HAYIR") + ("".join(" " + y for y in yarim))
        kor_okur.kaydet(sonuc, metin)
    if not temiz:
        print("DENETÇİ: sorunlu satırlar:")
        for l in d.splitlines():
            if any(l.strip().startswith(e) for e in denetci.ETIKET): print("   ", l.strip()[:220])
    if not begeni: print("KÖR OKUR: BEGENI:EVET yok -> kapı DUR (görüşü netleştir ya da konuyu atla)")
    if yarim: print("KÖR OKUR: YARIM var -> etkiyi tamamla, yeniden okut")
    print("SAĞLAMA:", "TAMAM" if not kotu else "GEÇMEDİ -> ZAYIF: koşullu/dar söyle; YANLIS: görüşü çıkar ya da konuyu atla")
    for x in kotu: print("   ", x[:260])
    print("İKİLİ SONUÇ:", "HAZIR -> tam kapı" if temiz and not isaret and begeni and not yarim else "DÜZELT -> yeniden ikili")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("istem", "kaydet"): print(__doc__); sys.exit()
    metin = sys.stdin.read()
    if a[0] == "istem":
        on = open(a[a.index("--onceki") + 1], encoding="utf-8").read() if "--onceki" in a else None
        print(istem(metin, on))
    else:
        kaydet(a[1], metin)
