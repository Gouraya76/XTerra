"""Transcription locale et gratuite (faster-whisper), sans clé ElevenLabs.

Ajout de Jilani (30/12/2026). Écrit le même JSON que transcribe.py (format Scribe :
liste `words` avec type word/spacing, start, end, speaker_id), au même endroit,
donc pack_transcripts.py et render.py marchent sans changement.
Limites : pas de séparation des voix (une seule voix : speaker_0), pas d'événements
sonores (rires, applaudissements).

Usage :
    python helpers/transcribe_local.py <video> [--edit-dir <dossier>] [--language fr] [--model small]
    python helpers/transcribe_local.py <dossier_de_videos> --batch
Installer une fois : pip install faster-whisper
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

VIDEO_EXT = {".mp4", ".mov", ".mkv", ".m4v", ".webm", ".avi", ".mts"}


def transcript_path(edit_dir: Path, video: Path, audio_track: int = 0) -> Path:
    suffix = "" if audio_track == 0 else f".track{audio_track}"
    return edit_dir / "transcripts" / f"{video.stem}{suffix}.json"


def load_audio(video: Path, audio_track: int = 0):
    import numpy as np
    raw = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-i", str(video), "-map", f"0:a:{audio_track}",
         "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
        capture_output=True, check=True,
    ).stdout
    return np.frombuffer(raw, np.float32)


def transcribe(video: Path, edit_dir: Path, model, language: str | None, audio_track: int = 0) -> Path:
    out = transcript_path(edit_dir, video, audio_track)
    if out.exists():
        print(f"cached: {out.name}")
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    audio = load_audio(video, audio_track)
    if audio.size == 0 or float(abs(audio).max()) < 0.001:
        raise RuntimeError(f"{video.name} : piste audio vide ou silencieuse")
    segments, info = model.transcribe(audio, language=language, word_timestamps=True,
                                      vad_filter=False, beam_size=5)
    words: list[dict] = []
    prev_end = None
    for seg in segments:
        for w in seg.words or []:
            text = w.word.strip()
            if not text:
                continue
            # « c'est », « plug-in » : whisper coupe parfois avant l'apostrophe ou le tiret
            if words and words[-1]["type"] == "word" and text[0] in "'’-" and w.start - words[-1]["end"] < 0.15:
                words[-1]["text"] += text
                words[-1]["end"] = round(w.end, 3)
                prev_end = w.end
                continue
            if prev_end is not None and w.start > prev_end:
                words.append({"text": " ", "start": round(prev_end, 3), "end": round(w.start, 3),
                              "type": "spacing", "speaker_id": "speaker_0"})
            words.append({"text": text, "start": round(w.start, 3), "end": round(w.end, 3),
                          "type": "word", "speaker_id": "speaker_0", "logprob": round(w.probability, 3)})
            prev_end = w.end
    payload = {
        "language_code": info.language,
        "language_probability": round(info.language_probability, 3),
        "text": " ".join(w["text"] for w in words if w["type"] == "word"),
        "words": words,
        "source": "faster-whisper (local)",
    }
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
    print(f"  saved: {out.name} ({sum(1 for w in words if w['type']=='word')} mots, langue {info.language})")
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Transcription locale gratuite (faster-whisper), format Scribe")
    ap.add_argument("source", type=Path, help="une vidéo, ou un dossier avec --batch")
    ap.add_argument("--edit-dir", type=Path, default=None, help="dossier edit (défaut : <dossier de la vidéo>/edit)")
    ap.add_argument("--language", default=None, help="code langue, ex. fr (défaut : détection)")
    ap.add_argument("--model", default="small", help="tiny, base, small, medium, large-v3 (défaut small)")
    ap.add_argument("--audio-track", type=int, default=0)
    ap.add_argument("--batch", action="store_true")
    a = ap.parse_args()
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("faster-whisper manque : pip install faster-whisper")
    src = a.source.resolve()
    videos = sorted(p for p in src.iterdir() if p.suffix.lower() in VIDEO_EXT) if a.batch else [src]
    if not videos:
        sys.exit("aucune vidéo trouvée")
    edit_dir = (a.edit_dir or ((src if a.batch else src.parent) / "edit")).resolve()
    model = WhisperModel(a.model, compute_type="int8")
    for v in videos:
        print(f"transcription : {v.name}", flush=True)
        transcribe(v, edit_dir, model, a.language, a.audio_track)


if __name__ == "__main__":
    main()
