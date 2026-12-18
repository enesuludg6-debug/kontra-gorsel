#!/usr/bin/env python3
"""Fon raporu portföy görseli, nakit satırıyla (invest/taslak/portfoy/portfoy_rapor.py tasarımının aynısı; Enes 11.12 18:12).
Yahoo'ya erişim gerekmez: endeks rakamları argümanla verilir (Unusual Whales SPY/QQQ).
Yalnız Enes'e SendUserFile ile gider; sistem paylaşmaz.

portfoy_rapor_nakit.py veri.json cikti.png
veri.json: {"tarih": "...", "ust_etiket": "...", "buyuk": -1.45, "buyuk_etiket": "...",
            "portfoy_gun": .., "portfoy_ytd": null, "spx": [gun, ytd], "ndx": [gun, ytd],
            "pozisyonlar": [["AMZN", deger_usd], ...], "nakit_usd": .., "nakit_tl_usd": .., "kur": .., "alt_not": "..."}
"""
import sys, os, json, subprocess, tempfile
F = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "invest", "font"))
B = dict(AMZN=("Amazon", "Platform"), AVGO=("Broadcom", "AI hesaplama"), COHR=("Coherent", "Optik"), CIEN=("Ciena", "Optik"),
         VRT=("Vertiv", "Enerji ve soğutma"), NVT=("nVent", "Enerji ve soğutma"), DELL=("Dell", "Sunucu"), RKLB=("Rocket Lab", "Uzay"),
         SITM=("SiTime", "Bağlantı"), ALAB=("Astera Labs", "Bağlantı"), CBRS=("Cerebras", "YZ çipi"), BE=("Bloom Energy", "Enerji ve soğutma"),
         DOCN=("DigitalOcean", "YZ bulutu"), NBIS=("Nebius", "YZ bulutu"),
         CSCO=("Cisco", "Ağ altyapısı"), RBLX=("Roblox", "Oyun platformu"),
         META=("Meta Platforms", "Sosyal medya & YZ"), GEV=("GE Vernova", "Enerji ve altyapı", "Enerji ve soğutma"), AXON=("Axon Enterprise", "Savunma"),
         CAT=("Caterpillar", "Ağır sanayi"), BWXT=("BWX Technologies", "Nükleer enerji"), MELI=("MercadoLibre", "E-ticaret"),
         RTX=("RTX Corporation", "Savunma ve havacılık", "Savunma"), TEM=("Tempus AI", "YZ sağlık"))  # 3. eleman: dağılım grubu (yoksa tema)
d = json.load(open(sys.argv[1])); out = sys.argv[2]
P = d["pozisyonlar"]; nakit = d["nakit_usd"] + d["nakit_tl_usd"]; top = sum(v for _, v in P) + nakit
W = [(t, v / top * 100) for t, v in P]; nw = nakit / top * 100
tr = lambda v, n=2: f"%{abs(v):.{n}f}".replace(".", ",")
im = lambda v, n=2: "—" if v is None else ("-" if round(v, n) < 0 else "+") + tr(v, n)
cl = lambda v: "" if v is None else ("n" if v < 0 else "p")
para = lambda v: f"{v:,.0f}".replace(",", ".")
T = {}
for t, v in W: T[B[t][-1]] = T.get(B[t][-1], 0) + v
T = sorted(T.items(), key=lambda x: -x[1]) + ([("Nakit", nw)] if nw > 0.005 else [])
R = ["#DDE3EA", "#C3CCD7", "#B2BFD0", "#A0B0C4", "#8F9FB4", "#7F91A9", "#70829C", "#617491", "#566981", "#4A5C74", "#3D4E64", "#2A3646"]
sat = "".join(f'<tr><td class=t>{t}<td class=a>{B[t][0]}<td class=m>{B[t][1]}<td class=w>{tr(v)}' for t, v in sorted(W, key=lambda x: -x[1]))
if nw > 0.005: sat += f'<tr class=nk><td class=t>Nakit<td class=a>Dolar ve TL<td class=m>Bekleyen<td class=w>{tr(nw)}'  # Enes 11.12 18:15: görselde para tutarı YOK, yalnız yüzde
band = "".join(f'<i style="flex:{v};background:{c}"></i>' for (_, v), c in zip(T, R))
lej = "".join(f'<div><b>{"" if d.get("sade") else f"<i style=\"background:{c}\"></i>"}{tr(v, 1)}</b><span>{k}</span></div>' for (k, v), c in zip(T, R))
b = d["buyuk"]
perf_goster = d.get("performans", True)  # False: performans bloğu gizlenir, yalnız ağırlıklar (Enes 19.12)
sade = d.get("sade", False)  # True: başlık, performans ve alt şerit yok; yalnız hisse tablosu ve dağılım (Enes 19.12)
hide = ("" if perf_goster and not sade else ".perf{display:none!important}") + (".top,.alt{display:none!important}" if sade else "")
rh, fs, ft, fw = (53, 24, 28, 27) if (len(P) <= 10 or not perf_goster) else (34, 21, 24, 24)
if not perf_goster and len(P) > 10: rh = 50  # 11+ pozisyonda satır yüksekliği küçülür, kart 1350 px'e sığsın
h = f"""<meta charset=utf-8><style>
@font-face{{font-family:S;src:url(file://{F}/InstrumentSerif-Regular.ttf)}}@font-face{{font-family:M;src:url(file://{F}/JetBrainsMono.ttf);font-weight:100 800}}
*{{box-sizing:border-box;margin:0}}{hide}body{{width:1080px;height:1350px;background:#0A1018;color:#EEF1F4;font-family:M;padding:62px 68px 50px;display:flex;flex-direction:column;font-variant-numeric:tabular-nums}}
.top{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #EEF1F4;padding-bottom:20px}}.top h1{{font:400 58px/1 S;letter-spacing:-.5px}}.top span{{font-size:23px;color:#9AA7B6}}
.perf{{display:grid;grid-template-columns:1.25fr 1fr;padding:28px 0 26px;border-bottom:1px solid #263342}}
.l{{font-size:22px;color:#9AA7B6}}.y{{font:400 150px/.95 S;letter-spacing:-4px;margin-top:8px}}
table{{border-collapse:collapse;width:100%}}.k{{align-self:end}}.k td,.k th{{font-size:23px;font-weight:400;text-align:right;padding:10px 0}}.k th{{color:#9AA7B6}}.k tr>*:first-child{{text-align:left}}.k tr+tr>*{{border-top:1px solid #1B2633}}.k .b td{{font-weight:700}}
.h{{margin:18px 0 26px;border-bottom:1px solid #263342}}.h th{{font-size:20px;font-weight:400;color:#9AA7B6;text-align:left;padding-bottom:10px}}.h td{{border-top:1px solid #1B2633;height:{rh}px;font-size:{fs}px}}
.h .t{{font-weight:700;font-size:{ft}px;width:170px}}.h .a{{width:280px}}.h .m{{color:#9AA7B6;font-size:21px}}.h .w,.h th.r{{text-align:right}}.h .w{{width:150px;font-weight:700;font-size:{fw}px}}
.h tr.nk td{{border-top:2px solid #3A4A60}}.h tr.nk .t,.h tr.nk .w{{color:#C9D2DC}}.p{{color:#6CCB9F}}.n{{color:#EE7C72}}
.band{{display:flex;gap:4px;height:20px;flex-shrink:0;margin-top:12px}}.lej{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px 8px;margin-top:14px}}
.lej b{{display:flex;align-items:center;gap:8px;font-size:23px}}.lej b i{{width:12px;height:12px;display:inline-block}}.lej span{{display:block;font-size:18px;color:#9AA7B6;margin-top:3px;padding-left:20px}}
.alt{{display:flex;justify-content:space-between;font-size:20px;color:#9AA7B6;border-top:1px solid #263342;margin-top:auto;padding-top:18px}}</style>
<div class=top><h1>Portföy Raporu</h1><span>{d["ust_etiket"]}</span></div>
<div class=perf><div><div class=l>{d["buyuk_etiket"]}</div><div class=y>{"-" if b < 0 else ""}{tr(b)}</div></div>
<table class=k><tr><th><th>Gün<th>YTD<tr class=b><td>Portföy<td class={cl(d["portfoy_gun"])}>{im(d["portfoy_gun"])}<td>{im(d["portfoy_ytd"])}<tr><td>S&amp;P 500<td>{im(d["spx"][0])}<td>{im(d["spx"][1])}<tr><td>Nasdaq 100<td>{im(d["ndx"][0])}<td>{im(d["ndx"][1])}</table></div>
<table class=h><tr><th>Hisse<th>Şirket<th>Tema<th class=r>Ağırlık{sat}</table>
<div class=l>Dağılım{' (nakit dahil)' if nw > 0.005 else ''}</div><div class=band>{band}</div><div class=lej>{lej}</div>
<div class=alt><span>{d["alt_not"]}</span><span>@eufinans</span></div>"""
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f: f.write(h)
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1350", f"--screenshot={os.path.abspath(out)}", "file://" + f.name], check=True, capture_output=True)
print("toplam $", round(top, 2), "nakit %", round(nw, 2), {t: round(v, 2) for t, v in W})
