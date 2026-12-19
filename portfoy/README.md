> KAPATILDI (Enes 19.12.2026): portföy tarafı bir daha asla çalışmaz. Bkz. portfoy/DURDURULDU.md.

# portfoy/ · Enes'in 2027 portföyü: makro, sektör, hisse ve karar kaydı

Bu klasör `invest/` ve KONTRA kurallarından **ayrıdır**. Oradaki hiçbir dosyaya dokunulmaz; buradaki çalışma da oradaki kuralları değiştirmez. Amaç: hangi Claude hesabından açılırsa açılsın, portföy konuşmasının kaldığı yerden devam etmesi.

## Yeni sohbette / yeni hesapta ilk iş (SİSTEM v2, 14.12.2026)

Kurallar artık `sistem/` klasöründe:
- `00_ANAYASA.md` (değişmez ilkeler)
- `10_MOTOR.md` (tek günlük görev, modüller, bilginin değeri, bütçe, mesaj biçimi)
- 20 makro · 30 sektör · 40 hisse · 50 bilanço · 60 muhakeme · 70 karar · 80 ölçüm · 90 veri/kod
- `ESLEME.md`: eski (v1) her kuralın yeni yeri. Eski dosyalar `arsiv_v1/` içinde; uygulanmaz.

1. Depoyu güncelle: `git -C /home/claude/kontra-gorsel pull` (yoksa `add_repo` ile `enesuludg6-debug/kontra-gorsel`, push erişimi, sonra klon).
2. Çalıştır: `python3 portfoy/kod/kurulum_kontrol.py`, `python3 portfoy/kod/pano.py`, `python3 portfoy/kod/ic_baglam.py`, `python3 portfoy/kod/gunun_isi.py`.
3. Oku: `sistem/00` ve `sistem/10`, `PANO.md`, `DURUM.md` (yorum ve büyük resim). Gerekirse ilgili rehber (20-90).
4. **Devir kontrol listesi:** `sistem/90` §5.
   - Hesaba özel ayarlar depoda olmaz: izinli alan adları (api.twitterapi.io, fred.stlouisfed.org, home.treasury.gov + `invest/YENI_HESAP_KURULUM.md`), X anahtarı (`~/.gizli/twitterapi_key`), bağlayıcılar (UW, AV, Apify), görevler (`gorevler.md`).
   - Eksik olanlar Enes'e tek mesajda sorulur ve giderilene kadar günlük mesajda hatırlatılır.
5. Sohbette verilen her karar, tercih ve açık soru aynı gün dosyaya yazılır (sistem/00 §5).

## Dosyalar

Kurallar: `sistem/` (v2). Durum: `PANO.md` (otomatik), `DURUM.md` (yorum). Aşağıdaki listede ARŞİV işaretli dosyalar uygulanmaz.


| Dosya | İçerik |
|---|---|
| `DURUM.md` | Tek sayfa güncel durum: portföy, olasılıklar, riskler, yaklaşan olaylar, son değişenler (görevler önce bunu okur) |
| `01_asama1_makro.md` | Aşama 1 belgesi (11.12.2026, tam metin) |
| `02_asama2_sektor.md` | Aşama 2 belgesi (sektör ağırlıkları dahil) |
| `03_hisse_karnesi.md` | Senaryo uygunluk puanları, bileşik karne, eleme |
| `04_portfoy_ve_tezler.md` | Güncel portföy, ölçüler, hisse tezleri, tetikleyiciler, alım planı |
| `05_karar_gunlugu.md` | Tarihli karar kaydı (yalnızca ekleme) |
| `arsiv_v1/06_guncelleme_protokolu.md` (ARŞİV) | Ne zaman, neye bakılır, nasıl güncellenir (bilgi kaynakları, karar çerçevesi) |
| `07_izleme_listesi.md` | Kurumlar, sektör rakipleri, X hesapları ve karşıt görüş araması |
| `gorevler.md` | Zamanlanmış kontroller: genel kontrol (5 günde bir), X taraması (10 günde bir), veri ve bilanço görevleri |
| `arsiv_v1/08_karar_kurallari.md` (ARŞİV) | Körü körüne inanmama, her ihtimal, fikir değiştirme/sahip çıkma ölçütleri, önyargı listesi, ek takip kuralları |
| `09_tahmin_karnesi.md` | Ölçülebilir tahminler, olasılıklar ve sonuçlar (isabet takibi) |
| `10_karar_karnesi.md` | Karar karnesi, gölge portföyler, eşik ayarı |
| `11_dersler.md` | Çeyreklik incelemelerden çıkan dersler |
| `arsiv_v1/12_gunluk_arastirma.md` (ARŞİV) | Günlük derin araştırma: makro → sektör → hisse, birikimli defterler (`arastirma/`), her konu en az 5 oturum (Enes 12.12 21:02) |
| `arsiv_v1/13_muhakeme.md` (ARŞİV) | Muhakeme protokolü: çelişen görüşlerden en doğru karar (anlaşmazlık türü, ayırt edici kanıt, belirleyici değişken, çoğunluk ne kanıt ne karşı kanıt, muhakeme kartı, muhakemenin karnesi). Araştırmanın ve 08'in üstündedir (Enes 12.12 21:39) |
| `kararlar/` | Karar kartları (şablon + her karar) |
| `komutlar/` | Enes'in portföy komutu (beta şartsız) ve portföy kurma komutu |
| `veri/` | Fiyatlar (closes.csv), sektör haritası, puanlar, ölçümler, simülasyon sonuçları |
| `kod/` | Hesap ve simülasyon kodları |
| `gorsel/` | Yukarı-aşağı haritası |

## Kodları çalıştırmak

Kodlar `/home/claude/data/` ve `/home/claude/sim/` yollarını bekler:

```bash
mkdir -p /home/claude/data /home/claude/sim
cp /home/claude/kontra-gorsel/portfoy/veri/* /home/claude/data/
cp /home/claude/kontra-gorsel/portfoy/kod/sim.py /home/claude/kontra-gorsel/portfoy/kod/evalp.py /home/claude/sim/
cd /home/claude/sim && python3 -c "import evalp"   # örnek: evalp.stats({'AMZN':18,...})
```

Fiyat verisini yenilemek için Unusual Whales `get_ticker_ohlc_latest_or_date` (limit 300) ile kapanışlar çekilip `closes.csv`'ye eklenir.

## Bu sistemin mantığı (Enes 11.12 15:45)

Portföy sabit değil, yaşayan bir tez. Makro, sektör ve hisse görüşleri her yeni veriyle sınanır. Veri tezi destekliyorsa devam edilir; desteklemiyorsa aksiyon değişir: senaryo olasılığı, sektör ağırlığı, hisse ağırlığı, gerekirse yeni sektör ya da yeni hisse. Karar çerçevesi `06_guncelleme_protokolu.md`'de.

## Ayrı sohbet

Portföy işleri ve mesajları tweet sohbetinden ayrı bir sohbette yürür (Enes 11.12 16:53); devirde nasıl kurulacağı `gorevler.md` "Ayrı sohbet".

## Sabit ilkeler (yalnız bunlar değişmez)

- Ana hedef: yükselişte betasının ima ettiğinden fazla, düşüşte az. Mutlak kayıp her zaman yazılır.
- PORTFÖY BETASI EN AZ 2 (Enes 12.12.2026 22:06): hisse portföyünün (hedef ağırlıklarla, SPY'ye karşı) betası 2'nin altına düşemez. Her öneri `kod/evalp.py` ile önce/sonra betayı gösterir; sonucu 2'nin altına indiren öneri yapılmaz (aynı amaca beta ≥2'yi koruyan başka yoldan ulaşılır). Her kontrolde beta ölçülür, 2,2'nin altına yaklaşırsa uyarı, 2'nin altındaysa düzeltme önerisi. Nakit dahil beta ayrıca raporlanır.
- Her karar veriye dayanır; her rakam birincil kaynaktan, doğrulanamayan işaretlenir.
- Her değişiklik önce `05_karar_gunlugu.md`'ye eklenir, eski kayıt silinmez. Böylece geçmiş fikirler her zaman okunabilir.
- Son kararı Enes verir; Claude "ben olsam" diliyle önerir. Onaylanmayan öneri günlükte "öneri" olarak kalır.
- Çıktının sonu: "Bu bir analiz, yatırım tavsiyesi değildir."
- Bu klasör dışındaki dosyalara bu iş için dokunulmaz. İstisna (Enes 11.12 15:51): devir sistemine bağlantı için `invest/AKTIF_HESAP.md` (kural 203), `invest/YENI_HESAP_KURULUM.md` (satır 10) ve görev kaydı `invest/alt_veri/zamanli_isler.json` ("Portföy:" görevleri). Görevler: `gorevler.md`.

## Güncel tercihler (11.12.2026 itibarıyla, veriyle değişebilir)

- Yazılım, bellek ve neocloud şu an portföy dışında (yazılımda çarpan normalleşmesi, bellekte döngü zirvesi, neocloud'da dış finansman riski). Bu gerekçeleri ortadan kaldıran veri gelirse yeniden değerlendirilir.
- COHR ve RKLB ağırlıkları Enes'in bilinçli tercihi. Veri tezlerini bozarsa değişiklik önerilir, karar Enes'in.
- "HİSSE OTURUMU YAP" KOMUTU (Enes 16.12): Enes bunu yazınca günlük oturumlara ek hisse oturumu hemen yapılır, kaldığı yerden sürer (`sistem/10_MOTOR.md` §10).
- İZİNLİ HİSSE LİSTESİ (Enes 12.12 21:10): Enes ara sıra 'sadece bu hisseler arasından seçim yapabilirsin' listesi gönderir; `veri/izinli_hisseler.json`. Liste varken hisse önerisi ve seçim yalnız bu listeden yapılır, listede olmayan hisse yalnız kıyas için okunur (ayrıntı 12 §6).
- Öneri yaparken önce mevcut hisselerin ağırlıklarıyla çözüm denenir. Bir tez bozulursa ya da makro değişirse yeni hisse veya sektör önerilebilir; aday evreni `03_hisse_karnesi.md`'deki 34 hisse ve Enes'in eklediği hisselerdir.
