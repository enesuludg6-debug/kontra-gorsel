# -*- coding: utf-8 -*-
import re
BIR = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
ON = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]

def sayi(n):
    n = int(n)
    if n == 0: return "sıfır"
    out = []
    if n >= 1000:
        b = n // 1000
        out.append("bin" if b == 1 else sayi(b) + " bin"); n %= 1000
    if n >= 100:
        y = n // 100
        out.append("yüz" if y == 1 else BIR[y] + " yüz"); n %= 100
    if n >= 10: out.append(ON[n // 10]); n %= 10
    if n: out.append(BIR[n])
    return " ".join(out)

REPL = [
    (r"HBM3E'de", "HBM üç E de"), (r"HBM3E", "HBM üç E"), (r"HBM4E", "HBM dört E"), (r"HBM(\d)", r"HBM \1"),
    (r"\bHBM\b", "hı be me"), (r"\bDRAM", "diram"), (r"\bNAND", "nend"), (r"\bGPU", "ci pi yu"),
    (r"\bASML\b", "a se me le"), (r"\bABD", "a be de"), (r"\bMATCH\b", "meç"), (r"\bG9\b", "ge dokuz"),
    (r"1-gamma", "bir gama"), (r"Idaho", "aydaho"), (r"Syracuse", "sirakyuz"), (r"New York", "nyu york"),
    (r"\bToken\b", "Tokın"), (r"\btoken\b", "tokın"),
]

def norm(t):
    for a, b in REPL: t = re.sub(a, b, t)
    t = re.sub(r"(\d+),(\d+)", lambda m: sayi(m.group(1)) + " virgül " + sayi(m.group(2)), t)
    t = re.sub(r"%(\d+)", lambda m: "yüzde " + m.group(1), t)
    t = re.sub(r"(\d+)'([a-zçğıöşü]+)", lambda m: sayi(m.group(1)) + m.group(2), t)  # 2027'de -> yirmi yedide
    t = re.sub(r"(\d+)-(\d+)", lambda m: sayi(m.group(1)) + " ile " + sayi(m.group(2)), t)
    t = re.sub(r"\d+", lambda m: sayi(m.group(0)), t)
    t = re.sub(r"'(?=[a-zçğıöşü])", "", t)  # Yasası'nda -> Yasasında
    t = t.replace("+", " artı ").replace("≈", "yaklaşık").replace("·", ",").replace(":", ",")
    return re.sub(r"\s+", " ", t).strip()

if __name__ == "__main__":
    import sys; sys.path.insert(0, ".")
    from content import VIDEOS
    for v in VIDEOS:
        for sc in v["scenes"]:
            for en, tr in sc[3]: print(norm(tr))
