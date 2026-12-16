"""Genel kazanc kalitesi hesabi (40 §4-1; Enes 16.12 kredi: her hisse icin sifirdan betik yazilmaz).
Kullanim: python3 kalite.py <girdi.json> [--yaz]
Girdi (mn $, eski -> yeni, 8 ceyrek; UW ceyreklik gelir/bilanco/nakit tablolarindan aynen):
{"hisse":"VRT","ceyrek":["2024Q4",...],"fiyat":178.7,
 "rev":[],"gp":[],"cogs":[],"oi":[],"ni":[],"cfo":[],"capex":[],"sbc":[],"inv":[],"rec":[],"ap":[],
 "debt":[],"cash":[],"eq":[],"ta":[],"tl":[],"ca":[],"cl":[],"re":[],"sh":[],
 opsiyonel: "sga":[],"dep":[],"ppe":[],"buy":[],"div":[],"ertelenmis":[] ,
 "ek":{"<olcu>":[ceyrek,deger],...}}   # sirkete ozgu rakamlar (birikmis siparis vb.) aynen yazilir
Cikti: ekrana son ceyrek ozeti; --yaz ile veri/temel_kalite.csv'ye (flock) eklenir.
Eksik opsiyonel alanda ilgili Beneish bileseni 1 kabul edilir ve 'yaklasik' diye isaretlenir."""
import csv, fcntl, json, sys

d = json.load(open(sys.argv[1])); T = d["hisse"]; Q = d["ceyrek"]; n = len(Q); L = n - 1
g = lambda k: d.get(k)
rows = []
def add(q, o, v): rows.append((T, q, o, round(v, 4) if isinstance(v, float) else v))
def s(x, i, k): return sum(x[i - k + 1:i + 1])
rev, gp, cogs, oi, ni, cfo, capex, sbc = (g(k) for k in ("rev", "gp", "cogs", "oi", "ni", "cfo", "capex", "sbc"))
inv, rec, ap, debt, cash, eq, ta, tl, ca, cl, re_, sh = (g(k) for k in ("inv", "rec", "ap", "debt", "cash", "eq", "ta", "tl", "ca", "cl", "re", "sh"))
D = 91
for i, q in enumerate(Q):
    add(q, "gelir_mn", rev[i]); add(q, "brut_marj_gaap", gp[i] / rev[i]); add(q, "faaliyet_marji_gaap", oi[i] / rev[i])
    add(q, "isletme_nakdi_mn", cfo[i]); add(q, "capex_mn", capex[i]); add(q, "fcf_mn", cfo[i] - capex[i])
    add(q, "sbc_gelir", sbc[i] / rev[i]); add(q, "fcf_sbc_sonrasi_mn", cfo[i] - capex[i] - sbc[i])
    add(q, "stok_gun", inv[i] / cogs[i] * D); add(q, "dso_gun", rec[i] / rev[i] * D); add(q, "dpo_gun", ap[i] / cogs[i] * D)
    add(q, "nakit_donusum_gun", rec[i] / rev[i] * D + inv[i] / cogs[i] * D - ap[i] / cogs[i] * D)
    add(q, "borc_mn", debt[i]); add(q, "net_borc_mn", debt[i] - cash[i]); add(q, "hisse_mn", sh[i]); add(q, "ozkaynak_mn", eq[i])
    if g("ertelenmis"): add(q, "ertelenmis_gelir_mn", g("ertelenmis")[i])
    if i >= 4: add(q, "gelir_yoy", rev[i] / rev[i - 4] - 1)
    if i >= 3: add(q, "ocf_net_kar_ttm", s(cfo, i, 4) / s(ni, i, 4))
for k, lab in ((4, "ttm"), (8, "8c")):
    if n >= k:
        if lab != "ttm": add(Q[L], f"ocf_net_kar_{lab}", s(cfo, L, k) / s(ni, L, k))
        add(Q[L], f"fcf_net_kar_{lab}", (s(cfo, L, k) - s(capex, L, k)) / s(ni, L, k))
if g("ertelenmis") and n >= 5:
    av = g("ertelenmis")[L] - g("ertelenmis")[L - 4]
    add(Q[L], "ertelenmis_gelir_artisi_ttm_mn", av); add(Q[L], "ocf_net_kar_avans_haric_ttm", (s(cfo, L, 4) - av) / s(ni, L, 4))
P = L - 4  # bir yil onceki ceyrek
add(Q[L], "tahakkuk_orani_ttm", (s(ni, L, 4) - s(cfo, L, 4)) / ((ta[L] + ta[P]) / 2))
wc = ca[L] - cl[L]; ebit = s(oi, L, 4)
if g("fiyat"):
    mc = g("fiyat") * sh[L]
    add(Q[L], "altman_z_piyasa", 1.2 * wc / ta[L] + 1.4 * re_[L] / ta[L] + 3.3 * ebit / ta[L] + 0.6 * mc / tl[L] + 1.0 * s(rev, L, 4) / ta[L])
add(Q[L], "altman_zpp_defter", 6.56 * wc / ta[L] + 3.26 * re_[L] / ta[L] + 6.72 * ebit / ta[L] + 1.05 * eq[L] / tl[L])
# Piotroski F: son TTM vs bir yil onceki TTM (8 ceyrek gerekir)
if n >= 8:
    tt = lambda x, i: s(x, i, 4)
    f = [tt(ni, L) > 0, tt(cfo, L) > 0, tt(ni, L) / ta[P] > tt(ni, P) / ta[P - 3], tt(cfo, L) > tt(ni, L),
         debt[L] / ta[L] < debt[P] / ta[P], ca[L] / cl[L] > ca[P] / cl[P], sh[L] <= sh[P],
         tt(gp, L) / tt(rev, L) > tt(gp, P) / tt(rev, P), tt(rev, L) / ta[P] > tt(rev, P) / ta[P - 3]]
    add(Q[L], "piotroski_f", sum(f)); print("Piotroski bilesenleri", f)
    # Beneish M (8 degisken)
    Rt, Rp = tt(rev, L), tt(rev, P); gmt, gmp = tt(gp, L) / Rt, tt(gp, P) / Rp
    yak = []
    dsri = (rec[L] / Rt) / (rec[P] / Rp); gmi = gmp / gmt; sgi = Rt / Rp
    if g("ppe"): pp = g("ppe"); aqi = (1 - (ca[L] + pp[L]) / ta[L]) / (1 - (ca[P] + pp[P]) / ta[P])
    else: aqi = 1.0; yak.append("aqi")
    if g("dep") and g("ppe"):
        dp, pp = g("dep"), g("ppe"); depi = (tt(dp, P) / (tt(dp, P) + pp[P])) / (tt(dp, L) / (tt(dp, L) + pp[L]))
    else: depi = 1.0; yak.append("depi")
    if g("sga"): sgai = (tt(g("sga"), L) / Rt) / (tt(g("sga"), P) / Rp)
    else: sgai = 1.0; yak.append("sgai")
    lvgi = ((cl[L] + debt[L]) / ta[L]) / ((cl[P] + debt[P]) / ta[P]); tata = (tt(ni, L) - tt(cfo, L)) / ta[L]
    m = -4.84 + 0.92 * dsri + 0.528 * gmi + 0.404 * aqi + 0.892 * sgi + 0.115 * depi - 0.172 * sgai + 4.679 * tata - 0.327 * lvgi
    add(Q[L], "beneish_m" + ("_yaklasik" if yak else ""), m)
    for k, v in (("dsri", dsri), ("gmi", gmi), ("aqi", aqi), ("sgi", sgi), ("depi", depi), ("sgai", sgai), ("lvgi", lvgi), ("tata", tata)):
        add(Q[L], "beneish_" + k, v)
    if yak: print("Beneish yaklasik (eksik alan 1 kabul):", ",".join(yak))
for o, (q, v) in (g("ek") or {}).items(): add(q, o, v)
B = {"ocf_net_kar_ttm": "<0,8 bayrak (iki ceyrek)", "beneish_m": "> -1,78 bayrak", "beneish_m_yaklasik": "> -1,78 bayrak", "altman_z_piyasa": "<1,8 bayrak"}
for r in rows:
    if r[1] == Q[L]: print(f"{r[1]:7s} {r[2]:36s} {r[3]}  {B.get(r[2], '')}")
if "--yaz" in sys.argv:
    with open("/home/claude/kontra-gorsel/portfoy/veri/temel_kalite.csv", "a", newline="") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX); csv.writer(fh).writerows(rows); fcntl.flock(fh, fcntl.LOCK_UN)
    print("yazildi", len(rows))
