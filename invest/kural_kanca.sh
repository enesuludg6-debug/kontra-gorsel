#!/bin/bash
# K5+K6 pre-push kancası (Enes 06.12 11:06). Kurulum: devral.sh ve kurulum: ln -sf ../../invest/kural_kanca.sh .git/hooks/pre-push
# Kapı/kural dosyası değiştiyse: kapi_test (iyi/kötü örnekler) + gerileme testi (30 altın tweet) + kural bütçesi. Biri kalırsa push yok.
cd "$(git rev-parse --show-toplevel)" || exit 0
DEG=$(git diff --name-only @{u}..HEAD 2>/dev/null || git diff --name-only HEAD~1..HEAD)
echo "$DEG" | grep -qE '^invest/(v4/|kitap3/|yasak\.py|kalite\.py|ses_kontrol\.py|insan_puan\.py|duzeltme_kontrol\.py|rehber_kontrol\.py|baglam_kontrol\.py|terim_kontrol\.py|yayin_kontrol\.sh|enes_duzeltme\.json|baglam\.json)' || exit 0
H=0
python3 invest/kapi_test.py | tail -1 | grep -q "TAMAM" || { echo "KANCA: kapi_test HATA"; H=1; }
python3 invest/kapi_regresyon.py | tail -3 || H=1
python3 invest/kural_butce.py || H=1
[ $H = 0 ] || { echo "PUSH DURDU (K5/K6): Enes'e sor. Onaylarsa: python3 invest/kapi_regresyon.py kabul, sonra yeniden push."; exit 1; }
