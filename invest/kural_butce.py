#!/usr/bin/env python3
"""K6 KURAL BÜTÇESİ (Enes 06.12 11:06 kabul): kitap3/*.md dolu satır toplamı BUTCE (260) geçmez.
Geçerse pre-push kancası durdurur: yeni kural eklemek için önce eski kurallar birleştirilir ya da arşive (kitap3 dışı) taşınır.
Haftalık rüya adımı (kapi-kayit.md) her hafta en az 3 kuralı birleştirir ya da budar.
  python3 invest/kural_butce.py   -> 'BÜTÇE x/260' ; çıkış 1 = AŞILDI
"""
import glob, os, sys

BUTCE = 90  # V4 (Enes 15.12 onayı): tek kural dosyası v4/KURALLAR.md; kitap3 arşiv
D = os.path.dirname(os.path.abspath(__file__))
n = sum(sum(1 for s in open(p) if s.strip()) for p in [os.path.join(D, "v4", "KURALLAR.md")])
print(f"KURAL BÜTÇESİ: {n}/{BUTCE} dolu satır")
if n > BUTCE:
    print("BÜTÇE AŞILDI -> yeni kural için önce birleştir/buda (K6)"); sys.exit(1)
