import os, random, sys, time
ROOT = os.path.expanduser("~/qg_test")
apps = ["appA", "appB", "appC"]
for a in apps:
    os.makedirs(os.path.join(ROOT, a), exist_ok=True)
random.seed(42)

def burst(n, delay):
    for _ in range(n):
        app = random.choice(apps)
        p = os.path.join(ROOT, app, f"f{random.randint(1, 200)}.txt")
        r = random.random()
        if r < 0.4:
            open(p, "w").close()
        elif r < 0.8:
            with open(p, "a") as fh:
                fh.write("x" * random.randint(1, 100))
        elif os.path.exists(p):
            os.remove(p)
        if delay:
            time.sleep(delay)

mode = sys.argv[1]
if mode == "normal":
    burst(200, 0.2)
elif mode == "heavy":
    burst(1500, 0.01)
elif mode == "burst":
    burst(100, 0.1)
    time.sleep(3)
    burst(3000, 0)
