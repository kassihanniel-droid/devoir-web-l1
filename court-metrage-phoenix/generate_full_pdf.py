import asyncio
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import edge_tts
import imageio_ffmpeg
import pymupdf

ROOT = Path(__file__).resolve().parent
BUILD = Path(os.environ.get("PHOENIX_FULL_BUILD", "/tmp/phoenix-film/full"))
PAGES = json.loads((ROOT / "full_narration.json").read_text(encoding="utf-8"))
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 1280, 720, 24
VOICE = "fr-FR-DeniseNeural"
RATE = "-4%"


async def synthesize(entry, path):
    communicate = edge_tts.Communicate(entry["narration"], VOICE, rate=RATE)
    with path.open("wb") as handle:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                handle.write(chunk["data"])


def audio_duration(path):
    result = subprocess.run([FFMPEG, "-i", str(path)], capture_output=True, text=True)
    match = re.search(r"Duration: (\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
    if not match:
        raise RuntimeError(f"Durée illisible pour {path}")
    hours, minutes, seconds = match.groups()
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def srt_time(value):
    milliseconds = int(round(value * 1000))
    hours, milliseconds = divmod(milliseconds, 3600000)
    minutes, milliseconds = divmod(milliseconds, 60000)
    seconds, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{milliseconds:03d}"


def sentences(value):
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", value) if part.strip()]


def make_srt(timings):
    entries = []
    counter = 1
    offset = 0.0
    for entry, timing in zip(PAGES, timings):
        parts = sentences(entry["narration"])
        total_words = sum(len(part.split()) for part in parts)
        cursor = offset + 0.6
        for part in parts:
            duration = timing["audio"] * len(part.split()) / total_words
            entries.append(f"{counter}\n{srt_time(cursor)} --> {srt_time(cursor + duration)}\n{part}\n")
            counter += 1
            cursor += duration
        offset += timing["duration"]
    (ROOT / "Phoenix_PDF_Complet_HD.srt").write_text("\n".join(entries), encoding="utf-8")


def render_pages(pdf_path):
    document = pymupdf.open(pdf_path)
    if len(document) != len(PAGES):
        raise RuntimeError(f"Le PDF contient {len(document)} pages au lieu de {len(PAGES)}")
    page_dir = BUILD / "pages"
    page_dir.mkdir(parents=True, exist_ok=True)
    for entry in PAGES:
        page = document[entry["page"] - 1]
        pixmap = page.get_pixmap(matrix=pymupdf.Matrix(8 / 3, 8 / 3), alpha=False)
        pixmap.save(page_dir / f"page-{entry['page']:02d}.png")


def render_scene(entry, index, audio, duration):
    page = BUILD / "pages" / f"page-{entry['page']:02d}.png"
    output = BUILD / f"scene-{index + 1:02d}.mp4"
    frames = int(round(duration * FPS))
    fade_out = max(0.0, duration - 0.55)
    video_filter = (
        f"zoompan=z='min(zoom+0.00006,1.06)':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':"
        f"d={frames}:s={W}x{H}:fps={FPS},"
        f"fade=t=in:st=0:d=0.55,fade=t=out:st={fade_out:.3f}:d=0.55,format=yuv420p"
    )
    command = [
        FFMPEG, "-y", "-loglevel", "error", "-i", str(page), "-i", str(audio),
        "-vf", video_filter, "-af", "adelay=600:all=1,apad=pad_dur=3", "-t", f"{duration:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-tune", "animation", "-crf", "23",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(output),
    ]
    subprocess.run(command, check=True)
    return output


def write_scenario(timings):
    lines = [
        "# Phoenix — version complète des 37 pages",
        "",
        "Court métrage narré couvrant l’intégralité du chapitre 2 du Dr N’Golo Konaté, UFHB.",
        "",
        f"- Durée totale : {sum(item['duration'] for item in timings):.1f} secondes",
        "- Format : 1280 × 720, 24 images par seconde, H.264 et AAC 48 kHz stéréo",
        "- Voix off : français, fr-FR-DeniseNeural",
        "- Sous-titres : fichier SRT français séparé",
        "",
        "## Découpage page par page",
        "",
        "| Page | Titre | Durée |",
        "| ---: | --- | ---: |",
    ]
    for entry, timing in zip(PAGES, timings):
        lines.append(f"| {entry['page']} | {entry['title']} | {timing['duration']:.1f} s |")
    lines.extend(["", "## Narrations", ""])
    for entry in PAGES:
        lines.extend([f"### Page {entry['page']} — {entry['title']}", "", entry["narration"], ""])
    (ROOT / "scenario_complet.md").write_text("\n".join(lines), encoding="utf-8")


async def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage : python3 generate_full_pdf.py /chemin/vers/le/cours.pdf")
    pdf_path = Path(sys.argv[1]).resolve()
    if not pdf_path.exists():
        raise SystemExit(f"PDF introuvable : {pdf_path}")
    BUILD.mkdir(parents=True, exist_ok=True)
    print("Rendu des 37 pages en HD", flush=True)
    render_pages(pdf_path)
    timings = []
    scene_files = []
    for index, entry in enumerate(PAGES):
        audio = BUILD / f"voice-{index + 1:02d}.mp3"
        if not audio.exists():
            print(f"Voix off page {entry['page']}/37", flush=True)
            await synthesize(entry, audio)
        duration_audio = audio_duration(audio)
        duration = duration_audio + 2.0
        timings.append({"audio": duration_audio, "duration": duration})
        scene_file = render_scene(entry, index, audio, duration)
        scene_files.append(scene_file)
        print(f"Page {entry['page']}/37 : {duration:.1f} s", flush=True)
    make_srt(timings)
    write_scenario(timings)
    concat = BUILD / "concat.txt"
    concat.write_text("".join(f"file '{path}'\n" for path in scene_files), encoding="utf-8")
    joined = BUILD / "joined.mp4"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(concat), "-c", "copy", str(joined)], check=True)
    final = ROOT / "Phoenix_PDF_Complet_HD.mp4"
    subprocess.run([
        FFMPEG, "-y", "-loglevel", "error", "-i", str(joined),
        "-map", "0:v:0", "-map", "0:a:0", "-c:v", "copy",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "128k", "-af", "volume=3dB",
        "-metadata", "title=Phoenix — Version complète des 37 pages",
        "-metadata", "artist=Court métrage pédagogique",
        "-movflags", "+faststart", str(final),
    ], check=True)
    print(f"Vidéo complète : {final}", flush=True)
    print(f"Durée totale : {sum(item['duration'] for item in timings):.1f} s", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
