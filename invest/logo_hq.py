#!/usr/bin/env python3
"""Kural 151-C: resmi logo. Önce simple-icons (resmi marka SVG + marka rengi, vektör, CC0; npm simple-icons),
yoksa nvstly/icons (GitHub, ticker PNG 250px), en son eski logo/ klasörü. Çıktı logo_hq/<T>.png + logo_hq/renk.json.
python3 invest/logo_hq.py NVDA BE ...   |  import logo_hq; im, renk, tur = logo_hq.al("NVDA")"""
import os, sys, json, subprocess, urllib.request, io
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, "logo_hq"); os.makedirs(O, exist_ok=True)
SLUG = {"NVDA": "nvidia", "SPCX": "spacex", "SPACEX": "spacex", "OKTA": "okta", "MDB": "mongodb", "GTLB": "gitlab", "TSLA": "tesla", "AMD": "amd",
        "AVGO": "broadcom", "ANT": "anthropic", "INTC": "intel", "ARM": "arm", "QCOM": "qualcomm", "PLTR": "palantir", "GOOGL": "google", "GOOG": "google",
        "META": "meta", "AAPL": "apple", "HOOD": "robinhood", "SNOW": "snowflake", "NET": "cloudflare", "PANW": "paloaltonetworks", "DOCN": "digitalocean",
        "STX": "seagate", "DELL": "dell", "SMCI": "supermicro", "DDOG": "datadog", "FTNT": "fortinet", "PATH": "uipath", "OPENAI": "openai", "SSNLF": "samsung"}
SI = "/tmp/si/node_modules/simple-icons"
def _si():
    if not os.path.exists(SI): subprocess.run("mkdir -p /tmp/si && cd /tmp/si && npm i -s simple-icons@16", shell=True, capture_output=True)
def al(t, boy=900):
    t = t.upper(); RJ = os.path.join(O, "renk.json"); R = json.load(open(RJ)) if os.path.exists(RJ) else {}
    p = os.path.join(O, f"{t}.png")
    if os.path.exists(p) and t in R:
        from PIL import Image; return Image.open(p), R[t]["renk"], R[t]["tur"]
    from PIL import Image
    if t in SLUG:
        _si(); data = {x["slug"] if "slug" in x else x["title"].lower(): x for x in json.load(open(f"{SI}/data/simple-icons.json"))}
        s = SLUG[t]; svg = open(f"{SI}/icons/{s}.svg").read().replace("<svg ", '<svg fill="#FFFFFF" ')
        import cairosvg; png = cairosvg.svg2png(bytestring=svg.encode(), output_width=boy, output_height=boy)
        im = Image.open(io.BytesIO(png)); im.save(p)
        hexr = next((x.get("hex") for k, x in data.items() if k == s or x.get("title", "").lower() == s), "111111")
        R[t] = {"renk": "#" + hexr, "tur": "svg"}
    else:
        try:
            b = urllib.request.urlopen(f"https://raw.githubusercontent.com/nvstly/icons/main/ticker_icons/{t}.png", timeout=10).read()
            im = Image.open(io.BytesIO(b)).convert("RGBA"); im.save(p); R[t] = {"renk": "#FFFFFF", "tur": "png"}
        except Exception:
            q = os.path.join(D, "logo", f"{t}.png")
            if not os.path.exists(q): return None, None, None
            im = Image.open(q).convert("RGBA"); im.save(p); R[t] = {"renk": "#FFFFFF", "tur": "eski"}
    json.dump(R, open(RJ, "w"), indent=1); return Image.open(p), R[t]["renk"], R[t]["tur"]
if __name__ == "__main__":
    for t in sys.argv[1:]: im, r, k = al(t); print(t, k, r, im.size if im else "YOK")
