#!/usr/bin/env python3
"""Enes'in portföy görseli (Enes 10.12 00:00; yalnız Enes'e gönderilir, sistem atmaz).
Kullanım: portfoy_gorsel.py <çıktı.png> "<tarih>" "<YTD>" "<günlük>" CBRS=14.55 RKLB=13.92 ..."""
import sys, os, subprocess, tempfile
F = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "font"))
AD = dict(CBRS="Cerebras", RKLB="Rocket Lab", VRT="Vertiv", DOCN="DigitalOcean", BE="Bloom Energy", COHR="Coherent", SITM="SiTime", NBIS="Nebius", AVGO="Broadcom", CIEN="Ciena", CSCO="Cisco")
out, tarih, ytd, gun = sys.argv[1:5]
P = [(a.split("=")[0], float(a.split("=")[1])) for a in sys.argv[5:]]
assert abs(sum(v for _, v in P) - 100) < 0.05, sum(v for _, v in P)
mx = max(v for _, v in P); tr = lambda v: f"%{v:.2f}".replace(".", ",")
sat = "".join(f'<div class=r><div class=t>{t}</div><div class=a>{AD.get(t, "")}</div><div class=b><i style="width:{v / mx * 100:.2f}%"></i></div><div class=v>{tr(v)}</div></div>' for t, v in P)
neg = "neg" if gun.strip().startswith("-") else ""
h = f"""<meta charset=utf-8><style>
@font-face{{font-family:S;src:url(file://{F}/InstrumentSerif-Regular.ttf)}}@font-face{{font-family:M;src:url(file://{F}/JetBrainsMono.ttf);font-weight:100 800}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;background:#0B0D10;color:#F3F1EC;font-family:M;padding:76px 80px 64px;display:flex;flex-direction:column}}
.top,.alt{{display:flex;justify-content:space-between;font-size:25px;color:#9A9FA8}}
.h{{display:flex;justify-content:space-between;align-items:flex-end;margin:58px 0 56px}}
.l{{font-size:25px;color:#9A9FA8;margin-bottom:10px}}.ytd{{font-family:S;font-size:212px;line-height:.86;letter-spacing:-5px}}
.g{{text-align:right}}.gun{{font-family:S;font-size:92px;line-height:.95;color:#5FD39A;letter-spacing:-1px}}.neg{{color:#F0746A}}
.list{{flex:1;display:flex;flex-direction:column;border-top:1px solid #2A2E35}}
.r{{flex:1;display:grid;grid-template-columns:128px 236px 1fr 150px;align-items:center;border-bottom:1px solid #1C2026}}
.t{{font-size:35px;font-weight:700}}.a{{font-size:24px;color:#9A9FA8}}.v{{font-size:33px;font-weight:500;text-align:right}}
.b{{height:10px;background:#1A1E24}}.b i{{display:block;height:100%;background:#E3C98F}}
.alt{{margin-top:38px}}</style>
<div class=top><span>Portföy güncellemesi</span><span>{tarih}</span></div>
<div class=h><div><div class=l>YTD getiri</div><div class=ytd>{ytd}</div></div><div class=g><div class=l>Günlük getiri</div><div class="gun {neg}">{gun}</div></div></div>
<div class=list>{sat}</div><div class=alt><span>{len(P)} hisse</span><span>@eufinans</span></div>"""
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f: f.write(h)
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1350", f"--screenshot={os.path.abspath(out)}", "file://" + f.name], check=True, capture_output=True)
