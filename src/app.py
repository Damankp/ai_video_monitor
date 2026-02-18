import streamlit as st
import cv2
import time

from camera import MotionDetector
from capture import capture_frames, build_grid
from memory import get_events
from pipeline_async import frame_queue, start_worker

st.set_page_config(layout="wide")
st.title("AI Video Monitor")

# Layout
col1, col2 = st.columns([2, 1])
video_placeholder = col1.empty()
log_placeholder = col2.empty()

# Start worker once
if "worker_started" not in st.session_state:
    start_worker()
    st.session_state.worker_started = True

# Session state
if "analysis_running" not in st.session_state:
    st.session_state.analysis_running = False

if "last_trigger" not in st.session_state:
    st.session_state.last_trigger = 0

if "camera" not in st.session_state:
    st.session_state.camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Controls
if col2.button("Start Monitoring"):
    st.session_state.analysis_running = True

if col2.button("Stop Monitoring"):
    st.session_state.analysis_running = False

cap = st.session_state.camera
detector = MotionDetector()

COOLDOWN = 4

while True:
    if cap is None or not cap.isOpened():
        st.error("Camera not available")
        break

    ret, frame = cap.read()
    if not ret:
        break

    # Always show video
    video_placeholder.image(frame, channels="BGR", use_container_width=True)

    # Run analysis only if enabled
    if st.session_state.analysis_running:
        motion = detector.detect(frame)

        if motion and time.time() - st.session_state.last_trigger > COOLDOWN:
            st.session_state.last_trigger = time.time()

            frames = capture_frames(cap)
            grid = build_grid(frames)

            if not frame_queue.full():
                frame_queue.put(grid)

    # Update log
    events = get_events()
    log_text = "\n\n".join(
        [f"{e['time']} — {e['content']}" for e in events[-10:]]
    )

    log_placeholder.markdown("### Activity Log")
    log_placeholder.text(log_text)

    time.sleep(0.03)