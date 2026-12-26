"""dead_home_pt3 (part 3) cue sheet for real-sfx mix.py. Times come from the voice's word timings."""
import json, sys, glob
CLIP = '/home/user/town-story-engine/bounce/clips/dead_home_pt3/'
SFX = '/home/user/town-story-engine/assets/sfx/'
P = json.load(open(CLIP + 'plan.json')); T = json.load(open(CLIP + 'timings.json'))
times = T['times']; starts = []; k = 0
for b in P['beats']:
    n = len(b['text'].split()); starts.append(times[k][0] if n else None); k += n
starts[0] = 0.0
starts[-1] = 65.272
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
def glass(t, k=0, g=-2, **kw):
    """a fist on thick glass: a short dull knock, pitched up"""
    knock(t, k, g, pitch=3, max_dur=0.3, fade_out=0.12, **kw); cue(t, "hit_soft_light_%d" % (1 + k % 4), g - 5, role="hit", anchor="start")
def boom(t, g=-6, d=0.9): cue(t, "deep_boom", g, role="hit", anchor="start", max_dur=d, fade_out=0.45)
# 0-4 the walk, the stop
groan(b(0, 0.0), 0, -10, 1.9); cue(b(0, 0.5), "stomp_1", -15, role="hit", anchor="start", max_dur=0.5, fade_out=0.2); cue(b(0, 1.2), "stomp_2", -15, role="hit", anchor="start", max_dur=0.5, fade_out=0.2)
groan(b(1, 0.0), 1, -9, 1.2)
for k, t in enumerate((0.0, 0.05, 0.11)): cue(w(3, 2, t), "stomp_%d" % k, -7 - 2 * k, role="hit", anchor="start", max_dur=0.5, fade_out=0.2)
groan(w(4, 1, 0.1), 0, -10, 0.6, 1400)
# 5-11 the doctor, the mailman, the drop
cue(b(5, 0.02), "door_close_1", -11, role="hit", anchor="start"); cue(b(5, 1.5), "cloth_2", -11, anchor="start")
for bi, wi in ((7, 4), (7, 6)): cue(w(bi, wi), "metal_2", -8, role="hit", anchor="start", max_dur=0.6, fade_out=0.25); groan(w(bi, wi, 0.05), wi, -8, 0.8)
cue(b(8, 0.2), "cloth_1", -9, anchor="start"); cue(b(8, 0.4), "metal_0", -17, anchor="start", max_dur=0.4, fade_out=0.2)
cue(w(9, 1, 0.3), "ui_drop_1", -8, anchor="start"); groan(b(9, 0.0), 1, -13, 0.7)
cue(b(10, 0.1), "heartbeat", -4, anchor="start", max_dur=1.05, fade_out=0.12); cue(w(10, 4, 0.02), "gasp", -5, anchor="start", max_dur=0.6, fade_out=0.15)
cue(b(11, 0.3), "metal_3", -17, anchor="start", max_dur=0.5, fade_out=0.25)
# 13-16 all of her
cue(b(13, 0.35), "hit_soft_light_2", -9, role="hit", anchor="start"); groan(b(13, 0.7), 2, -18, 0.6, 1500)
cue(b(14, 0.35), "cloth_4", -13, anchor="start"); cue(w(15, 2, 0.12), "heartbeat", -4, anchor="start", max_dur=1.0, fade_out=0.15); boom(b(16, -0.02), -9)
# 17-23 the photo
cue(w(17, 2), "cloth_0", -11, anchor="start"); boom(b(18, 0.0), -7); cue(b(19, 0.0), "whoosh_2", -15, role="whoosh", anchor="start"); boom(b(20, 0.05), -10, 0.8)
cue(w(21, 3), "cloth_3", -9, anchor="start"); cue(b(22, 0.0), "whoosh_1", -16, role="whoosh", anchor="start"); cue(w(22, 4, 0.05), "hit_soft_light_3", -5, role="hit", anchor="start"); cue(w(22, 4, 0.1), "gasp", -9, anchor="start", max_dur=0.5, fade_out=0.15)
cue(b(23, 0.05), "heartbeat", -4, anchor="start", max_dur=1.6, fade_out=0.2); groan(b(23, 0.8), 3, -19, 0.9, 1500)
# 24-27 locked in
cue(w(24, 2, 0.02), "metal_heavy_1", -1, role="hit", anchor="start", max_dur=0.9, fade_out=0.35); cue(w(24, 2, 0.02), "door_bang", -4, role="hit", anchor="start", max_dur=0.6, fade_out=0.25)
cue(b(24, 0.55), "fire_alarm", -22, role="ambience", anchor="start", max_dur=1.5, fade_out=0.7)
cue(w(25, 3), "metal_heavy_3", -12, role="hit", anchor="start", max_dur=0.45, fade_out=0.2); cue(w(25, 4, 0.0), "door_close_2", -4, role="hit", anchor="start"); cue(w(25, 4, 0.0), "hit_soft_3", -5, role="hit", anchor="start")
for k, wi in enumerate((1, 4, 6)): glass(w(26, wi), k, 0); cue(w(26, wi), "hit_soft_%d" % (k + 1), -3, role="hit", anchor="start")
cue(b(27, 0.55), "cloth_5", -11, anchor="start")
# 28-35 the knocks
for k, t in enumerate((w(29, 0, 0.02), w(29, 1), w(29, 1, 0.36))): knock(t, k, (-3, -4, -9)[k], pitch=-2)
groan(b(30, 0.45), 1, -14, 0.5, 1300)
cue(w(31, 3, 0.12), "hit_soft_light_1", -8, role="hit", anchor="start")
for k, t in enumerate((w(32, 2), w(32, 2, 0.42))): glass(t, k, -1)
for k, t in enumerate((w(33, 0, 0.04), w(33, 1), w(33, 1, 0.36))): glass(t, k + 1, (-2, -4, -8)[k])
for t in (b(34, 0.05), w(34, 2)):
    for k, d in enumerate((0, 0.03, 0.06)): knock(t + d, k, -5, pitch=-3 - k)
    cue(t, "door_bang", -8, role="hit", anchor="start", max_dur=0.5, fade_out=0.2)
for t, g in ((b(35, 0.05), 0), (w(35, 2), -8)):
    cue(t, "stomp_0", -4 + g, role="hit", anchor="start", max_dur=0.6, fade_out=0.3); knock(t + 0.02, 2, -10 + g, pitch=-4); cue(t + 0.04, "door_bang", -6 + g, role="hit", anchor="start", max_dur=0.5, fade_out=0.2)
# 36-39 it all comes down
cue(w(36, 1, -0.05), "rumble_2", -5, role="hit", anchor="start", max_dur=2.4, fade_out=0.5); boom(w(36, 1), -4); boom(w(36, 2, 0.2), -4)
cue(b(37, 0.35), "metal_heavy_4", -3, role="hit", anchor="start", max_dur=0.8, fade_out=0.3); cue(b(37, 0.02), "wood_break", -10, role="hit", anchor="start", max_dur=0.6, fade_out=0.25)
cue(w(38, 4, 0.05), "metal_heavy_0", 0, role="hit", anchor="start", max_dur=1.0, fade_out=0.4); cue(w(38, 4, 0.05), "door_bang", -1, role="hit", anchor="start"); cue(w(38, 4, 0.09), "glass_break", -5, role="hit", anchor="start", max_dur=0.9, fade_out=0.4); groan(w(38, 4, 0.15), 0, -9, 1.2)
cue(b(39, 0.15), "glass_break", 1, role="hit", anchor="start", max_dur=1.2, fade_out=0.45); cue(w(39, 1), "cloth_3", -4, anchor="start")
cue(b(40, 0.02), "whoosh_0", -13, role="whoosh", anchor="start"); groan(b(40, 0.1), 2, -13, 1.3, 2600); groan(b(41, 0.3), 3, -17, 0.9, 1800)
# 42-49 the bite
cue(w(42, 3), "hit_soft_2", 1, role="hit", anchor="start"); cue(w(42, 3), "cloth_4", -2, anchor="start"); cue(w(42, 3, 0.06), "gasp", -6, anchor="start", max_dur=0.6, fade_out=0.15)
cue(b(43, 0.05), "heartbeat", -6, anchor="start", max_dur=1.1, fade_out=0.15)
cue(w(44, 2, 0.12), "ui_glitch_1", -19, anchor="start", max_dur=0.25, fade_out=0.1); cue(w(44, 3, 0.04), "creature_click", -18, anchor="start", max_dur=0.6, fade_out=0.2); groan(w(44, 3, 0.4), 1, -5, 0.75)
cue(b(45, 0.4), "cloth_1", -9, anchor="start"); boom(b(46, 0.0), -8)
cue(b(47, 0.0), "heartbeat", -4, anchor="start", max_dur=1.45, fade_out=0.15); cue(b(49, 0.05), "heartbeat", 0, anchor="start", max_dur=1.25, fade_out=0.1)
cue(b(49, 1.36), "deep_boom", -3, role="hit", anchor="start", max_dur=0.9, fade_out=0.4)
for k, t in enumerate((2.33, 2.93, 3.53)): knock(b(49, t), k + 1, 0, pitch=-2); cue(b(49, t), "door_bang", -9, role="hit", anchor="start", max_dur=0.45, fade_out=0.15)

eng = CLIP + 'sfx_engine.json'
try:
    for ev in json.load(open(eng)):
        if str(ev[1]).startswith('step_'):
            f = sorted(glob.glob(SFX + ev[1] + '_[0-9]*.wav'))
            C.append({"t": round(ev[0], 3), "label": ev[1], "file": f[int(ev[0] * 1000 + 7) % len(f)], "role": "foley",
                      "gain_db": -27 if ev[0] < 53.3 else -21, "anchor": "start"})
except FileNotFoundError:
    pass
for c in C:
    if c["role"] == "hit": c["highpass"] = max(c.get("highpass", 0), 150)
C.sort(key=lambda c: c["t"])
out = {"video": sys.argv[1], "keep_audio": "yes", "cues": C}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(len(C), "cues")
