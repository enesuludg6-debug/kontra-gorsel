---
name: "enes-tweet-turu"
description: "Enes Uludağ'ın X hesabı için otomatik paylaşım turu, Enes'in istediği tweet veya 13F tweeti hazırlanıp Buffer'dan atılırken kullanılır: kontrol listesi, kaynak, yazım, kart ve kayıt kuralları."
---

> KURAL 125 (Enes 30.11 20:23, ÖNCELİKLİ): 'iskonto', 'katalizör', 'asimetri', 'haklı bulurum/çıkar', 'görüşüm değişir' YASAK; bu dosyadaki örneklerde geçseler de kullanma. Koşul/tetikleyici kapanışı zorunlu değil. Jargon yerine düz Türkçe.

> **KURAL 61 (23.11, ÖNCE BUNU UYGULA):** Bu skill ile yazılan her içerik ayrıca `enes-analiz-kalitesi` skill'ine (yoksa `invest/skills/enes-analiz-kalitesi.md`) uyar: konuya özgü mercek, veri kartı, tarihsel karşılaştırma ve senaryo disiplini, zorla bağlantı ve terim yığını yok, uzunluk tavanı. Yayından önce `python3 invest/kalite.py kontrol --tur <TUR>` (1 = atma), atınca `kalite.py kaydet --tur <TUR>`. Bu dosyadaki daha uzun/esnek uzunluk ifadeleri kural 61 tavanlarıyla sınırlıdır.


> **KURALLAR (23.11 20:50, kredi tasarrufu):** Bu dosyanın başındaki "!!!" kural blokları kelimesi kelimesine `invest/KURALLAR_TAM.md`'ye taşındı (hiçbiri silinmedi). Güncel kısa liste `invest/KURAL_DIZINI.md` (tur_basi.sh basar). Ayrıntı gerekince ilgili kural grep ile açılır.

# Enes tweet turu

Repo: `/home/claude/kontra-gorsel/invest` (GitHub enesuludg6-debug/kontra-gorsel). Ayrıntı ve geçmiş için başvuru dosyaları: `DEVIR_TAM.md` (tüm kurallar, portföy, adaylar), `DEVIR_OZET.md`, `ORNEKLER.md` (beğenilen tweet kalıpları), `DONGU.md` (her paylaşımın kaydı), `temel_karne.md`. Bu skill ile DEVIR_TAM çelişirse EN YENİ tarihli kural geçerlidir; yeni kural gelince ikisi de güncellenir.

Her zaman Türkçe yaz. Enes'e giden mesajlar da Türkçe.

Hesabın amacı (her şeyin üstünde): en iyi getiriyi yakalamak ya da en bilgili görünmek değil, GÜVEN ve İYİ İÇERİK. Doğru olmayan rakam yerine eksik tweet; tutmayan tahminden bahsedilmez, yalnız doğru çıkanlar (kural 23); abartı ve heyecan yok. Hedef okur ABD borsasını az bilen biri: kısa, sade, anlaşılır. X hesabı @enes1050392 (Enes Uludağ, EnesInvestUS).

Bilanço önizleme/rakam/analiz ve 13F serisi için `enes-bilanco-13f`, portföy notları (18:00 ve 23:30 görevleri yok, kural 44) ve temel karne için `enes-portfoy-analiz` skill'ini de yükle.

## 1. Tur başı kontrol (sırayla)

1. `ReadNotifications` (bildirim varsa), sonra `cd /home/claude/kontra-gorsel/invest && git pull -q`.
2. `invest/DURUM.md` ve `tail -n 30 DONGU.md` oku (DEVIR_TAM'ı baştan okuma, kural 18): satır başında tek başına `DURDUR` varsa HİÇBİR ŞEY yapma, yeni tur kurma.
3. Son OTOMATİK paylaşım saati: 20 dakikadan yeniyse paylaşma; kalan süreye göre 20-40 dk sonrasına aynı mesajla tur kur. Enes'in istediği tweet hemen atılır (o 20 dk kuralına girmez ama sonraki otomatik turu en az 20 dk sonraya kaydır).
4. Saat 01:00-09:00 TSİ arasıysa paylaşma (önceden bilinen açıklama hariç), 09:05'e tur kur.

## 2. Konu seçimi (öncelik sırası)

0. KONU FİLTRESİ (kesin kural 46, Enes 18.11 17:12): yalnız YAPAY ZEKÂ (çip, bellek/depolama, ağ, bulut/neocloud, veri merkezi enerjisi, yapay zekâ yazılımı/siber güvenlik), UZAY ve NASDAQ (Nasdaq 100, büyük teknoloji, endeks) + bunlara etkisiyle makro (Fed, faiz, enflasyon). Perakende/tüketim (Target, Walmart, Lowe's, HD, TJX...), banka, sanayi, ilaç, konut, enerji/emtia ALAN DIŞI: tweet yok.
0c. KURAL 74 UZMAN DİLİ (Enes 24.11 17:39): her tweet en az iki uzmanlık izi (U1 sektöre özgü ölçü, U2 belge satırı, U3 görünür hesap, U4 kesin emsal, U5 ikinci derece etki, U6 beklenti yapısı) taşır; skill enes-uzman-dil.
0b. KURAL 73 KONU KAPSAMI (Enes 24.11 16:39: "sadece portföy haberleri koy demedim; yapay zekâ ile alakalı, portföyümü ilgilendirecek ya da portföyümle aynı sektörde, aynı tarafta olan tüm hisseler hakkında haber ve bilanço paylaşabilirsin"): tur yalnız portföy hisselerini taramaz. Evren = (a) yapay zekâ ile ilgili HER hisse, (b) portföyü etkileyen her gelişme (müşteri, tedarikçi, rakip, makro), (c) portföyle aynı sektör ve aynı tedarik zincirindeki tüm hisseler (ör. VRT için güç/soğutma: ETN, GEV, Schneider; AVGO için ağ/özel çip: MRVL, ANET, CRDO, ALAB; DOCN/NBIS için bulut/neocloud: CRWV, ORCL, IREN; SITM/CBRS için çip: NVDA, AMD, TSM, MU; RKLB için uzay: ASTS, LUNR, PL). Bu evrendeki şirketlerin haberleri ve BİLANÇOLARI paylaşılabilir. Son dakika taraması bu geniş evrende yapılır; portföy hissesinde haber varsa yine turun ilk tweeti o olur (kural 57). Kural 46 alan dışı listesi (perakende, banka, ilaç vb.) aynen geçerli.

1. Takvimdeki bilanço/veri açıklandıysa (günün başlıkları listesi dahil, bölüm 9): önce yorumsuz RAKAM tweeti (format aşağıda), 15 dk sonra yorumlu analiz turu.
2. Son dakika (son 1-3 saat): SEC 8-K/Form 4, IR bültenleri, Reuters/CNBC/Bloomberg/Benzinga, analist notları (TheFly, StreetInsider, MarketBeat, TipRanks).
3. Sezona bağlı seri: 13F serisi (Şubat/Mayıs/Ağustos/Kasım ortası; her turda 1 yatırımcı; DONGU'daki "13F SERİSİ: ... / sıradaki" satırını izle).
4. Sabit seriler: 09:05 ve ~15:00-15:25 vadeli işlemler (kart `isi`, kolon=2, hane=2), kapanış 00:05-00:45, haftalık takvim.
5. Menü: analiz, karşılaştırma, eğitici.
- Tekrar yok: DONGU'nun tamamı + Buffer son 50 gönderide olan konu yeni açı olmadan atılmaz (yeni açıyla atılırsa DONGU'ya "devam: önceki dosya"); aynı ticker 3 saatte bir; aynı haber 24 saatte tekrar yok.
- "Taze haber yok" diye boş tur geçilmez: sırasıyla (1) son 24 saatin analist notları, (2) bugünkü lansman/ortaklık/anlaşmalar, (3) bu haftanın takvimi, (4) menü.
- Zamana bağlı menü: sabah notu 09:30-11:00, premarket 16:15-17:15, açılış 17:30-18:30, kapanış 00:05-00:45, hafta içi 22:00 "yarın ne var", Cuma/Cumartesi haftanın karnesi, Pazar/Pazartesi "bu hafta ne var". Makro veri günü: beklenti → sonuç + yorum (kural 25: ne demek, büyük resim, Fed ne düşünür, piyasaya etkisi, net görüş; tek tweet bile olsa).
- Öncelikli türler: son dakika; bu hafta/yarın ne var; bilanço rakamı (yorumsuz); bilanço analizi (yorumlu); içeriden alım-satım (günde 1-2, SEC Form 4; kod P piyasadan alım anlamlı, 1 Mn $ üstü, küme alımı; 10b5-1 planlı satış ve kod F vergi satışı açıkça yazılır); büyük olayda düz haber yerine "bağlam + görüş" tweeti (günde en az 1-2).
- Eğitici içerik haftada 3-5 (terim, "bu şirket ne iş yapar", strateji/psikoloji). Karşılaştırma/veri: 1 yıl önce vs bugün, iki rakip, sektör sıralaması, uzun dönem tek metrik, yapay zekâ yatırım harcaması, emtia/dolar/tahvil/kripto.
- `invest/gundem.md`'de Enes'in elle eklediği konular önceliklidir; kullanınca DONGU'ya "(gündem)" yaz.

Haber hızı kaynakları (her turda bu sırayla): (1) SEC EDGAR (8-K, 6-K, Form 4, 13F), şirket IR, PR Newswire / Business Wire / GlobeNewswire / Accesswire; (2) Reuters, CNBC, Bloomberg, AP, Benzinga son dakika; (3) takvim: Investing, TradingEconomics, Earnings Whispers, Nasdaq, Yahoo, Zacks, StockAnalysis; resmi veri: Fed, BLS, BEA, Treasury, Census; (4) analist not akışları: TheFly, StreetInsider, Investing "analyst ratings", MarketBeat, TipRanks, Benzinga ratings, Futu/Moomoo, aktiencheck/finanzen; içeriden/kurum: OpenInsider, Quiver, WhaleWisdom, Dataroma; derin: Semianalysis, The Information, Nikkei, DigiTimes, TrendForce, Axios, Techmeme, SpaceNews. Sosyal hızlı haber hesapları (Walter Bloomberg, FirstSquawk vb.) 2 güvenilir kaynak olmadan kullanılmaz.

Analist notu tweeti kalıbı: kurum + analist (biliniyorsa) + eski → yeni hedef + tavsiye + notun gerekçesi + bağlam (son 2-4 haftadaki önceki değişiklik, bilanço) + mevcut fiyata göre fark (Yahoo fiyatıyla hesapla) + tek cümle görüş. Hedef ve tavsiye 2 kaynakla.

Vadeli işlemler (her işlem günü 09:05 ve ~15:00-15:25): Yahoo `ES=F NQ=F YM=F RTY=F` önceki kapanışa göre % + 1 haber kaynağı; kart `isi(..., etiket="VADELİ İŞLEMLER", kolon=2, hane=2)`; %1 üstü sürprizde ek tweet; "vadeli = açılışın işareti, garanti değil".

Enes bir şey atarsa:
- Başkasının tweeti/grafiği: tur beklemeden hemen araştır, her rakamı 2 kaynakla doğrula, KENDİ cümlenle yaz, kendi kartını çiz; tutmayan rakamı Enes'e söyle; tarzını `ORNEKLER.md`'ye şablon olarak ekle. Başkasının tweeti kopyalanmaz/çevrilmez.
- "Yorum yaz" derse yanıt metni hazırla (Enes kendisi atar, otomatik yanıt yok); istenirse İngilizcesi.
- (Kural 37-38) Claude teknik analiz yapmaz; Enes teknik analizini atarsa kural 38'e göre sade dilde tweet taslağı yazılır ve Enes'e gönderilir (Claude paylaşmaz).
- Kişi haberinde fotoğraf gerekiyorsa internetten indirme; Enes'e "X'in fotosunu at" de, bekleme, o tur başka konu at. Enes'in fotoları `invest/foto/`.
- Enes'in istediği tweetler otomatik zincirin zamanlamasını değiştirmez; ama sonraki otomatik paylaşım en az 20 dk sonra olur.
- Anthropic adı/konusu (halka arzı dahil) ASLA tweete girmez.
- Portföy güncellemesi tweeti yalnız Enes açıkça isterse. Teknik analiz tweetini Claude ATMAZ (Enes atar).

## 3. Doğrulama

- Her rakam ve her yan iddia en az 2 bağımsız kaynakla. Tek kaynaktaysa tweete girmez (rakamsız yön verilebilir). Aynı haberin yeniden yayını (Yahoo'daki 24/7 kopyası gibi) ikinci kaynak sayılmaz.
- YIL ve ÇEYREK kontrolü: arama sonuçları 2025 ile 2026'yı karıştırır; tarihi mutlaka kontrol et.
- Canlı fiyat: Yahoo chart uç noktası (urllib, User-Agent) `query1.finance.yahoo.com/v8/finance/chart/<T>`.
- sec.gov WebFetch izin isteyebilir; cevapsız kalırsa tekrar deneme, 13f.info gibi EDGAR aynası + haber kullan.
- X sitesine girme. Sosyal medya iddiası 2 güvenilir kaynak olmadan kullanılmaz.
- Kişisel/özel hayat detayı yazılmaz (ör. Huang istifasında yalnız şirket ve piyasa yönü).

## 4. Yazım

- KURAL 54-H (Enes 27.11 19:30: "'risk masada kalır.' böyle ibareler istemiyorum, çok yapay zekâ yazmış gibi"): süslü mecaz ve vecize kapanış YASAK: "risk masada kalır", "masaya geldi", "denklem", "terazi", "ibre", "oyunun kuralları", "kartlar yeniden dağıtılıyor", "top X'in sahasında", "rüzgar arkasında", "tabloyu bozar", "pusula", "fırtına öncesi", "perde aralandı", "söz artık X'te". Kapanış düz ve ölçülebilir: ne olursa ne düşünürüm/yaparım, rakamla (ör. "Oran 1'in altına inene kadar temkinliyim.", "Faiz %5'i aşarsa bu yükseliş zayıflar."). yasak.py 54-H yakalar.
- Arkadaşına anlatır gibi, sade ve doğal cümleler. Terimleri sadeleştir: EPS = hisse başı kâr, guidance = şirketin verdiği tahmin/yönlendirme, capex = yatırım harcaması.
- Şirketi ilk geçtiği yerde ne iş yaptığıyla tanıt. Ticker'lar gerektiğinde $TICKER.
- İlk satır durdurmalı: rakam, tezat ya da net tespit.
- KESİN KURAL 25 (Enes 17.11 16:51, "insanlar bizi haberlere ulaşmak için takip ediyor ama asıl takip ettiği şey bizim fikirlerimiz, olaylara dair düşüncelerimiz"): Haberi vermek yetmez; her haber ve veri tweetinin ağırlığı YORUMDUR (yaklaşık üçte biri haber, üçte ikisi düşünce). Okur tweeti bitirdiğinde şu sorulara cevap almış olmalı: (1) Bu ne demek, sade dille? (2) Neden şimdi önemli, büyük resimde neye işaret ediyor (büyüme, enflasyon, tüketici, şirket kârları, yapay zekâ döngüsü)? (3) Fed ne düşünür, faiz beklentisi nasıl değişir (FedWatch/vadeli fiyatlama, 2 kaynak)? (4) Piyasaya, sektörlere ve takip edilen hisselere etkisi ne? (5) Bizim net düşüncemiz ne? Makro veri tweeti TEK tweet olsa bile bu beşini içerir; ayrı 'sonuç' ve 'etki' tweeti yerine tek, yorumlu tweet. Bilanço rakam tweeti yorumsuz kalır ama 15 dk sonraki analiz tweeti bu beş soruyu cevaplar. Görüş etiketsiz, düz cümleyle (kural 11), al/sat yok, tahmin dili ölçülü.
- Görüş zorunlu (bilanço rakam tweeti hariç). Enes'in en sevdiği tarz: haberi tekrar etmek yerine arkasındaki yapıyı anlatan, olayları birbirine bağlayan "bağlam + görüş" (ORNEKLER 18).
- CÜMLE ORTASI ETİKET YASAK (Enes 18.11 17:26): "Yine de yön net:", "Mesele şu:", "Fark şu:" gibi iki noktayla açılan ara cümleler yok; düz cümle kur.
- ARAÇ KONTROLÜ ZORUNLU (kural 11-B, Enes 18.11 14:55): her create_post'tan önce `python3 invest/yasak.py`; çıkış 1 = atma.
- ETİKETLİ GÖRÜŞ GİRİŞİ YASAK: "Benim okumam:", "Benim görüşüm:", "Görüşüm:", "Yorumum:", "Not:", "Asıl ilginci", "Bence önemli nokta şu:", "Burada kritik olan", "İşin özü", "Önemli nokta:", "Sonuç olarak", "Özetle", "Kısaca", "Bir de şu var:", "X neden önemli?" ve iki noktalı her benzeri. Görüş rakamlardan sonra düz cümleyle gelir.
- "Bence" en fazla bir kez; kapanışları çeşitlendir.
- YASAK: al/sat tavsiyesi, emir kipi ("alın, kaçırmayın"), hedef fiyatım, emoji, hashtag, @mention, link, soruyla bitirme, portföy tutarı/ağırlığı, "aldım/sattım".
- 13F uyarısı gerekiyorsa etiketsiz: "Tablo 30 Eylül itibarıyla, sonrasındaki işlemler dosyada yok."
- Gönder öncesi tara: satır başında "kelime + iki nokta" var mı, yasak kalıp var mı, tek kaynaklı rakam var mı.

Bilanço rakam tweeti (yorumsuz):
```
$TICKER 3. ÇEYREK BİLANÇOSU
• Gelir: X / Beklenti: Y
• Hisse başı kâr: X / Beklenti: Y
• (şirkete özgü 2-3 metrik: çipte brüt marj ve veri merkezi geliri, bulutta backlog, yazılımda ARR, perakendede aynı mağaza satışı)

4. ÇEYREK TAHMİNİ
• Gelir: X / Beklenti: Y
```

## 5. Kart

- `invest/kart2.py`. Düzenler: bento, halka, isi, takvim, cizgi, panel, uclu, soz, editoryal, skor, zaman, ilerleme, dilim, dortlu, manset, siralama. `versus` kaldırıldı.
- Son 3 turda kullanılan düzen tekrar edilmez (DONGU'daki "Son 3 düzen" notuna bak).
- Tür → düzen: bilanço rakam = skor/terminal; analiz = bento/uclu/panel; vadeli = isi; kapanış = isi/dortlu; son dakika = sondakika/manset; sıralama = siralama.
- Logo yalnız `"$TICKER"` verilince çizilir. Enes kuralı (16.11): logolar ÇOK belirgin, `kart2.LOGO_BUYUT = 1.8`, KÜÇÜLTME YOK. Logo bir düzende taşıyorsa logoyu küçültme; başlığı kısalt ya da logoyu düzgün taşıyan başka düzen seç (dortlu/bento/uclu/editoryal/siralama). Koyu logolar beyaz plakada. Logo dosyası yoksa `logo/XXX.png` ticker yazı logosu oluştur. `halka` logo çizmez, logo gereken konuda kullanma. BRK logosu yok.
- Kicker'da şirket adı bozulabilir ("SİTİME"); ticker kullan ("SITM • 3. ÇEYREK"). "OpenAI" kart fontunda "OpenAl" görünür, kullanma.
- Kartı kötü çıkarsa YENİ dosya adıyla yeniden çiz (raw URL önbelleği), kötüsünü sil.
- Font tuzakları: "AI" yerine "Yapay zekâ"; Türkçe büyük harfleri hazır yaz ("GELİRİ"); "Kaynak:" öneki verme; kaynak satırını kısa tut (taşar).
- Her kartı Read ile kontrol et (taşma, boş logo kutusu, üst üste binme). Sorun varsa düzelt ve yeniden çiz.
- Dosya: `g/YYYYMMDD_HHMM_konu.jpg` → git add, commit (attribution satırlarıyla) → `git -c push.negotiate=true push -q origin main` → `sleep 4` → raw URL `https://raw.githubusercontent.com/enesuludg6-debug/kontra-gorsel/main/invest/g/<dosya>` curl ile 200 olmalı. 200 değilse görselsiz tweet atma.

## 6. Paylaşım

- Buffer `create_post`: channelId `6af99a1aece6dfde5fd109c7`, schedulingType `automatic`, mode `shareNow`, image asset + altText (Türkçe, yazım hatasız).
- Uzun tek tweet serbest; Enes "flood değil tek tweet" derse tek tweet.
- Ardından Enes'e `SendUserMessage`: başlık "Paylaşıldı (SS:DD): TÜR", tweet metninin aynısı, sonra "Ne anlama geliyor?" (terimler, tweete konmayan tek kaynaklı bilgiler, Enes'in hisseleri etkileniyor mu).
- "Ne anlama geliyor?" 3-6 kısa madde: terim/bilgi sade anlatım, piyasada neden önemli, iyi/kötü sinyal nasıl okunur, varsa tarihten örnek, doğrulanamayıp tweete girmeyen rakamlar. Bu bölüm tweete girmez.
- Enes'in portföyündeki hisseleri (DEVIR_TAM bölüm 1; şu an DOCN RKLB SITM AXON CBRS VRT AVGO NBIS; NBIS 20.11 eklendi) etkileyen büyük hareket varsa ayrıca kısa "ben olsam" notu.
- Her turda tweetten sonra portföy taraması (kural 37): 7 portföy hissesinde son haber/8-K/Form 4/analist revizyonu; teze dokunan bir gelişme varsa Enes'e kısa "ben olsam" notu (değerleme bölgesi + tez durumu). Değişiklik yoksa mesaj zorunlu değil.

Tarayıcı: Enes'in X hesabına ve x.com'a HİÇBİR ŞEKİLDE girilmez. Chrome yalnız tradingview.com ve haber/birincil kaynak okumak için (yeni sekme, get_page_text, iş bitince sekmeyi kapat, TradingView sekmesine dokunma). Form, giriş, abonelik, yorum, paylaşım yok; çerez bannerında en gizli seçenek.

Hata durumları: Bash "classifier no verdict" → 1 kez tekrar, olmazsa o tur paylaşma, 5-10 dk sonrasına kur. WebFetch PROVENANCE_REQUIRED → tekrar deneme, WebSearch. Buffer hata → 1 kez tekrar, olmazsa DONGU'ya yaz ve atla. Push reddi → görselsiz tweet atma. Buffer aylık ~1000 gönderi; 900'ü geçerse Enes'e söyle.

## 7. Kayıt ve sonraki tur

- KURAL 47 (Enes 18.11 18:07): her tweetten sonra Enes'e 'Paylaşıldı (SS:DD): TÜR' + metin + ÖĞRETİCİ 'Ne anlama geliyor?' (terimler sade dille, neden önemli, benzer haber nasıl okunur, Nasdaq/portföy bağlantısı, izlenecek 1-2 şey).

1. `DONGU.md`'ye satır: `- SS:DD (GG.AA) AUTO (TÜR): dosya.jpg (düzen) - rakamlar (kaynaklar). Tek kaynak (atılmadı): ... Buffer <id>. Son 3 düzen: a, b, c.` 13F'de ayrıca `- 13F SERİSİ: <isim> atıldı / sıradaki: <isim>`.
2. commit + push.
3. `python3 -c "import random;print(random.randint(20,40))"` ile gecikme; `send_later` adı "Otomatik paylaşım turu", mesaj = önceki tur mesajı, yalnız bu turun konusu, sıradaki konu/isim, son 3 düzen ve saatler güncellenir. 01:00 sonrasına düşerse 09:05.
4. Zaman kalırsa (13F/bilanço günü değilse) `temel_karne.md`'de en eski 1-2 hissenin karnesini yenile (DEVIR_TAM 14g-14i).

## 9. Günlük key levels + günün önemli başlıkları (kesin kural 13, Enes 17.11 12:45)

- Her ABD işlem günü 10:30 TSİ (hafta sonu/tatil yok; 26.11 Şükran Günü yok). Zincir: send_later adı "Günlük key levels + başlıklar"; her çalışma sonunda sıradaki işlem gününün 10:30'una kendini kurar. Her otomatik turda list_triggers ile kontrol et, yoksa kur.
- Tek tweet + kart (isi/takvim/dortlu/zaman; son 3 düzen kuralı), Buffer shareNow:
  - KEY LEVELS: S&P 500 ve Nasdaq 100 için önceki kapanış, vadeli yönü, 2 destek + 2 direnç. Seviyeler `python3 ta2.py -v ^GSPC ^NDX > /tmp/kl.txt` çıktısının tamamından; yalnız en az 2 gösterge/dilim çakışan seviye yazılır, her birine sade gerekçe ("önceki dip", "200 günlük ortalama", "doldurulmamış boşluk"). Gözlem dili ("kırılırsa satış hızlanabilir"); al/sat ve emir kipi yok.
  - GÜNÜN BAŞLIKLARI: o gün açıklanacak makro veri (saat TSİ + beklenti), önemli bilançolar (açılış öncesi/kapanış sonrası, HBK + gelir beklentisi), Fed konuşması/tutanak, büyük olaylar. En fazla 5-6, saat sırasıyla; her saat ve beklenti 2 kaynak.
- BAŞLIK AÇIKLANINCA: saati belli her başlık için açıklanma saati +3 dk'ya tek seferlik send_later ("Başlık açıklandı: <başlık>"). O tur sonucu 2 kaynakla doğrular, yorumsuz rakam tweeti atar (veri: beklenti → sonuç; bilanço: CRWV formatı, enes-bilanco-13f; bilançoda 15 dk sonra analiz turu). Sonuç yayınlanmadıysa 5-10 dk sonrasına kendini yeniden kurar (en çok 3 kez). 01:00 öncesi kapanış sonrası açıklamalar bilinen açıklama istisnasıdır. Saati belirsiz başlıklar otomatik turlarda öncelikle kontrol edilir.
- Bu tweetler otomatik zincirin zamanlamasını değiştirmez; normal turlar aynı konuyu tekrar atmaz.
- DONGU: `- SS:DD (GG.AA) AUTO (KEY LEVELS+BAŞLIKLAR): dosya (düzen) - seviyeler | başlıklar ve saatleri | kurulan başlık turları | Son 3 düzen: ...`.
- DEVİR: Enes "devir" yazınca yeni devir notunda kesin kural 13 ve A5 maddesi aynen korunur; yeni oturum A5'te bu zinciri mutlaka kurar (bugün 10:30 geçmiş ve başlıklar henüz açıklanmamışsa hemen bir kez çalıştırır).

## 10. Performans, sabit görevler, takvim ve hız (kesin kural 14-16, Enes 17.11 12:54)

- PERFORMANS (kural 14): DONGU satırında TÜR şu listeden yazılır: VADELI, 13F, BILANCO-RAKAM, BILANCO-ANALIZ, BILANCO-ONIZLEME, ANALIST, SONDAKIKA, BAGLAM-GORUS, KAPANIS, TAKVIM, KEY-LEVELS, EGITICI, ENES-ISTEGI. Her tweet `invest/performans.md` tablosuna da eklenir (tarih, saat, tür, konu, düzen, Buffer id). Günün ilk turunda önceki günün tweetleri için Buffer `get_post` (includeMetrics: true) ile görüntülenme, beğeni, yanıt, repost çekilir. Pazar 21:30 haftalık rapor: türe/saate/düzene göre ortalama, en iyi/en kötü 5, önerilen içerik karışımı Enes'e; tek haftayla karar yok, 3 haftalık trend.
- SABİT GÖREVLER (kural 15): tekrarlayan görev (create_trigger, cron, CRON_TZ=Europe/Istanbul): teknik kontrol 18:00 ve 23:30 hafta içi, key levels + başlıklar 10:30 hafta içi, Pazar 20:00 takvim, Pazar 21:30 performans, çeyreklik 13F başlangıcı (15 Şubat, 16 Mayıs, 15 Ağustos, 15 Kasım 09:05), her gün 09:00 sabah kontrolü. Görev mesajları bağımsız ve tam yazılır (yeni oturumda ateşlenebilir). Rastgele aralıklı paylaşım turu zincir kalır; sabah kontrolü zincir koptuysa (son otomatik tur 60 dk'dan eski, 09:00-01:00) yeniden kurar ve Enes'e söyler.
- TAKVİM VE HIZ (kural 16): her tur başında `invest/takvim.md`'ye bak; önümüzdeki 60 dk içinde bilanço/veri varsa hazırlık (T-45/60 dk) ve yayın (T-2 dk) görevleri kurulu mu kontrol et, yoksa kur (ayrıntı `enes-bilanco-13f`). Bilanço ve saati belli veri başlıklarında bölüm 9'daki "+3 dk tek seferlik tur" yerine bu protokol uygulanır. Kurulacak otomatik tur bir yayın saatine ±15 dk denk geliyorsa yayından 20+ dk sonraya kur.
- KART: `skor` düzeni 1.8 kat logoyu taşımıyor; bilanço rakam kartı `uclu` (logo küçültme yasak).

## 11. Hesap kilidi (kesin kural 17, 17.11 13:11)

- Her tur, her görev, her bilanço yayını EN BAŞTA `invest/AKTIF_HESAP.md`'yi okur. Görev mesajındaki `HESAP=<etiket>` ile dosyadaki `AKTIF:` etiketi farklıysa HİÇBİR ŞEY yapma (tweet yok, push yok), kendi tekrarlayan görevlerini devre dışı bırak (update_trigger enabled=false), yeni görev kurma. Böylece eski hesabın görevleri yeni hesaba geçince kendiliğinden susar, çift tweet olmaz.
- Görev mesajları ve send_later mesajları her zaman `HESAP=<etiket>` içerir. Etiketi bilmiyorsan `AKTIF_HESAP.md`'deki aktif etiketi kullan.
- Hesap değişimi `invest/HESAP_DEVRI.md` ile yapılır.

## 12. Tasarruf, haftalık/aylık özet, gelecek hafta, düzeltme (kesin kural 18-21, Enes 17.11 13:28)

- OKUMA (kural 18): turda DEVIR_TAM ve DEVIR_OZET BAŞTAN OKUNMAZ. Okunan: bu skill + `invest/DURUM.md` + `tail -n 30 DONGU.md` (+ takvim.md). DEVIR_TAM'dan yalnız gereken bölüm grep ile. Tur sonunda DURUM.md güncellenir (son 10 tweet, ticker saatleri, son 3 düzen, 13F sırası, bekleyenler).
- Otomatik tur send_later mesajı KISA ŞABLON (DEVIR_TAM kural 18'deki metin); uzun kural metni mesaja kopyalanmaz.
- Buffer tekrar kontrolü first 5. WebSearch varsayılan standard. Turda portföy taraması kısa ta2 çıktısıyla; tam (-v) yalnız teknik kontrol ve key levels.
- HAFTALIK ÖZET (kural 19): Cumartesi 11:00 sabit görev; endeksler haftalık %, en çok konuşulan 3 olay + kısa görüş, haftanın en iyi/en kötü büyük hissesi; tür HAFTALIK-OZET.
- GELECEK HAFTA (kural 20): Pazar 20:00 takvim görevi takvimden tek tweet + takvim kartı (en önemli 8-10 olay, gün + TSİ saat, beklenti 2 kaynak); tür TAKVIM.
- AYIN ÖZETİ (kural 21): ayın ilk ABD işlem günü 11:00; endeksler + takip edilen hisseler aylık % (portföy/ağırlık yazılmaz), en önemli 3 olay; tür AYLIK-OZET.
- DÜZELTME (kural 21): atılmış tweette hata çıkarsa Enes'e HEMEN mesaj, aynı gün sade düzeltme tweeti ("Az önceki $X tweetinde Y'yi Z yazdım, doğrusu W."), DONGU'ya "DUZELTME:" ve `invest/HATA_GUNLUGU.md` kaydı; tekrar eden hata türü için skill'e önlem maddesi.

## 13. Yeni içerikler ve tek doğrular kuralı (kesin kural 22-23, Enes 17.11 14:35)

- YALNIZ DOĞRU ÇIKANLAR (kural 23): tutmayan tahmin/beklenti/"ben olsam" tweette anılmaz; tutan tahmin bağlama uyuyorsa söylenebilir. Atılmış tweetteki yanlış RAKAM için kural 21 düzeltme aynen geçerli.
- ŞABLONLAR: sık türlerde `invest/sablonlar.md`'deki iskeleti doldur (cümleleri her seferinde değiştir). Makro veri tweetine `invest/makro_sozluk.md`'den tek cümle (A/B sırayla, DONGU'ya "sözlük: X-A").
- KARIŞIM: DURUM.md "İçerik karışımı" bölümü varsa konu seçimi ona uyar (Enes onaylı).
- HER TURDA EK KONTROL: Yahoo ^TNX ve DX-Y.NYB + CME FedWatch; 10 yıllık ±8 baz puan, DXY ±%0,6 ya da toplantı olasılığında 15 puan üstü değişim varsa FED-TAHVIL tweeti (günde en fazla 1, şablon 8).
- TAKVİMDEN: kurumsal olaylar (halka arz, bölünme, büyük temettü, endeks giriş/çıkış) ve lansmanlar (GTC, Apple, re:Invent, CES, I/O, Build, Computex) günü gelince tweet (KURUMSAL / LANSMAN).
- BİLANÇO SONRASI: önizlemede opsiyon beklenen hareketi; ertesi gün açılıştan sonraki ilk turda portföy ve büyük şirketler için "beklenen ±%X, gerçekleşen %Y" (BEKLENEN-HAREKET); portföy/ilgi listesi bilançosunda rakip karşılaştırma kartı (RAKIP, panel/dortlu).
- 13F: seri bitince sonraki turda 13F-OZET (ortak alınan/satılan, en az 3 yatırımcı).
- MENÜ: ayda 2-3 kez "1 yıl önce bugün" (BIR-YIL, yalnız doğru çıkanlar).
- İLGİ LİSTESİ (genişledi): ON AAOI HOOD TEM CRDO PLTR ISRG ASTS MU + ANET ALAB MRVL COHR LITE ETN GEV CRWD NET DDOG APP RBRK PL LUNR. Zaman kalan turlarda günde 1-2 yeni adayın temel karnesini çıkar (`temel_karne.md`, /50); 30 altını DURUM.md'de "çıkarıldı" yap.
- Sabit görevler (kendileri yapar, turlar tekrar atmaz): içeriden alım + geri alım radarı hafta içi 14:20, sektör ısı haritası Cmt 13:25, ilgi listesi sıralama Cmt 16:25, bilanço sezonu karnesi Pazar 14:25, analist hedef özeti (ayın ilk Pazarı) ve değerleme bandı (ikinci Pazar) 12:25, mevsimsellik ayın ikinci işlem günü 11:00 (ayın özeti görevi).

## 8. Yeni kural gelince

Enes yeni bir kural verirse: `DEVIR_TAM.md`'ye kesin kural olarak (tarih + Enes'in sözü), `DEVIR_OZET.md`'ye bir satır, bölüm 18 kayıt tablosuna satır, `DONGU.md`'ye ENES satırı ekle, push et; bu skill'in güncellenmesini `propose_skills` (improvement) ile öner ve AYNI DEĞİŞİKLİĞİ `invest/skills/<skill>.md` kopyasına da yaz (başka hesaba geçişte kaynak burası).
## 13. Periyot defteri (kesin kural 24, Enes 17.11 16:33)
Sohbet her gün değişebilir; yeni sohbet "en son ne zaman yapıldı, bu hafta kaç kez yapıldı" bilgisini HAFIZADAN bilemez. Bu yüzden haftada/ayda/N günde bir ya da "en çok/en az N kez" kuralı olan her iş `invest/periyot.json` defterine göre yapılır, tahminle değil.
- Tur ve görev başında: `python3 periyot.py durum` (UYGUN/BEKLE ve "YAPILMALI" olanlar). Tek iş için `python3 periyot.py kontrol <anahtar>` (çıkış 0 = uygun).
- İş yapılınca HEMEN: `python3 periyot.py yap <anahtar> "<kısa not>"`, sonra commit + push (DONGU satırıyla aynı commit).
- Makro sözlük cümlesi: `python3 periyot.py sozluk "<Veri adı>"` hangi varyasyonun (A/B) kullanılacağını söyler (14 gün tekrar yok); kullanınca `yap sozluk:<Veri>-<A|B>`.
- Karne yazınca `yap karne <hisse>`; kalibrasyon "UYGUN" olunca yapılır ve `yap kalibrasyon`.
- Yeni periyodik kural gelirse (ör. "üç haftada bir"): `python3 periyot.py ekle <anahtar> min_gun 21 "<açıklama>"`. Türler: min_gun, gunluk_max, haftalik_min/max, aylik_min/max, ayin_pazari, baslangic_gun, her_n.
- Sabit görevler (cron) her çalışmada yeni oturumda açılır; saatleri cron'dan gelir, "bu ay/bu hafta zaten yapıldı mı" kontrolünü periyot.py ile yapar. Sabit görevler sohbet değişince silinmez; devirde yalnız send_later zinciri (oturuma bağlı) yeniden kurulur.
- ETİKETLİ TEKRAR KONTROLÜ (17.11 21:35, Enes: "farklı sohbete geçince tarihleri bilemez, kalıcı çözüm"): "son N günde/son N kayıtta aynısı olmasın" kuralları da hafızadan değil periyot.json'dan: `python3 invest/periyot.py etiket kontrol <grup> <değer> <gün> [son_n]` (çıkış 0 = uygun), kullanınca `etiket yap <grup> <değer>`. Gruplar: aday (teknik analiz adayı, 5 gün), cerceve (uzun yazı çerçevesi, son 3 kayıt: `etiket kontrol cerceve B 0 3`), uzun_ticker (uzun yazı hissesi, 30 gün). Yeni benzer kural gelirse yeni grup açılır. Haftalık alt sınırı olan işler `periyot.py durum`da "YAPILMALI" ya da geride kalınca "ACIL BUGUN YAP" yazar; tur_basi.sh bunu her turda gösterir, tur o işi o gün planlar.
- DONGU.md 7 günde arşive taşındığı için "son 2 hafta / bu ay" sorusunun cevabı DONGU'dan değil defterden alınır.

## 14. Ders sistemi (kesin kural 26, Enes 17.11 17:18 + 17:24)
Tam protokol `invest/DERSLER.md` başında (veri, ölçü, eşik, çakışma, yaşam döngüsü, takvim). Özet:
- Tur başında DERSLER.md "AKTİF DERSLER" + "OPERASYON DERSLERİ" okunur ve uygulanır.
- Tweet atınca `invest/performans_veri.csv`'ye satır (metrik boş; kaynak=sistem, kesin tür, görüş evet/hayır, düzen, Buffer id). Sabah 09:00 metrikleri doldurur.
- Ders yalnız `python3 ders_analiz.py` ile çıkar: göreli skor (görüntülenme / önceki 7 gün medyanı), grup medyanı. Eşik: ≥8 tweet, ≥2 hafta, ≥%25 fark, haftalar aynı yön → ADAY; 3. hafta da tutarsa AKTİF (adet/karışım değişikliği Enes onayıyla). Tek viral tweet ders değildir; 12 saatten taze tweet ölçülmez.
- Çakışma: Enes talimatı > kesin kurallar > Enes onaylı ders > otomatik ders > aday > gözlem. Yeni bulgu eski dersle çelişirse eski hemen silinmez: ÇELİŞKİ + 1-2 haftalık A/B deney, kazanan kalır, kaybeden "Silinen dersler"e gerekçeyle. Farklı kapsam (sezon, gün tipi) çatışma değildir, kapsamlı iki ders olur; dar kapsam genel dersi o kapsamda geçer. Eşit kanıtta yeni veri öncelikli.
- Her aktif ders 4 haftada bir yeniden test; 2 kez tutmazsa silinir. En çok 15 aktif ders. Tweetlerin %10-15'i keşif (yeni tür/saat/biçim), DONGU'da "(keşif)".
- Pazar 21:30: `ders_analiz.py` + Enes'e "bu hafta öğrendiklerim" (rakamlı, eklenen/silinen/çatışan). Operasyon dersleri (hatalardan, O-xxx) metrikle değil hata günlüğüyle eklenir.

## 15. Kredi tasarrufu (kesin kural 28, Enes 17.11 17:41: "tüm talimatlar harfiyen çalışmaya devam edecek; hiçbir şey değiştirmeden, ekleyerek tasarruf sağla")
Bu bölüm HİÇBİR kuralı kaldırmaz ya da gevşetmez; aynı işi daha az araç çağrısı ve daha az okuma ile yapma yollarıdır. Bir tasarruf yolu bir kuralla çelişirse KURAL kazanır.
1. Tur başı tek çağrı: `bash invest/tur_basi.sh <etiket>` (<etiket> = görev mesajındaki HESAP=, şu an A2) (git pull, hesap kilidi, DURDUR, saat, DURUM ilk 60 satır, DONGU son 30, son paylaşım saatleri, aktif + operasyon dersleri, periyot uyarıları, bugün/yarın takvimi, gündem, vadeli/faiz/dolar). Çıkış 2 = kilit, 3 = DURDUR → dur. Ayrı ayrı cat/grep/tail yapma.
2. Kart yayını tek çağrı: `bash invest/yayinla_gorsel.sh g/<dosya>.jpg` (commit + pull --rebase + push + raw URL 200 kontrolü, 3 deneme). "OK" yazmazsa görselsiz tweet atılmaz (kural aynı).
   KURAL 77 (F-007): kart 'LOGO DOGRULANMADI' uyarısı verirse Read ile kontrol; doğruysa `python3 logo_dogrula.py ekle <T>`, yanlışsa logo sil, logosuz çiz.
   KURAL 78 (F-008): haber yazılmamış gün içi hareket için `python3 fiyat_teyit.py <T> <ikinci_%> "<kaynak>"` (ikinci kaynak WebSearch '<T> stock today'); fark ≤0,5 puan net rakam, değilse 'civarı'.
   KURAL 79 (F-009, Enes 24.11 20:29): günün ÇİFT sıradaki sistem tweetleri 'iddia açılışı' (ilk satır ≤12 kelime, birinci tekil şahıs ya da net hüküm, rakamla başlamaz; rakamlar 2. paragraftan); tek sıradakiler mevcut açılış. kalite.py kaydet açılış tipini yazar; kayit.py --konu başına [A:iddia]/[A:normal]. A/B 08.12'ye kadar.
   KURAL 80 (F-010, Enes 24.11 20:29): günde 2-3 ALINTI tweet: büyük şirket/haber hesabının paylaşımına metnin sonuna https://x.com/i/status/<id> linkiyle (148-4-C; retweet metadata çalışmıyor), metinde yalnız bizim ek verimiz + kart. id yalnız WebSearch sonucundaki x.com/.../status/<id> bağlantısından; x.com'a girilmez, id tahmin edilmez. --konu başına [ALINTI].
   KURAL 72 (F-004, Enes 24.11 11:36): betik kartla birlikte invest/ altındaki bekleyen her değişikliği (is_defteri.json, logo/, kalite ve kayıt dosyaları) de commit'ler; commit'lenecek bir şey yoksa hata vermez. "PUSH HATA" görülürse DONGU'ya yazılır.
3. Tweet sonrası kayıt tek çağrı: `CS=<oturum linki> python3 invest/kayit.py --saat .. --tur .. --konu .. --duzen .. --buffer .. --dosya .. --gorus evet --dongu "<kaynaklar ve rakamlar>" [--hak serbest|ayrilan|yok] [--periyot sozluk:X-A]` → DURUM sayacı + KULLANILAN + Son 3 düzen + DONGU + performans.md + performans_veri.csv + periyot + commit/push. DONGU içeriği (kaynaklar, tek kaynaklılar, hatalar) aynı ayrıntıda yazılır.
4. Paralel çağrı: birbirine bağlı olmayan aramalar (WebSearch x2-3), Yahoo + git + periyot gibi işler aynı mesajda paralel. Gereken bütün ertelenmiş araçlar TEK ToolSearch'te yüklenir (Chrome çekirdek seti + Buffer create_post birlikte).
5. Okuma ekonomisi: DEVIR_TAM ve skill kopyaları baştan okunmaz (kural 18); gerekirse `grep -n` ile ilgili satır. Düzenlenen dosya tekrar okunmaz. Büyük araç çıktıları (Buffer metrikleri, uzun sayfalar) dosyaya yazılıp python/jq ile süzülür; sohbete dökülmez. ta2 çıktısı dosyaya, yalnız gereken satırlar grep'lenir (tam test zorunlu olan teknik kontrollerde dosyanın tamamı yine okunur; kural aynı).
6. Arama ekonomisi: WebSearch önce "standard"; "extended" yalnız sonuç zayıf/eski/çok yeni olayda (kural aynı: 2 kaynak). Bir aramada iki kaynak çıktıysa ek arama yok. Hazırlık turunda bulunan beklentiler `/tmp/hazir_*.py` ve DONGU'dan okunur, yayın turunda yeniden aranmaz.
7. Chrome ekonomisi: önce `get_page_text` (metin), olmazsa ekran görüntüsü; okumak için `scale: 0.5`, Enes'e gidecek görüntüde tam çözünürlük + `zoom` grafik alanı. Birden çok tıklama/gezinme `browser_batch` ile tek çağrıda. PDF'de doğrudan sayfa küçük resmine tıkla.
8. Buffer ekonomisi: tekrar kontrolü `list_posts first 5` metriksiz; metrikler yalnız sabah görevinde, `includeMetrics` sonucu dosyaya yazılıp `ders_analiz.py`/python ile işlenir.
9. Kart kontrolü: kart bir kez Read ile bakılır; değişmediyse tekrar okunmaz. Bilinen sorunlu düzenler (skor/bento + logo) baştan seçilmez (O-007).
10. Enes'e mesajlar: istenen bölümler aynen (tweet metni + "Ne anlama geliyor?" 3-6 madde); tekrar ve uzun önsöz yok.
11. Zincir mesajı kısa şablonla (kural 18); her tur mesajında yalnız değişen bilgiler (konu, saatler, son 3 düzen) güncellenir.

## 16. Uzun görüş yazısı (kesin kural 32)
UZUN GÖRÜŞ YAZISI (kesin kural 32, Enes 17.11 21:13, örnek: "GÜNCELLENMİŞ $NBIS DÜŞÜNCELERİM" metni, invest/ORNEKLER.md bölüm 21): arada sırada (haftada 2-3, periyot.py uzun_gorus) tek uzun tweet. Konu: portföy, ilgi listesi ya da büyük yapay zekâ/yarı iletken/bulut şirketi; tercihen duyarlılığın sert değiştiği, çok konuşulan ama yanlış anlaşıldığını düşündüğümüz bir hisse. Yapı TEK DEĞİL: ÇERÇEVE HAVUZU (Enes 17.11 21:30: "farklı yapılardan olabilir, hep aynı yaparsan hepsi aynı olur, çare bul"): her uzun yazı aşağıdaki çerçevelerden BİRİYLE yazılır; son 3 uzun yazıda kullanılan çerçeve tekrar edilmez (DURUM.md "Uzun yazı çerçeveleri" satırı), aynı ticker 30 gün içinde yeni gelişme olmadan tekrar yazılmaz. Başlık, paragraf sayısı (5-10), açılış biçimi ve kapanış cümlesi de her seferinde değişir.
A) GÜNCELLENMİŞ DÜŞÜNCELER (duyarlılık dönüşü; Enes'in NBIS örneği): ne değişti → haklı endişeler → iyi giden taraf → takaslar → zamanlama → yönetimin göstermesi gerekenler → sonuç. Başlık örn. "GÜNCELLENMİŞ $X DÜŞÜNCELERİM".
B) BOĞA VE AYI: en güçlü 3 boğa argümanı ve en güçlü 3 ayı argümanı (her biri rakamla), sonra hangisinin daha ağır bastığına dair kendi tartımız. Başlık örn. "$X: İKİ TARAFIN DA HAKLI OLDUĞU YERLER".
C) TEK RAKAMIN HİKÂYESİ: şirketi tek bir metrik üzerinden anlatmak (brüt marj, backlog, müşteri başına gelir, serbest nakit); metriğin geçmişi, neden önemli, ne olursa ne demek. Başlık örn. "$X'İ ANLAMAK İÇİN TEK BİR RAKAM".
D) İKİ ŞİRKET, AYNI SORU: iki rakip aynı soruya göre karşılaştırılır (büyüme, marj, değerleme, risk); hangisi hangi senaryoda öne çıkar. Başlık örn. "$X MI $Y Mİ: AYNI PAZARDA İKİ FARKLI YOL".
E) TEZ KONTROLÜ: bir şirketin uzun vadeli tezinin 4-5 maddesi tek tek bugünkü verilerle kontrol edilir (güçlenen / zayıflayan / henüz belli değil). Tutmayan eski tahmin anılmaz (kural 23); maddeler bugünkü durum olarak yazılır. Başlık örn. "$X TEZİNİN 5 MADDESİ BUGÜN NEREDE".
F) KALABALIĞIN GÖZDEN KAÇIRDIĞI: piyasanın konuştuğu konu yerine bizce asıl önemli olan tek nokta; neden gözden kaçtığı ve rakamlarla neden önemli olduğu. Başlık örn. "$X'TE KİMSENİN KONUŞMADIĞI KONU".
G) DEĞER ZİNCİRİ: bir olayın (bilanço, ihracat kuralı, büyük sözleşme) zincirdeki etkisi: tedarikçiler, müşteriler, rakipler, enerji/altyapı; kim kazanır kim kaybeder. Başlık örn. "BU GECEKİ RAKAMLAR ZİNCİRDE KİMİ ETKİLER".
H) 12 AYLIK ÜÇ SENARYO: kötü / baz / iyi senaryo, her birinin tetikleyicisi ve izlenecek gösterge (senaryo dili, hedef fiyat yok, al/sat yok). Başlık örn. "$X İÇİN ÖNÜMÜZDEKİ 12 AYDA ÜÇ YOL".
I) YÖNETİM VE SERMAYE: yönetimin son 1-2 yıldaki kararları (geri alım, seyreltme, satın alma, capex), söyledikleriyle yaptıkları. Başlık örn. "$X YÖNETİMİ PARAYI NEREYE HARCIYOR".
J) TARİHTEN BENZER DÖNEM: bugünkü durumun geçmişteki benzer bir dönemle (döngü, aşırı yatırım, teknoloji geçişi) karşılaştırılması; benzerlik ve farklar rakamla. Başlık örn. "$X VE 20XX'TEKİ BENZER DÖNEM".
Seçim: konuya en uygun ve son 3'te olmayan çerçeve. DONGU satırına "çerçeve: B" yazılır; DURUM.md "Uzun yazı çerçeveleri: son 3 = ..." güncellenir. Ders sistemi (kural 26) çerçeveleri ayrıca ölçer (performans_veri.csv konu sütununa "[B]" öneki). Her rakam 2 kaynak (tek kaynaklı rakam yazılmaz). YASAK: al/sat tavsiyesi, "aldım/alım yapıyorum", pozisyon/ağırlık, hedef fiyat, emoji, hashtag, link, soruyla bitirme, etiketli görüş girişi ("Benim okumam:" vb.), deyim/mecaz yerine sade dil (kural 30), tutmayan eski tahmin (kural 23). "Bence" birkaç kez olabilir ama tekrar eden kalıp olmasın. Kart: editoryal ya da panel (son 3 düzen kuralı). Zaman: 21-24 ya da 12-15 dilimi (D-003). Tür UZUN-GORUS; DONGU ve performans_veri.csv'ye yazılır (ders sistemi bu türü ayrıca ölçer).

## Her şey bu sohbete (kesin kural 29, Enes 17.11: "her şeyin bu sohbete gelmesi lazım")
- 14 sabit görev bu sohbette send_later ZİNCİRİDİR (bulut cron'ları kapalı). Zincir mesajı çalışınca İLK İŞ `python3 invest/sonraki.py <anahtar>` → verdiği zamana, verdiği adla ve AYNI mesajla send_later (list_triggers'ta aynı adlı bekleyen varsa kurma); sonra `invest/gorevler/_ORTAK.md` + `invest/gorevler/<anahtar>.md` harfiyen. `python3 invest/sonraki.py hepsi` bütün zincirlerin sıradaki zamanını verir.
- Otomatik tur, hazırlık/yayın/analiz görevleri de bu sohbette send_later; Enes'e giden her şey SendUserMessage / SendUserFile.

## 17. Sistem tutarlılığı (kesin kural 36)
SİSTEM DENETİMİ VE TUTARLILIK (kesin kural 36, Enes 17.11 21:46: "tüm sistemi araştır, çok detaylı düşün, tamamen geliştir"). Denetimde bulunan çelişki ve boşlukların çözümü (hiçbir kural kaldırılmadı; çelişkide en yeni tarihli kural geçerli ilkesi uygulandı):
a) TUR SIKLIĞI ve GÜNLÜK ADET: otomatik tur zinciri 20-40 dk aralıkla çalışmaya devam eder (16.11 kuralı), ama TWEET ATMA kararı DERSLER D-002/D-003'e (Enes onayı 17.11 17:18, daha yeni) bağlıdır: sistem tweeti günde en çok 15 (`periyot.py kontrol tweet_gunluk`), 18-21 arası en çok 2; hedefe ulaşıldıysa ya da değerli konu yoksa tur paylaşmadan geçer ve zamanı karne/aday/uzun yazı hazırlığına kullanır. GÜNE ÖZEL İSTİSNA: Enes'in o güne verdiği adet kuralı (ör. 17.11 15:23 "01:00'e kadar 10 tweet") geçerliyse o gün tweet_gunluk sınırı yerine o kural uygulanır (Enes talimatı > onaylı ders). Enes'in istediği tweetler ve bilanço/veri yayınları her zaman atılır (sayaca yazılır, sınıra takılmaz). tur_basi.sh "BUGUN SISTEM TWEETI" satırı bunu gösterir; kayit.py her tweette `tweet_gunluk` sayacını otomatik artırır.
b) GÜNE ÖZEL KURALLAR ve SÜRESİ: DURUM.md'deki "BUGÜNLÜK KURAL" bloğu yalnız başlığındaki tarih için geçerlidir; kayit.py başka günde sayacı düşürmez; sabah kontrolü (09:00) önceki güne ait blokları DURUM.md'den siler ve DONGU'ya "bugünlük kural süresi doldu" yazar.
c) SKILL ile KOPYA: hesaptaki skill'ler Enes kartları kaydettikçe güncellenir; kaydedilmemiş bir öneri olabilir. Bu yüzden skill ile invest/skills/ kopyası ya da DEVIR_TAM kesin kuralları çelişirse KOPYA ve en yeni kesin kural geçerlidir. Her görev skill'i yükledikten sonra çelişki şüphesinde ilgili kopya bölümünü grep ile okur.
d) GÖREV ÇAKIŞMASI (tek oturum sırayla çalışır): bilanço/veri YAYIN görevi ile ağır görevler (teknik analiz, uzun yazı, karne) çakışırsa yayın önceliklidir. Bir YAYIN görevi 60 dk içinde başlayacaksa ağır görev zaman kutusuna girer: yayından en az 15 dk önce bitecek şekilde kısaltılır (teknik analizde portföy 4s tek görüntü + KARAR satırları, adaylar 2'ye iner, rotasyon kısalır; atlanan kısım bir sonraki çalışmaya not edilir). Kapanış gibi kısa görevler yayından önce sıraya girerse 10 dk içinde biter.
e) KART DÜZENLERİ (O-007 eki): isi ve siralama 17.11 21:55'te düzeltildi (siralama negatif değerleri sıfır ekseniyle çizer; isi logoya çarpan ticker yazısını gizler, rakamı kalan yüksekliğe sığdırır; LOGO_BUYUT 1.8 korunur). Yeni kart düzeni kullanmadan önce Read ile tek bakış zorunlu kalır.
f) ÖLÇÜM FARKI: ta2.py ile TradingView arasında %2'den büyük fark olursa (ör. 17.11 DOCN 4s Supertrend ta2 91,4 SAT / TV 73,30 AL) TradingView esas; fark DONGU'ya "TA-FARK" etiketiyle yazılır, Pazar raporu farkların sık olduğu göstergeyi inceler.
g) DENETİM DÖNGÜSÜ: her Pazar performans raporundan sonra kısa sistem denetimi: (1) bütün zincirler bekliyor mu (sonraki.py hepsi vs list_triggers), (2) DURUM.md 100 satırı aştı mı (eski bölümler arsiv/'e), (3) HATA_GUNLUGU ve TA-FARK satırlarından tekrar eden hata var mı (varsa O-xxx operasyon dersi), (4) skill kopyası ile DEVIR_TAM kesin kurallar listesi aynı numaraya kadar mı. Sonuç Enes'e 3-5 madde.

## 18. Teknik analiz yok (kesin kural 37)
TEKNİK ANALİZ KALDIRILDI, TEMEL ANALİZE YOĞUNLAŞ (kesin kural 37, Enes 17.11 22:17: "teknik analize bakmıyoruz bir daha, onunla alakalı her şeyi kaldır, onun yerine temel analize daha da yoğunlaş").
- Kaldırılan: 18:00 ve 23:30 teknik kontrol zincirleri (devre dışı), TradingView ve ekran görüntüleri (kural 27), teknik tweet taslakları, gösterge rotasyonu, çizimler (kural 31), ta_ek ve seviye karnesi (kural 33), KARAR'ın teknik ayağı (kural 35), key levels tweetindeki destek/direnç seviyeleri, turlardaki ta2 portföy taraması, TA-FARK (36f). ta2.py, ta_ek.py, seviye_takip.csv repoda arşiv olarak durur, KULLANILMAZ. Kural 12, 27, 31, 33 ve 30/35/36'nın teknik kısımları geçersiz.
- (18:00 zamanlanmış görev kural 44 ile kaldırıldı; aşağıdaki içerik turlarda/istenince:) haber/8-K/Form 4/analist revizyonu taraması, günde en az 2 karne, tez kartı kontrolü (tez_kartlari.md), değerleme bölgeleri (kendi 3 yıllık bandı + akran + ters DCF; ucuz/adil/pahalı fiyat aralığı), temel KARAR tablosu, her gün 2-3 yeni aday tam karneyle, adayların en zayıf 2 portföy hissesiyle kıyası, özet tablo. Ben olsam notları değerleme bölgesi ve tez durumuna dayanır, grafik seviyesine değil.
- Key levels 10:30 görevi: seviye yok; "günün başlıkları" tweeti (takvim, vadeliler yönü, bilanço/veri beklentileri, kural 25 yorum) + takvim güncelleme + hazırlık/yayın görevleri.
- Turlarda tweetten sonra portföy hisselerinde haber taraması (ta2 yerine).
- Tweetlerde grafik/teknik görüş yok; görüş temel veriye dayanır.

## Enes'in teknik analizinden tweet (kesin kural 38)
ENES'İN TEKNİK ANALİZİNDEN TWEET (kesin kural 38, Enes 17.11 22:30: "artık teknik analizi ben sana atacağım, sen de tweet yazım kurallarına bakıp sade dilde, mecaz kullanmadan yazacaksın ve bana tweeti yollayacaksın").
- Enes teknik analizini (metin, sesli not ya da grafik görüntüsü) atınca: Claude kendi teknik analizini YAPMAZ, gösterge/seviye EKLEMEZ, Enes'in seviye ve görüşlerini değiştirmez; yalnız onları tweet diline çevirir.
- Yazım kuralları aynen: arkadaşına anlatır gibi sade cümle; DEYİM/MECAZ YOK ("hikâye değişir/biter", "resim bozulur", "asıl sınav", "kapı açılır", "nefes alıyor", "ters köşe" vb. yerine düz ve ölçülebilir cümle: "69'un altında günlük kapanış gelirse düşüş devam edebilir"); terimler sade (FVG = boşluk, order block = alıcıların daha önce toplandığı bölge, Supertrend = trend göstergesi); etiketli giriş ve paragraf başında "X şu:" yok; emoji, hashtag, mention, link yok; soruyla bitmez; okura emir kipi ve al/sat tavsiyesi yok ("ben şuradan eklerim" Enes'in kendi dili olarak kalabilir, "alın" yok); "aldım", portföy, tutar, ağırlık yok; Anthropic adı geçmez.
- Grafikte okunamayan değer uydurulmaz; eksik ya da çelişkili bir şey varsa tweet yine yazılır, altına Enes'e tek cümle not.
- Çıktı: Enes'e SendUserMessage ile kopyalanmaya hazır tweet metni (gerekirse 1 kısa alternatif). Claude bu tweeti PAYLAŞMAZ, Buffer'a göndermez; Enes kendisi atar. DONGU'ya "- SS:DD ENES-TA-TASLAK: <ticker>" satırı.

## Opsiyon beklenen hareket güvencesi (kesin kural 39)
OPSİYON BEKLENEN HAREKET GÜVENCESİ (kural 22n eki, Enes 17.11 23:47: "opsiyon piyasası tahminleri vardı, Nvidia için paylaştın mı, paylaşmadıysan neden, sistemdeki sıkıntıyı çöz").
- Sorun: 22n kuralı 14:35'te geldi, NVDA önizlemesi 12:22'de çıkmıştı; opsiyon verisi ancak 21:07 bağlam tweetinde girdi. Kural "önizlemeye ekle" diyordu ama önizleme zaten çıktıysa ne olacağı ve kontrol eden bir adım yoktu; ertesi gün kıyas görevi de yalnız yayın görevinin içinde kurulacaktı (yayın aksarsa kaybolur).
- Çözüm: (a) Takvimdeki her bilanço (portföy, ilgi listesi, büyük isimler, piyasayı oynatan TGT/WMT/HD vb.) için açıklamadan ÖNCE en az bir tweette opsiyonların fiyatladığı hareket (±% ve mümkünse dolar karşılığı, 2 kaynak) yer alır: önizleme varsa onda; önizleme önceden çıktıysa ya da yoksa günün başlıkları (10:30) / bağlam tweeti / ayrı kısa tweette. Atılınca DONGU'ya "- OPSIYON: <T> ±%X (kaynaklar)" satırı. (b) `tur_basi.sh` bugün ve yarın bilançosu olup DONGU'da OPSIYON satırı olmayanları "EKSİK OPSİYON" diye yazar; ilk uygun tur onu tamamlar. (c) Hazırlık görevi (T-60) OPSIYON satırını kontrol eder; yoksa veriyi bulur, Enes'e yazar ve yayından önce kalan tur/tweet ile atılmasını sağlar. (d) Ertesi gün "Beklenen hareket: <T>" kıyas görevi HAZIRLIK görevinde kurulur (yayın görevine bırakılmaz); kıyasta yalnız gerçek hareket ile opsiyon fiyatlaması karşılaştırılır (kural 23: kendi tutmayan tahminlerimiz anılmaz).

## Bilanço görüşmesi tweetleri (kesin kural 40)
BİLANÇO GÖRÜŞMESİ (KAZANÇ ÇAĞRISI) TWEETLERİ (kesin kural 40, Enes 18.11 00:31: "bilanço açılış öncesi açıklandıysa aynı gün, kapanışta açıklandıysa bir sonraki gün bilançonun kazanç çağrılarını dinleyeceksin ya da transkriptine ulaşacaksın ve onunla alakalı önemli yerleri tweet atacaksın; birkaç önemli yer varsa hepsini ayrı ayrı tweetlere böl, tek tweete hepsini atma").
- Kapsam: bilanço döngüsündeki bütün şirketler (portföy, ilgi listesi, büyük yapay zekâ/yarı iletken/bulut/uzay/teknoloji, piyasayı oynatan perakende/banka vb.).
- Zaman: açılış öncesi açıklanan bilançoda AYNI GÜN (görüşme bitip transkript çıkınca, genelde görüşmeden 1-3 saat sonra); kapanış sonrası açıklananda ERTESİ GÜN (sabah 11:00-12:30 arası, transkript hazır olur).
- Kaynak: transkript (şirket IR webcast/transkript, Motley Fool, Seeking Alpha, Investing, Yahoo, Quartr) + en az 1 haber (Reuters, CNBC, Bloomberg, Barron's). Her rakam ve iddia 2 kaynak; tek kaynaktaki söz tweete girmez, Enes'e not.
- İçerik: görüşmenin rakam tweetinde OLMAYAN önemli yerleri: rehberin dayanağı, talep/sipariş/backlog yorumu, marj açıklaması, yeni ürün/geçiş takvimi, müşteri yoğunlaşması, Çin/ihracat, sermaye harcaması ve geri alım, yönetim değişikliği, analist sorularında öne çıkan konu. Her önemli konu AYRI TWEET (2-4 tweet; tek konu varsa tek tweet). Her tweet: ne dendi (yönetimin sözünü kendi cümlemizle aktar; doğrudan alıntı en çok 1 kısa ifade, 15 kelimeden az) + ne demek + etkisi + net düşüncemiz (kural 25). Etiketli giriş, "X şu:", deyim yok.
- Sıra ve aralık: en önemli konu ilk; tweetler arasında 20-30 dk (send_later zinciri, aynı görev adı + sıra no). Bu tweetler Enes isteğidir, günlük tweet sınırına takılmaz.
- NETLEŞTİRME (Enes 18.11 01:05): "ertesi gün" = TSİ ile bilançonun açıklandığı gecenin SABAHI. Ör. Nvidia 00:10-00:20 TSİ açıkladı, görüşme 01:00 → görüşme tweetleri aynı sabah (09:30-12:00 arası; transkript hazır olunca). Açılış öncesi bilançoda görüşme tweetleri aynı gün, görüşmeden sonra.
- Kurulum: bilançonun YAYIN görevi (rakam tweetinden sonra) ya da 10:30 günün başlıkları görevi "Çağrı: <T>" send_later görevini kurar (aynı ad varsa kurma). DONGU'ya her tweet için "- CAGRI: <T> <konu>"; `tur_basi.sh` dün/bugün bilançosu olup CAGRI satırı olmayanları "EKSİK CAGRI" diye yazar.

## Bilanço detay tweetleri (kesin kural 41)
BİLANÇO DETAY TWEETLERİ (kesin kural 41, Enes 18.11 00:57: "insanlar bilançolardan sonra bilançonun detaylarıyla ilgili böyle şeyler paylaşıyor, senin de benzerlerini her bilançodan sonra paylaşmanı istiyorum; en az iki, en fazla yedi, ne kadar önemli şey bulursan o kadar; illa bu örnekler gibi olmak zorunda değil, farklı şeyler bulup farklı şekillerde de yapabilirsin").
- NE: rakam tweetinin (yorumsuz) ve 15 dk sonraki analizin ÖTESİNDE, bilançonun içinden çıkan, çoğu kişinin bakmadığı somut detaylar. Kaynak belgeler: basın bülteninin tabloları, CFO yorumu (CFO commentary), 10-Q/10-K, yatırımcı sunumu slaytları, segment tabloları, nakit akış tablosu, bilanço (varlık/borç), taahhütler dipnotu, müşteri yoğunlaşması notu, rehber dipnotları.
- ÖRNEK TÜRLER (17.11 Nvidia örnekleri + daha fazlası; her bilançoda şirkete göre seç, hep aynı türleri kullanma): (1) taahhütler/sipariş defteri değişimi (Nvidia: tedarik taahhütleri 279 → 390 Mr $, toplam 366 → 518 Mr $, çoğu çok yıllık bellek alımı); (2) serbest nakit akışı ve nakit dönüşümü (çeyreklik sıçrama, analist yıllık tahmin serisi); (3) müşteri grubu/segment kırılımı ve yıllık değişim (Nvidia slaytı: büyük bulut 35,1 → 60,1; yapay zekâ bulutları, sanayi ve kurumsal 16,1 → 47,5 Mr $); (4) koşullu/riskli anlaşmalar (Nvidia: neo-bulut koşullu anlaşmaları 36 → 32 Mr $); (5) yeni ürün geçiş hızı ve yönetimin yazılı ifadesi; (6) marj köprüsü (neden düştü/arttı), faaliyet gideri rehberi; (7) alacak, stok, tedarik günleri; (8) geri alım, temettü, nakit/borç; (9) coğrafya/Çin payı; (10) en büyük müşteri payları (%10 üstü müşteriler); (11) rehberin içindeki takvim etkisi (ekstra hafta gibi); (12) önceki çeyrek rehberine göre aşım geçmişi; (13) hisse bazlı ödeme ve seyrelme; (14) şirkete özgü KPI tablosu (backlog, RPO, ARR, NRR, aynı mağaza satışı, sepet, trafik vb.).
- KAÇ TANE: en az 2, en çok 7; sayıyı önem belirler (az ama güçlü olan iyi). Her detay AYRI TWEET. Kural 40 görüşme tweetleriyle aynı konuyu tekrar etme (detaylar belgeden, görüşme tweetleri yönetimin sözlerinden).
- NASIL: her tweet kendi kartıyla (rakamı gösteren grafik: iki dönem çubuk, seri, kırılım; slayt/tablo görüntüsü KOPYALANMAZ, kendi kartımız çizilir) + kural 25 (ne demek, neden önemli, büyük resim, hisselere/zincire etkisi, net düşünce). İlk satır durdurmalı (rakam ya da tezat). Etiketli giriş, "X şu:", deyim, emoji, hashtag yok; X'teki başka hesapların tweeti kopyalanmaz/çevrilmez, kendi cümlemizle ve kendi açımızla.
- KAYNAK: şirketin kendi resmi belgesinden (bülten, CFO yorumu, 10-Q, sunum, SEC) doğrudan okunan rakam tek başına yeterli (kural 16 gibi; belge adı kartın kaynak satırında). Belgeye ulaşılamaz ve rakam yalnız ikinci elden (X görüntüsü, haber) geliyorsa en az 2 bağımsız kaynak. Enes'in ilettiği belge görüntüsü belge sayılır ama yine bir haber/ikinci platformla teyit edilir. Analist tahmini serileri (ör. Fiscal.ai FCF tahminleri) tahmin olduğu açıkça yazılarak ve 2 kaynakla.
- ZAMAN: rakam ve analiz tweetlerinden hemen sonra, belgeler ulaşılabilir olduğu anda (gece de dahil, bekleme yok).
- NETLEŞTİRME (Enes 18.11 01:05): detay tweetleri için BEKLEME YOK. Bilanço ne zaman açıklanırsa açıklansın, belgeler (bülten, CFO yorumu, sunum, 10-Q) ulaşılabilir olduğu anda analiz tweetinden sonra başlar; gece bilançolarında da 01:00-09:00 paylaşım yasağı bu tweetler için UYGULANMAZ (kural 16 gece istisnası gibi). Tweetler arası aralık serbest (kural 42). Ertesi sabaha bırakılmaz. Tweetler arası aralık serbest (kural 42); 18:00-21:00 dilimine düşen 21:00 sonrasına kayar; görüşme tweetleriyle (kural 40) sırayla ve iç içe değil.
- KURULUM: bilançonun YAYIN görevi (ya da 10:30 günün başlıkları görevi) "Detay: <T>" send_later görevini kurar (aynı ad varsa kurma); görev ilk tweeti atar, kalanları "Detay: <T> (2)" ... zinciriyle kurar ve her mesaja taslak + kaynak yazar. DONGU'ya her tweet için "- DETAY: <T> <konu>"; `tur_basi.sh` dün/bugün bilançosu olup DETAY satırı 2'den az olanları "EKSİK DETAY" diye yazar. Bu tweetler Enes isteğidir; günlük tweet sınırına takılmaz.

## Günlük adet ve son dakika (kesin kural 48, Enes 18.11 22:13)
[GÜNCEL: kural 86, Enes 25.11 18:08 — hafta içi en az 18 en çok 26, Cmt ve Paz en çok 10; aşağıdaki eski sayılar GEÇERSİZ] Pzt-Cmt günde en az 30 en çok 50 tweet; Pazar 10 tweet. Her turda ilk iş son dakika taraması: WebFetch https://www.newsquawk.com/headlines (gün içi hisse başlıkları, analist hedefleri, ön piyasa hareketleri) + WebSearch extended (portföy ve ilgi listesi isimleri). 2 kaynaklı yeni hisse haberi varsa önce o atılır (haber + yorum, kural 25). Turlar 15-25 dk arayla, her turda 1-2 tweet; zamanlı görevlerin arası boş bırakılmaz. Kural 42'deki 40 üst sınırı 50 oldu.

## Paylaşım saati ve günlük adet (kesin kural 42)
[GÜNCEL: kural 86, Enes 25.11 18:08 — hafta içi en az 18 en çok 26, Cmt ve Paz en çok 10; aşağıdaki eski sayılar GEÇERSİZ] PAYLAŞIM SAATİ VE GÜNLÜK ADET (kesin kural 42, Enes 18.11 01:13: "sabah 11'de başla artık turlara ve en geç gece 2'de bitir; pazartesi-cumartesi günde en az 30, en fazla 40 tweet atabilirsin; pazar günleri ise en fazla ... tweet").
- SAAT: tweet/tur penceresi 11:00-02:00 TSİ. Paylaşım günü 02:00'de biter (kayit.py ve bugünlük sayaçlar buna göre). 02:00-11:00 arası tweet yok; istisna yalnız saati belli bilanço/veri rakam yayınları (kural 16) ve kural 41 bilanço detayları (Enes 01:05: "beklemeden"). Sabah 09:00 kontrolü tweet atmadan çalışır; 09:05 vadeli tweeti ve 10:30 günün başlıkları 11:00'e kayar (günün başlıkları vadelileri de içerir).
- ADET: Pazartesi-Cumartesi günde EN AZ 30, EN ÇOK 40 tweet (Enes istekleri, bilanço rakam/analiz/detay/görüşme tweetleri dahil sayılır; 40'ı yalnız Enes isteği aşabilir). Pazar: alt sınır yok, üst sınır Enes rakam verene kadar 40. Bu kural D-002 (12-15) ve kural 36a'daki 15 sınırının yerine geçer; 18-21 dilimi sınırı KALDIRILDI (Enes 18.11 01:18).
- TEMPO: 15 saatlik pencerede 30-40 tweet (ortalama ~25 dk'da bir ama aralık SERBEST, aşağıya bak). Otomatik tur zinciri 11:15'te başlar; her tur en az bir tweet atar (2 kaynak ve kural 25 aynen; değerli konu yoksa menü: eğitici, karşılaştırma, bir yıl önce, 13F, uzun görüş, analist notu, içeriden alım, sektör, emtia/kripto/dolar). `tur_basi.sh` "BUGUN SISTEM TWEETI" satırı hedefi ve kalan süreye göre gereken tempoyu gösterir; 01:00'da 30'un altındaysa son saatte aralık 12-15 dk'ya iner.
- Kalite korunur: tekrar yok, aynı ticker 3 saatte bir, 2 kaynak, kural 23/25, kart son 3 düzen.
- ARALIK SERBEST (Enes 18.11 01:15: "tweet aralarında kaç dakika olacağı tamamen sana kalmış, 1 dakika da olabilir 1 saat de; o kuralı kaldır, illa belli bir aralık olmasına gerek yok"): tweetler arasında SABİT BİR ARALIK YOK. Eski "son otomatik paylaşımdan 20 dk geçmediyse paylaşma", "20-40 dk", "18-28 dk", detay/görüşme serilerindeki "15-25 / 20-30 dk" aralıkları kaldırıldı. Aralığı haberin önemi ve tazeliği, günün 30-40 hedefi ve kalan süre belirler: son dakika hemen, birbirine bağlı seri tweetler arka arkaya ya da birkaç dakika arayla, sakin saatlerde daha uzun. Yalnız aynı konu/ticker tekrarı kuralları kalır; 18-21 dilimi sınırı da kaldırıldı (Enes 01:18). Bir sonraki tur zamanını her turda Claude seçer (1-60 dk; gerekirse daha uzun).
- 18-21 SINIRI KALDIRILDI (Enes 18.11 01:18): 18:00-21:00 arasında tweet sınırı YOK; D-003 ve görüşme/detay tweetlerindeki '18-21 dilimine düşen 21:00 sonrasına kayar' kuralları geçersiz.

## İş defteri ve sohbet devri (kesin kural 43)
İŞ DEFTERİ VE SOHBET DEVRİ GÜVENCESİ (kesin kural 43, Enes 18.11 01:29: "başka sohbete geçince bazı şeyler o tarafa geçmedi çünkü o sohbette hiç NVDA bilançosunu konuşmamıştık; sorunu tamamen anla ve çöz, bundan sonraki sohbet değişikliklerinde de hallolsun").
- SORUNUN KÖKÜ (18.11 tespiti): (1) devam eden işlerin durumu (ne yapıldı, ne bekliyor, ne iptal) yalnız sohbet geçmişinde ve görev mesajlarındaydı; yeni sohbet bunları göremez. (2) Elle yazılmış "bekleyen görevler" listesi eksik/yanlış kaldı. (3) Enes'in bir cümlesi fazla geniş yorumlandı ("bu bilanço için atman gereken bir şey kalmadı" = yalnız DETAY tweetleri; görüşme tweetleri de yanlışlıkla iptal edildi) ve bu yanlış karar kayda geçtiği için yeni sohbet de aynen uyguladı.
- ÇÖZÜM 1 — İŞ DEFTERİ: zamanı belli her tek seferlik iş invest/is_defteri.json'da durur (python3 invest/isler.py). Bilanço takvime girer girmez `python3 invest/isler.py bilanco <T> <YYYY-MM-DDTHH:MM> <acilis_oncesi|kapanis_sonrasi> [görüşme HH:MM]` ile 7 adım eklenir: opsiyon (39), hazırlık, yayın, analiz, detay (41), çağrı (40), beklenen hareket (22n). Veri yayınları ve Enes'in istediği zamanlı işler `isler.py ekle <ID> "<ad>" <YYYY-AA-GGTSS:DD> "<ne>" [--ticker T] [--tur tur|test|tek]` ile (KURAL 76: sıra ad → zaman; betik tarihi doğrular, ad/zaman yer değiştirmişse düzeltir, tarih yoksa reddeder). send_later kurulunca `isler.py durum <id> kuruldu --trigger <trig>`, iş bitince `durum <id> yapildi --not "saat, Buffer id"`.
- ÇÖZÜM 2 — İPTAL KURALI: Enes bir şeyi iptal ettiğinde YALNIZ açıkça söylediği kapsam iptal edilir; birden fazla işi kapsayabilecek cümlede EN DAR yorum alınır. İptal `isler.py durum <id> iptal --soz "Enes'in aynen sözü"` ile yazılır (söz olmadan iptal kaydı reddedilir). İptal edilen her iş Enes'e tek satırda adıyla söylenir; emin olunmayan kısım iptal edilmez ve "X devam ediyor" denir.
- ÇÖZÜM 3 — DEVİR: yeni sohbet (HESAP_DEVRI.md "SOHBET DEVRİ") açık işleri hafızadan değil `python3 invest/isler.py devir` çıktısından kurar; list_triggers ile karşılaştırır, eksikleri kurar; sonra Enes'e açık işleri tek tek (saat + ad) listeler. Eski sohbet "dur" denince görevlerini kapatır ama defter aynen kalır.
- ÇÖZÜM 4 — GÜNLÜK KONTROL: tur_basi.sh her turda `isler.py kontrol` çalıştırır; zamanı geçip yapılmamış iş "EKSIK IS" diye çıkar ve o tur önce onu tamamlar ya da Enes'e yazar. Sabah 09:00 kontrolü `isler.py devir` ile list_triggers'ı karşılaştırır.
- ÇÖZÜM 5 — KONUŞMADAKİ KARARLAR: Enes'in sohbette verdiği her karar (tek bilanço, tek hisse, tek gün için olanlar dahil) ilgili defter satırının "not" alanına ve DONGU'ya aynen yazılır; kalıcı kural ise DEVIR_TAM'a. "Bu sohbette konuşuldu, kayda gerek yok" diye bir şey yoktur.

## 19. 18:00 ve 23:30 analiz görevleri yok (kesin kural 44, Enes 18.11 01:51-01:54)
Yalnız iki zamanlanmış görev kaldırıldı: 18:00 temel analiz (temel1800) ve 23:30 (teknik2330). Kurulmaz, ateşlenirse kapanır. Turlarda karne, tez kartı, ben olsam notları ve diğer temel işler aynen sürer.

## 20. Detaylı analiz yazısı (kesin kural 45, Enes 18.11 07:40)
Bilanço sonrası analiz ve bir hisse üzerine her analiz/uzun görüş yazısı ÇOK DETAYLI ve ÇOK KAYNAKLI olur: 10-15 kısa paragraf, en az 6 bağımsız kaynak (en az 4 tür: şirket belgesi, görüşme, 2+ haber kuruluşu, 2+ analist kurumu, konsensüs/veri sitesi), 13 maddelik içerik sırası ve gönderim öncesi kontrol. Tam yöntem: `enes-bilanco-13f` skill'i 'Detaylı analiz yazısı' bölümü (ve DEVIR_TAM kural 45).

## KURAL 66 — Sonuç takibi (Enes 24.11 09:44)
- Olaydan önce ölçülebilir yorum içeren tweet atıldığı an `isler.py ekle TEST-<T>-<GGAA> ... --tur sonuctakip`; olay açıklanınca o yorumu sınayan analiz tweeti. Bilançoda ANALİZ tweeti testin kalemleriyle açılır (ayrı tweet değil). Ayrıntı: `invest/skills/enes-sonuc-takibi.md` (skill enes-sonuc-takibi).

## KURAL 83 GÜNÜN OLAYLARI LİSTESİ (Enes 25.11 11:11)
83 GÜNÜN OLAYLARI LİSTESİ (Enes 25.11 11:11, örnek: 'Today's Key Events (All EST)' listesi): ABD borsasının açık olduğu her gün 11:00 günün başlıkları görevinin İKİNCİ tweeti (Buffer customScheduled ~12 dk sonra). Biçim: başlık 'Bugünün önemli olayları (TSİ) • GG Ay'; altında saat sıralı satırlar 'SS:DD olay' (TSİ = ET+8 kış / ET+7 yaz; satır başında iki nokta YOK, emoji yok): ABD verileri (PCE, TÜFE, GDP, istihdam, başvurular, dayanıklı mallar, konut, ISM/PMI, tüketici güveni), Fed konuşmacıları, Fed tutanak/Bej Kitap, tahvil ihaleleri (önemliyse); ayrı blok 'Açılış öncesi bilanço' ve 'Kapanış sonrası bilanço' — yalnız kural 46/73 evrenindeki şirketler ($TICKER + ne iş yaptığı 2-4 kelime; enerji/perakende/sanayi yazılmaz; evrende yoksa blok yazılmaz). Saatler 2 kaynak (resmi takvim: BEA/BLS/Census/federalreserve.gov ya da şirket bülteni + bir takvim sitesi; Enes'in gönderdiği liste bir kaynak sayılır). Sonda TEK cümle: günün belirleyicisi ve neden (birinci tekil görüş). Tür GUNUN-OLAYLARI (kalite.py: kalıp muaf, tavan 700). Kart terminal ya da takvim (son 3 düzen kuralı). Tatil/kapalı günde atılmaz; yarım günde kapanış saati satırı eklenir.

## KURAL 84 GRAFİK DOĞRULUĞU + KART3 (Enes 25.11 11:38)
84 GRAFİK DOĞRULUĞU + KART3 (Enes 25.11 11:36-11:38: 6 örneğin hepsi beğenildi; 'grafiklerin gerçekten olduğu gibi konması lazım, mum gerekmez, çizgi olabilir ama grafik gerçekten o şekilde olmalı'): VARSAYILAN KART ARTIK `kart3.py` (tek koyu tema, tek vurgu, sonuç bandı; düzenler: cizgi_olay, esleme, siralama, isi, bilanco, goreli). kart2 yalnız kart3'te karşılığı olmayan özel durumda. Grafik kuralları: (1) veri yalnız ham kaynaktan (Yahoo chart uç noktası günlük kapanış, şirket bülteni, resmi kurum); yumuşatma, ara değer uydurma, nokta atlama, elle düzeltme YOK; (2) çizilen seri kaynakla birebir `kart3.dogrula(seri, kaynak_seri)`; (3) son nokta gerçek son kapanış, kartın alt başlığında 'son veri GG.AA.YYYY' (kart3 otomatik yazar); (4) olay işareti gerçek tarihteki noktaya (gece bilançosunda tepki günü); (5) eksen etiketleri gerçek değer, tarih ekseni gerçek tarih; çizgi grafikte y ekseni sıfırdan başlamak zorunda değil ama kırpma ile hareketi abartmak yok (seri aralığının %3-6 payı); (6) tweet metnindeki her rakam grafikteki veriyle aynı; (7) Read ile bakılır: şekil kaynaktaki grafikle (Yahoo/TradingView'daki görüntü) aynı mı. Mum grafik gerekmez, çizgi yeterli.

## KURAL 85 HİSSE-TAHVİL AYRIŞMA ÖLÇÜSÜ (Enes 25.11 18:02)
85 HİSSE-TAHVİL AYRIŞMA ÖLÇÜSÜ (Enes 25.11 18:02 geliştirme fikrini kabul etti): her tur başında `tur_basi.sh` içinden `python3 invest/ayrisma.py --sessiz` çalışır (Nasdaq 100 % değişimi vs 10 yıllık faiz bp değişimi, Yahoo canlı). SİNYAL (NDX <= −%1 ve 10Y <= −3 bp: hisse ve faiz birlikte düşüyor) -> satış faizle açıklanmıyor, o turun 1. tweet adayı büyüme/risk tweeti; TERS SİNYAL (NDX >= +%1 ve 10Y >= +5 bp) -> büyüme iyimserliği tweeti adayı. Aynı gün aynı sinyal için en çok 1 tweet (ilk görüldüğünde), sonrası yalnız belirgin değişimde. Yazım 54-F: soyut 'X'in yansıması/genel kaçış' YOK; somut: hangi hisseler, ne kadar, faiz kaç bp. Rakam tek kaynak -> 'civarı' (kural 78) ya da 2. kaynak (CNBC/Investing). Kart: haber_dosya (Nasdaq 100 + 10Y/2Y vadeli mini grafik, bugün 5 dk).

## KURAL 86 BEĞENİ + PROFESYONELLİK PAKETİ (Enes 25.11 18:05)
86 BEĞENİ + PROFESYONELLİK PAKETİ (Enes 25.11 18:05 'HEPSİ KABUL', F-012..F-019; veri 351 tweet: sistem ort. 2,3 beğeni, Enes 5,8, portföy 12,7, eğitici 5,8): (a) F-012 GÜNLÜK SAYI (Enes 25.11 18:08 düzeltme): HAFTA İÇİ EN AZ 18, EN ÇOK 26 sistem tweeti; HAFTA SONU (Cmt-Paz) EN ÇOK 10 (eski 48-B 30-50 kalktı). En az 18'e yetişmek için tur aralığı 20-35 dk, turda 1 tweet (güçlü konu varsa 2); 18'in altı ancak gün sonunda (02:00) güçlü konu kalmadıysa, DONGU'ya gerekçe. kalite.py hafta içi 26, hafta sonu 10'da durdurur. (b) F-013 ENES SESİ: sistem tweetlerinin ilk satırı Enes'in kişisel/iddialı tonunda ('Bunu 3 haftadır yazıyorum.', 'Kimse konuşmuyor ama…' değil — 54-F'ye takılmayan, birinci tekil, somut iddia); kibir/hakaret yok. (c) F-014 PORTFÖY DOSYASI günde 2: Enes'in hisselerinden (RKLB, NBIS, AVGO, MU, NVDA, HPE, CRWV, AXON…) derin tweet + kart3 dosya, öncelik 13:00 ve 20-23. (d) F-015 AKŞAM EĞİTİCİ günde 1, 20:00-23:00: 'X nedir, neden önemli, bugün nerede' (tür EGITICI, kalıp E), güncel olaya bağlı. (e) F-016 SAAT: en güçlü tweetler 13, 17, 20-23 slotlarına; 10, 15, 19 ve 00-01 slotlarına yalnız zorunlu/son dakika. (f) F-017 KISA VE TEK FİKİR: ilk satır en çok 12 kelime, metinde en çok 3 farklı rakam (5 üstü hata), en çok 3 paragraf; fazla rakam karta (kalite.py denetler; bilanço rakam/olaylar/keylevels muaf). (g) F-018 HAFTALIK KARNE Cumartesi 20:25 sabit görev `karne` (gorevler/karne.md): YALNIZ TUTAN yorumlar paylaşılır (Enes 18:06 'tutmayanları paylaşma sadece tutanlar'); tutmayanlar yalnız DONGU iç notu, isabet oranı yazılmaz; tutan 2'den azsa atılmaz. (h) F-019 GÜNCELLEME ALINTISI: 2 saatte 2.000+ gösterim ya da 15+ beğeni alan tweete 20-60 dk içinde yeni veri gelirse kendi tweetini alıntılayan kısa güncelleme (günde en çok 2; kural 80 alıntı sayısına dahil değil); Buffer'da alıntı mümkün değilse metinde 'Saat SS:DD tweetine güncelleme:' ile başlar. Ölçüm: 2 hafta, performans_veri.csv beğeni/gösterim ortalaması 2,3'ten yukarı.

## KURAL 98 (Enes 27.11 17:39 'hepsini yeteneklere ekle') — hacim, taslak, biçim
Veri 13-26.11: Enes'in elle attıkları medyan 522, sistem 341 (her saat diliminde); sistem hacmi düşünce medyan 420+'ya çıktı. X kodunda zamanlanmış/yapay zekâ yazımı gönderiye ceza yok; fark hacim (yazar çeşitliliği cezası), kalıp görünüm ve yanıt farkından.
- (a) SİSTEM TWEETİ hafta içi günde 15-20, Cumartesi/Pazar en çok 8 (kural 86'nın 18-26'sının yerine). Yalnız GÜÇLÜ konu: konu_puan ≥75, son dakika, bilanço ya da 2 kaynaklı yeni haber. Zayıf konuda tur TWEETSİZ kapanır, DONGU'ya gerekçe. Sabit veri zincirleri bu sayıya dahil; verisi zayıf haftada atlanır. tur_basi.sh hedefi '15-20' gösterir, 20'de 'UST SINIR DOLDU'.
- (b) ENES-TASLAK hafta içi 6 (11-13, 13-15, 15-17, 17-19, 19-21, 21-24 dilimlerinde birer), Cumartesi 3, Pazar 2. Her biri 1-3 kısa cümle, 'ben' dili, tartışma açan net hüküm, en çok 1 rakam, kart yok. Altına 'Atarsan ilk 1 saatte gelen yanıtlara cevap ver.'. Sayaç 'ENES-TASLAK n/6'.
- (c) BİÇİM ROTASYONU her gün: sistem tweetlerinin en az 3'ü KARTSIZ tek-iki cümle (görselsiz, yalnız metin; Buffer'a asset gönderme), en az 2'si TARTIŞMA AÇAN GÖRÜŞ (karşı görüşü davet eden net iddia; Enes kuralı gereği SORU İŞARETİYLE BİTMEZ), kalanı kartlı analiz. Art arda iki tweet aynı biçimde olmaz. DONGU satırına 'biçim: kartsız | görüş | kartlı' yazılır.
- Ölçüm 04.12: sistem medyanı ≥450 hedef; tutmazsa hacim 12-15'e iner (Enes'e bildir).

## KURAL 99 (27.11): tur akışı
Tur talimatı `invest/gorevler/tur.md` (sabit), sayaçlar `python3 invest/gun_ozet.py`, yayın kapısı `bash invest/yayin_kontrol.sh <TUR> <KALIP> < metin` ('GEÇTİ' olmadan Buffer yok). Sonraki tur send_later mesajı tur.md'deki KISA ŞABLON.


## KURAL 100-101 (Enes 27.11 19:37 'hepsini yap, yeteneklere ekle')
- 100: Buffer create_post/edit_post öncesi hook (buffer_kapi.py) yalnız yayin_kontrol.sh GEÇTİ almış metni geçirir; GEÇTİ sonrası metin değişirse kontrol yeniden. Göndermeden önce Enes gözüyle son okuma: (1) Enes bunu böyle der mi, (2) yapay zekâ kokan cümle var mı, (3) her rakamın 2 kaynağı DONGU'da mı.
- 101: yazmadan önce `python3 invest/ses_ornek.py` (Enes'in kendi en çok okunan tweetlerinden 3 örnek + ses özellikleri; kısa, konuşur gibi, süssüz hüküm). Kural dizini sadeleşti: KURAL_DIZINI.md 52 satır, tek geçerli rakamlar; eskisi KURAL_DIZINI_ARSIV_2711.md. Pazar perfogren SES_ORNEKLERI.md'yi yeniler.


## KURAL 102 (Enes 27.11 23:34: "artık her tweet benim sesimle yazılacak"): İSTİSNASIZ HER TWEET (tur, sabit veri görevi, bilanço, sonuç takibi, alıntı, eğitici, tarihsel) Enes'in sesiyle yazılır. Yazmadan önce `python3 invest/ses_ornek.py`; yayından önce yayin_kontrol.sh içindeki `ses_kontrol.py` (28 kelimeyi aşan cümle, ortalama 18 kelime üstü, rapor dili = DUR). Ses: kısa, konuşur gibi, birinci tekil, süssüz hüküm, görüşünü birinci tekil söyler ("bence ...", "ben ... tarafındayım"); kişisel işlem/pozisyon cümlesi Enes'e sorulmadan YOK (kural 154). Kural 60/89 (profesyonel, fon yöneticisi) İÇERİK derinliği içindir; KELİME seçiminde Enes sesi önce gelir, çelişirse Enes sesi kazanır.


## KURAL 106 — X NABZI (Enes 28.11 11:08 'ücretsiz halini yap')
X'i hesapsız ve ücretsiz izlemek için WebSearch aracını allowed_domains ["x.com","twitter.com"] ile kullan: arama motorunun dizinlediği herkese açık tweetler (metin, yazar, görüntülenme, yanıtlar) gelir. X'e giriş, x.com WebFetch, otomasyon YOK (Enes'in hesabına sıfır risk). Tur başına en çok 2 arama; takip listesi ve kurallar invest/X_NABIZ.md. Tweet içeriği kaynak değildir, rakam yine 2 bağımsız kaynak; başkasının cümlesi kopyalanmaz.

## KURAL 107 — ENES'İN FAVORİ 4 HESABI (Enes 28.11 11:13 "piyasa fikirlerini çok beğeniyorum, bunlara bak")
Her tur X NABZI'nın 2 aramasından EN AZ 1'i bu 4 hesaptan biri olur (sırayla döner: Shay → Serenity → Venu → Akdağ). Arama: `<hesap adı> <gündem hissesi/tema>` ya da yalnız hesap adı, allowed_domains x.com/twitter.com. Son 3 günden eski tweet alınmaz.

| Hesap | Kim | Neye bakılır | Bizim kullanım |
|---|---|---|---|
| Shay Boloor @StockSavvyShay | Futurum Equities baş piyasa stratejisti, ~466 bin takipçi, büyüme portföyü (YZ altyapı, uzay, drone, fiziksel YZ, YZ enerji) | Gözden kaçan metrik ("piyasa ağaca bakıp ormanı kaçırıyor": NBIS MW başına sözleşme fiyatı, ön ödemeli capex), banka tahminini tek cümlede yorumlama (GS HBM 2026 ~60 mlr $ → 2027 200 mlr $), "%70+ düşenler" listeleri, enerji darboğazı isim listeleri | Açı ve liste formatı. Rakam GS/şirket kaynağından teyit edilir |
| Serenity @aleabitoreddit | YZ/yarı iletken tedarik zinciri analisti (eski RISC-V, YZ araştırmacı), ~808 bin takipçi, "bilinmeyen darboğaz" avcısı | Tedarik zinciri eşleme (CPO lazer: SIVE, LITE, COHR, AAOI, Sumitomo), hiperskaler LTA'ları, düşük çarpanlı hızlı büyüyen küçük şirketler, iddia/yalanlama takibi (SoftBank türbin) | Darboğaz teması ve aday hisse fikri → aday hisseler önce enes-portfoy-analiz puanlamasından geçer. Marjlı/yüksek beta oynar (Ekim'de -%49 düşüş paylaştı): getiri iddiaları ve küçük şirket heyecanı TEYİTSİZ alınmaz |
| Venu @Venu_7_ | Pozisyon trader, temel + teknik, yalnız hisse (opsiyon yok), ~51 bin takipçi | Stage 2 trend, kupa/düşen kama/üçgen formasyonu, 50 günlük SMA testi, Power Earnings Gap (bilanço boşluğu) mumu, kâr realizasyonu notları, tema listeleri (10 yarı iletken) | Teknik açı: formasyon adını kendi grafiğimizle (teknik_pro/formasyon.py) doğrularız. PEG fikri bilanço sonrası tweetlerde "boşluk kapanmadıysa güç" açısı olur |
| Duhan Samet Akdağ @DSAkdag | NCM Investment araştırma, SPK Düzey 3 + Türev lisansı, CFA adayı; Türkçe | Opsiyon yapısı (0DTE payı, iron condor'un endeksi dar bantta tutması), M&A sinyal sırası (8-K → fairness opinion → 13D), Sharpe/risk ayarlı getiri | Türkçe pro dil örneği (rakip/benchmark). Opsiyon/akış açıklayıcı tweetleri (kural 86-d eğitici) için konu kaynağı |

Kurallar (106'nın üstüne):
- Fikir alınır, cümle alınmaz. Onların tweetini çeviri gibi yazmak YASAK. Aynı konuyu kendi verimiz + Enes sesiyle (kural 102) yazarız; açı aynıysa farklı bir rakam ya da karşı görüş ekleriz.
- İsim anılmaz (rakip hesabı büyütmeyiz), tek istisna: Enes'in kendisinin alıntı tweet istemesi.
- Onların "aldım/ekledim" pozisyonu bizim için sinyal değil, konu adayıdır. Enes'e "ben olsam" notunda geçerse: "Serenity X'i darboğaz diye anlatıyor, bizim puan: N/50" biçiminde, kaynaklı.
- Yüksek görüntülenmeli tweetleri (ör. 100 bin+) konu_puan'a +10; DONGU'ya `xnabiz: <hesap> <görüntülenme> <konu>`.
- Her Pazar (perfogren) bu 4 hesabın haftanın en çok görüntülenen 1'er tweetine bakılır: hangi FORMAT tuttu (liste, tek metrik, grafik, karşı görüş) → DERSLER.md'ye 1 satır.

## KURAL 108 — GÜNÜN TEKNİK ANALİZ TWEETLERİ → BİZİM ÇİZİM (Enes 28.11 11:20)
Ne: Takip hesaplarının AYNI GÜN attığı teknik analiz tweetlerini bul, kendi teknik analizimizle karşılaştır, en beğendiğin tweetin ÇİZİM TARZINA benzer (birebir aynı DEĞİL) kendi grafiğimizi çiz, o tarzdaki fikirle görselli tweet at (sistem atar, Buffer).
Hesaplar (TA): J_TradezZ, Jake__Wujastyk, TrendSpider, spluscollective (First Fellow), Venu_7_ + kural 107'nin 4 hesabı (Shay, Serenity, Akdağ teknik paylaşırsa).
Ne zaman: günde 1 kez. Hafta içi ilk uygun tur ≥ 23:00 TSİ (ABD seansı içinde atılan grafikler dizinlenmiş olur), Cmt/Paz 19:00 sonrası ilk tur (haftalık grafikler). DONGU'da o gün 'TA-STIL' varsa tekrar yok.
Adımlar:
1. ARA (en çok 4 WebSearch, allowed_domains ["x.com","twitter.com"]): `<hesap> chart` / `<hesap> $<ticker> breakout|trendline|weekly`. YALNIZ BUGÜNÜN tarihli tweeti (ET tarihi = bugün ya da TSİ bugün). Tarihi görünmeyen ya da dünkü tweet ALINMAZ. Bulunamazsa o gün 108 atlanır, DONGU'ya 'TA-STIL yok: aynı gün tweet bulunamadı'.
2. SEÇ: adaylar arasından en beğendiğini seç: net çizim (trend çizgisi, bölge, osilatör kırılımı, formasyon), çok izlenen, bizim kitleye uygun hisse (YZ/çip/büyük teknoloji, Enes portföyü önce). Seçim gerekçesi DONGU'ya: 'TA-STIL: <hesap> $<ticker> <görüntülenme> <çizim öğeleri>'.
3. KENDİ ANALİZİMİZ (zorunlu, enes-teknik-smc): `teknik_pro`, `teknik_ek derin`, `dip_tepe`, gerekirse `formasyon.py`. Tüm zaman dilimleri. Onların tezi ile bizimki karşılaştırılır: AYNI mı, KISMEN mi, TERS mi. Seviyeleri kendi verimizden hesaplarız; onların rakamını kopyalamayız.
4. ÇİZ: `python3 invest/stil_cizim.py <T> --tf <1wk|1d|4h> --trend asagi|yukari --ma .. --bolge a-b --osc cci|rsi --halka --seviye .. --baslik "..."` . Beğenilen tweetteki ÖĞE TÜRLERİNİ seç (ör. düşen trend + 200 HO + mor destek bölgesi + CCI trend kırılımı + halka) ama: kendi pivotlarımız, kendi renk/yazı (kart4 paleti), kendi markamız, en az 1 farklılık (zaman dilimi, ek seviye ya da farklı osilatör). Görsel yayinla_gorsel denetiminden geçer; Read ile bakılır, çakışma/kesik yazı varsa düzeltilir.
5. TWEET (Enes sesi, kural 102 + 54-H): o tarzdaki fikir kendi cümlemizle. Kalıp: ilk satır gördüğümüz şey (ör. 'Tesla haftalıkta 1 yıllık düşen trendi zorluyor.'), sonra 2-3 kısa satır: hangi çizgi, hangi seviye, osilatör ne diyor; bizim analiz farklıysa açıkça 'ama ben X'e bakıyorum' der; kapanış: 'Haftalık kapanış Y üstünde gelirse kırılım onaylanır, Z altı bozar.' Al/sat tavsiyesi, emoji, hashtag, link, soru YOK. Hesap adı anılmaz, onların cümlesi çevrilmez.
6. KAPI + KAYIT: `bash yayin_kontrol.sh TEKNIK <kalip>` GEÇTİ → Buffer (kart = stil çizim), `kayit.py --tur TEKNIK --duzen stil_cizim`, teknik_ek gunluk ekle (seviyeler), ertesi gün kural 66 takibi (yalnız tutan seviye anılır).
Kural ilişkisi: Enes'in kendi 'ben olsam' teknik tweetleri (TradingView ekran görüntüsü, Enes atar) AYNEN devam eder; 108 ayrı bir format: sistem atar, görsel kendi çizimimiz (Enes 28.11 açık talimatı).
Not: Enes'in 28.11'de örnek attığı TSLA haftalık (düşen trend + 40H HO + 275-295 mor bölge + CCI trend kırılımı + turuncu halka) bu formatın referans tarzıdır; örnek: g/stil_tsla.png.

108 HASSASİYET (Enes 28.11 11:38 'milimi milimine, mumlar kayıyor, çizgi yanlış çekilmesin'):
- Veri: stil_cizim.temiz() Yahoo haftalık serideki ÇİFT SON HAFTAYI siler (Yahoo son günü ayrı 'hafta' döndürür -> mum kayması). Çizimden önce son 3 mumu günlük veriyle karşılaştır (açılış/en yüksek/en düşük/kapanış).
- Trend çizgisi: --noktalar <tarih1>,<tarih2> ile İKİ GERÇEK fitil ucundan çizilir; araç 'gövde ihlali' sayar, 0 olmalı. Başkasının çizgisi gövdeleri kesiyorsa onu çizmeyiz, doğru çizgiyi çizip farkı tweette söyleriz (28.11 TSLA: Mayıs çizgisi Kasım başında kırılıp başarısız olmuştu; doğru çizgi Aralık tepesi -> 2 Kasım tepesi, 408,6).
- Osilatör çizgisi de --osc-noktalar ile gerçek tepelerden.
- Görsel Read ile açılır: son mum doğru mu, çizgi fitillere değiyor mu, etiketler mumların üstüne binmiyor mu. Hepsi tamam olmadan yayınlanmaz.
- Aynı gün tweet aramada çıkmazsa ve Enes o gün bir grafik gönderdiyse referans o grafiktir.

108 KARAR KURALI (Enes 28.11 11:43 'farklı çıkarsa onunkilerini kabul et, sen sadece beğenme olarak kontrol et'):
- Beğenilen tweetin TEZİ ve ÇİZGİSİ kabul edilir; bizim analiz farklı çıkarsa tweette karşı görüş YAZILMAZ.
- Bizim analizin işi yalnız BEĞENME süzgeci: çizim net mi, veri doğru mu (mum, kapanış, kırılım gerçekten oldu mu), kitleye uygun mu. Beğenmezsek o tweeti seçmeyiz, sıradakine geçeriz.
- Çizim: onların çizgisini aynı iki noktadan (--noktalar) çizeriz, gövde ihlali olsa bile; veri (mumlar, kapanış) yine birebir doğru olmalı.
- Tweet onların fikrini Enes sesiyle anlatır; seviyeler kendi verimizden hesaplanmış hâliyle yazılır.

54-H EK (Enes 28.11 11:46 'Bu yüzden ben bu kırılımı ciddiye alıyorum' -> 'çok yapay zeka yazmış'): 'X'i ciddiye alıyorum / ciddiye alırım / ciddiye almak gerek' ve 'Bu yüzden ben ...' kanaat kalıbı YASAK (yasak.py yakalar). Kanaat düz söylenir: '390 altına dönmedikçe kırılım geçerli', 'yön yukarı'.

## KURAL 109 — ŞİRKET ADI YERİNE $TICKER (Enes 28.11 11:49 'artık şirket isimlerini tweetlerde $TICKER şeklinde yazacaksın')
- Tweette şirket adı geçmez, $TICKER yazılır: Tesla -> $TSLA, Nvidia -> $NVDA, Marvell -> $MRVL, Micron -> $MU, Google/Alphabet -> $GOOGL.
- Türkçe ek kesme işaretiyle: $NVDA'nın, $TSLA'da, $MU'yu.
- İlk satır dahil her yerde. Endeks, emtia, kripto ve kurum (Fed, Goldman gibi halka açık olmayan bağlam) bu kuralın dışında; halka açık banka şirket olarak geçerse $GS, $JPM.
- yasak.py SIRKET_TICKER sözlüğü adı yakalar ve atmayı durdurur; yeni şirket geçince sözlüğe eklenir.
- Enes taslakları (ENES-TASLAK) ve kart başlıkları da aynı kurala uyar; kartta logo yanında $TICKER.

## KURAL 110 — GÜNLÜK ALT SINIR: TEKNİK ≥2, TEMEL ≥1 (Enes 28.11 12:00 'temelde en az 1, teknikte en az iki olsun, üst sınır yok')
- TA-STİL (kural 108): her gün EN AZ 2 tweet, üst sınır yok. Hafta içi 1. ≥19:00 TSİ (ABD seansı açıldıktan sonra dizinlenen grafikler), 2. ≥23:00; hafta sonu 1. ≥11:00, 2. ≥19:00. İkisi farklı hisse ve farklı hesaptan olur.
- TEMEL-FİKİR (kural 107: Shay Boloor, Serenity, Venu, Akdağ): her gün EN AZ 1 tweet, üst sınır yok. Fikir onların, tweet bizim verimiz + Enes sesi; isim anılmaz; rakam 2 kaynak. kayit.py --konu içine 'K107' yazılır (gun_ozet sayar).
- 22:00 TSİ'de gun_ozet 'KURAL 110 ... EKSİK' diyorsa sonraki turlar önce eksik olanı atar.
- Günlük toplam (hafta içi 15-20, hafta sonu 8) ve 35 dk aralık geçerli; 110 alt sınırları bu toplamın içinde öncelikli yer alır.
- Aynı gün tweet bulunamazsa (dizin gecikmesi) arama 2 kez daha denenir (farklı sorgu: hisse adı + 'chart', 'breakout', 'weekly'); yine yoksa DONGU'ya gerekçe yazılır, alt sınır o gün düşer.

54-H EK-2 (Enes 28.11 12:16 'kalabalık henüz inanmadı' -> 'çok AI gibi'): piyasayı/kalabalığı kişileştiren kanaat kalıpları YASAK: 'kalabalık henüz inanmadı', 'piyasa ikna olmadı', 'yatırımcılar kabullenmedi'. Düz ve ölçülebilir yaz: 'çoğu yatırımcı hâlâ korkuyor', 'korku endeksi hâlâ 25 altında' (yasak.py 54-H yakalar).

## KURAL 111 — PATLAYAN TWEET AVCISI (Enes 28.11 12:17 'takipçi sayısına göre tweeti çok patlamış hesapların o tweetini alıp benzer bir tweet atamaz mısın')
Amaç: takipçisine göre olağandışı yayılan finans tweetini bul, NEDEN yayıldığını çıkar, aynı fikri/biçimi kendi verimiz ve Enes sesiyle yaz.
- Bulma (her gün en az 1 aday, tur başına en çok 2 ek arama): X nabzı WebSearch (allowed_domains x.com/twitter.com) — sorgular: '<gündem hissesi> Görüntülenme', 'ABD borsası $TICKER', '<tema> views'. Sonuçta görünen görüntülenme ÷ hesabın takipçisi (profil sonucundan ya da X_NABIZ akran tablosundan). PATLAMA = görüntülenme ≥ 5 x takipçi VE ≥ 10 bin. Enes'in attığı ekran kayıtları/görüntüleri de kaynak (28.11 @Umitkirmizialan 27B / 3,1B takipçi).
- xcancel/nitter aynaları 28.11'de bot korumasıyla reddetti; deneme tur başına en çok 1, başarısızsa arama motoruyla devam. x.com'a giriş YOK.
- Çözümleme (DONGU'ya 1 satır 'PATLAMA: <hesap> <görüntülenme>/<takipçi> <neden>'): konu (kitlenin acısı mı, haber mi), biçim (uyarı, tartışma, liste, grafik, alıntı), ilk satır kancası, saat.
- Yazma: AYNI KONU ya da AYNI BİÇİM, cümle kopyası YOK, çeviri YOK, hesap adı anılmaz. Rakamlar 2 kaynak. Enes sesi (102), $TICKER (109), 54-H yasakları. Zamanı mümkünse orijinalin patladığı saat dilimine yakın.
- 111-Y (Enes 28.11 12:19): PATLAYAN TWEET kaynağı YALNIZ yabancı (İngilizce) finans içerik üreticileri; Türk hesaplar (Ümit Kırmızıalan vb.) yalnız akran kıyası içindir, onlardan benzer tweet üretilmez. GÜNDE EN AZ 2 K111 tweeti (üst sınır yok, günlük toplamın içinde öncelikli; gun_ozet sayar). Arama İngilizce: '$TICKER views', 'stocks chart views', '<tema> thread'; aday: X_NABIZ takip listesi (Shay Boloor, Serenity, Venu, Jake Wujastyk, TrendSpider, Kobeissi, Wall St Engine, unusual_whales, StockMKTNewz, Gary Black, Jonah Lupton...) + aramada görüntülenmesi takipçisinin ≥5 katı olan herhangi bir yabancı hesap. Uyarlama: birebir çeviri YOK; konu/biçim/kanca alınır, rakamlar 2 kaynaktan doğrulanır, Türk okura bağlam eklenir.
- Sayılır: günlük toplamın içinde, tür PATLAMA-BENZER; kayit.py --konu içine 'K111'. 48 saat sonra görüntülenmesi bizim ortancamızla karşılaştırılır -> DERSLER.md 1 satır (hangi biçim bizde de tuttu).

## KURAL 112 — GÜNLÜK 20-40 (Enes 28.11 12:20 'günlük tweet sayılarını 20-40 arası yap')
Her gün (hafta sonu dahil) sistem tweeti EN AZ 20, EN ÇOK 40 (kural 98'in 15-20 / hafta sonu 8 sayıları geçersiz). Aralık en az 20 dk (35 dk kuralı yerine), tur 20-30 dk arayla, turda 1-2 tweet. Konu eşiği konu_puan ≥60; K107/K108/K111 her zaman yeterli. Alt sınıra yetişmek için tur boş geçmez: haber zayıfsa açıklayıcı, eğitici, tarihsel istatistik ya da veri tweeti. Kalite kapısı (yayin_kontrol.sh) aynen.

54-H EK-3 (Enes 28.11 13:03 'Yönü Pazartesi'nin tam seansı ve Salı gecesi $MRVL bilançosu belirler' -> 'çok AI ibaresi'): 'Yönü X belirler / belirleyecek', 'son sözü X söyleyecek', 'belirleyici olacak şey' gibi kehanet/sunucu kapanışları YASAK. Düz ve kişisel yaz: 'Salı gecesi $MRVL bilançosuna bakacağım', 'Pazartesi 26.000 üstünde kalırsa dip geride'. yasak.py 54-H yakalar.

## KURAL 113 — ENES SESİ + ÇOK ÜST DÜZEY BORSACI (Enes 28.11 19:26: "artık daha çok benim dilimde benim sesimle ama çok daha profesyonel bir borsacı gibi yazılmasını istiyorum, çok çok prof")
Kural 102 (Enes sesi) ile kural 60/89 (profesyonel ton) arasındaki denge DEĞİŞTİ: ikisi birlikte, en üst seviyede. Ses Enes (birinci tekil, kısa, konuşur gibi, süssüz); İÇERİK ve KELİME hazinesi masada işlem yapan kıdemli bir borsacı.
Her tweette:
1. NET HÜKÜM + SEVİYE: "beğendim/beğenmedim", "ben buradan eklerim / burada beklerim" + somut rakam (fiyat, çarpan, eşik). Belirsiz "olabilir, sanırım, galiba, gibi görünüyor" YOK; "bence" en çok 1 kez.
2. BORSACI TERİMLERİ doğal ve doğru: konsensüs, rehber (guidance), çarpan / ileri F/K, marj, nakit akışı, pozisyonlanma, katalizör, risk/ödül, destek/direnç, kapanış teyidi, hacim, revizyon, satış baskısı, kâr realizasyonu, sipariş görünürlüğü. Tweet başına 2-3 terim (kalite.py sınırı 3), her biri yerinde; terimi açıklamak açıklayıcı tweetin işi.
3. EN AZ BİR "MASA" DETAYI: piyasanın neyi fiyatladığı / beklentiden fark / pozisyonlanma / tetikleyici tarih / geçersiz kılan seviye (kural 89 öğelerinden en az biri; uyarı değil hedef).
4. Kısa: ilk satır ≤12 kelime iddia; toplam 3 paragrafı geçmez; cümle ortalaması ≤18 kelime (ses_kontrol).
5. YASAK kalır: vecize/mecaz kapanış, 54-F/G/H kalıpları, "X değil Y" süsü, al/sat tavsiyesi, soru, emoji, hashtag.
Örnek (önce -> sonra):
- "Bence bu düşüş fırsat olabilir." -> "$MU zirveden %48 aşağıda, 12 kat kârla işlem görüyor. Ben 600 altını kademeli alım bölgesi sayıyorum, 560 kapanışı tezi bozar."
- "Hisse güzel yükseldi." -> "$NVDA haftayı güçlü kapattı ama hacim ortalamanın altında. Kapanış teyidi 160 üstü, gelmezse bu bir tepki yükselişi."
Taslaklar (kural 69) ve "Ne anlama geliyor?" açıklamaları da aynı seviyede yazılır; Enes'e mesajlar Türkçe.

## KURAL 113-B — KURUMSAL MASA SEVİYESİ (Enes 28.11 19:29 'daha da prof istiyorum')
113'ün üstüne, kalite.py ZORUNLU denetler (HATA, uyarı değil):
- Her tweette EN AZ 3 borsacı öğesi: konsensüs/beklenti, rehber, çarpan/F/K, marj, nakit akışı, pozisyonlanma, katalizör, risk/ödül-asimetri, destek/direnç, kapanış teyidi, hacim, revizyon, realizasyon, sipariş, fiyatlama, prim/iskonto, baz puan, yıllık/çeyreklik bazda, oynaklık, akış, değerleme, eşik/seviye, trend, genişlik, geri alım, kredi.
- Tereddüt dili YASAK: olabilir, sanırım, galiba, gibi görünüyor, belki, muhtemelen, düşünüyorum. "bence" en çok 1.
- Somut rakam/seviye zorunlu.
Yazım düzeyi: kurumsal araştırma notunun tek paragraflık özeti gibi. Sıra: (1) olgu + rakam, (2) piyasanın fiyatladığı / beklentiden fark, (3) benim pozisyonum ve seviyem, (4) tezi bozan eşik. Ses yine Enes: birinci tekil, kısa cümle, süssüz.
Örnek: "$NVDA 12,5 kat ileri F/K ile S&P 500'e %32 iskontolu. Konsensüs kâr tahminini düşürmedi, yani çarpan daralması tamamen fiyattan geldi. Ben 145 desteğini pozisyon artırma bölgesi görüyorum; tahmin revizyonu aşağı dönerse tez bozulur."

## KURAL 113-C — HEDGE FON MASASI (Enes 28.11 19:30 'daha da prof istiyorum, yetmez')
113-B'nin üstüne kalite.py ZORUNLU (HATA):
- EN AZ 4 borsacı öğesi (3 değil).
- Her tweette İKİ ÇAPA birden: (a) değerleme/beklenti çapası: çarpan, konsensüs, revizyon, iskonto/prim, marj, piyasanın fiyatladığı; (b) risk/eşik çapası: tezi bozan seviye, kapanış teyidi, destek/direnç, asimetri.
Yazım düzeyi: hedge fon portföy yöneticisinin sabah notu. Ne oldu (rakam) → piyasa neyi fiyatlıyor, konsensüsten fark → benim pozisyonum ve asimetri → tezi bozan eşik. Kelimeler: asimetri, risk/ödül, pozisyon artırma/azaltma, kısa pozisyon kapatma, çarpan genişlemesi/daralması, kâr tahmini revizyonu, akış, teyit kapanışı. Ses yine Enes: birinci tekil, kısa cümle, süssüz; terim yığını yok, her terim bir rakama bağlı.
Örnek: "$SMH haftayı %10 yükselişle kapattı, 200 günlük ortalamanın hâlâ %16 altında. Hacim ortalamanın 1,4 katı, bu kısa pozisyon kapatmanın ötesinde gerçek alım. Konsensüs 2027 kâr tahminini düşürmedikçe çarpan daralması aşırı; risk/ödül alım tarafında. 200 günlük ortalamanın üstünde kapanış teyit, haftanın dibi altı tezi bozar."

## KURAL 113-D — KURUMSAL ARAŞTIRMA NOTU DÜZEYİ (Enes 28.11 19:33 'olmaz, daha da prof')
113-C'nin üstüne kalite.py ZORUNLU (HATA):
- KIYAS ÇAPASI: her rakam bir ölçüte bağlanır: endeks, akran, tarihsel ortalama/yüzdelik, 'X'ten beri en düşük', konsensüs. Çıplak rakam yok.
- FARKLI GÖRÜŞ (variant perception): piyasanın/konsensüsün ne fiyatladığı VE benim nerede ayrıştığım aynı tweette. Haber aktarmak yetmez; fark yaratan tez yazılır.
- AMATÖR DİL YASAK: güzel, harika, müthiş, uçtu, çakıldı, patladı, roket, fırsat, kaçırma, bomba, efsane, süper, inanılmaz, resmen, 'alım gerçek'. Kurumsal karşılık: fırsat -> asimetrik risk/ödül; uçtu -> %X prim; alım gerçek -> hacim teyitli.
- Jargon sınırı 5 (terim yığını değil, her biri rakama bağlı).
Yapı (her tweet): 1) olgu + rakam + kıyas, 2) piyasanın fiyatladığı / konsensüs, 3) benim ayrıştığım nokta (tez), 4) asimetri + teyit seviyesi + tezi bozan seviye.
Örnek (biçim örneği; rakamlar her seferinde 2 kaynakla doğrulanır): "$SMH haftayı %10 primle kapattı ama 200 günlük ortalamanın %16 altında. Piyasa çip kârlarında aşağı revizyon fiyatlıyor, konsensüs ise $NVDA'da tahmini indirmedi. Benim ayrıştığım yer bu: değerleme daralması tamamen fiyattan geldi. Hacim teyitli yükseliş, risk/ödül asimetrik. 200 günlük ortalama üstü kapanış teyit, haftanın dibi altı tezi bozar."

## KURAL 113-E — KURUMSAL VERİ DERİNLİĞİ + İKİ YÖNLÜ SENARYO (Enes 28.11 19:35 'daha da prof')
113-D'nin üstüne kalite.py ZORUNLU (HATA):
- FİYAT DIŞI KURUMSAL METRİK: rakamıyla en az biri: çarpan (12,5 kat), marj, konsensüs/beklenti rakamı, revizyon yüzdesi, rehber, EPS/hisse başı kâr, opsiyon ima edilen hareket. Yalnız fiyat yüzdesi yetmez.
- İKİ YÖNLÜ SENARYO: yukarı teyit seviyesi (X üstü kapanış) VE aşağı geçersizlik seviyesi (Y altı tezi bozar) birlikte.
- Veri kaynakları öncelik sırası: şirket belgesi (8-K, sunum, görüşme), konsensüs (FactSet/LSEG haberleri), kendi hesabımız (Yahoo), sonra haber. DONGU satırında her metriğin kaynağı.
Örnek (biçim): "$NVDA 12,5 kat ileri F/K ile S&P 500'ün 18,3 katına %32 iskontolu, 2012'den beri en düşük seviye. Piyasa YZ yatırım harcamasında 2027 yavaşlamasını fiyatlıyor, konsensüs ise kâr tahminini indirmedi. Benim ayrıştığım yer bu: daralma tamamen fiyattan geldi, kazanç tarafında revizyon yok. 160 üstü haftalık kapanış teyit, 145 altı tezi bozar; bu aralıkta risk/ödül alım tarafında."

## KURAL 113-MAX — EN YÜKSEK PROFESYONELLİK STANDARDI (Enes 28.11 19:37 'YETMEZ, EN YÜKSEK PROFESYONELLİK')
Bundan sonra tek standart vardır: EN YÜKSEK. 113, 113-B, C, D, E'nin hepsi zorunlu, ayrıca:
1. KIDEMLİ PM EDİTÖR GEÇİŞİ (her tweet, yayin_kontrol GEÇTİ'den sonra, Buffer'dan önce): metni bir kez büyük bir fonun kıdemli portföy yöneticisi gözüyle oku ve 5 soruyu yanıtla; biri hayırsa yeniden yaz, kapıdan yeniden geçir:
   a) İlk cümle tek başına okunsa masadaki biri "bunu bilmiyordum" der mi (yeni bilgi ya da yeni açı)?
   b) Konsensüsün tam rakamı ya da piyasanın fiyatladığı şey açıkça yazılı mı?
   c) Benim tezim konsensüsten hangi değişkende ayrışıyor (kâr, marj, çarpan, zamanlama) ve bu tek cümlede söylenmiş mi?
   d) Asimetri rakamla var mı (teyit seviyesine uzaklık / geçersizlik seviyesine uzaklık)?
   e) Gereksiz kelime var mı? Varsa sil; her kelime bilgi taşımalı.
2. VERİ STANDARDI: her tweette en az 1 birincil ya da konsensüs verisi (şirket belgesi, FactSet/LSEG konsensüsü, borsa verisi) ve kaynağı DONGU'da. Haber cümlesi tek başına veri sayılmaz.
3. ÖLÇÜLEBİLİR TEZ: her tez ileride doğrulanabilir bir rakama bağlanır (kural 66 sonuç takibine girer).
4. DİL: kurumsal Türkçe, Enes'in birinci tekil sesi; İngilizce terim yalnız Türkçesi yerleşik değilse (capex, EPS), ilk geçişte Türkçesiyle.
5. DONGU satırına 'PM: a✓ b✓ c✓ d✓ e✓' yazılır; eksik işaretli tweet atılmaz.
Not: 113-MAX yazım çıtasıdır; asıl fark veri derinliğinden gelir. Pazar perfogren 113 öncesi/sonrası görüntülenmeyi kıyaslar, sonuç Enes'e rakamla bildirilir.

## KURAL 113-F — PROFESYONEL VE ANLAŞILIR + KALIP ÇEŞİTLİLİĞİ (Enes 28.11 19:40 'sürekli aynısını yapıyorsun, terimler hem prof hem anlaşılır olacak')
- Her tweette EN AĞIR terim aynı cümlede sade Türkçeyle açılır: "ileri F/K, yani fiyatın gelecek yıl beklenen kâra oranı", "tahmin revizyonu, yani analistlerin kâr beklentisini değiştirmesi". Tweet başına 1 açıklama yeter; kolay terimler (destek, hacim) açılmaz. kalite.py ZORUNLU.
- AYNI ŞABLON YOK: "olgu -> fiyatlanan -> ben -> seviye" iskeleti her tweette tekrarlanmaz. Profesyonel biçimler döner: (1) MAKAS: iki göstergenin ters gitmesi (fiyat düşüyor, kâr tahmini yükseliyor), (2) O ZAMAN / ŞİMDİ: aynı ölçünün aylar önceki ve bugünkü değeri, (3) SENARYO: iki ihtimal ve her birinin fiyata etkisi, rakamla, (4) AKRAN: aynı işi yapan şirketlerle tek ölçüde kıyas, (5) TERSİNE HESAP: bugünkü fiyatın haklı çıkması için kârın ne olması gerektiği, (6) TAKVİM: tarihli tetikleyici ve o gün bakılacak rakam. Son 3 tweette kullanılan biçim tekrar edilmez; DONGU'ya 'biçim113: makas|ozaman|senaryo|akran|tersine|takvim'.
- Sesi Enes: kısa, birinci tekil, sade; profesyonellik kelime yığınından değil, doğru rakam + doğru kıyas + net tezden gelir.
Örnek (MAKAS + O ZAMAN/ŞİMDİ): "$NVDA'da fiyat ile kâr tahmini ters yönde gidiyor. Ağustos sonunda ileri F/K, yani fiyatın gelecek yıl beklenen kâra oranı, 24 civarındaydı. Şimdi analistlerin tahmin revizyonu yukarı, hisse aşağı; oran 12,5'e indi, endeks ortalaması 18,3. Piyasa CEO değişikliğini ve YZ harcamasında yavaşlamayı fiyatlıyor, bence bu daralma aşırı tepki. 165 üstü haftalık kapanış teyit, 124,5'teki yılın dibi kırılırsa tez bozulur."

## KURAL 113-G — BEN DİLİ, İNSAN KONUŞMASI (Enes 28.11 19:42 'bu olur ama tamamen ben dilinde, insan konuşmasını analiz ederek yaz')
113'ün profesyonel içeriği aynen kalır; YAZIŞ insan konuşması gibi olur (SES_ORNEKLERI.md'deki Enes tweetleri referans):
- Açılış konuşma cümlesi: "$NVDA'da garip bir durum var." / "Şuna dikkat çekmek istiyorum." Rapor başlığı gibi değil.
- Terim okura çevrilir: "(ileri F/K)" parantezde, anlamı da günlük dille: "yani aynı kâr için neredeyse yarı fiyat ödüyorsun".
- Okura doğrudan hitap serbest ("ödüyorsun", "takipte kalmakta fayda var"), soru yok.
- Kendi davranışını ve duygusunu söyler: "ben acele etmiyorum", "şunu görürsem daha rahat ederim", "kırılırsa yanıldığımı kabul ederim", "alımlarımı parça parça yapıyorum".
- Cümleler kısa, satır satır; "bence" en çok 1 kez; vecize, mecaz, "X değil Y" süsü yok.
- Kontrol: metni sesli okuyunca bir insanın arkadaşına anlatışı gibi duruyor mu? Rapor gibiyse yeniden yaz.
Örnek (Enes onayladı 28.11 19:42 seviyesi): "$NVDA'da garip bir durum var. Hisse düşüyor ama analistler kâr tahminlerini yukarı çekiyor. / Ağustos sonunda hisse, gelecek yıl beklenen kârının 24 katı civarından işlem görüyordu (ileri F/K). Şimdi 12,5. Yani aynı kâr için neredeyse yarı fiyat ödüyorsun. Endeksin ortalaması 18,3. / Bence piyasa YZ harcamalarında yavaşlamayı fazla fiyatlıyor, tahmin revizyonları tersini söylüyor. Ben acele etmiyorum; 165 üstünde haftalık kapanış görürsem daha rahat ederim, 124,5'teki yılın dibi kırılırsa da yanıldığımı kabul ederim."

## KURAL 114 — YAPAY ZEKÂ YAZIM İZLERİ YASAĞI (Enes 28.11 19:45 'tezi bozar, risk masada, ben acele etmiyorum vb. tüm ifadeleri araştır, kullanma')
113 bölümlerindeki örneklerde geçen 'tezi bozar', 'teyit eder', 'ben acele etmiyorum', 'daha rahat ederim', 'yanıldığımı kabul ederim', 'benim ayrıştığım yer', 'risk/ödül alım tarafında', 'garip bir durum var' ARTIK YASAK; 113 içeriği (rakam, kıyas, terim açıklaması, iki yönlü seviye) aynen sürer, yalnız bu kalıplar kullanılmaz.
Tam liste ve gerekçe: invest/YZ_IZLERI.md. yasak.py 'YZ114' bloğu HATA verir (yayin_kontrol.sh içinde).
- Yapısal izler: 'X değil, Y'; 'sadece X değil, Y de'; üçlü yığın ('A, B ve C'); uzun tire (— –); retorik soru-cevap; sohbet botu açılışı; hazır açılış cümlesi; her tweette aynı kapanış şablonu; markdown; ✅🚀→ gibi işaretler.
- Yasak aileler: tez/teyit şablonu, duygu/tavır klişeleri, masa/pusula/fırtına mecazları, şablon fon dili, YZ sözlüğü (kritik, kilit rol, çığır açan, kayda değer, çarpıcı), sunucu dili (gözler X'te, zaman gösterecek, büyük resim, işin özü), özet bağlaçları (sonuç olarak, özetle, günün sonunda), 'işaret ediyor / sinyal veriyor', dengeli temkin ('temkinli iyimserim', 'bir yandan... diğer yandan'), 'şunu belirtmek gerekir'.
- İnsan gibi: olguyla başla; kapanışta kendi hareketin seviyeyle ('165'i geçerse büyütürüm, 124,5 kırılırsa kenara çekilirim'), her tweette farklı fiil; cümle uzunlukları karışık; rakam konuşsun; aynı açılış/kapanış/bağlaç aynı gün iki kez yok.
Geçerli örnek: "$NVDA düşüyor ama analistler kâr tahminlerini yukarı çekiyor. Ağustos sonunda hisse, gelecek yıl beklenen kârının 24 katı civarından işlem görüyordu (ileri F/K). Şimdi 12,5. Yani aynı kâr için neredeyse yarı fiyat ödüyorsun. Endeksin ortalaması 18,3. Bence piyasa YZ harcamalarında yavaşlamayı fazla fiyatlıyor, tahmin revizyonları tersini söylüyor. 165'in üstünde haftalık kapanış gelirse pozisyonu büyütürüm, 124,5'teki yılın dibi kırılırsa kenara çekilirim."

## KURAL 114-B — EK YASAKLAR + AYNI GÜN TEKRAR YASAĞI (Enes 28.11 20:22 'hepsini yasakla, yeteneklere ekle')
yasak.py (YZ114 ek liste) ve kalite.py (aynı gün tekrar) HATA verir.
1. Bizim tekrarladıklarımız: 'tek başına sinyal değil', 'Benim gördüğüm risk / baktığım yer', '... ancak X yapar' vecizesi, 'bu kalem taşınabilir', 'fazla karamsar', 'aşırı tepki', 'kendi ölçeğimde' (kaynak satırında kalır).
2. Borsa gazetesi klişeleri: yön arayışı, soluklanma, nefes alma, yatay seyir, satıcılı/alıcılı seyir, risk iştahı, pozitif/negatif ayrışma, tepki alımı, kâr satışı geldi, 'güne yükselişle başladı'.
3. Boş güçlendiriciler: tamamen, kesinlikle, açıkça, son derece, oldukça, bir hayli, net bir şekilde, ciddi düşüş/alım, güçlü sinyal, önemli gelişme, dikkat çeken. Yerine rakam.
4. Bağlaç: dolayısıyla, bu nedenle, bu yüzden, öte yandan, buna karşın, ayrıca, üstelik, bununla birlikte; tweet başına en çok 1.
5. Sahte samimiyet: dürüst olmak gerekirse, açık konuşayım, açıkçası, itiraf etmeliyim, şunu söyleyeyim. 'yani' tweet başına en çok 1.
6. Belirsiz zaman/miktar: son dönemde, kısa vadede, önümüzdeki süreçte, uzun zamandır, bir süredir, yakın zamanda. Yerine tarih/rakam ('3 haftadır', 'Aralık'ta').
7. AYNI GÜN TEKRAR YASAĞI (kalite.py, kaydedilen metinlerle): aynı ilk 3 kelime, aynı kapanış fiili, aynı hüküm kelimesi (aşırı, gerçek, güçlü, zayıf, net, ciddi, karamsar, iyimser, temkinli, ucuz, pahalı, sağlam, abartılı, fazla) aynı gün ikinci tweette kullanılmaz. kalite.py kaydet artık metni de saklar.

## KURAL 111-T — TAKİPÇİ SAYISI ZORUNLU DOĞRULAMA (Enes 28.11 20:29 'takipçi sayısını neden bulamadın, önüne geçecek düzenleme yap')
Sebep (28.11): adaylar yalnız görüntülenmeye bakılarak seçildi; takipçi aranmadı. Sonradan bakıldı: LeopoldTracker_ 411,5B görüntülenme / 715,8B takipçi = 0,57x; MMMTwealth 40,2B / 64,7B = 0,62x; Kobeissi 422B / 1M+ -> üçü de PATLAMA DEĞİL. Bugünkü 3 'K111' tweeti sayılmadı.
Yöntem (x.com'a giriş YOK):
1. Aday tweet bulunur (WebSearch allowed_domains x.com/twitter.com; snippet'te görüntülenme yazar).
2. Takipçi: önce `python3 invest/takipci.py bak <handle>` (defter, 30 gün geçerli). Yoksa TEK WebSearch: '<handle> followers' (allowed_domains x.com/twitter.com, mode standard). Profil sonucu 'NNN.NK Followers' ya da JSON 'Follows' sayısını verir -> `takipci.py ekle <handle> <sayı>`. socialblade/xcancel aynaları reddediyor, deneme.
3. `python3 invest/takipci.py oran <handle> <görüntülenme>` -> 'ORAN:Nx PATLAMA' değilse aday ELENİR, sıradakine geçilir. Takipçi 1 aramada bulunamazsa aday elenir.
4. Hızlı süzgeç: büyük hesaplar (100B+ takipçi: Kobeissi, unusual_whales, Wall St Engine, takip/haber hesapları) nadiren 5x yapar; öncelik 5-50B takipçili analist hesapları (snippet görüntülenmesi 50B+ olanlar).
5. Kayıt: kayit.py --konu 'K111 ORAN:<n>x ...'; gun_ozet yalnız ORAN>=5 olanları PATLAMA sayar. DONGU: 'PATLAMA: <hesap> <görüntülenme>/<takipçi> = <n>x <neden>'.

## KURAL 111-M İPTAL — ORAN ESAS (Enes 28.11 20:33 'en çok okunan önemli değil, takipçi sayısına kıyasla en çok patlayan önemli')
Mutlak görüntülenme yedeği KALDIRILDI. Yalnız ORAN ≥5x sayılır.
BULMA YÖNTEMİ (28.11'de işe yarayan): günün en sıcak konusunu bul (ör. Leopold mektubu), o konuya TEPKİ veren küçük hesapların tweetlerini ara ('<konu> Views', '<konu> thread', '<ticker> <konu>'); snippet'te 30B+ görüntülenmesi olan ama adı tanınmayan hesapları profil aramasıyla kontrol et. Örnek: EhrmantrautCap_ 3.152 takipçi, 123B görüntülenme = 39x (tek cümlelik karşı çıkış + belge görüntüsü). Büyük hesaplar (100B+ takipçi) atlanır.

## KURAL 111 ÖZET (28.11 akşamı, Enes 20:26-20:33) — PATLAYAN TWEET = TAKİPÇİYE ORAN
- Ölçü YALNIZ oran: görüntülenme ≥ 5 x takipçi VE ≥ 10B. 'En çok okunan' sayılmaz (111-M iptal).
- Takipçi: `takipci.py bak`; yoksa tek WebSearch '<handle> followers' (allowed_domains x.com/twitter.com) -> `takipci.py ekle`; `takipci.py oran` PATLAMA demezse aday elenir. Konu 'K111 ORAN:<n>x'; gun_ozet yalnız ≥5x sayar.
- Bulma: günün en sıcak konusuna TEPKİ veren küçük hesaplar ('<konu> Views', '<konu> thread'); snippet'te 30B+ görüntülenen tanınmamış hesapların profili kontrol edilir. Büyük hesaplar (100B+ takipçi) atlanır.
- 28.11 ölçümü: Leopold takip 0,57x, MMMT 0,62x, Serenity 0,21x, Jukan 0,23x, bert_gilfoyle 4,88x (sayılmaz), EhrmantrautCap_ 39x (PATLAMA: tek cümlelik karşı çıkış + belge görüntüsü).
- Uyarlama: aynı konu + aynı kanca, çeviri yok, hesap adı yok, Enes sesi, kural 113/114/116.

## KURAL 116 — İŞLEM FİİLİ YOK, TEKNİK YALNIZ TA TWEETİNDE (Enes 28.11 20:36 'seviyelerde eklerim, çıkarırım vs deme; teknikten teknik analiz tweetleri dışında bahsetme')
kalite.py ZORUNLU (HATA):
- İşlem fiili YASAK (tüm tweetler, TA dahil): eklerim, çıkarırım, alırım, satarım, alıcı olurum, kenarda kalırım, kenara çekilirim, pozisyonu büyütürüm/küçültürüm, kâr alırım, stop olurum. Görüş ve koşul söylenir, işlem bildirilmez.
- Teknik öğeler YALNIZ TA tweetinde (tur TEKNIK / TA-STİL): 200/50 günlük ortalama, hareketli ortalama, destek, direnç, kırılım/kırılırsa, trend çizgisi, haftalık kapanış, 'X üstü kapanış', RSI, MACD, Fibonacci, 'üstüne çıkarsa / altına inerse'. Diğer tweetlerde fiyat seviyesi senaryosu yerine TEMEL tetikleyici yazılır: 'kâr tahminleri aşağı dönerse görüşümü değiştiririm', 'EUV siparişleri gerilerse', 'rehber düşürülürse', 'brüt marj %X'in altında kalırsa'.
- 113-C/113-E bu nedenle TA dışı tweetlerde temel tetikleyiciyle de sağlanır.
- 28.11 uygulaması: 20:47 ($NVDA/Aschenbrenner) ve 21:08 ($ASML) zamanlanmış tweetleri yayından önce bu kurala göre düzeltildi.

## KURAL 114-C — ART ARDA AYNI KALIP YASAĞI (Enes 28.11 20:39 'ikisi de aynı kalıpta, bu tarz şeyleri engelleyecek yetenekler koy')
Örnek hata: 20:47 'Aschenbrenner'ın fonu ... Bellekte ben de aynı yerdeyim. $NVDA'da ayrılıyorum ... görüşümü değiştiririm.' ve 21:08 'Aschenbrenner'ın mektubunda ... fonla aynı yerdeyim, $ASML'de ayrılıyorum ... görüşümü değiştiririm.' -> aynı iskelet.
kalite.py ZORUNLU, son 3 tweete karşı (kaydedilen metinlerle):
- Yapı benzerliği: ticker ve rakamlar soyutlanınca kelime dizisi benzerliği ≥%45 ise HATA.
- İlk kelime aynıysa HATA (ör. iki tweet de 'Aschenbrenner'ın' ile başlıyor).
- Son 3 kelime (kapanış) aynıysa HATA.
- Kalıp ifade son 3 tweette tekrar ederse HATA: 'görüşümü değiştir', 'fikrim değiş', 'aynı yerdeyim', 'ayrılıyorum', 'en zayıf', 'uzak duruyor'.
- 114-B (aynı gün kapanış fiili, açılış, hüküm kelimesi) aynen.
- Buffer'da düzenlenen tweetin metni kalite_defteri.json'da da güncellenir (yoksa sonraki kontrol eski metne bakar).
- Aynı konuda (ör. aynı mektup) art arda iki tweet atılacaksa ikincisi farklı biçimle (113-F: makas, o zaman/şimdi, senaryo, akran, tersine hesap, takvim) ve farklı açılış özne/fiiliyle kurulur.

## KURAL 117 — "NE DEMİŞTİM, NE OLDU" SERİSİ (Enes 28.11 20:44; eski 'Bu hafta tutan yorumlarım' listesi İPTAL)
- Haftada 2: 1 TEKNİK (Cumartesi 20:25 sabit görevi), 1 TEMEL (aynı görev, 25 dk sonra). Görev dosyası: invest/gorevler/karne.md.
- Yalnız TUTAN ve BİLMESİ EN ZOR tek yorum (piyasa tersini bekliyordu / eşiğe %1'den yakın / kısa sürede tuttu). Tutmayan hiç yazılmaz.
- Anlaşılır biçim: ilk satır neyin tuttuğunu net söyler; sonra 'ne zaman ne demiştim' + 'ne oldu (rakam, tarih)'; son satır 'Ne demiştim, ne oldu serisinin teknik/temel ayağı bu.' Liste, '•', birden çok yorum yok. Kart kart4 kiyas (NE DEMİŞTİM / NE OLDU).
- Örnek (teknik, 28.11): 'Geçen hafta Nasdaq 100 için yazdığım eşik tuttu. 25 Kasım'da endeks gün içinde 24.971'e, 24.980'deki ayı piyasası eşiğinin 9 puan altına indi ve oradan döndü. O akşam eşik kapanış bazında kırılmadıkça ayı piyasası başlamaz demiştim. Kırılmadı, cuma günü 26.726'dan kapattı; eşiğin %7 üstünde. Ne demiştim, ne oldu serisinin teknik ayağı bu.'
- Seriyi beslemek için her gün en az 1 ölçülebilir TEMEL yorum (bilanço/rehber/marj/konsensüs, tarih + eşik) `yorumlar.py ekle` ile deftere yazılır.

## KURAL 117-B — SERİ BAŞLIK VE AKIŞ FORMATI (Enes 28.11 20:48, ikinci silmeden sonra; 117'deki biçimin yerine geçer)
Enes: "başlık şu olacak: ne demiştik ne oldu. Bildiğiniz üzere şu şu tarihte şöyle şöyle demiştik, şöyle şöyle oldu."
- 1. satır TAM OLARAK: `Ne demiştik, ne oldu` (soru işareti yok, başka kelime yok).
- 2. paragraf `Bildiğiniz üzere <gün Ay>'da ...` ile başlar: o günkü durum + `... demiştik.` (çoğul "demiştik", "demiştim" değil).
- 3. paragraf ne oldu: kısa, rakam ve tarihle (`... oldu / kapattı / açıkladı`).
- Kapanışta "serinin teknik/temel ayağı bu" gibi meta satır YOK.
- Kart: kart4.kiyas kicker 'NE DEMİŞTİK, NE OLDU', sol 'Ne demiştik · tarih', sağ 'Ne oldu · tarih'.
- Örnek (28.11 atılan): "Ne demiştik, ne oldu / Bildiğiniz üzere 25 Kasım'da Nasdaq 100 gün içinde 24.971'e inmiş, 24.980'deki ayı piyasası eşiğinin 9 puan altını görmüştü. O akşam eşik kapanışta kırılmadıkça ayı piyasası başlamaz demiştik. / Eşik kapanışta kırılmadı. Endeks cuma günü 26.726'dan kapattı, eşiğin %7 üstünde."

## KURAL 118 — TETİKLEYİCİ + HÜKÜM KAPANIŞI KONUŞUR GİBİ, TEK AKIŞTA (Enes 28.11 21:12)
Enes 21:08 ASML tweetinin kapanışına baktı: "Sipariş defteri gerilerse fikrim değişir. Şimdilik bu iskontoyu haksız buluyorum." → "şöyle yazabilirdin: sipariş defteri gerilerse fikrim değişebilir ama şu an böyle bir şey gözükmüyor, o yüzden bu fiyatlamayı mantıksız buluyorum. Ben böyle söylerdim."
- Kapanış üç parçayı TEK CÜMLEDE, konuşma bağlaçlarıyla bağlar: (1) tetikleyici + "fikrim değişebilir", (2) "ama şu an böyle bir şey gözükmüyor" (bugünkü durum), (3) "o yüzden bu fiyatlamayı mantıksız buluyorum" (hüküm). Gerekçe zinciri görünür olur.
- YASAK: kesik iki cümle ("... fikrim değişir. Şimdilik ...") ve yazı dili hüküm ("Şimdilik bu iskontoyu haksız buluyorum"). yasak.py 118 bunu yakalar.
- Kelime seçimi Enes'in ağzından: "değişebilir", "gözükmüyor", "mantıksız buluyorum", "o yüzden". "haksız/yersiz bulmak", "şimdilik" yazı dili.
- Her tweette aynı kalıp tekrar edilmez (114-C): parçaların sırası ve kelimeleri değişir, ör. "Talep zayıflarsa görüşüm değişebilir ama sipariş tarafında öyle bir işaret yok, o yüzden bu kadar ucuz kalmasını anlamıyorum."
- Bu kural "olabilir/değişebilir" yasağına (113-B hedge) istisnadır: koşullu tetikleyici cümlesinde "değişebilir" serbest; hüküm kısmı yine kesin.

## KURAL 119 — BAZI TWEETLER AŞIRI UZUN (Enes 28.11 21:36: "bazı tweetlerimiz aşırı uzun olsun")
- Her gün TAM 2 UZUN tweet (tur `UZUN`, Enes 21:37 "günde 2 tweet aşırı uzun olacak"): biri ABD seansı içinde (16:30-20:00), biri akşam (20:00-23:30); diğer tweetler kısa kalır (kural 86 akışı bozulmaz, uzun/kısa karışık akış).
- Uzunluk 1500-4000 karakter (kalite.py: <1500 ya da <5 paragraf = hata). X'in uzun gönderisi; ilk 280 karakter "devamını göster"den önce görünür, o yüzden ilk 2 satır tek başına tıklatacak kadar güçlü (kural 79 kanca, 12 kelime sınırı burada da hedef).
- Konu: günün en büyük hikâyesi ya da bir hissenin derin analizi (bilanço, sektör, değerleme, büyük fon hamlesi). Kısa tweetle zaten atılmış konu da olur, ama aynı cümleler tekrar edilmez; uzun tweet yeni katman ekler.
- Akış (başlık koymadan, kısa paragraflar):
  1. Kanca: iddia + en çarpıcı rakam.
  2. Ne oldu: olgular, rakamlar (her rakam 2 kaynak, kural 61).
  3. Nasıl çalışıyor: mekanizma, terim açıklaması (113-F: ağır terim + "yani" ile Türkçesi).
  4. Piyasa ne fiyatlıyor: çarpan, konsensüs, akranla kıyas (113-C/D/E).
  5. Benim görüşüm ve neden (beğendim/beğenmedim; AI-pozitif çizgi).
  6. Kapanış kural 118 tek akış: "<tetikleyici> olursa fikrim değişebilir ama şu an ... gözükmüyor, o yüzden ...".
- Kural 86'nın "tek fikir, en çok 3 rakam, 3 paragraf" sınırı UZUN'da yok; ama her paragraf tek fikir, en çok 3-4 cümle. Liste yok (Enes isterse olur), emoji/hashtag/link/soru ile bitirme yok.
- 113/114/114-B/114-C/116/118 aynen; uzunluk AI izini artırır, yasak.py/ses_kontrol temiz olmadan atılmaz. Teknik öğeler yalnız TA içerikli UZUN'da.
- Kart: kart4 (konuya uygun tek kart) ya da kartsız; ölçüm: performans_veri.csv'de UZUN ortalaması diğer türlerle haftalık kıyaslanır, tutmazsa Enes'e rakamla raporlanır.
- Sayaç: `gun_ozet.py` "UZUN n/2".

## KURAL 120 — TEZ ÇÖZÜMÜ FORMATI (Enes 28.11 21:42: "bu tweeti çok beğendim, bu tarz şeyler yapabiliriz")
Enes'in beğendiği örnek (başka hesap): Leopold'un Q3 mektubu $NBIS, $IREN, $CRWV'nin canlı + sözleşmeli kapasiteye göre ~1,0-1,2 kat değerlendiğini söylüyor → bu değerleme GPU'ların 6 yılda değersizleşeceğini varsayıyor, oysa eski çipler primle kiralanıyor ve spot hesaplama ~%75 marj, sözleşmeli ~%15 → fon bu yüzden çip üreticileri yerine neocloud ve belleği seçiyor; kâr kıt kapasiteyi kontrol edene akacak bahsi.
Neden işe yarıyor: büyük bir oyuncunun (fon mektubu, analist notu, CEO çağrısı) tezini SAYIYLA çözüyor, piyasanın örtük varsayımını açığa çıkarıyor, karşı veriyi koyuyor ve pozisyonu açıklıyor. Okur "neden" sorusunun cevabını alıyor.
- Sıklık: kaynak varsa günde 1 (fon mektubu, 13F, analist notu, bilanço çağrısı, yatırımcı günü). Tur: `TEZ`, kalıp ikincil serbest.
- 3 paragraf, 600-1100 karakter (UZUN değil):
  1. Kim ne diyor + somut değerleme rakamı ("X'in mektubu $A, $B'nin kapasitesinin ~1,1 katından işlem gördüğünü söylüyor").
  2. Bu fiyatın örtük varsayımı + onu çürüten/destekleyen karşı veri (marj, kira fiyatı, sipariş, ömür). Ağır terim 113-F ile açıklanır.
  3. Bu yüzden oyuncu neyi seçiyor / ben nerede duruyorum (Enes sesi, 118 tek akış kapanış, AI-pozitif çizgi).
- Fikir alınır cümle alınmaz (kural 102): örnek tweetteki kalıplar ("Yani özünde", "temelde ... bahis oynuyorlar", "bir sonraki AI kâr dalgası") 114 yasaklarına girer, kullanılmaz. Rakamlar 2 kaynak (birincil belge tercih: mektup, 10-Q, çağrı metni), tek kaynaksa "civarı".
- Aynı oyuncu/belge günde en çok 2 tweet; farklı açı zorunlu (ör. Leopold: bellek → ASML → neocloud değerlemesi).
- Sayaç gun_ozet.py "TEZ n/1".

## KURAL 118-B — "FİKRİM/GÖRÜŞÜM DEĞİŞEBİLİR" AİLESİ YASAK (Enes 28.11 22:23: "sürekli görüşüm değişir ifadesini kullanıyorsun, bunu düzenle")
- 118'deki örnek kalıp ("... gerilerse fikrim değişebilir ama ...") her tweette tekrarlanınca yapay durdu. "fikrim/görüşüm/bakışım değişebilir", "görüşümü değiştiririm" ve türevleri artık YASAK (yasak.py 118-B).
- Tetikleyici yine yazılır ama düz ve her seferinde farklı:
  - "445'in altında günlük kapanış gelmedikçe trendde bir bozulma yok."
  - "Sipariş defteri gerilemedikçe bu iskontoyu mantıksız buluyorum."
  - "Rehber düşmedikçe bu düşüşün temelde bir karşılığı yok."
  - "Çekirdek enflasyon %3,3'ün üstüne çıkarsa iş değişir, şu an orada değiliz."
- 118'in tek akış kuralı (kesik kapanış yok, gerekçe zinciri görünür) aynen geçerli; sadece "fikrim değişir" ifadesi çıkarıldı. Tetikleyici her tweette zorunlu değil; kısa tweetlerde hüküm tek başına yeterli.

## KURAL 122 — ENES'İN ELLE DÜZELTMELERİNDEN KONUŞMA DİLİ (Enes 29.11 10:24: "yapay zeka gibi geldi, bazı kelimeleri çıkarttım, yerine ekledim, konuşma dilini analiz et")
Taslak -> Enes'in attığı:
- "Bu beklentiyi doğuran veriler hafta içinde geldi." -> "Bu beklentiyi doğuran verileri bu hafta içinde görmüştük."
- "Bizim için en büyük değişiklik şu, ..." -> "Bizi ilgilendiren en büyük ..."
- "Piyasa bu satışta bütün yapay zekâ grubunu aynı sepette fiyatladı, ben ayrışmayı daha önemli buluyorum." -> "Bu seferki düşüşte tüm yapay zeka hisselerini temelinden bağımsız şekilde ..."
- "$NVDA son 10 günde 200 günlüğünün %39 altına indi." -> SİLDİ (ikinci kıyas rakamı, odağı dağıtıyor).
- "6 Aralık'tan itibaren ABD borsası günde 23 saat açık olacak." -> SİLDİ (görselin başlığı zaten söylüyor; metin görseli tekrar etmez).
- Paragraflar: neredeyse her cümle ayrı paragraf (kısa nefes).
Çıkarımlar (her tweette uygula):
1. Okurla ortak "biz": "görmüştük", "bizi ilgilendiren", "bu hafta gördük". Veri/piyasa özne olmaz ("veriler geldi", "piyasa söylüyor" YOK); özne insan (biz/ben/yatırımcılar).
2. Sunum kalıbı yok: "X şu," / "mesele şu" / "en büyük değişiklik şu". Doğrudan söyle.
3. Kitabi mecaz yerine düz kelime: "aynı sepette fiyatladı" -> "temelinden bağımsız şekilde sattı". "Bu seferki", "tüm", "şekilde" gibi gündelik kelimeler serbest.
4. Tek fikir, tek kıyas rakamı: ikinci kıyas rakamı odağı dağıtıyorsa at.
5. Görsel varsa metin görselin başlığını tekrar etmez; metin görselin söylemediğini söyler.
6. Kısa paragraf: 1-2 cümle; uzun bloklar yok.
7. "yapay zeka" düz yazılır (şapkasız), Enes böyle yazıyor.
(yasak.py 122: sunum kalıbı, veriyi özne yapma, 'aynı sepet'.)

## Hesap kopyasından birleştirilen satırlar (29.11 senkron; repo esas)
> **23.11.2026 GÜNCELLEMESİ (ÖNCE BUNU UYGULA; bu dosyanın eski bölümleriyle çelişirse bu blok geçerli):**
> - **Tek kural listesi ve tasarruf (Enes 20:47):** Tur başı `bash invest/tur_basi.sh <etiket>`; çıktıdaki `invest/KURAL_DIZINI.md` kural 1-65'in güncel listesidir. Bu dosyayı, diğer skill dosyalarını ve `invest/KURALLAR_TAM.md`'yi baştan okuma; ayrıntı gerekince yalnız ilgili bölümü grep ile aç. Hiçbir kural silinmedi.
> - **Her tweet `enes-analiz-kalitesi` skill'ine uyar** (kural 61-65): uzunluk tavanı, jargon sıklığı (62), 14 analiz kalıbı ve görünürlük (63, 63-B/C/D: `kalite.py kontrol --tur <TÜR> --kalip <X veya X+Y>`, birincil kalıp son 4 tweette tekrar etmez, yapı imzası son 3 tweetle aynı olamaz), konuşma dili (64), "takip edeceğim / merak ediyorum / benim için önemlisi" sınırı ve sonuç cümlesiyle bitiş (64-B), yapay zekâ gibi duran kurgulu cümle yasağı (54-D: "manşet X diyor, veri başka şey söylüyor", "stres geçmiş değil"), ikinci katman veri zorunluluğu (65: oynaklık vade eğrisi, korelasyon, akış, revizyon, tablodan derin kalem, kendi hesabımız).
> - **Mekanik kontrol sırası:** `yasak.py` → `gorus.py kontrol` → `kalite.py kontrol --tur --kalip`; atınca `gorus.py kaydet` + `kalite.py kaydet --tur --kalip` + `kayit.py`.
> - **Aralık (Enes 21:29):** Bir turda 2 tweet varsa arka arkaya atılmaz. İlki Buffer shareNow, ikincisi Buffer `mode: customScheduled`, `dueAt` ilkinden ~12 dk sonra (+03:00). Sonraki tur zamanlanan tweetten en az 10 dk sonra kurulur.
> - **Kart notları:** `versus` düzeni kaldırıldı; dortlu/isi/terminal kartlarında logolu `$TICKER` rakamın üstüne biniyor, logosuz isim kullan; takvim kartında gün adı kısa (ÇAR/PER); raw main URL 404 verirse commit SHA'lı raw URL.
> - **Enes'e mesaj:** kısa; tweet metni + kullanılan kalıp + 3-5 maddelik "Ne anlama geliyor?" (tek kaynakta kalan bilgiler dahil).
Bilanço önizleme/rakam/analiz ve 13F serisi için `enes-bilanco-13f`, portföy notları ve temel karne için `enes-portfoy-analiz` (18:00 ve 23:30 analiz görevleri yok, kural 44) skill'ini de yükle.
0. KONU FİLTRESİ (kesin kural 46, Enes 18.11 17:12: "sayfamda ben ai space nasdaq la ilgileniyorum, alakasız şirketler paylaşıyorsun"): yalnız YAPAY ZEKÂ (çip/yarı iletken, bellek/depolama, ağ/optik, bulut/neocloud, veri merkezi enerji/soğutma, yapay zekâ yazılımı ve siber güvenlik), UZAY (RKLB, ASTS, LUNR, PL...) ve NASDAQ (Nasdaq 100, büyük teknoloji, endeks hareketi) + bunlara etkisiyle makro (Fed, faiz, enflasyon, istihdam). Perakende/tüketim (Target, Walmart, Lowe's, Home Depot, TJX...), banka, sanayi, ilaç, konut, enerji/emtia ALAN DIŞI: tweet atılmaz. 13F'te yalnız fonun teknoloji/yapay zekâ/uzay hamleleri anlatılır; bu alanda anlamlı hamlesi olmayan fon atlanır.
- Grafik ekran görüntüsü atarsa teknik analiz tweet taslağı (Claude paylaşmaz); okunamayan değer uydurulmaz.
- KESİN KURAL 25 (Enes 17.11 16:51, "insanlar bizi haberlere ulaşmak için takip ediyor ama asıl takip ettiği şey bizim fikirlerimiz, olaylara dair düşüncelerimiz"): Haberi vermek yetmez; her haber ve veri tweetinin ağırlığı YORUMDUR (yaklaşık üçte biri haber, üçte ikisi düşünce). Okur tweeti bitirdiğinde şu sorulara cevap almış olmalı: (1) Bu ne demek, sade dille? (2) Neden şimdi önemli, büyük resimde neye işaret ediyor (büyüme, enflasyon, tüketici, şirket kârları, yapay zekâ döngüsü)? (3) Fed ne düşünür, faiz beklentisi nasıl değişir (FedWatch/vadeli fiyatlama, 2 kaynak)? (4) Piyasaya, sektörlere ve takip edilen hisselere etkisi ne? (5) Bizim net düşüncemiz ne? Makro veri tweeti TEK tweet olsa bile bu beşini içerir; ayrı 'sonuç' ve 'etki' tweeti yerine tek, yorumlu tweet. Bilanço rakam tweeti yorumsuz kalır ama 15 dk sonraki analiz tweeti bu beş soruyu cevaplar. Görüş etiketsiz, düz cümleyle (kural 11), al/sat yok, tahmin dili ölçülü. Şablon: invest/sablonlar.md bölüm 7.
- DETAYLI ANALİZ (kesin kural 45, Enes 18.11 07:40): bilanço sonrası analiz ve bir hisse üzerine her analiz/uzun görüş yazısı ÇOK DETAYLI ve ÇOK KAYNAKLI: 10-15 kısa paragraf, en az 6 bağımsız kaynak (en az 4 tür: şirket belgesi, görüşme, 2+ haber kuruluşu, 2+ analist kurumu, konsensüs/veri sitesi), 13 maddelik içerik sırası ve gönderim öncesi kontrol. Tam yöntem: `enes-bilanco-13f` skill'i "Detaylı analiz yazısı" bölümü. Enes'e mesajda kaynak listesi (link) verilir.
- ARAÇ KONTROLÜ ZORUNLU (kural 11-B, Enes 18.11 14:55: "benim görüşüm: ifadesini kullanmayacaksın, yasaklanmıştı"): HER Buffer create_post'tan önce metin `python3 invest/yasak.py <<'EOF' ... EOF` ile taranır; çıkış 1 (YASAK VAR) ise tweet ATILMAZ, düzeltilip yeniden taranır. Uzun analiz ve düzeltme tweetleri dahil; düzeltme cümlesi "Not:" ile değil düz cümleyle başlar.
- CÜMLE ORTASI ETİKET YASAK (Enes 18.11 17:26: "yine de yön net: vs kullanımları istemiyorum"): paragraf başı gibi cümle başında da iki noktayla açılan ara cümle yok ("Yine de yön net:", "Mesele şu:", "Fark şu:", "Tablo net:"); düz cümle kurulur. `python3 invest/yasak.py` her cümlenin ilk 6 kelimesini tarar.
- Enes'in portföyündeki hisseleri (DEVIR_TAM bölüm 1; şu an DOCN RKLB SITM AXON CBRS VRT AVGO, NBIS YOK) etkileyen büyük hareket varsa ayrıca kısa "ben olsam" notu.
- Her turda tweetten sonra portföy taraması: `python3 ta2.py DOCN RKLB SITM AXON CBRS VRT AVGO > /tmp/ta.txt` (pipe ile head kullanma, BrokenPipe) + Chrome bağlıysa TradingView okuma; önceki duruma göre değişiklik, ekleme fırsatı, azaltma işareti ya da portföy dışı fırsat varsa Enes'e "ben olsam" notu (dil ve yöntem `enes-portfoy-analiz`). Değişiklik yoksa mesaj zorunlu değil.
- KURAL 47 (Enes 18.11 18:07: "her tweeti attıktan sonra bunu bana, beni piyasada geliştirebilmek için açıklayacaktın, ne anlama geliyor vesaire, bana da öğretecektin"): her tweetten hemen sonra Enes'e "Paylaşıldı (SS:DD): TÜR" + tweet metni + ÖĞRETİCİ "Ne anlama geliyor?" (4-7 madde): (1) tweetteki teknik terimleri sade dille açıkla, (2) neden önemli, (3) benzer haberi kendisi görünce neye bakmalı (hangi satır, hangi kıyas, hangi tuzak), (4) Nasdaq / yapay zekâ teması / portföy bağlantısı, (5) izlenecek 1-2 somut şey. Kaynak ve tek kaynak notu ayrı bir satır.
3. `invest/DURUM.md`'yi güncelle (son 10 tweet, ticker saatleri, son 3 düzen, 13F sırası, bekleyenler), push. `python3 -c "import random;print(random.randint(20,40))"` ile gecikme; `send_later` adı "Otomatik paylaşım turu", mesaj = DEVIR_TAM kural 18'deki KISA ŞABLON (HESAP etiketi, bu turun konusu/sıradaki, son 3 düzen, ticker saatleri, bekleyen yayınlar). Uzun kural metni mesaja kopyalanmaz. 01:00 sonrasına düşerse 09:05.
- SABİT GÖREVLER (kural 15): tekrarlayan görev (create_trigger, cron, CRON_TZ=Europe/Istanbul): key levels + başlıklar 10:30 hafta içi, Pazar 20:00 takvim, Pazar 21:30 performans, çeyreklik 13F başlangıcı (15 Şubat, 16 Mayıs, 15 Ağustos, 15 Kasım 09:05), her gün 09:00 sabah kontrolü. Görev mesajları bağımsız ve tam yazılır (yeni oturumda ateşlenebilir). Rastgele aralıklı paylaşım turu zincir kalır; sabah kontrolü zincir koptuysa (son otomatik tur 60 dk'dan eski, 09:00-01:00) yeniden kurar ve Enes'e söyler.
- OKUMA (kural 18): turda DEVIR_TAM ve DEVIR_OZET BAŞTAN OKUNMAZ. Okunan: bu skill + `invest/DURUM.md` + `tail -n 30 DONGU.md` (+ takvim.md). DEVIR_TAM'dan yalnız gereken bölüm grep ile.
- Buffer tekrar kontrolü first 5. WebSearch varsayılan standard (extended yalnız son dakika ilk araması boşsa). Turda portföy taraması kısa ta2 çıktısıyla; tam (-v) yalnız teknik kontrol ve key levels. Kart Read kontrolü bir kez.
- GELECEK HAFTA (kural 20): Pazar 20:00 takvim görevi takvimden tek tweet + takvim kartı (en önemli 8-10 olay, gün + TSİ saat, beklenti 2 kaynak); tür TAKVIM. Aynı görev DONGU'da 7 günden eski satırları `invest/arsiv/`'e taşır.
## 13. Yeni içerikler ve yalnız doğrular kuralı (kesin kural 22-23, Enes 17.11 14:35)
- KARIŞIM: DURUM.md "İçerik karışımı" bölümü varsa konu seçimi ona uyar (Enes onaylı; Enes "karışım onay" yazınca rapordaki öneri oraya ve buraya işlenir).
Enes yeni bir kural verirse: `DEVIR_TAM.md`'ye kesin kural olarak (tarih + Enes'in sözü), `DEVIR_OZET.md`'ye bir satır, bölüm 18 kayıt tablosuna satır, `DONGU.md`'ye ENES satırı ekle, push et; bu skill'in güncellenmesini `propose_skills` (improvement) ile öner ve aynı değişikliği `invest/skills/` kopyasına da yaz.
## Ders sistemi (kesin kural 26, Enes 17.11 17:18 + 17:24)
- Tweet atınca `invest/performans_veri.csv`'ye satır (metrik boş; kaynak=sistem, kesin tür, görüş evet/hayır, düzen, Buffer id). Sabah 09:00 görevi metrikleri Buffer'dan doldurur.
- Ders yalnız `python3 invest/ders_analiz.py` ile çıkar: göreli skor (görüntülenme / önceki 7 gün medyanı), grup medyanı. Eşik: ≥8 tweet, ≥2 hafta, ≥%25 fark, haftalar aynı yön → ADAY; 3. hafta da tutarsa AKTİF (adet/karışım değişikliği Enes onayıyla, saat/kart/uzunluk gibi küçükler otomatik ve Pazar raporunda bildirilir). Tek viral tweet ders değildir; 12 saatten taze tweet ölçülmez.
- Çakışma: Enes talimatı > kesin kurallar > Enes onaylı ders > otomatik ders > aday > gözlem. Yeni bulgu eski dersle çelişirse eski hemen silinmez: ÇELİŞKİ işaretlenir, 1-2 haftalık A/B deney kurulur, kazanan kalır, kaybeden "Silinen dersler"e tarih ve gerekçeyle taşınır (Enes onaylı dersin yerine geçecekse Enes'e sorulur). Farklı kapsam (sezon, gün tipi) çatışma değildir, kapsamlı iki ders olur; dar kapsam genel dersi o kapsamda geçer. Eşit kanıtta yeni veri öncelikli.
- Her aktif ders 4 haftada bir yeniden test edilir; 2 kez tutmazsa silinir. En çok 15 aktif ders. Tweetlerin %10-15'i keşif (yeni tür/saat/biçim), DONGU'da "(keşif)".
- Pazar 21:30: `ders_analiz.py` + Enes'e "bu hafta öğrendiklerim" (rakamlı; eklenen, silinen, çatışan ders). Operasyon dersleri (hatalardan, O-xxx) metrikle değil hata günlüğüyle eklenir.
- Dersler kesin kuralları değiştirmez (al/sat yok, 2 kaynak, kural 23, 25); yalnız konu, saat, biçim, adet, kart tercihlerini değiştirir.
## 9. Periyot defteri (kesin kural 24, Enes 17.11 16:33)
Sohbet her gün değişebilir; yeni sohbet "en son ne zaman yapıldı, bu hafta kaç kez yapıldı" bilgisini hafızadan bilemez. Haftada/ayda/N günde bir ya da "en çok/en az N kez" kuralı olan her iş `invest/periyot.json` defterine göre yapılır, tahminle değil.
- Tur ve görev başında `python3 periyot.py durum` (UYGUN/BEKLE ve "YAPILMALI" olanlar). Tek iş: `python3 periyot.py kontrol <anahtar>` (çıkış 0 = uygun).
- İş yapılınca hemen `python3 periyot.py yap <anahtar> "<kısa not>"`, sonra commit + push (DONGU satırıyla aynı commit).
- Makro sözlük cümlesi: `python3 periyot.py sozluk "<Veri adı>"` hangi varyasyonu (A/B) kullanacağını söyler (14 gün tekrar yok); kullanınca `yap sozluk:<Veri>-<A|B>`.
- Karne yazınca `yap karne <hisse>`; kalibrasyon UYGUN olunca yapılır ve `yap kalibrasyon`.
- Sabit görevler (cron) hesaba bağlıdır, sohbet değişince silinmez; saatleri cron'dan gelir, "bu hafta/bu ay zaten yapıldı mı" kontrolünü periyot.py ile yapar. Devirde yalnız oturuma bağlı send_later zinciri yeniden kurulur.
- ETİKETLİ TEKRAR KONTROLÜ (17.11 21:35, Enes: "farklı sohbete geçince tarihleri bilemez, kalıcı çözüm"): "son N günde / son N kayıtta aynısı olmasın" kuralları da hafızadan değil periyot.json'dan: `python3 invest/periyot.py etiket kontrol <grup> <değer> <gün> [son_n]` (çıkış 0 = uygun), kullanınca `etiket yap <grup> <değer>`. Gruplar: aday (teknik analiz adayı, 5 gün), cerceve (uzun yazı çerçevesi, son 3 kayıt: `etiket kontrol cerceve B 0 3`), uzun_ticker (uzun yazı hissesi, 30 gün). Yeni benzer kural gelirse yeni grup açılır. Haftalık alt sınırı olan işler (uzun_gorus, egitici) `periyot.py durum`da "YAPILMALI" ya da geride kalınınca "ACIL BUGUN YAP" yazar; tur_basi.sh bunu her turda gösterir, tur o işi o gün planlar.
## Uzun görüş yazısı (kesin kural 32, Enes 17.11 21:13)
- Arada sırada (haftada 2-3, aralarında en az 2 gün; `python3 invest/periyot.py kontrol uzun_gorus`) tek uzun tweet. Örnek: Enes'in "GÜNCELLENMİŞ $NBIS DÜŞÜNCELERİM" metni (invest/ORNEK_UZUN_NBIS_Enes.txt), kalıp ORNEKLER.md bölüm 21, şablon sablonlar.md 20. Metin kopyalanmaz, yapısı alınır.
- Konu: portföy, ilgi listesi ya da büyük yapay zekâ/yarı iletken/bulut şirketi; tercihen duyarlılığın sert değiştiği, çok konuşulan bir hisse.
- Yapı TEK DEĞİL (Enes 17.11 21:30: "farklı yapılardan olabilir, hep aynı yaparsan hepsi aynı olur"): her yazı invest/sablonlar.md bölüm 20'deki 10 çerçeveden biriyle yazılır ve son 3 uzun yazıda kullanılan çerçeve tekrar edilmez (DURUM.md "Uzun yazı çerçeveleri"); aynı ticker 30 gün içinde yeni gelişme olmadan tekrar yazılmaz; başlık, paragraf sayısı (5-10), açılış ve kapanış her seferinde değişir. Çerçeveler: A) güncellenmiş düşünceler (duyarlılık dönüşü, NBIS örneği); B) boğa ve ayı (3'er argüman, rakamla, sonra tartımız); C) tek rakamın hikâyesi (şirketi tek metrikle anlatmak); D) iki şirket aynı soru (rakip kıyası); E) tez kontrolü (4-5 madde bugünkü verilerle; tutmayan eski tahmin anılmaz); F) kalabalığın gözden kaçırdığı tek nokta; G) değer zinciri (bir olayın tedarikçi, müşteri, rakip, enerji/altyapı üzerindeki etkisi); H) 12 aylık üç senaryo (kötü/baz/iyi, tetikleyiciler; hedef fiyat yok); I) yönetim ve sermaye dağıtımı (söyledikleri ve yaptıkları); J) tarihten benzer dönem (benzerlik ve farklar rakamla). DONGU satırına "çerçeve: X", performans_veri.csv konusuna "[X]" öneki (ders sistemi çerçeveleri ayrıca ölçer).
- Her rakam 2 kaynak. YASAK: al/sat tavsiyesi, "aldım / alım yapıyorum", pozisyon ve ağırlık, hedef fiyat, emoji, hashtag, link, soruyla bitirme, etiketli görüş girişi, deyim/mecaz (sade dil), tutmayan eski tahmin.
- Kart editoryal ya da panel; zaman 21-24 ya da 12-15; tür UZUN-GORUS (DONGU + performans_veri.csv; ders sistemi ayrıca ölçer). Yayından sonra `python3 invest/periyot.py yap uzun_gorus`.
## Kredi tasarrufu (kesin kural 28, Enes 17.11 17:41: "tüm talimatlar harfiyen çalışmaya devam edecek; hiçbir şey değiştirmeden, ekleyerek tasarruf sağla")
Bu bölüm HİÇBİR kuralı kaldırmaz ya da gevşetmez; aynı işi daha az araç çağrısı ve daha az okuma ile yapma yollarıdır. Çelişkide KURAL kazanır.
1. Tur başı tek çağrı: `bash invest/tur_basi.sh A` (git pull, hesap kilidi, DURDUR, saat, DURUM ilk 60 satır, DONGU son 30, son paylaşım saatleri, aktif + operasyon dersleri, periyot uyarıları, bugün/yarın takvimi, gündem, vadeli/faiz/dolar). Çıkış 2 = kilit, 3 = DURDUR → dur.
2. Kart yayını tek çağrı: `bash invest/yayinla_gorsel.sh g/<dosya>.jpg` (commit + pull --rebase + push + raw URL 200, 3 deneme). "OK" yazmazsa görselsiz tweet atılmaz.
   KURAL 77 (F-007, Enes 24.11 20:24): kart 'LOGO DOGRULANMADI' uyarısı verirse kart Read ile kontrol edilir; logo doğruysa `python3 invest/logo_dogrula.py ekle <T>`, yanlışsa logo/<T>.png silinir ve kart logosuz çizilir. Doğrulanmış liste logo/DOGRULANDI.txt.
   KURAL 78 (F-008, Enes 24.11 20:24): haber yazılmamış gün içi hareket tweete girmeden `python3 invest/fiyat_teyit.py <T> <ikinci_kaynak_%> "<kaynak>"` (ikinci kaynak WebSearch '<T> stock today' sonucu ya da haber); fark ≤0,5 puan net rakam, değilse 'civarı' + DONGU notu.
   KURAL 79 (F-009, Enes 24.11 20:29): günün ÇİFT sıradaki sistem tweetleri 'iddia açılışı' ile yazılır: ilk satır ≤12 kelime, birinci tekil şahıs ya da net hüküm, rakamla başlamaz; rakamlar ikinci paragraftan. Tek sıradakiler mevcut açılışla. kalite.py kaydet açılış tipini yazar; kayit.py --konu başına [A:iddia]/[A:normal]. A/B 08.12'ye kadar; iddia ≥%20 öndeyse tüm tweetlere geçer.
   KURAL 80 (F-010, Enes 24.11 20:29): günde 2-3 ALINTI tweet: büyük şirket/haber hesabının (RocketLab, nvidia, CNBC, Reuters vb.) önemli paylaşımına metnin sonuna https://x.com/i/status/<id> linkiyle (148-4-C; retweet metadata çalışmıyor); metinde haber tekrar edilmez, yalnız bizim ek verimiz (2 kaynak, kural 74) + kart. id yalnız WebSearch sonucundaki x.com/.../status/<id> bağlantısından; x.com'a girilmez, id tahmin edilmez, bulunamazsa normal tweet. Anthropic ya da siyasi hesap alıntılanmaz. --konu başına [ALINTI].
   KURAL 66-71 (24.11): sonuç takibi (skill enes-sonuc-takibi), geliştirme fikirleri (skill enes-gelistirme-fikirleri), Enes taslak 12-15 ve 21-24 (skill enes-taslak), bilanço başına en fazla 6 tweet ve veriyle dağılım, belirleyici kalem (skill enes-bilanco-13f). Ayrıntı KURAL_DIZINI.md.
   KURAL 75 (F-005, Enes 24.11 18:33): resmi kurum bültenindeki alt kalemler tek başına bültenden yazılabilir (manşet rakam ve beklenti yine 2 kaynak; skill enes-analiz-kalitesi).
   KURAL 76 (F-006, Enes 24.11 18:33): iş defteri kaydı `isler.py ekle <ID> "<ad>" <YYYY-AA-GGTSS:DD> "<ne>" [--ticker T] [--tur tur|test|tek]`; sıra ad → zaman. Betik tarihi doğrular, ad/zaman yer değiştirmişse düzeltir, tarih yoksa reddeder.
3. Tweet sonrası kayıt tek çağrı: `CS=<oturum linki> python3 invest/kayit.py --saat .. --tur .. --konu .. --duzen .. --buffer .. --dosya .. --gorus evet --dongu "<kaynaklar ve rakamlar>" [--hak serbest|ayrilan|yok] [--periyot sozluk:X-A]` → DURUM sayacı + KULLANILAN + Son 3 düzen + DONGU + performans.md + performans_veri.csv + periyot + commit/push. DONGU içeriği aynı ayrıntıda yazılır.
4. Bağımsız çağrılar paralel (WebSearch x2-3, Yahoo + git + periyot); gereken tüm ertelenmiş araçlar TEK ToolSearch'te.
5. Okuma ekonomisi: DEVIR_TAM ve skill kopyaları baştan okunmaz, `grep -n` ile ilgili satır; düzenlenen dosya tekrar okunmaz; büyük çıktılar dosyaya yazılıp python/jq ile süzülür (teknik kontrolde ta2 tam çıktısının tamamı yine okunur).
6. Arama ekonomisi: WebSearch önce "standard", "extended" yalnız zayıf/eski sonuçta; bir aramada iki kaynak çıktıysa ek arama yok; hazırlık turunda bulunan beklentiler yayın turunda yeniden aranmaz.
7. Chrome ekonomisi: önce `get_page_text`, olmazsa ekran görüntüsü; okumak için `scale: 0.5`, Enes'e gidecek görüntü tam çözünürlük + zoom; çoklu tıklama/gezinme `browser_batch` ile.
8. Buffer: tekrar kontrolü `list_posts first 5` metriksiz; metrikler yalnız sabah görevinde, sonuç dosyaya yazılıp işlenir.
9. Kart bir kez Read ile kontrol; bilinen sorunlu düzenler (skor/bento + logo) baştan seçilmez.
10. Enes'e mesajlar istenen bölümlerle (tweet + "Ne anlama geliyor?" 3-6 madde), tekrarsız.
11. Zincir mesajı kısa şablonla; her turda yalnız değişen bilgiler güncellenir.
## Paylaşım saati, günlük adet ve aralık (kesin kural 42, Enes 18.11 01:13 + 01:15 + 01:18) — eski saat/adet/aralık kurallarının yerine
- Tweet penceresi 11:00-02:00 TSİ; paylaşım günü 02:00'de biter. 02:00-11:00 tweet yok (istisna: saati belli bilanço/veri rakam yayınları ve bilanço detay tweetleri). 09:00 sabah kontrolü tweet atmaz; vadeliler 11:00 günün başlıkları tweetinde.
- Pazartesi-Cumartesi günde EN AZ 30, EN ÇOK 40 tweet (Enes istekleri ve bilanço tweetleri dahil; 40'ı yalnız Enes isteği aşabilir). Pazar: alt sınır yok, üst sınır Enes rakam verene kadar 40. Eski 12-15 ve 15 sınırları geçersiz.
- ARALIK SERBEST: tweetler arasında sabit aralık yok (1 dk da olabilir 1 saat de); eski 20 dk / 20-40 dk / seri aralıkları kaldırıldı. Aralığı haberin önemi/tazeliği, 30-40 hedefi ve kalan süre belirler; bir sonraki tur zamanını her turda Claude seçer.
- 18:00-21:00 arası tweet sınırı YOK (D-003 iptal, Enes 18.11 01:18).
- Otomatik tur 11:15'te başlar; her tur en az bir tweet atar. `tur_basi.sh` günün sayısını ve kalan süreyi rehber olarak gösterir. Kalite kuralları (2 kaynak, kural 23/25, tekrar yok, aynı ticker 3 saatte bir) aynen.
## Paylaşım saati, günlük adet ve aralık (kesin kural 42, Enes 18.11 01:13 + 01:15) — eski saat/adet/aralık kurallarının yerine
- Tweet penceresi 11:00-02:00 TSİ; paylaşım günü 02:00'de biter. 02:00-11:00 tweet yok (istisna: saati belli bilanço/veri rakam yayınları ve bilanço detay tweetleri). 09:00 sabah kontrolü tweet atmaz; vadeliler 11:00 günün başlıkları tweetinde.
- Pazartesi-Cumartesi günde EN AZ 30, EN ÇOK 40 tweet (Enes istekleri ve bilanço tweetleri dahil; 40'ı yalnız Enes isteği aşabilir). Pazar: alt sınır yok, üst sınır Enes rakam verene kadar 40. Eski 12-15 ve 15 sınırları geçersiz.
- ARALIK SERBEST: tweetler arasında sabit aralık yok (1 dk da olabilir 1 saat de). "Son paylaşımdan 20 dk geçmediyse paylaşma", "20-40 dk" gibi bütün eski aralık kuralları kaldırıldı. Aralığı haberin önemi/tazeliği, 30-40 hedefi ve kalan süre belirler; bir sonraki tur zamanını her turda Claude seçer. Birbirine bağlı konular aynı turda arka arkaya atılabilir.
- Otomatik tur 11:15'te başlar; her tur en az bir tweet atar. `tur_basi.sh` günün sayısını, kalan süreyi ve ortalama gereken aralığı rehber olarak gösterir. Kalite kuralları (2 kaynak, kural 23/25, tekrar yok, aynı ticker 3 saatte bir) aynen.
## Paylaşım saati ve günlük adet (kesin kural 42, Enes 18.11 01:13) — eski saat/adet kurallarının yerine
- Tweet/tur penceresi 11:00-02:00 TSİ; paylaşım günü 02:00'de biter. 02:00-11:00 tweet yok (istisna: saati belli bilanço/veri rakam yayınları ve bilanço detay tweetleri). 09:00 sabah kontrolü tweet atmaz; 09:05 vadeli tweeti kaldırıldı, vadeliler 11:00 günün başlıkları tweetinde.
- Pazartesi-Cumartesi günde EN AZ 30, EN ÇOK 40 tweet (Enes istekleri ve bilanço tweetleri dahil; 40'ı yalnız Enes isteği aşabilir). Pazar: alt sınır yok, üst sınır Enes rakam verene kadar 40. Eski 12-15 (D-002) ve 15 sınırı geçersiz; 18-21 arası en çok 2 korunur, 30'un altında kalma riski varsa 4'e kadar.
- Otomatik tur 11:15'te başlar, turlar arası rastgele 18-28 dk, her tur bir tweet atar (değerli haber yoksa menü: eğitici, karşılaştırma, bir yıl önce, 13F, uzun görüş, analist notu, içeriden alım, sektör, emtia/dolar/kripto). `tur_basi.sh` günün sayısını, kalan süreyi ve gereken tempoyu gösterir; gerekirse aralık 12-15 dk'ya iner. Kalite kuralları (2 kaynak, kural 23/25, tekrar yok, aynı ticker 3 saatte bir) aynen.
## Teknik analiz yok (kesin kural 37, Enes 17.11 22:17)
- Claude kendi teknik analizini yapmaz: 18:00/23:30 teknik kontroller, TradingView, ekran görüntüleri, göstergeler, çizimler, key levels seviyeleri ve turlardaki ta2 taraması kaldırıldı. Bu skill'de teknikle ilgili eski satırlar geçersizdir.
- 18:00 ve 23:30 analiz görevleri YOK (kesin kural 44, 18.11); 10:30 seviyesiz "günün başlıkları"; turlarda portföy haber taraması.
## Enes'in teknik analizinden tweet (kesin kural 38, Enes 17.11 22:30: "artık teknik analizi ben sana atacağım, sen de tweet yazım kurallarına bakıp sade dilde, mecaz kullanmadan yazacaksın ve bana tweeti yollayacaksın")
- Enes teknik analizini (metin, sesli not ya da grafik) atınca Claude kendi analizini yapmaz, gösterge/seviye eklemez, Enes'in seviye ve görüşlerini değiştirmez; yalnız tweet diline çevirir.
- Yazım kuralları aynen: sade cümle; deyim/mecaz yok ("hikâye değişir", "resim bozulur", "asıl sınav", "kapı açılır" yerine "69'un altında günlük kapanış gelirse düşüş devam edebilir"); terimler sade (FVG = boşluk, order block = alıcıların daha önce toplandığı bölge); etiketli giriş ve "X şu:" yok; emoji, hashtag, mention, link yok; soruyla bitmez; okura emir kipi ve al/sat tavsiyesi yok; portföy/tutar/ağırlık yok.
- Okunamayan değer uydurulmaz; eksik ya da çelişkili bir şey varsa Enes'e tek cümle not.
- Çıktı: Enes'e SendUserMessage ile kopyalanmaya hazır tweet (gerekirse 1 kısa alternatif). Claude PAYLAŞMAZ, Buffer'a göndermez. DONGU'ya "- SS:DD ENES-TA-TASLAK: <ticker>".
## Teknik analiz yok (kesin kural 37, Enes 17.11 22:17: "teknik analize bakmıyoruz bir daha, onunla alakalı her şeyi kaldır, onun yerine temel analize daha da yoğunlaş")
- Kaldırıldı: 18:00/23:30 teknik kontroller, TradingView ve ekran görüntüleri, teknik tweet taslakları, gösterge rotasyonu, çizimler, ta_ek ve seviye karnesi, key levels tweetindeki destek/direnç, turlardaki ta2 portföy taraması. ta2.py/ta_ek.py kullanılmaz. Bu skill'de teknikle ilgili eski satırlar geçersizdir.
- 18:00 ve 23:30 analiz görevleri YOK (kesin kural 44, 18.11; karne, tez kartı, ben olsam notları turlarda aynen sürer). 10:30 görevi seviyesiz "günün başlıkları" tweeti + takvim + hazırlık/yayın görevleri.
- Turlarda tweetten sonra 7 portföy hissesinde haber/8-K/Form 4/analist taraması; teze dokunan gelişme varsa Enes'e kısa "ben olsam" notu (değerleme bölgesi + tez durumu).
## Her şey bu sohbete (kesin kural 29) ve sistem tutarlılığı (kesin kural 36)
- Sabit görevler bu sohbette send_later zinciri: çalışınca İLK İŞ `python3 invest/sonraki.py <anahtar>` → aynı mesajla send_later (aynı adlı bekleyen varsa kurma), sonra `invest/gorevler/_ORTAK.md` + `invest/gorevler/<anahtar>.md`.
- Günlük adet: sistem tweeti günde en çok 15 (`periyot.py kontrol tweet_gunluk`), 18-21 en çok 2; Enes'in o güne verdiği adet kuralı varsa o geçerli. Bugünlük blok yalnız kendi tarihinde (gün 01:00'de biter).
- Skill ile `invest/skills/` kopyası çelişirse kopya geçerli.
- 60 dk içinde YAYIN görevi varsa ağır görevler yayından 15 dk önce biter.
## Sistem tutarlılığı (kesin kural 36, Enes 17.11 21:46)
- TUR ve ADET: otomatik tur 20-40 dk aralıkla döner ama tweet atma kararı D-002/D-003'e bağlıdır: sistem tweeti günde en çok 15 (`python3 invest/periyot.py kontrol tweet_gunluk`), 18-21 arası en çok 2. Hedef dolduysa ya da değerli konu yoksa tur paylaşmadan geçer, zamanı karne/aday/uzun yazı hazırlığına kullanır. Enes'in o güne verdiği adet kuralı varsa o gün o geçerli. Enes'in istediği tweetler ve bilanço/veri yayınları her zaman atılır. `tur_basi.sh` "BUGUN SISTEM TWEETI" satırı sayıyı gösterir; `kayit.py` sayacı otomatik artırır.
- GÜNE ÖZEL BLOK: DURUM.md "BUGÜNLÜK KURAL" bloğu yalnız başlığındaki tarihte geçerli (paylaşım günü 01:00'de biter); kayit.py başka günde sayacı düşürmez; 09:00 sabah kontrolü eski bloğu siler.
- SKILL ile KOPYA: bu skill ile `invest/skills/` kopyası ya da DEVIR_TAM kesin kuralları çelişirse kopya ve en yeni kesin kural geçerli; şüphede ilgili bölüm grep ile okunur.
- GÖREV ÇAKIŞMASI: tek oturum sırayla çalışır; 60 dk içinde bilanço/veri YAYIN görevi varsa ağır görev (teknik analiz, karne, uzun yazı) yayından en az 15 dk önce bitecek şekilde kısaltılır; kapanış gibi kısa görevler 10 dk içinde biter.
- KART: isi ve siralama 17.11'de düzeltildi (siralama negatif değer çizer, isi logoya çarpan ticker yazısını gizler; LOGO_BUYUT 1.8 korunur). Her kart Read ile kontrol.
- ÖLÇÜM FARKI: ta2.py ile TradingView arasında %2'den büyük fark varsa TradingView esas; DONGU'ya "TA-FARK".
- PAZAR DENETİMİ: performans raporundan sonra zincirler (sonraki.py hepsi vs list_triggers), DURUM.md boyu (100 satır üstü arşive), HATA_GUNLUGU
## KURAL 85 — Hisse-tahvil ayrışma ölçüsü (Enes 25.11.2026 18:02)
- Her tur başında `tur_basi.sh` içinden `python3 invest/ayrisma.py --sessiz` çalışır (Nasdaq 100 % vs 10Y faiz bp, Yahoo canlı).
- SİNYAL: NDX <= −%1 ve 10Y <= −3 bp -> satış faizle açıklanmıyor; turun 1. tweet adayı risk tweeti. TERS SİNYAL: NDX >= +%1 ve 10Y >= +5 bp -> büyüme iyimserliği tweeti adayı.
- Aynı gün aynı sinyal için en çok 1 tweet. Yazım somut (hangi hisse, ne kadar, kaç bp). Kart haber_dosya.
## KURAL 86 — Beğeni + profesyonellik paketi (Enes 25.11.2026 18:05 'HEPİSİ KABUL', 18:08 sayı düzeltmesi)
Veri (351 tweet): sistem ort. 2,3 beğeni, Enes 5,8, portföy 12,7, eğitici 5,8.
- (a) GÜNLÜK SAYI: HAFTA İÇİ EN AZ 18, EN ÇOK 26 sistem tweeti; HAFTA SONU (Cmt-Paz) EN ÇOK 10, alt sınır yok. Eski 30-50 / 30-40 / Pazar 10 sayıları GEÇERSİZ. Tur aralığı 20-35 dk, turda 1 tweet (güçlü konu varsa 2). 18'in altı ancak 02:00'de güçlü konu kalmadıysa, DONGU'ya gerekçe. kalite.py hafta içi 26, hafta sonu 10'da durdurur.
- (b) ENES SESİ: ilk satır Enes'in birinci tekil, iddialı, somut tonunda (54-F'ye takılmadan); kibir/hakaret yok.
- (c) PORTFÖY DOSYASI günde 2: Enes'in hisselerinden derin tweet + kart3 dosya; öncelik 13:00 ve 20-23.
- (d) AKŞAM EĞİTİCİ günde 1 (20-23): 'X nedir, neden önemli, bugün nerede', güncel olaya bağlı.
- (e) SAAT: en güçlü tweetler 13, 17, 20-23; 10, 15, 19 ve 00-01 yalnız zorunlu/son dakika.
- (f) KISA VE TEK FİKİR: ilk satır en çok 12 kelime, en çok 3 farklı rakam (5 üstü hata), en çok 3 paragraf; fazla rakam karta (kalite.py denetler; bilanço rakam/olaylar/keylevels muaf).
- (g) HAFTALIK KARNE Cumartesi 20:25 sabit görev `karne` (gorevler/karne.md): YALNIZ TUTAN yorumlar paylaşılır (Enes 18:06); tutmayanlar yalnız DONGU iç notu, isabet oranı yazılmaz; tutan 2'den azsa atılmaz.
- (h) GÜNCELLEME: 2 saatte 2.000+ gösterim ya da 15+ beğeni alan tweete yeni veri gelirse 20-60 dk içinde kısa güncelleme ('Saat SS:DD tweetine güncelleme:'), günde en çok 2.
- Ölçüm: 2 hafta, performans_veri.csv sistem beğeni ortalaması 2,3'ten yukarı.
## KURAL 85 — Hisse-tahvil ayrışma ölçüsü (Enes 25.11.2026 18:02)
- Her tur başında `tur_basi.sh` içinden `python3 invest/ayrisma.py --sessiz` çalışır (Nasdaq 100 % vs 10Y faiz bp, Yahoo canlı).
- SİNYAL: NDX <= −%1 ve 10Y <= −3 bp -> satış faizle açıklanmıyor; turun 1. tweet adayı risk tweeti. TERS SİNYAL: NDX >= +%1 ve 10Y >= +5 bp -> büyüme iyimserliği tweeti adayı.
- Aynı gün aynı sinyal için en çok 1 tweet. Yazım somut (hangi hisse, ne kadar, kaç bp). Kart haber_dosya.
## KURAL 86 — Beğeni + profesyonellik paketi (Enes 25.11.2026 18:05 'HEPİSİ KABUL')
Veri (351 tweet): sistem ort. 2,3 beğeni, Enes 5,8, portföy 12,7, eğitici 5,8.
- (a) GÜNLÜK TAVAN 20 sistem tweeti (eski 30-50 hedefi kalktı). Hedef 15-20 güçlü tweet; zayıf konu varsa tur tweetsiz biter. kalite.py 20'de durdurur.
- (b) ENES SESİ: ilk satır Enes'in birinci tekil, iddialı, somut tonunda (54-F'ye takılmadan); kibir/hakaret yok.
- (c) PORTFÖY DOSYASI günde 2: Enes'in hisselerinden derin tweet + kart3 dosya; öncelik 13:00 ve 20-23.
- (d) AKŞAM EĞİTİCİ günde 1 (20-23): 'X nedir, neden önemli, bugün nerede', güncel olaya bağlı.
- (e) SAAT: en güçlü tweetler 13, 17, 20-23; 10, 15, 19 ve 00-01 yalnız zorunlu/son dakika.
- (f) KISA VE TEK FİKİR: ilk satır en çok 12 kelime, en çok 3 farklı rakam (5 üstü hata), en çok 3 paragraf; fazla rakam karta (kalite.py denetler; bilanço rakam/olaylar/keylevels muaf).
- (g) HAFTALIK KARNE Cumartesi 20:25 sabit görev `karne` (gorevler/karne.md): YALNIZ TUTAN yorumlar paylaşılır (Enes 18:06 'tutmayanları paylaşma sadece tutanlar'); tutmayanlar yalnız DONGU iç notu, isabet oranı yazılmaz; tutan 2'den azsa atılmaz.
- (h) GÜNCELLEME: 2 saatte 2.000+ gösterim ya da 15+ beğeni alan tweete yeni veri gelirse 20-60 dk içinde kısa güncelleme ('Saat SS:DD tweetine güncelleme:'), günde en çok 2.
- Ölçüm: 2 hafta, performans_veri.csv sistem beğeni ortalaması 2,3'ten yukarı.
## KURAL 85 — Hisse-tahvil ayrışma ölçüsü (Enes 25.11.2026 18:02 kabul)
- Her tur başında `tur_basi.sh` içinden `python3 invest/ayrisma.py --sessiz` çalışır: Nasdaq 100 % değişimi ile 10 yıllık faizin (^TNX) bp değişimi, Yahoo canlı.
- SİNYAL: NDX <= −%1 ve 10Y <= −3 bp (hisse ve faiz birlikte düşüyor) -> satış faizle açıklanmıyor; o turun 1. tweet adayı büyüme/risk tweeti.
- TERS SİNYAL: NDX >= +%1 ve 10Y >= +5 bp -> büyüme iyimserliği tweeti adayı.
- Aynı gün aynı sinyal için en çok 1 tweet (ilk görüldüğünde); sonrası yalnız belirgin değişimde.
- Yazım 54-F: soyut 'X'in yansıması / genel kaçış' YOK; somut yaz: hangi hisseler, ne kadar, faiz kaç bp.
- Rakam tek kaynaksa 'civarı' (kural 78) ya da 2. kaynak (CNBC/Investing).
- Kart: haber_dosya (Nasdaq 100 + 10Y/2Y vadeli mini grafik, bugün 5 dk). ve TA-FARK tekrarları (O-xxx dersi), skill kopyası ile DEVIR_TAM kural numarası uyumu; Enes'e 3-5 madde.


## KURAL 122-B (Enes 29.11 11:21: "1000 kere mi söyleyeceğim sana böyle ibareler kullanma")
YASAK: "Piyasa bunu X diye fiyatlıyor. Ben aynı fikirde değilim." ve aynı ailenin her biçimi: "ben aynı fikirde değilim", "farklı düşünüyorum", "benim ayrıştığım yer", "piyasa/konsensüs şöyle diyor. ben değil" iki cümlelik karşıtlık kurgusu.
Neden: okura yapay, ezber bir karşıtlık gibi geliyor; 113-D farklı görüş uyarısını kapatmak için kurulan kalıp buydu.
Yerine: görüşü gerekçesiyle TEK düz cümlede söyle. Örnek: "Hiper ölçekleyiciler capex rehberini kesmedikçe bu düşüşün temelde bir karşılığı yok." / "Tahminlerde indirim yok ama hisse %26 düştü, bu bana pozisyon boşaltması gibi geliyor."
113-D/113 bölümlerindeki "Piyasa ... fiyatlıyor, konsensüs ..., benim ayrıştığım yer" örnekleri bu kuralla GEÇERSİZ; içerik (rakam, kıyas, tetik) sürer, kalıp kullanılmaz.
Kontrol: yasak.py 122-B satırları engeller; kalite.py uyarısı bu kalıpla kapatılamaz.
DERS (süreç): kalite uyarısını kapatmak için metne kalıp cümle EKLEME; uyarı olgu ya da gerekçeyle karşılanmıyorsa uyarıyı bırak, tweet yine GEÇTİ ise atılır.

## KURAL 126 GÜNCELLİK (30.11 Huang hatası)
Tweette kişi/rol/şirket durumu (CEO, istifa, iade, dava, satın alma, yasak) geçiyorsa o gün güncel arama zorunlu; kaynak 3 günden eskiyse o cümle atılmaz. DONGU: guncel: <tarih>.

## KURAL 128 (Enes 30.11 20:50)
Mecaz yok: "gündeme gelir, sarsıntı, sınav, nefes, fırtına, yakıt, çıta, fren, yol haritası" gibi ifadeler yasak. Teknik tweet düz: seviye, ortalama, RSI, kapanış, destek/direnç. Kart ve grafik başlıkları da düz.

## KURAL 109-B (Enes 30.11 20:56 onay, 14 gün deneme)
Şirket adı ilk geçişte "Nvidia ($NVDA)" biçiminde bir kez yazılabilir (Türkçe arama görünürlüğü); sonraki geçişler yalnız $TICKER. Konuya [ADTICKER].

## KURAL 133 SORU KALIBI (Enes 30.11 21:09)
Patlayan "basit ama derin soru" tweetleri (K111) kendi sözümüzle soru olarak atılabilir: kalıp SORU, soruyla bitebilir, görsel yok. Cevap ertesi gün kartlı ayrı tweet (yanıtlardaki iyi tahminlerle).

## KURAL 134 (30.11)
Tur önce gorevler/tur_kisa.md + ornekler.md ile yazılır; kural değişikliği öncesi `python3 invest/kapi_test.py` KAPI TEST TAMAM; tur başında `python3 invest/durum.py`.

## KURAL 116-B / 86-U (30.11)
UZUN ve TEZ türünde teknik öğeler (ortalama, RSI, seviye) temel analizle birlikte kullanılabilir; UZUN uzunluk tavanı 4000 karakter.

## KURAL 136-137 (30.11 22:22, Enes onayı)
- Kapı rakamı kaynakta arar (alt_veri/arama_ozet.md, fiyat önbelleği, kart rakamları) ve kart-metin uyuşmazlığını durdurur.
- İlk satır: iki açılış yaz, insan_puan ile seç.
- Toplu tur: turda 2-3 tweet zamanla, sonraki tur 60-90 dk. Enes son 20 dk aktifse tur 30 dk ertelenir (`enes_aktif.py kontrol`).
- Fiyat yalnız `python3 invest/fiyat.py`. Zayıf sabit zincir Pazar `zincir_karne.py uygula` ile seyrekleşir.
- Enes'in onayladığı her şey aynı turda repoya (KURAL_DIZINI + görev + yetenek) yazılır; başka sohbet/hesap oradan uygular.

## KURAL 138 (30.11 22:26)
Tur başında `invest/gorevler/tur_kisa.md` GÜNLÜK ZORUNLULAR uygulanır: AKIS ≥1 kartlı, TA-STİL ≥2, UZUN denemesi, alıntı + 48 saat kendi alıntı, ilk saat ölçümü (`ilk_saat.py`), yanıt cevap taslakları, çeşitlilik, Enes tweetlerinden öğrenme. Enes tercihlerinin güncel listesi `invest/TERCIHLER.md` 30.11 bloğu; aynı konuda KURAL_DIZINI en yeni satırı geçerli.

## KURAL 140 — UNUSUAL WHALES BAĞLAYICISI (Enes 01.12 08:11 bağladı)
Bu sohbette `mcp__unusual__*` araçları varsa opsiyon akışının BİRİNCİL kaynağı budur (gerçek zamanlı, 30.11 testi: MRVL bugünkü veri geldi). X'teki 10 akış hesabı ikincil: fikir ve teyit için.
- Günün aday listesi: `get_flow_alerts` (order=premium, newer_than=bugün, issue_types Common Stock, min_premium 500000) + `get_options_screener` (volume_greater_oi, min_premium).
- Hisse derinliği: `get_flow_per_expiry` (vade bazında call/put primi, ask/bid tarafı), `get_flow_per_strike`, `get_option_trades` (tek vade), `get_dark_pool_trades`, `get_gex_levels`, `get_max_pain`, `get_implied_volatility_term_structure`.
- Bilanço: `get_upcoming_earnings`, `get_earnings_history` (geçmiş bilanço hareketleri), ATM straddle için `get_atm_chains`.
- UW kuralı: hacim açık pozisyon değildir; OI değişimi ertesi sabah teyit edilir; teyitsizse "yeni pozisyon" deme, "hacim" de. Ask tarafı = alıcı ağırlıklı, bid tarafı = satıcı ağırlıklı.
- Kaynak satırı: "Unusual Whales verisi". Rakamlar arama_ozet.md'ye (136-A). Kart zorunlu (121-K).
- Kredi: UW sorgusu web aramasından ucuz ve kesin; akış ve bilanço beklenti tweetlerinde web araması yerine önce UW.
- Araçlar yoksa (yeni hesap, bağlantı kopuk): eski yol (X akış hesapları + akis_tara) ve Enes'e "Unusual Whales bağlayıcısını claude.ai/settings/connectors'tan yeniden ekle (https://mcp.unusualwhales.com, Unusual Whales girişi)" notu.

## KURAL 139 (01.12 gece özeti, veri)
KALDIRILDI (Enes 01.12 13:28: 'kaldır bu sınırlamayı'). Saat başı tweet sınırı yok; yalnız aynı dakikaya iki tweet konmaz.

- KURAL 148-4-B (148-4-C ile güncellendi: retweet metadata hiç kullanılmaz) ALINTI + GÖRSEL BİRLİKTE OLMAZ (01.12 13:32 Enes: 'alıntılamamışsın'): Buffer'da metadata.twitter.retweet.id ile birlikte görsel (assets) gönderilince X'te tweet ALINTI OLMADAN, normal kartlı tweet olarak çıkıyor (NVDA cevap tweeti 6b0ea1ff). Kural: alıntı tweetlerinde assets BOŞ (kart yok; alıntılanan tweetin kartı görünür). Kart şartsa alıntı yerine kartlı tweet at ve metinde 'dünkü tweetimde' gibi bağ kur. Hikâye zinciri, 48 saat kendi alıntı, OI teyidi, karne alıntıları buna uyar.

- KURAL 148-4-C ALINTI = METNİN SONUNA LİNK (01.12 13:34 Enes: 'yine alıntılayamamışsın'): X API'de quote_tweet_id yalnız Enterprise planında çalışıyor; Buffer metadata.twitter.retweet.id ile atılan tweet görselli de görselsiz de ALINTI OLMADAN çıkıyor (6b0ea1ff, 6b0ea274). Kural: alıntı tweetlerinde metadata.twitter.retweet KULLANILMAZ; metnin en sonuna boş satırdan sonra 'https://x.com/i/status/<ID>' yazılır, X bunu alıntı olarak gösterir. Assets boş kalır (link + görsel olursa alıntı kartı çıkmaz). Kural 80, 86-h, 148-4-B ve tüm alıntı görevleri buna uyar. DOĞRULANDI (01.12 13:36 Enes: 'şimdi oldu'): link yöntemi X'te alıntı olarak görünüyor. KESİN: Buffer'da metadata.twitter.retweet ASLA kullanılmaz (ne alıntı ne retweet için).

- KURAL 149 NET YÖN (Enes 01.12 14:38: 'okuyucu hiçbir şey öğrenmemiş... hazıra konuyor, bir yön istiyor, direkt görüş istiyor... onların psikolojisini bilerek hazırla'): Takipçi 'bana tek hisse söyle' diyen, hazıra konmak isteyen kitle. HER analiz/akış/veri tweeti: (1) İLK SATIR yönü söyler: hangi taraftayım (yükseliş/düşüş/bekle) ve konu ne, ör. '$MU'da büyük para 2027'ye yükseliş oynuyor, ben de aynı taraftayım.' (2) Ortada veri 1-2 cümle. (3) tek temel gerekçe, doğrudan cümleyle (giriş kalıbı YOK: 'Gerekçem basit.', 'Sebebi şu.', 'Nedeni basit.' gibi AI kalıpları yasak, Enes 01.12 14:40) (ör. yıllık kârın kaç katı, yani ...). (4) [154 ile değişti] tezi hızlandıran ya da bozan tek seviye + görüş; kişisel işlem cümlesi Enes'e sorulmadan yok. YASAK: 'akış tek yönlü değil', 'sabır ister', 'iki ihtimal de var' gibi yönsüz, okuru boşlukta bırakan kapanış; veri yığıp hüküm vermemek. SINIR (değişmedi): 'alın/satın' emri, fiyat hedefi vaadi yok; yön Enes'in kendi duruşu ve davranışıyla anlatılır. Örnek: MU 01.12 14:39 (6b0eb200) eski yönsüz versiyon 6b0e75ce yerine.

- KURAL 150 YENİDEN ATMA KİLİDİ (Enes 01.12 14:58: 'daha önce onla alakalı bir şey atmıştın, bana sil demedin, sildiğime bakmadın; emin olmadan yapmayacaksın'): Enes bir tweeti düzelttirdiğinde ya da 'yeniden yaz' dediğinde: (1) yeni metni ÖNCE sohbete TASLAK olarak gönder, (2) 'eskisini sil, sildim de, sonra atarım' de, (3) Enes 'sildim' / 'sil sen gönder' / 'at' demeden Buffer'a GÖNDERME. X'i biz göremiyoruz, silinip silinmediğini ancak Enes'in sözüyle biliriz; emin değilsen atma. Kapı: tekrar_kontrol.py son 24 saatte aynı $TICKER + 2 ortak rakam görürse DUR; yalnız Enes 'sildim' dediyse ESKI_SILINDI=1 ile geçilir. AYRICA: Enes bir ifadeyi 'AI ibaresi' diye işaretlediyse o ifade içeren metin artık hiçbir yerde gönderilmez; kapıya eklenmeden ve taslak yeniden kontrol edilmeden yeni tweet yok.

- KURAL 151 GÖRSEL YÖNÜ (Enes 01.12 15:00-15:01: 'görsellerimizi hiç beğenmiyorum', seçim 'grafik ağırlıklı', örnek hesaplar Shay Boloor, Serenity (@aleabitoreddit), Wall St Engine, J_tradezZ): Hisse tweetlerinde varsayılan kart kart5.grafik: logo + $T + son fiyat/değişim, yön etiketi (kural 149), en çok 2 satır başlık, kartın yarısı gerçek mum grafiği (sağda fiyat ekseni, hacim, 200g ort., en çok 2 seviye, son fiyat etiketi), altta 3 kilit rakam kutusu. Bu hesapların ortak çizgisi: süssüz, bilgi yoğun, gerçek grafik ve tablo; dekoratif serif/editoryal kart yok. Onların görselleri KOPYALANMAZ, yalnız sadelik ve bilgi yoğunluğu örnek alınır. kart4 editoryal kartlar yalnız grafiği olmayan veri (endeks anketi vb.) için ve kart5 çizgisine taşınana kadar. Kart rakamları metinle birebir (136-B).

- KURAL 151-B ÖRNEK HESAP GÖZLEMİ (Enes 01.12 15:14 ekran kaydı: Wall St Engine, Shay Boloor, Enrich Trades): bu hesaplar TASARLANMIŞ YAZILI KART KULLANMIYOR. Görsel türleri: (1) beyaz zeminli 'uygulama ekranı' fiyat grafiği: şirket adı + logo, büyük fiyat, yeşil/kırmızı değişim satırı, çizgi grafik, dönem sekmeleri (kart6.app_grafik); (2) haber tweetinde şirket logoları yan yana karo, yazısız (kart6.logo_cift); (3) teknik tweette beyaz zeminli mum grafik + çizilmiş seviye/trend (kart6.mum_beyaz); (4) portföy/liste için düz tablo ekran görüntüsü tadında tablo. Yorum, yön ve rakamlar METİNDE; görselde başlık cümlesi, yön etiketi, süs yok. Metin biçimi: Wall St Engine haberde BÜYÜK HARFLİ tek satır manşet + madde işaretli rakamlar (bilanço: kalem, gerçekleşen, (Beklenti X) 🟢/🔴); Shay 'Bence ...' ile başlayan net görüş + 2-3 kısa paragraf. Varsayılan: hisse/fiyat tweeti -> kart6.app_grafik; haber/ortaklık -> kart6.logo_cift; TA -> kart6.mum_beyaz; bilanço önizleme/çoklu kıyas -> kart5.tablo. kart4 editoryal kartlar emekli. Bu kurala Enes onayı sonrası geçilir (01.12 15:20 örnekler gönderildi).

- KURAL 151-C GÖRSEL SİSTEMİ ONAYLI (Enes 01.12 15:21: 'bunları beğendim'): 151-B geçerli ve VARSAYILAN. (a) LOGO: her şirketin KENDİ logosu `logo_hq.py` ile (sıra: simple-icons resmi vektör + marka rengi -> nvstly ticker PNG -> eski logo/). Evrenin 94 hissesi + portföy indirildi; eksik: SNDK ONTO FN RBRK IRDM KRMN FLY CBRS (Enes dosya atarsa logo_hq/<T>.png). Uydurma/çizilmiş logo yok; logo yoksa logo karosu kullanılmaz. (b) FİYAT GRAFİĞİ: kart6.app_grafik, gerçek Yahoo verisiyle birebir; atmadan önce son fiyat ikinci kaynakla (UW ohlc ya da haber) kontrol, tutmazsa atma. (c) TEKNİK ANALİZ TWEETİ (141-G ile): teknik yorum YALNIZ Enes'in TA hesaplarından / X'teki en çok beğenilen ve en doğru TA tweetlerinden alınır; o tweetteki çizimin AYNISI ya da çok benzeri (aynı seviyeler, aynı trend çizgisinin başlangıç-bitiş noktaları, aynı formasyon) bizim gerçek verili beyaz mum grafiğimize (kart6.mum_beyaz seviyeler/trend) çizilir. Onların görseli kopyalanmaz ve hesap adı anılmaz (rakip büyütülmez); seviyeler kendi grafiğimizde veriyle doğrulanır, tutmayan seviye çizilmez. Kaynak tweet bulunamazsa TA tweeti atılmaz. (d) HABER/ORTAKLIK: kart6.logo_cift resmi logolarla. (e) BİLANÇO KIYASI: kart5.tablo. (f) KİŞİ FOTOĞRAFI KULLANILMAZ (gerçek kişi fotoğrafı indirilip görsele konmaz, ünlü olsa da); kişi haberinde şirket logosu + sözü metinde. (g) Görselde yorum/başlık cümlesi yok; yön ve yorum metinde (149). kart4/kart5.grafik editoryal kartlar emekli.

- KURAL 152 KULLANICI ADI (Enes 01.12 15:25: 'kullanıcı adımı yanlış yazmışsın, bir daha aynı hatayı yapma'): Enes'in X kullanıcı adı @eufinans (ad: Enes Uludağ). 'EnesInvestUS' yalnız iç proje/dosya adı; hiçbir görselde, metinde, imzada kullanıcı adı olarak YAZILMAZ. Kartlar kullanıcı adını yalnız invest/hesap.py KULLANICI'dan alır; kapı metinde @EnesInvestUS görürse DURDURUR. Yeni hesap devrinde hesap.py güncellenir.

- KURAL 153 TA YALNIZ ENES EKRAN GÖRÜNTÜSÜYLE (Enes 01.12 15:28): teknik analiz tweeti YALNIZ Enes'in sohbete attığı TA ekran görüntüsünden hazırlanır: görseldeki seviye, trend çizgisi ve formasyon kart6.mum_beyaz ile kendi gerçek grafiğimize aynen/çok benzer çizilir, Enes'e taslak + kart gönderilir. Sistem (tur, sabah analizi, sabit görevler) kendi başına TA tweeti ATMAZ ve X'te TA hesabı TARAMAZ; 141-G'nin 'X'ten TA bul' kısmı ve 151-C(c) bununla DEĞİŞTİ. TA-STİL günlük kotası kaldırıldı. X araması (WebSearch allowed_domains x.com/twitter.com, X_NABIZ yöntemi) yalnız TEMEL içerik için: Enes'in önerdiği hesaplar Shay Boloor (@StockSavvyShay), Serenity (@aleabitoreddit), Wall St Engine (@wallstengine) ve diğer temel analiz hesapları; haber, bilanço, değerleme, tedarik zinciri fikri. Fikir kendi cümlemizle, 2 kaynakla, hesap adı anılmadan.

- KURAL 154 KİŞİSEL İŞLEM SORULUR (Enes 01.12 16:24: 'Nasdaq'ta yeni poz bekletiyorum diye paylaşmışsın, bunu bilemezsin, bu tarz şeyleri bana soracaksın'): Enes'in kendi işlemi, pozisyonu ya da portföy davranışı (alıyorum, ekledim, satmıyorum, bekletiyorum, küçültüyorum, nakitte duruyorum, pozisyon açtım...) Enes'e SORMADAN ASLA yazılmaz. Yön (149) GÖRÜŞ olarak yazılır: 'bence', 'yükseliş tarafındayım', 'X olmadan yükseliş zor', 'tezi bozan seviye Y'. Kişisel işlem cümlesi gerekiyorsa taslak önce Enes'e gider, 'bunu yapıyor musun?' diye sorulur; Enes onaylarsa ENES_ONAY=1 ile kapıdan geçer. Kapı (duzeltme_kontrol) bu fiilleri yakalar ve DURDURUR. Kural 149'daki '(4) kendi davranışım' maddesi bununla DEĞİŞTİ: (4) artık 'tezi hızlandıran ya da bozan tek seviye + görüş'.

- KURAL 151-D ORTAKLIK GÖRSELİ = LOGO YAN YANA (Enes 01.12 16:25, CrowdStrike | AWS örneği 'çok beğendim, kurallara ekle'; örnek: invest/ornek_stil/enes_begendi_logo_yan.jpg, yalnız stil referansı, paylaşılmaz): iki şirket arasındaki ortaklık, anlaşma, yatırım, müşteri haberi -> kart6.logo_yan([T1,T2], out): koyu düz zemin (#111), sol ve sağda şirketlerin logoları, ortada ince dikey renkli çizgi, başka hiçbir yazı yok, 16:9. Logo önceliği: logo_hq/<T>_yazi.png (şirketin resmi yazılı logosu, Enes ya da resmi kaynaktan) > logo işareti + şirket adı kalın beyaz. kart6.logo_cift (renkli karo) yalnız yazılı logo yoksa yedek. Bu görsel türü 151-C(d)'nin yerine geçer.

- KURAL 154-B (Enes 01.12 16:26: 'eskilere dokunma; yeniler için bana sor, onay al; alamazsan bu tarz ibareler yerine farklı ibareler koy; her sohbette her hesapta çalışsın'): (1) Daha önce atılmış tweetlere dokunulmaz, silme/yeniden atma önerilmez. (2) Yeni tweette kişisel işlem cümlesi (alıyorum, satmıyorum, bekletiyorum, küçültüyorum, ekledim...) düşünülürse Enes'e taslakla sorulur, onay gelirse ENES_ONAY=1 ile atılır. (3) Onay alınamıyorsa (Enes cevap vermedi, zamanlı/gözetimsiz görev, haber bekletilemez) o cümle BEKLETİLMEZ; yerine görüş/koşul ibaresi konur ve tweet normal akışla atılır. Karşılıklar: 'satmıyorum' -> 'bu seviyenin üstünde tez bozulmaz'; 'bekletiyorum' -> 'faiz X altına inmeden yükseliş zor görünüyor'; 'ekliyorum' -> 'bence bu fiyat uzun vadede cazip'; 'küçültüyorum' -> 'böyle dönemlerde risk küçültmek mantıklı'. Bu kural AKTIF_HESAP/BASLA ile her yeni sohbet ve hesapta geçerli; kapı (duzeltme_kontrol) kontrolü repo ile taşınır.

- KURAL 155 HER TWEET ENES'İN YAZI TARZINDA (Enes 01.12 16:37, büyük harfle): Enes'in elle attığı 68 tweet görüntülenmeye göre incelendi (SES_ORNEKLERI.md, alt_veri/enes_ses_top.json). İSTİSNASIZ her tweet bu tarzda: KISA (medyan 9 kelime, cümle ort. 8; varsayılan 1-3 cümle, toplam en çok 60 kelime, uzun analiz istisna ve Başlık Harfli tek satır başlık + 2-4 kısa paragraf), doğrudan hüküm ('çok güçlü duruyor', 'bence...', 'henüz teyit edilmedi', 'aldanmamak gerek'), hafif ironi/espri serbest ('Bir ara 130$ seviyesindeydi, hikaye bu kadar.'), okurla konuşma ('Takipte kalmakta fayda var.'), somut rakam. Emoji yalnız ironi tweetinde tek 😅 (günde en çok 2). Kapı: ses_kontrol (cümle >22 kelime, ort. >13, toplam >60 = DUR; 'gerekçem basit/kısacası/işin özü' DUR), yasak.py emoji kuralı güncellendi. Kural 86/89/102'deki uzunluk/jargon ayrıntıları bununla çelişirse Enes tarzı (155) kazanır; kural 154 (kişisel işlem sorulur) aynen geçerli. Yazmadan önce `python3 invest/ses_ornek.py`. perfogren her Pazar listeyi Buffer via=network + görüntülenmeyle yeniler.

- KURAL 155-B SES TESTİ SONUÇLARI (Enes 01.12 16:40-16:46, SES_ORNEKLERI.md 'SES TESTİ CEVAPLARI' + 'ENES'İN KENDİ YAZDIĞI KALIPLAR'): (a) Düşüş: olgu + muhtemel sebep + 'bence bu satış mantıklı değil, çünkü ...'. (b) Haklı çıkınca: 'Size X demiştim, ne olduğunu kendiniz görünüz efendim.' / 'Ben diplere yakınız demiştim. Buyrunuz.' (c) Tutmayan tahmin hiç anılmaz. (d) Uzun analiz HÜKÜMLE başlar, sonra nedeni. (e) Hitap: görüşte 'ben', topluluk/grup konusunda 'biz'. (f) Rakam konuya göre: haber/ironide az, bilanço/analizde çok. (g) Ton: ben dili, profesyonel ama samimi, elle yazılmış gibi; art arda aynı kalıpla başlayan tweet yok. (h) Tür akışları ZORUNLU: HABER = olgu -> ne anlama gelir/ne için yapıldı; DÜŞÜŞ = olay -> 'Tez bozulmadıkça düşüşler alım fırsatıdır. Biraz sakin olmakta fayda var.'; BİLANÇO = rakamlar (beklentiyle) -> beğendim/beğenmedim + neden; EĞİTİCİ = 'X şu demektir' -> ne zaman kullanılır -> ne anlama gelir -> önemli noktalar -> 'kullanmanızda fayda var'.

- KURAL 155-C (ses testi tur 3, 01.12 16:48): makro haberde 'Beklediğimiz oldu, ...' gibi haber + ben/biz bağıyla başla; kararsızken önce neden karar verilemediği, sonra 'şu olursa / bu olursa' senaryoları; takip kapanışı 'Takip edilmesi gerekiyor.' (GÜNDE EN ÇOK 1, kural 158) ('Takipte kalmakta fayda var' ve 'aldanmamak gerek' KULLANILMAZ); diğer kapanışlar 'Bi sakin ya.' ve haklı çıkınca 'Kendiniz görünüz efendim.'; espri çok nadir (günde en çok 1); şirketler hep $TICKER (Okta, GitLab gibi ad da yazılmaz).

- KURAL 155-D (ses testi tur 4, 01.12 16:50): bilançoda 'X bekleniyordu, Y geldi ... Bilançoyu beğendim ama ..., düşüşün sebebi bu.'; 'ne anlama geliyor' TEK CÜMLE, madde yok; açılış '$TICKER' ya da 'Ben/Bence' (birleşik olabilir); hisse seçimi sorusunda 'Şu şu şu hisseleri beğeniyorum.' (beğeni = görüş, serbest; alım/satım cümlesi 154 gereği sorulur).

- KURAL 155-E WHATSAPP SESİ (Enes 01.12 16:55, EU FİNANS grubundaki YALNIZ Enes'in 331 mesajı; SES_ORNEKLERI.md 'WHATSAPP GRUBU'): (a) SADE DİL: Enes ağır jargonla yazanlarla açıkça dalga geçiyor; jargon yığını yasak (kapı yakalar), terim tek kelimeyle açıklanır. (b) Net koşul + seviye ('414 üstü kalıcılık sağlarsa ...'). (c) İki senaryolu gerekçe ('düşüş devam ederse ..., tam tersi yükseliş olursa ...'). (d) Göreceli güç kavramı sık. (e) Psikoloji/sakinlik ve bileşik getiri vurgusu. (f) İmza ifadeleri: 'Arkadaşlar', 'aklınızda bulunsun', 'Sevenine duyurulur.', 'Takipteyim.', 'Bilginize.', 'Bence', '... diye düşünüyorum', 'inanıyorum'. (g) Eğitici tweette okura gerçek soru sorulabilir ('%20 düşen bir varlığın eski yerine gelmesi için % kaç yükselmesi gerekir?'). (h) Mizah sıcak ve kendine dönük, nadir. (i) Gruptaki özel bilgiler (portföy oranları, fon, işlemler, üye konuşmaları) tweete ASLA taşınmaz; kişisel işlem 154 gereği sorulur. Diğer üyelerin mesajları kullanılmaz.

- KURAL 156 PORTFÖY TWEETTE YOK (Enes 01.12 16:57: 'benim portföyümde olmasın, bunu da kurallara ekle'): sistem tweetlerinde Enes'in portföyü HİÇ geçmez: içindeki hisseler 'portföyümde', ağırlıklar, nakit oranı, getirisi (YTD), fon, hedge, işlemleri, maliyeti. Hisseler normal analiz konusu olarak yazılabilir ama 'portföyümdeki / bizim hissemiz / pozisyonum' diye bağlanmaz. Portföy güncellemesini yalnız Enes kendisi paylaşır. Kapı 'portföyüm, portföyümde, portföyümüz, pozisyonum, nakit oranım, YTD getirim' gibi ifadeleri DURDURUR. Kural 154 ve 155-E(i) ile birlikte uygulanır.

- KURAL 157 GÖRSELDE KAYNAK YOK (Enes 01.12 17:27: 'görsellerde veriyi nereden aldığını yazmanı istemiyorum, Yahoo Finance vs'): hiçbir kart/görselde 'Kaynak', 'Veri: Yahoo Finance', 'Unusual Whales' gibi veri kaynağı satırı yazılmaz. Tüm kart modüllerinden (kart, kart2, kart3, kart4, kart5, kart6) kaynak satırı kaldırıldı; kaynak parametresi verilse de basılmaz. Kaynak doğrulaması (2 kaynak, arama_ozet.md) içeride aynen sürer; yalnız görselde görünmez. Görselde imza olarak yalnız @eufinans / Enes Uludağ kalır.

- KURAL 151-E AKIŞ KARTI (Enes 01.12 19:49, Flow God/Bullflow örneği 'günün en dikkat çekenini bul, bu tarz görselle tweet at'): günün en dikkat çekici opsiyon akışı (UW get_flow_alerts: ask tarafı, OTM, en yüksek prim, önceki OI'ye göre büyük) -> akis_kart_ornek.py tarzı kart: koyu kart, 'TICKER STRIKE Call' yeşil başlık + vade, kontrat fiyatı, Ask/Bid primi, hacim, önceki OI, toplam prim, fiyata uzaklık, hisse fiyatı; altta hissenin gün içi fiyat çizgisi (sarı) + prim çubuğu (yeşil, saat). Başka sitenin adı/logosu yok, kaynak yazılmaz (157). Metin: 'X'te bugün ... call'larına N dakikada Y milyon dolar girdi.' + OI ve ask açıklaması + düz bir 'Bence ...' görüşü + somut seviye/senaryo ile kapanış (kalıp kapanış yok, 158).

- KURAL 158 (Enes 01.12 19:58): 'Bence bu bir yıllık bir yükseliş bahsi' tarzı 'bu bir ... bahsi/hamlesi/sinyali' kalıbı ÇOK AI, yasak (kapı durdurur). 'Takip edilmesi gerekiyor.' çok sık kullanıldı: bu ve diğer kalıp kapanışlar (Kendiniz görünüz, Bi sakin ya, Tez bozulmadıkça, fayda var) GÜNDE EN ÇOK 1 kez (kalip_siklik.py). Çoğu tweet kapanış kalıbı olmadan, somut görüş ya da seviyeyle biter: '480'in üstünde kalırsa 520'yi görürüz.', 'Ben bu kadar parayı tesadüf saymıyorum.' Kapanış her tweette farklı olmalı.

- KURAL 159 UW MENÜSÜNÜN TAMAMI (Enes 01.12 21:00: 'bunların neredeyse hepsiyle içerik fikri oluştur, hisse analizi ve puanlama metriklerine ekle, her sohbet ve hesapta çalışsın'): invest/UW_MENU.md esas. 159-A menü kutusu -> MCP aracı -> format kodu (uw_format.py, 47 kod) -> puan kalemi tablosu; yasaklar sabit (Polymarket/tahmin=kumar, Trump/POTUS/Congress=siyaset, Crypto, Trading Journal/Portfolios=156, Stock Talk). 159-B UW SİNYAL PUANI: python3 invest/uw_skor.py hesapla <T> '<json>' (akis, oi, havuz, gex, delta, analist, iceriden, kurum, sezon, aciga, iv, piyasa, temel, bilanco; 0-10, <6 kalem = zayıf kanıt). Sabah analizinde her derin hisseye 'UW n/10' yazılır, eşitlikte UW yüksek öne, UW<=3 'akıllı para karşı' notu; akış puanında (94) ikinci görüş, 3+ ayrışma çelişki; tweet yönü UW ile çelişemez (UW<=3 iken yükseliş yazılmaz); uw>=7 karnesi Cumartesi. 159-C ritim: günlük ALARM/AKIS/GEX/NETFLOW/OI-TEYIT, haftalık EKONOMI/SEZON/ANALIST/KURUM/ICERIDEN/DELTA/EXPOSURE/SEKTOR-AKIS/TARAMA/HESAP/ZINCIR, aylık FISKAL/FDA/HARITA/TEMEL; seçim o günün en olağandışı verisi.

- KURAL 159-D PORTFÖY ÖNCELİĞİ, SÖYLEMEDEN (Enes 01.12 21:04): 159'un yeni formatları (NETFLOW, DELTA, EXPOSURE, ZINCIR, HESAP, SEZON, FDA/EKONOMI/FISKAL hisse bağlantısı) GENELDE ama her zaman değil Enes'in portföy hisselerinden seçilir: hedef her 3 tweetten ~2'si portföyden, ~1'i dışarıdan (aynı hisse 48 saatte en çok 2 kez, 150 kilidi aynen). Portföy listesi ENES_GORUS_PROFILI.md 'Portföy' satırı (Enes yeni ekran görüntüsü attıkça güncellenir). TWEETTE PORTFÖYDE OLDUĞU ASLA SÖYLENMEZ ve sezdirilmez: 'portföyümdeki', 'bende var', 'pozisyonum', 'tuttuğum', 'elimdeki', 'takip ettiğim hisselerden' gibi ifade yok (156 + 154; kapı yakalar). Hisse sıradan bir piyasa konusu gibi yazılır. Seçim gerekçesi DONGU satırına yalnız 'p' harfiyle (pf/dış) yazılır, portföy adı geçmez.

- KURAL 160 BİLANÇO SONUÇ FORMATI = SHAY BOLOOR TARZI (Enes 01.12 22:43: 'Shay Boloor'un bilanço tweetlerine bak, o şekilde yaz'; 22:43 'CRDO'yu da unutma'): sonuç tweeti madde listesi, Türkçe:
  '$T <n>. ÇEYREK BİLANÇOSU' (ilk satır; çok güçlü/zayıfsa '$T BEKLENTİLERİ EZDİ' / '$T BEKLENTİNİN ALTINDA KALDI' gibi tek ifade)
  '• Gelir <X> vs Bkl. <Y>' / '• Hisse başı kâr <X> vs Bkl. <Y>' / 1-3 kilit kalem satırı (veri merkezi, ARR, brüt marj, RPO, müşteri sayısı; yıllık büyüme parantezde '(yıllık +%46)', beklentisi varsa 'vs Bkl.')
  boş satır, '<n>. Çeyrek Rehberi' (ya da 'Yıllık Rehber'), '• Gelir <X> vs Bkl. <Y>', '• Hisse başı kâr <X> vs Bkl. <Y>'
  en sonda en çok 1-2 kısa cümle: yönetimden tek somut not ya da Enes görüşü (149, 158). Emoji yok (155). Beklenti 2 kaynaktan (arama_ozet), gerçekleşen şirket bülteninden; rehber beklentisi bilinmiyorsa 'vs Bkl.' yazılmaz. Para birimi 'milyar $' / 'milyon $'. Kapı: 'vs Bkl.' içeren metinde madde satırları kelime/rakam sınırına sayılmaz (ses_kontrol, kalite 86 muaf), diğer bütün kontroller aynen. DÜŞÜNCE tweeti (15-25 dk sonra) ayrı ve normal Enes sesiyle (155): seans sonrası tepki + 'bilançoyu beğendim/beğenmedim çünkü'. Bütün bilançolarda (MRVL, CRDO, OKTA, MDB, GTLB ve sonrakiler) geçerli.

- KURAL 160-B BÜTÜN BİLANÇO TWEETLERİ AYNI MADDE HATTINDA (Enes 01.12 22:45: 'bu metin hattını tüm bilanço tweetleri için yap'): (a) BEKLENTİ/ÖNİZLEME: '$T BİLANÇO BEKLENTİSİ (bu gece|yarın|<gün>)' + '• Gelir Bkl. <X> (yıllık +%..)' + '• Hisse başı kâr Bkl. <Y>' + '• Opsiyonlar ±%Z hareket fiyatlıyor' (+ izlenecek kalem satırı) + boş satır + '<n>. Çeyrek Rehberi' '• Gelir Bkl. ~<R>' (biliniyorsa) + sonda 1-2 kısa cümle görüş. (b) TOPLU BEKLENTİ: 'BU GECE <ALAN>DA N BİLANÇO' + her şirket tek satır '• $T gelir Bkl. X | hisse başı kâr Bkl. Y | opsiyon ±%Z' + 1-2 cümle görüş. (c) SONUÇ: kural 160 ('$T <n>. ÇEYREK BİLANÇOSU' + '• Gelir X vs Bkl. Y' ... + rehber bloğu). (d) TOPLU SONUÇ: 'BU GECENİN BİLANÇOLARI' + '• $T gelir X vs Bkl. Y | rehber ... | seans sonrası ±%..'. (e) DÜŞÜNCE / ertesi gün tepki / çağrı notu: Enes'in normal kısa sesi (155), madde yok; gerekirse 2-3 madde '• ...' ile kilit rakam. Kart (kart5.tablo) metinle aynı rakamlar (136-B). Kapı: '•' ile başlayıp 'Bkl.' içeren satırlar kelime/rakam sınırına sayılmaz. Henüz ATILMAMIŞ zamanlı bir postu yeni formata çevirmek tekrar sayılmaz (ESKI_SILINDI=1 yalnız bu durumda, Buffer edit_post ile aynı post düzenlenir); atılmış tweet için kural 150 aynen. 01.12 23:00 MRVL ve 23:30 OKTA/MDB/GTLB beklenti tweetleri bu formata çevrildi (Buffer 6b0f230b, 6b0f230c).

- KURAL 161 GÖRSEL ÇEŞİTLİLİĞİ: BAZEN SADECE LOGO (Enes 01.12 23:46: 'görsel olarak sürekli grafikler yapmışsın, tamam onları yap ama bazen de sadece logo vs koyabilirsin'): grafik/tablo kartları (kart6.app_grafik, mum_beyaz, kart5.tablo, akış kartı) VARSAYILAN kalır; ama kartlı tweetlerin yaklaşık 4'te 1'i SADECE LOGO görseli olur: tek şirket kart6.logo_tek(t, out) (koyu düz zemin, şirketin kendi logosu + adı, başka yazı/rakam yok), iki şirket kart6.logo_yan([t1,t2], out). Logo için uygun tweetler: haber/son dakika, görüş tweeti, bilanço DÜŞÜNCE tweeti, ortaklık/satın alma, kısa yorum; rakam karşılaştırması olan tweet (bilanço sonucu, akış, teknik) grafik/tabloda kalır. Art arda 3 kartlı tweet aynı görsel türünde olmaz (gun_ozet 'son 3 düzen'). Logo yoksa (logo_hq eksik: SNDK ONTO FN RBRK IRDM KRMN FLY CBRS) logo görseli yapılmaz, grafik kullanılır. kayit.py --duzen logo-tek | logo-yan.

- KURAL 160-D BİLANÇO SONUÇ TWEETİ GÖRSELSİZ ATILMAZ (Enes 02.12 00:25: 'neden görsel koymadın'): 01-02.12 gecesi 5 sonuç tweeti hız için kartsız atıldı, bu HATAYDI. Sonuç tweeti her zaman beklenti | gerçekleşen kartıyla (python3 invest/bilanco_kart.py <T> '<satırlar>', 1 dakikada çizilir; hazırlık görevi şablonu önceden hazırlar) ya da kart çizilemiyorsa en azından kart6.logo_tek. Bülten gelir gelmez: rakam -> kart -> git push -> raw URL 200 kontrolü -> tweet; bu sıra 3 dakikayı geçmez. Düşünce tweetleri logo ya da kart taşır (161). Toplu gece sonucu (160-B d) kart5.tablo ile.

- KURAL 160-E BİLANÇO GÖRSELİ = SADECE ŞİRKET LOGOSU (Enes 02.12 00:27: 'bilançolarda görsel sadece şirketin logosu olsun'): BÜTÜN bilanço tweetlerinde (beklenti, sonuç, düşünce, detay, çağrı, toplu) görsel YALNIZ şirketin kendi logosu: tek şirket kart6.logo_tek(T, out), birden çok şirket kart6.logo_sira([T1,T2,...], out). Tablo/grafik kartı (bilanco_kart.py, kart5.tablo) bilanço tweetinde KULLANILMAZ; rakamlar metinde (160 madde formatı). 160-D 'görselsiz atılmaz' geçerli: logo her zaman var. Logo yoksa (logo_hq eksik) şirket adı yazılı logo_tek (yalnız ad) kullanılır. 160-B/160-D'deki kart ifadeleri bununla değişti.

- KURAL 160-F BİLANÇO SONRASI 'NEDEN' TWEETİ (Enes 02.12 00:31: 'bilançolardan sonra bilanço neden düşmüş olabilir veya bilançoda ne iyiydi ki yükseldi tarzı tweetler de paylaş'): her bilanço sonrası, seans sonrası hareket belirgin olduğunda (±%5 ya da opsiyon beklentisine yakın), sonuç tweetinden 15-40 dk sonra NEDEN tweeti atılır (düşünce tweetiyle birleşebilir, tek tweet). Biçim: '$T beklentiyi geçti ama %X düştü. Neden?' ya da '$T neden %X yükseldi?' + 2-3 madde '• <somut sebep, rakamla>' (rehber vs beklenti, kilit metrik yavaşlama/hızlanma, marj, önceden fiyatlanma/gün içi yükseliş, yıllık getiri, sulandırma, yönetim belirsizliği, geçmiş bilanço tepkisi) + 1 kısa görüş cümlesi ('Bilançoyu beğendim/beğenmedim', 149 net yön). Sebepler haber/analist/şirket bülteninden (2 kaynak ya da 'civarı'); uydurma sebep yok. Görsel 160-E: yalnız şirket logosu. Bir bilanço toplam 6 tweet sınırı içinde.
- KURAL 162 ORİJİNAL RENKLİ LOGO, HER TWEETTE (Enes 02.12 00:32: 'görsellerde logolar şirketin kendi renginde olsun, orijinal logolar olsun; bunu her tweet için söylüyorum, sadece bilanço tweetleri değil'): bütün görsellerde (logo_tek, logo_sira, logo_yan, app_grafik başlık logosu, tablo, akış kartı) logo invest/logo_orj.py'den: önce gilbarbara/logos orijinal renkli SVG (tam logo, yoksa ikon), sonra nvstly renkli PNG, sonra simple-icons işareti MARKA RENGİNDE, en son beyaz PNG (yalnız orijinali beyaz/tek renk olanlar, ör. MRVL). Logoyu beyaza boyamak YASAK. Zemin logo_orj.zemin(): orijinal logo koyu renkliyse beyaz zemin, açık renkliyse koyu zemin (renk bozulmaz). Eksik şirket için ticker->slug AD sözlüğüne eklenir; bulunamazsa logo yerine şirket adı yazılır (uydurma logo yok). raw.githubusercontent önbelleği yüzünden değişen görsel YENİ DOSYA ADIYLA push edilir.

- KURAL 162-B LOGO BÜYÜKLÜĞÜ (Enes 02.12 00:44: 'logolar çok küçük kalıyor, biraz büyük olsun'): logo görselinde logo karenin büyük kısmını kaplar. logo_tek: tam (yazılı) logo genişliğin ~%84'ü / yüksekliğin en çok %62'si; ikon + ad: ikon genişliğin %40'ı, yüksekliğin %56'sı. logo_sira: her logo kendi diliminin %90'ı, yüksekliğin %50'si. logo_yan: her logo genişliğin %44'ü. Küçük, ortada kaybolan logo görseli atılmaz; Read ile bakılıp 'logo baskın mı' kontrol edilir.
- KURAL 163 BİLANÇO ANALİZ SEVİYESİ + SADE ANLATIM (Enes 02.12 00:46: 'bilançolar hakkında bu kadar detaylı analiz ama çok basit ve kısa anlatımla; yapı hep böyle olsun demiyorum, ANALİZ SEVİYESİ ÖNEMLİ'). Her bilanço içeriğinin (sonuç, düşünce/neden, çağrı) arkasında şu derinlikte analiz yapılır: (1) gelir ve EPS hem şirketin kendi rehberine hem piyasa tahminine göre, çeyreklik ve yıllık büyümeyle; (2) marj gidişatı (son 2-3 çeyrek) ve SEBEBİ (ürün karışımı, satın alma amortismanı, nakit dışı kalem mi); (3) brüt marj düşse de faaliyet/net marj ve mutlak kâr ne yapıyor; (4) yeni rehber orta noktası vs piyasa tahmini, ima ettiği çeyreklik büyüme, yönetimin daha önce çizdiği yolla uyumu; (5) uzun vadeli hedefler (segment hedefi, ürün takvimi, gelecek yıl piyasa beklentisi); (6) bilanço kalemleri: nakit, stok artışı (talebe hazırlık mı), hisse bazlı ücret (GAAP/non-GAAP farkı); (7) görüşmede bakılacak 3-4 soru. ANLATIM ise çok sade ve kısa: herkesin anlayacağı Türkçe, terim gerekiyorsa tek kelimeyle açıklanır, her cümle tek fikir, sonuç başta ('Bence iyi/kötü, çünkü ...'). Derin analiz tweete sığdırılmaz; en önemli 2-3 bulgu seçilir, gerisi çağrı/neden tweetlerine dağıtılır. Yapı sabit DEĞİL (her seferinde aynı başlıklar kullanılmaz, 160-B formatı ve serbest metin dönüşümlü); sabit olan analizin derinliği. Yüzeysel tweet ('beklentiyi aştı, hisse yükseldi') atılmaz: en az bir 'neden' ve bir 'ne demek' içermeli.
- KURAL 164 BİLANÇO HÜKMÜ RAKAMLA (Enes 02.12 00:50: 'hatalı analiz yapmışsın, bunun önüne geç'). Hata: CRDO'da rehber orta noktası tahminin %1,1 üstündeyken 'rehber beklenti kadar' dendi, marj düşüşünün sebebi (optik ürün karışımı, uzun vadeli hedefin hâlâ üstünde) tartılmadı, hisse %7 düştü diye 'beğenmedim' yazıldı. Önlem: (1) Her bilanço düşünce/neden tweetinden ÖNCE `python3 invest/bilanco_hukum.py hesapla <T> '<json>'` çalıştırılır (gelir, EPS, rehber orta noktası vs tahmin, brüt/faaliyet marj değişimi + sebebi, uzun vadeli hedef, hisse hareketi). (2) Hüküm (iyi/karışık/zayıf) bu hesaptan gelir, hisse tepkisinden DEĞİL. 'Şirket iyi mi?' ile 'hisse neden düştü?' ayrı sorulardır; şirket iyi hisse düştüyse çerçeve 'iş sağlam, sorun beklentide/fiyatta'. (3) 'Beklenti kadar / aynı' yalnız fark ±%0,5 içindeyse yazılır; %0,5-3 'hafif üstünde/altında'. (4) Marj düşüşü sebebi yazılmadan ve uzun vadeli hedefle kıyaslanmadan olumsuz hüküm verilmez. (5) yayin_kontrol.sh bilanco_hukum.py kontrol adımı: hüküm cümlesi (beğendim/beğenmedim, bilanço iyi/zayıf, rehber beklenti kadar) olan tweette o ticker için hesap yoksa ya da tweet hesapla çelişiyorsa DUR.
- KURAL 165 GÖRÜŞME ALINTI KARTI (Enes 02.12 10:27 örneği): bilanço görüşmesi (earnings call) tweetlerinde görsel ya şirketin orijinal logosu ya da alıntı kartıdır (ya da ikisi). `python3 invest/alinti_kart.py <T> <out> '<ad>' '<unvan>' '<tarih>' '<kırmızı kısım>' ['<siyah devam>']`: solda şirket logosu (kişi fotoğrafı YOK, 151-C f), ad + unvan · şirket, tarih; alıntının en önemli cümlesi kırmızı, devamı siyah. Alıntı BİREBİR olmalı (transkript, şirket açıklaması ya da iki haber kaynağında aynı kelimeler); uydurma/yeniden kurulmuş alıntı yok. Tweet metninde alıntı Türkçe kendi cümlemizle + ne demek + bence. Etiketli giriş ('Ne demek:') yasak, 'Yani ...' ile bağla.
- KURAL 166 GÜNÜN OLAYLARI HER GÜN BAŞINDA (Enes 02.12 10:32): ABD borsasının açık olduğu her hafta içi gün 10:30'da ilk tweet 'Bugünün önemli olayları (TSİ)' listesi (sabit zincir 'olaylar', gorevler/olaylar.md). Kendi önceliğimize göre seçilir (makro veri + YZ/çip/siber/uzay/yazılım bilançoları), saatler TSİ, yalnız $TICKER, sonda 'Bence gecenin ana olayı ...'. Görsel logo_sira. Kural 83'ün 11:12 listesi bunun yerine geçer (aynı gün ikinci liste yok).
- KURAL 167 BİLANÇO TWEETİNDEN ÖNCE GÖRÜŞ TARAMASI (Enes 02.12 10:48): YALNIZ bilanço tweetleri (sonuç sonrası düşünce/neden, görüşme/çağrı) için. Transkripti okuduktan sonra, yazmadan önce piyasada kim ne diyor araştırılır: (1) X: WebSearch allowed_domains ["x.com","twitter.com"] ile '$TICKER earnings', '$TICKER guidance', '$TICKER call' (kural 129 fikir tarama ile aynı yöntem, x.com'a giriş YOK); (2) analist notları: hedef fiyat artırım/indirim, not değişikliği (Benzinga, TheFly/TipRanks, Investing, StockTwits haberleri, MarketBeat); (3) haber yorumu (CNBC, Reuters, Barron's, Seeking Alpha). Toplanan görüşler alt_veri/arama_ozet.md'ye 'iyimser taraf / kötümser taraf / bölünmüş' diye yazılır (en az 3 farklı kaynak). Sonra kendi araştırma (bilanco_hukum.py, kural 163/164) ile birleştirilir ve tweet buna göre yazılır: piyasanın takıldığı nokta ya da iki tarafın tartışması tweette görünür ('İyimser taraf ..., kötümser taraf ...', 'Piyasanın takıldığı yer ...'), en sonda bizim görüşümüz ('Bence ...'). Hesap adı anılmaz, kişiden birebir alıntı yapılmaz (kendi cümlemiz); X'teki tek bir kişinin iddiası iki kaynakla teyit edilmeden rakam olarak kullanılmaz. Tarama yapılmadan bilanço görüş tweeti atılmaz.
- KURAL 168 VADELİLER ANLIK EKRAN GÖRÜNTÜSÜYLE (Enes 02.12 11:14): vadelilerden bahseden her tweette (günün başlıkları, açılış öncesi, gece özeti vb.) görsel o anın vadeli ekran görüntüsüdür. Sıra: (1) Claude in Chrome bağlıysa (tabs_context_mcp; skill chrome-browser) yeni sekmede bir vadeli sayfası açılır (ör. Investing ABD vadelileri ya da CNBC pre-markets), sayfa yüklenince computer screenshot save_to_disk ile alınır, gereksiz alanlar kırpılır, sekme kapatılır; kişisel/oturum bilgisi görünen alan kırpılır. (2) Chrome bağlı değilse `python3 invest/vadeli_panel.py g/vadeli_<GGAA>_<SSDD>.jpg`: Yahoo canlı ES/NQ/YM/RTY verisiyle ekran görüntüsü görünümlü panel (saat TSİ damgalı, gün içi mini grafik). Tweetteki rakamlar görüntüdeki rakamlarla AYNI olmalı (script stdout'u). Görüntü tweetten en çok 10 dk önce alınır; plan saatine göre eskiyse yeniden alınır.
- KURAL 174 ACİL TWEETLER ARASIZ (Enes 03.12 00:15: 'çabuk olman gereken tweetler olursa bilanço haber vs araya zaman koyma hızlı hızlı at'): zamana duyarlı tweetler (bilanço sonucu/rakam, son dakika haber, bilançoyla gelen şirket haberi, rehber, seans sonrası sert hareket) hazır olduğu anda shareNow ile ARKA ARKAYA atılır; aralarına 4-5 dk ya da 60-90 dk aralık KONMAZ, customScheduled'a ertelenmez. 'Aynı dakikaya iki tweet yok' ve 160-B'deki 'aralar 4-5 dk' kuralları bu tweetler için geçersiz. Hız doğruluğu geçmez: kapı (yayin_kontrol.sh) ve 2 kaynak aynen; sadece bekleme kalkar. Zamana duyarlı olmayan tweetler (veri, eğitici, tez, görüş) eskisi gibi yayılır.
- KURAL 177 GÖRÜŞ İÇEREN HER TWEETTE X TARAMASI (Enes 03.12 00:33: 'bilançolara iyi kötü dediğimiz kısım için X'i de araştır, tüm görüş içeren tweetler'): beğendim/beğenmedim/karışık/bence/olumlu/olumsuz/abartılı/haksız gibi hüküm içeren HER tweetten (bilanço, haber, akış, tez, düşünce) önce X'te o hisse için kim ne diyor taranır: WebSearch allowed_domains [x.com, twitter.com], '$T earnings', '$T guidance', '$T' + konu; önce Shay Boloor, Serenity, Venu, Duhan Samet Akdağ ve UZMAN_LISTESI hesapları, sonra en çok etkileşim alan diğerleri. alt_veri/arama_ozet.md'ye '## GG.AA SS:DD X-GORUS $T' bloğu: iyimser:, kötümser:, en az 2 @hesap. Görüşümüz bu taramayla birleştirilir (piyasanın takıldığı nokta görünür), hesap adı anılmaz, cümle kopyalanmaz. Kapı gorus_x_kontrol.py (yayin_kontrol.sh) blok yoksa DURDURUR; UZMAN-TARAMA bloğu en az 2 @hesap içeriyorsa yeterli. Kural 167'yi bilanço dışındaki tüm görüş tweetlerine genişletir.
- KURAL 178 REHBER NETLİĞİ (Enes 03.12 00:40, 'bu tarz sorunlar yaşamamak için kural ekle'; hata: 02.12 toplu tweette $CRM yıllık rehberi 46,1-46,4'ten 46,25-46,40 milyar $'a yükseltmişken yalnız '4. çeyrek rehberi Bkl. altında' yazıldı ve 'Farkı rehber yarattı' denildi, okur 'rehber kesti' anladı). (1) Bilanço verisi toplanırken HER şirket için iki rehber ayrı ayrı çıkarılır: çeyrek rehberi (orta nokta vs beklenti) ve yıllık rehber (yeni aralık vs ÖNCEKİ rehber aralığı + vs beklenti). Önceki rehber şirketin bir önceki bülteninden alınır, alt ve üst uç ayrı kıyaslanır (alt uç yukarı/üst aynı = 'aralığı daralttı, orta nokta +X'). (2) arama_ozet.md'ye 'REHBER-YON $T: yillik=yukari|asagi|ayni ceyrek=ustunde|altinda|ayni' satırı yazılır. (3) Tweette 'rehber' geçen her cümle hangisi olduğunu söyler (çeyrek/yıllık); 'Farkı rehber yarattı' gibi sıfatsız rehber cümlesi yasak. (4) İkisi ters yönlüyse (yıl yukarı, çeyrek beklenti altı ya da tersi) ikisi de aynı satırda/tweette yazılır: 'yılı az yukarı çekti ama 4. çeyrek rehberi beklentinin altında'. (5) Rehber geri çekildiyse ($AI gibi) 'geri çekildi', kesildiyse 'düşürüldü' denir; ikisi karıştırılmaz. (6) Hisse hareketinin sebebi tek rehbere bağlanacaksa hangisi olduğu yazılır. Kapı: rehber_kontrol.py (yayin_kontrol.sh) sıfatsız rehber cümlesini ve ters yönlü rehberde tek tarafı yazmayı DURDURUR. bilanco_hukum.py hesapla girdisine rehber_yillik_once ve rehber_yillik_yeni alanları da yazılır.
