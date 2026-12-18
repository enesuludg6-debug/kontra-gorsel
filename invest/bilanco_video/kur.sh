#!/bin/bash
# Bilanço görüşmesi videoları için Türkçe ses kurulumu (bir kez). Model GitHub'dan iner (HuggingFace kapalı olabilir).
set -e
M=${TR_MODEL:-$HOME/.cache/bilanco_video}; mkdir -p "$M"; cd "$M"
python3 -c "import TTS, torch" 2>/dev/null || pip install --break-system-packages -q "coqui-tts[codec]" torch torchaudio
for z in tts_models--tr--common-voice--glow-tts vocoder_models--tr--common-voice--hifigan; do
  [ -f "$z/model_file.pth" ] || { curl -sL -o $z.zip https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/$z.zip && unzip -oq $z.zip && rm $z.zip; }
done
echo "hazır: $M"
