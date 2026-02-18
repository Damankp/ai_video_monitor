import threading
import queue
from graph_pipeline import run_pipeline

frame_queue = queue.Queue(maxsize=5)

def worker():
    while True:
        grid = frame_queue.get()
        if grid is None:
            break

        try:
            run_pipeline(grid)
        except Exception as e:
            print("Pipeline error:", e)

        frame_queue.task_done()

def start_worker():
    thread = threading.Thread(target=worker, daemon=True)
    thread.start()