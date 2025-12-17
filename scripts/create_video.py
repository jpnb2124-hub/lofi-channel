import subprocess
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
