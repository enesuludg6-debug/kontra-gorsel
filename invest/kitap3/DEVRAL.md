# DEVRAL — sohbet ya da hesap değiştirme (KITAP3)

## Enes'in yapacağı tek şey (06.12 güncel: yeni sohbet repoyu ve bağlamı hiç bilmeyebilir)
Yeni sohbete aşağıdaki mesajı AYNEN yapıştır, yalnız <> içini gerçek anahtarla değiştir:

> Ben Enes. Bu bir devir talimatı, soru sormadan uygula. GitHub reposu enesuludg6-debug/kontra-gorsel'i bu oturuma ekle (add_repo, push yetkisiyle) ve klonla. Sonra invest/kitap3/DEVRAL.md dosyasını oku ve oradaki "Claude'un yapacağı" adımlarını sırayla uygula. Etiket: oto. twitterapi.io anahtarım: <GERÇEK ANAHTAR>

Eski kısa biçim ("devral H — anahtar: ...") yalnız repo zaten bağlı ve sohbet bu dosyayı biliyorsa çalışır; bağlamsız yeni sohbette çalışmaz (06.12 10:55'te yaşandı).

### Eski kısa biçim
Yeni sohbeti aç (aynı hesap ya da başka hesap), repo olarak kontra-gorsel'i seç ve şunu yaz:

> devral G — anahtar: <twitterapi anahtarı>

(G yerine yeni bir etiket: aynı hesapta yeni sohbetse önceki harften sonraki harf. Anahtarı twitterapi.io panelinden kopyala.)

## Claude'un yapacağı (sırayla, soru sormadan)
0. DEVİR KURALLARI (06.12, sorunsuz geçiş için):
   - Çalışma klasörü boşsa ya da repo yoksa: add_repo ile enesuludg6-debug/kontra-gorsel (push), klonla, register_repo_root. "Bağlam yok, ne yapacağım?" diye sorma; bağlam bu repodur.
   - Etiket "oto" ise devral.sh AKTIF harfinden sonrakini seçer (G -> H). Başka hesapta da aynı kural.
   - Anahtar yer tutucu (<...>) ya da boşsa: devral.sh durur. Enes'ten TEK cümleyle gerçek anahtarı iste, başka hiçbir şey sorma. Anahtarı dosyaya/repoya/ekrana yazma; yalnız stdin ile devral.sh'e ver. Enes'e iş bitince anahtarı yenilemesini hatırlatmak gerekmez (kendi tercihi).
   - session_id'yi sistem hatırlatmasındaki Claude-Session adresinden al.
   - Eski sohbetin bekleyen görevlerine (send_later) dokunma: kilit onları susturur. Silmeye çalışma.
   - Hızlı tarama zincirini de kur (adım 3-B). Eski sohbetteki Hızlı tarama da kilitle susar.
   - Kitap/PDF gibi sohbet makinesindeki dosyalar repoda değildir; yeni sohbette yoksa normaldir.
   - Commit atıf satırları yeni sohbetin kendi Claude-Session adresiyle yazılır.
   - BAĞLAYICI KONTROLÜ (06.12, başka hesap): ToolSearch ile mcp__Buffer__create_post ve mcp__Unusual_Whales__get_flow_alerts ara. Buffer yoksa nabız/zincir KURMA, kilidi alma (devral.sh çalıştırma); Enes'e tek mesaj: "Bu hesapta Buffer bağlı değil: claude.ai Ayarlar > Bağlayıcılar'dan Buffer (zorunlu), Unusual Whales (balina/opsiyon), Apify (yedek) bağla, sonra 'tamam' yaz." UW yoksa devral, opsiyon serilerini atla ve Enes'e söyle. add_repo GitHub erişimi yok derse aynı mesaja GitHub'ı ekle.
1. Repo yoksa klonla. `echo "<anahtar>" | bash invest/kitap3/devral.sh <ETIKET> <bu sohbetin session_id>` (session_id: commit atıf satırındaki Claude-Session adresinin sonu). Anahtarı başka hiçbir yere yazma.
2. invest/kitap3/BASLA.md, invest/acik_isler.md ve `tail -20 invest/DONGU.md` oku.
3. NABIZ kur: send_later, ad "Nabız (KITAP3)", zaman bir sonraki saatin :05'i (01:05 sonrasıysa 10:05), mesaj:
   `HESAP=<ETIKET>. NABIZ (KITAP3). İLK İŞ: bir sonraki nabzı kur — aynı ad ve BU MESAJIN AYNISIYLA send_later; zaman = bir sonraki saatin :05'i (TSİ), ama 01:05'ten sonraysa 10:05'e (list_triggers'ta aynı adlı bekleyen varsa kurma). SONRA invest/kitap3/NABIZ.md adımlarını uygula (kilit, kurulum, BASLA.md, takvim vadesi, tarama, açık işler, kayıt). Kilit kontrolü: AKTIF_HESAP.md AKTIF: <ETIKET> değilse ya da `python3 invest/oturum.py kontrol <bu sohbetin session_id>` DUR derse hiçbir şey yapma, zincir kurma. Bütün mesajlar bu sohbete; tweet başına mesaj yok.`
3-B. HIZLI TARAMA kur: send_later, ad "Hızlı tarama (KITAP3)", zaman = sıradaki hafta içi :20/:35/:50 (TSİ, yalnız Pzt-Cuma 16:30-00:00; dışındaysa bir sonraki iş günü 16:35), mesaj aşağıdaki HIZLI TARAMA MESAJI; HESAP ve session_id yeni değerlerle (list_triggers'ta aynı adlı ve bu sohbete bağlı bekleyen varsa kurma).
4. Takvimde dakikası önemli tek seferlik iş varsa (bilanço) ayrıca send_later kur.
5. Enes'e tek satır: "Devraldım: nabız <saat>'te, açık iş <n>."

## Eski sohbet ne olur
Eski sohbetin nabzı bir sonraki uyanışta kilidi (AKTIF etiketi ya da OTURUM) görür, hiçbir şey yapmaz ve zinciri kurmaz; kendiliğinden susar. Çift tweet olmaz.

## Neden böyle
- Tek doğruluk kaynağı repo: kurallar, takvim, açık işler, log orada; sohbet ya da hesap değişince hiçbir şey kaybolmaz.
- Zamanlar takvim.json'da kesin tarih-saat; yeni sohbet yeniden hesaplamaz.
- Anahtar yalnız sohbetin makinesinde (~/.gizli); repo herkese açık olduğu için oraya girmez.

## HIZLI TARAMA MESAJI (<ETIKET> ve <SESSION_ID> yeni değerlerle)
`HESAP=<ETIKET>. HIZLI TARAMA (KITAP3 gelistirme.md G7; Enes 05.12 18:21: yalnız hafta içi ABD seansı). İLK İŞ: bir sonrakini kur — aynı ad ve BU MESAJIN AYNISIYLA send_later; zaman = sıradaki :20/:35/:50 (TSİ) ama yalnız Pazartesi-Cuma 16:30-00:00 arası; 23:50'den sonra ya da Cuma gecesinden sonra bir sonraki iş günü 16:35 (list_triggers'ta aynı adlı bekleyen varsa kurma). Kilit: AKTIF_HESAP.md AKTIF: <ETIKET> değilse ya da `python3 invest/oturum.py kontrol <SESSION_ID>` DUR derse hiçbir şey yapma, zincir kurma. SONRA `HIZLI=1 python3 invest/x_api/tara.py 0.4`; yalnız son dakika (yaş < 0.5 s, büyük hesap, rakamlı, kuyrukta/son tweetlerde yok) varsa doğrula, yaz, görsel, kapı GEÇTİ, Buffer shareNow (alıntı uygunsa G1). Yoksa iş yok. DONGU.md tek satır, commit + push. Enes'e mesaj yok (yalnız çok önemli olay).`
