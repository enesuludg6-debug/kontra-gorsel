#!/usr/bin/env python3
"""Yalnız ağırlık tablosu + tema dağılımı (Enes 17.12). agirlik_tablo.py <çıktı.png> <agirlik.json> ; json {"META":9.92,...}"""
import sys, os, json, subprocess, tempfile
F = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "font"))
B = dict(META=("Meta Platforms", "Sosyal medya & YZ", "Sosyal medya & YZ"), AVGO=("Broadcom", "AI hesaplama", "AI hesaplama"), GEV=("GE Vernova", "Enerji ve altyapı", "Enerji ve soğutma"),
 RKLB=("Rocket Lab", "Uzay", "Uzay"), AXON=("Axon Enterprise", "Savunma", "Savunma"), COHR=("Coherent", "Optik", "Optik"), SITM=("SiTime", "Bağlantı", "Bağlantı"),
 VRT=("Vertiv", "Enerji ve soğutma", "Enerji ve soğutma"), CAT=("Caterpillar", "Ağır sanayi", "Ağır sanayi"), MELI=("MercadoLibre", "E-ticaret", "E-ticaret"),
 BWXT=("BWX Technologies", "Nükleer enerji", "Nükleer enerji"), BE=("Bloom Energy", "Enerji ve soğutma", "Enerji ve soğutma"), RTX=("RTX Corporation", "Savunma ve havacılık", "Savunma"), TEM=("Tempus AI", "YZ sağlık", "YZ sağlık"))
out, js = sys.argv[1:3]; W = json.load(open(js)); assert abs(sum(W.values()) - 100) < .05
P = sorted(W.items(), key=lambda x: -x[1]); tr = lambda v, n=2: f"%{v:.{n}f}".replace(".", ",")
T = {}
for t, v in P: T[B[t][2]] = T.get(B[t][2], 0) + v
T = sorted(T.items(), key=lambda x: -x[1]); n = len(T)
R = [f"hsl(215,{18 + 12 * (1 - i / max(n - 1, 1)):.0f}%,{88 - 52 * i / max(n - 1, 1):.0f}%)" for i in range(n)]
sat = "".join(f"<tr><td class=t>{t}<td class=a>{B[t][0]}<td class=m>{B[t][1]}<td class=w>{tr(v)}" for t, v in P)
band = "".join(f'<i style="flex:{v};background:{c}"></i>' for (_, v), c in zip(T, R))
lej = "".join(f'<div><b>{tr(v, 1)}</b><span>{k}</span></div>' for k, v in T)
h = f"""<meta charset=utf-8><style>
@font-face{{font-family:M;src:url(file://{F}/JetBrainsMono.ttf);font-weight:100 800}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1300px;background:#0A1018;color:#EEF1F4;font-family:M;padding:56px 68px 50px;font-variant-numeric:tabular-nums}}
table{{border-collapse:collapse;width:100%}}th{{font-size:20px;font-weight:400;color:#9AA7B6;text-align:left;padding-bottom:12px}}th.r,.w{{text-align:right}}
td{{border-top:1px solid #1B2633;height:56px;font-size:25px}}.t{{font-weight:700;font-size:30px;width:170px}}.a{{width:330px}}.m{{color:#9AA7B6;font-size:22px}}.w{{font-weight:700;font-size:29px;width:150px}}
.l{{font-size:22px;color:#9AA7B6;margin-top:34px}}.band{{display:flex;gap:4px;height:18px;margin-top:12px}}.band i{{display:block;height:18px}}
.lej{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px 8px;margin-top:14px}}.lej b{{display:block;font-size:25px}}.lej span{{display:block;font-size:19px;line-height:1.25;color:#9AA7B6}}</style>
<table><tr><th>Hisse<th>Şirket<th>Tema<th class=r>Ağırlık{sat}</table>
<div class=l>Dağılım</div><div class=band>{band}</div><div class=lej>{lej}</div>"""
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f: f.write(h)
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1300", f"--screenshot={os.path.abspath(out)}", "file://" + f.name], check=True, capture_output=True)
