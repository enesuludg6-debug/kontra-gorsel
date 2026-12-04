# GEX bülteni 16:45 hafta içi (kural 145-3, Enes 01.12 onayı)
1. `python3 invest/enes_aktif.py kontrol` (ERTELE ise 20 dk sonraya kur). ABD tatili ise atla.
2. Unusual Whales: get_gex_levels SPY ve QQQ (yoksa get_greek_exposure_by_strike), get_max_pain (en yakın vade), `python3 invest/fiyat.py SPY QQQ`. Rakamlar alt_veri/arama_ozet.md'ye; seviyeler alt_veri/gex_bulten.json'a {tarih, SPY:{fiyat, cekici, itici, flip}, QQQ:{...}}.
3. Tweet (kart ZORUNLU, kart4 sutun/kiyas, tema_sec): "Bugün $SPY ve $QQQ için opsiyon piyasasının seviyeleri": fiyatı çeken seviye (en büyük pozitif gamma), hareketi hızlandırabilecek bölge (gamma eksiye döndüğü seviye), max pain. Tek cümle yorum: pozitif gamma = dar bant, negatif = sert hareket. Kesinlik dili yok ("çekebilir", "izlediğim seviye"). Kapı GEÇTİ -> Buffer shareNow; kalite.py kaydet + `python3 invest/uw_format.py kaydet GEX`.
4. Gece özeti (gece.md) bu seviyelerin tutup tutmadığını kapanışla kıyaslar.

> KURAL 171 + 211: GEX bülteni için Enes onayı GEREKMEZ (Enes 04.12 16:46 "sen at"): ENES_ONAY=1 ile kapıdan geçir, Buffer customScheduled at.
