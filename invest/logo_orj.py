#!/usr/bin/env python3
"""Kural 162 (Enes 02.12 00:32): bütün görsellerde logo ŞİRKETİN ORİJİNAL LOGOSU, KENDİ RENGİNDE.
Sıra: logo_orj/<T>.png önbellek -> gilbarbara/logos (GitHub, orijinal renkli SVG; önce tam logo, sonra ikon)
-> nvstly ticker PNG (renkliyse) -> simple-icons işareti MARKA RENGİNE boyanmış -> nvstly beyaz PNG (son çare).
  import logo_orj; im, tur = logo_orj.al("OKTA")   # tur: tam|ikon|png|si|beyaz
  python3 invest/logo_orj.py OKTA MDB ...           # indir ve önbelleğe al
Zemin seçimi: zemin(im) -> logo açık renkliyse koyu (#111111), değilse beyaz (#FFFFFF) zemin; orijinal renk bozulmaz."""
import os, sys, io, json, urllib.request
import numpy as np
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, "logo_orj"); os.makedirs(O, exist_ok=True)
GB = "https://raw.githubusercontent.com/gilbarbara/logos/main/logos/"
AD = {"NVDA": "nvidia", "OKTA": "okta", "MDB": "mongodb", "GTLB": "gitlab", "TSLA": "tesla", "AMD": "amd", "AVGO": "broadcom", "INTC": "intel",
      "ARM": "arm", "QCOM": "qualcomm", "PLTR": "palantir", "GOOGL": "google", "GOOG": "google", "META": "meta", "AAPL": "apple", "MSFT": "microsoft",
      "AMZN": "aws", "SNOW": "snowflake", "NET": "cloudflare", "PANW": "paloalto-networks", "DOCN": "digital-ocean", "DDOG": "datadog",
      "FTNT": "fortinet", "PATH": "uipath", "ORCL": "oracle", "IBM": "ibm", "CRM": "salesforce", "ADBE": "adobe", "NFLX": "netflix", "SHOP": "shopify",
      "HOOD": "robinhood", "DELL": "dell", "HPE": "hpe", "CSCO": "cisco", "TWLO": "twilio", "ZS": "zscaler", "S": "sentinelone", "MU": "micron",
      "SPCX": "spacex", "ANT": "anthropic", "ESTC": "elastic", "CFLT": "confluent", "TEAM": "atlassian", "U": "unity", "RBLX": "roblox", "UBER": "uber"}
META_F = os.path.join(O, "meta.json")

def _get(url):
    try: return urllib.request.urlopen(url, timeout=10).read()
    except Exception: return None

def _svg(b, h=600):
    import cairosvg
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=b, output_height=h))).convert("RGBA")

def _parlak(im):
    a = np.array(im.convert("RGBA")); op = a[a[..., 3] > 160][:, :3]
    return float(op.mean() / 255) if len(op) else 0.5

def al(t):
    t = t.upper(); p = os.path.join(O, f"{t}.png"); M = json.load(open(META_F)) if os.path.exists(META_F) else {}
    if os.path.exists(p) and t in M: return Image.open(p).convert("RGBA"), M[t]
    im, tur = None, None
    s = AD.get(t)
    if s:
        for ad, k in ((f"{s}.svg", "tam"), (f"{s}-icon.svg", "ikon")):
            b = _get(GB + ad)
            if b and b.strip().startswith(b"<"):
                try: im, tur = _svg(b), k; break
                except Exception: pass
    if im is None:
        b = _get(f"https://raw.githubusercontent.com/nvstly/icons/main/ticker_icons/{t}.png")
        if b:
            x = Image.open(io.BytesIO(b)).convert("RGBA")
            if _parlak(x) < 0.85: im, tur = x, "png"
    if im is None:
        import logo_hq
        x, renk, k = logo_hq.al(t)
        if x is not None and k == "svg" and renk and renk.upper() != "#FFFFFF":
            a = np.array(x.convert("RGBA")); a[..., 0], a[..., 1], a[..., 2] = (int(renk[i:i + 2], 16) for i in (1, 3, 5)); im, tur = Image.fromarray(a), "si"
        elif x is not None: im, tur = x.convert("RGBA"), "beyaz"
    if im is None: im, tur = _gh_ara(t)   # KURAL 179-B: GitHub kod aramasında şirketin SVG logosu
    if im is None: return None, None
    im.save(p); M[t] = tur; json.dump(M, open(META_F, "w"), indent=1); return im, tur

ADLAR2 = {"NTSK": "netskope", "AI": "c3ai", "PATH": "uipath", "IOT": "samsara", "DOCU": "docusign", "RBRK": "rubrik", "VEEV": "veeva",
          "NTAP": "netapp", "BOX": "box", "CRWD": "crowdstrike", "ZS": "zscaler", "MRVL": "marvell", "NBIS": "nebius", "CRDO": "credo"}
def _gh_ara(t):
    """gh api search/code ile 'filename:<ad> extension:svg' ara; renkli ve boş olmayan ilk SVG'yi al (Azure-Sentinel, elastic, demisto, homarr ikon depoları)."""
    import subprocess
    ad = ADLAR2.get(t, t.lower())
    try:
        r = subprocess.run(["gh", "api", "-X", "GET", "search/code", "-f", f"q=filename:{ad} extension:svg", "--jq",
                            '.items[:12][] | .repository.full_name+"|"+.path'], capture_output=True, text=True, timeout=30).stdout.split()
    except Exception: return None, None
    for satir in r:
        if "|" not in satir: continue
        repo, yol = satir.split("|", 1)
        if "dark" in yol.lower() or "white" in yol.lower(): continue
        for dal in ("main", "master"):
            b = _get(f"https://raw.githubusercontent.com/{repo}/{dal}/{yol}")
            if b and b.strip().startswith(b"<"):
                try:
                    im = _svg(b)
                    if np.array(im)[..., 3].mean() > 5 and _parlak(im) < 0.85: return im, "ikon"
                except Exception: pass
    return None, None

def zemin(im):
    return "#111111" if _parlak(im) > 0.75 else "#FFFFFF"

if __name__ == "__main__":
    for t in sys.argv[1:]:
        im, k = al(t); print(t, k, im.size if im else "YOK", zemin(im) if im else "")
