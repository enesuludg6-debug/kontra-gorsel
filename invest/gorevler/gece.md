# Gece özeti 01:30 (Enes 30.11 onayı) — TWEET ATMAZ
1. `python3 invest/durum.py` + Buffer list_posts (son 24 saat, sistem kanalı, includeMetrics) -> toplam görüntülenme, en iyi tweet (metrik gelmemişse 'metrikler sabah').
2. `python3 invest/icerik_ogren.py gunluk | head -8` -> yarın ne değişiyor (ÇOĞALT/AZALT).
3. 48 SAAT (kural 135): son 7 günün en çok görüntülenen sistem tweeti 40-56 saat önce atıldıysa ve bugün alıntılanmadıysa: yarın 16:30-18:30 penceresinde KENDİ ALINTIMIZ (metin sonuna https://x.com/i/status/<o tweetin X id'si> (148-4-C); get_post ile serviceLink'ten al) + yeni veriyle 1-2 cümle. `devir.py kaydet` ile iş olarak kur.
4. `python3 invest/yetenek_fark.py`: değişen varsa propose_skills kartı (en çok 3; mevcut yetenek için improvement + edits), sonra `yetenek_fark.py onerildi <adlar>`.
5. Enes'e TEK mesaj, en çok 3 satır: "Bugün N tweet, ~X görüntülenme, en iyisi: ... | Yarın: ... | (varsa) kart: ..."
6. DONGU'ya '- 01:3x GECE ÖZETİ ...', commit + push.
- (138) YANIT CEVAPLARI: WebSearch allowed_domains x.com 'EnesInvestUS' son 24 saat; cevap gerektiren 1-2 yanıta kısa taslak cevap (Enes sesi, kapıdan geçmiş) Enes'e mesajla; Enes kendisi atar.
- (145-3) alt_veri/gex_bulten.json bugünkü seviyeler: SPY/QQQ kapanışı çekici seviyeye yakın mı, gün içi bant tuttu mu; DONGU'ya 'GEX tuttu/tutmadı' ve 4 haftada isabet.

- KURAL 146 SÜREKLİLİK: list_triggers (bütün sayfalar) bekleyen HESAP=<aktif> adlarını `|` ile birleştirip `python3 invest/devir.py kontrol "<adlar>"` çalıştır; TAMAM değilse eksiği hemen kur/kaydet (YONETICI §5-146). Rapora tek satır.

- (185) `python3 invest/olcum.py ozet` satırı gece özetine (ALARM varsa yarın hacim artmaz, o günkü düzeltmelerden kapıya çevrilmeyen varsa çevir). Enes'in o gün sildiği/düzelttiği her şey geri_alma.csv'de mi kontrol et.
