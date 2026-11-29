"""Free MC voiceover: Piper TTS (open source). Model is downloaded once from Hugging Face and cached.
usage (library): mix_voice(video_in, text, video_out)"""
import os, subprocess, sys, tempfile, urllib.request
CACHE = os.path.expanduser("~/.cache/courtside_voice"); NAME = "en_US-ryan-high"
BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/"
def ensure_model():
    os.makedirs(CACHE, exist_ok=True); m = os.path.join(CACHE, NAME + ".onnx")
    for ext in (".onnx", ".onnx.json"):
        p = os.path.join(CACHE, NAME + ext)
        if not os.path.exists(p): urllib.request.urlretrieve(BASE + NAME + ext, p)
    return m
def tts(text, wav):
    subprocess.run([sys.executable, "-m", "piper", "-m", ensure_model(), "--length-scale", "0.88", "--noise-scale", "0.8", "-f", wav],
                   input=text.encode(), check=True)
def mix_voice(video_in, text, video_out, delay_ms=700):
    wav = tempfile.mktemp(suffix=".wav"); tts(text, wav)
    fc = (f"[1:a]adelay={delay_ms}|{delay_ms},highpass=f=90,acompressor=threshold=-18dB:ratio=3,volume=1.6,asplit[v][sc];"
          "[0:a][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[bed];"
          "[bed][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", video_in, "-i", wav, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", video_out], check=True)
    os.remove(wav)
