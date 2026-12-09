#!/usr/bin/env python3
"""NVDA 10-Q TAKİBİ (Enes 09.12 23:51): güvenilir hesaplar 10-Q'nun dosyalandığını / dosyalanmadığını yazdı mı.
  python3 invest/x_api/nvda_10q.py [dakika=20]  -> son N dakikadaki ilgili tweetler (karar Claude'un; belge/kaynakla doğrulanır)"""
import os, sys
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xapi
dk = float(sys.argv[1]) if len(sys.argv) > 1 else 20
H = "wallstengine KobeissiLetter unusual_whales financialjuice DeItaone StockMKTNewz FirstSquawk LiveSquawk CNBC Reuters business WSJ semafor nvidia StockSavvyShay amitisinvesting".split()
q = "(" + " OR ".join("from:" + h for h in H) + ") (nvidia OR NVDA)"
now = datetime.now(timezone.utc); gor = set(); n = 0
for ad, s in (("GÜVENİLİR", q), ("GENEL", '(nvidia OR NVDA) (10-Q OR 10Q) (filed OR files OR filing OR misses OR missed OR restate) min_faves:20')):
    for t in (xapi.get('/twitter/tweet/advanced_search', query=f'{s} since_time:{int((now - timedelta(minutes=dk)).timestamp())}', queryType='Latest').get('tweets') or []):
        z = datetime.strptime(t['createdAt'], '%a %b %d %H:%M:%S %z %Y')
        if t['id'] in gor or now - z > timedelta(minutes=dk): continue
        gor.add(t['id']); n += 1
        print(f"[{ad}] {z.astimezone(timezone(timedelta(hours=3))):%H:%M} @{t['author']['userName']} ({t['author'].get('followers')}) {' '.join(t['text'].split())[:400]}")
print(f"{n} tweet, son {dk:.0f} dk")
