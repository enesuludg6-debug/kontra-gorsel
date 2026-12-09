#!/usr/bin/env python3
"""Bilanço anı: son N dakikada $T için rakamlı tweetler. python3 invest/x_api/bilanco_hizli.py ADBE,AVGO 8"""
import os, sys
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xapi
dk = float(sys.argv[2]) if len(sys.argv) > 2 else 8; now = datetime.now(timezone.utc)
for t in sys.argv[1].split(","):
    q = f'${t} (EPS OR revenue OR guidance OR Q4) min_faves:1 since_time:{int((now - timedelta(minutes=dk)).timestamp())}'
    L = sorted(xapi.get('/twitter/tweet/advanced_search', query=q, queryType='Latest').get('tweets') or [], key=lambda x: -(x['author'].get('followers') or 0))
    print(f'== {t}: {len(L)}')
    for x in L[:8]: print(x['createdAt'][11:19], x['author']['userName'], x['author'].get('followers'), '|', x['text'][:900].replace('\n', ' / '))
