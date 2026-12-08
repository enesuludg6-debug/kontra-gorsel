"""KURAL 220 UZMAN ARAŞTIRMASI (Enes 08.12 20:50, seçenek 1).
Yalnız BÜYÜK konularda (son dakika haber, bilanço, büyük şirket olayı), günde EN ÇOK 10 konu.
Opsiyon/balina/GEX/içeriden gibi kendi veri tweetlerinde KULLANILMAZ.
Kullanım: python3 invest/x_api/arastir.py "<sorgu>" [saat=24]
  sorgu örn: '$NVDA Megaspeed' ya da '(Marvell OR $MRVL) (Credo OR $CRDO) cable'
Çıktı: en çok etkileşim alan, uzun ve rakamlı tweetler (uzman adayları) + karşı görüş adayları.
Yazarken: en sağlam 2-3 görüşü kendi sözümüzle, kendi verimizle birleştir; görüş alınan hesabı @ ile kaynak göster;
en güçlü karşı görüşü de tek cümleyle ver. Kopya yok, 1 alıntı en çok 15 kelime. ALINTI TWEET (quote tweet) YOK (Enes 08.12 21:51)."""
import json, os, re, sys
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xapi

D = os.path.dirname(os.path.abspath(__file__))
GUNLUK_SINIR = 10
KARSI = re.compile(r"\b(but|however|overblown|overreaction|bear|risk|downside|skeptic|wrong|priced in|disagree|not worried)\b", re.I)


def bugun_sayi():
    g = datetime.now(timezone(timedelta(hours=3))).strftime('%Y-%m-%d')
    p = f'{D}/arastir_log.jsonl'
    return sum(1 for l in open(p) if g in l) if os.path.exists(p) else 0


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    if bugun_sayi() >= GUNLUK_SINIR:
        print(f'ARASTIRMA SINIRI: bugün {GUNLUK_SINIR} konu doldu (Enes 08.12 seçenek 1). Araştırmasız yaz.'); sys.exit(0)
    sorgu, saat = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 24
    since = int((datetime.now(timezone.utc) - timedelta(hours=saat)).timestamp())
    q = f"{sorgu} since_time:{since} -filter:retweets lang:en min_faves:30"
    d = xapi.get('/twitter/tweet/advanced_search', query=q, queryType='Top')
    tw = d.get('tweets') or []
    kredi = max(len(tw), 1) * 15
    R = []
    for t in tw:
        a = t.get('author') or {}
        m = t.get('text', '')
        puan = (t.get('likeCount') or 0) + 3 * (t.get('retweetCount') or 0) + 2 * (t.get('quoteCount') or 0) + 4 * (t.get('bookmarkCount') or 0)
        puan *= 1 + min(len(m), 1500) / 500 + 0.5 * len(re.findall(r'\d[\d.,]*%?', m)) / 5   # uzun ve rakamlı açıklama öne
        R.append({'hesap': a.get('userName'), 'takipci': a.get('followers'), 'puan': round(puan), 'id': t.get('id'),
                  'begeni': t.get('likeCount'), 'karsi': bool(KARSI.search(m)), 'metin': m})
    R.sort(key=lambda r: -r['puan'])
    simdi = datetime.now(timezone(timedelta(hours=3))).isoformat(timespec='minutes')
    open(f'{D}/arastir_log.jsonl', 'a').write(json.dumps({'z': simdi, 'sorgu': sorgu, 'n': len(R), 'kredi': kredi}, ensure_ascii=False) + '\n')
    open(f'{D}/kredi_log.txt', 'a').write(f"{datetime.now(timezone.utc).isoformat()} arastir {len(R)} ~{kredi} kredi\n")
    print(f'{len(R)} tweet ~{kredi} kredi | bugün {bugun_sayi()}/{GUNLUK_SINIR} konu')
    for r in R[:8]:
        print(f"\n[{'KARŞI ' if r['karsi'] else ''}UZMAN] @{r['hesap']} ({r['takipci']} takipçi, {r['begeni']} beğeni, puan {r['puan']}) id {r['id']}\n  {r['metin'][:600]}")


if __name__ == '__main__':
    main()
