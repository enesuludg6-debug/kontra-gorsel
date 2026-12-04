# Claude araştırması — 04.12.2026 gece (Enes isteği 22:33)

Amaç: 3 hesap + mevcut bağlantılarla (Buffer, UW, Apify, twitterapi, GitHub, Yahoo, Chrome headless), ek ücret yok — sistemi nasıl geliştiririz / sıfırdan kursak daha iyi olur mu.
Harcanan twitterapi kredisi: ~1.725 (arama 1.425 + 20 tweet detay 300).

## Okunan kaynaklar (51)

### Anthropic resmi (doküman + mühendislik blogu) — 33
1. trq212 X makalesi: "new rules of context engineering" (sistem promptunun %80'i silindi)
2. anthropic.com/research/components-of-agent-memory (rüya/dreaming)
3. code.claude.com/docs/en/best-practices
4. /workflows (dinamik iş akışları)
5. /advisor
6. /routines (bulut zamanlanmış görevler)
7. /costs
8. effective-context-engineering-for-ai-agents
9. effective-harnesses-for-long-running-agents
10. /cloud-environments (ağ sırları, kurulum betiği, önbellek)
11. /skills
12. writing-tools-for-agents
13. building-effective-agents
14. code-execution-with-mcp
15. multi-agent-research-system
16. /sub-agents
17. /hooks-guide
18. /memory
19. platform: claude-prompting-best-practices (Claude 5)
20. platform: agent-skills/best-practices
21. claude.com/blog/the-advisor-strategy
22. building-c-compiler
23. /prompt-caching
24. /goal
25. research/migrating-api-to-rust
26. demystifying-evals-for-ai-agents
27. equipping-agents-for-the-real-world-with-agent-skills
28. blog: prompt-caching-is-everything
29. /model-config (effort)
30. /agent-teams
31. /context-window
32. /scheduled-tasks (karşılaştırma tablosu)
33. /features-overview
### Kurs
34. anthropic.skilljar.com/claude-code-in-action (müfredat)
### X (topluluk + Anthropic çalışanları) — 17
35 bcherny kurulum, 36 ClaudeDevs arka plan alt ajan %99, 37 mirku21 advisor, 38 xsmryze model bölüşümü, 39 0xwhrrari MCP kod modu, 40 dani_avila7 harness-audit, 41 EXM7777 şişkinlik, 42 _avichawla 4 katman, 43 0xTrackmind harness 6 katman, 44 Sumanth NVIDIA sık sıkıştırma, 45 trq212 AGENTS.md, 46 Voxyz AGENTS.md, 47 plusxbt Karpathy wiki, 48 Karpathy llm-wiki gist, 49 0xMovez 5 atölye, 50 bcherny MCP+skill, 51 bcherny simplify/batch.
Not: X'teki "f*cking gold" tarzı paylaşımların çoğu etkileşim tuzağı; "JEV" gibi kısımlar resmi değil. Öneriler resmi kaynaklara dayanıyor.

## Ana dersler (bize uyanlar)
- Az kural, çok muhakeme: yeni modellerde aşırı kısıtlama ve çelişen kural zarar veriyor; vurgu (ASLA/KRİTİK) aşırı tetikliyor. Her an yüklü dosya <200 satır.
- Kesin kural = kod/hook; tercih = yazı. Bir satırı büyük harfle tekrar ediyorsan o satır hook olmalı.
- Kademeli yükleme: skill açıklaması her istekte, gövde sadece kullanılınca. Çok skill + belirsiz açıklama = yanlış skill.
- Kod modu: veriyi script süzsün, model 5 satır görsün.
- Hafıza: küçük indeks + konu dosyaları + ham log; periyodik "rüya" geçişi notları loga karşı doğrular, budar, birleştirir. Tek yazar. Doğrulanmış/doğrulanmamış etiketi.
- Doğrulayıcı = asıl darboğaz. Doğrulayıcı kandırılabilir (Rust göçü: ajan metni dosyaya kopyalayıp eşleştirdi).
- Değerlendirme: gerçek hatalardan 20-50 örnekle başla; taze bir ajan (Claude B) test etsin.
- Bulut zamanlanmış görev: her koşu taze oturum + repo klonu, en sık saatlik, saat başı gecikebilir (:05/:07 iyi), abonelik kullanımından düşer.
- Ağ sırrı: API anahtarı ortamda saklanır, VM'e girmez, proxy ekler.
- Önbellek: model/araç değiştirmek önbelleği kırar; alt ajan önbelleği 5 dk.
- Alt ajan/ekip: her biri ayrı token; araştırma ajanları sohbetten ~15x token. Ajan ekipleri deneysel, sadece etkileşimli oturum.

## Bizim sistemin şu anki durumu (ölçüldü)
- Kural metinleri: KURAL_DIZINI 97 KB / 274 satır, SADE 22 KB, KITAP2 18 KB, BASLA 14 KB → ~154 KB; invest/ altında 44 .md.
- DONGU.md 1.078 satır ve büyüyor.
- Hesaba yüklü ~43 enes-* skill; açıklamaları her sohbette yükleniyor. Çelişenler var (ör. korku-endeksi "Salı-Cumartesi 10:40" ↔ kural 217 "her gün"; gunun-olaylari "borsa açık günler" ↔ her gün).
- Hafıza tercihlerinde çelişkiler: 20.11 "katalizör vb. pro terim kullan" ↔ yasak.py katalizör yasak; "bence/olabilir az" ↔ "her tweette bence ile görüş".
- .claude/settings.json'da Buffer için PreToolUse hook (buffer_kapi.py) var; zamanlanmış oturumda tetiklendiği test edilmedi.

## Öneriler (öncelik sırası) — ayrıntı Enes'e gönderilen mesajda
1. Kural katmanını sıfırdan, kodu koruyarak: tek kısa giriş (≤150 satır) + 6 skill + kod kapısı. KURAL_DIZINI/SADE/KITAP arşive.
2. 43 skill → 6: yaz-ses, gorsel, tara-sec, gunluk-isler, bilanco-13f, ta-portfoy (Enes'e özel).
3. Kesin kurallar koda; buffer_kapi hook'unu zamanlanmış oturumda test et.
4. Her takvim işi için "brif" scripti (veri çek + süz + 15 satır).
5. Hafıza: DONGU → günlük ham log; Pazar "rüya" işi ogrenilen.md'yi (≤200 satır) doğrular/budar.
6. Ses için değerlendirme seti: Enes'in elle düzelttiği 30 örnek; uzun/görüş tweetlerinde taze okur ajanı.
7. 3 hesap: H1 nabız (saatlik), H2 Enes'le canlı iş, H3 haftalık ağır işler + yedek.
8. twitterapi anahtarı → bulut ortamı ağ sırrı (dosyada anahtar yok, yeni hesapta tek adım). Test gerekli.
9. Hafıza tercihlerini sadeleştir (çelişkiler) — Enes onayıyla.
Yapmayalım: ajan ekipleri, dinamik iş akışları, advisor (CLI/API özelliği; bizim sohbet+zamanlanmış görev ortamımızda yok ya da pahalı).
