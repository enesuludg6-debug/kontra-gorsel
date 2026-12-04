# X OKUMA BAĞLANTISI (twitterapi.io) — her yeni sohbet/hesap ilk iş
1. `ls ~/.gizli/twitterapi_key` var mı? Yoksa Enes'ten tek mesajla iste (panel > API Key). Dosyaya yaz: `mkdir -p ~/.gizli; printf '%s' '<anahtar>' > ~/.gizli/twitterapi_key; chmod 600 ~/.gizli/twitterapi_key`. ANAHTAR DEPOYA/GIT'E/DOSYALARA YAZILMAZ (depo halka açık).
2. `python3 invest/x_api/xapi.py test` -> profil JSON dönmeli. 403 "Forbidden" + curl hata kodu 000 = ağ izni yok: Enes claude.ai > Ayarlar > Yetenekler > izinli alan adlarına `api.twitterapi.io` ekler (her Claude hesabında ayrı).
3. Bakiye: panelde kredi (1 dolar = 100 bin kredi, tweet başı 15 kredi). 04.12 15:10'da 20 dolar yüklendi (2 milyon).
4. Okuma: `python3 invest/x_api/xapi.py takip` (takip listesi), liste50.json hesaplarının yeni tweetleri saat başı. Hesabımıza hiçbir şey yazılmaz/tıklanmaz.
