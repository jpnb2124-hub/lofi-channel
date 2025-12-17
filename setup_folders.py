import os

def create_project_structure(base_dir="lofi-channel"):
    # Define the folder structure
    folders = ["audio", "visuals", "output", "scripts", "config", "docs"]

    # Create base directory
    os.makedirs(base_dir, exist_ok=True)
    print(f"Ensured base folder exists: {base_dir}")

    # Create subfolders
    for folder in folders:
        path = os.path.join(base_dir, folder)
        os.makedirs(path, exist_ok=True)
        print(f"Ensured folder exists: {path}")

    # Create README.md
    readme_path = os.path.join(base_dir, "README.md")
    if not os.path.exists(readme_path):
        with open(readme_path, "w") as f:
            f.write("# Lofi Channel Project\n\nAutomates video creation and upload to YouTube.")
        print(f"Created file: {readme_path}")

    # Create .gitignore
    gitignore_path = os.path.join(base_dir, ".gitignore")
    if not os.path.exists(gitignore_path):
        with open(gitignore_path, "w") as f:
            f.write("audio/\noutput/\nconfig/token.json\nvenv/\n__pycache__/\n*.pyc\n.env\n")
        print(f"Created file: {gitignore_path}")

    # Starter scripts
    scripts_dir = os.path.join(base_dir, "scripts")

    # create_video.py
    create_video_path = os.path.join(scripts_dir, "create_video.py")
    if not os.path.exists(create_video_path):
        with open(create_video_path, "w") as f:
            f.write("""import subprocess
import os

def create_video(audio_file, image_file, output_file):
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    cmd = [
        "ffmpeg",
        "-loop", "1",
        "-i", image_file,
        "-i", audio_file,
        "-c:v", "libx264",
        "-tune", "stillimage",
        "-c:a", "aac",
        "-b:a", "192k",
        "-pix_fmt", "yuv420p",
        "-shortest",
        output_file
    ]
    subprocess.run(cmd, check=True)
""")
        print(f"Created starter script: {create_video_path}")

    # upload_video.py
    upload_video_path = os.path.join(scripts_dir, "upload_video.py")
    if not os.path.exists(upload_video_path):
        with open(upload_video_path, "w") as f:
            f.write("""import os
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
CLIENT_PATH = os.path.join("config", "client_secret.json")
TOKEN_PATH = os.path.join("config", "token.json")

def get_youtube():
    flow = InstalledAppFlow.from_client_secrets_file(CLIENT_PATH, SCOPES)
    creds = flow.run_local_server(port=0)
    with open(TOKEN_PATH, "w") as f:
        f.write(creds.to_json())
    return build("youtube", "v3", credentials=creds)

def upload_video(file_path, title, description, tags):
    youtube = get_youtube()
    body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags,
            "categoryId": "10"
        },
        "status": {"privacyStatus": "public"}
    }
    media = MediaFileUpload(file_path, chunksize=-1, resumable=True, mimetype="video/*")
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    response = request.execute()
    print("Uploaded video ID:", response.get("id"))
""")
        print(f"Created starter script: {upload_video_path}")

    # run_pipeline.py
    run_pipeline_path = os.path.join(scripts_dir, "run_pipeline.py")
    if not os.path.exists(run_pipeline_path):
        with open(run_pipeline_path, "w") as f:
            f.write("""import os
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
""")
        print(f"Created starter script: {run_pipeline_path}")

if __name__ == "__main__":
    create_project_structure()