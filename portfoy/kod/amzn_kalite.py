"""AMZN kazanç kalitesi, aşağı yön ve takip göstergeleri (40 §4-1, §5; 16.12.2026 oturum 1).
Kaynak: Unusual Whales gelir tablosu / nakit akışı / bilanço (16.12.2026 çekildi, milyar $), Amazon 3Ç26 bülteni
(ir.aboutamazon.com, 29.10.2026), 1Ç26 ve 2Ç26 bültenleri, 1Ç26 10-Q (boardroomalpha aynası), 3Ç26 görüşme dökümü (AV).
Çeyrek etiketi takvim çeyreği (AMZN mali yılı takvim yılı). Sıra eskiden yeniye; ilk eleman 2024Q3 (yalnız ortalama/TTM için).
Faaliyet dışı = vergi öncesi kâr − faaliyet kârı (Anthropic yeniden değerleme kazançlarını ve net faizi birlikte içerir; kaba ama tutarlı).
Çıktı: veri/temel_kalite.csv ve veri/kpi_takip.csv dosyalarına YALNIZ satır ekler (flock).  Önceki AMZN satırları varsa tekrar eklemez.
"""
import csv, fcntl, os, json

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "veri")
Q = ["2024Q3", "2024Q4", "2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1", "2026Q2", "2026Q3"]
rev   = [158.88, 187.79, 155.67, 167.70, 180.17, 213.39, 181.52, 200.61, 201.94]
cogs  = [80.98, 98.89, 76.98, 80.81, 88.67, 109.96, 87.46, 95.78, 94.57]
opi   = [17.41, 21.20, 18.41, 19.17, 17.42, 24.98, 23.85, 27.46, 28.08]
pret  = [18.03, 22.33, 21.68, 20.84, 28.10, 26.14, 39.83, 80.86, 26.86]
tax   = [2.71, 2.33, 4.55, 2.68, 6.91, 4.95, 9.56, 18.20, 6.18]
ni    = [15.33, 20.00, 17.13, 18.16, 21.19, 21.19, 30.25, 62.65, 20.68]
da    = [13.44, 15.63, 14.26, 15.23, 16.80, 19.47, 18.95, 19.99, 20.95]
ocf   = [25.97, 45.64, 17.02, 32.52, 35.52, 54.46, 26.03, 45.39, 42.42]
capex = [22.62, 27.83, 25.02, 32.18, 35.09, 39.52, 44.20, 54.21, 77.26]   # brüt "purchases of P&E"
sbc   = [5.33, 5.00, 3.69, 6.53, 4.85, 4.40, 4.03, 6.04, 5.41]
intx  = [0.60, 0.57, 0.54, 0.52, 0.54, 0.68, 0.80, 1.31, 1.69]
ar    = [51.64, 55.45, 54.22, 57.41, 61.17, 67.73, 75.53, 88.09, 98.24]
inv   = [36.10, 34.21, 35.86, 40.83, 41.49, 38.33, 36.53, 38.18, 42.63]
ap    = [84.57, 94.36, 89.24, 98.28, 106.03, 121.91, 124.75, 147.44, 158.72]
ta    = [584.63, 624.89, 643.26, 682.17, 727.92, 818.04, 916.63, 1095.69, 1243.39]
tl    = [325.48, 338.92, 337.39, 348.39, 358.29, 406.98, 474.72, 544.07, 629.79]
ca    = [175.79, 190.87, 184.65, 191.42, 196.87, 229.08, 255.16, 249.26, 255.10]
cl    = [161.48, 179.43, 176.17, 186.92, 195.20, 218.00, 216.76, 241.27, 257.98]
re_   = [152.86, 172.87, 189.99, 208.16, 229.34, 250.54, 280.79, 343.44, 364.12]
eq    = [259.15, 285.97, 305.87, 333.77, 369.63, 411.06, 441.91, 551.62, 613.60]
cashms = [88.05, 101.20, 94.57, 93.18, 94.19, 123.03, 143.09, 122.99, 114.23]
debt_tot = [134.69, 130.90, 133.25, 133.94, 135.42, 152.99, 209.89, 223.23, 271.95]   # UW: LTD + kira yükümlülüğü + KV borç
lease = [79.80, 78.28, 79.87, 83.22, 84.68, 87.34, 90.81, None, 98.82]            # UW capital_lease_obligations (toplam kira; fin./faaliyet ayrımı doğrulanamadı)
shares = [10.735, 10.771, 10.793, 10.806, 10.845, 10.863, 10.874, 10.903, 10.929]
# segmentler (UW rev_breakdown; AWS faaliyet kârı bültenler + TTM farkından)
aws_rev = [27.45, 28.78, 29.27, 30.87, 33.01, 35.58, 37.59, 42.23, 45.98]       # 2024Q4 = toplam − NA − Intl (UW)
aws_oi  = [None, 10.632, 11.547, 10.160, 11.434, 12.465, 14.161, 16.621, 17.773]  # 2024Q4 ve 2025Q4: TTM farkından türetildi
ads     = [14.33, None, 13.92, 15.69, 17.70, 21.32, 17.24, 19.81, 19.64]          # 2025Q4: 1Ç26 bülteni TTM ~71,96 − diğer 3 çeyrek (türetilmiş)
retail_rev = [None, 159.01, 126.40, 136.83, 147.17, 177.80, 143.93, 158.38, 155.96]  # NA + Intl
price, mcap_sh = 250.87, 10.929   # 15.12.2026 kapanışı (UW)

n = len(Q)
nonop = [pret[i] - opi[i] for i in range(n)]
etr = [tax[i] / pret[i] for i in range(n)]
ni_adj = [ni[i] - nonop[i] * (1 - etr[i]) for i in range(n)]
fcf = [ocf[i] - capex[i] for i in range(n)]

rows = []
def add(q, o, v):
    rows.append((q, o, round(v, 4) if isinstance(v, float) else v))

for i in range(1, n):
    q = Q[i]
    add(q, "gelir_mr", rev[i]); add(q, "faaliyet_marji", opi[i] / rev[i])
    add(q, "faaliyet_disi_mr", nonop[i]); add(q, "net_kar_mr", ni[i]); add(q, "net_kar_faaliyet_disi_haric_mr", ni_adj[i])
    add(q, "isletme_nakdi_mr", ocf[i]); add(q, "capex_brut_mr", capex[i]); add(q, "fcf_brut_capex_mr", fcf[i])
    add(q, "fcf_sbc_sonrasi_mr", fcf[i] - sbc[i])
    add(q, "capex_isletme_nakdi", capex[i] / ocf[i]); add(q, "capex_amortisman", capex[i] / da[i]); add(q, "capex_gelir", capex[i] / rev[i])
    add(q, "ocf_net_kar", ocf[i] / ni[i]); add(q, "ocf_net_kar_faaliyet_disi_haric", ocf[i] / ni_adj[i])
    add(q, "sbc_gelir", sbc[i] / rev[i])
    add(q, "dso_gun", ar[i] / rev[i] * 91); add(q, "stok_gun", inv[i] / cogs[i] * 91); add(q, "dpo_gun", ap[i] / cogs[i] * 91)
    add(q, "ticari_borc_mr", ap[i]); add(q, "nakit_ve_menkul_mr", cashms[i]); add(q, "toplam_borc_kira_dahil_mr", debt_tot[i])
    add(q, "net_borc_kira_dahil_mr", debt_tot[i] - cashms[i]); add(q, "faiz_gideri_mr", intx[i])
    add(q, "faiz_karsilama", (opi[i]) / intx[i])
    add(q, "aws_gelir_mr", aws_rev[i]); add(q, "aws_marj", (aws_oi[i] / aws_rev[i]) if aws_oi[i] else "")
    if i >= 5:
        add(q, "aws_buyume_yy", aws_rev[i] / aws_rev[i - 4] - 1)
    add(q, "aws_pay_gelir", aws_rev[i] / rev[i])
    if aws_oi[i]: add(q, "aws_pay_faaliyet_kari", aws_oi[i] / opi[i])
    if ads[i]: add(q, "reklam_gelir_mr", ads[i])
    add(q, "perakende_gelir_mr", retail_rev[i]); add(q, "perakende_faaliyet_kari_mr", opi[i] - aws_oi[i]) if aws_oi[i] else None
    add(q, "dilue_hisse_sayisi_mr", shares[i])

def S(x, a, b): return sum(x[a:b + 1])
def ttm(x, e): return S(x, e - 3, e)
e = n - 1
for lab, a in (("TTM_2026Q3", e), ("TTM_2025Q3", e - 4)):
    add(lab, "gelir_mr", ttm(rev, a)); add(lab, "isletme_nakdi_mr", ttm(ocf, a)); add(lab, "capex_brut_mr", ttm(capex, a))
    add(lab, "fcf_brut_capex_mr", ttm(ocf, a) - ttm(capex, a)); add(lab, "net_kar_mr", ttm(ni, a))
    add(lab, "net_kar_faaliyet_disi_haric_mr", ttm(ni_adj, a)); add(lab, "faaliyet_kari_mr", ttm(opi, a))
    add(lab, "ocf_net_kar", ttm(ocf, a) / ttm(ni, a)); add(lab, "ocf_net_kar_faaliyet_disi_haric", ttm(ocf, a) / ttm(ni_adj, a))
    add(lab, "sbc_gelir", ttm(sbc, a) / ttm(rev, a)); add(lab, "fcf_sbc_sonrasi_mr", ttm(ocf, a) - ttm(capex, a) - ttm(sbc, a))
    add(lab, "capex_amortisman", ttm(capex, a) / ttm(da, a)); add(lab, "capex_gelir", ttm(capex, a) / ttm(rev, a))
    add(lab, "tahakkuk_orani", (ttm(ni, a) - ttm(ocf, a)) / ((ta[a] + ta[a - 4]) / 2))
    add(lab, "tahakkuk_orani_faaliyet_disi_haric", (ttm(ni_adj, a) - ttm(ocf, a)) / ((ta[a] + ta[a - 4]) / 2))
    add(lab, "faaliyet_disi_mr", ttm(nonop, a))
    add(lab, "faaliyet_disi_pay_vergi_oncesi", ttm(nonop, a) / ttm(pret, a))
add("8C_2026Q3", "ocf_net_kar", S(ocf, 1, e) / S(ni, 1, e))
add("8C_2026Q3", "ocf_net_kar_faaliyet_disi_haric", S(ocf, 1, e) / S(ni_adj, 1, e))
add("8C_2026Q3", "fcf_brut_capex_mr", S(ocf, 1, e) - S(capex, 1, e))

# Piotroski F (TTM 2026Q3 vs TTM 2025Q3; ROA için ortalama varlık yerine dönem sonu varlık değil açılış varlığı)
def roa(a, ni_): return ttm(ni_, a) / ta[a - 4]
F = []
F.append(1 if roa(e, ni) > 0 else 0)
F.append(1 if roa(e, ni) > roa(e - 4, ni) else 0)
F.append(1 if ttm(ocf, e) > 0 else 0)
F.append(1 if ttm(ocf, e) > ttm(ni, e) else 0)
lev_now = (debt_tot[e]) / ta[e]; lev_old = debt_tot[e - 4] / ta[e - 4]
F.append(1 if lev_now < lev_old else 0)
F.append(1 if ca[e] / cl[e] > ca[e - 4] / cl[e - 4] else 0)
F.append(1 if shares[e] <= shares[e - 4] else 0)
gm = lambda a: 1 - ttm(cogs, a) / ttm(rev, a)
F.append(1 if gm(e) > gm(e - 4) else 0)
F.append(1 if ttm(rev, e) / ta[e - 4] > ttm(rev, e - 4) / ta[e - 8] else 0)
add("TTM_2026Q3", "piotroski_f", sum(F)); add("TTM_2026Q3", "piotroski_f_bilesenler", "".join(map(str, F)))
add("TTM_2026Q3", "piotroski_f_faaliyet_disi_haric", sum([1 if roa(e, ni_adj) > 0 else 0, 1 if roa(e, ni_adj) > roa(e - 4, ni_adj) else 0] + F[2:3] + [1 if ttm(ocf, e) > ttm(ni_adj, e) else 0] + F[4:]))
# Altman Z (orijinal, üretim olmayan şirketlere Z'' değil; yalnız bilgi): piyasa değeri 15.12 kapanış × UW hisse
mve = price * mcap_sh
ta_ = ta[e]; wc = ca[e] - cl[e]; ebit = ttm(opi, e)
Z = 1.2 * wc / ta_ + 1.4 * re_[e] / ta_ + 3.3 * ebit / ta_ + 0.6 * mve / tl[e] + 1.0 * ttm(rev, e) / ta_
add("2026Q3", "altman_z", Z)
add("2026Q3", "altman_z_bilesen_isletme_sermayesi", 1.2 * wc / ta_)
add("2026Q3", "net_isletme_sermayesi_mr", wc)
add("2026Q3", "piyasa_degeri_mr", mve)
add("2026Q3", "beneish_m", "doğrulanamadı (UW'de SG&A/amortisman dökümü Amazon'un fulfillment/technology kalemleriyle uyumsuz; 10-K gerekli)")

# Aşağı yön / pist (40 §5)
ocf_ttm, cap_ttm = ttm(ocf, e), ttm(capex, e)
burn_ttm = -(ocf_ttm - cap_ttm) / 12
burn_q3 = -(ocf[e] - capex[e]) / 3
lab_inv_q3 = 21.3   # OpenAI Series C 3Ç26 yatırımı (fourweekmba, 10-Q aktarımı; ikincil)
liq = cashms[e]
rcf = 15.0  # 15 mr $ kredi anlaşması (Kas 2028); 5 mr $ 364 gün Eki 2026'da bitti, yenilendi mi doğrulanamadı
add("2026Q3", "pist_ay_nakit_ttm_yakim", liq / burn_ttm)
add("2026Q3", "pist_ay_nakit_3c26_yakim", liq / burn_q3)
add("2026Q3", "pist_ay_nakit_3c26_yakim_lab_yatirimi_dahil", liq / (burn_q3 + lab_inv_q3 / 3))
add("2026Q3", "pist_ay_nakit_rcf_3c26_yakim", (liq + rcf) / burn_q3)
add("2026Q3", "pist_ay_nakit_rcf_80mr_tesis_3c26_yakim", (liq + rcf + 80) / burn_q3)
add("2026Q3", "yakim_ay_mr_ttm", burn_ttm); add("2026Q3", "yakim_ay_mr_3c26", burn_q3)
add("2026Q3", "borc_1y_artis_mr", debt_tot[e] - debt_tot[e - 4])
add("2026Q3", "uzun_vadeli_borc_nominal_mr", 180.9)       # 10-Q (fourweekmba aktarımı): 2025 sonu 68,8
add("2026Q3", "uzun_vadeli_borc_bilanco_mr", 173.125)
add("2026Q3", "ticari_borc_artis_yy_mr", ap[e] - ap[e - 4])
add("9A_2026", "odenmemis_ppe_artis_mr", 21.473)           # 10-Q 9 ay (fourweekmba aktarımı; 2025: 4,849)
add("9A_2025", "odenmemis_ppe_artis_mr", 4.849)
add("2026", "capex_nakit_rehber_mr", 220.0)
add("2026Q4", "capex_nakit_ima_edilen_mr", 220.0 - (175.67 - 3.2))  # 9A brüt alım 175,67; 9A hasılat ~3,2 (kaba); 3Ç gerçek 75,9
add("2026Q4", "ngc_ima_edilen_not", "Rehber ortası 220 mr $ 4Ç'de yalnız ~45-48 mr $ nakit capex demek (3Ç 75,9); ya rehber muhafazakâr ya da ödeme ötelemesi")


# Kaldıraç
ebitda_ttm = ttm(opi, e) + ttm(da, e)
add("2026Q3", "ebitda_ttm_mr", ebitda_ttm)
add("2026Q3", "borc_ebitda_kirasiz", (180.9 + 7.21) / ebitda_ttm)       # nominal UZB 180,9 (10-Q aktarımı) + KV 7,21 (UW)
add("2026Q3", "net_borc_ebitda_kirasiz", (180.9 + 7.21 - cashms[e]) / ebitda_ttm)
add("2026Q3", "borc_ebitda_kira_dahil", debt_tot[e] / ebitda_ttm)

# Ayı değeri (40 §5-3): AI sermaye çevrimi krizi; 12 ay sonrası; seyrelme dahil. Varsayımlar kendi.
aws_oi_ttm, ret_oi_ttm = 61.020, ttm(opi, e) - 61.020
def ayi(m_aws, m_ret, haircut, aws_oi=55.0, ret_oi=40.0, fcf27=-70.0, vergi=0.20):
    nd = (173.125 + 7.21 - cashms[e]) - fcf27          # YE27 net borç (kirasız); 4Ç FCF ~0 varsayımı
    stakes = (238.7 + 50.0 * 0.3 / (1 - haircut) * 0 + 0) * (1 - haircut)  # Anthropic defter değeri × (1-kesinti); OpenAI 50 mr $ ayrıca
    stakes = 238.7 * (1 - haircut) + 50.0 * 0.3
    eq = aws_oi * (1 - vergi) * m_aws + ret_oi * (1 - vergi) * m_ret + stakes - nd
    return eq / (shares[e] * 1.01)
grid = {(a, r, h): ayi(a, r, h) for a in (13, 16, 19) for r in (16, 20, 24) for h in (0.3, 0.5, 0.7)}
add("2026Q3", "ayi_deger_hisse_orta", ayi(16, 20, 0.5))
add("2026Q3", "ayi_deger_hisse_min", min(grid.values()))
add("2026Q3", "ayi_deger_hisse_maks", max(grid.values()))
add("2026Q3", "ayi_deger_orta_vs_fiyat", ayi(16, 20, 0.5) / price - 1)
add("2026Q3", "ayi_deger_varsayim", "AWS FK 55 mr $ (marj ~%30), perakende+reklam FK 40 mr $, vergi %20; Anthropic 238,7×(1-kesinti), OpenAI 50×0,3; YE27 net borç kirasız = (UZB 173,1+KV 7,2−nakit 114,2) − 2027 FCF(−70); hisse +%1")
add("2026Q3", "ayi_deger_izgara", "AWS FK 13/16/19 × perakende FK 16/20/24 × Anthropic kesintisi %30/50/70 (27 hücre)")
add("2026Q3", "aws_birikmis_yillik_donusum_mr", 578 / 6.1)
add("2026Q3", "aws_birikmis_yillik_donusum_pay_calisma_hizi", (578 / 6.1) / 184.0)
add("2026Q3", "lab_birikmis_pay", 248 / 578)
add("2026Q3", "lab_birikmis_artis_payi_yy", 248 / (578 - 200))
add("2026Q3", "lab_yillik_gelir_ort_pay_aws_ttm", (110 / 10 + 138 / 8) / ttm(aws_rev, e))

# Kontrol çıktısı
if __name__ == "__main__":
    import sys
    for r in rows:
        print(r)
    def append(path, newrows, key_fn):
        have = set()
        if os.path.exists(path):
            with open(path, newline="", encoding="utf-8") as f:
                for rr in csv.reader(f):
                    if rr and rr[0] == "AMZN":
                        have.add(key_fn(rr))
        with open(path, "a", newline="", encoding="utf-8") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            w = csv.writer(f)
            for r in newrows:
                if key_fn(r) not in have:
                    w.writerow(r)
            fcntl.flock(f, fcntl.LOCK_UN)
    if "--yaz" in sys.argv:
        append(os.path.join(D, "temel_kalite.csv"), [("AMZN",) + r for r in rows], lambda r: (r[1], r[2]))
        kpi = [
            ("AMZN", "2026Q3", "aws_gelir_buyume_yy", 0.393, "6. çeyrek hızlanma; q/q +3,75 mr $ (2Ç'de +4,64)"),
            ("AMZN", "2026Q3", "aws_faaliyet_marji", round(17.773 / 45.98, 4), "2Ç26 0,394; 1Ç26 0,377"),
            ("AMZN", "2026Q3", "aws_birikmis_gelir_mr", 578, "3,6x yıllık AWS geliri; ağırlıklı kalan ömür 6,1 yıl (2Ç 496 / 6,4 yıl); Anthropic+OpenAI ~248 mr $ (%42,9, dış hesap)"),
            ("AMZN", "2026Q3", "fcf_ttm_mr", -42.357, "bülten; 2Ç26 -7,6; 1Ç26 +1,2; 3Ç25 +14,8"),
            ("AMZN", "2026Q3", "capex_nakit_3c_mr", 75.9, "yıl rehberi ~220; 2027 'meaningfully more' (rakamsız)"),
            ("AMZN", "2026Q3", "uzun_vadeli_borc_mr", 173.125, "2025 sonu 65,6; +115,1 mr $ 9 ayda ihraç; 80 mr $ teminatlı tedarikçi kredi tesisi 1Ç27-3Ç28"),
            ("AMZN", "2026Q3", "ticari_borc_mr", 158.72, "yıllık +52,7; ödenmemiş PPE artışı 9 ay +21,5 (geçen yıl +4,8)"),
        ]
        append(os.path.join(D, "kpi_takip.csv"), kpi, lambda r: (r[1], r[2]))
        print("yazildi")
