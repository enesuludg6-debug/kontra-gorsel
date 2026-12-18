# -*- coding: utf-8 -*-
import os, sys, subprocess, wave
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont
import importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Kullanim: python3 video.py <icerik.py> [slug ...]
# icerik.py: TICKER, BASLIK_UST ("Micron · Mali 2027 1. çeyrek görüşmesi · 17 Aralık 2026"), KAYNAK, VIDEOS
_sp = importlib.util.spec_from_file_location("icerik", sys.argv[1]); C = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(C)
VIDEOS = C.VIDEOS

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.environ.get("CIKTI", "/tmp/bilanco_video"), C.TICKER); os.makedirs(OUT, exist_ok=True)
MODEL = os.environ.get("TR_MODEL", os.path.expanduser("~/.cache/bilanco_video"))
W, H = 1280, 720
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(FD + f"Inter-{w}.otf", s)
_lg = Image.open(os.path.join(D, "..", "g", f"v5_{C.TICKER}.jpg")).convert("RGB")
_bb = Image.eval(_lg.convert("L"), lambda p: 255 if p < 235 else 0).getbbox()  # beyaz kenari kirp
logo_src = _lg.crop((_bb[0]-6, _bb[1]-6, _bb[2]+6, _bb[3]+6))
_w = 230 if logo_src.width / logo_src.height > 2.5 else int(70 * logo_src.width / logo_src.height)
LOGO = logo_src.resize((_w, int(_w * logo_src.height / logo_src.width)), Image.LANCZOS)

def wrap(draw, text, font, maxw):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if draw.textlength(t, font=font) <= maxw: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def frame(title, role, who, sub, stat, path):
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    im.paste(LOGO, (48, 36))
    f = F("Regular", 21)
    t = C.BASLIK_UST
    d.text((W - 48 - d.textlength(t, font=f), 52), t, font=f, fill=(120, 120, 120))
    # rol etiketi
    chip = "ANALİST SORUSU" if role == "Q" else "YÖNETİM CEVABI"
    fc = F("Bold", 20); cw = int(d.textlength(chip, font=fc)) + 36
    if role == "Q": d.rounded_rectangle((48, 150, 48 + cw, 192), 21, outline=(0, 0, 0), width=3); d.text((66, 159), chip, font=fc, fill=(0, 0, 0))
    else: d.rounded_rectangle((48, 150, 48 + cw, 192), 21, fill=(0, 0, 0)); d.text((66, 159), chip, font=fc, fill=(255, 255, 255))
    d.text((48 + cw + 18, 157), who, font=F("SemiBold", 24), fill=(70, 70, 70))
    # baslik
    ft = F("Bold", 46)
    y = 222
    for ln in wrap(d, title, ft, W - 96):
        d.text((48, y), ln, font=ft, fill=(0, 0, 0)); y += 56
    # one cikan rakam
    if stat and role == "A":
        fs = F("SemiBold", 28); lines = stat.split("\n")
        bh = 24 + 40 * len(lines)
        by = y + 14
        d.rounded_rectangle((48, by, W - 48, by + bh), 14, fill=(243, 243, 243))
        d.rectangle((48, by, 56, by + bh), fill=(0, 0, 0))
        for i, ln in enumerate(lines): d.text((80, by + 14 + 40 * i), ln, font=fs, fill=(20, 20, 20))
    # alt yazi
    fsub = F("SemiBold", 34)
    lines = wrap(d, sub, fsub, W - 160)
    total = 44 * len(lines)
    sy = 628 - total
    d.rounded_rectangle((48, sy - 18, W - 48, 628 + 6), 16, fill=(18, 18, 18))
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=fsub)
        d.text(((W - tw) / 2, sy + 44 * i), ln, font=fsub, fill=(255, 255, 255))
    d.text((48, 676), "Sesler yapay seslendirmedir; metinler görüşmenin özetidir. Kaynak: " + C.KAYNAK, font=F("Regular", 15), fill=(140, 140, 140))
    im.save(path)

def silence(sec, sr=24000): return np.zeros(int(sr * sec), dtype=np.float32)

def main(only=None):
    from TTS.utils.synthesizer import Synthesizer
    from tr_norm import norm
    B = MODEL + "/"
    syn = Synthesizer(tts_checkpoint=B+"tts_models--tr--common-voice--glow-tts/model_file.pth", tts_config_path=B+"tts_models--tr--common-voice--glow-tts/config.json",
        vocoder_checkpoint=B+"vocoder_models--tr--common-voice--hifigan/model_file.pth", vocoder_config=B+"vocoder_models--tr--common-voice--hifigan/config.json", use_cuda=False)
    SR = syn.output_sample_rate
    def low(t):
        t = t.replace("I", "ı").replace("İ", "i").lower()
        for a, c in (("â","a"),("î","i"),("û","u"),("w","v"),("x","ks"),("q","k")): t = t.replace(a, c)
        return t
    def say(tr, role):
        s = np.array(syn.tts(low(norm(tr))), dtype=np.float32)
        if role == "A":  # cevap sesi biraz daha kalin
            i = os.path.join(OUT, "_i.wav"); o = os.path.join(OUT, "_o.wav"); sf.write(i, s, SR)
            subprocess.run(["ffmpeg","-y","-loglevel","error","-i",i,"-af",f"asetrate={int(SR*0.88)},aresample={SR},atempo={1/0.88:.4f}",o], check=True)
            s, _ = sf.read(o, dtype="float32")
        return s
    for v in VIDEOS:
        if only and v["slug"] not in only: continue
        fd = os.path.join(OUT, "TR_" + v["slug"]); os.makedirs(fd, exist_ok=True)
        audio = [silence(0.5, SR)]; items = [(0.5, None)]  # (sure, frame_info)
        first = True; idx = 0
        for role, who, voice, pairs, stat in v["scenes"]:
            if role == "A": audio.append(silence(0.5, SR)); items.append((0.5, None))
            for en, tr in pairs:
                s = say(tr, role); dur = len(s) / SR + 0.35
                audio += [s, silence(0.35, SR)]; items.append((dur, (role, who, tr, stat)))
        # sessiz aralik ve ilk kare: onceki gercek kareyi kullan
        frames = []
        last = None
        for i, (dur, info) in enumerate(items):
            if info is None:
                # baslangic: ilk bilgi karesi; aradaki bosluk: onceki kare
                nxt = next((x for x in items[i:] if x[1]), None)
                info = last or nxt[1]
            else: last = info
            p = os.path.join(fd, f"f{i:02d}.png")
            role, who, tr, stat = info
            frame(v["title"], role, who, tr, stat, p)
            frames.append((p, dur))
        wav = os.path.join(fd, "a.wav"); sf.write(wav, np.concatenate(audio + [silence(0.7, SR)]), SR)
        frames[-1] = (frames[-1][0], frames[-1][1] + 0.7)
        with open(os.path.join(fd, "list.txt"), "w") as f:
            for p, dur in frames: f.write(f"file '{p}'\nduration {dur:.3f}\n")
            f.write(f"file '{frames[-1][0]}'\n")
        tmp = os.path.join(OUT, "TR_" + v["slug"] + ".tmp.mp4"); fin = os.path.join(OUT, f"{C.TICKER}_{v['slug']}.mp4")
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(fd, "list.txt"), "-i", wav,
                            "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "160k", "-shortest", tmp])
        if r.returncode == 0: os.replace(tmp, fin); print("OK", fin, round(sum(d for _, d in frames), 1), "sn")
        else: print("HATA", v["slug"])

if __name__ == "__main__":
    main(sys.argv[2:] or None)
