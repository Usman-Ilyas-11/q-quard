import csv, os, sys, time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

ROOT = os.path.expanduser("~/qg_test")
OUT = sys.argv[1] if len(sys.argv) > 1 else "events.csv"
DURATION = int(sys.argv[2]) if len(sys.argv) > 2 else 60
APPS = ("appA", "appB", "appC")

for a in APPS:
    os.makedirs(os.path.join(ROOT, a), exist_ok=True)

t0 = time.time()
f = open(OUT, "w", newline="")
w = csv.writer(f)
w.writerow(["timestamp", "event_type", "path", "producer"])

class H(FileSystemEventHandler):
    def on_any_event(self, e):
        if e.event_type in ("opened", "closed", "closed_no_write"):
            return
        if e.is_directory and e.event_type == "modified":
            return
        rel = os.path.relpath(e.src_path, ROOT)
        producer = rel.split(os.sep)[0]
        if producer not in APPS:
            return
        w.writerow([f"{time.time()-t0:.4f}", e.event_type, e.src_path, producer])

obs = Observer()
obs.schedule(H(), ROOT, recursive=True)
obs.start()
print(f"Watching {ROOT} for {DURATION}s -> {OUT}")
try:
    time.sleep(DURATION)
finally:
    obs.stop(); obs.join(); f.close()
    print("Saved", OUT)
