# HESAP NÖBETÇİSİ KURULUMU (her Claude hesabında BİR KEZ)

Enes yeni hesapta bir sohbet açıp şunu yazar (anahtar repoya girmez, yalnız görev metninde durur):

> Ben Enes. Bu hesapta 'Hesap nöbetçisi (KITAP3)' adlı sabit görevi create_trigger ile kur: cron 'CRON_TZ=Europe/Istanbul 25 11,17,23 * * *', istem aşağıdaki metin, <GERÇEK ANAHTAR> yerine anahtarım: <anahtar>. Soru sormadan kur, sonra görevi bir kez hemen çalıştır (fire_trigger).

```
HESAP NÖBETÇİSİ (KITAP3; Enes 14.12.2026 22:35: başka Claude hesabına geçişte devir otomatik olsun). Soru sormadan uygula:
1. GitHub reposu enesuludg6-debug/kontra-gorsel'i ekle (add_repo, push yetkisiyle), /home/claude/kontra-gorsel'e klonla, register_repo_root.
2. `python3 invest/hesap_nobet.py` çalıştır. Son satır BEKLE ise HİÇBİR ŞEY YAPMA, mesaj atma, bitir.
3. DEVRAL ise: invest/kitap3/DEVRAL.md (Claude'un yapacağı + HESAP NÖBETÇİSİ) oku. Adım 0 bağlayıcı kontrolü (Buffer yoksa devralma, Enes'e tek mesajla söyle, bitir). YENI = AKTIF_HESAP.md'deki AKTIF harfinden sonraki harf. Önce `python3 invest/devir.py hazirla <YENI>` ve alt_veri/devir_listesi.json'daki 'Portföy:' satırlarını create_trigger ile kur (run_once_at = listedeki zaman, prompt = listedeki mesaj; geçmiş zamanlıları atla; list_triggers'ta aynı adlı varsa kurma). Sonra `printf %s '<GERÇEK ANAHTAR>' | bash invest/kitap3/devral.sh <YENI> $CLAUDE_CODE_SESSION_ID`, sonra adım 2, 3 (nabız: python3 invest/nabiz_zaman.py), 3-B, 4.
4. ONAR ise: aynı adımlar ama etiket = AKTIF_HESAP.md'deki mevcut harf, portföy görevleri kurulmaz.
5. Anahtarı hiçbir dosyaya, repoya, commit'e ya da mesaja yazma; yalnız stdin ile devral.sh'e ver. Tweet atma.
6. DEVRAL/ONAR sonunda Enes'e tek mesaj (SendUserMessage): "Hesap nöbetçisi <DEVRAL|ONAR> etti: <etiket>, önceki zincir <dk> dk sessizdi, nabız <saat>." Hata olursa hangi adım ve neden.
```
