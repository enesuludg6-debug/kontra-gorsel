#!/usr/bin/env python3
"""KURULUM KONTROLÜ (KITAP2 0.4 / 9.3): her nabız başında. Eksik olan işi atlatır, sistemi durdurmaz.
Çıktı: her madde TAMAM/EKSİK + 'BAGLI_IS' listesi. Bağlayıcılar (Buffer, UW, Apify) MCP olduğu için burada
denenmez; nabız onları araç listesinde görerek kontrol eder (NABIZ.md adım 2)."""
import os, json, subprocess, urllib.request, sys
D = os.path.dirname(os.path.abspath(__file__)); sonuc = {}


def dene(url, hdr=None):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=hdr or {"User-Agent": "Mozilla/5.0"}), timeout=15)
        return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


kp = os.path.expanduser("~/.gizli/twitterapi_key")
sonuc["twitterapi_anahtar"] = os.path.exists(kp)
if sonuc["twitterapi_anahtar"]:
    k = open(kp).read().strip()
    sonuc["twitterapi_erisim"] = dene("https://api.twitterapi.io/oapi/my/info", {"x-api-key": k}) == 200
else:
    sonuc["twitterapi_erisim"] = False
sonuc["yahoo"] = dene("https://query1.finance.yahoo.com/v8/finance/chart/SPY?range=1d") == 200
sonuc["pbs_twimg"] = dene("https://pbs.twimg.com/profile_images/") not in (0, 403)
sonuc["github_raw"] = dene("https://raw.githubusercontent.com/enesuludg6-debug/kontra-gorsel/main/invest/KITAP2.md") == 200
sonuc["chrome"] = subprocess.run(["which", "google-chrome"], capture_output=True).returncode == 0
try:
    import matplotlib, PIL  # noqa
    sonuc["python_kutuphane"] = True
except Exception:
    sonuc["python_kutuphane"] = False
ETKI = {"twitterapi_anahtar": "X taraması, X-GORUS, bilanço taraması", "twitterapi_erisim": "X taraması (ağ izni: api.twitterapi.io)",
        "yahoo": "fiyat grafikleri, rakam kontrolü (ağ izni: query1.finance.yahoo.com)", "pbs_twimg": "X görselleri/logo (ağ izni: pbs.twimg.com)",
        "github_raw": "Buffer görsel yükleme (push + raw)", "chrome": "tv_grafik.py (apt/npm ile kur)", "python_kutuphane": "kartlar (pip install matplotlib pillow)"}
for k, v in sonuc.items(): print(f"{'TAMAM' if v else 'EKSİK'}  {k}" + ("" if v else f"  -> etkilenen: {ETKI[k]}"))
eksik = [k for k, v in sonuc.items() if not v]
print("KURULUM TAMAM" if not eksik else "KURULUM EKSİK: " + ", ".join(eksik))
