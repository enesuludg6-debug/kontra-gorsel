> ARŞİV (Enes 19.12.2026): bu dosya artık kural kaynağı DEĞİL. Tek geçerli dosya invest/ENES_CALISMA.md. Okuma, uygulama.

# YENİ CLAUDE HESABI / YENİ SOHBET KURULUM KONTROLÜ (Enes 04.12 15:22, kural 202)
Her yeni sohbette ve özellikle SIFIRDAN açılan Claude hesabında, AKTIF_HESAP.md'den hemen sonra İLK İŞ bu listeyi kontrol et.
Eksik olanları TEK MESAJDA, adım adım ve telefondan yapılabilir şekilde Enes'e yaz. Bağlı olanı tekrar sorma. Bağlantı gelince test et, sonra işe başla.

| # | Gerekli | Nasıl kontrol edilir | Eksikse Enes ne yapar |
|---|---------|----------------------|-----------------------|
| 1 | GitHub deposu `enesuludg6-debug/kontra-gorsel` | depo klonlu mu, `git pull` çalışıyor mu | claude.ai > Ayarlar > Bağlayıcılar > GitHub bağla, depoya erişim ver (add_repo ile ben eklerim) |
| 2 | Buffer bağlayıcısı | `mcp__buffer__list_channels` -> kanal `6af99a1aece6dfde5fd109c7` (X, finans) görünüyor mu | Ayarlar > Bağlayıcılar > Buffer > bağla, Buffer hesabıyla giriş (aynı Buffer org `6af5719777bce44fa736607b`). LinkedIn kanalı `6b1165f28541f09ecb2f4045` ASLA kullanılmaz |
| 3 | Unusual Whales bağlayıcısı (usual) | `mcp__usual__get_market_state` çalışıyor mu | Ayarlar > Bağlayıcılar > Unusual Whales bağla |
| 4 | Apify bağlayıcısı | `mcp__Apify__...` araçları var mı | Ayarlar > Bağlayıcılar > Apify bağla (yedek X okuma) |
| 5 | Alpha Vantage bağlayıcısı | `mcp__Alpha_Vantage_MCP_Server__PING` | Ayarlar > Bağlayıcılar > Alpha Vantage bağla |
| 6 | twitterapi.io (X okuma, kural 196) | `ls ~/.gizli/twitterapi_key` + `python3 invest/x_api/xapi.py test` | (a) Ayarlar > Yetenekler > izinli alan adları: `api.twitterapi.io` (Safari'den claude.ai, uygulamada yok); (b) twitterapi.io panelinden API anahtarını sohbete yapıştır. Anahtar DEPOYA YAZILMAZ |
| 7 | Ağ izinleri (genel) | `curl -sI https://query1.finance.yahoo.com` vb. | Yetenekler > ağ erişimi seviyesi; gerekli alan adları: api.twitterapi.io, pbs.twimg.com (X'ten logo/görsel, kural 208-5), query1.finance.yahoo.com (Yahoo fiyat), raw.githubusercontent.com |
| 7b | pbs.twimg.com (X'ten logo/görsel indirme, kural 208-5) | `curl -s -o /dev/null -w '%{http_code}' https://pbs.twimg.com/profile_images/1760589222111776768/2v9ecmue_400x400.jpg` 200 mü | Safari'den claude.ai > Ayarlar > Yetenekler > izinli alan adları: `pbs.twimg.com` (her Claude hesabında ayrı). api.twitterapi.io ile AYNI MESAJDA istenir |
| 8 | Bellek (memory) | profil/tercihler görünüyor mu | Ayarlar > "Sohbetlerden bellek oluştur" açık olsun |
| 9 | Zamanlanmış görevler | `list_triggers` -> blok zinciri, sonuç takipleri | Ben kurarım (devir.py dogrula), aynı adlı varsa kurmam |
| 10 | Portföy sistemi (kural 203) | `portfoy/README.md` okundu mu; `list_triggers`'ta "Portföy: genel kontrol", "Portföy: X taraması" ve bekleyen "Portföy:" görevleri var mı | Ben kurarım (devir.py hazirla listesinde gelir; portfoy/gorevler.md), aynı adlı varsa kurmam |

Notlar:
- İZİNLİ ALAN ADLARI HESABA ÖZELDİR (Enes 04.12 15:49): yeni Claude hesabına geçince api.twitterapi.io, pbs.twimg.com, query1.finance.yahoo.com, raw.githubusercontent.com tek tek test edilir (portföy için ayrıca fred.stlouisfed.org ve home.treasury.gov, Enes 14.12); erişilemeyenlerin HEPSİ Enes'e tek mesajda, liste halinde istenir.
- Bağlayıcılar (Buffer, Unusual Whales, Apify, Alpha Vantage, GitHub) Claude HESABINA bağlıdır: yeni hesapta hepsi yeniden bağlanır. Aynı hesapta yeni sohbette genelde zaten bağlıdır.
- twitterapi.io kredisi twitterapi.io hesabında durur (Claude hesabından bağımsız), yalnız anahtar + alan adı izni her Claude hesabında tekrar gerekir.
- Hesap devri sırası: bu kontrol -> eksikleri Enes'e tek mesaj -> AKTIF_HESAP güncelle (devir.py hazirla <YENI> --kilit) -> görevleri kur -> devir.py dogrula.
