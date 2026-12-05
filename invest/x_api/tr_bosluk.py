"""Türkçe boşluk (Enes 05.12 18:39 madde 4): konu seçilince Türkçe X'te son 3 saatte kaç tweet atıldı?
Kullanım: python3 invest/x_api/tr_bosluk.py '$NVDA' [saat=3]   -> sayı + karar (0-2 BOŞ: at · 3-5 KALABALIK: farklı açı · 6+ DOLU: farklı açı yoksa atla)"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(__file__)); import xapi
t = sys.argv[1]; saat = float(sys.argv[2]) if len(sys.argv) > 2 else 3
d = xapi.get('/twitter/tweet/advanced_search', query=f"{t} lang:tr since_time:{int(time.time() - saat * 3600)} -filter:retweets", queryType='Latest')
tw = d.get('tweets') or []
open(os.path.join(os.path.dirname(__file__), 'kredi_log.txt'), 'a').write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')} tr_bosluk {len(tw)} ~{max(len(tw), 1) * 15} kredi\n")
n = len(tw); k = 'BOŞ: at' if n <= 2 else 'KALABALIK: farklı açı' if n <= 5 else 'DOLU: farklı açı yoksa atla'
print(f"TR {t} son {saat:g} saat: {n}{'+' if d.get('has_next_page') else ''} tweet -> {k}")
for x in sorted(tw, key=lambda x: -(x.get('viewCount') or 0))[:3]:
    print(' ', (x.get('author') or {}).get('userName'), x.get('viewCount'), '|', x.get('text', '')[:120].replace('\n', ' '))
