"""Make short voice samples so the lead can choose by ear.

    python voice_samples.py kokoro  OUTDIR      (run with a Python that has kokoro-onnx)
    python voice_samples.py chatter OUTDIR      (run with a Python that has chatterbox-tts)
"""
import sys
from pathlib import Path

TEXT = ("Welcome. With multiplayer, your team changes one project together, each with their own AI assistant. "
        "You say what you want in your own words. GitHub checks it, and you can undo it at any time.")


def kokoro(out):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    d = Path.home() / "Library/Caches/sheena-video-build/kokoro"
    k = Kokoro(str(d / "kokoro-v1.0.onnx"), str(d / "voices-v1.0.bin"))
    for n, (voice, lang) in enumerate((("af_heart", "en-us"), ("af_bella", "en-us"), ("am_michael", "en-us"), ("bf_emma", "en-gb")), 1):
        samples, rate = k.create(TEXT, voice=voice, speed=0.97, lang=lang)
        sf.write(out / f"{n}-kokoro-{voice}.wav", samples, rate)


def chatter(out):
    import torch
    import torchaudio
    from chatterbox.tts import ChatterboxTTS
    model = ChatterboxTTS.from_pretrained(device="mps" if torch.backends.mps.is_available() else "cpu")
    for name, settings in (("5-chatterbox-calm", dict(exaggeration=0.4, cfg_weight=0.5)),
                           ("6-chatterbox-warm", dict(exaggeration=0.6, cfg_weight=0.35))):
        wav = model.generate(TEXT, **settings)
        torchaudio.save(str(out / f"{name}.wav"), wav.cpu(), model.sr)


out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
{"kokoro": kokoro, "chatter": chatter}[sys.argv[1]](out)
print("done")
