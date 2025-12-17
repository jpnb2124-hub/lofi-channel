import os
import subprocess
from pathlib import Path

AUDIO_DIR = Path("audio")
COMBINED_MP3 = AUDIO_DIR / "combined.mp3"

def merge_audio_files():
    files = sorted([f for f in AUDIO_DIR.glob("*.mp3")])
    if not files:
        raise FileNotFoundError("No MP3 files found in 'audio/'")

    # Create a list file for ffmpeg
    list_file = AUDIO_DIR / "audio_list.txt"
    with open(list_file, "w", encoding="utf-8") as f:
        for file in files:
            # Use relative path, not full path
            f.write(f"file '{file.name}'\n")


    # Run ffmpeg concat
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0",
        "-i", str(list_file),
        "-c", "copy",
        str(COMBINED_MP3)
    ]
    subprocess.run(cmd, check=True)
    print(f"✅ Created {COMBINED_MP3}")

if __name__ == "__main__":
    merge_audio_files()