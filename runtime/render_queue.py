"""Resumable chunked rendering for sessions with a per-command time limit. One render job at a time.

  python runtime/render_queue.py --frames 1-233 --chunk 8 --out dbg/r_river_v1 --budget 540 -- \
      python runtime/run_blender.py shot_render.py -- --shot dbg/shot_river --out {out} --frames {frames}

{out} is a fresh folder per chunk, {frames} is "a-b". Finished frames are moved into --out as f%04d.png and are never
overwritten. A chunk cut off by a timeout is kept aside (renamed), never deleted. Run the same command again to resume.
Exit: 0 all frames present, 75 budget used up (run again), 3 another job holds the lock, 1 renderer failed."""
import argparse, os, subprocess, sys, time


def alive(pid):
    try: os.kill(pid, 0); return True
    except ProcessLookupError: return False
    except PermissionError: return True


def take_lock(path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    for _ in range(2):
        try:
            os.mkdir(path); open(os.path.join(path, "pid"), "w").write(str(os.getpid())); return True
        except FileExistsError:
            try: pid = int(open(os.path.join(path, "pid")).read())
            except (OSError, ValueError): return False       # someone else's lock (e.g. made by the kit): respect it
            if alive(pid): return False
            os.remove(os.path.join(path, "pid")); os.rmdir(path)    # our own queue died (session reset / timeout)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", required=True); ap.add_argument("--chunk", type=int, default=8)
    ap.add_argument("--out", required=True); ap.add_argument("--budget", type=float, default=540)
    ap.add_argument("--lock", default="dbg/gpu_lock"); ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.cmd[1:] if a.cmd[:1] == ["--"] else a.cmd
    lo, hi = (int(x) for x in a.frames.split("-"))
    out = os.path.abspath(a.out); os.makedirs(out, exist_ok=True)
    name = lambda f: "f%04d.png" % f
    have = lambda f: os.path.exists(os.path.join(out, name(f)))
    if not take_lock(a.lock): print("locked by another render job:", a.lock); sys.exit(3)
    log = open(out.rstrip("/\\") + "_queue.log", "a")
    def say(m): line = time.strftime("%H:%M:%S ") + m; print(line, flush=True); log.write(line + "\n"); log.flush()
    try:
        t0 = time.time(); per_frame = 0.0
        missing = [f for f in range(lo, hi + 1) if not have(f)]
        while missing:
            s = e = missing[0]
            while e + 1 in missing and e - s + 1 < a.chunk: e += 1
            left = a.budget - (time.time() - t0)
            if per_frame and per_frame * (e - s + 1) * 1.2 > left:
                say("budget: %d frames left, run again" % len(missing)); sys.exit(75)
            work = "%s_chunks/c%04d-%04d" % (out, s, e)
            if os.path.isdir(work): os.rename(work, work + ".partial%d" % int(time.time() * 1000))
            os.makedirs(os.path.dirname(work), exist_ok=True)
            t = time.time()
            try:
                rc = subprocess.run([c.replace("{out}", work).replace("{frames}", "%d-%d" % (s, e)) for c in cmd],
                                    timeout=max(1.0, left)).returncode
            except subprocess.TimeoutExpired:
                say("chunk %d-%d cut off by the budget; lower --chunk if this repeats" % (s, e)); sys.exit(75)
            lost = [f for f in range(s, e + 1) if not os.path.exists(os.path.join(work, name(f)))]
            if rc or lost: say("chunk %d-%d FAILED rc=%d missing=%s" % (s, e, rc, lost[:5])); sys.exit(1)
            for f in range(s, e + 1): os.rename(os.path.join(work, name(f)), os.path.join(out, name(f)))
            per_frame = (time.time() - t) / (e - s + 1)
            say("chunk %d-%d done, %.1f s/frame" % (s, e, per_frame))
            missing = [f for f in range(lo, hi + 1) if not have(f)]
        say("QUEUE_DONE %d/%d frames" % (hi - lo + 1, hi - lo + 1))
    finally:
        os.remove(os.path.join(a.lock, "pid")); os.rmdir(a.lock)


if __name__ == "__main__":
    main()
