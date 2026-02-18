import time
import cv2
import numpy as np

def capture_frames(cap, count=4, delay=0.25):
    frames = []
    for _ in range(count):
        ret, frame = cap.read()
        if ret:
            frames.append(frame)
        time.sleep(delay)
    return frames

def build_grid(frames):
    if not frames:
        return None

    resized = [cv2.resize(f, (320, 240)) for f in frames]

    rows = []
    for i in range(0, len(resized), 2):
        rows.append(np.hstack(resized[i:i+2]))

    return np.vstack(rows)