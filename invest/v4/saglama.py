#!/usr/bin/env python3
"""V4 GÖRÜŞ SAĞLAMASI (Enes 15.12: 'görüşümüz doğru mu, yanlış bir şey yazdık mı, yanlış bir sonuca vardık mı kontrol etsin').
Ajansız: kod doğruluğu kendisi bilemez; yazarı yazılı sağlama yapmaya ZORLAR ve görülebilen mantık hatalarını yakalar.
Girdi: stdin tweet, ortam SAGLAMA="dayanak: <rakam/olgu> | karşı: <en güçlü karşı görüş> | cevap: <neden yine de böyle>"
Çıktı satırları: 'DUR ...' (sert) / 'UYARI ...' (yumuşak). kapi.py çağırır."""
import os, re, sys, json, datetime as dt
t = sys.stdin.read(); tl = t.lower()
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GORUS = r"\b(bence|bana göre|beğendim|beğenmedim|düşünüyorum|bekliyorum|sanmıyorum|ucuz|pahalı|abartılı|gürültü|tezi bozar|tezi bozmaz|olumlu|olumsuz|zayıf|güçlü|demek ki|bu yüzden|bu da gösteriyor|işaret ediyor|tutuyorum|eklemem|ekleyeceğim|bakacağım|endişe|risk)"
gorus = re.findall(GORUS, tl)
cikti = []
# VADELİ (Enes 15.12): sabah vadeliler tweetinde yalnız bilgi, görüş yok
if os.environ.get("TUR", "").upper().startswith("VADELI") and gorus:
    cikti.append(f"DUR VADELİ GÖRÜŞSÜZ (Enes 15.12): vadeliler tweetinde yalnız bilgi verilir, görüş/yorum yok ({', '.join(sorted(set(gorus))[:4])}). Görüş cümlesini sil.")
    gorus = []
if gorus:
    s = os.environ.get("SAGLAMA", "")
    p = {k.strip().lower(): v.strip() for k, v in (x.split(":", 1) for x in s.split("|") if ":" in x)}
    eksik = [k for k in ("dayanak", "karşı", "cevap") if len(p.get(k, "")) < 8]
    hk = p.get("hüküm", p.get("hukum", "")).upper().replace("İ", "I")
    if eksik or not hk:
        cikti.append(f"DUR SAĞLAMA YOK: görüş var ({', '.join(sorted(set(gorus))[:4])}). SAGLAMA=\"dayanak: <tweetteki rakam/olgu> | karşı: <en güçlü karşı görüş> | cevap: <veriyle neden yine de böyle> | hüküm: SAĞLAM|KISMEN|KARŞI HAKLI\" ver.")
    elif "KAR" in hk:
        cikti.append("DUR KARŞI GÖRÜŞ HAKLI: görüşü bırak, tweeti karşı görüşün söylediği sonuca göre yeniden yaz (o artık senin görüşün); sonra yeni görüş için yeniden sağlama yap.")
    else:
        if "KISMEN" in hk and not re.search(r"\b(ama|ancak|öte yandan|riski|olursa|eğer|şartıyla|sürece)\b", tl):
            cikti.append("DUR KISMEN HAKLI: karşı görüşün haklı kısmı tweette yok. 'ama/olursa/riski' ile tek cümle ekle ya da görüşü daralt.")
        if not re.search(r"\d", p["cevap"]) and not re.search(r"\b(10-q|8-k|rehber|bilanço|transkript|açıklama|rapor)", p["cevap"].lower()):
            cikti.append("DUR SAĞLAMA: cevap veriye dayanmıyor (rakam ya da belge yok). Veriyle cevap veremiyorsan hüküm KISMEN ya da KARŞI HAKLI'dır.")
        rak = set(re.findall(r"\d+(?:[.,]\d+)?", p["dayanak"]))
        if not rak or not any(r in t for r in rak):
            cikti.append("DUR SAĞLAMA: dayanakta tweette geçen bir rakam/olgu yok. Görüşün dayanağı tweetteki veri olmalı.")
        if re.search(r"\b(yok|bilmiyorum|bulamadım|cevap veremiyorum|haklı)\b", p["cevap"].lower()):
            cikti.append("DUR SAĞLAMA: karşı görüşe veriyle cevap yok -> görüşü koşullu yaz ('X olursa ...') ya da çıkar.")
        with open(os.path.join(D, "alt_veri", "saglama_v4.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"t": dt.datetime.now().isoformat(timespec="minutes"), "metin": t[:280], **p}, ensure_ascii=False) + "\n")
# Görülebilen mantık hataları
BAGLAC = r"\b(ama|ancak|rağmen|fakat|yine de|buna karşın)\b"
if re.search(r"\b(beğendim|olumlu|güçlü bir|iyi bir)\b", tl) and re.search(r"(beklentinin altında|beklentiyi karşılamadı|rehberi düşürdü|zayıf rehber|zarar(ı)? büyüdü)", tl) and not re.search(BAGLAC, tl):
    cikti.append("DUR ÇELİŞKİ: olumlu hüküm ama metinde olumsuz sonuç var ve 'ama/rağmen' ile açıklanmamış. Hükmü veriye uydur.")
if re.search(r"\b(beğenmedim|olumsuz|kötü bir|zayıf bir)\b", tl) and re.search(r"(beklentinin üstünde|beklentiyi aştı|rehberi yükseltti|rekor)", tl) and not re.search(BAGLAC, tl):
    cikti.append("DUR ÇELİŞKİ: olumsuz hüküm ama metinde olumlu sonuç var ve açıklanmamış.")
if re.search(r"(hisse|fiyat)[^.]{0,40}(düştü|yükseldi|geriledi|sert)[^.]{0,60}\b(demek ki|yani|bu da gösteriyor)\b[^.]{0,60}(kötü|iyi|zayıf|güçlü)", tl):
    cikti.append("UYARI HÜKÜM FİYATTAN: hisse tepkisinden 'iyi/kötü' hükmü çıkarılmış; hükmü rakamdan kur.")
if re.search(r"\b(kesin|kesinlikle|mutlaka|asla|garanti)\b", tl):
    cikti.append("UYARI AŞIRI KESİNLİK: 'kesin/mutlaka/asla' gibi ifade; veri bunu taşıyor mu?")
if re.search(r"\b(olursa|gelirse|açıklanırsa|devam ederse)\b", tl) and not re.search(r"\b(olur|demek|düşer|artar|azalır|büyür|küçülür|bakarım|bakacağım|değişir|bozulur)\b", tl):
    cikti.append("UYARI YARIM ÇIKARIM: koşul var ama sonucu yazılmamış (X olursa -> Y -> hisse için ne?).")
if re.search(r"(korelasyon|aynı anda|birlikte)[^.]{0,60}(yüzünden|nedeniyle|çünkü)", tl):
    cikti.append("UYARI NEDENSELLİK: birlikte hareket neden gibi yazılmış olabilir.")
print("\n".join(cikti) if cikti else "SAĞLAMA TAMAM" + (" (görüş yok)" if not gorus else ""))
