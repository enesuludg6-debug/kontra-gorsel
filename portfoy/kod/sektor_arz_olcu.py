"""Sektör oturum 2 (elektrik/enerji/soğutma): brüt marj eğilimi + beklenti evresi etiketi (12 §14-4).
Girdi: UW get_income_statements (çeyreklik gelir, brüt kâr, mn $), UW get_analyst_ratings (06-12.2026,
firma başına son not), UW 1Y kapanış/52h aralığı (11.12.2026), EPS: VRT/NVT/ETN şirket rehberi + AV konsensüs,
GEV TIKR/Redburn konsensüsü. Çıktı: veri/sektor_brut_marj.csv, veri/sektor_evre.csv"""
import csv, os
V = os.path.join(os.path.dirname(__file__), '..', 'veri')
Q = ['2024Q3','2024Q4','2025Q1','2025Q2','2025Q3','2025Q4','2026Q1','2026Q2','2026Q3']
GELIR_BK = {  # (gelir, brüt kâr) mn $
 'VRT': [(2073.5,756.4),(2346.4,870.2),(2036.0,686.5),(2638.1,896.6),(2675.8,1010.7),(2880.0,1121.4),(2649.5,999.7),(3274.3,1234.9),(4312.8,1643.4)],
 'NVT': [(782.0,311.1),(752.2,299.5),(809.3,313.7),(963.1,371.8),(1054.0,394.7),(1066.7,388.9),(1242.0,445.6),(1471.3,558.0),(1514.9,542.9)],
 'ETN': [(6345,2444),(6240,2428),(6377,2447),(7028,2597),(6988,2675),(7055,2598),(7451,2652),(8531,2855),(8947,3105)],
 'GEV': [(8913,1109),(10558,2123),(8032,1470),(9111,1846),(9969,1898),(10956,2321),(9339,1781),(11104,2361),(12642,3107)],
}
rows = []
for t, s in GELIR_BK.items():
    gm = [bk/g*100 for g, bk in s]
    for i, q in enumerate(Q):
        yoy = (gm[i]-gm[i-4])*100 if i >= 4 else None
        gb = (s[i][0]/s[i-4][0]-1)*100 if i >= 4 else None
        rows.append([t, q, round(s[i][0],1), round(gm[i],2), '' if yoy is None else round(yoy), '' if gb is None else round(gb,1)])
    son4 = sum(b for _, b in s[-4:])/sum(g for g, _ in s[-4:])*100
    once4 = sum(b for _, b in s[-8:-4])/sum(g for g, _ in s[-8:-4])*100
    print(f"{t}: brüt marj son çeyrek {gm[-1]:.1f}% (yıllık {(gm[-1]-gm[-5])*100:+.0f} bp) | son 4Ç {son4:.1f}% vs önceki 4Ç {once4:.1f}% ({(son4-once4)*100:+.0f} bp)")
with open(os.path.join(V,'sektor_brut_marj.csv'),'w',newline='') as f:
    w = csv.writer(f); w.writerow(['hisse','ceyrek','gelir_mn','brut_marj_yuzde','yillik_degisim_bp','gelir_buyume_yuzde']); w.writerows(rows)

# Beklenti evresi: fiyat 11.12.2026, 52h aralık, al oranı (06-12.2026 firma başına son not), EPS yıl0 (≈geçmiş) / yıl1 (ileri)
EVRE = {  # fiyat, 52h_dusuk, 52h_yuksek, al, toplam, eps0, eps1, eps_kaynak
 'VRT': (172.29,149.83,376.23, 9,13, 7.15, 9.91,'2026 rehber / 2027 konsensüs (oturum 1)'),
 'NVT': (110.49, 94.99,184.34, 7, 8, 5.37, 6.77,'2026 rehber / 2027 stockanalysis (10.2026, eski)'),
 'ETN': (320.37,311.33,459.96, 8,10,13.78,16.47,'AV konsensüs 14.12.2026'),
 'GEV': (684.93,614.19,1174.86,9,14,15.68,23.1,'2026 normalize konsensüs (Redburn notu) / 2027 TIKR 34x ileri F/K ima'),
}
out = []
for t,(p,lo,hi,al,n,e0,e1,k) in EVRE.items():
    yer = (p-lo)/(hi-lo)*100; fk0, fk1 = p/e0, p/e1; oran = al/n*100
    evre = 3 if (oran > 85 and fk0/fk1 > 2) else (1 if (yer < 25 and oran < 75) else 2)
    out.append([t,p,round(yer,1),round(oran,1),round(fk0,1),round(fk1,1),round(fk0/fk1,2),evre,k])
    print(f"{t}: 52h yer %{yer:.0f} | al %{oran:.0f} ({al}/{n}) | F/K {fk0:.1f} / {fk1:.1f} (oran {fk0/fk1:.2f}) | evre {evre}")
with open(os.path.join(V,'sektor_evre.csv'),'w',newline='') as f:
    w = csv.writer(f); w.writerow(['hisse','fiyat','52h_yer_yuzde','al_orani','fk_yil0','fk_yil1','fk_orani','evre','eps_kaynak']); w.writerows(out)
