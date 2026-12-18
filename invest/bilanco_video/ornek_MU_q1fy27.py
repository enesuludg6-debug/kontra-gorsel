# -*- coding: utf-8 -*-
TICKER = "MU"
BASLIK_UST = "Micron · Mali 2027 1. çeyrek görüşmesi · 17 Aralık 2026"
KAYNAK = "Micron mali 2027 1. çeyrek görüşme metni."
# Her video: baslik, sahne listesi. Sahne = (rol, konusmaci etiketi, ses, [(en, tr), ...], stat)
QV = "am_michael"
BHATIA = ("Manish Bhatia · Başkan ve COO", "am_adam")
MURPHY = ("Mark Murphy · CFO", "am_eric")
DEBOER = ("Dr. Scott DeBoer · Teknoloji ve Ürün Başkanı", "am_onyx")

VIDEOS = [
 dict(slug="01_dram_nand_siki", title="DRAM ve NAND 2027-2028'de ne kadar sıkı olacak?",
  scenes=[
   ("Q", "Jim Schneider · Goldman Sachs", QV, [
     ("Last time you said DRAM would be tighter in twenty twenty seven than in twenty twenty six, and tighter again in twenty twenty eight.",
      "Geçen sefer DRAM'in 2027'de 2026'dan, 2028'de de 2027'den daha sıkı olacağını söylemiştiniz."),
     ("Has that view changed? And how could the MATCH Act affect Chinese memory makers?",
      "Bu görüş değişti mi? MATCH Yasası Çinli bellek üreticilerini nasıl etkiler?")], None),
   ("A", BHATIA[0], BHATIA[1], [
     ("We have said twenty twenty seven and twenty twenty eight are tighter than twenty twenty six, and we repeated that since.",
      "2027 ve 2028'in 2026'dan daha sıkı olacağını söyledik, sonra da tekrarladık."),
     ("Today, DRAM is still tighter in both years than in twenty twenty six.",
      "Bugün DRAM, her iki yılda da 2026'dan daha sıkı görünüyor."),
     ("NAND in twenty twenty seven and twenty twenty eight is as tight as it was in twenty twenty six.",
      "NAND ise 2027 ve 2028'de 2026 kadar sıkı."),
     ("On the MATCH Act, we don't comment on policy. We point to our U.S. investments, including Idaho, Syracuse, and a new advanced packaging site in New York.",
      "MATCH Yasası'nda politika yorumu yapmıyoruz. ABD yatırımlarımızı öne çıkarıyoruz: Idaho, Syracuse ve New York'ta yeni paketleme tesisi.")],
    "DRAM: 2027-2028 > 2026 (daha sıkı)\nNAND: 2027-2028 ≈ 2026"),
 ]),
 dict(slug="02_bit_arzi_sca", title="Bellek arzı ne kadar büyüyecek, uzun vadeli sözleşmeler nerede?",
  scenes=[
   ("Q", "Chris Caso · Wolfe Research", QV, [
     ("How fast will bit supply grow in twenty twenty seven, and what drives it?",
      "2027'de bit arzı ne kadar büyüyecek, bunu ne sürüklüyor?"),
     ("Last quarter, strategic customer agreements covered about thirty five percent of your business, with fifty percent as the goal. Where are they now?",
      "Geçen çeyrek stratejik müşteri anlaşmaları işin yaklaşık %35'ini kapsıyordu, hedef %50'ydi. Şimdi nerede?")], None),
   ("A", "Micron yönetimi", "am_adam", [
     ("Most bit growth in twenty twenty seven comes from node transitions, like one gamma DRAM and G nine NAND.",
      "2027'deki bit büyümesinin çoğu, 1-gamma DRAM ve G9 NAND gibi üretim teknolojisi geçişlerinden geliyor."),
     ("Idaho's first fab starts production in mid twenty twenty seven, and takes a few quarters to matter.",
      "Idaho'daki ilk fabrika 2027 ortasında üretime başlıyor, etkisi birkaç çeyrek sonra hissedilecek."),
     ("DRAM bit growth is in the low twenties percent in both twenty twenty seven and twenty twenty eight.",
      "DRAM bit büyümesi 2027 ve 2028'de yüzde yirmilerin düşük seviyesinde."),
     ("Strategic agreements now cover the high thirties percent. Over eighty percent of the rest of fiscal twenty twenty seven volume is committed, and nearly half of fiscal twenty twenty eight.",
      "Stratejik anlaşmalar artık yüzde otuzların yükseğini kapsıyor. Mali 2027'nin kalan hacminin %80'inden fazlası taahhütlü, mali 2028'in de neredeyse yarısı.")],
    "Stratejik anlaşma kapsamı: %30'ların yüksek seviyesi\nMali 2027 kalan hacim: %80+ taahhütlü"),
 ]),
 dict(slug="03_hbm_fiyat_marj", title="HBM fiyatları artıyor, marj neden yatay?",
  scenes=[
   ("Q", "Joe Quatrochi · Wells Fargo", QV, [
     ("Higher HBM prices start this quarter. Why don't they offset the rising costs?",
      "Daha yüksek HBM fiyatları bu çeyrek başlıyor. Artan maliyetleri neden dengelemiyor?"),
     ("And how did you estimate that export restrictions could cut industry bit supply in twenty twenty eight?",
      "İhracat kısıtlamalarının 2028'de sektör bit arzını azaltabileceği tahminine nasıl vardınız?")], None),
   ("A", "Micron yönetimi", "am_eric", [
     ("The cost increases are already in guidance: incentive pay, startup costs and higher materials.",
      "Maliyet artışları rehberliğe zaten dahil: prim ödemeleri, tesis açılış maliyetleri ve yüksek malzeme fiyatları."),
     ("Together they weigh about three quarters of a point on margin.",
      "Birlikte marjı yaklaşık 0,75 puan aşağı çekiyor."),
     ("HBM pricing resets on January first for annually contracted volume. That narrows the gap with regular DRAM, but HBM remains less profitable.",
      "Yıllık sözleşmeli HBM hacminde fiyatlar 1 Ocak'ta sıfırlanıyor. Bu, normal DRAM ile farkı kapatıyor ama HBM hâlâ daha az kârlı."),
     ("On export limits, stronger demand from other data center customers more than offsets the impact.",
      "İhracat sınırlarında ise diğer veri merkezi müşterilerinden gelen güçlü talep etkiyi fazlasıyla dengeliyor.")],
    "Ek maliyet etkisi: ≈ 0,75 puan marj\nHBM fiyat sıfırlama: 1 Ocak"),
 ]),
 dict(slug="04_2028_guveni_hbm", title="2028 talebine güven neye dayanıyor?",
  scenes=[
   ("Q", "Vivek Arya · Bank of America", QV, [
     ("End demand can swing. What gives you confidence in twenty twenty eight?",
      "Nihai talep dalgalanabilir. 2028 için güveninizi ne besliyor?"),
     ("And what protects your cash flow if demand disappoints?",
      "Talep hayal kırıklığı yaratırsa nakit akışınızı ne korur?")], None),
   ("A", BHATIA[0], BHATIA[1], [
     ("Token demand and GPU rental rates are strong, and compute supply can't keep up.",
      "Token talebi ve GPU kiralama fiyatları güçlü, hesaplama arzı talebe yetişemiyor."),
     ("Strategic agreements now cover twenty twenty seven through twenty twenty nine.",
      "Stratejik anlaşmalar artık 2027'den 2029'a kadar uzanıyor."),
     ("Every HBM customer and most DRAM customers asked for more capacity, at premium pricing. Several agreements run beyond twenty thirty.",
      "Her HBM müşterisi ve çoğu DRAM müşterisi, primli fiyatla daha fazla kapasite istedi. Bazı anlaşmalar 2030'u aşıyor.")], None),
   ("A", DEBOER[0], DEBOER[1], [
     ("Trade ratios keep rising: about three times for HBM three E, about four times for HBM four, and over five times for HBM five.",
      "Takas oranı yükseliyor: HBM3E'de yaklaşık 3 kat, HBM4'te yaklaşık 4 kat, HBM5'te 5 katın üzeri."),
     ],
    "Takas oranı (normal DRAM'e göre wafer tüketimi):\nHBM3E ≈ 3x · HBM4 ≈ 4x · HBM5 5x+"),
 ]),
 dict(slug="05_geri_alim", title="Hisse geri alımı formülsüz mü olacak?",
  scenes=[
   ("Q", "Harlan Sur · J.P. Morgan", QV, [
     ("About six months ago you suggested returning all excess free cash flow over time.",
      "Yaklaşık altı ay önce, fazla serbest nakit akışının zamanla tamamının iade edilebileceğini ima etmiştiniz."),
     ("Why no longer commit to that formula?",
      "Neden artık bu formüle bağlı kalmıyorsunuz?")], None),
   ("A", MURPHY[0], MURPHY[1], [
     ("We still expect to return excess cash over time.",
      "Fazla nakdi zamanla iade etmeyi hâlâ bekliyoruz."),
     ("We announced the largest buyback authorization in company history.",
      "Şirket tarihinin en büyük geri alım iznini açıkladık."),
     ("In just days, we bought back more than twice our cumulative historical repurchases.",
      "Sadece günler içinde, geçmişte toplam yaptığımız geri alımın iki katından fazlasını yaptık."),
     ("Going forward, repurchases will be opportunistic, so we won't use a formula.",
      "Bundan sonra geri alımlar fırsatçı olacak, bu yüzden bir formül kullanmayacağız.")],
    "Şirket tarihinin en büyük geri alım izni\nSonrası: formülsüz, fırsatçı"),
 ]),
 dict(slug="06_akilli_telefon", title="Akıllı telefon pazarı ne zaman toparlanır?",
  scenes=[
   ("Q", "Kevin Cassidy · Rosenblatt Securities", QV, [
     ("You expect smartphones to return to growth in the second half of twenty twenty seven.",
      "Akıllı telefonların 2027'nin ikinci yarısında büyümeye döneceğini bekliyorsunuz."),
     ("Is that year over year or sequential, and what supports it?",
      "Bu yıllık mı, çeyreklik mi, ve neye dayanıyor?")], None),
   ("A", "Micron yönetimi", "am_eric", [
     ("It is year over year growth.",
      "Bu, yıllık bazda büyüme."),
     ("Smartphone units fell in the high teens in twenty twenty six, mostly in the second half.",
      "Telefon satış adetleri 2026'da yüzde onların yüksek seviyesinde düştü, düşüşün çoğu ikinci yarıda."),
     ("Declines continue through the first half of twenty twenty seven. Then channel inventory clears and AI phones spark a refresh cycle.",
      "Düşüş 2027'nin ilk yarısında sürüyor. Sonra kanal stokları eriyor ve yapay zekâ telefonları yenileme döngüsü başlatıyor."),
     ("Micron is also exiting managed NAND for phones, so its exposure will be DRAM only.",
      "Micron ayrıca telefonlarda yönetilen NAND işinden çıkıyor, yani telefon tarafında yalnızca DRAM kalacak.")],
    "Telefon adetleri 2026: yüksek %10'lar düştü\nBüyüme dönüşü: 2027 2. yarı (yıllık)"),
 ]),
 dict(slug="07_capex_yonu", title="Yatırım harcamaları 2027'den sonra nereye gidiyor?",
  scenes=[
   ("Q", "Harsh Kumar · BMO", QV, [
     ("What does CapEx look like beyond twenty twenty seven?",
      "2027'den sonra yatırım harcamaları nasıl görünüyor?"),
     ("And what signals would make you slow spending in the cycle?",
      "Döngüde harcamayı yavaşlatmanız için hangi sinyaller gerekir?")], None),
   ("A", "Micron yönetimi", "am_adam", [
     ("Construction is approaching half of twenty twenty seven CapEx, and stays a large share as fabs come online through the decade.",
      "İnşaat, 2027 yatırım harcamasının yarısına yaklaşıyor ve fabrikalar on yıl boyunca devreye girdikçe büyük pay olarak kalacak."),
     ("We have an expanded partnership with ASML, and flexibility to equip fabs based on technology, cleanroom timing and demand.",
      "ASML ile ortaklık genişledi; fabrikaları teknolojiye, temiz oda takvimine ve talebe göre donatma esnekliği var."),
     ("Signals to slow include customer inventories, end market demand, and the length of strategic agreements, some now beyond twenty thirty.",
      "Yavaşlama sinyalleri: müşteri stokları, nihai pazar talebi ve stratejik anlaşmaların süresi; bazıları artık 2030'u aşıyor.")],
    "İnşaat: 2027 yatırımının yarısına yakın\nYavaşlama sinyali: stoklar, talep, anlaşma süresi"),
 ]),
]
