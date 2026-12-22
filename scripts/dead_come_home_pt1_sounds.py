"""dead_home_pt1 cue sheet for real-sfx mix.py. Times come from the voice's word timings."""
import json, sys, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.join(ROOT, 'bounce', 'clips', 'dead_home_pt1', '')
SFX = os.path.join(ROOT, 'assets', 'sfx', '')
P = json.load(open(CLIP + 'plan.json')); T = json.load(open(CLIP + 'timings.json'))
times = T['times']; starts = []; k = 0
for b in P['beats']:
    n = len(b['text'].split()); starts.append(times[k][0] if n else None); k += n
starts[0] = 0.0
starts[-1] = 61.84
def w(bi, wi=0, off=0.0):
    i = sum(len(b['text'].split()) for b in P['beats'][:bi]) + wi
    return round(times[i][0] + off, 3)
def b(bi, off=0.0): return round(starts[bi] + off, 3)
C = []
def cue(t, name, gain_db=0.0, role="foley", **kw):
    d = {"t": t, "label": name, "file": SFX + name + ".wav", "role": role, "gain_db": gain_db}
    d.update(kw); C.append(d)

def groan(t, k=0, g=-12, dur=1.4, lp=6000):
    if dur <= 0.9: n = "zombie_groan_0"; pit = (0, -2, 1, -3)[k % 4]
    else: n = "zombie_crowd_%d" % (int(t) % 5); pit = 0
    cue(t, n, g + 3, anchor="start", pitch=pit, highpass=150, max_dur=dur, fade_in=0.08, fade_out=0.4)
def knock(t, k=0, g=-3, **kw):
    cue(t, "door_knock_%d" % (k % 4), g, role="hit", anchor="start", **kw)
# 0 hook: the horde, then she reaches the door
groan(0.0, 0, -8, 1.5); cue(0.05, "whoosh_1", -14, role="whoosh", anchor="start", pitch=-4)
cue(w(0, 4, 0.45), "door_bang", -9, role="hit", anchor="start"); groan(w(0, 4, 0.1), 1, -13, 1.0)
# 1-4 the bite
cue(b(1, 0.0), "amb_street", -9, role="ambience", anchor="start", max_dur=1.35, fade_in=0.05, fade_out=0.2)
groan(w(1, 3), 2, -14, 0.7)
cue(w(2, 1), "hit_soft_2", -4, role="hit", anchor="start"); cue(w(2, 1, 0.03), "creature_click", -12, anchor="start", max_dur=0.4, fade_out=0.1)
cue(b(3, 0.05), "heartbeat", -4, anchor="start", max_dur=0.95, fade_out=0.15)
cue(w(4, 2, 0.02), "creature_click", -15, anchor="start"); groan(w(4, 2, 0.05), 3, -7, 0.9, 2200)
# 5-7
groan(b(5, 0.15), 1, -13, 1.5); groan(b(6, 0.2), 2, -13, 1.1)
cue(b(7, 0.05), "amb_night", -8, role="ambience", anchor="start", max_dur=1.0, fade_in=0.1, fade_out=0.3)
# 8-10 nine o'clock, the walk, the knock
cue(w(8, 4), "tower_bell", -8, role="hit", anchor="start", max_dur=1.9, fade_out=0.9)
groan(b(9, 0.5), 0, -14, 1.3)
for k, t in enumerate((w(10, 1), w(10, 2), w(10, 2, 0.36))): knock(t, k)
# 11-14 the rule
cue(w(11, 4), "metal_heavy_2", -13, role="hit", anchor="start", max_dur=0.6, fade_out=0.3)
cue(w(12, 5), "cloth_2", -4, anchor="start")
cue(b(13, 0.0), "door_open_0", -5, anchor="start")
cue(b(14, 0.02), "door_close_1", -2, role="hit", anchor="start")
for k in (0, 1, 2): knock(b(14, 0.28 + 0.14 * k), k + 2, -17, pitch=3)
# 15-18 Thursday: boards rattle, the fence goes down
for k in (0.1, 0.45): cue(b(15, k), "wood_knock_%d" % (3 if k > .2 else 4), -10, role="hit", anchor="start", pitch=-4)
cue(w(15, 3, 0.0), "wood_break", -1, role="hit", anchor="start"); cue(w(15, 3, 0.46), "door_bang", -5, role="hit", anchor="start", pitch=-3)
groan(w(15, 5), 2, -8, 1.0, 2200)
cue(w(16, 1), "metal_heavy_1", -5, role="hit", anchor="start", max_dur=0.7, fade_out=0.3); cue(w(16, 2), "metal_heavy_3", -7, role="hit", anchor="start", max_dur=0.7, fade_out=0.3)
groan(b(16, 0.1), 3, -10, 0.8, 2200)
groan(b(18, 0.0), 0, -11, 0.8, 2200)
cue(w(18, 2, 0.1), "hit_soft_0", -2, role="hit", anchor="start"); cue(w(18, 2, 0.15), "cloth_4", -3, anchor="start")
# 19-22 home, quiet room
cue(b(19, 0.0), "amb_house", -7, role="ambience", anchor="start", max_dur=4.6, fade_in=0.15, fade_out=0.4)
cue(w(20, 1), "cloth_0", -7, anchor="start")
cue(b(21, 0.1), "stair_creak", -11, anchor="start", max_dur=0.7, fade_out=0.2)
# 23-25 the street fills
cue(b(23, 0.05), "tower_bell", -9, role="hit", anchor="start", max_dur=2.2, fade_out=0.9)
groan(b(23, 0.5), 1, -14, 1.6); groan(b(23, 1.1), 2, -18, 1.2)
groan(b(24, 0.5), 3, -18, 1.0)
for k, t in enumerate((w(25, 2), w(25, 2, 0.36), w(25, 3, 0.1))): knock(t, k + 1, -5)
# 26-28 THREE KNOCKS (the biggest sound in the film)
cue(b(26, 0.45), "stair_creak", -15, anchor="start", max_dur=0.5, fade_out=0.15)
for k, t in enumerate((b(27, 0.04), w(27, 0, 0.36), w(27, 1, 0.12))):
    knock(t, k + 1, 0, pitch=-2); cue(t, "door_bang", -7, role="hit", anchor="start", max_dur=0.45, fade_out=0.15)
cue(b(28, 0.15), "heartbeat", -4, anchor="start", max_dur=0.85, fade_out=0.15)
# 29-31 body against the door
cue(w(29, 4, -0.02), "door_bang", -8, role="hit", anchor="start", max_dur=0.6, fade_out=0.2); cue(w(29, 4, 0.05), "cloth_3", -3, anchor="start")
cue(b(30, 0.1), "heartbeat", -7, anchor="start", max_dur=1.1, fade_out=0.2)
# 32-34 curtain, Dad
cue(b(32, 0.12), "swipe_0", -9, role="whoosh", anchor="start", max_dur=0.3, fade_out=0.1); cue(b(32, 0.12), "cloth_5", -3, anchor="start")
groan(b(33, 0.5), 2, -13, 1.4)
cue(w(34, 2), "stair_creak", -8, anchor="start", max_dur=0.7, fade_out=0.2); groan(w(34, 4), 0, -13, 0.8, 1000)
# 35-38 they change their mind
cue(w(35, 3), "creature_click", -7, anchor="start"); groan(w(35, 6), 3, -8, 1.1, 2200)
groan(b(36, 0.1), 1, -8, 1.6); cue(b(36, 0.2), "rumble_2", -12, role="hit", anchor="start", max_dur=1.4, fade_out=0.5)
cue(b(37, 0.2), "heartbeat", -4, anchor="start", max_dur=1.3, fade_out=0.2)
# 39-41 the bite
cue(w(39, 4, -0.05), "cloth_1", -2, anchor="start")
cue(w(40, 0), "deep_boom", -9, role="hit", anchor="start", max_dur=1.0, fade_out=0.5)
cue(b(41, 0.1), "heartbeat", -3, anchor="start", max_dur=1.0, fade_out=0.15)
# 42 they hit the window: cut to black
groan(b(42, 0.05), 2, -5, 0.9, 2600)
cue(b(42, 0.78), "door_bang", -1, role="hit", anchor="start"); cue(b(42, 0.8), "glass_break", -5, role="hit", anchor="start", max_dur=1.2, fade_out=0.4)
for k, t in enumerate((2.16, 2.76, 3.36)): knock(b(42, t), k + 1, 0, pitch=-2); cue(b(42, t), "door_bang", -9, role="hit", anchor="start", max_dur=0.45, fade_out=0.15)

eng = CLIP + 'sfx_engine.json'
try:
    for ev in json.load(open(eng)):
        if str(ev[1]).startswith('step_'):
            f = sorted(glob.glob(SFX + ev[1] + '_[0-9]*.wav'))
            C.append({"t": round(ev[0], 3), "label": ev[1], "file": f[int(ev[0] * 1000 + 7) % len(f)], "role": "foley",
                      "gain_db": -23, "anchor": "start"})
except FileNotFoundError:
    pass
for c in C:
    if c["role"] == "hit": c["highpass"] = max(c.get("highpass", 0), 150)
C.sort(key=lambda c: c["t"])
out = {"video": sys.argv[1], "keep_audio": "yes", "cues": C}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(len(C), "cues")
