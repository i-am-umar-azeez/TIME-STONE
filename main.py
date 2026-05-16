import subprocess, json, os

path = input("Enter file path. ").strip()

if not os.path.isdir(path):
   print("INVALID PATH ")
   exit()

files = os.listdir(path)

videos = []

for x in files:
   
    if not x.lower().endswith((".mp4", ".mov", ".avi", ".mkv")):
        continue
    
    video_path = os.path.join(path, x)
    cmd = [
    "ffprobe",
    "-v", "quiet",
    "-print_format", "json",
    "-show_format",
   video_path
    ]
    
    result = subprocess.run(cmd, capture_output= True, text = True)
    
    if result.returncode != 0:
        print("Error: " ,result.stderr, x )
        continue
    
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        continue
   
    tags = data.get("format", {}).get("tags", {})
   
    creation_time = tags.get("creation_time", None)
    
    if not creation_time:
        continue
   
    videos.append(( video_path, creation_time))

videos.sort(key=lambda video: video[1])

for i, (old, _) in enumerate(videos):
    ext = os.path.splitext(old)[1]
    new = os.path.join(path, f"{i}{ext}")
    os.rename (old, new)

print("Failiure is just feedback")
