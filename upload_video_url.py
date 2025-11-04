import os
import tempfile
import urllib.request
import cv2

from detection import detect_and_draw


def upload_video_url_and_detect():
    """Prompt user for a video URL, try to open it directly; if that fails, download and play."""
    try:
        import tkinter as tk
        from tkinter import simpledialog
    except Exception:
        print("Tkinter not available; cannot prompt for URL.")
        return

    root = tk.Tk()
    root.withdraw()
    url = simpledialog.askstring("Video URL", "Enter video URL (http/https/rtsp):")
    root.destroy()
    if not url:
        print("No URL provided.")
        return

    print(f"Attempting to open URL: {url}")
    cap = cv2.VideoCapture(url)
    downloaded_tmp = None
    if not cap.isOpened():
        print("Direct stream open failed; attempting to download the file and open locally...")
        try:
            tmpf = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
            tmp_path = tmpf.name
            tmpf.close()
            print(f"Downloading to temporary file: {tmp_path}")
            urllib.request.urlretrieve(url, tmp_path)
            cap = cv2.VideoCapture(tmp_path)
            downloaded_tmp = tmp_path
        except Exception as e:
            print("Failed to download or open video URL:", e)
            try:
                if downloaded_tmp and os.path.exists(downloaded_tmp):
                    os.remove(downloaded_tmp)
            except Exception:
                pass
            return

    if not cap.isOpened():
        print("Failed to open video from URL.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    try:
        delay = max(1, int(1000.0 / fps)) if fps and fps > 0 else 33
    except Exception:
        delay = 33

    winname = f"Video URL: {url} - press 'q' to quit"
    cv2.namedWindow(winname, cv2.WINDOW_NORMAL)

    frame_idx = 0
    last_counts = {}
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        out, counts = detect_and_draw(frame)
        cv2.imshow(winname, out)

        if frame_idx % 30 == 0 or counts != last_counts:
            if counts:
                print("Detections summary:")
                for label, cnt in counts.items():
                    print(f"{label}: {cnt}")
            else:
                print("No objects detected.")
            last_counts = counts.copy()

        frame_idx += 1
        if cv2.waitKey(delay) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyWindow(winname)
    if downloaded_tmp:
        try:
            os.remove(downloaded_tmp)
        except Exception:
            pass
