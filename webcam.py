import cv2

from detection import detect_and_draw


def run_webcam(device_index=0, width=800, height=600, brightness=100):
    """Start the webcam detection loop (blocking).

    Args:
        device_index: camera index (default 0)
        width, height: desired capture resolution
        brightness: tentative brightness setting (may be ignored by camera)
    """
    cap = cv2.VideoCapture(device_index)  # Use 0 for built-in webcam, 1 for external
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)  # width
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)  # height
    try:
        cap.set(cv2.CAP_PROP_BRIGHTNESS, brightness)  # brightness
    except Exception:
        # Some backends/cameras ignore brightness setting; ignore failures
        pass

    frame_idx = 0
    last_counts = {}
    while True:
        success, img = cap.read()
        if not success:
            print("Failed to read frame from webcam")
            break
        out, counts = detect_and_draw(img)
        cv2.imshow("Output", out)
        # print counts every 30 frames or when changed
        if frame_idx % 30 == 0 or counts != last_counts:
            if counts:
                print("Detections summary:")
                for label, cnt in counts.items():
                    print(f"{label}: {cnt}")
            else:
                print("No objects detected.")
            last_counts = counts.copy()
        frame_idx += 1
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
