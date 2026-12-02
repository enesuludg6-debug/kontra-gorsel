# Nöbetçi (günde 4: 13:30, 17:30, 21:30, 00:45) — geliştirme 30.11
Amaç: tur zinciri ya da paylaşım akışı koparsa aynı gün yakalamak. TWEET ATMAZ. Kredi: en çok 3 araç çağrısı, sorun yoksa sessiz.
1. `python3 invest/nobetci.py`
2. list_triggers (enabled true): adı "Otomatik paylaşım turu" olan ve mesajı bu mesajdaki HESAP=<etiket>. ile başlayan bekleyen görev var mı?
   - YOKSA: tur zincirini 5 dk sonraya kur (send_later, ad "Otomatik paylaşım turu", mesaj invest/gorevler/tur.md KISA ŞABLON, etiket bu mesajdaki, TUR id saat), DONGU'ya "- SS:DD (GG.AA) NÖBETÇİ: tur zinciri kopuktu, yeniden kuruldu", Enes'e TEK satır.
   - VARSA ve nobetci.py ALARM diyorsa: görevin last_run durumu FAILED ise yukarıdaki gibi yeniden kur + Enes'e tek satır; değilse yalnız DONGU'ya not.
3. Sorun yoksa Enes'e mesaj YOK, DONGU'ya yazma (kredi). Commit yalnız DONGU değiştiyse.
- (138) YANIT CEVAPLARI: WebSearch allowed_domains x.com '@eufinans' son 24 saat; cevap gerektiren 1-2 yanıta kısa taslak cevap (Enes sesi, kapıdan geçmiş) Enes'e mesajla; Enes kendisi atar.

- KURAL 146 SÜREKLİLİK: list_triggers (bütün sayfalar) bekleyen HESAP=<aktif> adlarını `|` ile birleştirip `python3 invest/devir.py kontrol "<adlar>"` çalıştır; TAMAM değilse eksiği hemen kur/kaydet (YONETICI §5-146). Rapora tek satır.
- KURAL 166 İSTİSNASIZ (Enes 02.12 10:34): 'Bugünün önemli olayları (TSİ)' tweeti ABD borsasının açık olduğu HER hafta içi gün 10:30'da günün ilk tweeti olarak atılır. Her sohbet, her hesap devri, her yeni oturum ve sabah kontrolü 'Sabit: günün olayları 10:30' zincirinin bekleyen görevini kontrol eder; yoksa `python3 invest/sonraki.py olaylar` ile hemen kurar. Zincir koptuysa ve saat 10:30-12:00 arasıysa liste hemen atılır.

> KURAL 172 KREDİ (02.12): list_triggers (her sayfa ~50 KB) nöbetçide YALNIZ nobetci.py ALARM derse ya da DONGU son satırlarında son 3 saatte tur kaydı yoksa çalıştırılır; aksi halde 2. adım ve 146 süreklilik kontrolü atlanır (tam kontrol sabah kontrolü 09:00 ve gece özetinde aynen sürer). Yanıt taraması (138) günde 1 kez, 21:30 nöbetinde.
