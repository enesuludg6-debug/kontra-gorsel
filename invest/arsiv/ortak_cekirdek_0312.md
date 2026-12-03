
# ÇEKİRDEK (KURAL 172 kredi, 02.12): sabit görev bu bölümü okur; altındaki ayrıntı kural ARŞİVİDİR (hepsi geçerli, çoğu kapı kodunda zorunlu), gerekince grep ile aç.
1. BAŞLA: `python3 invest/gorev_basi.py <anahtar> <session_id> <HESAP>` (pull, AKTIF, oturum, DURDUR, zincir at/ad, görev dosyası, bu çekirdek, akış). Çıkış 2 -> hiçbir şey yapma. Zinciri send_later ile AYNI ad + görevin KENDİ mesajıyla kur.
2. VERİ: fiyat yalnız fiyat.py; her rakam alt_veri/arama_ozet.md'de kaynağıyla (2 kaynak ya da "civarı"); veri yoksa/anlamsızsa TWEET YOK, DONGU'ya tek satır.
3. YAZ: `python3 invest/ses_ornek.py` sesi; kısa, ben dili, $TICKER, mecaz/AI kalıbı yok; "bence" günde ≤3 (169); kişisel işlem sorulmadan yok (154); portföy yok (156); kullanıcı adı @eufinans (152).
4. KAPI: `bash invest/yayin_kontrol.sh <TUR> <KALIP> < metin` GEÇTİ olmadan Buffer YOK (yasak, kalite, ses, insan, rakam, tekrar, kalıp/bence, uzman taraması 170, TA Enes onayı 171, bilanço hükmü 164). Uzun tweet: UZUN=1. TA varsa taslak Enes'e, "at" sonrası ENES_ONAY=1.
5. GÖRSEL (173: haber tweeti kartsız gitmez, grafik yoksa logo_yan): kart6/kart5/logo_yan/alinti_kart (151-B/C/D, 162 orijinal logo, 165); görselde kaynak satırı ve kişi fotoğrafı yok (157, 151-C f); Read ile bir kez bak; `bash invest/yayinla_gorsel.sh g/<dosya>` OK.
6. BUFFER: create_post channelId 6af99a1aece6dfde5fd109c7, automatic, shareNow (planlı kuyruk ≤10); aynı dakikaya iki tweet yok; metadata.twitter.retweet ASLA (alıntı = metin sonuna https://x.com/i/status/<id>). list_posts first ≤10, includeMetrics yalnız ölçümde.
7. KAYIT: `kalite.py kaydet --tur X --kalip Y < metin`; `CS=<oturum> python3 invest/kayit.py ...` (DONGU+performans+push); `zincir_karne.py isaretle <anahtar> <buffer_id>`; tek seferlik iş kurulunca `devir.py kaydet`.
8. MESAJ: tweet atıldıysa Enes'e kısa (metin + 2-4 madde "ne anlama geliyor"); sorun yoksa ve tweet yoksa sessiz ya da tek satır.
9. KREDİ: arama ≤3 (standard), dosya baştan okunmaz (grep/sed), komutlar tek Bash'te, çıktı kırpılır; list_triggers yalnız sabah kontrolü/gece özeti/ALARM'da.
