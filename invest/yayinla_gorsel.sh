#!/bin/bash
# KART PUSH + RAW URL KONTROLU TEK CAGRI (kesin kural 28). Kurali degistirmez: 200 degilse gorselsiz tweet ATILMAZ.
# Kullanim: bash invest/yayinla_gorsel.sh g/20261117_1740_x.jpg
cd "$(dirname "$0")" || exit 1
F=$1; [ -f "$F" ] || { echo "dosya yok: $F"; exit 1; }
# KURAL 213 (Enes 04.12 18:14): görsel yalnız LOGO, KISI (olayla ilgili kişi fotoğrafı), FIYAT (fiyat hareketi grafiği), HABER (haberin/olayın kendi görüntüsü ya da fotoğrafı). Kendi ürettiğimiz yazı/rakam kartı (kart4 kiyas/sutun vb.) yok.
# KART (Enes 04.12 23:52-23:55, gorsel.md 4.1): yalnız sade_kart.py çıktısı (bilanço beklentisi, opsiyon akışı, blok işlem).
# 4.1-A (Enes 05.12 10:45): FIYAT (grafik) yalnız teknik analiz tweetinde: TWEET_TUR=TEKNIK ver.
[ "$GORSEL_TUR" = FIYAT ] && [ "$TWEET_TUR" != TEKNIK ] && { echo "4.1-A DUR: grafik yalnız teknik analiz tweetinde (TWEET_TUR=TEKNIK). Haber/akış/makro/kripto için logo, kart ya da görselsiz."; exit 1; }
case "$GORSEL_TUR" in LOGO|KISI|FIYAT|HABER|SABIT) ;; KART) [ -f "$F.sade" ] || { echo "KART DUR: yalnız sade_kart.py kartı (yanında .sade işareti yok)"; exit 1; } ;; *) echo "KURAL 213 DUR: GORSEL_TUR=LOGO|KISI|FIYAT|HABER|SABIT|KART ver. KART yalnız sade_kart.py (bilanço, opsiyon, blok)."; exit 1;; esac
# Kart denetimi (27.11): kart3 taşma/çakışma bulduysa yayınlama
[ -s "$F.denetim" ] && { echo "KART DENETİM SORUNU -> düzelt, yeniden çiz:"; cat "$F.denetim"; exit 1; }
MSG="kart $(basename "$F")

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"; [ -n "$CS" ] && MSG="$MSG
Claude-Session: $CS"
# F-004 / kural 72 (Enes 24.11 11:36 kabul): bekleyen defter, logo ve kayit dosyalarini da al (invest/ altindaki her degisiklik)
git add "$F" && git add -A . || { echo "PUSH HATA (add) -> tweet atma"; exit 1; }
git diff --cached --quiet || git commit -qm "$MSG" || { echo "PUSH HATA (commit) -> tweet atma"; exit 1; }
git pull --rebase -q && git -c push.negotiate=true push -q origin main || { echo "PUSH HATA -> tweet atma"; exit 1; }
U="https://raw.githubusercontent.com/enesuludg6-debug/kontra-gorsel/main/invest/$F"
for i in 1 2 3; do sleep 4; C=$(curl -s -o /dev/null -w "%{http_code}" "$U"); [ "$C" = 200 ] && { echo "OK $U"; exit 0; }; sleep 6; done
echo "RAW $C -> gorselsiz tweet ATMA, yeni dosya adiyla tekrar"; exit 1
