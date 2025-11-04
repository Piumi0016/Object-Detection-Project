import sys

def main_ui():
    try:
        from simple_ui import launch_ui
    except Exception as _e:
        print("Failed to import UI launcher (simple_ui.py):", _e)
        return

    try:
        from webcam import run_webcam
    except Exception:
        run_webcam = None

    launch_ui(run_webcam=run_webcam)


if __name__ == '__main__':
    # allow running selected actions from CLI for quick testing
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd in ('--webcam', 'webcam'):
            try:
                from webcam import run_webcam
                run_webcam()
            except Exception as e:
                print('Failed to start webcam:', e)
        else:
            print('Unknown argument:', cmd)
            print('Usage: python app.py [webcam]')
    else:
        main_ui()
