"""Hisse ajani talimatini hazirlar (Enes 16.12 kredi: ajan rehberleri kendisi aramaz, gereken bolum talimatin icinde).
Kullanim: python3 kod/ajan_istem.py <TICKER> <oturum 1|2|3> [ek odak metni] > /home/claude/scratch/istem_<T>.txt
Asgari sayilar (20 kaynak, 8 X aramasi, 1 kart taslagi) DEGISMEZ; yalniz okuma yolu kisalir."""
import csv, json, os, re, sys

K = "/home/claude/kontra-gorsel/portfoy"
T, O = sys.argv[1].upper(), int(sys.argv[2]); EK = sys.argv[3] if len(sys.argv) > 3 else ""
r = lambda p: open(os.path.join(K, p), encoding="utf-8").read()
H = r("sistem/40_HISSE.md")
bol = {m.group(1): m for m in re.finditer(r"^## (\d+)\. .*$", H, re.M)}
def kes(no):
    m = bol[no]; nx = [b.start() for b in bol.values() if b.start() > m.start()]
    return H[m.start(): min(nx) if nx else len(H)].strip()
S1 = kes("1"); ad = {1: "Rakamlar ve risk", 2: "Görüşmeler ve dış görüşler", 3: "Kıyas, değerleme ve hüküm"}[O]
mad = re.search(rf"^{O}\. \*\*.*?(?=^\d\. \*\*|\Z)", S1, re.M | re.S).group(0).strip()
olg = S1[S1.find("**Olgunluk"):].strip() if O == 3 else ""
SEC = {1: ["3", "4", "5", "7", "14"], 2: ["2", "8", "14"], 3: ["4", "8", "9", "11", "12", "13", "14"]}[O]
defter = os.path.join(K, f"arastirma/hisse/{T}.md")
if os.path.exists(defter):
    t = open(defter, encoding="utf-8").read()
    oz = t[t.find("## ÖZET KARTI"): t.find("## ", t.find("## ÖZET KARTI") + 5)].strip()
    acik = re.findall(r"açık sorular[^\n]*→[^\n]*\n?(?:[^\n#][^\n]*\n?){0,8}", t, re.I)
    defter_txt = f"DEFTER VAR ({defter}). ÖZET KARTI:\n{oz}\nSon 'açık sorular → yarın':\n{acik[-1].strip() if acik else '(yok)'}\nDefterin geri kalanını yalnız gerektiği bölümle aç (grep -n '^## ' ile bul); 'Okunan kaynaklar'daki kaynağı yeniden özetleme."
else:
    defter_txt = f"DEFTER YOK: portfoy/arastirma/hisse/SABLON.md'den {defter} oluştur."
tez = next((",".join(x) for x in csv.reader(open(os.path.join(K, "veri/tezler.csv"))) if x and x[0] == T), "(tezler.csv'de satır yok: aday)")
pl = json.load(open(os.path.join(K, "arastirma/plan.json")))["durum"].get(T, {})
print(f"""Sen portföy sisteminin hisse ajanısın. Hisse: {T}, OTURUM {O}/3 "{ad}". Türkçe yaz. Commit/push YAPMA.
Bu talimat gereken kuralları içerir: 00_ANAYASA, AJAN_ORTAK ve 40_HISSE dosyalarını YENİDEN AÇMA.

!!! ASGARİ — PAZARLIKSIZ (Enes 16.12: "metrikler asla etkilenmesin"). Kredi verimi YALNIZ okuma yolunu kısaltır, sayıları ASLA:
- en az 20 GERÇEKTEN okunan kaynak (arama özeti sayılmaz; SEC/kalite.py girdisi 1 kaynak sayılır),
- en az 8 AYRI X araması (haber, bilanço/görüşme, yönetim sözleri, boğa, ayı, açığa satıcı, opsiyon/konumlanma, rakip kıyası) + öne çıkanların yanıtları (--yanit) ve tam metinleri (--tweet),
- en az 1 muhakeme kartı taslağı.
Dönmeden önce say; biri eksikse DÖNME, tamamla. Dönüşün ilk satırı: "SAYIM: kaynak N/20 · X araması N/8 · yanıt dizisi N · tam metin N · kart N/1".

=== ORTAK KURALLAR (sistem/AJAN_ORTAK.md) ===
{r("sistem/AJAN_ORTAK.md").split(chr(10), 2)[2].strip()}

=== KANIT İLKESİ (00 §3 özeti) ===
Birincil veri > şirket rehberi > görüşmedeki somut söz > kurum notu > X/haber. Her iddia: kim → neden → varsayım → bizim teyit → karar. Aynı kök tek kanıt. Rakam neyi ölçüyorsa onunla yazılır (segment/dönem/tahmin-gerçekleşen). Teyit edilemeyen "doğrulanamadı".

=== BU OTURUMUN İŞİ (40 §1 madde {O}) ===
{mad}
{olg}

=== GEREKEN 40 BÖLÜMLERİ ===
""" + "\n\n".join(kes(x) for x in SEC) + f"""

=== DURUM ===
{defter_txt}
tezler.csv: {tez}
plan.json sonraki: {pl.get('sonraki', '(yok)')}
Bağlam (yalnız bu satırlar): `grep -n {T} portfoy/04_portfoy_ve_tezler.md portfoy/05_karar_gunlugu.md | tail -25`
{('EK ODAK: ' + EK) if EK else ''}

=== KREDİ VERİMİ (asgariler değişmez; yukarıdaki SAYIM tutmadan bu bölümdeki hiçbir kısaltma uygulanmaz) ===
- Kazanç kalitesi için betik YAZMA: `python3 portfoy/kod/sec_tablo.py {T} > /home/claude/scratch/kalite_{T}.json` (ERISIM YOK/EKSIK derse 90 §3-b: AV INCOME_STATEMENT+BALANCE_SHEET+CASH_FLOW ya da bültenler; alanlar `head -12 portfoy/kod/kalite.py`), `python3 portfoy/kod/kalite.py /home/claude/scratch/kalite_{T}.json --yaz`. Şirkete özgü rakamlar "ek" alanına. Başka hesap gerekiyorsa küçük python satırı, ayrı betik dosyası yalnız tekrar kullanılacaksa.
- Uzun belge (10-K/10-Q/S-1/döküm): metnin tamamını bağlama çekme. WebFetch'e BÖLÜME ÖZGÜ soru sor ("müşteri yoğunlaşması notundaki %10+ müşteriler ve oranları", "risk faktörlerinde geçen yıl olmayan yeni maddeler" gibi); her bölüm ayrı çağrı. Bölümü okuyup rakamını aldığın belge kaynak sayılır. Görüşme dökümünde soru-cevap bölümü baştan sona okunur (50 §6), sunum kısmı rehber ve rakam sorusuyla.
- Unusual Whales YOK sayılır (Enes 16.12): veri sırası 90 §3-b (`sed -n '/^## 3-b/,/^## 4/p' portfoy/sistem/90_VERI_KOD.md`); AV en çok 4 istek. Gelmeyen veri 'veri yok', olumsuz puan değil.
- X: sorgu boş olamaz, `--help` yazma. Komut çıktısını `| head -40` ile sınırla. Aynı sorguyu tekrar etme.
- Uzun komut çıktısını dosyaya yaz, ekrana özet.
- Dönüş ≤600 kelime (AJAN_ORTAK DÖNÜŞ biçimi) + önerilen tez etkisi + 3 ana varsayım taslağı (oturum 1) / 3 boğa + 3 ayı sınaması (oturum 2) / puan kartı ve tez kartı özeti (oturum 3).
- Scratchpad: /home/claude/scratch/kanit_{T}.csv (başlıksız) ve iddia_{T}.csv (başlıklı); klasörü oluştur.""")
