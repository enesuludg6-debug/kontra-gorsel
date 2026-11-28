# GEÇİCİ: BUFFER KAPALI (Enes 28.11 22:05)
Enes: "artık Buffer'dan atmayacağız ... ben Buffer diyene kadar sen bana yolla ben atacağım, görsel de yollamayı unutma"
- Bu dosya VARKEN hiçbir tweet Buffer'a gönderilmez (create_post/edit_post YOK). yayin_kontrol.sh bu dosyayı görünce DUR basar.
- Her hazır tweet: SendUserFile ile görsel (varsa) + SendUserMessage ile tweet metni (kopyalanabilir, kod bloğu değil düz metin) + "Ne anlama geliyor?" + önerilen saat. Görsel olan tweetin görseli ASLA unutulmaz.
- Kayıt: kayit.py --buffer ENES-ELLE --kaynak sistem (performans ölçümü için).
- Bu bir YETENEK/kalıcı kural değil (Enes yeteneklere eklenmesini istemedi); Enes "Buffer" deyince bu dosya silinir.
