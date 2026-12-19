#!/usr/bin/env python3
"""Fon raporu tarzı portföy görseli (Enes 10.12 00:01 'daha prof, hedge fund gibi'). Yalnız Enes'e gönderilir, sistem atmaz.
portfoy_rapor.py <çıktı.png> "<tarih>" <gün YYYY-MM-DD> <YTD> <günlük> CBRS=14.55 ...   (YTD ve günlük Enes'in rakamı; hisse günlükleri ve endeksler Yahoo)"""
import sys, os, subprocess, tempfile, json, urllib.request, datetime as D
F = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "font"))
B = dict(CBRS=("Cerebras", "YZ çipi"), RKLB=("Rocket Lab", "Uzay"), VRT=("Vertiv", "Enerji ve soğutma"), DOCN=("DigitalOcean", "YZ bulutu"),
         BE=("Bloom Energy", "Enerji ve soğutma"), COHR=("Coherent", "Optik"), SITM=("SiTime", "Bağlantı"), NBIS=("Nebius", "YZ bulutu"),
         AVGO=("Broadcom", "AI hesaplama"), CIEN=("Ciena", "Optik"), CSCO=("Cisco", "Ağ altyapısı"), RBLX=("Roblox", "Oyun platformu"))
out, tarih, gun = sys.argv[1], sys.argv[2], D.date.fromisoformat(sys.argv[3]); ytd, gg = float(sys.argv[4]), float(sys.argv[5])
P = [(a.split("=")[0], float(a.split("=")[1])) for a in sys.argv[6:]]; assert abs(sum(v for _, v in P) - 100) < .05
def veri(t):
    r = json.load(urllib.request.urlopen(urllib.request.Request(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=2y&interval=1d", headers={"User-Agent": "Mozilla/5.0"}), timeout=20))["chart"]["result"][0]
    z = [(D.datetime.fromtimestamp(a, D.timezone(D.timedelta(hours=-5))).date(), c) for a, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c]
    assert z[-1][0] == gun, (t, z[-1][0]); p = r["meta"]["regularMarketPrice"]; on = [c for d, c in z if d < gun][-1]; y = [c for d, c in z if d.year == gun.year - 1]
    return (p / on - 1) * 100, (p / y[-1] - 1) * 100 if y else None
tr = lambda v, n=2: f"%{abs(v):.{n}f}".replace(".", ",")
im = lambda v, n=2: ("-" if round(v, n) < 0 else "+") + tr(v, n)
G = {t: veri(t)[0] for t, _ in P}; sg, sy = veri("%5EGSPC"); ng, ny = veri("%5ENDX")
print("agirlikli gun", round(sum(v * G[t] / 100 for t, v in P), 2), "Enes", gg, "| SPX", round(sg, 2), round(sy, 2), "NDX", round(ng, 2), round(ny, 2), {k: round(v, 2) for k, v in G.items()})
T = {}
for t, v in P: T[B[t][1]] = T.get(B[t][1], 0) + v
T = sorted(T.items(), key=lambda x: -x[1]); R = ["#DDE3EA", "#C6CDD8", "#A9B6C6", "#8F9FB5", "#7C8DA3", "#657892", "#566981", "#3A4A60"]
cl = lambda v: "n" if v < 0 else "p"; mx = max(v for _, v in P)
sat = "".join(f'<tr><td class=t>{t}<td class=a>{B[t][0]}<td class=m>{B[t][1]}<td class=w>{tr(v)}' for t, v in P)
band = "".join(f'<i style="flex:{v};background:{c}"></i>' for (_, v), c in zip(T, R))
lej = "".join(f'<div><b>{tr(v, 1)}</b><span>{k}</span></div>' for k, v in T)
h = f"""<meta charset=utf-8><style>
@font-face{{font-family:S;src:url(file://{F}/InstrumentSerif-Regular.ttf)}}@font-face{{font-family:M;src:url(file://{F}/JetBrainsMono.ttf);font-weight:100 800}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;background:#0A1018;color:#EEF1F4;font-family:M;padding:62px 68px 54px;display:flex;flex-direction:column;font-variant-numeric:tabular-nums}}
.top{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #EEF1F4;padding-bottom:20px}}.top h1{{font:400 58px/1 S;letter-spacing:-.5px}}.top span{{font-size:23px;color:#9AA7B6}}
.perf{{display:grid;grid-template-columns:1.25fr 1fr;padding:26px 0 26px;border-bottom:1px solid #263342}}
.l{{font-size:22px;color:#9AA7B6}}.y{{font:400 150px/.95 S;letter-spacing:-4px;margin-top:8px}}
table{{border-collapse:collapse;width:100%}}.k{{align-self:end}}.k td,.k th{{font-size:23px;font-weight:400;text-align:right;padding:11px 0}}.k th{{color:#9AA7B6}}.k tr>*:first-child{{text-align:left}}.k tr+tr>*{{border-top:1px solid #1B2633}}.k .b td{{font-weight:700}}
.h{{margin:24px 0 auto;border-bottom:1px solid #263342}}.h th{{font-size:20px;font-weight:400;color:#9AA7B6;text-align:left;padding-bottom:12px;height:auto}}.h td{{border-top:1px solid #1B2633;height:56px;font-size:25px}}
.h .t{{font-weight:700;font-size:30px;width:170px}}.h .a{{width:300px}}.h .m{{color:#9AA7B6;font-size:22px}}.h .w,.h .d,.h th.r{{text-align:right}}.h .w{{width:170px;font-weight:700;font-size:29px}}.h .d{{width:160px;font-size:27px}}.p{{color:#6CCB9F}}.n{{color:#EE7C72}}
.band{{display:flex;flex:none;gap:4px;height:18px;margin-top:12px}}.band i{{display:block;height:18px}}.lej{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px 8px;margin-top:14px}}.lej div{{min-width:0}}.lej b{{display:block;font-size:25px}}.lej span{{display:block;font-size:19px;line-height:1.25;color:#9AA7B6;margin-top:4px;padding-right:10px}}
.alt{{display:flex;justify-content:space-between;font-size:21px;color:#9AA7B6;border-top:1px solid #263342;margin-top:26px;padding-top:20px}}</style>
<div class=top><h1>Portföy Raporu</h1><span>{tarih} kapanışı</span></div>
<div class=perf><div><div class=l>Yıl başından bu yana</div><div class=y>{tr(ytd)}</div></div>
<table class=k><tr><th><th>Gün<th>YTD<tr class=b><td>Portföy<td class={cl(gg)}>{im(gg)}<td>{im(ytd)}<tr><td>S&amp;P 500<td>{im(sg)}<td>{im(sy)}<tr><td>Nasdaq 100<td>{im(ng)}<td>{im(ny)}</table></div>
<table class=h><tr><th>Hisse<th>Şirket<th>Tema<th class=r>Ağırlık{sat}</table>
<div class=l>Tema dağılımı</div><div class=band>{band}</div><div class=lej>{lej}</div>
<div class=alt><span>{len(P)} pozisyon, ilk 3 hisse {tr(sum(sorted((v for _, v in P), reverse=True)[:3]))}</span><span>@eufinans</span></div>"""
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f: f.write(h)
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1350", f"--screenshot={os.path.abspath(out)}", "file://" + f.name], check=True, capture_output=True)

# PORTFÖY TARAFINA İLET (Enes 19.12 13:11: "her günün sonunda görsel yaptırıyorum, attıkça o da sana iletsin, hali hazırdaki portföyü"):
# görsel her üretildiğinde gerçek ağırlıklar portfoy/veri/gercek_agirliklar.csv'ye yeni tarihli blok olarak yazılır ve ileti kutusuna not düşülür.
try:
    _R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    subprocess.run(["python3", os.path.join(_R, "portfoy", "kod", "biz_guncelle.py"), gun.isoformat(), "portfoy_rapor.py (Enes'in günlük görseli)"] + [f"{t}={v}" for t, v in P], check=False)
    subprocess.run(["python3", os.path.join(_R, "invest", "portfoye_ilet.py"), "ilet", "--tik", ",".join(t for t, _ in P),
                    "--bilgi", f"PORTFÖY GÜNCEL ({gun.isoformat()} kapanışı, Enes'in görseli): " + ", ".join(f"{t} %{v:.2f}" for t, v in P) + f"; YTD %{ytd:.2f}, gün %{gg:.2f}",
                    "--kaynak", "invest/taslak/portfoy/portfoy_rapor.py (Enes'in günlük portföy görseli)"], check=False)
except Exception as _e:
    print("portföy tarafına iletilemedi:", _e)
