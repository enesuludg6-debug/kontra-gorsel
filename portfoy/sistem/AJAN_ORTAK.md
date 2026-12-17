# Ajan ortak kuralları (v2; motor ajanlara bu dosyayı verir)

> UNUSUAL WHALES YOK KURALI (Enes 16.12): UW araçları yoksa/hata veriyorsa ya da invest/uw_kapali.txt 'evet' ise invest/UW_YOK.md bu dosyadaki her UW maddesinden önceliklidir; görev durmaz, UW eksik uyarısı yazılmaz.


Depo /home/claude/kontra-gorsel (Türkçe yaz). İlkeler `portfoy/sistem/00_ANAYASA.md`; konunun rehberi (20 makro, 30 sektör, 40 hisse, 50 bilanço) ve muhakeme (60) ilgili bölümleriyle okunur. Commit/push YAPMA, tweet atma, Buffer'a dokunma, ağırlık önerme.
Önce defterin ÖZET KARTI ve "açık sorular → yarın" okunur; oturum bunlardan başlar. "Okunan kaynaklar" listesindeki kaynak yeniden özetlenmez.

ARAÇLAR (ToolSearch ile şema yükle):
- X (90 §3-c, verimli): `python3 /home/claude/kontra-gorsel/portfoy/kod/xara.py "<sorgu>" "" auto <etiket>` (önce önbellek; pencere etikete göre; min_faves auto); en az bir arama `--hesap <analist|yari_iletken|piyasa|turev> "<konu>" "" <etiket>`; deftere giren tweetler `--kullan <id,id>`; X taramasının İLK adımı her zaman `xara.py --jukan` (Enes 17.12, X10; 6 aramaya sayılmaz); sonda `--rapor` SAYIM satırına eklenir. Eski biçim: `xara.py "<sorgu>" [saat] [min_faves] [etiket]`; tam metin `--tweet <id,id>`; yanıtlar `--yanit <id>`. Arama başı ~300 kredi; asgari + 2 ek arama + 3 tam metin/yanıt çağrısı. Dar sorgu, uzun ve rakamlı metinler, yanıtlardaki itirazlar. Apify yalnız twitterapi hata verirse.
- Web: `select:WebSearch,WebFetch` (standard; aramalar aynı turda). Paralı/girişli sayfa yok. Alıntı ≤15 kelime.
- Veri: `sistem/90_VERI_KOD.md` §3-b sırası (Enes 16.12: Unusual Whales kapanıyor; UW yoksa iş durmaz, gelmeyen veri "veri yok" ve olumsuz puan değil). Fiyat yalnız günlük kapanış. Alpha Vantage en çok 2 çağrı. sec.gov ilk denemede açılmazsa tekrar deneme. FRED/Hazine CSV'leri (curl) açık.
- Kazanç kalitesi: hisse başına yeni betik YAZILMAZ; 8 çeyrek `python3 portfoy/kod/sec_tablo.py <T> [fiyat] > /home/claude/scratch/kalite_<T>.json` (olmazsa AV 3 tablo ya da bültenler, 90 §3-b) → → `python3 portfoy/kod/kalite.py <json> --yaz` (Enes 16.12 kredi; DELL ile birebir aynı sonuç sınandı).
- Uzun belge (10-K/10-Q/S-1/döküm) tamamen bağlama çekilmez: WebFetch'e bölüme özgü soru, her bölüm ayrı çağrı; bölümü okunan belge kaynak sayılır. Döküm soru-cevabı baştan sona okunur (50 §6). Komut çıktıları `| head`/dosya.
- Sayıya dayalı ölçü kodla (portfoy/kod/, sonuç veri/); fiyat/yüzde iddiası kendi hesabımızla teyit edilmeden kanıt değildir.

DERİNLİK (döküm okunuyorsa soru-cevap bölümü baştan sona, 50 §6 tablosuyla): rehberdeki asgariler (arama özeti kaynak sayılmaz). Her iddia: kim → varsayım → teyit (rakam) → karar. Aynı kökten türeyen tek kanıt.

KAYIT: (1) Defteri doğrudan güncelle (ÖZET KARTI, okunan kaynaklar, "<tarih> · oturum n" girişi, kıyas tablosu). (2) "Bilançoda bakılacak" her yeni soruyu `veri/bilanco_sorulari.csv`'ye ekle (50 §5; flock ile yalnız satır ekle). (3) Kanıt satırları ve ölçülebilir iddialar motorun verdiği scratchpad dosyalarına (kanit_<ad>.csv başlıksız: tarih,kanit,kaynak,kaynak_turu,tezler,yon,guc,ufuk,surpriz,kok_kaynak; iddia_<ad>.csv başlıklı: tarih,kaynak,alan,konu,iddia,yon,vade,not; X hesapları @ ile).

DÖNÜŞ (≤600 kelime): (a) kaynak / X / kurum sayıları; (b) en önemli 3 yeni öğrenme (rakamla); (c) en önemli 1-2 çelişki: ölçülebilir soru, A/B ve savunucular, ayrışma türü, ayırt edici kanıt, ön hüküm %, belirleyici değişken ve tarih, mekanizma halkaları; (d) teze etki önerisi (±3/±7/±15, gerekçe, çifte sayım kontrolü); (e) yarının açık soruları ve yeni eklenen bilanço soruları.

KURUM TAKİBİ (27_KURUM): makro ajanı motorun verdiği 5 kurumun son yayınlarını (görünüm, haftalık/aylık not, hedef değişikliği) ve havuz + rakip hisselerindeki kurum not/hedef/yazı hareketlerini okur; `veri/kurum_gorus.csv` (tarih güncellenir), `veri/kurum_hisse.csv` (her hareket bir satır; makro_uyum/sektor_uyum alanları ana oturumda doldurulur, ajan boş bırakabilir) ve `veri/kurum_degisim.csv`'ye yazar. Kurum metni kendi cümleyle; alıntı ≤15 kelime. SAYIM satırına 'kurum n / hisse hareketi n' eklenir.
