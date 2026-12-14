#!/bin/bash
if [ -f "$(dirname "$0")/BUFFER_KAPALI.md" ]; then echo "BUFFER KAPALI (Enes 28.11 22:05): Buffer YOK. Metni kontrol için aşağıdaki çıktıya bak, sonra görsel + metni Enes e SendUserFile/SendUserMessage ile gönder."; BUFKAP=1; fi
# YAYIN KAPISI (kural 99, Claude Academy 'kaliteyi hook/test zorlasın'): yasak + kalite + 20 dk + günlük üst sınır.
# Kullanım: bash invest/yayin_kontrol.sh <TUR> <KALIP> < metin.txt   -> son satır GEÇTİ ya da DUR
cd "$(dirname "$0")" || exit 1
T=$(mktemp); cat > "$T"; HATA=0
[ -s "$T" ] && grep -q "[[:alnum:]]" "$T" || { echo "  BOŞ METİN (stdin verilmedi?)"; HATA=1; }
KALIP="$2" python3 yasak.py < "$T" | tail -5 | tee /tmp/yk_yasak.txt; grep -q "YASAK VAR" /tmp/yk_yasak.txt && HATA=1
python3 kalite.py kontrol --tur "$1" --kalip "$2" < "$T" | tail -6 | tee /tmp/yk_kalite.txt; grep -q "KALITE HATA" /tmp/yk_kalite.txt && HATA=1
python3 ses_kontrol.py < "$T" | tee /tmp/yk_ses.txt; grep -q "SES HATA" /tmp/yk_ses.txt && HATA=1
python3 insan_puan.py < "$T" | tee /tmp/yk_insan.txt; grep -q "YENİDEN YAZ" /tmp/yk_insan.txt && HATA=1
python3 rakam_kontrol.py < "$T" | tee /tmp/yk_rakam.txt; grep -q "HATA" /tmp/yk_rakam.txt && HATA=1   # kural 136-A/B
python3 duzeltme_kontrol.py < "$T" || HATA=1   # kural 147-1 Enes düzeltme dersleri
TUR="$1" python3 tekrar_kontrol.py < "$T" || HATA=1
[ -n "$ONKONTROL" ] || { TUR="$1" python3 kor_okur.py kontrol < "$T" || HATA=1; }   # Enes 09.12 13:43 kör okuyucu (Agent, bağlamsız)
TUR="$1" python3 kalip_siklik.py < "$T" || HATA=1   # kural 158 kalıp kapanış günde 1
python3 uzman_kontrol.py "$1" < "$T" || HATA=1   # kural 170 uzman taraması (derin türler)
python3 ta_onay.py < "$T" || HATA=1   # kural 171 TA Enes onayı
python3 gorus_x_kontrol.py < "$T" || HATA=1   # kural 177 görüş tweetinde X taraması
python3 rehber_kontrol.py < "$T" || HATA=1   # kural 178 rehber netliği
python3 durum_kontrol.py < "$T" || HATA=1   # kural 211 (Enes 14.12 17:07): bekleyen olay koşulu -> güncel durum kaynakla
[ -n "$ONKONTROL" ] || { TUR="$1" python3 denetci.py kontrol < "$T" || HATA=1; }   # kural 221 (Enes 14.12 21:49 'genel analizlerimizde yanlış olmamalı'): bağımsız doğruluk denetçisi
python3 kapsam_kontrol.py < "$T" || HATA=1   # kural 212 (Enes 14.12 21:45, Demirtaş düzeltmesi): fiyat rakamı kapsamıyla (ürün, spot/sözleşme, dönem)
python3 baglam_kontrol.py < "$T" || HATA=1   # kural 210 bağlam/tutarlılık: kalıcı gerçeklerle çelişme (Fed yönü vb.)
python3 bilanco_hukum.py kontrol < "$T" || HATA=1   # kural 164 bilanço hükmü rakamla
python3 terim_kontrol.py < "$T" || HATA=1   # K7 (Enes 06.12): teknik terimde sade "yani" cümlesi
grep -qi "@EnesInvestUS" "$T" && { echo "  KULLANICI ADI HATA: doğrusu @eufinans"; HATA=1; }   # kural 150 silinmeden yeniden atma yok
echo "  KUTU (185): $(GORUS=$(grep -qiE "beğendim|beğenmedim|bence|bana göre|mantıklı değil|abartılı" "$T" && echo 1) python3 olcum.py matris "$1")  [OTOMATIK=at | KUCUK=seri kaydıyla az at | KANIT=2 kaynak+kapı | ENES=Enes karar verir]"
python3 deney.py durum   # DENEY 10-12 (Enes 09.12 13:58): hesap/sohbet değişse de 23.12 kararı burada hatırlatılır
python3 pencere.py "$1"   # G (Enes 09.12 13:57) yayın penceresi
O=$(python3 gun_ozet.py); echo "$O" | sed -n '1p;3p'
# ÖNEMLİ KONU PAYI (Enes 09.12 23:33): sınır dolduysa önemli konu ONEMLI="<sebep>" ile en çok 5 tweet aşabilir (deney.py onemli)
echo "$O" | grep -q "ÜST SINIR DOLDU" && { python3 deney.py onemli "$(echo "$O" | grep -oE 'sistem tweeti [0-9]+' | head -1 | grep -oE '[0-9]+')" "$ONEMLI" || HATA=1; }
# 30.11 Enes 20:28: tweetler arası sabit aralık kuralı kaldırıldı (5 dk da olur 1 saat de); karar tur yöneticisinde
# ÖN KONTROL (Enes 14.12 22:31, Claude kredisi): ONKONTROL=1 -> ajansız mekanik kurallar; kayıt/onay YAZMAZ
[ -n "$ONKONTROL" ] && { rm -f "$T"; [ $HATA = 0 ] && echo "ÖN KONTROL TAMAM -> şimdi ikili.py istem (denetçi + kör okur TEK ajan), ikili.py kaydet, sonra tam kapı" || echo "ÖN KONTROL DUR -> önce düzelt, ajan çağırma"; exit 0; }
[ $HATA = 0 ] && python3 buffer_kapi.py onayla < "$T" >/dev/null; [ $HATA = 0 ] && python3 tekrar_kontrol.py kaydet < "$T"; [ $HATA = 0 ] && python3 kalip_siklik.py kaydet < "$T"; rm -f "$T"; [ $HATA = 0 ] && echo "GEÇTİ" || echo "DUR"

echo "$METIN_ICIN" >/dev/null
[ -n "$BUFKAP" ] && echo "DUR: Buffer kapalı -> Enes e gönder (BUFFER_KAPALI.md)"
