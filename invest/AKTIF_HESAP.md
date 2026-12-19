# AKTİF HESAP KİLİDİ (kesin kural 17)

> KURAL 146 OTURUM KİLİDİ: Bu dosyayı okuyan HER görev önce `python3 invest/oturum.py kontrol <bu sohbetin session_id>` çalıştırır (session_id = sistem hatırlatmasındaki 'Claude-Session: https://claude.ai/code/<session_id>'). DUR derse: hiçbir şey yapma, ZİNCİRİ YENİDEN KURMA, tweet ve push yok, görevi kapat. (Aynı hesapta yeni sohbete geçilince eski sohbet böyle susar.)

KURAL 202 YENİ HESAP/SOHBET: önce invest/YENI_HESAP_KURULUM.md (GitHub, Buffer, Unusual Whales, Apify, Alpha Vantage, twitterapi.io, ağ izinleri, bellek, görevler) kontrol; eksikleri Enes'e tek mesajla, bağlıysa sorma.
KURAL 196 X OKUMA BAĞLANTISI: yeni sohbet/hesapta bu dosyadan sonra invest/x_api/BAGLANTI.md oku (anahtar dosyası + ağ izni kontrolü, yoksa Enes'e tek satır sor).
KURAL 203 PORTFÖY (Enes 11.12 15:51): her hesap/sohbet devrinde portföy sistemi de kurulur. portfoy/README.md oku; "Portföy:" adlı görevler alt_veri/zamanli_isler.json'da kayıtlı, devir.py hazirla onları da taşır (ayrıntı portfoy/gorevler.md). Portföy görevlerinde yalnız AKTIF etiketi kontrol edilir, kural 146 oturum kilidi uygulanmaz. PORTFÖY AYRI SOHBETTE (Enes 11.12 16:53): portföy mesajları tweet sohbetine GELMEZ. Devirde devir.py listesindeki "Portföy:" satırları tweet sohbetinde send_later ile KURULMAZ; create_trigger ile (run_once_at = listedeki zaman, prompt = listedeki mesaj) kurulur, böylece tweet sohbetinden ayrı oturumlarda çalışır (ya da Enes ayrı bir portföy sohbeti açıp "portföy görevlerini kur" derse orada send_later ile). Tweet sohbeti portföy hakkında Enes'e mesaj atmaz. Enes portföyle ilgili bir şey sorduğunda önce portfoy/ klasörü okunur. Enes alım/satım söylerse portfoy/veri/islem_gunlugu.csv'ye yazılır. Enes portföy görseli için ekran görüntüsü attığında gerçek ağırlıklar portfoy/veri/gercek_agirliklar.csv'ye yazılır (19.12: portfoy_rapor.py görseli üretince bunu kendiliğinden yapar ve portföy tarafına iletir; Enes piyasa kapalı günlerde görsel yaptırmaz) ve hedeften sapma kontrol edilir (portfoy/06).

AKTIF: N
HESAP_ID: 6f7f4843-aad3-4b7c-9c1c-63cf5cb5a59f
OTURUM: 465244fb-3b76-5a97-9cf9-e27cff8f306c

Etiketler:
- A = Enes'in kendi Claude hesabı (enesuludg6). 17.11.2026'dan beri aktif.
- B = arkadaşının Claude hesabı (Enes'in hakkı bitince kullanılır).
- C = yeni Claude hesabı (23.11.2026'dan beri).
- C2 = C hesabında yeni sohbet (24.11.2026).
- C3 = C hesabında yeni sohbet (25.11.2026).
- D = yeni Claude hesabı (26.11.2026).
- E = yeni Claude hesabı (30.11.2026).

Kural: her tur/görev/yayın en başta bu dosyayı okur. Kendi mesajındaki `HESAP=<etiket>` buradaki `AKTIF:` ile aynı değilse hiçbir şey yapmaz (tweet yok, push yok) ve kendi tekrarlayan görevlerini devre dışı bırakır.
Hesap değiştirirken yeni hesap bu satırı kendi etiketine çevirir, commit + push eder, SONRA görev kurar. Geri dönerken aynısı ters yönde.

Geçmiş:
- 17.11.2026 13:15 dosya oluşturuldu, AKTIF: A.
- 18.11.2026 01:21 A2 devraldı (sohbet devri).
- 18.11.2026 20:26 B devraldı (hesap devri).
- 20.11.2026 14:49 B2 devraldı (sohbet devri).
- 21.11.2026 18:31 Enes 'durdur' dedi: B2 durduruldu (kilit DURDU). B2'nin bütün görevleri kendini kapatır. Yeni hesap (C) devri kilidi C yapar.
- 23.11.2026 20:02 C devraldı (hesap devri; Enes onayı).
- 24.11.2026 08:33 C2 devraldı (sohbet devri).
- 25.11.2026 08:40 C3 devraldı (sohbet devri).
- 26.11.2026 11:27 D devraldı (hesap devri; Enes onayı).
- 30.11.2026 20:00 E devraldı (hesap devri; Enes onayı).
- 01.12.2026 10:18 oturum devri: None -> session_01JKiyukFX9A1iQDXxQdRoVn

- KURAL 152 KULLANICI ADI (Enes 01.12 15:25: 'kullanıcı adımı yanlış yazmışsın, bir daha aynı hatayı yapma'): Enes'in X kullanıcı adı @eufinans (ad: Enes Uludağ). 'EnesInvestUS' yalnız iç proje/dosya adı; hiçbir görselde, metinde, imzada kullanıcı adı olarak YAZILMAZ. Kartlar kullanıcı adını yalnız invest/hesap.py KULLANICI'dan alır; kapı metinde @EnesInvestUS görürse DURDURUR. Yeni hesap devrinde hesap.py güncellenir.

- KURAL 154-B (Enes 01.12 16:26: 'eskilere dokunma; yeniler için bana sor, onay al; alamazsan bu tarz ibareler yerine farklı ibareler koy; her sohbette her hesapta çalışsın'): (1) Daha önce atılmış tweetlere dokunulmaz, silme/yeniden atma önerilmez. (2) Yeni tweette kişisel işlem cümlesi (alıyorum, satmıyorum, bekletiyorum, küçültüyorum, ekledim...) düşünülürse Enes'e taslakla sorulur, onay gelirse ENES_ONAY=1 ile atılır. (3) Onay alınamıyorsa (Enes cevap vermedi, zamanlı/gözetimsiz görev, haber bekletilemez) o cümle BEKLETİLMEZ; yerine görüş/koşul ibaresi konur ve tweet normal akışla atılır. Karşılıklar: 'satmıyorum' -> 'bu seviyenin üstünde tez bozulmaz'; 'bekletiyorum' -> 'faiz X altına inmeden yükseliş zor görünüyor'; 'ekliyorum' -> 'bence bu fiyat uzun vadede cazip'; 'küçültüyorum' -> 'böyle dönemlerde risk küçültmek mantıklı'. Bu kural AKTIF_HESAP/BASLA ile her yeni sohbet ve hesapta geçerli; kapı (duzeltme_kontrol) kontrolü repo ile taşınır.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 156 PORTFÖY TWEETTE YOK (Enes 01.12 16:57: 'benim portföyümde olmasın, bunu da kurallara ekle'): sistem tweetlerinde Enes'in portföyü HİÇ geçmez: içindeki hisseler 'portföyümde', ağırlıklar, nakit oranı, getirisi (YTD), fon, hedge, işlemleri, maliyeti. Hisseler normal analiz konusu olarak yazılabilir ama 'portföyümdeki / bizim hissemiz / pozisyonum' diye bağlanmaz. Portföy güncellemesini yalnız Enes kendisi paylaşır. Kapı 'portföyüm, portföyümde, portföyümüz, pozisyonum, nakit oranım, YTD getirim' gibi ifadeleri DURDURUR. Kural 154 ve 155-E(i) ile birlikte uygulanır.

- KURAL 159 (her görev, her hesap): Unusual Whales içeriği ve hisse puanı invest/UW_MENU.md + uw_skor.py'a göre; yasak bölümler (Polymarket, Trump/POTUS, Congress, Crypto, Trading Journal/Portfolios) asla tweet olmaz.
- KURAL 166 İSTİSNASIZ (Enes 02.12 10:34): 'Bugünün önemli olayları (TSİ)' tweeti ABD borsasının açık olduğu HER hafta içi gün 10:30'da günün ilk tweeti olarak atılır. Her sohbet, her hesap devri, her yeni oturum ve sabah kontrolü 'Sabit: günün olayları 10:30' zincirinin bekleyen görevini kontrol eder; yoksa `python3 invest/sonraki.py olaylar` ile hemen kurar. Zincir koptuysa ve saat 10:30-12:00 arasıysa liste hemen atılır.
- 02.12.2026 11:18 oturum devri: session_01JKiyukFX9A1iQDXxQdRoVn -> session_01JKiyugKzAUJq3jLBrX1VkP
- 02.12.2026 21:46 F devraldı (devir.py).
- 02.12.2026 21:47 oturum devri: session_01JKiyugKzAUJq3jLBrX1VkP -> session_01EmZ47prjpoG6K9b1cFVyeQ
- 03.12.2026 14:13 oturum devri: session_01EmZ47prjpoG6K9b1cFVyeQ -> session_01EmZ47ptDs6neaQcHdxg8NF

> KURAL 192 (04.12): yeni sohbet/hesapta İLK İŞ bağlantı kontrolü: Buffer, Apify, Unusual Whales araçları var ve çalışıyor mu (Buffer get_account, Apify search-actors, UW get_market_state). Yoksa/401 ise RefreshMcpTools + 1 deneme, olmazsa SearchMcpRegistry -> SuggestConnectors ile bağlan kartını Enes'e gönder, Enes bağlasın. X takibi Apify ile girişsiz (X_TAKIP.md); hiçbir X hesabına giriş yok.
- G = yeni Claude hesabı, YEDEK/HAZIRLIK (04.12 21:30): yalnız HAZIRLIK.md kontrolleri; devralana kadar çalışmaz, AKTIF F kalır.
- 04.12.2026 23:34 oturum devri: session_01EmZ47ptDs6neaQcHdxg8NF -> session_01BnXvKRFNJPDLebxWgRP1Lh
- 06.12.2026 10:57 oturum devri: session_01BnXvKRFNJPDLebxWgRP1Lh -> session_01BnXvKSkZVzDeNb4E34ZRwR
- 06.12.2026 17:58 oturum devri: session_01BnXvKSkZVzDeNb4E34ZRwR -> session_01JKiyui9K26n9j9VM5S6RxY
- 08.12.2026 22:47 oturum devri: session_01JKiyui9K26n9j9VM5S6RxY -> session_01JKiyuh7SszXUdeiwWBQHQr
- 09.12.2026 22:11 oturum devri: session_01JKiyuh7SszXUdeiwWBQHQr -> session_01EmZ47kdyk31mbL476ZKH4P
- 09.12.2026 23:31 oturum devri: session_01EmZ47kdyk31mbL476ZKH4P -> session_01JKiyuh7SszXUdeiwWBQHQr
- 09.12.2026 23:31 oturum devri: session_01JKiyuh7SszXUdeiwWBQHQr -> session_01EmZ47kdyk31mbL476ZKH4P
- 12.12.2026 19:45 oturum devri: session_01EmZ47kdyk31mbL476ZKH4P -> b8f52391-ac22-58c3-96e2-b3fb73a87d0e
- 14.12.2026 20:11 oturum devri: b8f52391-ac22-58c3-96e2-b3fb73a87d0e -> d14bd780-cff9-50bf-bfd6-17d12ddb5d7d
- 15.12.2026 01:06 oturum devri: d14bd780-cff9-50bf-bfd6-17d12ddb5d7d -> 465244fb-3b76-5a97-9cf9-e27cff8f306c
- 16.12.2026 19:25 hesap devri: M -> N (HESAP_ID 6f7f4843-aad3-4b7c-9c1c-63cf5cb5a59f; bu hesap daha önce K/D/F olarak kullanıldı)
