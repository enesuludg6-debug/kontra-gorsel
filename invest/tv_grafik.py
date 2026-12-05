"""TradingView görünümlü grafik: TradingView'in açık kaynak Lightweight Charts kütüphanesi (Apache-2.0, lwc.js).
Kullanım:
  python3 tv_grafik.py GOOGL --ay 3 --seviye "301.68:Bayrak tepesi" --cizgi 2026-12-01:301.68:2026-12-07:291.2 --ema 20,50 --out g/x.jpg
"""
import argparse, json, os, subprocess, tempfile, urllib.request, urllib.parse, datetime

D = os.path.dirname(os.path.abspath(__file__))


def yahoo(t, rng, iv):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(t)}?range={rng}&interval={iv}"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})))["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    out = []
    for i, ts in enumerate(r["timestamp"]):
        o, h, l, c, v = (q[k][i] for k in ("open", "high", "low", "close", "volume"))
        if None in (o, h, l, c):
            continue
        out.append({"time": datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%Y-%m-%d"),
                    "open": o, "high": h, "low": l, "close": c, "value": v or 0})
    # Yahoo haftalık/aylık seride son mumu bazen tekrar ekler (aynı OHLC, farklı tarih) -> değişim %0 görünür; tekrarı at
    if iv != "1d" and len(out) >= 2:
        g = (datetime.date.fromisoformat(out[-1]["time"]) - datetime.date.fromisoformat(out[-2]["time"])).days
        if g < {"1wk": 7, "1mo": 28}.get(iv, 1) and out[-1]["close"] == out[-2]["close"]:
            out.pop()   # son satır, açık dönemin (hafta/ay) günlük tekrarı
    return out


def ema(rows, n):
    k = 2 / (n + 1)
    e = None
    out = []
    for r in rows:
        e = r["close"] if e is None else r["close"] * k + e * (1 - k)
        out.append({"time": r["time"], "value": round(e, 4)})
    return out


def kavis(rows, k):
    """Fincan/çanak kavisi (Enes 05.12): 'SOL:fiyat,DIP:fiyat,SAG:fiyat'.
    Tek parça kübik Bezier (TradingView yay aracı gibi): kırılma/köşe yok. Kontrol noktaları
    ızgara aramasıyla seçilir: dibi gerçek dibin hemen altında ve dip tarihinde, mumları en az
    kesen eğri. (Parabol mumları kesti, kabuk köşeli çıktı -> Enes 15:55 'iğrenç'.)"""
    import datetime as _d
    od = lambda t: _d.date.fromisoformat(t).toordinal()
    P = [(od(a.split(":")[0]), float(a.split(":")[1])) for a in k.split(",")]
    (x0, y0), (xd, yd), (x3, y3) = P
    ic = [r for r in rows if x0 <= od(r["time"]) <= x3]
    if len(ic) < 3:
        return []
    W = x3 - x0; H = max(y0, y3) - yd
    hedef = yd - H * 0.02
    govde = [(od(r["time"]), min(r["open"], r["close"]), r["low"]) for r in ic]
    def egri(u, v, c, n=400):
        a = (x0 + u * W, c); b = (x0 + v * W, c); pts = []
        for i in range(n + 1):
            t = i / n; m = 1 - t
            pts.append((m**3*x0 + 3*m*m*t*a[0] + 3*m*t*t*b[0] + t**3*x3, m**3*y0 + 3*m*m*t*a[1] + 3*m*t*t*b[1] + t**3*y3))
        return pts
    def deger(pts, x):
        for p, q in zip(pts, pts[1:]):
            if p[0] <= x <= q[0]:
                return p[1] if q[0] == p[0] else p[1] + (q[1]-p[1])*(x-p[0])/(q[0]-p[0])
        return pts[-1][1]
    en = None
    for ui in range(0, 21):
        for vi in range(ui, 21):
            u, v = ui / 20, vi / 20
            lo, hi = hedef - 3 * H, hedef
            for _ in range(30):  # c: eğrinin dibi = hedef
                c = (lo + hi) / 2
                if min(y for _, y in egri(u, v, c, 120)) < hedef: lo = c
                else: hi = c
            pts = egri(u, v, c)
            mx = min(pts, key=lambda p: p[1])[0]
            kes = sum(max(0, deger(pts, x) - g) for x, g, _ in govde) + 0.5 * sum(max(0, deger(pts, x) - l) for x, _, l in govde)
            skor = kes / len(govde) + H * 2 * abs(mx - xd) / W
            if en is None or skor < en[0]:
                en = (skor, pts)
    pts = en[1]
    return [{"time": r["time"], "value": round(deger(pts, od(r["time"])), 4)} for r in ic]


HTML = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{margin:0;background:#131722;font-family:-apple-system,Trebuchet MS,Roboto,sans-serif}
#c{position:absolute;inset:0}
#leg{position:absolute;left:18px;top:14px;z-index:5;color:#d1d4dc;font-size:__LF__px}
#leg b{font-size:__BF__px;margin-right:8px;display:block;margin-bottom:6px} .up{color:#26a69a} .dn{color:#ef5350}
#wm{position:absolute;right:80px;bottom:40px;z-index:5;color:#787b86;font-size:15px}
</style><script>__LIB__</script></head><body>
<div id="leg"></div><div id="wm">@eufinans</div><div id="c"></div><script>
const C=__CFG__;
const ch=LightweightCharts.createChart(document.getElementById('c'),{width:C.w,height:C.h,
 layout:{background:{color:'#131722'},textColor:'#b2b5be',fontSize:C.fs},
 grid:{vertLines:{color:'#1e222d'},horzLines:{color:'#1e222d'}},
 rightPriceScale:{borderColor:'#2a2e39',scaleMargins:{top:0.12,bottom:0.22}},
 timeScale:{borderColor:'#2a2e39',rightOffset:6,barSpacing:Math.max(4,(C.w-120)/(C.rows.length+8))},
 crosshair:{mode:0}});
const s=ch.addCandlestickSeries({upColor:'#26a69a',downColor:'#ef5350',borderVisible:false,wickUpColor:'#26a69a',wickDownColor:'#ef5350'});
s.setData(C.rows.map(r=>({time:r.time,open:r.open,high:r.high,low:r.low,close:r.close})));
if(C.rows.some(r=>r.value>0)){const v=ch.addHistogramSeries({priceFormat:{type:'volume'},priceScaleId:'v',lastValueVisible:false,priceLineVisible:false});
ch.priceScale('v').applyOptions({scaleMargins:{top:0.82,bottom:0}});
v.setData(C.rows.map(r=>({time:r.time,value:r.value,color:r.close>=r.open?'rgba(38,166,154,.45)':'rgba(239,83,80,.45)'})));}
const renk=['#2962ff','#ff9800','#e91e63'];
C.ema.forEach((e,i)=>{const l=ch.addLineSeries({color:renk[i%3],lineWidth:2,lastValueVisible:false,priceLineVisible:false});l.setData(e.d);});
C.lvl.forEach(x=>s.createPriceLine({price:x.p,color:'#f0b90b',lineWidth:2,lineStyle:2,axisLabelVisible:true,title:x.e}));
C.tl.forEach(x=>{const l=ch.addLineSeries({color:'#b388ff',lineWidth:2,lastValueVisible:false,priceLineVisible:false,crosshairMarkerVisible:false});l.setData([{time:x.a,value:x.pa},{time:x.b,value:x.pb}]);});
(C.kv||[]).forEach(k=>{const l=ch.addLineSeries({color:'rgba(41,98,255,0.9)',lineWidth:3,lastValueVisible:false,priceLineVisible:false,crosshairMarkerVisible:false});l.setData(k);});
(C.ks||[]).forEach(k=>{setTimeout(()=>{const ts=ch.timeScale(),R=C.rows;
 const xOf=t=>{if(t.startsWith('son+')){const n=+t.slice(4);return ts.timeToCoordinate(R[R.length-1].time)+n*ts.options().barSpacing;}return ts.timeToCoordinate(t);};
 const x0=xOf(k.a),x1=xOf(k.b),yk=s.priceToCoordinate(k.k),yd=s.priceToCoordinate(k.d);
 const cv=document.createElement('canvas');cv.width=C.w;cv.height=C.h;cv.style.cssText='position:absolute;inset:0;z-index:3;pointer-events:none';
 document.body.appendChild(cv);const g=cv.getContext('2d');const xm=(x0+x1)/2,cy=2*yd-yk;
 g.beginPath();g.moveTo(x0,yk);g.quadraticCurveTo(xm,cy,x1,yk);g.closePath();g.fillStyle='rgba(98,130,255,0.22)';g.fill();
 g.beginPath();g.moveTo(x0,yk);g.quadraticCurveTo(xm,cy,x1,yk);g.strokeStyle='#4a6cf7';g.lineWidth=6;g.lineCap='round';g.stroke();},300);});
const o=C.ohlc,cl=C.deg>=0?'up':'dn',f=n=>n.toFixed(2);
document.getElementById('leg').innerHTML='<b>'+C.baslik+'</b>'+C.aralik+' · <span class="'+cl+'">A '+f(o.open)+' Y '+f(o.high)+' D '+f(o.low)+' K '+f(o.close)+' '+(C.deg>=0?'+':'')+C.deg.toFixed(2)+'%</span>'+C.ema.map((e,i)=>' <span style="color:'+renk[i%3]+'">EMA '+e.p+'</span>').join('');
</script></body></html>"""


def ciz(t, ay=6, aralik="1d", seviyeler=(), cizgiler=(), emalar=(), out=None, baslik=None, w=1200, h=675, fs=13, kavisler=(), kaseler=()):
    rows_all = yahoo(t, {"1d": "2y", "1wk": "10y", "1mo": "10y"}.get(aralik, "2y"), aralik)
    n = int(ay * {"1d": 21, "1wk": 4.3, "1mo": 1}.get(aralik, 21))
    rows = rows_all[-n:]
    son, once = rows[-1]["close"], rows[-2]["close"]
    cfg = dict(fs=fs, w=w, h=h, baslik=baslik or t, aralik={"1d": "1G", "1wk": "1H", "1mo": "1A"}[aralik], rows=rows,
               lvl=[{"p": p, "e": e} for p, e in seviyeler],
               tl=[{"a": a, "pa": pa, "b": b, "pb": pb} for a, pa, b, pb in cizgiler],
               ema=[{"p": p, "d": ema(rows_all, p)[-n:]} for p in emalar],
               kv=[kavis(rows, k) for k in kavisler],
               ks=[dict(zip('abkd', [x if i < 2 else float(x) for i, x in enumerate(q.split(','))])) for q in kaseler],
               ohlc=rows[-1], deg=round((son / once - 1) * 100, 2))
    html = HTML.replace("__LF__", str(int(fs*1.25))).replace("__BF__", str(int(fs*2.4))).replace("__LIB__", open(os.path.join(D, "lwc.js")).read()).replace("__CFG__", json.dumps(cfg))
    tmp = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False)
    tmp.write(html)
    tmp.close()
    out = out or f"/tmp/tv_{t}.jpg"
    png = out.rsplit(".", 1)[0] + ".png"
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={w},{h}", "--virtual-time-budget=3000", f"--screenshot={png}", "file://" + tmp.name],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    if out.endswith(".jpg"):
        from PIL import Image
        Image.open(png).convert("RGB").save(out, quality=94)
        os.remove(png)
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("t")
    a.add_argument("--ay", type=float, default=6)
    a.add_argument("--aralik", default="1d")
    a.add_argument("--seviye", action="append", default=[])
    a.add_argument("--cizgi", action="append", default=[])
    a.add_argument("--ema", default="")
    a.add_argument("--kavis", action="append", default=[], help="fincan: SOLTARIH:fiyat,DIPTARIH:fiyat,SAGTARIH:fiyat")
    a.add_argument("--kase", action="append", default=[], help="fincan kasesi (Enes örneği): SOLTARIH,SAGTARIH|son+N,KENAR,DIP -> dolgulu yay")
    a.add_argument("--baslik")
    a.add_argument("--out")
    a.add_argument("--dikey", action="store_true")
    x = a.parse_args()
    sv = [(float(s.split(":", 1)[0]), s.split(":", 1)[1] if ":" in s else "") for s in x.seviye]
    cz = [(c.split(":")[0], float(c.split(":")[1]), c.split(":")[2], float(c.split(":")[3])) for c in x.cizgi]
    em = [int(e) for e in x.ema.split(",") if e]
    print(ciz(x.t, x.ay, x.aralik, sv, cz, em, x.out, x.baslik, *((1080, 1350, 22) if x.dikey else (1200, 675, 13)), kavisler=x.kavis, kaseler=x.kase))
