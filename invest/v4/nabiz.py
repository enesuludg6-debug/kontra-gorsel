#!/usr/bin/env python3
"""V4 NABIZ BAŞLANGICI (Enes 15.12: her nabız yeni oturum, ajansız, kısa).
  printf %s '<anahtar>' | python3 invest/v4/nabiz.py      -> kilit + takvim + tarama + sayaç (tek çıktı)
  python3 invest/v4/nabiz.py hizli                        -> hızlı tarama (yalnız son dakika)
  python3 invest/v4/nabiz.py bitir "<özet>"               -> DONGU tek satır + commit + push
Kilit (hesap): AKTIF_HESAP.md HESAP_ID bu hesap değilse ve DONGU son kaydı 150 dk'dan yeniyse DUR;
eskiyse (öbür hesabın kredisi bitmiş) bu hesap devralır (HESAP_ID yazılır) ve devam eder."""
import os, re, sys, subprocess, datetime as dt
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # invest/
R = os.path.dirname(D)
TZ = dt.timezone(dt.timedelta(hours=3)); simdi = dt.datetime.now(TZ)
arg = sys.argv[1:]

def sh(cmd, t=300):
    p = subprocess.run(cmd, shell=True, cwd=D, capture_output=True, text=True, timeout=t)
    return (p.stdout + p.stderr).strip()

def git_push(msg):
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    m = msg + "\n\nCo-Authored-By: Claude <noreply@anthropic.com>" + (f"\nClaude-Session: https://claude.ai/code/{sid}" if sid else "")
    subprocess.run(["git", "add", "-A", "invest"], cwd=R)
    subprocess.run(["git", "commit", "-qm", m], cwd=R, capture_output=True)
    for _ in range(2):
        subprocess.run(["git", "pull", "-q", "--rebase"], cwd=R, capture_output=True)
        if subprocess.run(["git", "push", "-q"], cwd=R, capture_output=True).returncode == 0: return True
    return False

if arg[:1] == ["bitir"]:
    ozet = " ".join(arg[1:]) or "nabız bitti"
    with open(os.path.join(D, "DONGU.md"), "a", encoding="utf-8") as f:
        f.write(f"- {simdi:%d.%m %H:%M} V4 {ozet}\n")
    print("kayıt", "push tamam" if git_push(f"V4 nabız {simdi:%d.%m %H:%M}") else "PUSH HATA"); sys.exit()

# 0) anahtar stdin'den (dosyaya yalnız ~/.gizli)
if not sys.stdin.isatty():
    k = sys.stdin.read().strip()
    if len(k) >= 16 and "<" not in k:
        os.makedirs(os.path.expanduser("~/.gizli"), exist_ok=True)
        p = os.path.expanduser("~/.gizli/twitterapi_key"); open(p, "w").write(k); os.chmod(p, 0o600)

# 1) kilit
ak_yol = os.path.join(D, "AKTIF_HESAP.md"); ak = open(ak_yol, encoding="utf-8").read()
ben = os.environ.get("CLAUDE_CODE_ACCOUNT_UUID", "")
m = re.search(r"^HESAP_ID: *(\S+)", ak, re.M); aktif = m.group(1) if m else ""
son = None
for l in reversed(open(os.path.join(D, "DONGU.md"), encoding="utf-8").read().splitlines()[-40:]):
    a = re.match(r"^- (\d\d)\.(\d\d) (\d\d):(\d\d)", l); b = None if a else re.match(r"^- (\d\d):(\d\d) \((\d\d)\.(\d\d)\)", l)
    if a: g, ay, s, d = a.groups()
    elif b: s, d, g, ay = b.groups()
    else: continue
    son = dt.datetime(simdi.year, int(ay), int(g), int(s), int(d), tzinfo=TZ); break
sessiz = int((simdi - son).total_seconds() // 60) if son else 99999
if aktif and ben and aktif != ben:
    if sessiz < 150:
        print(f"DUR: aktif hesap başka ({aktif[:8]}), {sessiz} dk önce çalıştı. Hiçbir şey yapma."); sys.exit()
    ak = re.sub(r"^HESAP_ID: *\S+", f"HESAP_ID: {ben}", ak, flags=re.M)
    open(ak_yol, "w", encoding="utf-8").write(ak)
    with open(os.path.join(D, "DONGU.md"), "a", encoding="utf-8") as f:
        f.write(f"- {simdi:%d.%m %H:%M} V4 DEVRAL: önceki hesap {sessiz} dk sessizdi, HESAP_ID {ben[:8]}\n")
    git_push("V4 hesap devri")
    print(f"DEVRAL: önceki hesap {sessiz} dk sessizdi; bu hesap devam ediyor. Enes'e PushNotification ile tek satır bildir.")
print(f"KİLİT TAMAM ({simdi:%d.%m %H:%M} TSİ, son kayıt {sessiz} dk önce)")

# 2) takvim
if arg[:1] != ["hizli"]:
    v = sh("python3 takvim.py vadesi")
    print("\n== TAKVİM (vadesi gelen: ANI geçmişleri hemen bitti yap, tweet işlerinden en çok 3; kalan sonraki nabza) ==\n" + (v[:4000] or "yok"))

    # 2-A) DAKİKA İŞLERİ: sonraki nabızdan önce saati gelen tek seferlik işler (veri, bilanço) -> ayrı tek seferlik görev
    import json as _js
    SAAT = [(10,5),(11,35),(13,5),(14,35),(16,5),(17,35),(19,5),(20,35),(22,5),(23,35)]
    sonr = None
    for g in range(2):
        for h, mi in SAAT:
            t0 = (simdi + dt.timedelta(days=g)).replace(hour=h, minute=mi, second=0, microsecond=0)
            if t0 > simdi + dt.timedelta(minutes=5): sonr = t0; break
        if sonr: break
    try:
        isler = _js.load(open(os.path.join(D, "takvim.json"), encoding="utf-8"))["isler"]
        dk = []
        for ad, x in isler.items():
            z = dt.datetime.fromisoformat(x.get("sonraki", "2000-01-01T00:00")).replace(tzinfo=TZ)
            if x.get("kural") == "tek" and simdi < z <= sonr: dk.append(f"  {ad} {z:%d.%m %H:%M}: {x.get('ne','')[:160]}")
            # gece özeti (00:00) son nabızda yapılır
            if ad == "gece" and simdi.hour == 23 and z <= simdi + dt.timedelta(hours=1): dk.append(f"  gece (ŞİMDİ yap, 00:00 nabzı yok): {x.get('ne','')[:120]}")
        if dk: print("\n== DAKİKA İŞİ (sonraki nabız " + f"{sonr:%H:%M}" + " öncesi) == tek seferlikler için create_trigger kur; 'gece' işini bu nabızda yap:\n" + "\n".join(dk))
    except Exception as e: print("dakika işi kontrolü atlandı:", e)
    # 2-B) AÇIK İŞLER: bugün vadesi olanlar
    try:
        ac = [l for l in open(os.path.join(D, "acik_isler.md"), encoding="utf-8").read().splitlines() if l.startswith("- [")]
        gun = simdi.strftime("%d.%m"); bug = [l for l in ac if gun in l[:40] or "her açılış" in l[:30] or ("her Cuma" in l[:40] and simdi.weekday() == 4)]
        print(f"\n== AÇIK İŞLER == toplam {len(ac)}, bugün vadeli {len(bug)}:")
        for l in bug[:8]: print("  " + l[:220])
    except FileNotFoundError: pass

# 3) tarama
t = sh("HIZLI=1 python3 x_api/tara.py 0.5" if arg[:1] == ["hizli"] else "ZORLA=1 python3 x_api/tara.py 1.5")   # V4: nabız zaten 90 dk; 206-C tek saat atlaması kapalı
satir = [l for l in t.splitlines() if l.strip() and not l.startswith(("BAKIYE", "TR tarama", "TA taraması"))]
print("\n== X TARAMASI ==\n" + "\n".join(x[:330] for x in satir[:16]))
if arg[:1] == ["hizli"] and 33 <= simdi.minute <= 50:   # yalnız :35 hızlı tarama (ÜFE gibi tek seferlik işler hizli kilidini başka dakikada kullanır)
    # Kredi (Enes 15.12): yaşı 0,5 saatten küçük aday yoksa model düşünmeden bitir
    taze = [l for l in satir if re.match(r"^[\d.]+ \S+ ([\d.]+) s ", l) and float(re.match(r"^[\d.]+ \S+ ([\d.]+) s ", l).group(1)) < 0.5 and "HEMEN" not in l]
    if not taze and "HEMEN" not in t.replace("HEMEN yok", ""):
        with open(os.path.join(D, "DONGU.md"), "a", encoding="utf-8") as f: f.write(f"- {simdi:%d.%m %H:%M} V4 HIZLI: iş yok (taze aday yok)\n")
        git_push("V4 hızlı tarama boş")
        print("\nHIZLI: İŞ YOK -> başka hiçbir şey yapma, bitir (kayıt yazıldı)."); sys.exit()
if "403" in t or "Unauthorized" in t: print("UYARI: X anahtar hatası olabilir -> Enes'e PushNotification")

# 4) sayaç + son konular
bugun = simdi.strftime("%d.%m")
dl = [l for l in open(os.path.join(D, "DONGU.md"), encoding="utf-8").read().splitlines()[-120:] if l.startswith(f"- {bugun}") or f"({bugun})" in l]
atilan = [l for l in dl if re.search(r"Buffer 6b|shareNow|customScheduled", l)]
print(f"\n== BUGÜN == {len(atilan)} tweet kaydı. Son konular:")
for l in atilan[-8:]: print("  " + l[:150])
# 4-B) VİRAL BENZER (Enes 15.12: günde en az 5 tweet, takipçiye göre çok etkileşim alan gönderilere benzer)
viral = [l for l in atilan if "(VIRAL" in l]
print(f"\n== VİRAL BENZER == bugün {len(viral)}/5 (en az 5). " + ("Bu nabızda en az 1 aday buradan." if len(viral) < 5 else "Kota doldu, fazlası serbest."))
if arg[:1] != ["hizli"]:
    print("\n".join(x[:300] for x in sh("python3 viral_bul.py 5").splitlines()[:8]))

# 5) Görüş takibi (Enes 15.12: 'sürekli düşün, yanlış sonuca vardık mı'): son 48 saatin görüşleri yeni veriyle hâlâ doğru mu?
try:
    import json as _j
    sg = [_j.loads(l) for l in open(os.path.join(D, "alt_veri", "saglama_v4.jsonl"), encoding="utf-8") if l.strip()]
    sinir = (simdi - dt.timedelta(hours=48)).replace(tzinfo=None).isoformat(timespec="minutes")
    sg = [x for x in sg if x.get("t", "") >= sinir][-4:]
    if sg:
        print("\n== GÖRÜŞ TAKİBİ (son 48 saat) == Bugünkü taramada/veride bunları çürüten bir şey var mı? Varsa: güncelleme tweeti ('Dün X demiştim, yeni veri Y; görüşüm değişti/daraldı'), eski tweet silinmez.")
        for x in sg: print(f"  {x.get('t','')[5:]} | {x.get('metin','')[:110]} | karşı: {x.get('karşı','')[:80]}")
except FileNotFoundError: pass
print("\nKOTA: en az 4 aday seç, en az 2'sini at (KURALLAR §2). Kural: invest/v4/KURALLAR.md")
