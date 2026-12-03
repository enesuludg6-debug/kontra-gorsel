# TUR — SADE (KURAL 186, 04.12'den itibaren tur_kisa.md bu dosyadır; eski uzun hâli arsiv/tur_kisa_0312.md)
Kurallar invest/SADE.md'de (tek sayfa). Yasaklar ve doğruluk kodda; burada tekrar yok.

1. BAŞLA: `python3 invest/enes_aktif.py kontrol` (ERTELE -> turu 30 dk sonraya kur, bitir). `bash invest/tur_basi.sh <HESAP>` (kilit) + `python3 invest/durum.py` + `python3 invest/hareket_radari.py`. Fiyat yalnız `python3 invest/fiyat.py T1 T2`.
2. KONU: 2-3 güçlü konu, en çok 4 arama (son dakika > güçlü seri türleri > keşif). Kullanılacak 3-5 satırı kaynağıyla `alt_veri/arama_ozet.md`'ye yaz. Görüş içerecekse aynı aramada X'te o hisse hakkında ne denildiğine bak (2+ hesap).
3. YAZ: SADE.md madde 9-10. Önce 3 örnek oku (SES_ORNEKLERI.md ÖRNEKLER + ornekler.md). İki açılış yaz, `printf '%s' "<satır>" | python3 invest/insan_puan.py` ile yükseği seç.
4. GÖRSEL: SADE.md madde 11 (kart6 logo/grafik, kart_gosterge, fed_foto, akis_kart, logo_yan). `bash invest/yayinla_gorsel.sh g/<dosya>`.
5. KAPI: `bash invest/yayin_kontrol.sh <TÜR> <KALIP> < metin` -> GEÇTİ. KUTU'ya göre: OTOMATIK/KANIT/KUCUK -> Buffer (son dakika shareNow, diğerleri önümüzdeki 60-90 dk'ya customScheduled, aynı dakikaya iki tweet yok); ENES -> SendUserFile (görsel) + SendUserMessage (metin kod bloğunda) + `python3 invest/olcum.py stok ekle <id> <TUR> <dk> "<özet>"`.
6. KAYIT: `python3 invest/kalite.py kaydet --tur X --kalip Y < metin` + `CS=<session> python3 invest/kayit.py ...` (--kaynak yalnız sistem|enes; Enes'e gidenlerde --buffer ENES-ELLE). Mekanizma cümlesi varsa --konu'ya [MEK].
7. SONRAKİ TUR: 60-90 dk sonraya send_later (mesaj şablonu gorevler/tur.md sonu) + `python3 invest/devir.py kaydet "<ad>" "<at>" "<mesaj>"`. Enes'e ayrıca yazma (ENES kutusu hariç).
