#!/usr/bin/env python3
import sys
from faster_whisper import WhisperModel

file = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else None

print(f"[*] Chargement de large-v3...")
model = WhisperModel("large-v3", device="cpu", compute_type="int8")

print(f"[*] Transcription de {file}...")
segments, info = model.transcribe(file, language=lang, beam_size=5)

out = file.rsplit(".", 1)[0] + ".txt"
with open(out, "w") as f:
    for seg in segments:
        line = f"[{seg.start:.1f}s] {seg.text.strip()}"
        print(line)
        f.write(line + "\n")

print(f"\n[+] Sauvegardé dans {out}")
