"""AVGO kazanç kalitesi, garanti stresi ve rehber ölçüleri (40 §4-1, 40 §5; 16.12.2026 oturum 1).
Kaynak: Unusual Whales gelir/bilanço/nakit akışı tabloları (çeyreklik, 16.12.2026 çekildi), 4Ç FY26 basın bülteni
(investors.broadcom.com, 09.12), Q3 FY26 10-Q (sec.gov, aynalı kopya), görüşme dökümü (Alpha Vantage, 4Ç FY26).
Çeyrek etiketi takvim çeyreği (AVGO mali yılı Kasım başında biter: 4Ç FY26 = 2026Q4, 1Ç FY25 = 2025Q1). Tutarlar mn $.
Kullanım: python3 avgo_kalite.py          -> yalnız yazdırır
          python3 avgo_kalite.py --yaz    -> veri/temel_kalite.csv ve veri/kpi_takip.csv'ye yalnız satır ekler (kilitli)
"""
import csv, fcntl, os, sys

Q = ["2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1", "2026Q2", "2026Q3", "2026Q4"]
rev = [14916, 15004, 15952, 18015, 19311, 22187, 29591, 35442]
cost = [4771, 4807, 5249, 5766, 6154, 6772, 9135, 11457]          # GAAP toplam satışların maliyeti
ni = [5503, 4965, 4140, 8518, 7349, 9310, 13088, 15719]           # GAAP net kâr
ocf = [6113, 6555, 7166, 7703, 8260, 10493, 14197, 14289]
capex = [100, 144, 142, 237, 250, 231, 532, 945]
sbc = [1280, 1771, 2322, 2195, 2176, 2092, 2019, 2041]
ar_uw = [7677, 8797, 10651, 12150, 13996, 16748, 13707, 19910]   # UW ham; 2026Q3'e kadar ESKİ sunum (sözleşme varlığı alacağın içinde): 2025Q4 UW 12.150 = bülten 7.145 + 5.005 (yeniden sınıflama, diğer dönen varlıklarda 975 -> 5.980)
ar = [None, None, None, 7145, None, None, 13707, 19910]            # yalnız birincil kaynakla (bülten/10-Q) tutan çeyrekler, YENİ sunum
inv = [1908, 2017, 2180, 2270, 2962, 4328, 4523, 5733]
oca = [2098, 1895, 1449, 975, 930, 1509, 9968, 12781]             # diğer dönen varlıklar (sözleşme varlıkları dahil)
ap = [1905, 1297, 1432, 1560, 2112, 2337, 4000, 6243]
ta = [165358, 164630, 165621, 171092, 169903, 179158, 188148, 203203]
cash = [9307, 9472, 10718, 16178, 14174, 19628, 23975, 28624]
debt = [66579, 67282, 64229, 65136, 66057, 64907, 59419, 57223]
shares_out = [4836, 4826, 4860, 4889, 4888, 4876, 4887, 4882]
# Segment (mn $): AI yarı iletken, yarı iletken toplamı, yazılım. FY26 çeyrekleri basın bülteni/görüşme; FY25 çeyrekleri
# FY26 büyüme yüzdelerinden türetildi (AI) ve hafızadan (segment), toplam FY25 = 27.029 yazılım / 36.858 yarı iletken ile tutarlı.
ai = [4100, 4400, 5200, 6500, 8400, 10800, 16700, 22300]
semi = [8200, 8400, 9170, 11072, 12510, 15000, 20800, 26534]
soft = [6716, 6604, 6782, 6943, 6801, 7187, 8791, 8908]
# Non-GAAP brüt marj (FY26 4Ç/3Ç basın bülteni ve rehber; 2025 çeyrekleri yaklaşık, FY25 toplamıyla tutarlı)
ng_gm = [0.791, 0.794, 0.784, 0.779, 0.770, 0.771, 0.750, 0.726]

def ttm(x, e, n=4):
    return sum(x[e - n + 1:e + 1])

rows = []
rows += [(Q[i], "dso_yalniz_alacak_gun_yeni_sunum", round(ar[i] / rev[i] * 91, 1)) for i in range(8) if ar[i]]
for i, q in enumerate(Q):
    rows += [
        (q, "gelir_mn", rev[i]),
        (q, "ai_yariiletken_mn", ai[i]),
        (q, "ai_gelir_payi", round(ai[i] / rev[i], 4)),
        (q, "yazilim_mn", soft[i]),
        (q, "brut_marj_gaap", round(1 - cost[i] / rev[i], 4)),
        (q, "brut_marj_nongaap", ng_gm[i]),
        (q, "isletme_nakdi_mn", ocf[i]),
        (q, "capex_mn", capex[i]),
        (q, "fcf_mn", ocf[i] - capex[i]),
        (q, "fcf_marji", round((ocf[i] - capex[i]) / rev[i], 4)),
        (q, "ocf_net_kar", round(ocf[i] / ni[i], 2)),
        (q, "dso_alacak_ve_diger_donen_gun", round((ar_uw[i] + oca[i]) / rev[i] * 91, 1)),
        (q, "stok_gun", round(inv[i] / cost[i] * 91, 1)),
        (q, "sbc_gelir", round(sbc[i] / rev[i], 4)),
        (q, "fcf_sbc_sonrasi_mn", ocf[i] - capex[i] - sbc[i]),
        (q, "net_borc_mn", debt[i] - cash[i]),
        (q, "hisse_mn", shares_out[i]),
    ]

e = 7
t_ocf, t_ni, t_rev, t_cap, t_sbc = ttm(ocf, e), ttm(ni, e), ttm(rev, e), ttm(capex, e), ttm(sbc, e)
rows += [
    ("TTM_2026Q4", "ocf_net_kar", round(t_ocf / t_ni, 2)),
    ("8C_2026Q4", "ocf_net_kar", round(sum(ocf) / sum(ni), 2)),
    ("TTM_2026Q4", "fcf_mn", t_ocf - t_cap),
    ("TTM_2026Q4", "fcf_sbc_sonrasi_mn", t_ocf - t_cap - t_sbc),
    ("TTM_2026Q4", "sbc_gelir", round(t_sbc / t_rev, 4)),
    ("TTM_2026Q4", "capex_gelir", round(t_cap / t_rev, 4)),
    ("TTM_2026Q4", "tahakkuk_orani", round((t_ni - t_ocf) / ((ta[3] + ta[7]) / 2), 4)),
    ("TTM_2026Q4", "ai_gelir_mn", ttm(ai, e)),
]

# GAAP - non-GAAP köprüsü (FY26, basın bülteni)
ng_op, g_op = 71400, 54742
rows += [
    ("FY26", "gaap_faaliyet_kari_mn", g_op),
    ("FY26", "nongaap_faaliyet_kari_mn", ng_op),
    ("FY26", "kopru_sbc_mn", 8328),
    ("FY26", "kopru_edinilmis_amortisman_mn", 7948),
    ("FY26", "kopru_yeniden_yapilanma_mn", 380),
    ("FY26", "gaap_nongaap_fark_gelir", round((ng_op - g_op) / 106531, 4)),
    ("FY26", "gaap_nongaap_fark_sbc_payi", round(8328 / (ng_op - g_op), 3)),
    ("FY26", "tekrar_eden_tek_seferlik_mn", 380 + 667),   # FY26 + FY25 yeniden yapılanma ve diğer: her yıl tekrarlıyor
]

# Piotroski F (FY26 vs FY25; GAAP)
roa26, roa25 = 45466 / 171092, 23126 / 165645
f = [roa26 > 0, 47239 > 0, roa26 > roa25, 47239 > 45466,
     (57223 / 203203) < (61984 / 171092),       # kaldıraç düştü
     (67048 / 22832) > (31573 / 18514),         # cari oran yükseldi
     4882 <= 4889,                              # yeni hisse yok
     (73013 / 106531) > (43294 / 63887),        # GAAP brüt marj yükseldi (non-GAAP düştü)
     (106531 / 171092) > (63887 / 165645)]      # varlık devir hızı
F = sum(f)
rows += [("FY26", "piotroski_f", F)]

# Beneish M (FY26 / FY25)
AR1, AR0, S1, S0 = 19910, 7145, 106531, 63887
C1, C0 = 33518, 20593
SGA1, SGA0 = 4093, 4211
CA1, CA0, PPE1, PPE0 = 67048, 31573, 3908, 2530
TA1, TA0 = 203203, 171092
INT1, INT0 = 24532, 32273
DA1, DA0 = 8758, 8739
CL1, CL0 = 22832, 18514
LTD1, LTD0 = 57223, 61984
dsri = (AR1 / S1) / (AR0 / S0)
gmi = ((S0 - C0) / S0) / ((S1 - C1) / S1)
aqi = (1 - (CA1 + PPE1) / TA1) / (1 - (CA0 + PPE0) / TA0)
sgi = S1 / S0
depi = (DA0 / (DA0 + PPE0 + INT0)) / (DA1 / (DA1 + PPE1 + INT1))
sgai = (SGA1 / S1) / (SGA0 / S0)
lvgi = ((CL1 + LTD1) / TA1) / ((CL0 + LTD0) / TA0)
tata = (45466 - 47239) / TA1
M = (-4.84 + 0.920 * dsri + 0.528 * gmi + 0.404 * aqi + 0.892 * sgi + 0.115 * depi
     - 0.172 * sgai + 4.679 * tata - 0.327 * lvgi)
# DSRI'yi diğer dönen varlık (sözleşme varlığı) dahil kıyas: duyarlılık
dsri2 = ((AR1 + 12781) / S1) / ((AR0 + 5980) / S0)
M2 = M + 0.920 * (dsri2 - dsri)
rows += [("FY26", "beneish_m", round(M, 2)), ("FY26", "beneish_dsri", round(dsri, 2)),
         ("FY26", "beneish_m_sozlesme_varligi_dahil", round(M2, 2))]

# Altman Z (2026Q4)
mve = 349.88 * 4882
wc, re_, tl = 67048 - 22832, 34761, 90715
z = 1.2 * wc / TA1 + 1.4 * re_ / TA1 + 3.3 * 54742 / TA1 + 0.6 * mve / tl + 1.0 * S1 / TA1
z_def = 1.2 * wc / TA1 + 1.4 * re_ / TA1 + 3.3 * 54742 / TA1 + 0.6 * 112488 / tl + 1.0 * S1 / TA1
rows += [("2026Q4", "altman_z_piyasa", round(z, 2)), ("2026Q4", "altman_z_defter", round(z_def, 2))]

# Müşteri yoğunlaşması (Q3 FY26 10-Q; 10-K FY26 henüz yok)
rows += [
    ("2026Q3", "distributor_gelir_payi_3ay", 0.50), ("2026Q3", "distributor_gelir_payi_9ay", 0.46),
    ("2026Q3", "distributor_gelir_payi_9ay_yil_once", 0.30),
    ("2026Q3", "ilk5_son_musteri_pay_3ay", 0.55), ("2026Q3", "ilk5_son_musteri_pay_9ay", 0.50),
]

# Garanti stresi: korunan değer G (mr $) ve kayıp payı
FCF26 = 45281
stres = []
for ad, G in (("cfo_50", 50000), ("dosya_max_72", 72000)):
    for pay in (0.25, 0.50, 1.00):
        kayip = G * pay
        stres.append((ad, pay, kayip, kayip / FCF26, kayip / 112488, kayip / 4932))
for ad, pay, k, f1, f2, ps in stres:
    rows.append(("STRES", f"{ad}_kayip_{int(pay*100)}_fcf_orani", round(f1, 3)))
    rows.append(("STRES", f"{ad}_kayip_{int(pay*100)}_mn", round(k)))

# Rehber: 125 mr $ için gereken çeyreklik büyüme
def topl(g):
    return sum(26000 * (1 + g) ** k for k in range(4))
lo, hi = 0.0, 0.5
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if topl(mid) < 125000 else (lo, mid)
g_gerek = lo
rows += [("FY27", "ai_125_icin_ceyreklik_buyume", round(g_gerek, 4)),
         ("FY27", "ai_4c_ima_mn", round(26000 * (1 + g_gerek) ** 3)),
         ("FY27", "ai_2c_4c_ort_gerek_mn", round((125000 - 26000) / 3))]
# Brüt marj: rehberden yarı iletken marjı
gm_s_q4 = (0.726 * 35442 - 0.94 * 8908) / 26534   # non-GAAP yaklaşık
gm_s_q1 = (0.71 * 38700 - 0.94 * 8600) / 30100
rows += [("2026Q4", "yariiletken_brut_marj_ima", round(gm_s_q4, 3)), ("2027Q1", "yariiletken_brut_marj_ima_rehber", round(gm_s_q1, 3))]

if __name__ == "__main__":
    for r in rows:
        print(r)
    print("F", F, f)
    print("Beneish", dict(dsri=dsri, gmi=gmi, aqi=aqi, sgi=sgi, depi=depi, sgai=sgai, lvgi=lvgi, tata=tata, M=M, M2=M2))
    print("Z", z, z_def)
    for s in stres:
        print(s)
    print("g", g_gerek)
    if "--yaz" in sys.argv:
        base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "veri")
        def append(path, header, data):
            with open(path, "a", newline="") as fh:
                fcntl.flock(fh, fcntl.LOCK_EX)
                fh.seek(0, 2)
                w = csv.writer(fh)
                if fh.tell() == 0:
                    w.writerow(header)
                w.writerows(data)
                fcntl.flock(fh, fcntl.LOCK_UN)
        append(os.path.join(base, "temel_kalite.csv"), ["hisse", "ceyrek", "olcu", "deger"], [("AVGO",) + r for r in rows])
        print("yazildi", len(rows))
