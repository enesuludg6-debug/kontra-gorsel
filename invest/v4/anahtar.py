#!/usr/bin/env python3
"""Yeni oturumlu görevler için X anahtarı: stdin'den okur, yalnız ~/.gizli/twitterapi_key'e yazar (repoya girmez).
Kullanım: printf %s '<anahtar>' | python3 invest/v4/anahtar.py"""
import os, sys
k = sys.stdin.read().strip()
if len(k) < 16 or "<" in k: print("ANAHTAR YOK/GEÇERSİZ"); sys.exit(1)
os.makedirs(os.path.expanduser("~/.gizli"), exist_ok=True)
p = os.path.expanduser("~/.gizli/twitterapi_key"); open(p, "w").write(k); os.chmod(p, 0o600); print("anahtar hazır")
