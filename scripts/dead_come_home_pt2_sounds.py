"""dead_home_pt2 (part 2) cue sheet for real-sfx mix.py. Times come from the voice's word timings."""
import json, sys, glob
CLIP = '/home/user/town-story-engine/bounce/clips/dead_home_pt2/'
SFX = '/home/user/town-story-engine/assets/sfx/'
P = json.load(open(CLIP + 'plan.json')); T = json.load(open(CLIP + 'timings.json'))
times = T['times']; starts = []; k = 0
for b in P['beats']:
    n = len(b['text'].split()); starts.append(times[k][0] if n else None); k += n
starts[0] = 0.0
starts[-1] = 54.24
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
# 0-2 the window
groan(0.0, 0, -9, 0.9); cue(w(0, 2, -0.03), "glass_break", 0, role="hit", anchor="start", max_dur=1.3, fade_out=0.5); cue(w(0, 2, -0.03), "door_bang", -6, role="hit", anchor="start", max_dur=0.5, fade_out=0.2)
cue(b(1, 0.02), "whoosh_1", -13, role="whoosh", anchor="start"); cue(w(2, 2), "cloth_3", -5, anchor="start"); cue(w(2, 3), "wood_knock_2", -12, role="hit", anchor="start")
cue(b(2, 0.75), "heartbeat", -7, anchor="start", max_dur=0.8, fade_out=0.15)
# 3-5 Dad fights
groan(b(3, 0.05), 1, -8, 1.4); cue(w(3, 3, 0.05), "hit_soft_1", -1, role="hit", anchor="start"); cue(w(3, 3, 0.02), "swipe_1", -8, role="whoosh", anchor="start"); cue(w(3, 3, 0.38), "bodyfall_1", -9, role="hit", anchor="start")
groan(b(4, 0.1), 2, -11, 1.2); groan(b(5, 0.05), 3, -9, 1.2); cue(w(5, 2, 0.05), "hit_soft_3", -6, role="hit", anchor="start")
# 6-12 sunrise: the pounding stops
for k, t in enumerate((0.05, 0.36, 0.67, 0.98, 1.29)): knock(b(6, t), k, (-8, -10, -16, -14, -16)[k], pitch=-2)
cue(w(6, 4, 0.1), "bird_1", -16, role="ambience", anchor="start", max_dur=0.9, fade_out=0.3)
cue(w(7, 1), "door_open_0", -5, anchor="start"); cue(b(7, 0.95), "amb_street", -10, role="ambience", anchor="start", max_dur=6.0, fade_in=0.3, fade_out=0.8)
cue(b(8, 0.1), "heartbeat", -8, anchor="start", max_dur=1.3, fade_out=0.2)
groan(b(9, 0.9), 0, -17, 1.6, 2200); groan(b(10, 0.0), 1, -15, 1.0, 2200); cue(b(12, 0.05), "stair_creak", -16, anchor="start", max_dur=0.5, fade_out=0.2)
# 13-15 the walk
groan(b(13, 0.3), 2, -15, 1.4, 2200); groan(b(14, 0.4), 3, -16, 0.9, 2200); cue(w(14, 1), "cloth_1", -6, anchor="start")
cue(b(15, 0.05), "heartbeat", -2, anchor="start", max_dur=1.0, fade_out=0.15)
# 16-20 STOP
cue(w(16, 4, -0.02), "hit_soft_2", 0, role="hit", anchor="start"); cue(w(16, 4), "cloth_4", -2, anchor="start"); groan(w(16, 4, 0.1), 0, -9, 0.8)
groan(b(17, 0.15), 1, -5, 1.4); cue(w(17, 2), "creature_click", -8, anchor="start", max_dur=0.6, fade_out=0.2)
cue(w(18, 3), "deep_boom", -6, role="hit", anchor="start", max_dur=1.0, fade_out=0.5)
cue(w(19, 1, 0.1), "stair_creak", -14, anchor="start", max_dur=0.4, fade_out=0.15)
# 21-24 they follow
cue(w(21, 2, 0.30), "step_concrete_1", -8, anchor="start"); cue(w(21, 2, 0.58), "step_concrete_3", -7, anchor="start")
for k, t in enumerate((0.02, 0.07, 0.13)): cue(b(22, t), "stomp_%d" % k, -9 - 2 * k, role="hit", anchor="start", max_dur=0.5, fade_out=0.2)
cue(b(22, 0.45), "stomp_3", -10, role="hit", anchor="start", max_dur=0.5, fade_out=0.2)
groan(b(24, 0.1), 3, -13, 1.2, 2200)
# 25-29 the radio
cue(w(25, 3, -0.95), "radio_crackle", 6, anchor="start"); cue(b(27, -0.12), "ui_toggle_1", -14, anchor="start")
cue(b(28, 0.05), "metal_1", -17, anchor="start", max_dur=0.6, fade_out=0.3); groan(b(29, 0.3), 2, -17, 1.2, 1800)
# 30-34 Dad says no
cue(b(31, 0.1), "heartbeat", -8, anchor="start", max_dur=0.9, fade_out=0.2); cue(b(32, 0.0), "bird_2", -15, role="ambience", anchor="start", max_dur=1.1, fade_out=0.3)
cue(w(33, 3), "cloth_0", -9, anchor="start"); groan(b(34, 0.12), 0, -10, 0.45, 1200)
# 35-38 her name
cue(b(36, -1.0), "radio_crackle", 3, anchor="start", max_dur=0.95, fade_out=0.05)
cue(w(37, 0), "heartbeat", -3, anchor="start", max_dur=1.5, fade_out=0.2)
groan(b(38, 0.15), 1, -5, 1.7); cue(b(38, 0.3), "rumble_2", -9, role="hit", anchor="start", max_dur=1.5, fade_out=0.3)
cue(b(38, 1.86), "door_bang", -2, role="hit", anchor="start")
for k, t in enumerate((2.5, 3.1, 3.7)): knock(b(38, t), k + 1, 0, pitch=-2); cue(b(38, t), "door_bang", -9, role="hit", anchor="start", max_dur=0.45, fade_out=0.15)

eng = CLIP + 'sfx_engine.json'
try:
    for ev in json.load(open(eng)):
        if str(ev[1]).startswith('step_'):
            f = sorted(glob.glob(SFX + ev[1] + '_[0-9]*.wav'))
            C.append({"t": round(ev[0], 3), "label": ev[1], "file": f[int(ev[0] * 1000 + 7) % len(f)], "role": "foley",
                      "gain_db": -27 if ev[0] < 54 else -23, "anchor": "start"})
except FileNotFoundError:
    pass
for c in C:
    if c["role"] == "hit": c["highpass"] = max(c.get("highpass", 0), 150)
C.sort(key=lambda c: c["t"])
out = {"video": sys.argv[1], "keep_audio": "yes", "cues": C}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(len(C), "cues")
