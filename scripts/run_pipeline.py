import os
from scripts.create_video import create_video
from scripts.upload_video import upload_video

AUDIO_DIR = "audio"
VISUAL_PATH = os.path.join("visuals", "background.png")
OUTPUT_DIR = "output"

def main():
    for name in os.listdir(AUDIO_DIR):
        if not name.lower().endswith(".mp3"):
            continue
        audio_path = os.path.join(AUDIO_DIR, name)
        stem = os.path.splitext(name)[0]
        output_path = os.path.join(OUTPUT_DIR, f"{stem}.mp4")

        print(f"Rendering {name} -> {output_path}")
        create_video(audio_path, VISUAL_PATH, output_path)

        print(f"Uploading {output_path}")
        title = f"Lofi – {stem}"
        description = "Relax and study with this beat."
        tags = ["lofi", "study", "beats"]
        upload_video(output_path, title, description, tags)

if __name__ == "__main__":
    main()
