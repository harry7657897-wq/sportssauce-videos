#!/usr/bin/env bash
# One-time setup for a fresh session. Run from the engine/ folder: bash setup.sh
set -e
cd "$(dirname "$0")"
pip install --quiet --break-system-packages kokoro-onnx onnxruntime rembg pillow numpy scipy soundfile 2>&1 | tail -2 || true
if ! command -v ffmpeg >/dev/null; then
  (apt-get install -y ffmpeg >/dev/null 2>&1) || pip install --quiet --break-system-packages imageio-ffmpeg
  if ! command -v ffmpeg >/dev/null; then
    FF=$(python3 -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"); ln -sf "$FF" /usr/local/bin/ffmpeg
  fi
fi
[ -f kokoro.onnx ] || curl -sL -o kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f voices.bin ]  || curl -sL -o voices.bin  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
ls -la kokoro.onnx voices.bin
echo "setup ok"
