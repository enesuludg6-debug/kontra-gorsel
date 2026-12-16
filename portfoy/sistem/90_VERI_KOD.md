# 90 · Veri, kod, kaynaklar, devir

> UNUSUAL WHALES YOK KURALI (Enes 16.12): UW araçları yoksa/hata veriyorsa ya da invest/uw_kapali.txt 'evet' ise invest/UW_YOK.md bu dosyadaki her UW maddesinden önceliklidir; görev durmaz, UW eksik uyarısı yazılmaz.


## 1. Tek doğru kaynak dosyaları
| Bilgi | Dosya |
|---|---|
| Tez olasılıkları ve durumları | `veri/tezler.csv` |
| Hedef ağırlıklar, yanıldım/haklıydım kriterleri, sektör giriş/çıkış kriterleri | `04` §1, §4, §1c |
| Senaryolar | `veri/tezler.csv` (katman = senaryo) |
| Bekleyen kararlar / bilanço soruları / bilanço takvimi | `veri/bekleyen_kararlar.csv`, `veri/bilanco_sorulari.csv`, `veri/bilanco_takvimi.csv` |
| Makro ve dönemsel takvim | `veri/takvim.csv` |
| Tahminler | `09_tahmin_karnesi.md` |
| Kanıtlar | `veri/kanit_defteri.csv` |
| Kuyruklar, oturum sayıları, günün işi, modül tarihleri | `arastirma/plan.json` |
| Havuz | `veri/izinli_hisseler.json` (yoksa portföy hisseleri) |
| İşlemler ve gerçek ağırlıklar | `veri/islem_gunlugu.csv`, `veri/gercek_agirliklar.csv` |
| Fiyatlar | `veri/closes.csv` |

`PANO.md` ile DURUM'un rakam bölümleri `kod/pano.py` tarafından üretilir; elle düzenlenmez.

## 2. Programlar (sayıyı model değil kod hesaplar)
- `pano.py`: PANO.md ve DURUM rakamları
- `ic_baglam.py`: sabah iç bağlam
- `gunun_isi.py`: bugünün modülleri ve bilginin değerine göre iş sırası
- `kurulum_kontrol.py`
- `tahvil_panosu.py`
- `gunluk_bant.py`
- `begeni.py`: beğeni sırası (tez olasılığı + bugünkü fiyatın verdiği pay); oturum özetinin kaynağı
- `goreceli_guc.py`
- `evalp.py`, `golge.py`, `sim.py`
- `karne.py`: Brier
- hisseye özel betikler: `*_kalite.py`, `*_asagi_yon.py`
- `sektor_arz_olcu.py`
- `ters_dcf.py`: ilk kullanımda yazılır

Her yeni betik ilk çalıştırmada elle bir kez doğrulanır.

- `kod/telafi.py`: yarım iş kaydı (ac/kapat/deneme) ve motor eksik kontrolü (10 §8), `veri/yarim_isler.csv`.
- `kod/korelasyon.py`: portföy hisselerinin 20/60/250 gün ortalama ikili korelasyonu → `veri/korelasyon.csv` (80 §8).

## 3. Kaynak kuralları
- **X:** önce twitterapi.io (`invest/x_api`; anahtar `~/.gizli/twitterapi_key`, depoya yazılmaz). Dar sorgu. Yanıtlar ve uzun metinler okunur. Apify yalnız yedektir (maxResults 2). Günde en çok ~12.000 kredi; kredi kaydı `invest/x_api/kredi_log.txt`.
- **Piyasa verisi:** önce Unusual Whales. Fiyat için günlük kapanış (`get_ticker_close_prices` 3M/1Y ya da ohlc limit=1); 10 dakikalık mum çekilmez. Alpha Vantage tweet tarafıyla ortak, günde ~25 istek; yalnız eksikler ve görüşme dökümleri için.
- **Makro:** FRED ve Hazine CSV'leri önce.
- **SEC:** sec.gov ilk denemede açılmazsa tekrar denenmez. Şirket yatırımcı ilişkileri sayfası, UW tabloları, sec-api ya da last10k özetleri kullanılır.
- **Web:** WebSearch "standard", aramalar aynı turda. Paralı ya da girişli sayfa dolanılmaz.

## 4. Öncü gösterge sepeti (aylık, her ayın 10-15'i)
`veri/oncu_aylik.csv` ve `kod/oncu.py`. İçerik:
- Tayvan ve Kore tedarikçilerinin aylık gelirleri:
  - optik: InP epitaksi ve lazer (LandMark, VPEC)
  - güç/soğutma: Delta, AVC/Auras
  - sunucu: Wiwynn, Quanta, Foxconn
- TSMC aylık geliri
- Kore yarı iletken ihracatı
- ERCOT/PJM büyük yük verileri

Her gösterge için yıllık değişim, 3 aylık eğilim ve rehberle uyum yazılır. ±%15 sapma 40 §6 tetikleyicisidir. Gösterge önce 4-8 çeyreklik geçmişle sınanır; ilişkisi zayıfsa sepetten çıkarılır.

## 5. Devir (yeni hesap ya da sohbet)
`README.md` "Devir kontrol listesi" eksiksiz uygulanır:
- `kod/ic_baglam.py` ve `kod/kurulum_kontrol.py` çalıştırılır.
- Defterlerin özet kartları ve `plan.json` okunur.
- Bilanço soruları, bekleyen kararlar ve kural önerileri okunur.
- **Hesaba özel ayarlar:** izinli alan adları (api.twitterapi.io, fred.stlouisfed.org, home.treasury.gov ve `invest/YENI_HESAP_KURULUM.md` listesi), X anahtarı, bağlayıcılar (UW, AV, Apify), görevler.
- **Görevler:** "Portföy: motor" (yeni oturumlu sabit görev, 07:43), takvimdeki olay görevleri ve tekrarlayan "Portföy: telafi nöbetçisi" (10 §8; tekrarlayan olduğu için devir.py taşımaz, yeni hesapta elle kurulur). Ayrıntı `gorevler.md`.

Eksikler Enes'e tek mesajda sorulur; giderilene kadar günlük mesajda hatırlatılır.
