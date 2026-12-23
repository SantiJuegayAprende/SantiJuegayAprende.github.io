import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

CHANNEL = "https://www.youtube.com/@santijuegayaprendeoficialyt"

def latest_from(tab):
    url = f"{CHANNEL}/{tab}"
    command = [
        "yt-dlp", "--flat-playlist", "--dump-single-json",
        "--playlist-end", "15", "--no-warnings", url
    ]
    result = subprocess.run(command, check=True, capture_output=True, text=True)
    playlist = json.loads(result.stdout)
    for entry in playlist.get("entries") or []:
        if entry and entry.get("id"):
            return {
                "id": entry["id"],
                "title": entry.get("title") or "Publicación reciente",
                "url": entry.get("url") or f"https://www.youtube.com/watch?v={entry['id']}"
            }
    return None

data = {
    "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    "latestShort": latest_from("shorts"),
    "latestVideo": latest_from("videos")
}
Path("videos.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(data, ensure_ascii=False))
