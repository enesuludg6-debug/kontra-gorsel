#!/bin/bash
# DEVRAL (KITAP3): yeni sohbet ya da yeni hesap tek komutla işi alır.
# Kullanım: bash invest/kitap3/devral.sh <ETIKET> <SESSION_ID>   (anahtar stdin'den, ekrana basılmaz)
#   echo "<twitterapi anahtarı>" | bash invest/kitap3/devral.sh G session_xxx
set -e
cd "$(dirname "$0")/.."
ET="$1"; SID="$2"
# ETIKET "oto" ise: AKTIF_HESAP.md'deki harften sonraki harf (G -> H)
if [ "$ET" = "oto" ]; then ESKI=$(grep -m1 "^AKTIF:" AKTIF_HESAP.md | awk '{print $2}'); ET=$(python3 -c "import sys;e=sys.argv[1];print(chr(ord(e[0])+1) if e and e[0].isalpha() and e[0]!='Z' else 'A')" "$ESKI"); echo "etiket otomatik: $ESKI -> $ET"; fi
[ -n "$ET" ] && [ -n "$SID" ] || { echo "kullanım: devral.sh <ETIKET> <SESSION_ID>"; exit 1; }
# 1) anahtar: stdin'den geldiyse yaz (repoya asla girmez)
if [ ! -t 0 ]; then K=$(cat | tr -d ' \n\r')
  case "$K" in *"<"*|*">"*|*anahtar*|*ANAHTAR*) echo "HATA: anahtar yerine yer tutucu geldi. Enes'ten gerçek twitterapi.io anahtarını iste; devral durdu."; exit 2;; esac
  [ -n "$K" ] && [ ${#K} -lt 16 ] && { echo "HATA: anahtar çok kısa (${#K} karakter); devral durdu."; exit 2; }
  [ -n "$K" ] && { mkdir -p ~/.gizli; printf %s "$K" > ~/.gizli/twitterapi_key; chmod 600 ~/.gizli/twitterapi_key; echo "anahtar yazıldı"; }; fi
# 1-B) K5/K6 pre-push kancası (Enes 06.12)
ln -sf ../../invest/kural_kanca.sh "$(git rev-parse --show-toplevel)/.git/hooks/pre-push" 2>/dev/null || true
# 2) kilit: etiket + oturum
git pull -q --rebase || true
sed -i "s/^AKTIF: *\S*/AKTIF: $ET/" AKTIF_HESAP.md
python3 oturum.py al "$SID" >/dev/null
# HESAP_ID (Enes 14.12 22:35): zincirleri yürüten Claude hesabı; hesap_nobet.py ve gece devri buna bakar
python3 - <<'PY'
import os,re
h=os.environ.get("CLAUDE_CODE_ACCOUNT_UUID","")
if h:
    p="AKTIF_HESAP.md"; s=open(p,encoding="utf-8").read()
    s=re.sub(r"^HESAP_ID: *\S+\n?","",s,flags=re.M)
    s=re.sub(r"^(AKTIF: *\S+.*\n)",lambda m:m.group(1)+"HESAP_ID: "+h+"\n",s,count=1,flags=re.M)
    open(p,"w",encoding="utf-8").write(s)
PY
echo "- $(TZ=Europe/Istanbul date '+%H:%M (%d.%m)') DEVRAL: AKTIF=$ET, oturum $SID" >> DONGU.md
git add -A && git commit -qm "DEVRAL $ET $SID" && git push -q && echo "kilit alındı: AKTIF=$ET"
# 3) kontrol
python3 kurulum_kontrol.py | tail -4
python3 takvim.py liste 2>/dev/null | head -20 || true
echo "SIRADA (Claude yapar): Nabız send_later kur (kitap3/DEVRAL.md adım 3), acik_isler.md oku, Enes'e 'devraldım'."
