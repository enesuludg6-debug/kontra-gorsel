> ARŞİV (Enes 19.12.2026): bu dosya artık kural kaynağı DEĞİL. Tek geçerli dosya invest/ENES_CALISMA.md. Okuma, uygulama.

# YEDEK HESAP HAZIRLIĞI (Enes 04.12 21:26)

Amaç: yeni Claude hesabını devralmaya HAZIR hale getirmek. Bu hesap şimdilik ÇALIŞMAZ: tweet atmaz, görev (send_later/trigger) kurmaz, AKTIF_HESAP.md'yi değiştirmez, DONGU'ya iş satırı yazmaz. Ana iş F hesabında sürer. Devralma ayrıca "devral" denince YONETICI.md §5 KURAL 146 "Yeni hesap" yoluyla yapılır.

## Hazırlık kontrolleri (sırayla, her birine TAMAM / EKSİK yaz)
1. Depo: enesuludg6-debug/kontra-gorsel push yetkisiyle ekli ve klonlu. `git pull` çalışıyor.
2. Ağ izinleri (Ayarlar > Yetenekler, izinli alan adları): `curl -s -o /dev/null -w "%{http_code}"` ile kontrol:
   - https://api.twitterapi.io/oapi/my/info (anahtarla 200)
   - https://pbs.twimg.com/profile_images/ (403 değil, 404 olabilir: ulaşılıyor demek)
   - https://query1.finance.yahoo.com/v8/finance/chart/SPY?range=1d (200)
   - https://raw.githubusercontent.com/enesuludg6-debug/kontra-gorsel/main/invest/SADE.md (200)
3. twitterapi.io anahtarı: `ls ~/.gizli/twitterapi_key`. Yoksa Enes'ten iste, x_api/BAGLANTI.md madde 1'deki gibi yaz. ANAHTAR DEPOYA YAZILMAZ. Test: `python3 -c "import sys;sys.path.insert(0,'invest/x_api');import xapi;print(xapi.bakiye())"`.
4. Bağlayıcılar (zorunlu: Buffer, Unusual Whales, Apify; isteğe bağlı: Alpha Vantage, Claude in Chrome). Buffer (list_channels içinde 6af99a1aece6dfde5fd109c7 X kanalı görünmeli; LinkedIn 6b1165f28541f09ecb2f4045'e asla yazılmaz), Unusual Whales (mcp__usual__ get_market_sector_etfs bir kez), Apify (apify--rag-web-browser araç listesinde), Alpha Vantage (GLOBAL_QUOTE SPY bir kez, isteğe bağlı). Bağlı değilse SuggestConnectors ile Enes'e kart.
5. Araçlar: `python3 invest/tv_grafik.py SPY --ay 3 --ema 50 --out /tmp/t.jpg` (google-chrome gerekli; yoksa kur), `python3 -c "import kart6"`, matplotlib/PIL.
6. Kapı: `echo "test" | bash invest/yayin_kontrol.sh HABER A` çalışıyor mu (sonuç DUR olabilir, önemli olan hata vermemesi).
7. Okuma: invest/SADE.md, invest/KURAL_DIZINI.md son 20 kural (200-217), gorevler/blok.md. Özet çıkarma, yalnız okundu de.

## Bitiş
Enes'e tek mesaj: maddelerin TAMAM/EKSİK listesi + eksikler için Enes'in yapacağı adım. Sonra bekle. Commit gerekmez; yaparsan yalnız bu dosyanın altına "HAZIR <tarih saat> <hesap etiketi>" satırı.
- [ ] twitterapi anahtarı bulut ortamına AĞ SIRRI olarak eklendi (claude.ai/code > ortam > Network secrets; host api.twitterapi.io, başlık x-api-key). Her hesabın kendi ortamı var, devralmadan önce eklenmeli.
- cairosvg (pip --break-system-packages): logo_orj._svg renkli SVG logo için gerekli (05.12).
