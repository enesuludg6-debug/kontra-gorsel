#!/usr/bin/env python3
"""Hesaba en son önerilenden beri değişen yetenekler (30.11 Enes onayı). Gece özeti çalıştırır; liste boş değilse propose_skills kartı (en çok 3, improvement=edits ya da new).
  python3 invest/yetenek_fark.py        -> değişenler   |  python3 invest/yetenek_fark.py onerildi <ad> [<ad>...] -> önerildi olarak işaretle"""
import hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, "alt_veri", "yetenek_onerildi.json")
K = json.load(open(F)) if os.path.exists(F) else {}
S = {d: hashlib.sha256(open(os.path.join(D, "skills_hesap", d, "SKILL.md"), "rb").read()).hexdigest()[:16] for d in sorted(os.listdir(os.path.join(D, "skills_hesap"))) if os.path.exists(os.path.join(D, "skills_hesap", d, "SKILL.md"))}
if sys.argv[1:2] == ["onerildi"]:
    for a in sys.argv[2:]: K[a] = S.get(a)
    json.dump(K, open(F, "w"), indent=1); print("işaretlendi:", sys.argv[2:]); sys.exit()
ch = [d for d, h in S.items() if K.get(d) != h]
print(f"DEĞİŞEN YETENEK: {len(ch)}" + ("" if ch else " -> kart gerekmez")); [print("  ", d) for d in ch]
