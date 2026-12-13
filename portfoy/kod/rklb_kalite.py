"""RKLB kazanç kalitesi ilk hesap (12 §10-1) ve takip göstergeleri (12 §7-4).
Kaynak: Unusual Whales gelir/nakit/bilanço tabloları (13.12.2026 çekildi), Q3 2026 basın bülteni
ve 10-Q özeti (sec-api.io). Tutarlar milyon $.
Çıktı: veri/temel_kalite.csv ve veri/kpi_takip.csv dosyalarına YALNIZ satır ekler (kilitli).
"""
import csv, fcntl, os

Q = ["2024Q4", "2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1", "2026Q2", "2026Q3"]
rev = [132.388, 122.569, 144.498, 155.080, 179.652, 200.348, 234.066, 267.834]
gp = [36.817, 35.247, 46.388, 57.314, 68.232, 76.493, 84.576, 90.071]
cogs = [95.571, 87.322, 98.110, 97.766, 111.420, 123.855, 149.490, 177.763]
ni = [-52.345, -60.616, -66.414, -18.257, -52.922, -45.022, -49.258, -79.677]
opi = [-51.549, -59.188, -59.639, -58.969, -51.042, -55.969, -57.514, -79.189]
ocf = [-2.387, -54.225, -23.242, -23.523, -64.531, -50.332, -84.075, 7.153]
capex = [21.554, 28.677, 32.042, 45.912, 49.654, 27.065, 26.047, 31.073]
sbc = [16.872, 19.234, 17.933, 15.727, 18.205, 28.116, 19.561, 18.324]
ar = [111.531, 122.536, 136.173, 120.602, 122.986, 175.210, 235.890, 152.242]
inv = [119.074, 125.588, 130.232, 144.999, 158.407, 183.146, 266.931, 280.885]
ta = [1184.342, 1254.973, 1553.233, 2221.395, 2324.478, 2819.941, 4187.374, 6568.707]

rows = []
for i, q in enumerate(Q):
    rows += [
        (q, "brut_marj_gaap", round(gp[i] / rev[i], 4)),
        (q, "sbc_gelir", round(sbc[i] / rev[i], 4)),
        (q, "dso_gun", round(ar[i] / rev[i] * 91, 1)),
        (q, "stok_gun", round(inv[i] / cogs[i] * 91, 1)),
        (q, "fcf_mn", round(ocf[i] - capex[i], 1)),
        (q, "fcf_sbc_sonrasi_mn", round(ocf[i] - capex[i] - sbc[i], 1)),
        # zarar eden şirkette ocf/ni > 1 => nakit kaybı net zarardan büyük (kötü)
        (q, "ocf_net_zarar_orani", round(ocf[i] / ni[i], 2)),
    ]

def ttm(x, end):  # end dahil son 4 çeyrek
    return sum(x[end - 3:end + 1])

e = 7
ttm_rows = [
    ("TTM_2026Q3", "ocf_net_zarar_orani", round(ttm(ocf, e) / ttm(ni, e), 2)),
    ("TTM_2026Q3", "sbc_gelir", round(ttm(sbc, e) / ttm(rev, e), 4)),
    ("TTM_2026Q3", "fcf_mn", round(ttm(ocf, e) - ttm(capex, e), 1)),
    ("TTM_2026Q3", "fcf_sbc_sonrasi_mn", round(ttm(ocf, e) - ttm(capex, e) - ttm(sbc, e), 1)),
    ("TTM_2026Q3", "tahakkuk_orani", round((ttm(ni, e) - ttm(ocf, e)) / ((ta[3] + ta[7]) / 2), 4)),
    ("8C_2026Q3", "ocf_net_zarar_orani", round(sum(ocf) / sum(ni), 2)),
    # Q3 2026 GAAP-non-GAAP köprüsü (basın bülteni)
    ("2026Q3", "gaap_faaliyet_zarari_mn", -79.189),
    ("2026Q3", "nongaap_faaliyet_zarari_mn", -27.425),
    ("2026Q3", "kopru_sbc_mn", 18.324),
    ("2026Q3", "kopru_islem_gideri_mn", 21.340),
    ("2026Q3", "kopru_satin_alma_amortisman_mn", 11.884),
    ("2026Q3", "brut_marj_nongaap", 0.384),
    ("2026Q3", "altman_z_yaklasik", 28.4),
    ("2026Q3", "piotroski_f_yaklasik", 5),
]
rows += ttm_rows

def append(path, header, data):
    new = not os.path.exists(path) or os.path.getsize(path) == 0
    with open(path, "a", newline="") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0, 2)
        if f.tell() == 0:
            new = True
        w = csv.writer(f)
        if new:
            w.writerow(header)
        w.writerows(data)
        fcntl.flock(f, fcntl.LOCK_UN)

base = os.path.join(os.path.dirname(__file__), "..", "veri")
append(os.path.join(base, "temel_kalite.csv"), ["hisse", "ceyrek", "olcu", "deger"],
       [("RKLB",) + r for r in rows])

kpi = [
    ("RKLB", "2026Q3", "birikmis_siparis_mn", 3570, "Launch 1850 / Space Systems 1720; 12 ayda gelire donen %32,9 (Q2: %45,5)"),
    ("RKLB", "2026Q2", "birikmis_siparis_mn", 2360, "~%40 Launch / %60 Space Systems"),
    ("RKLB", "2025Q4", "birikmis_siparis_mn", 1850, "Launch payi ~%26"),
    ("RKLB", "2026Q3", "nongaap_brut_marj", 0.384, "Q2 0,415; Q4'25 0,443; Q4 rehber 0,39-0,41"),
    ("RKLB", "2026Q2", "nongaap_brut_marj", 0.415, ""),
    ("RKLB", "2025Q4", "nongaap_brut_marj", 0.443, ""),
    ("RKLB", "2026Q3", "fcf_mn", -23.9, "OCF +7,2 (uydu kilometre tasi odemeleri/avans), capex 31,1"),
    ("RKLB", "2026Q2", "fcf_mn", -110.1, ""),
    ("RKLB", "2026Q1", "fcf_mn", -77.4, ""),
    ("RKLB", "2026Q3", "hisse_sayisi_tercihli_dahil_mn", 680.1, "adi 639,2 + Seri A tercihli 40,95; Q4'25 589,5; Iridium kapanisinda ~+42,5"),
    ("RKLB", "2025Q4", "hisse_sayisi_tercihli_dahil_mn", 589.5, "adi 543,6 + tercihli 45,95"),
    ("RKLB", "2026Q3", "neutron_ilk_ucus", "NET 2027", "8-K 14.10.2026; tarih/ceyrek verilmedi; onceki: Q4 2026 (Subat 2026), 2026 (Kasim 2025), 2025 ortasi"),
    ("RKLB", "2026Q3", "launch_segment_geliri_mn", 53.1, "Electron+HASTE; Q2 44,6; Space Systems 214,8 (Q2 189,5)"),
]
append(os.path.join(base, "kpi_takip.csv"), ["hisse", "ceyrek", "gosterge", "deger", "not"], kpi)

for r in rows:
    print(r)
