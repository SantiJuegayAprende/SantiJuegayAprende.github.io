#!/usr/bin/env python3
"""Build a public JSON feed of the channel's latest Videos and Shorts.

The channel's separate /videos and /shorts tabs are queried independently.
No YouTube API key or user-entered setting is required.
"""
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

CHANNEL = "https://www.youtube.com/@santijuegayaprendeoficialyt"
LIMIT = 15


def fetch_tab(tab: str):
    url = f"{CHANNEL}/{tab}"
    command = [
        "yt-dlp",
        "--flat-playlist",
        "--dump-single-json",
        "--no-warnings",
        "--playlist-end", str(LIMIT),
        url,
    ]
    raw = subprocess.check_output(command, text=True, stderr=subprocess.PIPE)
    data = json.loads(raw)
    items = []
    for entry in data.get("entries") or []:
        if not entry or not entry.get("id"):
            continue
        video_id = entry["id"]
        items.append({
            "id": video_id,
            "title": entry.get("title") or "Publicación reciente",
            "url": (
                f"https://www.youtube.com/shorts/{video_id}"
                if tab == "shorts"
                else f"https://www.youtube.com/watch?v={video_id}"
            ),
        })
    return items


def main():
    shorts = fetch_tab("shorts")
    videos = fetch_tab("videos")
    payload = {
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "shorts": shorts,
        "videos": videos,
        "latestShort": shorts[0] if shorts else None,
        "latestVideo": videos[0] if videos else None,
    }
    target = Path("videos.json")
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
