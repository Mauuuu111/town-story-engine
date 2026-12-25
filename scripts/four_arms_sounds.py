"""four_arms cue sheet for real-sfx mix.py. Times come from the voice's word timings."""
import json, sys, glob
CLIP = '/home/user/town-story-engine/bounce/clips/four_arms/'
SFX = '/home/user/town-story-engine/assets/sfx/'
P = json.load(open(CLIP + 'plan.json')); T = json.load(open(CLIP + 'timings.json'))
times = T['times']; starts = []; k = 0
for b in P['beats']:
    n = len(b['text'].split()); starts.append(times[k][0] if n else None); k += n
starts[0] = 0.0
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
H = dict(role="hit", anchor="start"); A = dict(anchor="start"); W = dict(role="whoosh", anchor="start")
# 0-1 the hook: they rush in, arms waving
cue(0.0, "whoosh_1", -4, **W); cue(0.30, "cloth_1", -4, **A); cue(w(0, 5, -0.05), "swipe_1", -9, **W); cue(w(0, 6), "cloth_3", -8, **A)
cue(w(1, 1), "cloth_0", -6, **A)
# 2-5 examples
for k in range(5): cue(b(2, 0.12 + 0.3 * k), "ui_scratch_%d" % (k % 5), -8, **A)
cue(w(3, 1), "swipe_0", -4, **W); cue(w(3, 1, 0.14), "hand_clap", -12, max_dur=0.25, **H); cue(w(3, 3, 0.1), "ui_scratch_2", -11, **A)
for k in range(4): cue(b(4, 0.1 + 0.24 * k), "step_concrete_%d" % k, -12, **A)
for k in range(4): cue(w(4, 4, 0.05 + 0.15 * k), "plate_%d" % k, -14, max_dur=0.4, fade_out=0.15, **A)
cue(b(5, 0.1), "spoon_drop", -20, max_dur=0.4, fade_out=0.15, **A); cue(w(5, 2), "metal_1", -18, max_dur=0.5, fade_out=0.2, **A); cue(w(5, 5), "cloth_4", -3, **A)
# 6-10 the rule
cue(w(6, 3), "deep_boom", -10, max_dur=1.0, fade_out=0.5, **H)
cue(w(7, 4, 0.1), "whoosh_2", -10, **W); cue(w(7, 4, 0.15), "heartbeat", -8, max_dur=0.8, fade_out=0.2, **A)
for k in range(7): cue(b(8, 0.08 + 0.3 * k), "step_tile_%d" % (k % 6), -10, **A)
cue(b(8, 0.2), "amb_school_hall", -14, role="ambience", anchor="start", max_dur=2.0, fade_in=0.2, fade_out=0.4)
cue(w(9, 4), "ui_pop_1", -6, **A); cue(w(9, 4, 0.02), "swipe_2", -7, **W); cue(w(9, 9), "hit_soft_1", -8, **H)
cue(w(10, 3), "hit_soft_2", -5, **H)
# 11-16 Nora
cue(w(11, 4), "cloth_2", -5, **A); cue(w(12, 1), "cloth_5", -7, **A); cue(b(13, 0.05), "heartbeat", -5, max_dur=1.3, fade_out=0.2, **A)
cue(w(14, 3), "cloth_1", -5, **A); cue(w(14, 5, -0.05), "hand_clap", -3, max_dur=0.3, lowpass=2500, **H); cue(w(14, 5, -0.03), "hit_soft_3", -3, **H)
cue(b(15, 0.1), "heartbeat", -6, max_dur=1.3, fade_out=0.2, **A)
for k in range(4): cue(b(16, 0.05 + 0.33 * k), "cloth_%d" % k, -4, **A)
cue(w(16, 1), "stair_creak", -14, max_dur=0.5, fade_out=0.2, **A)
# 17-22 the back
cue(w(17, 2), "hit_soft_0", -4, **H); cue(w(18, 1), "heartbeat", -4, max_dur=1.0, fade_out=0.2, **A)
cue(w(19, 2), "paint_crack", -8, max_dur=0.9, fade_out=0.3, **A); cue(w(19, 2, 0.1), "creature_click", -10, max_dur=0.6, fade_out=0.2, **A)
cue(b(20, 0.0), "rumble_2", -8, max_dur=1.6, fade_out=0.5, **H); cue(w(20, 2), "stair_creak", -10, max_dur=0.6, fade_out=0.2, **A)
cue(w(21, 4, -0.12), "wood_break", -11, max_dur=0.4, fade_out=0.15, **H); cue(w(21, 4, -0.1), "whoosh_2", -8, **W); cue(w(21, 4, 0.02), "deep_boom", -5, max_dur=1.2, fade_out=0.6, **H)
cue(w(22, 1), "creature_click", -4, max_dur=1.0, fade_out=0.3, **A)
# 23-24 the hallway stops
for k in range(4): cue(b(23, 0.05 + 0.26 * k), "step_tile_%d" % k, -8, **A)
cue(w(23, 4), "deep_boom", -5, max_dur=1.0, fade_out=0.5, **H)
cue(w(24, 2), "creature_click", -8, max_dur=0.8, fade_out=0.3, **A); cue(w(24, 4, -0.02), "swipe_3", -2, **W); cue(w(24, 4, 0.03), "hit_soft_2", 0, **H); cue(w(24, 4, 0.05), "rumble_1", -9, max_dur=0.9, fade_out=0.4, **H)
# 25-26 home
for k in range(6): cue(b(25, 0.03 + 0.17 * k), "step_concrete_%d" % (k % 5), -5, **A)
cue(b(26, 0.42), "door_bang", -4, **H); cue(w(26, 3), "metal_heavy_1", -11, max_dur=0.4, fade_out=0.15, **H)
# 27-30 the cake
cue(b(27, 0.05), "tower_bell", -16, max_dur=1.8, fade_out=0.8, **A); cue(w(27, 3), "door_open_0", -8, **A)
cue(w(28, 1), "plate_2", -16, max_dur=0.4, fade_out=0.2, **A); cue(w(29, 1), "whoosh_0", -5, **W)
cue(w(30, 3), "ui_toggle_1", -6, **A); cue(w(30, 3, 0.03), "deep_boom", -8, max_dur=0.8, fade_out=0.4, **H)
# 31-37 the hug
cue(b(31, 0.05), "stair_creak", -12, max_dur=0.45, fade_out=0.2, **A); cue(w(31, 2, -0.05), "cloth_4", 0, **A); cue(w(31, 2, 0.1), "cloth_2", -3, **A); cue(w(31, 5), "stair_creak", -14, max_dur=0.5, fade_out=0.2, **A)
cue(w(32, 2, 0.3), "creature_click", -17, max_dur=0.6, fade_out=0.3, **A)
cue(w(33, 4), "ui_toggle_1", -3, **A); cue(w(33, 4, 0.02), "hit_soft_1", -6, **H)
cue(b(34, 0.05), "heartbeat", -3, max_dur=1.4, fade_out=0.2, **A)
cue(b(35, 0.15), "creature_click", -7, max_dur=0.7, fade_out=0.2, **A)
cue(w(36, 1), "heartbeat", 0, max_dur=0.9, fade_out=0.15, **A)
cue(b(37, 0.0), "rumble_2", -5, max_dur=2.0, fade_out=0.6, **H); cue(w(37, 4), "creature_click", -5, max_dur=0.9, fade_out=0.3, **A); cue(w(37, 6, -0.04), "whoosh_2", -5, **W); cue(w(37, 6), "deep_boom", 0, max_dur=1.1, fade_out=0.4, **H)

eng = CLIP + 'sfx_engine.json'
try:
    for ev in json.load(open(eng)):
        if str(ev[1]).startswith('step_'):
            f = sorted(glob.glob(SFX + ev[1] + '_[0-9]*.wav'))
            C.append({"t": round(ev[0], 3), "label": ev[1], "file": f[int(ev[0] * 1000 + 7) % len(f)], "role": "foley",
                      "gain_db": -27, "anchor": "start"})
except FileNotFoundError:
    pass
for c in C:
    if c["role"] == "hit": c["highpass"] = max(c.get("highpass", 0), 150)
C.sort(key=lambda c: c["t"])
out = {"video": sys.argv[1], "keep_audio": "yes", "cues": C}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(len(C), "cues")
