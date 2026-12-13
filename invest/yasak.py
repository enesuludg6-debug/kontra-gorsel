#!/usr/bin/env python3
# YASAK KALIP TARAMASI (kesin kural 11; Enes 18.11 14:55: "benim görüşüm: ifadesini kullanmayacaksın, yasaklanmıştı").
# HER Buffer create_post'TAN ÖNCE ZORUNLU. Kullanım: python3 invest/yasak.py <<'EOF'
# <tweet metni>
# EOF
# Çıkış 0 = temiz, 1 = yasak var -> metni düzelt, tekrar tara, temizse at.
import re, sys

t = sys.stdin.read()
import re as _re; t = _re.sub(r"\s*https://x\.com/i/status/\d+\s*$", "", t)   # kural 148-4-C: sondaki alıntı linki serbest
low = t.lower()
hata = []

KALIP = ["benim okumam", "benim görüşüm", "görüşüm:", "yorumum", "bence önemli nokta şu", "asıl ilginci", "asıl ilginç", "asıl önemli", "bence ilginç olan", "ilginç olan şu",
         "burada kritik olan", "işin özü", "önemli nokta:", "sonuç olarak", "özetle", "kısaca", "bir de şu var",
         "kısa bir flood", "bu bence çok şey anlatıyor", "mesaj net", "dikkat çekiyor", "öne çıkıyor",
         "önemli bir gelişme", "nabız", "mercek altında", "gözler ", "ayrıca", "bununla birlikte",
         "risk tarafı da var", "yön net", "tablo net", "resim net", "durum net", "mesele şu", "sebep şu", "fark şu", "yine de yön", "peki ne anlama geliyor", "ters köşe", "asıl sınav", "kapı açılır", "okuyorum", "okumam", "okuması", "okunuşu", "okunuş", "olarak okumak", "olarak okunmalı", "şöyle oku", "böyle oku", "okumak gerek", "okumak lazım", "diye okuyorum", "okuyabiliriz", "hafife almıyorum", "hafife almamak", "hafife alınmamalı", "hafife alma", "göz ardı etmiyorum", "göz ardı etmemek", "göz ardı edilmemeli", "küçümsememek", "küçümsemiyorum", "küçümsenmemeli", "abartılı buluyorum ama", "abartılı bulurum", "abartılı buluyorum", "abartılı bulmam", "abartılı bulmuyorum", "abartılı geliyor", "ama riski de", "riski de var", "iki tarafı da var", "madalyonun", "bir yandan", "öte yandan", "her ne kadar", "şunu da belirtmek", "altını çizmek", "unutmamak gerek", "unutmamak lazım", "panik yapmıyorum", "panik yapmayın", "panik yapmamak", "panik yok", "paniğe gerek yok", "panikle satmıyorum", "sakin kalıyorum", "sakin kalmak", "soğukkanlı", "soğukkanlılık", "sabırlı olmak gerek", "sabırlı kalıyorum", "duygusal davranmıyorum", "duygusal davranmamak", "gürültüye kulak", "büyük resme bak", "büyük resim", "uzun vadeli düşünüyorum", "gördüğüm şey", "bu tabloda gördüğüm", "bu tabloda", "tablonun özeti", "kapıya koş", "çıkışa koş", "kapıya yığıl", "topluca kaç", "sürü psikolojisi", "sürü halinde", "korku satışı", "bıçak düşerken", "düşen bıçak", "fırtına", "deprem", "kan kaybı", "kan banyosu", "kıyamet", "tsunami", "kartopu", "domino etkisi", "kapı aralanıyor", "perde arkası", "asıl hikâye", "asıl hikaye", "hikâyenin özü", "işin özü şu", "resmin tamamı", "bakacağım tek", "ilk bakacağım satır", "bakacağım satır", "izlenecek tek kalem", "izlenecek kalem", "bakılacak tek kalem", "bakılacak tek rakam", "takip edilecek tek", "başka bir şey söylüyor", "başka bir şey anlatıyor", "başka bir hikâye", "başka bir hikaye", "manşet ", "manşetler ", "rakamlar başka", "veri başka", "tablo başka", "aslında başka", "farklı bir şey söylüyor", "sessizce", "fısıldıyor", "bağırıyor", "itiraf ediyor", "stres geçmiş", "stres bitmiş", "stres sürüyor", "stres hâlâ", "stres hala", "geçmiş değil", "bitmiş değil", "panik bitti", "panik geçti", "korku geçti", "korku bitti", "rahatlama geldi", "nefes aldı", "derin bir nefes"]  # Enes 13.12 22:50 "abartılı bulurum çok ai" # 54-D devamı (Enes 22:07 "stres geçmiş değil, bu da çok ai")  # Kural 54-D (Enes 23.11 22:06): veriye/manşete konuşma yükleyen YZ kalıpları  # Kural 64 (Enes 23.11 21:31): kalıplaşmış analist cümlesi yerine konuşma dili
for k in KALIP:
    if k in low:
        hata.append(f"yasak kalıp: '{k}'")

# Paragraf ya da satır başında etiket: ilk 8 kelimede iki nokta (madde işaretli rakam satırları hariç)
for p in re.split(r"\n+", t):
    s = p.strip()
    if not s or s.startswith(("•", "-", "$")):
        continue
    ilk = " ".join(s.split()[:8])
    if ":" in ilk and not re.search(r"\d:\d", ilk):
        hata.append(f"etiketli giriş (ilk 8 kelimede ':'): '{ilk}'")

# Her cümlenin başı: ilk 6 kelimede iki nokta (Enes 18.11 17:26: "Yine de yön net:" vb. ara cümle etiketi yasak)
for c in re.split(r"(?<=[.!?;])\s+|\n+", t):
    c = c.strip()
    if not c or c.startswith(("•", "-", "$")):
        continue
    ilk = " ".join(c.split()[:6])
    if ":" in ilk and not re.search(r"\d:\d", ilk):
        hata.append(f"cümle başında etiket (':'): '{ilk}'")


# Kural 54-F (Enes 25.11 17:19: "'Asıl sürpriz büyümede.', 'masadaki soru' vb ifadeler kullanma, çok ai gibi"):
# dramatik çerçeve/vurgu kalıpları. Olgu düz cümleyle, rakamla söylenir.
for r_, ad in [
    (r"\basıl (sürpriz|soru|mesele|haber|risk|cevap|konu|fark|olay|sorun|nokta|kazanan|kaybeden|test|hamle|tehlike|neden)", "'asıl X' vurgu kalıbı"),
    (r"masadaki (soru|seçenek|konu|ihtimal)", "'masadaki soru' kalıbı"),
    (r"\b(bu|o|şu) \w+(a|e|ya|ye|na|ne) (pek )?güven(mem|miyorum|irim|meyeceğim|mezdim|meyi bırakırım)\b|\bgüvenmem\.", "'bu X'e güvenmem' hüküm kapanışı (Enes 09.12 16:21 'çok ai')"),
    (r"yorum(lar)?(a|da) (yaz|belirt|paylaş)|yorumlara bırak|aşağıya yaz|rt'?(le|leyin|lemeyi)\b|retweet(le|leyin)|beğenip paylaş|paylaşmayı unutma|linki kopyala|kaydet(meyi)? unutma", "ETKİLEŞİM YEMİ (Enes 09.12 13:57 E; X kodu PROMOTES_REPLIES/SHARES/CLICKS: etiketlenen tweet o etkileşimden puan almaz)"),
    (r"(soru|tartışma) artık|artık tartışma konusu değil|tartışma konusu bile değil", "'soru artık / tartışma konusu değil' kalıbı"),
    (r"işin içi başka|işin rengi|işin aslı", "'işin içi başka' kalıbı"),
    (r"(bugünün|günün|haftanın) (ikinci |asıl |en )?büyük (riski|sorusu|sürprizi)", "'günün büyük riski/sürprizi' kalıbı"),
    (r"tablo .{0,25}(sertleşti|netleşti|değişti|karardı|aydınlandı)", "'tablo sertleşti/netleşti' kalıbı"),
    (r"\bbedeli \w+(da|de|ta|te)\b|bedeli ağır|faturası", "'bedeli X'te' kalıbı"),
    (r"artık \w+(da|de|ta|te) değil, \w+(da|de|ta|te)", "'artık X'te değil, Y'de' karşıtlık kalıbı"),
    (r"\b(rakamlarda|fiyatta|manşette|sayılarda) değil\b", "'cevap rakamlarda değil' karşıtlık kalıbı"),
    (r"manşet,|manşet\.|manşet ama", "'manşet' çerçeve kalıbı"),
    (r"zincir basit|denklem basit|hesap basit|mantık basit", "'zincir basit' kalıbı"),
    (r"oyunun kuralı|oyun değiştir|kartlar yeniden", "oyun/kart mecazı"),
    (r"\b(inanılmaz|çılgın|bomba gibi|uçtu|uçuşa geçti|çakıldı|roket gibi|kaçırmayın)\b", "89: heyecan/hype kelimesi (fon yöneticisi sakin yazar)"),
    (r"\b(fonumuz|fonumuzun|pozisyonumuz|yatırımcılarımız|müşterilerimiz)\b", "89: Enes'i fon yöneticisi gibi gösteren ifade (yalnız üslup)"),
    (r"akıllı para|kurumsal para (giriyor|çıkıyor|alıyor|satıyor)", "89: kaynaksız 'akıllı/kurumsal para' genellemesi"),
    (r"\b(bu|bugünkü|bugün|günün|haftanın|bu sabahki) (seans|satış|düşüş|yükseliş|hareket|tablo|gün|hafta|rally|ralli)\w* .{0,60}?(yansıması|ifadesi|göstergesi|fiyatlaması|sonucu|hikâyesi|hikayesi|testi)\b", "'bu seans X'in yansıması' soyut özet kalıbı"),
    (r"\w+(ın|in|un|ün|nın|nin|nun|nün) (hisselere|piyasaya|fiyatlara|borsaya|endekse) yansıması", "'X'in hisselere yansıması' kalıbı"),
    (r"büyüme hisselerinden genel bir kaçış|genel bir kaçış|risk iştahının (geri )?çekilmesi", "soyut 'genel kaçış' özeti"),
]:
    if re.search(r_, low):
        hata.append("54-F: " + ad)

# Kural 54-G (Enes 26.11 11:50: "'bunu talep sorunu saymam' çok ai gibi, bu ifadeleri kullanma"):
# hüküm yerine "saymam / olarak görmem / aynı gözle" sınıflandırma kalıpları ve "X değil, Y" karşıtlık hükümleri yasak.
# Görüş somut söylenir: hangi rakam, hangi seviye, ne olursa ne yaparım (ör. "1,03 milyonun altında kapanırsa satış derinleşir.").
for r_, ad in [
    (r"\b\w+ (sorunu|meselesi|krizi|sinyali|problemi|riski|zaafı)\s+(saymam|saymıyorum|sayılmaz|saymak için|olarak görmem|olarak görmüyorum)", "'bunu X sorunu saymam' sınıflandırma kalıbı"),
    (r"\b(saymam|saymıyorum|saymazdım|sayarım|sayıyorum)\b", "'saymam / sayarım' hüküm kalıbı"),
    (r"\bolarak (görmem|görmüyorum|görüyorum|görürüm|değerlendiririm|değerlendirmiyorum|okurum)\b", "'X olarak görmem/görüyorum' kalıbı"),
    (r"aynı gözle|bu gözle|o gözle", "'aynı gözle değerlendiririm' kalıbı"),
    (r"\b\w+(e|a|ye|ya) değil, \w+(e|a|ye|ya) bağlıyorum|\bbağlıyorum\b", "'X'e değil Y'ye bağlıyorum' kalıbı"),
    (r"fiyatlanan şey .{0,60}\bdeğil\b", "'fiyatlanan şey X değil, Y' karşıtlık kalıbı"),
    (r"kırılma noktam|benim eşiğim|benim çizgim", "'kırılma noktam' kişisel çerçeve kalıbı"),
]:
    if re.search(r_, low):
        hata.append("54-G: " + ad)


# KURAL 109 (Enes 28.11 11:49 "artık şirket isimlerini tweetlerde $TICKER şeklinde yazacaksın"): şirket adı yazılmaz, $TICKER yazılır.
SIRKET_TICKER = {
    "nvidia": "NVDA", "tesla": "TSLA", "apple": "AAPL", "microsoft": "MSFT", "alphabet": "GOOGL", "google": "GOOGL",
    "amazon": "AMZN", "meta": "META", "broadcom": "AVGO", "amd": "AMD", "marvell": "MRVL", "micron": "MU",
    "intel": "INTC", "tsmc": "TSM", "oracle": "ORCL", "netflix": "NFLX", "palantir": "PLTR", "nebius": "NBIS",
    "coreweave": "CRWV", "arm": "ARM", "qualcomm": "QCOM", "salesforce": "CRM", "adobe": "ADBE", "servicenow": "NOW",
    "snowflake": "SNOW", "crowdstrike": "CRWD", "cisco": "CSCO", "ibm": "IBM", "dell": "DELL", "supermicro": "SMCI",
    "super micro": "SMCI", "asml": "ASML", "applied materials": "AMAT", "lam research": "LRCX", "kla": "KLAC",
    "lumentum": "LITE", "coherent": "COHR", "astera": "ALAB", "vertiv": "VRT", "robinhood": "HOOD", "coinbase": "COIN",
    "uber": "UBER", "shopify": "SHOP", "spacex": "SPCX", "berkshire": "BRK.B", "jpmorgan": "JPM", "walmart": "WMT",
    "costco": "COST", "eli lilly": "LLY", "novo nordisk": "NVO", "applovin": "APP", "iren": "IREN", "oklo": "OKLO",
    "rocket lab": "RKLB", "sandisk": "SNDK", "western digital": "WDC", "seagate": "STX", "sk hynix": "SKHY",
}
_ek = r"(?:'?(?:nin|nın|nun|nün|in|ın|un|ün|a|e|ya|ye|da|de|ta|te|dan|den|tan|ten|ı|i|u|ü|yı|yi|yu|yü|la|le|yla|yle))?"
for ad_, tk_ in SIRKET_TICKER.items():
    m_ = re.search(r"(?<![\$\w])" + re.escape(ad_) + _ek + r"(?!\w)", low)
    if m_ and ("$" + tk_.lower()) not in low.replace(" ", "") or (m_ and ad_ in ("google", "alphabet") and "$goog" not in low):
        hata.append(f"109: şirket adı '{m_.group(0)}' yerine ${tk_} yaz (Türkçe ek kesme işaretiyle: ${tk_}'ın)")
    elif m_:
        # 109-B (Enes 30.11 20:56 onay, 14 gün deneme): ilk geçişte "Ad ($TICKER)" serbest; ad yalnız bir kez, sonrası ticker
        _adlar = re.findall(r"(?<![\$\w])" + re.escape(ad_) + _ek + r"(?!\w)", low)
        _parantez = re.search(re.escape(ad_) + r"\w*'?\w*\s*\(\$" + tk_.lower() + r"\)", low)
        if not (_parantez and len(_adlar) == 1):
            hata.append(f"109-B: şirket adı yalnız ilk geçişte 'Ad (${tk_})' biçiminde ve bir kez; sonrası ${tk_}")

# Kural 54-H (Enes 27.11 19:30: "'risk masada kalır.' böyle ibareler istemiyorum, çok yapay zekâ yazmış gibi"):
# süslü mecaz / kapanış vecizesi yasak. Kapanış düz ve ölçülebilir olur (ör. "Oran 1'in altına inene kadar temkinliyim.").
for r_, ad in [
    (r"\bmasa(da|ya|dan|nın|daki)\b", "'risk masada kalır / masaya geldi' mecazı"),
    (r"\bdenklem(i|in|de|e)?\b|\bterazi(si|de|nin)?\b|\bibre(si|yi|nin)?\b", "'denklem / terazi / ibre' mecazı"),
    (r"oyunun kural|kartlar(ı)? yeniden|top (artık )?\w+ (sahasında|elinde)|rüzgar(ı)? arka", "'oyunun kuralları / kartlar / top sahasında / rüzgar arkada' mecazı"),
    (r"\b(tablo|resim)(yu|u|yı|ı)? (boz|değiştir|netleş)|\bpusula|\bfırtına(nın)? (göz|öncesi)", "'tabloyu bozar / pusula / fırtına' mecazı"),
    (r"(kalabalık|piyasa|yatırımcı(lar)?|herkes)\w* (henüz |hâlâ |hala |daha )?(inanma|inanmıyor|ikna olma|ikna olmuş değil|kabullenme)", "'kalabalık henüz inanmadı' kişileştirme kalıbı (Enes 28.11 12:16 'çok AI gibi'); düz yaz: 'çoğu yatırımcı hâlâ korkuyor', 'korku endeksi hâlâ 25 altında'"),
    (r"\b(yönü(nü)?|sonuc(u|unu)?|kaderi(ni)?|gerisini|gidişatı) .{0,60}(belirler|belirleyecek|tayin eder|gösterecek)|^[^.\n]{0,40} (belirler|belirleyecek)\.|(asıl )?(sözü|kararı|son sözü) .{0,30}(söyleyecek|verecek)|(belirleyici|kilit) (olacak|olan) (şey|gelişme)", "'Yönü X ve Y belirler' kehanet/sunucu kapanışı (Enes 28.11 13:03 'çok AI ibaresi'); düz yaz: 'Pazartesi 26.000 üstünde kalırsa ...', 'Salı gecesi $MRVL bilançosuna bakacağım'"),
    (r"ciddiye al(ıyorum|ırım|mak gerek|mak lazım|ınmalı)|\bbu yüzden ben\b", "'bu yüzden ben X'i ciddiye alıyorum' yapay kanaat kalıbı (Enes 28.11 11:46); kanaati düz söyle: 'kırılım geçerli', '390 altına dönmedikçe yukarı bakıyorum'"),
    (r"(perde|sahne)(si)? (aralan|kapan|açıl)|\bsahneye çık|\bsöz(ü)? (artık )?\w+(da|de)\b", "'perde aralandı / söz X'te' mecazı"),
    (r"(^|[.!?\n]\s*)(\S+\s){0,2}(tutmaz|tutmuyor|doğru değil|öyle değil|eksik)\.", "kısa merak cümlesi / tek cümlelik hüküm ('Bir kısmı tutmaz.', Enes 09.12 11:49 'çok ai'); neyin tutmadığını aynı cümlede rakamla söyle"),
    (r"\b(risk|mesele|sorun|tehlike|asıl soru)\w* .{0,25}(da|de|ta|te) değil\b|risk prim(i|ini) (ister|isteyecek|talep)", "'risk X'te değil, Y'de' karşıtlık çerçevesi / soyut 'risk primi ister' kapanışı (Enes 09.12 11:47 'çok ai'); somut yaz: kim, ne zaman, hangi rakam"),
]:
    if re.search(r_, low):
        hata.append("54-H: " + ad)

# KURAL 114 — YAPAY ZEKÂ YAZIM İZLERİ (Enes 28.11 19:45: 'tezi bozar, risk masada, ben acele etmiyorum vb. tüm ifadeleri araştır, çok kapsamlı, bunları kullanma')
# Kaynak: Pangram 'Yapay zeka ile yazılmış metnin 9 belirtisi' (markdown, YZ ifadeleri, uzun tire, madde yığını, üçlüler,
# 'sadece X değil Y de', olağandışı unicode, sohbet botu açılışı, ✅🚀 emojileri), Decrypt/NCC/Fast Company ('X değil, Y'
# negatif paralellik, aşırı düzgün ritim, dengeli temkin), Grammarly/Miessler (delve, at its core, crucial, it's worth noting)
# + kendi tweet geçmişimizden çıkan Türkçe sistem klişeleri. Tam liste ve gerekçe: invest/YZ_IZLERI.md
YZ114 = [
    # --- yapısal kalıplar ---
    (r"\b(sadece|yalnızca|yalnız|salt)\b[^.\n]{0,50}\bdeğil\b", "'sadece X değil, Y de' kalıbı"),
    (r"\bdeğil\s*[,;]\s*(bu|o|asıl|tam|aksine|tersine|\w+dır\b|\w+dir\b)", "'X değil, Y' negatif paralellik"),
    (r"\b\w+(dan|den|tan|ten)\s+çok\s+\w+\s+(ile ilgili|meselesi|hikâyesi|hikayesi)", "'X'ten çok Y meselesi' kalıbı"),
    (r"[—–]", "uzun tire (— / –): virgül ya da nokta kullan"),
    (r"[→⇒➜✅✔❌🚀⚠️📈📉🔥💡👉]", "YZ unicode/emoji işareti"),
    (r"^\s*(elbette|tabii ki|tabii!|harika soru|memnuniyetle|işte\b)", "sohbet botu açılışı ('Elbette / İşte ...')"),
    (r"\b(peki|sonuç mu|neden mi|nasıl mı|ne mi)\b[^.\n]{0,40}\?", "kendi sorup kendi cevaplama (retorik soru)"),
    (r"\*\*|^#+\s", "markdown biçimi"),
    # --- Enes'in yasakladığı sistem klişeleri (28.11) ---
    # --- Enes 30.11 20:23: "haklı bulurum, görüşüm değişir, iskonto gibi terimleri çok kullanıyorsun, çok yapay zeka gibi" ---
    (r"\bbu\s+(bir\s+)?[^.\n]{0,40}\bdeğil\b|\bbir\s+\w+\s+(kumar|oyun|bahis|tesadüf)\w*\s+değil", "127: 'Bu bir X değil' tanım-reddi kalıbı yasak (Enes 30.11 20:47 'çok yapay zeka'). Ne olduğunu doğrudan söyle"),
    (r"gündeme gel|sarsıntı|sınav\w*|nefes al|nefes ver|fırtına|yakıt(?!\s*hücre)|rüzgar|dalga\w* (yükseldi|vurdu|geldi)|kapı(yı)? aç|ateşle(?!me\b|me test)|alarm zil|sahne|perde|oyunun kural|masaya|çıta|vites|fren|gaza bas|yol haritası|kilit taşı|turnusol|barometre|termometre", "128: mecaz/süslü ifade yasak (Enes 30.11 20:50 'çok fazla mecaz istemiyorum'). Düz söyle: 'destek 687', 'trend devam ediyor'"),
    (r"kumar", "127: 'kumar' kelimesi yasak (Enes 30.11, iki akış tweetinde tekrar)"),
    (r"haklı\s+(bul|çık|gör|say)", "125: 'haklı bulurum / haklı çıkar' kalıp kapanışı yasak (Enes 30.11). Ne düşündüğünü düz söyle"),
    (r"iskonto", "125: 'iskonto' yasak (Enes 30.11). 'ucuz', 'düşük fiyat', 'X katla işlem görüyor' de"),
    (r"katalizör|asimetri", "125: 'katalizör/asimetri' jargonu yasak (Enes 30.11). 'şubattaki bilanço belirleyecek' değil, 'şubattaki bilanço önemli' gibi düz yaz"),
    (r"tez(i|im|imiz)?\s+(boz(?!ulmadıkça düşüşler)|çök|geçersiz)", "'tezi bozar / tezim bozulur' klişesi: ne yapacağını düz söyle ('124'ün altına inerse çıkarım')"),
    (r"\brisk\w*\s+masa|\bmasada\b", "'risk masada' klişesi"),
    (r"acele etmiyorum|acele etmem|aceleci değilim|sabırla bekliyorum|sabırlı kalıyorum", "'ben acele etmiyorum' klişesi"),
    (r"panik yapmıyorum|sakin kalıyorum|soğukkanlı", "ruh hali klişesi"),
    (r"yanıldığımı kabul ederim|yanılmış olurum|haksız çıkarım", "'yanıldığımı kabul ederim' kapanış klişesi"),
    (r"daha rahat ederim|içim rahat|rahat uyurum", "'daha rahat ederim' duygu klişesi"),
    (r"\bteyit (eder|sayarım|sayıyorum|olur)\b|\bonay(lar|layacak)\b", "'X üstü teyit eder' şablon kapanışı: 'X'i geçerse eklerim' gibi düz yaz"),
    (r"risk/ödül\w* (alım|satım) tarafında|asimetri(k)? (alım|yukarı) yönlü", "'risk/ödül alım tarafında' şablonu"),
    (r"benim ayrıştığım|ayrıştığım (yer|nokta|değişken)", "'benim ayrıştığım yer bu' şablonu"),
    # --- Türkçe YZ sözlüğü ---
    (r"(şunu|altını) (özellikle )?(belirtmek|çizmek|vurgulamak) (gerekir|lazım|isterim)|unutmamak gerekir|göz ardı edilmemeli|dikkat çekmek gerekir", "'şunu belirtmek gerekir' YZ kalıbı"),
    (r"derinlemesine|kritik (öneme|nokta|rol|eşik)|kilit (rol|önem)|hayati önem|vazgeçilmez|çığır açan|dönüştürücü|oyun değiştirici|paradigma", "YZ abartı sözlüğü (kritik, kilit rol, çığır açan...)"),
    (r"yeni bir (dönem|sayfa|çağ)(ın)? (başla|açıl|kapı)|kapı(larını)? aral|ufuk aç", "'yeni bir dönemin kapısı' mecazı"),
    (r"\b(sonuç olarak|özetle|kısacası|günün sonunda|nihayetinde|tüm bunlar|her şeyin ötesinde)\b", "YZ özet bağlacı (sonuç olarak, özetle, günün sonunda)"),
    (r"büyük resim|resmin tamamı|madalyonun (öbür|diğer) yüzü|işin özü|asıl mesele|asıl soru|meselenin özü", "'büyük resim / işin özü' kalıbı"),
    (r"gözler \w+(e|a|ye|ya|te|ta|de|da)\b|mercek altı|nabzını tut|perde arkası|zaman gösterecek|bekleyip göreceğiz", "'gözler X'te / zaman gösterecek' sunucu kalıbı"),
    (r"kayda değer|dikkat çekici|çarpıcı bir|merak konusu|göze çarpıyor", "'kayda değer / çarpıcı' YZ sıfatı"),
    (r"işaret ediyor|sinyal(ini)? veriyor|ipucu veriyor|gösteriyor ki|bu da gösteriyor", "'işaret ediyor / sinyal veriyor' yorum kalıbı: rakamla söyle"),
    (r"temkinli iyimser|dengeli bir yaklaşım|ölçülü bir|her iki tarafı", "dengeli temkin kalıbı ('temkinli iyimserim')"),
    (r"yol haritası|\bpusula|\bfırtına|\brüzgar\b|\bdalga(sı)?\b|\bdümen", "mecaz (yol haritası, pusula, fırtına, rüzgar, dalga)"),
    (r"bir yandan[^.\n]{0,80}diğer yandan", "'bir yandan ... diğer yandan' denge kalıbı"),
    (r"(yatırımcılar|okurlar) için (ne )?anlamı|ne anlama geliyor", "'yatırımcılar için ne anlama geliyor' sunucu kalıbı (yalnız Enes'e mesajda serbest)"),
    (r"ilginç bir (çelişki|tablo|durum)|garip bir durum var", "hazır açılış ('ilginç bir çelişki / garip bir durum var'): doğrudan olguyla başla"),
]
YZ114 += [
    # --- 114-B (Enes 28.11 20:22 'hepsini yasakla') ---
    # 1) bizim tekrarladıklarımız
    (r"tek başına (bir )?sinyal değil|tek başına yetmez", "'tek başına sinyal değil' güvence refleksi"),
    (r"benim (gördüğüm|baktığım|izlediğim|beklediğim) (risk|yer|nokta|şey|seviye)", "'Benim gördüğüm risk / baktığım yer' açılışı"),
    (r"\bancak\b[^.\n]{0,50}\b(yapar|yapabilir|olur)\.?$", "'... ancak X yapar' vecizesi"),
    (r"kalem taşınabilir|taşınabilir (bir )?risk|fazla karamsar|aşırı tepki|aşırı karamsar|abartılı tepki", "hazır hüküm etiketi (aşırı tepki, fazla karamsar)"),
    # Enes 08.12 16:17: yapay zeka gibi duruyor
    (r"tablo (iyi|kötü|pek iyi|hiç iyi)? ?(görünmüyor|görünüyor|durmuyor|duruyor)|resim (iyi|kötü) (görünmüyor|görünüyor)|risk (orada|burada|şurada)\b", "yapay zeka kalıbı: 'tablo iyi görünmüyor' / 'risk orada' (Enes 08.12)"),
    # Enes 08.12 16:20: kapanışta "X'e/tepkisine bakacağım/izleyeceğim" yapay zeka gibi
    (r"(tepkisine|tepkiye|seyrine) bakaca|(açılışta|kapanışta|yarın|bugün)[^.\n]{0,40}(bakacağım|izleyeceğim|takip edeceğim)", "yapay zeka kapanışı: 'açılışta X'in tepkisine bakacağım' (Enes 08.12)"),
    # Enes 08.12 18:11: "Ben bundan sonra X'e bakarım" da yapay zeka gibi
    (r"\bben\b[^.\n]{0,60}\b(bakarım|bakacağım|bakıyorum|izlerim|izleyeceğim|izliyorum|takip ederim|takip edeceğim|takip ediyorum)\b|benim (ölçütüm|ölçüm|takip ettiğim|izlediğim|baktığım)|(izlenecek|bakılacak) (yer|nokta|şey|seviye)", "yapay zeka kapanışı: 'Ben X'e bakarım/bakıyorum/izliyorum', 'benim ölçütüm', 'izlenecek nokta' (Enes 08.12: benzer ibareler yok)"),
    # Enes 08.12 21:53: tweet içinde alıntılama yok (tırnaklı söz, @hesap, kaynak hesap adı); alıntı TWEET (G1) serbest
    (r"(?<![\w.])@[A-Za-z0-9_]{2,}|[\"“](?:[^\s\"”]+[ \t]+){3,}[^\"”\n]*[\"”]", "tweet içinde alıntı/@hesap yok (Enes 08.12 21:53); kendi sözünle yaz, alıntı tweet serbest"),
    (r"kendi ölçeğim", "'kendi ölçeğimde' imza tiki (kartın kaynak satırında kalsın)"),
    # 2) borsa gazetesi klişeleri
    (r"yön arayış|soluklan|nefes al(ıyor|dı|ma)|yatay seyir|(satıcılı|alıcılı) seyir|risk iştah|(pozitif|negatif) ayrış|tepki alım|kâr satış(ı|ları) gel|kar satış(ı|ları) gel|güne (yükselişle|düşüşle|başladı|başlad)", "borsa gazetesi klişesi (yön arayışı, soluklanma, risk iştahı, tepki alımı...)"),
    # 3) boş güçlendiriciler
    (r"\b(tamamen|kesinlikle|açıkça|son derece|oldukça|bir hayli)\b|net bir şekilde|ciddi (bir )?(düşüş|yükseliş|alım|satış|artış)|güçlü (bir )?sinyal|önemli (bir )?gelişme|dikkat çeken", "boş güçlendirici (tamamen, kesinlikle, oldukça, ciddi düşüş...): rakam yaz"),
    # 5) sahte samimiyet
    (r"dürüst olmak gerekirse|açık konuşayım|açıkçası|itiraf etmeliyim|şunu söyleyeyim|açık konuşmak gerekirse", "sahte samimiyet kalıbı"),
    # 6) belirsiz zaman/miktar
    (r"son dönemde|kısa vadede|önümüzdeki süreçte|uzun zamandır|bir süredir|yakın zamanda|bir hayli", "belirsiz zaman/miktar: tarih ya da rakam yaz ('3 haftadır', 'Aralık'ta')"),
]
# Enes 05.12 15:48 'çok ai gibi': klişe deyimler
YZ114 += [(r"yumurta(lar)?\s+tek\s+sepet|tüm yumurtaları", "'yumurtalar tek sepette' klişesi (Enes: çok yapay zeka gibi)")]
# SERİ BAŞLIĞI YOK (Enes 05.12 15:45): seriler iç isim; tweette başlık/etiket olarak yazılmaz, yalnız konunun kendisi.
YZ114 += [(r"(günün balinası|1 dakikada 1 kavram|bir dakikada bir kavram|karanlık havuzun en büyüğü|kongre ne aldı|içeriden alım\s*[:|-]|bellek ve çip nabzı|açığa satış listesi|haftanın kazanan(ları)? ve kaybeden|haftanın yanlışı|bir tez\s*[:|-]|sezon karnesi|analist ne dedi|fon ne aldı|hafta sonu öncesi pozisyon|ne demiştik)", "seri başlığı tweette yazılmaz (Enes 05.12 15:45): konunun kendisini yaz")]
# YAPAY ZEKA İZLERİ (Enes 05.12 19:03 kabul; rubenhassid listesi + Anthropic 'mannered prose'): Türkçe karşılıkları
YZ114 += [
    (r"işte mesele (de )?bu|asıl önemli olan (da )?bu|asıl mesele (de )?bu|herkesin kaçırdığı (nokta|kısım|şey)|tam da bu yüzden önemli|bu da çok şey söylüyor|bu çok şey anlatıyor", "YZ-4: kendini alkışlayan cümle ('işte mesele bu', 'asıl önemli olan bu'): sil, bilgi kalsın"),
    (r"gerçek şu ki|işin aslı|işin özü|şöyle ki|şunu belirtmek|şuna dikkat|bakın,|işte şu:|meseleye bakalım|şimdi gelelim", "YZ-5: girizgâh ('gerçek şu ki', 'işin aslı'): bir cümle sonra başla"),
    (r"\bdaha \w+, daha \w+ ve daha \w+|\bhem \w+[^.\n]{0,25}\bhem \w+[^.\n]{0,25}\bhem\b|\ben \w+, en \w+ ve en \w+", "YZ-6: kalıp üçlü sıralama ('daha hızlı, daha ucuz ve daha akıllı'): gerçekte kaç sebep varsa o kadar yaz"),
    (r"\b\d+\s*[-–]\s*\d+\s*(dakika|saat|gün|hafta|ay)\b|\b\d+ ile \d+ (dakika|saat|gün|hafta|ay) arası", "YZ-7: belirsiz süre aralığı ('5-10 dakika'): kesin sayı yaz (kaynağın verdiği tahmin aralıkları serbest)"),
    (r"(^|[.!]\s+)(kısacası|özetle|özetlemek gerekirse|sonuç olarak|toparlarsak|uzun lafın kısası|günün sonunda)\b", "YZ-8: özetleyen kapanış ('kısacası', 'sonuç olarak'): son bilgide dur"),
]
_cum = [c.strip() for c in re.split(r"(?<=[.!?])\s+", t) if c.strip()]
for _i in range(len(_cum) - 1):
    if len(_cum[_i].split()) <= 2 and len(_cum[_i + 1].split()) <= 2 and not re.search(r"\d|\$", _cum[_i] + _cum[_i + 1]):
        hata.append(f"114: YZ-2: yan yana iki kısa parça ('{_cum[_i]} {_cum[_i + 1]}'): birini seç ya da tek cümle yap"); break
for r_, ad in YZ114:
    if re.search(r_, low, flags=re.M):
        hata.append("114: " + ad)
_baglac = re.findall(r"\b(dolayısıyla|bu nedenle|bu yüzden|öte yandan|buna karşın|ayrıca|üstelik|bununla birlikte)\b", low)
if len(_baglac) > 1: hata.append(f"114-B: bağlaç fazla {_baglac}: tweet başına en çok 1")
if len(re.findall(r"\byani\b", low)) > 1: hata.append("114-B: 'yani' en çok 1 kez (terim açıklamasında)")
# KURAL 122 (Enes 29.11 10:24, elle düzelttiği tweetlerden): sunum kalıbı, kişileştirilmiş veri, kitabi mecaz
for _p, _m in [(r"\b(en büyük |asıl |önemli )?(değişiklik|nokta|mesele|fark|sorun|konu) şu,", "122: 'en büyük değişiklik şu,' sunum kalıbı; Enes: 'Bizi ilgilendiren en büyük ...' gibi düz başlar"),
               (r"\b(veriler?|rakamlar?|veri seti) (geldi|söylüyor|gösteriyor ki|anlatıyor)", "122: veriyi özne yapma ('veriler geldi'); Enes: 'verileri bu hafta görmüştük'"),
               (r"aynı sepet", "122: 'aynı sepette fiyatladı' kitabi; Enes: 'temelinden bağımsız şekilde'")]:
    if re.search(_p, low): hata.append(_m)
# KURAL 122-B (Enes 29.11 11:21 "1000 kere mi söyleyeceğim"): "Piyasa bunu X diye fiyatlıyor. Ben aynı fikirde değilim." kurgulu karşıtlık kalıbı YASAK
for _p, _m in [(r"piyasa\s+(bunu|bunları|şunu|bu düşüşü|bu satışı|bu hareketi)?\s*[^.\n]{0,40}\bdiye\s+fiyatl", "122-B: 'Piyasa bunu X diye fiyatlıyor' kurgu kalıbı yasak; olguyu düz yaz ('tahminlerde indirim yok ama hisse %26 düştü')"),
               (r"\b(ben\s+)?(aynı fikirde değilim|bu fikre katılmıyorum|farklı düşünüyorum|öyle düşünmüyorum)", "122-B: 'ben aynı fikirde değilim' yapay karşıtlık yasak; görüşü gerekçesiyle tek cümlede düz söyle"),
               (r"\b(benim )?ayrıştığım (yer|nokta)", "122-B: 'ayrıştığım yer' yasak (113 notu)"),
               (r"(konsensüs|piyasa|herkes)[^.\n]{0,60}\.\s*(ben|bense|biz)\b[^.\n]{0,15}(değil|farklı|katılm)", "122-B: 'piyasa şöyle diyor. ben değil' iki cümlelik karşıtlık kurgusu yasak")]:
    if re.search(_p, low): hata.append(_m)
# KURAL 118-B (Enes 28.11 22:23): "sürekli görüşüm değişir ifadesini kullanıyorsun" -> bu aile YASAK
if re.search(r"(fikrim|görüşüm|görüşümü|bakışım|kanaatim|düşüncem)\s+(de\s+)?değiş|görüşümü değiştir|fikrimi değiştir", low):
    hata.append("118-B: 'fikrim/görüşüm değişebilir' ailesi yasak (Enes 28.11 22:23). Koşul cümlesi zorunlu değil (30.11); yazacaksan düz: '445'in altında kapanış gelmedikçe trend bozulmuyor'")
# KURAL 118 (Enes 28.11 21:12): kesik kesik tetikleyici + hüküm kapanışı yasak; konuşur gibi bağla
if re.search(r"(değişir|değiştiririm|değiştirir)\.\s*(şimdilik|şu an|şu anda|bugün için)\b", low):
    hata.append("118: kapanış kesik ('...fikrim değişir. Şimdilik...'). Enes böyle konuşmaz: '<tetikleyici> olursa fikrim değişebilir ama şu an böyle bir şey gözükmüyor, o yüzden bu fiyatlamayı mantıksız buluyorum' gibi tek akışta bağla")
if re.search(r"\bşimdilik bu [^.\n]{0,30}(haksız|yersiz|abartılı) buluyorum", low):
    hata.append("118: 'Şimdilik bu X'i haksız buluyorum' yazı dili; 'şu an ... gözükmüyor, o yüzden bu fiyatlamayı mantıksız buluyorum' gibi gerekçeyle bağla")
# üçlü sıfat/isim yığını: 'A, B ve C' (rakamsız, $'sız) -> YZ üçlüsü
for m_ in re.finditer(r"(?<![$\w])([a-zçğıöşü]{3,}), (?<!\$)([a-zçğıöşü]{3,}) ve (?<!\$)([a-zçğıöşü]{3,})\b", low):
    hata.append(f"114: üçlü yığın '{m_.group(0)}': bir tanesini seç")
    break

# Kural 54-E (Enes 24.11 09:10: "'Nakit tarafı da güçlü.' çok yapay zekâ ibaresi gibi duruyor, böyle şeyler kullanmasın"):
# rakamsız "X tarafı/cephesi (da) güçlü/zayıf/sağlam..." hüküm cümleleri ve rakamsız kısa sıfat-hüküm cümleleri yasak.
SIFAT = r"(güçlü|zayıf|sağlam|temiz|olumlu|olumsuz|iyi|kötü|parlak|sağlıklı|net|rahat|sorunlu|cılız|kuvvetli|istikrarlı|dengeli|sıkıntılı)"
if re.search(r"\b(taraf[ıi]|tarafında|cephe(si|sinde)|kanad[ıi]|ayağ[ıi])\s+(da|de)\b", low):
    hata.append("54-E: 'X tarafı da / cephesinde de' kalıbı")
if re.search(r"\b(taraf[ıi]|cephesi|kanad[ıi]|ayağ[ıi])\s+(da\s+|de\s+)?(çok\s+|oldukça\s+|gayet\s+)?" + SIFAT + r"\b", low):
    hata.append("54-E: 'X tarafı güçlü/zayıf' hüküm kalıbı")
for c in re.split(r"(?<=[.!?;])\s+|\n+", t):
    c2 = c.strip().lower().rstrip(".!;")
    if c2 and not re.search(r"\d", c2) and len(c2.split()) <= 5 and re.search(r"\b(de|da)\s+(çok\s+|oldukça\s+|gayet\s+)?" + SIFAT + r"(\s*(görünüyor|duruyor|kalıyor))?$", c2):
        hata.append(f"54-E: rakamsız kısa hüküm cümlesi: '{c.strip()}'")

if re.search(r"#\w", t): hata.append("hashtag")
if re.search(r"https?://", t): hata.append("link")
em = re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", t)
if len(em) > 1 or (em and em[0] != "😅"): hata.append("emoji (kural 155: yalnız ironi tweetinde tek 😅)")
import os as _os
if t.rstrip().endswith("?") and _os.environ.get("KALIP", "") != "SORU": hata.append("soruyla bitiyor (soru tweeti ise KALIP=SORU, kural 133)")
if re.search(r"\b(alın|satın alın|hemen al|satmalı|almalı|satın)\b(?! al)", low): hata.append("al/sat dili")
# 30.11 Enes 22:04: Anthropic yasağı kaldırıldı (tarafsız, doğrulanmış haber şartıyla; KURAL_DIZINI)

if hata:
    print("YASAK VAR -> ATMA, düzelt:")
    for h in hata: print("  -", h)
    sys.exit(1)
print("TEMIZ")
