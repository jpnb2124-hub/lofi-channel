# 🎶 Lofi Channel Project

This project automates the creation and livestreaming of a lofi music channel with looping visuals. It uses Python scripts, FFmpeg, and environment variables to manage audio, visuals, and streaming.

---

## 📂 Folder Structure

lofi-channel/ audio/ track01.mp3 ... track05.mp3 combined.mp3 visuals/ loop.mp4 output/ test_stream.mp4 scripts/ merge_audio.py stream_live.py .env .gitignore setup_notes.txt README.md


---

## ⚙️ Setup Instructions
1. **Download audio tracks** → Place 5 royalty-free lofi tracks in `audio/` as `track01.mp3` … `track05.mp3`.
2. **Merge audio** → Run `merge_audio.py` to create `combined.mp3`.
3. **Add visuals** → Place a looping animation in `visuals/loop.mp4`.
4. **Local test** → Run:
   ```bash
   ffmpeg -stream_loop -1 -i visuals/loop.mp4 -i audio/combined.mp3 -shortest -c:v libx264 -preset veryfast -c:a aac -b:a 160k output/test_stream.mp4

 Play  to preview. 5. Livestream → Add your YouTube stream key to :  

 YT_STREAM_KEY=YOUR_STREAM_KEY
VISUAL_PATH=visuals/loop.mp4
AUDIO_PATH=audio/combined.mp3

Then run:

python scripts/stream_live.py

🛡️ Notes
• 	 is ignored by Git for security (contains your stream key).
• 	 documents the full workflow.
• 	Use Git for version control to keep scripts and notes safe.
• 	Audio/visual files are optional in GitHub to avoid large uploads

🚀 Future Plans
• 	Automate playlist generation.
• 	Add multiple visual loops.
• 	Explore cross-platform streaming.


---# Lofi Channel
Automated pipeline for creating and uploading lofi videos with cozy visuals and chill beats.

