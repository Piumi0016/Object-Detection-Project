import tkinter as tk
import upload_image
import upload_video


def launch_ui(run_webcam=None):

    root = tk.Tk()
    root.title("Object Detection - Simple UI")
    root.geometry("300x260")

    lbl = tk.Label(root, text="Choose input for object detection:")
    lbl.pack(pady=(10, 5))

    btn_img = tk.Button(root, text="Open Image...", width=20, command=upload_image.upload_image_and_detect)
    btn_img.pack(pady=5)

    btn_video = tk.Button(root, text="Open Video...", width=20, command=upload_video.upload_video_and_detect)
    btn_video.pack(pady=5)

    def _open_webcam_and_close():
        root.destroy()
        if callable(run_webcam):
            run_webcam()
            return
        # fallback: lazy import to avoid circular import at module import time
        try:
            # prefer webcam module if available
            from webcam import run_webcam as _rw
            _rw()
        except Exception as _e:
            print("Failed to start webcam:", _e)

    btn_cam = tk.Button(root, text="Open Webcam", width=20, command=_open_webcam_and_close)
    btn_cam.pack(pady=5)

    btn_quit = tk.Button(root, text="Exit", width=20, command=root.destroy)
    btn_quit.pack(pady=5)

    root.mainloop()
