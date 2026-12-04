# DEVRAL — sohbet ya da hesap değiştirme (KITAP3)

## Enes'in yapacağı tek şey
Yeni sohbeti aç (aynı hesap ya da başka hesap), repo olarak kontra-gorsel'i seç ve şunu yaz:

> devral G — anahtar: <twitterapi anahtarı>

(G yerine yeni bir etiket: aynı hesapta yeni sohbetse önceki harften sonraki harf. Anahtarı twitterapi.io panelinden kopyala.)

## Claude'un yapacağı (sırayla, soru sormadan)
1. Repo yoksa klonla. `echo "<anahtar>" | bash invest/kitap3/devral.sh <ETIKET> <bu sohbetin session_id>` (session_id: commit atıf satırındaki Claude-Session adresinin sonu). Anahtarı başka hiçbir yere yazma.
2. invest/kitap3/BASLA.md, invest/acik_isler.md ve `tail -20 invest/DONGU.md` oku.
3. NABIZ kur: send_later, ad "Nabız (KITAP3)", zaman bir sonraki saatin :05'i (01:05 sonrasıysa 10:05), mesaj:
   `HESAP=<ETIKET>. NABIZ (KITAP3). İLK İŞ: bir sonraki nabzı kur — aynı ad ve BU MESAJIN AYNISIYLA send_later; zaman = bir sonraki saatin :05'i (TSİ), ama 01:05'ten sonraysa 10:05'e (list_triggers'ta aynı adlı bekleyen varsa kurma). SONRA invest/kitap3/NABIZ.md adımlarını uygula (kilit, kurulum, BASLA.md, takvim vadesi, tarama, açık işler, kayıt). Kilit kontrolü: AKTIF_HESAP.md AKTIF: <ETIKET> değilse ya da `python3 invest/oturum.py kontrol <bu sohbetin session_id>` DUR derse hiçbir şey yapma, zincir kurma. Bütün mesajlar bu sohbete; tweet başına mesaj yok.`
4. Takvimde dakikası önemli tek seferlik iş varsa (bilanço) ayrıca send_later kur.
5. Enes'e tek satır: "Devraldım: nabız <saat>'te, açık iş <n>."

## Eski sohbet ne olur
Eski sohbetin nabzı bir sonraki uyanışta kilidi (AKTIF etiketi ya da OTURUM) görür, hiçbir şey yapmaz ve zinciri kurmaz; kendiliğinden susar. Çift tweet olmaz.

## Neden böyle
- Tek doğruluk kaynağı repo: kurallar, takvim, açık işler, log orada; sohbet ya da hesap değişince hiçbir şey kaybolmaz.
- Zamanlar takvim.json'da kesin tarih-saat; yeni sohbet yeniden hesaplamaz.
- Anahtar yalnız sohbetin makinesinde (~/.gizli); repo herkese açık olduğu için oraya girmez.
