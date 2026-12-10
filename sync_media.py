#!/usr/bin/env python3
"""Copy decks and demo videos from the shared project folder and wire them into data/projects.json.

Matches files by repository name (the last part of each project's "repo" URL).
"""
import json, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).parent
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/portfolio")
WALK = {"ad-click-prediction", "campaign-sales-prediction", "co2-emission-analysis", "image-generation-agent", "ecommerce-support-agents", "domain-specific-rag", "ipl-match-analytics", "ecommerce-marketing-sales-analysis", "video-action-recognition", "ultrasound-landmark-segmentation"}
P = json.loads((ROOT / "data/projects.json").read_text())
(ROOT / "assets/decks").mkdir(parents=True, exist_ok=True)
SKIP_VIDEO = {"co2-emission-analysis"}  # numbers being re-validated
for p in P:
    repo = p["repo"].rstrip("/").rsplit("/", 1)[-1]
    deck = SRC / "decks" / f"{repo}.pdf"
    if deck.exists():
        shutil.copy2(deck, ROOT / "assets/decks" / deck.name)
        p["deck"] = f"assets/decks/{deck.name}"
    vid = SRC / "demo-videos" / f"{repo}.mp4"
    if vid.exists() and repo not in SKIP_VIDEO:
        dst = ROOT / "assets/video" / vid.name
        shutil.copy2(vid, dst)
        p["video"] = f"assets/video/{vid.name}"
        poster = ROOT / "assets/img" / f"poster-{repo}.jpg"
        if not poster.exists():
            dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(dst)]).strip())
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(round(dur * 0.5, 1)), "-i", str(dst), "-frames:v", "1", "-vf", "scale=1280:-2", "-q:v", "4", str(poster)], check=True)
        p["poster"] = f"assets/img/{poster.name}"
        p["video_label"] = "Walk-through of the findings" if repo in WALK else "Demo recording of the running system"
(ROOT / "data/projects.json").write_text(json.dumps(P, indent=2, ensure_ascii=False))
print("decks:", sum(1 for p in P if p.get("deck")), "videos:", sum(1 for p in P if p.get("video")))
