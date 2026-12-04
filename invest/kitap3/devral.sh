#!/bin/bash
# DEVRAL (KITAP3): yeni sohbet ya da yeni hesap tek komutla işi alır.
# Kullanım: bash invest/kitap3/devral.sh <ETIKET> <SESSION_ID>   (anahtar stdin'den, ekrana basılmaz)
#   echo "<twitterapi anahtarı>" | bash invest/kitap3/devral.sh G session_xxx
set -e
cd "$(dirname "$0")/.."
ET="$1"; SID="$2"
[ -n "$ET" ] && [ -n "$SID" ] || { echo "kullanım: devral.sh <ETIKET> <SESSION_ID>"; exit 1; }
# 1) anahtar: stdin'den geldiyse yaz (repoya asla girmez)
if [ ! -t 0 ]; then K=$(cat | tr -d ' \n\r'); [ -n "$K" ] && { mkdir -p ~/.gizli; printf %s "$K" > ~/.gizli/twitterapi_key; chmod 600 ~/.gizli/twitterapi_key; echo "anahtar yazıldı"; }; fi
# 2) kilit: etiket + oturum
git pull -q --rebase || true
sed -i "s/^AKTIF: *\S*/AKTIF: $ET/" AKTIF_HESAP.md
python3 oturum.py al "$SID" >/dev/null
echo "- $(TZ=Europe/Istanbul date '+%H:%M (%d.%m)') DEVRAL: AKTIF=$ET, oturum $SID" >> DONGU.md
git add -A && git commit -qm "DEVRAL $ET $SID" && git push -q && echo "kilit alındı: AKTIF=$ET"
# 3) kontrol
python3 kurulum_kontrol.py | tail -4
python3 takvim.py liste 2>/dev/null | head -20 || true
echo "SIRADA (Claude yapar): Nabız send_later kur (kitap3/DEVRAL.md adım 3), acik_isler.md oku, Enes'e 'devraldım'."
