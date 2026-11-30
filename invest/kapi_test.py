#!/usr/bin/env python3
"""KAPI TEST SETİ (30.11 Enes onayı; Anthropic 'harness varsayımlarını test et'): her kural değişikliğinden önce çalıştır.
IYI = Enes'in itiraz etmediği/beğendiği tweetler (kapıdan GEÇMELİ), KOTU = Enes'in 'yapay zeka gibi' dediği ifadeler (DURMALI).
Kullanım: python3 invest/kapi_test.py  -> yanlış durdurma / yanlış geçirme sayısı; 0/0 değilse kural değişikliği yayına girmez.
Yeni örnek: Enes bir tweeti beğenirse IYI'ye, düzeltirse KOTU'ya ekle."""
import subprocess, os, sys
D = os.path.dirname(os.path.abspath(__file__))
IYI = [
 "$MU bugün yüzde 8 yukarıda.\nArkasında Koreli KB Securities'in bellek notu var.\n\nStok bu kadar azken fiyatı satıcı belirliyor.",
 "$SPY 40 haftalık ortalamanın hemen altında.\nOrtalama 734,5, fiyat 733. İki hafta önce en düşük 687'yi gördü.\n\nHaftalık kapanış 734,5 üstünde gelirse yükseliş trendi devam ediyor. Altında kapanırsa sıradaki destek 687.",
 "Alphabet ($GOOGL) bugün yüzde 6 yukarıda. Nedeni tek bir karşılaştırmada.\n\nModel aynı, üç katlık farkı etrafındaki yazılım yaratıyor.",
 "Deutsche Bank son 200 yılın 19 büyük teknoloji devrimine baktı. Çıkan sonuç yapay zeka hisseleri için bir takvim.\n\nGeçmişte bilgi teknolojisi hisseleri en iyi dönemlerinin zirvesini 5,5 yıl civarı sonra gördü.",
]
KOTU = [
 ("$TSLA'da bugün 5,4 milyon dolarlık call alındı. Bu bir yükseliş kumarı değil.", "127"),
 ("Bence bu bir günlük kumar değil.", "127"),
 ("Altında kapanışta 687 dibi yeniden gündeme gelir.", "128"),
 ("Bu hafta 734 üstünde kapanış gelirse düşüş bir sarsıntı olarak kalır.", "128"),
 ("Bence bu iskonto fazla.", "125"),
 ("Rehber orada kesilirse bu düşük fiyatı haklı bulurum.", "125"),
 ("Tahmin revizyonu aşağı dönerse görüşümü değiştiririm.", "118-B"),
 ("Katalizör şubat sonundaki bilanço.", "125"),
 ("Risk masada kalır.", "54-H"),
]
def yasak(t, kalip="D"):
    o = subprocess.run([sys.executable, os.path.join(D, "yasak.py")], input=t, capture_output=True, text=True, env={**os.environ, "KALIP": kalip}).stdout
    return "YASAK VAR" in o, o
yd = [t[:50] for t in IYI if yasak(t)[0]]
yg = [(t[:50], k) for t, k in KOTU if not yasak(t)[0]]
print(f"KAPI TEST: yanlış durdurma {len(yd)}/{len(IYI)}, yanlış geçirme {len(yg)}/{len(KOTU)}")
for x in yd: print("  DURDURULDU (olmamalı):", x)
for x, k in yg: print(f"  GEÇTİ (olmamalı, kural {k}):", x)
print("KAPI TEST TAMAM" if not yd and not yg else "KAPI TEST HATA -> kural değişikliğini yayına alma")
