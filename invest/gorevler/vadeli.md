# Vadeli eğri Pazar 17:10 (kural 145-5; UW Futures bölümü bağlantıda yok -> Yahoo vadelileri)
1. `python3 invest/fiyat.py CL=F BZ=F GC=F HG=F ES=F NQ=F ^VIX ^VIX3M` (önbellek). Petrol vade eğrisi için Yahoo'da ardışık kontratlar (ör. CLF27.NYM, CLG27.NYM ... 6 ay) denenir; açılmazsa yalnız yakın vade.
2. Tweet (haftada 1, kart ZORUNLU): haftanın makro görünümü: petrol eğrisi (yakın > uzak = arz sıkı), VIX / VIX3M (1'in üstü = kısa vadeli stres), altın-bakır, endeks vadelilerinin hafta kapanışı. Yeni haftanın 1 kritik verisi (ekonomik takvim).
3. Kayıt: kalite.py kaydet, performans_veri.csv tür MAKRO, `python3 invest/uw_format.py kaydet VADELI` (format listesine eklendi).
