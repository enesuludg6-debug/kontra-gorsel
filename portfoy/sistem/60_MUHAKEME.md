# 60 · Muhakeme: çelişen görüşlerden karara (eski 13 + 08 §1-5, §12)

Kaynak toplamak araçtır; karar muhakemeyle verilir. Her gün en az 1 makro, çalışılan her sektör için 1 ve her hisse için 1 muhakeme kartı yazılır (bugünün en önemli 1-3 çelişkisi). Kartlar `arastirma/muhakeme/<tarih>_<konu>.md`.

## 1. Soruyu kur
1. Çelişki tek, cevaplanabilir ve ölçülebilir bir soruya çevrilir: ne, ne kadar, ne zamana kadar. Ölçülemeyen görüş "anlatı" olarak kalır.
2. Tanımlar eşitlenir: gelir mi sipariş mi, GAAP mı düzeltilmiş mi, seviye mi ivme mi. Çelişkilerin çoğu burada çözülür.

## 2. Anlaşmazlığın kaynağı (önce "neden farklı düşünüyorlar?")
| Tür | Çözüm |
|---|---|
| Farklı veri | Birincil ve yeni olan kazanır |
| Aynı veri, farklı yorum | Her yorumun şu an gözlenebilir başka bir sonucuna bakılır |
| Farklı zaman ufku | Bizim ufkumuza (12 ay) dokunan alınır, diğeri zamanlama notu olur |
| Farklı varsayım | Kilit varsayım kendi verimizle test edilir, duyarlılık yazılır |
| Farklı çıkar | Ağırlık düşer, bağımsız teyit aranır |
| Farklı bilgi erişimi | Veriye yakın olan ağırdır, yine de sınanır |

## 3. Ayırt edici kanıt
- "A doğruysa bugün şunu görmeliydik, B doğruysa şunu" yazılır; sonra hangisinin gerçekten görüldüğüne bakılır. İki tarafın da açıkladığı kanıt kararı değiştirmez. Eksik kanıt da kanıttır.
- **Önce taban oran (dışarıdan bakış), sonra içeriden bakış.** Aralarında 20 puandan büyük fark varsa gerekçesi yazılır; gerekçe zayıfsa hüküm dışarıdan bakışa yaklaştırılır.
- **Önce veri:** görüşler okunmadan ham veriyle bir ön hüküm yazılır. Kartta "ön hüküm → son hüküm" ve hükmü değiştiren görüş yazılır (çapalama kontrolü).
- **Mekanizma testi:** her tarafın neden-sonuç zinciri yazılır; her halka doğrulandı / doğrulanamadı / çürütüldü diye işaretlenir. Haklı taraf zinciri en sağlam olandır.

## 4. Kaynakları tart
- Ses değil, bağımsız akıl yürütme hattı sayılır (kök kaynak).
- **Bilinen eğilimler:**
  - Kurumlar uzlaşıya yakın durur, geç revize eder, hedefleri fiyatı izler, ama disiplinlidir.
  - X hızlıdır ve erken sinyal yakalar, ama uç görüşü ve teşviki büyütür.
- İsabet alan bazında ağırlık olur (80 §1). Konuya en yakın kaynak en ağırdır.

## 5. Sentez ve karar (eski 08 §12, büyük resim)
1. **Kanıt defteri** `veri/kanit_defteri.csv`: tarih, kanıt, kaynak ve türü, tez(ler), yön, güç, ufuk, sürpriz mi, kök kaynak.
2. **Çifte sayım temizliği:** aynı olaydan türeyen = tek kanıt.
3. **Ağırlık sırası:** birincil > rehber ve sipariş > görüşmedeki somut söz > isabetli kurum > diğer > X. Ölçülebilir, sürpriz ve tezin merkezine dokunan kanıt daha ağır basar.
4. **Teze göre topla, sayma:** her tez için olumlu, olumsuz ve net etki yazılır; olasılık 70 §2 ölçeğiyle güncellenir.
5. **Belirleyici değişken** ve netleşme tarihi yazılır; takvime ve soru kaydına girer.
6. **Hiyerarşi ve zincir:** makro → sektör → hisse. Güçlü bir makro olumsuz, çok sayıda hisse olumlusunu geçersiz kılabilir. İkinci derece etkiler yazılır.
7. **Ne fiyatlanmış:** konsensüs, fiyat tepkisi, opsiyon. Fiyatlanmış olmak görüşü yanlış yapmaz, yalnız beklenen ek getiriyi azaltır.
8. **Zaman ufuklarını ayır.**
9. **Gerçek denge** varsa olasılık zorla itilmez; "belirsizlik arttı" yazılır, pozisyon değişmez, izleme sıklaşır.
10. **Büyük resim hükmü:** 3-5 cümle. DURUM'a yazılır.

## 6. Kartın içeriği
1. Soru (ölçülebilir) ve katman.
2. Pozisyonlar: A ve B; bağımsız hat sayısı ve en güçlü savunucu.
3. Anlaşmazlık türü; tanım farkı varsa giderilmiş hali.
4. Taban oran (dışarıdan) ve içeriden tahmin.
5. Ayırt edici kanıtlar (görülen); kararı değiştirmeyenler ayrı satırda.
6. Mekanizma zinciri ve halkaların durumu.
7. Belirleyici değişken ve tarih.
8. Uzlaşı ve fiyatlanan (yalnız bilgi).
9. Hüküm: ön → son olasılık, kanıt sağlamlığı (zayıf / orta / güçlü), tezlere etkisi.
10. Ters sınama: kararı yanlış çıkarabilecek 3 neden ve çürütülemeyen nokta ("açık risk").
11. En yakın tarihsel analog (`arastirma/muhakeme/arsiv_analog.md`).
12. Geçmiş hata kontrolü (`veri/muhakeme_hatalari.csv`).
13. "Fikrimi ne değiştirir": ölçülebilir kriter ve tarih; 09'a ve soru kaydına girer.

**Kurallar:** ortadan bölme yasaktır (ya kanıt bir tarafı destekler ya açık olasılık verilir). Çoğunluk ne kanıttır ne karşı kanıt.

**Katmanlar arası tutarlılık:** makro görüşle çelişen sektör ya da hisse tezi işaretlenir; ya tez ya görüş düzeltilir. Bir kaynak bir katmanda kabul, diğerinde ret ediliyorsa nedeni yazılır.

## 7. Özel muhakeme işleri
1. **İddia denetimi** (ayda en az bir kez her katmanda ve her büyük kararda):
   - En güçlü karşı tez metni 15-20 tek iddiaya bölünür; her iddia sağlam / yarı doğru / yanlış / yanlışlanamaz diye puanlanır.
   - Sağlam iddialar "açık risk" olur.
   - **Simetri:** aynı ay kendi en güçlü boğa tezimiz de aynı denetimden geçer.
   - Kayıt: `<tarih>_<konu>_iddia_denetimi.md`.
   - İlk denetimler: makroda "AI yatırımı finansman balonu"; hissede COHR ve RKLB ayı tezleri.
2. **Enes'in paylaşımları** (`veri/enes_paylasimlari.csv`; beğeni ya da beğenmeme kanıt ağırlığını değiştirmez):
   - kısa iddia denetimi
   - yazarın çıkarı ve isabeti
   - çelişiyorsa muhakeme kartı
   - sağlam iddialar kanıt defterine
   - ilgili deftere çapraz not; konu kuyruktaysa o oturumda çelişki olarak ele alınır
   - yöntem önerisi varsa kural önerisine dönebilir
   
   Sohbette sorulursa hemen kısa değerlendirme yapılır; derin işleme sonraki motorda. Sonuç mesajda tek satırla yazılır.
3. **Büyük karar** (70 §4 tanımı): boğa-ayı tartışması (taraflar rastgele A/B, en çok 3 tur, kaynaksız iddia sayılmaz) ve tek, araçsız hakem ajanı. Hakem üç rolü birlikte yürütür: Kanıt, Tarih, Piyasa. Her rol gerekçesini, A olasılığını, kanıt sağlamlığını ve hükmü değiştirecek gözlemi yazar. Hakem hükmü karar kartına ve Enes'e gider. Portföyün ≥%15'ini değiştiren kararlarda ek olarak gerekçemizi görmeyen tek bir ajan (çeyrekte en çok 1).

## 8. Mesaja yansıma
Her katmanın en önemli çelişkisi 2-3 satırla yazılır: "A diyor X, B diyor Y; ayrışma sebebi; ayırt edici kanıt; hükmüm (%); neyle netleşir (tarih)."

## 9. Önyargı kontrol listesi (her öneriden önce)
- doğrulama yanlılığı (karşıt kaynak sayısı en az destekleyen kadar mı?)
- çapalama
- batık maliyet
- yakınlık
- sahiplik etkisi ("bugün sıfırdan alır mıydık?")
- aşırı güven (karne ne diyor?)
- kayıp korkusu ve FOMO
- büyük şirket yanlılığı: kaynak ve kurum notu bolluğu güveni şişirmez, az izlenen şirket ve sektör eşit standartla tartılır
