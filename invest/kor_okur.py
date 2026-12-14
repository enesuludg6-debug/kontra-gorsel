#!/usr/bin/env python3
"""KÖR OKUYUCU (Enes 09.12 13:43 '1-2 yap', fikir 1).
Kapı mekanik kalıpları yakalar; Enes'in 'çok ai' dediği cümleler ise çoğu zaman yeni kalıptır. Bu yüzden her tweet
yazım sürecini HİÇ görmemiş ayrı bir okuyucuya (Agent, bağlamsız) gider: 'hangi cümle yapay zekâ gibi?'.

  python3 invest/kor_okur.py istem < metin       -> Agent'a verilecek istem (Enes'in işaretlediği örneklerle ayarlı)
  python3 invest/kor_okur.py kaydet "TEMIZ BEGENI:EVET" < metin              -> okur temiz ve beğenir dedi
  python3 invest/kor_okur.py kaydet "SILINDI: <cümle> BEGENI:EVET" < son_metin -> işaretli cümle SİLİNDİ, son metin kaydedilir
  BEGENI:HAYIR -> kapı DUR (B, Enes 09.12 13:57). Yeniden yazılırsa yeni metin yeniden okutulur.
  python3 invest/kor_okur.py kontrol < metin     -> yayin_kontrol.sh çağırır; bu metin için 2 saat içinde kayıt yoksa HATA

AKIŞ: taslak -> ONKONTROL=1 yayin_kontrol.sh -> istem -> Agent(general-purpose, yeni, model sonnet; Enes 14.12 22:31) -> işaretli cümle varsa SİL (eşanlamlı/başka kalıp KOYMA,
ders 09.12) -> kaydet -> yayin_kontrol.sh. Muaf: BILANCO-RAKAM ve GUNUN-OLAYLARI (şablon), REGRESYON=1.
İşaretlenen her cümle alt_veri/kor_okur.jsonl'a düşer; aynı kalıp 2 kez işaretlenirse yasak.py'ye aday olur."""
import hashlib, json, os, re, sys, time

D = os.path.dirname(os.path.abspath(__file__))
KAYIT = os.path.join(D, "alt_veri", "kor_okur.jsonl")
MUAF = {"BILANCO-RAKAM", "GUNUN-OLAYLARI", "BEKLENTI"}  # BEKLENTI: Enes 14.12 22:36 + 22:39 onay: bilanço öncesi yorumsuz beklenti şablonu
VERI_TURLERI = {"BEKLENTI", "BILANCO-RAKAM", "GUNUN-OLAYLARI", "VADELI", "KEYLEVELS"}  # Enes 09.12 18:15: YARIM yalnız yorumda


def ozet(t): return hashlib.sha256(re.sub(r"\s+", " ", t).strip().encode()).hexdigest()[:20]


def ornekler(n=8):
    S = []
    try:
        for l in open(os.path.join(D, "alt_veri", "ses_testi.jsonl")):
            j = json.loads(l)
            if j.get("sistem"): S.append(j["sistem"])
    except FileNotFoundError: pass
    return S[-n:]


def cumleler(t):
    return [c.strip() for c in re.split(r"(?<=[.!?])\s+|\n+", t) if len(c.strip()) > 3]

def fark_notu(metin, onceki):
    # Enes 09.12 20:11 (B): 2. ve 3. turda AI sorusu yalnız yeni/değişen cümlelere; BEĞENİ ve YARIM yine tüm metne.
    eski = set(cumleler(onceki))
    yeni = [c for c in cumleler(metin) if c not in eski]
    liste = "\n".join(f"- {c}" for c in yeni) or "(yok)"
    return f"""
FARK TURU: Bu metnin önceki sürümü zaten okundu, işaretlenen cümleler silindi. BİRİNCİ SORUDA YALNIZ aşağıdaki YENİ ya da
DEĞİŞEN cümlelere bak; diğer cümleler önceki turda temiz bulundu, onları işaretleme. Liste '(yok)' ise birinci soruya TEMIZ yaz.
YENİ/DEĞİŞEN CÜMLELER:
{liste}
İKİNCİ ve ÜÇÜNCÜ soru tüm metin için geçerlidir.
"""

def istem(metin, onceki=None):
    ex = "\n".join(f"- {s}" for s in ornekler())
    return f"""Türkçe bir borsa hesabının X tweetini oku. Hesap sahibi insan gibi, birinci tekil, sade ve somut yazar.
Okurların 'bunu yapay zekâ yazmış' diyeceği cümleleri bul.

Sahibinin daha önce 'çok yapay zekâ gibi' diye işaretlediği cümleler (bu tür kalıplara dikkat et):
{ex}

Tipik işaretler: kısa hüküm/merak cümlesi ('X'i Y belirler.', 'Bir kısmı tutmaz.'), 'mesele X değil Y' karşıtlığı,
soyut kapanış ('risk primi ister', 'piyasa bunu fiyatlayacak'), mecaz/deyim, üçlü sıralama, cilalı geçiş cümlesi,
gereksiz özetleyen son cümle, insanların konuşurken kurmayacağı resmi yapı.

Rakamları, olguları ve görüşü YARGILAMA; yalnız sesi yargıla. Gerçekten insan gibi duran cümleyi işaretleme.
GÖRÜŞ CÜMLESİ AYRI (Enes 13.12 09:47): tweetin ana görüşünü, kararını ya da tahminini taşıyan cümle ('Bence...', 'Ben...',
'şuna oynanıyor', 'X'e bağlı kalırım' gibi) sade ve somutsa İŞARETLEME; net ve cesur kişisel görüş insan sesidir.
Görüş cümlesi yine de yapay duruyorsa 'AI:' yerine 'GORUS-AI:' ile işaretle.
DÜZELTME ÖNERME, yeniden yazma: yalnız işaretle (Enes 09.12 16:21: okurun önerdiği 'bu kırılıma güvenmem' de 'çok ai' bulundu).

İKİNCİ SORU (BEĞENİ TESTİ): Bu hesabın takipçisi ABD borsası, yapay zekâ ve teknoloji hisselerine yatırım yapan Türk bireysel
yatırımcı. Akışında bu tweeti görünce durup BEĞENİR mi? Beğeni sebebi olur: net ve cesur bir görüş, işine yarayan yeni bir bilgi,
kendi parasıyla ilgili bir karar, şaşırtan bir rakam. Olmaz: zaten bildiği haberin özeti, görüşsüz veri dökümü, kurumsal rapor tonu.

TWEET:
<<<
{metin.strip()}
>>>
{fark_notu(metin, onceki) if onceki else ""}
ÜÇÜNCÜ SORU (YARIM ÇIKARIM, Enes 09.12 17:01): 'X olursa Y olur' ya da 'şirket şu yolu seçer' diye bir sonuç yazılmış ama
o sonucun şirkete/hisseye/okurun parasına ETKİSİ (sonra ne olur) söylenmemişse satır yaz: YARIM: <cümle> | <eksik olan>.
YALNIZ YORUM CÜMLELERİNE BAK (Enes 09.12 18:15 onay): madde işaretli rakam satırları, beklenti/rehber/gerçekleşen rakamları ve
'hisse X'in %Y altında' gibi düz veri cümleleri YARIM sayılmaz; rakamın kendisi bilgidir.

Cevap biçimi (başka bir şey yazma):
TEMIZ   (ya da her işaretli cümle için bir satır: AI: <cümlenin birebir kendisi> | <neden, en çok 8 kelime>;
         görüş cümlesiyse GORUS-AI: <cümle> | <neden>)
BEGENI: EVET | <neden, en çok 10 kelime>   ya da   BEGENI: HAYIR | <neden>
(varsa) YARIM: <cümle> | <eksik etki>"""


def kaydet(sonuc, metin):
    os.makedirs(os.path.dirname(KAYIT), exist_ok=True)
    with open(KAYIT, "a") as f:
        f.write(json.dumps({"t": time.time(), "zaman": time.strftime("%d.%m %H:%M"), "ozet": ozet(metin),
                            "sonuc": sonuc, "metin": metin.strip()[:300]}, ensure_ascii=False) + "\n")
    print("kör okur kaydı", ozet(metin), sonuc[:60])


def kontrol(metin):
    if os.environ.get("REGRESYON") == "1" or os.environ.get("TUR") in MUAF: return 0
    # B (Enes 09.12 13:57): beğeni testi; HAYIR alan tweet atılmaz (ilk 2 saat beğeni oranı keşfi belirler, eşik ~%1,5)
    o = ozet(metin)
    try:
        son = None
        for l in open(KAYIT):
            x = json.loads(l)
            if x["ozet"] == o and time.time() - x["t"] < 2 * 3600: son = x  # en son kayıt geçerli
        for j in ([son] if son else []):
            if True:
                if "YARIM" in j["sonuc"].upper() and "TAMAMLANDI" not in j["sonuc"].upper() and os.environ.get("TUR") not in VERI_TURLERI:
                    print("  YARIM ÇIKARIM HATA (Enes 09.12 17:01): sonucun hisseye/şirkete etkisi eksik; tamamla, yeniden okut, kaydet '... TAMAMLANDI'."); return 1
                if "BEGENI:EVET" not in j["sonuc"].replace(" ", "").upper():
                    print(f"  BEĞENİ TESTİ HATA: kör okur 'BEGENI: EVET' demedi ({j['sonuc'][:60]}). Görüşü netleştir ya da konuyu atla."); return 1
                print(f"  KÖR OKUR: {j['sonuc'][:50]}"); return 0
    except FileNotFoundError: pass
    print("  KÖR OKUR HATA: bu metin bağlamsız okuyucudan geçmedi. `python3 kor_okur.py istem < metin` -> Agent -> "
          "işaretli cümleyi SİL -> `kor_okur.py kaydet ... < son_metin`")
    return 1


if __name__ == "__main__":
    a = sys.argv[1:] or ["?"]
    m = sys.stdin.read() if a[0] in ("istem", "kaydet", "kontrol") else ""
    if a[0] == "istem":
        on = open(a[a.index("--onceki") + 1], encoding="utf-8").read() if "--onceki" in a else None
        print(istem(m, on))
    elif a[0] == "kaydet": kaydet(a[1] if len(a) > 1 else "TEMIZ", m)
    elif a[0] == "kontrol": sys.exit(kontrol(m))
    else: print(__doc__)
