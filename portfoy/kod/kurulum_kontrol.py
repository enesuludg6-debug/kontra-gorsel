"""Devir/kurulum kontrolü (Enes 14.12: eksik ayar varsa bana hatırlat). Kullanım: python3 kod/kurulum_kontrol.py
Alan adı izinleri ve X anahtarını test eder; eksikleri 'EKSİK' satırıyla yazar. Bağlayıcılar (Unusual Whales, Alpha Vantage, Apify)
ve zamanlanmış görevler model tarafından ToolSearch / list_triggers ile ayrıca kontrol edilir."""
import os, subprocess
def kod(url):
    try: return subprocess.run(['curl', '-s', '-m', '15', '-o', '/dev/null', '-w', '%{http_code}', url], capture_output=True, text=True).stdout
    except Exception: return '000'
T = {'fred.stlouisfed.org': 'https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10',
     'home.treasury.gov': 'https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv',
}
eksik = []
for ad, u in T.items():
    c = kod(u); ok = c.startswith('2') or (ad == 'api.twitterapi.io' and c in ('401', '403') and os.path.exists(os.path.expanduser('~/.gizli/twitterapi_key')) is False and False)
    print(f"{ad}: {c} {'tamam' if c.startswith('2') else 'EKSİK (izinli alan adına eklenmeli ya da anahtar yok)'}")
    if not c.startswith('2'): eksik.append(ad)
r = subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'invest', 'x_api', 'xapi.py'), 'test'], capture_output=True, text=True, timeout=60)
if 'success' in r.stdout: print('api.twitterapi.io + anahtar: tamam')
else: print('api.twitterapi.io: EKSİK (alan adı izni ya da anahtar; xapi test başarısız)'); eksik.append('api.twitterapi.io')
if not os.path.exists(os.path.expanduser('~/.gizli/twitterapi_key')):
    print('twitterapi anahtarı: EKSİK (~/.gizli/twitterapi_key yok; Enes panelden yapıştırır)'); eksik.append('twitterapi_key')
else: print('twitterapi anahtarı: var')
print('SONUÇ:', 'eksik yok' if not eksik else 'EKSİK → ' + ', '.join(eksik))
