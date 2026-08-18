import sys
import os
import time
import subprocess

def start_stream(roll_no="BTECH2505923"):
    roll_no = roll_no.strip().upper()
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ffmpeg_exe = os.path.join(script_dir, "ffmpeg.exe")
    
    if not os.path.exists(ffmpeg_exe):
        ffmpeg_exe = "ffmpeg"

    front_url = f"rtmp://15.207.177.194:1936/hackathon/{roll_no}_front"
    back_url = f"rtmp://15.207.177.194:1936/hackathon/{roll_no}_back"

    print("=" * 60)
    print(f"POCKET DASHCAM REAL WEBCAM & MIC PUBLISHER")
    print(f"Roll Number: {roll_no}")
    print(f"Video Device: HP HD Camera")
    print(f"Audio Device: Microphone (Realtek(R) Audio)")
    print(f"Front Stream: {front_url}")
    print(f"Back Stream:  {back_url}")
    print(f"Viewer URL:   http://15.207.177.194:8081/web/player.html")
    print("=" * 60)

    # Command for Real Webcam + Microphone to Front Stream
    cmd_front = [
        ffmpeg_exe,
        "-f", "dshow", "-rtbufsize", "100M", "-i", "video=HP HD Camera:audio=Microphone (Realtek(R) Audio)",
        "-c:v", "libx264", "-preset", "ultrafast", "-tune", "zerolatency",
        "-s", "1280x720", "-r", "25", "-b:v", "1800k", "-g", "50",
        "-c:a", "aac", "-b:a", "128k", "-ac", "2", "-ar", "44100",
        "-f", "flv", front_url
    ]

    # Command for Real Webcam + Back Stream
    cmd_back = [
        ffmpeg_exe,
        "-f", "dshow", "-rtbufsize", "100M", "-i", "video=HP HD Camera:audio=Microphone (Realtek(R) Audio)",
        "-c:v", "libx264", "-preset", "ultrafast", "-tune", "zerolatency",
        "-s", "1280x720", "-r", "25", "-b:v", "1800k", "-g", "50",
        "-c:a", "aac", "-b:a", "128k", "-ac", "2", "-ar", "44100",
        "-f", "flv", back_url
    ]

    while True:
        try:
            print("[INFO] Launching Real Webcam & Microphone RTMP Publishers...")
            p1 = subprocess.Popen(cmd_front)
            p2 = subprocess.Popen(cmd_back)
            print("[SUCCESS] Real Camera & Mic live on server!")

            p1.wait()
            p2.wait()
        except Exception as e:
            print(f"[WARN] Stream reconnecting: {e}")
        
        print("[RECONNECT] Restarting in 2 seconds...")
        time.sleep(2)

if __name__ == "__main__":
    roll = sys.argv[1] if len(sys.argv) > 1 else "BTECH2505923"
    start_stream(roll)
