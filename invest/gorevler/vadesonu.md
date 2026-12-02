# Cuma vade sonu tweeti 16:20 TSİ (kural 147-13, Enes 01.12 onayı) — ABD açılışından (17:30) önce
ABD piyasası kapalıysa (tatil) tweet yok.
1. UW: get_max_pain (SPY, QQQ ve bu hafta en çok konuşulan 2 hisse; bugünkü vade satırı), get_gex_levels source=oi (aynı 4 ticker: put wall / gamma flip / call wall), gerekirse get_greek_exposure_by_expiry (bugünkü vadede gamma yükü) ve get_flow_per_expiry (bugünkü vade hacmi).
2. Rakamlar arama_ozet.md'ye (UW + fiyat.py ikinci kaynak). Max pain "fiyatın gideceği yer" diye sunulmaz; "opsiyon satıcılarının en az ödeyeceği seviye" olarak, kanıtlanmış hedef gibi değil.
3. Tweet KISA (ilk satır ≤12 kelime): bugün vadesi dolan opsiyon büyüklüğü, SPY/QQQ max pain ve fiyata uzaklığı, call/put duvarları; tek görüş cümlesi. Kart kart4 (siralama ya da kiyas, tema_sec). Tür VADESONU.
4. Kapı GEÇTİ -> Buffer shareNow. Kayıt kayit.py, uw_format.py kaydet VADESONU, push. Enes'e tek satır.

> KURAL 171: bu görevin tweeti teknik seviye içeriyorsa Enes onayı şart; onay yoksa taslağı sohbete gönder, atma.
