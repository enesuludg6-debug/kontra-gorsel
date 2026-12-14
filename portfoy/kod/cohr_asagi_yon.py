"""COHR aşağı yön kartı (12 §7-10) + yönetim söz karnesi tutma oranı (12 §7-2).
Girdi: 10-Q Q1 FY27 (30.09.2026, sec.gov iivi-20260930.htm) rakamları elle aktarıldı (mn $).
Çıktı: veri/temel_kalite.csv'ye COHR 2026Q3 satırları (tekrar yazmaz), ekrana özet.
Çalıştır: python3 kod/cohr_asagi_yon.py"""
import csv, os
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(KOK, 'veri')

# --- Likidite (30.09.2026, 10-Q) ---
nakit, kv_yatirim = 1553.0, 200.0             # kısıtsız; kısıtlı 583 ayrı (604'ü SiC LLC'de)
revolver_bos = 669.0                           # 700 mn $ revolver, çekilmemiş
agu_tesis_bos = 950.0 - 598.0                  # Ağustos 2026 tesisi (garantisiz, yabancı iştirak)
yerel_hat_bos = 475.0 - 205.0                  # 2026 kredi hatları (yerel para)
likidite = nakit + kv_yatirim + revolver_bos + agu_tesis_bos + yerel_hat_bos

# --- Yakım senaryoları (FCF, mn $) ---
fcf_q1 = -868.2                                # Q1 FY27 (işletme nakdi -92,7, capex 775,5)
fcf_4c = -1834.0                               # son 4 çeyrek
fcf_kons_fy27 = -704.0                         # Tikr aktarımı, FY27 tamamı
yakim = {
    'Q1 FY27 hızı': -fcf_q1 / 3,
    'son 4 çeyrek ort.': -fcf_4c / 12,
    'konsensüs FY27 kalan 9 ay': max((-fcf_kons_fy27 + fcf_q1) / 9, 0.0),   # Q1 zaten -868 → kalan dönem pozitif ima
}
pist = {k: (likidite / v if v > 0 else float('inf')) for k, v in yakim.items()}
geri_alim = 2000.0
pist_geri_alim = {k: ((likidite - geri_alim) / v if v > 0 else float('inf')) for k, v in yakim.items()}

# --- Borç ve vade (10-Q) ---
borc = {'Term A (Eyl 2030, springing)': 1140.6, 'Term B-3 (Tem 2029)': 1080.0,
        '%5 tahvil (2029)': 990.0, 'Ağustos 2026 tesisi (~Ağu 2029)': 598.0,
        '2026 kredi hatları (Haz-Ağu 2029)': 204.8, 'diğer': 6.7 + 13.2}
toplam_borc = sum(borc.values())                # 10-Q: 4.000,6
kiralama = 346.4                                # UW capital_lease_obligations → K-002'deki 4,35 = 4,00 + 0,35
vade_2029 = 1080.0 + 990.0 + 598.0 + 204.8

# --- Sözleşmeli taban ---
sozlesme_yuk = 333.0                            # 30.09.2026 (172 kısa + 161 uzun vade)
gelir_4c = 1685.6 + 1805.6 + 2045.5 + 2370.3    # Ara-25..Eyl-26
capex_4c = 153.6 + 289.7 + 555.7 + 775.5
nvda_hisse = 2000.0                              # Mart 2026 özkaynak; müşteri ön ödemesi değil
on_odeme_artis_4c = 333.0 - 80.0                 # Eyl-25 ~80 (opencapital YoY verisi: 80 → 70 Mar-26; yaklaşık)

# --- Ayı senaryosu, seyrelme dahil ---
eps_cy27 = 13.06; ayi_carpan = 15.0
hisse = 202.0; fiyat = 255.83
ayi_eps = eps_cy27 * (1 - 0.30)                  # neocloud capex -%40 (BI), InP fiyat normalleşmesi
ayi_deger_seyrelmesiz = ayi_eps * ayi_carpan
ihrac = 1500.0                                   # finansman açığı hisseyle kapanırsa
yeni_hisse = ihrac / ayi_deger_seyrelmesiz
ayi_deger = ayi_eps * hisse / (hisse + yeni_hisse) * ayi_carpan
ayi_eps_kesintisiz = eps_cy27 * ayi_carpan       # bant 'ucuz' çarpanı, EPS tutarsa

def yaz(rows):
    yol = os.path.join(V, 'temel_kalite.csv')
    mevcut = set()
    with open(yol) as f:
        for r in csv.reader(f): mevcut.add(tuple(r[:3]))
    with open(yol, 'a', newline='') as f:
        w = csv.writer(f)
        for r in rows:
            if (r[0], r[1], r[2]) not in mevcut: w.writerow(r)

# --- Söz karnesi ---
def karne(hisse_adi='COHR'):
    say = {'tuttu': 0, 'tutmadı': 0, 'kısmen': 0, 'bekliyor': 0}
    kat = {}
    with open(os.path.join(V, 'yonetim_soz_karnesi.csv')) as f:
        for r in csv.DictReader(f):
            if r['hisse'] != hisse_adi: continue
            s = r['sonuc'].strip(); say[s] = say.get(s, 0) + 1
            k = (r['not'].split('kategori=')[-1].split(';')[0].strip() if 'kategori=' in r['not'] else 'diger')
            kat.setdefault(k, {}).setdefault(s, 0); kat[k][s] += 1
    sonuc = say['tuttu'] + say['tutmadı'] + say['kısmen']
    oran = (say['tuttu'] + 0.5 * say['kısmen']) / sonuc if sonuc else float('nan')
    return say, oran, kat

if __name__ == '__main__':
    print(f"Likidite: {likidite:,.0f} mn $ (nakit+KV {nakit+kv_yatirim:,.0f}, revolver {revolver_bos:,.0f}, iştirak hatları {agu_tesis_bos+yerel_hat_bos:,.0f})")
    for k in yakim:
        print(f"  pist [{k}]: aylık yakım {yakim[k]:,.0f} → {pist[k]:.1f} ay; 2 mr $ geri alım tamamen nakitle yapılırsa {pist_geri_alim[k]:.1f} ay")
    print(f"Toplam borç {toplam_borc:,.1f} (10-Q 4.000,6) + kiralama {kiralama} = {toplam_borc+kiralama:,.0f} (K-002 4.347)")
    print(f"2029'da vadesi gelen: {vade_2029:,.0f} mn $ (%{vade_2029/toplam_borc*100:.0f}); Term A springing ile fiilen 2029'a çekilebilir → {vade_2029+1140.6:,.0f}")
    print(f"Sözleşme yükümlülüğü / son 4Ç gelir: %{sozlesme_yuk/gelir_4c*100:.1f}; ön ödeme artışı (~{on_odeme_artis_4c:.0f}) / capex 4Ç ({capex_4c:,.0f}): %{on_odeme_artis_4c/capex_4c*100:.0f}; NVIDIA hissesi dahil: %{(on_odeme_artis_4c+nvda_hisse)/capex_4c*100:.0f}")
    print(f"Ayı: EPS {ayi_eps:.2f} × {ayi_carpan:.0f} = {ayi_deger_seyrelmesiz:.0f}; {ihrac:.0f} mn $ ihraçla +{yeni_hisse:.1f} mn hisse → {ayi_deger:.0f} $ ({(ayi_deger/fiyat-1)*100:+.0f}%). EPS tutarsa ayı çarpanı: {ayi_eps_kesintisiz:.0f} $")
    say, oran, kat = karne()
    print(f"Söz karnesi COHR: {say}; tutma oranı (kısmen=0,5): %{oran*100:.0f}")
    for k, v in kat.items(): print(f"  {k}: {v}")
    yaz([['COHR', '2026Q3', 'likidite_mn', f'{likidite:.0f}'],
         ['COHR', '2026Q3', 'pist_ay_q1_hizi', f"{pist['Q1 FY27 hızı']:.1f}"],
         ['COHR', '2026Q3', 'pist_ay_4c_ort', f"{pist['son 4 çeyrek ort.']:.1f}"],
         ['COHR', '2026Q3', 'borc_2029_vade_mn', f'{vade_2029:.0f}'],
         ['COHR', '2026Q3', 'sozlesme_yuk_gelir', f'{sozlesme_yuk/gelir_4c:.4f}'],
         ['COHR', '2026Q3', 'ayi_deger_seyrelmeli', f'{ayi_deger:.0f}'],
         ['COHR', '2026Q3', 'soz_tutma_orani', f'{oran:.3f}']])
