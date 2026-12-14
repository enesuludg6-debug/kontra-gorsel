"""12 §7-10 / §7-11 / §7-2 (Ö-14): RKLB aşağı yön kartı, büyümenin kalitesi, söz karnesi tutma oranı.
Girdiler: 10-Q Q3 2026 (IR sayfası), görüşme dökümleri (AV Q2/Q3, Fool Q4'25/Q1'26), veri/yonetim_soz_karnesi.csv.
Çıktı: veri/rklb_asagi_yon.csv + ekran. Kullanım: python3 kod/rklb_asagi_yon.py  (mn $)"""
import csv, os
D = os.path.join(os.path.dirname(__file__), '..', 'veri')
out = []
def yaz(k, v, n=''):
    out.append((k, round(v, 3) if isinstance(v, float) else v, n)); print(f"{k:42} {v if not isinstance(v, float) else round(v, 2):>10}  {n}")

# --- 1. Söz karnesi tutma oranı
R = [r for r in csv.DictReader(open(os.path.join(D, 'yonetim_soz_karnesi.csv'))) if r['hisse'] == 'RKLB']
def oran(rows):
    s = [r for r in rows if r['sonuc'] in ('tuttu', 'tutmadı', 'kısmen', 'revize')]
    p = sum(1 if r['sonuc'] == 'tuttu' else 0.5 if r['sonuc'] in ('kısmen', 'revize') else 0 for r in s)
    return p, len(s)
for kat in ['neutron_takvim', 'rehber', 'electron', 'marj_favok', 'seyrelme', 'iridium', None]:
    rows = [r for r in R if kat is None or f'kategori={kat}' in r['not']]
    p, n = oran(rows)
    yaz(f'soz_tutma_{kat or "toplam"}', f'{p:g}/{n}' + (f' (%{100*p/n:.0f})' if n else ''), f'bekleyen {sum(r["sonuc"]=="bekliyor" for r in rows)}')

# --- 2. Pist (§7-10a)
nakit = 4448 + 256.2            # Q3'26 nakit + menkul kıymet
fcf_q = [-114.2, -77.4, -110.1, -23.9]   # Q4'25..Q3'26 non-GAAP FCF
yakim_ay = -sum(fcf_q) / 12
yakim_kotu = -min(fcf_q) / 3
yaz('likidite_once_mn', nakit, 'Q3 2026; +150 mn $ OSC kredisi taahhüdü hariç')
yaz('aylik_yakim_12ay_mn', yakim_ay, 'son 4 çeyrek FCF ortalaması')
yaz('aylik_yakim_kotu_ceyrek_mn', yakim_kotu, 'Q4 2025')
yaz('pist_once_ay', nakit / yakim_ay)
yaz('pist_once_kotu_ay', nakit / yakim_kotu)
for ad, lik, yak, irdm in [('baz', 1250, yakim_ay, 0), ('stres', 1000, yakim_kotu * 1.25, 0)]:
    # Iridium sonrası: Spice 1-1,5 mr $ likidite; Iridium FCF'si yalnız kendi faiz/borç servisini karşılar varsayımı (muhafazakâr, irdm=0)
    yaz(f'pist_sonra_{ad}_ay', lik / (yak - irdm), f'likidite {lik}, yakım {yak:.1f}/ay, Iridium net katkı {irdm}')

# --- 3. Sözleşmeli taban (§7-10d)
bs, pay12 = 3573.0, 0.33
ttm_gelir = 179.7 + 200.3 + 234.1 + 267.8
yaz('birikmis_mn', bs, 'tamamı uzun vadeli sabit fiyat; fesih hakkı + fesih bedeli (10-Q)')
yaz('birikmis_12ay_mn', bs * pay12, f'= son 12 ay gelirinin %{100*bs*pay12/ttm_gelir:.0f}')
yaz('sozlesme_yukumlulugu_mn', 423.6, f'peşin tahsil edilmiş kısım = birikmişin %{100*423.6/bs:.1f}, son 12 ay gelirinin %{100*423.6/ttm_gelir:.0f}')
# 12 ay dönüşüm, dolar bazında
for q, b, p in [('Q4_25', 1850, .37), ('Q1_26', 2200, .36), ('Q2_26', 2356, .455), ('Q3_26', 3573, .329)]:
    yaz(f'birikmis_12ay_{q}_mn', b * p, f'pay %{100*p:.1f}')

# --- 4. Ayı senaryosu hisse başı değer (§7-10c), Iridium kapanmış, seyrelme dahil
hisse_pf = 680.1 + 42.5
irdm_ev = 495 * 8            # Iridium 2025 OEBITDA 495 mn $ x 8
net_borc_pf = 1800 - 1250
gelir27_rklb = 1250          # Iridium hariç kaba 2027
for ad, evs, ek_seyrelme in [('ayi_sert', 6, 0.10), ('ayi_ilimli', 10, 0.05)]:
    ev = gelir27_rklb * evs + irdm_ev
    h = hisse_pf * (1 + ek_seyrelme)
    yaz(f'{ad}_hisse_basi_$', (ev - net_borc_pf) / h, f'RKLB {evs}x 2027 satış + Iridium 8x FAVÖK; net borç {net_borc_pf}; hisse {h:.0f} mn (+%{ek_seyrelme*100:.0f} ek ihraç)')

# --- 5. Büyümenin kalitesi (§7-11): pro forma (Geost+Mynaric+Motiv 01.01.2025'ten konsolide) = satın alma hariç büyüme vekili
yaz('buyume_q3_raporlanan_%', 100 * (267.8 / 155.1 - 1))
yaz('buyume_q3_proforma_%', 100 * (267.834 / 179.580 - 1), 'satın almalar iki dönemde de var')
yaz('buyume_9a_raporlanan_%', 100 * (702.248 / (122.6 + 144.5 + 155.1) - 1))
yaz('buyume_9a_proforma_%', 100 * (723.714 / 493.455 - 1))
yaz('mynaric_motiv_q3_gelir_mn', 26.042 + 5.877)
yaz('faaliyet_marji_q3_%', 100 * -79.2 / 267.8)
yaz('faaliyet_marji_q3_mynaric_motiv_haric_%', 100 * (-79.2 + 13.651 - 1.227) / (267.8 - 26.042 - 5.877))
for seg, g, gp, g0, gp0 in [('launch_q3', 53.074, 18.749, 40.921, 23.758), ('ss_q3', 214.760, 71.322, 114.159, 33.556),
                            ('launch_9a', 161.323, 66.082, 123.159, 45.195), ('ss_9a', 540.925, 185.058, 298.988, 93.754)]:
    yaz(f'brut_marj_{seg}_%', 100 * gp / g, f'önceki yıl %{100*gp0/g0:.1f}')

with open(os.path.join(D, 'rklb_asagi_yon.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['olcu', 'deger', 'not']); w.writerows(out)
