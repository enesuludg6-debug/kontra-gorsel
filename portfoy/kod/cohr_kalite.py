"""COHR kazanç kalitesi ilk hesap (12 §10-1) ve takip göstergeleri (12 §7-4).
Kaynak: Unusual Whales gelir/nakit/bilanço tabloları (13.12.2026 çekildi; ölçek hataları basın
bülteniyle düzeltildi), Q1 FY27 ve Q4 FY26 basın bültenleri (8-K Ex.99.1), FY26 10-K (ir.coherent.com).
Tutarlar milyon $. Çeyrek etiketi takvim çeyreği (COHR mali yılı Haziran'da biter: 2026Q3 = FY27 Q1).
Çıktı: veri/temel_kalite.csv ve veri/kpi_takip.csv dosyalarına YALNIZ satır ekler (kilitli).
"""
import csv, fcntl, os

Q = ["2024Q4", "2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1", "2026Q2", "2026Q3"]
rev = [1434.665, 1497.879, 1529.436, 1581.378, 1685.629, 1805.641, 2045.500, 2370.324]
gp = [509.351, 527.690, 560.149, 579.200, 622.820, 679.945, 787.000, 927.765]
ni = [101.542, 1.765, -98.111, 225.196, 143.814, 181.673, 236.201, 381.601]  # net kâr (azınlık dahil)
ocf = [187.379, 162.957, 130.284, 45.955, 57.900, -93.797, 69.456, -92.681]
capex = [105.683, 111.819, 131.350, 103.946, 153.598, 289.684, 555.681, 775.547]
# SBC: 2025Q2 UW verisi (160,1) ölçek/kalem hatası şüphesi -> None; 2026Q2-Q3 basın bülteni
sbc = [40.729, 40.960, None, 44.134, 42.768, 49.147, 53.900, 73.200]
ar = [891.789, 1010.028, 1019.824, 1072.043, 1098.697, 1187.900, 1343.300, 1604.217]
inv = [1344.563, 1391.525, 1437.636, 1632.605, 1847.907, 2126.800, 2581.000, 3341.373]
inv_cf = [-11.740, -30.780, -202.630, -219.120, -202.253, -278.047, -483.580, -737.082]  # nakit akışı stok değişimi
ta = [14197.334, 14444.825, 14910.936, 14698.845, 15087.717, 17286.700, 18299.900, 20247.646]
cogs = [r - g for r, g in zip(rev, gp)]

rows = []
for i, q in enumerate(Q):
    rows += [
        (q, "gelir_mn", round(rev[i], 1)),
        (q, "brut_marj_gaap", round(gp[i] / rev[i], 4)),
        (q, "isletme_nakdi_mn", round(ocf[i], 1)),
        (q, "capex_mn", round(capex[i], 1)),
        (q, "fcf_mn", round(ocf[i] - capex[i], 1)),
        (q, "ocf_net_kar", round(ocf[i] / ni[i], 2) if ni[i] > 0 else "zarar"),
        (q, "dso_gun", round(ar[i] / rev[i] * 91, 1)),
        (q, "stok_gun", round(inv[i] / cogs[i] * 91, 1)),
        (q, "stok_nakit_etkisi_mn", inv_cf[i]),
    ]
    if sbc[i] is not None:
        rows += [(q, "sbc_gelir", round(sbc[i] / rev[i], 4)),
                 (q, "fcf_sbc_sonrasi_mn", round(ocf[i] - capex[i] - sbc[i], 1))]

def s(x, a, b):
    return sum(x[a:b + 1])

e = 7  # 2026Q3
ttm_ni, ttm_ocf = s(ni, 4, e), s(ocf, 4, e)
ttm_rev = s(rev, 4, e)
ttm_sbc = s(sbc, 4, e)
rows += [
    ("TTM_2026Q3", "ocf_net_kar", round(ttm_ocf / ttm_ni, 2)),
    ("8C_2026Q3", "ocf_net_kar", round(sum(ocf) / sum(ni), 2)),
    ("TTM_2026Q3", "fcf_mn", round(ttm_ocf - s(capex, 4, e), 1)),
    ("TTM_2026Q3", "fcf_sbc_sonrasi_mn", round(ttm_ocf - s(capex, 4, e) - ttm_sbc, 1)),
    ("TTM_2026Q3", "sbc_gelir", round(ttm_sbc / ttm_rev, 4)),
    ("TTM_2026Q3", "capex_gelir", round(s(capex, 4, e) / ttm_rev, 4)),
    ("TTM_2026Q3", "tahakkuk_orani", round((ttm_ni - ttm_ocf) / ((ta[3] + ta[7]) / 2), 4)),
    ("TTM_2026Q3", "stok_nakit_etkisi_mn", round(s(inv_cf, 4, e), 1)),
]

# GAAP - non-GAAP köprüsü, FY27 Q1 (basın bülteni)
rows += [
    ("2026Q3", "brut_marj_nongaap", 0.406),
    ("2026Q2", "brut_marj_nongaap", 0.402),
    ("2026Q1", "brut_marj_nongaap", 0.390),
    ("2025Q3", "brut_marj_nongaap", 0.387),
    ("2026Q3", "gaap_faaliyet_kari_mn", 377.9),
    ("2026Q3", "nongaap_faaliyet_kari_mn", 550.3),
    ("2026Q3", "kopru_sbc_mn", 73.2),
    ("2026Q3", "kopru_satin_alma_amortisman_mn", 69.5),
    ("2026Q3", "kopru_entegrasyon_mn", 21.2),
    ("2026Q3", "kopru_yeniden_yapilanma_mn", 8.6),
    ("2026Q3", "gaap_nongaap_fark_gelir", round(172.4 / 2370.3, 4)),
    ("2026Q3", "gaap_net_kar_vergi_geliri_mn", 22.8),
    ("FY26", "tekrar_eden_tek_seferlik_mn", round(63.4 + 80.2 + 64.4, 1)),  # yeniden yapılanma+entegrasyon+değer düşüklüğü
    ("FY26", "isletme_nakdi_mn", 79.5),
    ("FY26", "capex_mn", 1102.9),
    ("FY26", "stok_nakit_etkisi_mn", -1183.0),
    ("FY26", "satin_alma_taahhudu_mn", 11800),
    ("FY26", "en_buyuk_musteri_gelir_payi", 0.20),
    ("FY26", "ikinci_musteri_gelir_payi", 0.12),
    ("FY25", "en_buyuk_musteri_gelir_payi", 0.12),
    ("2026Q3", "dc_iletisim_gelir_payi", round(1951.7 / 2370.3, 4)),
    ("2026Q3", "kuzey_amerika_gelir_payi", round(1593.9 / 2370.3, 4)),
    ("2026Q3", "cin_gelir_payi", round(305.1 / 2370.3, 4)),
]

# Altman Z (piyasa değerli klasik), 2026Q3
wc = 7924.266 - 3456.637
re_ = 1738.943
ebit_ttm = 198.6 + 226.3 + 253.8 + 377.9
mve = 255.83 * 196.2
tl = 8585.913
z = (1.2 * wc / ta[e] + 1.4 * re_ / ta[e] + 3.3 * ebit_ttm / ta[e]
     + 0.6 * mve / tl + 1.0 * ttm_rev / ta[e])
z_defter = (1.2 * wc / ta[e] + 1.4 * re_ / ta[e] + 3.3 * ebit_ttm / ta[e]
            + 0.6 * 11330.0 / tl + 1.0 * ttm_rev / ta[e])  # piyasa değeri yerine defter özkaynağı
rows += [("2026Q3", "altman_z_piyasa", round(z, 2)), ("2026Q3", "altman_z_defter", round(z_defter, 2))]

def append(path, header, data):
    with open(path, "a", newline="") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0, 2)
        w = csv.writer(f)
        if f.tell() == 0:
            w.writerow(header)
        w.writerows(data)
        fcntl.flock(f, fcntl.LOCK_UN)

if __name__ == "__main__":
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "veri")
    append(os.path.join(base, "temel_kalite.csv"), ["hisse", "ceyrek", "olcu", "deger"],
           [("COHR",) + r for r in rows])
    kpi = [
        ("COHR", "2026Q3", "isletme_nakdi_mn", -92.7, "FY27 Q1; FCF -868; stok nakit etkisi -737; tez kirilma: 2 ceyrek daha negatif (Ara-26, Mar-27)"),
        ("COHR", "2026Q2", "isletme_nakdi_mn", 69.5, "FY26 Q4; capex 555,7"),
        ("COHR", "2026Q1", "isletme_nakdi_mn", -93.8, "FY26 Q3; capex 289,7"),
        ("COHR", "2026Q3", "stok_gun", round(inv[7] / cogs[7] * 91, 1), "stok 3341 mn; 1 yil once 148 gun; FY26 sonu WIP 1557 / hammadde 660 / mamul 364"),
        ("COHR", "2026Q2", "stok_gun", round(inv[6] / cogs[6] * 91, 1), ""),
        ("COHR", "2025Q3", "stok_gun", round(inv[3] / cogs[3] * 91, 1), ""),
        ("COHR", "2026Q3", "musteri_on_odeme_sozlesme_yuk_mn", 333, "10-Q: sozlesme yukumlulugu 63 -> 333 (LTA on odemeleri/NRE); Haz-25 ve Haz-26: 63"),
        ("COHR", "2026Q3", "nongaap_brut_marj", 0.406, "Q2 FY27 rehber %40-42; hedef CY2028 sonu >%45; Q4 FY26 0,402; Q1 FY26 0,387"),
        ("COHR", "2026Q3", "net_borc_mn", 2247.7, "borc 4000,6 - nakit 1552,9 - KV yatirim 200 (kisitli nakit 583 haric); Haz-26: 1235,2; ceyrekte +773 yeni yabanci istirak kredisi"),
        ("COHR", "2026Q2", "net_borc_mn", 1235.2, "borc 3222,2 - nakit 1162 - KV yatirim 825"),
        ("COHR", "2026Q3", "seyreltilmis_hisse_mn", 202.0, "1 yil once 190,7 (+%5,9: Nvidia 7,79 mn + SBC); 2 mr $ geri alim yetkisi (19.11.2026)"),
    ]
    append(os.path.join(base, "kpi_takip.csv"), ["hisse", "ceyrek", "gosterge", "deger", "not"], kpi)
    for r in rows:
        print(r)
