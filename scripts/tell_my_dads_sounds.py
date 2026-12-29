"""tell_my_dads cue sheet for real-sfx mix.py. Times come from the voice's word timings."""
import json, sys, glob
CLIP = '/home/user/town-story-engine/bounce/clips/tell_my_dads/'
SFX = '/home/user/town-story-engine/assets/sfx/'
P = json.load(open(CLIP + 'plan.json')); T = json.load(open(CLIP + 'timings.json'))
times = T['times']; starts = []; k = 0
for b in P['beats']:
    n = len(b['text'].split()); starts.append(times[k][0] if n else None); k += n
starts[0] = 0.0
starts[-1] = 73.972
def w(bi, wi=0, off=0.0):
    i = sum(len(b['text'].split()) for b in P['beats'][:bi]) + wi
    return round(times[i][0] + off, 3)
def b(bi, off=0.0): return round(starts[bi] + off, 3)
C = []
def cue(t, name, gain_db=0.0, role="foley", **kw):
    d = {"t": t, "label": name, "file": SFX + name + ".wav", "role": role, "gain_db": gain_db}
    d.update(kw); C.append(d)

def boom(t, g=-6, d=0.9): cue(t, "deep_boom", g, role="hit", anchor="start", max_dur=d, fade_out=0.45)
def pop(t, k=0, g=-8, **kw): cue(t, "ui_pop_%d" % (k % 6), g, role="pop", anchor="start", **kw)
def hit(t, n, g=-4, **kw): cue(t, n, g, role="hit", anchor="start", **kw)
def cl(t, k=0, g=-10, **kw): cue(t, "cloth_%d" % (k % 6), g, anchor="start", **kw)
def amb(t, n, g, d): cue(t, n, g, role="ambience", anchor="start", max_dur=d, fade_in=0.05, fade_out=0.25)
# 0-3 parade, the kiss, the wedding
for k in range(4): cl(b(0, 0.02 + 0.3 * k), k, -9)
pop(b(0, 0.02), 0, -5); cue(b(0, 0.05), "whoosh_0", -8, role="whoosh", anchor="start")
cl(w(1, 4, -0.2), 2, -12); pop(w(1, 5), 3, -5, pitch=-3); boom(b(2, 0.0), -7, 0.7)
pop(b(3, 0.05), 1, -8); cl(w(3, 3), 3, -10); pop(w(3, 4), 4, -8)
# 4-6 statue, pigeons, grandma
hit(w(4, 8), "metal_3", -14, max_dur=0.5, fade_out=0.2)
for k, t in enumerate((b(5, 0.02), w(5, 3))): cue(t, "bird_%d" % k, -8, anchor="start", max_dur=0.7, fade_out=0.2)
for wi in (1, 2): hit(w(5, wi), "hit_soft_light_%d" % wi, -10)
cl(b(6, 0.15), 1, -13); boom(w(6, 6), -10, 0.6)
# 7-8 the kick
cue(w(8, 3, -0.1), "whoosh_1", -5, role="whoosh", anchor="start"); hit(w(8, 3, 0.04), "punch_epic_1", 1); hit(w(8, 3, 0.05), "punch_2", -1); hit(w(8, 3, 0.36), "bodyfall_1", -7)
# 10-14 dads, forty-six, chad
cl(w(10, 3), 4, -9); cue(b(11, 0.0), "whoosh_2", -9, role="whoosh", anchor="start")
for k in range(5): hit(b(11, 0.05 + 0.08 * k), "stomp_%d" % (k % 4), -13, max_dur=0.4, fade_out=0.15)
hit(b(12, 0.3), "plate_1", -16, max_dur=0.4, fade_out=0.15)
cue(b(13, 0.0), "whoosh_0", -13, role="whoosh", anchor="start"); cl(w(13, 3, -0.05), 2, -8)
for k, t in enumerate((0.45, 0.65, 0.8, 1.1)): hit(b(14, t), "stomp_%d" % k, -14, max_dur=0.35, fade_out=0.15)
# 15-18 zoe, the coffee
pop(w(15, 3), 2, -9)
hit(w(16, 1), "hit_soft_3", -5); cue(w(16, 1, 0.05), "whoosh_1", -8, role="whoosh", anchor="start"); hit(w(16, 1, 0.12), "plate_3", -6, max_dur=0.6, fade_out=0.2)
hit(w(16, 4, 0.06), "hit_soft_4", 0); cl(w(16, 4, 0.06), 5, -1); pop(w(16, 4, 0.1), 1, -6, pitch=-5)
boom(w(17, 4), -8, 0.7); pop(w(18, 1), 4, -9)
# 19-22 hiding it, the gym
for k in (0, 1): cue(w(19, 2, 0.04 * k), "whoosh_%d" % k, -8, role="whoosh", anchor="start")
cl(w(20, 3), 1, -9); hit(w(20, 3, 0.05), "hit_soft_light_2", -12)
hit(b(22, 0.3), "metal_1", -9, max_dur=0.5, fade_out=0.2); hit(w(22, 5), "metal_heavy_0", 0, max_dur=1.0, fade_out=0.4); hit(w(22, 5, 0.05), "bodyfall_3", -2); hit(w(22, 5, 0.28), "metal_heavy_2", -18, max_dur=0.6, fade_out=0.3)
# 23-24 the cake
hit(w(23, 2), "hit_soft_2", -8); cl(w(23, 6), 3, -9)
cue(w(24, 1, -0.02), "whoosh_2", -9, role="whoosh", anchor="start"); hit(w(24, 1, 0.26), "hit_soft_1", 1); hit(w(24, 1, 0.27), "plate_4", -2, max_dur=0.8, fade_out=0.3); cl(w(24, 1, 0.28), 5, -2)
# 25-31 the mob, straight, silence
for k in range(7): hit(b(25, 0.05 + 0.33 * k), "stomp_%d" % (k % 4), -9 + 0.5 * k, max_dur=0.45, fade_out=0.2)
for k, t in enumerate((b(26, 0.0), w(26, 1))): cue(t, "whoosh_%d" % k, -7, role="whoosh", anchor="start", pitch=-4)
boom(w(26, 1), -5); cue(b(27, 0.05), "heartbeat", -4, anchor="start", max_dur=1.0, fade_out=0.15)
for k in (28, 29): cue(b(k, -0.05), "whoosh_%d" % (k % 3), -13, role="whoosh", anchor="start")
boom(w(30, 1), -4, 0.8)
# 32-37 chad faints, nine pairs
hit(w(32, 1, 0.22), "bodyfall_0", -7); hit(w(32, 1, 0.24), "punch_light_0", -20, max_dur=0.4, fade_out=0.2)
cl(w(35, 1), 0, -9); cue(b(36, 0.0), "whoosh_1", -11, role="whoosh", anchor="start")
for k in range(3): cl(w(37, 2, 0.12 * k), k + 1, -5)
hit(w(37, 2), "wood_knock_1", -8)
# 38-43 party, cake, hug, fire
for k in range(3): pop(w(38, 5, 0.09 * k), k + 1, -4)
cl(w(38, 5), 2, -8); hit(w(39, 4), "hit_soft_3", -7); hit(w(39, 4, 0.02), "plate_0", -13, max_dur=0.4, fade_out=0.15)
cue(b(40, 0.0), "whoosh_0", -11, role="whoosh", anchor="start"); hit(w(40, 6), "punch_light_1", -7)
cl(w(41, 1), 4, -5); hit(w(41, 1, 0.1), "hit_soft_light_3", -8)
for k, t in enumerate((w(43, 1), w(43, 1, 0.35), w(43, 4))): cue(t, "whoosh_%d" % k, -4, role="whoosh", anchor="start", pitch=-5)
# 44-49 zoe's town, chad is back
for k in range(3): hit(w(45, 5, 0.03 * k), "stomp_%d" % k, -8, max_dur=0.45, fade_out=0.2)
pop(w(46, 1), 0, -9); cue(w(47, 1, -0.12), "whoosh_2", -4, role="whoosh", anchor="start"); cl(w(47, 1), 3, -4); hit(w(47, 2), "hit_soft_light_1", -9, max_dur=0.4, fade_out=0.2)
pop(b(49, 0.08), 5, -4, pitch=-2)

eng = CLIP + 'sfx_engine.json'
try:
    for ev in json.load(open(eng)):
        if str(ev[1]).startswith('step_'):
            f = sorted(glob.glob(SFX + ev[1] + '_[0-9]*.wav'))
            C.append({"t": round(ev[0], 3), "label": ev[1], "file": f[int(ev[0] * 1000 + 7) % len(f)], "role": "foley",
                      "gain_db": -24, "anchor": "start"})
except FileNotFoundError:
    pass
for c in C:
    if c["role"] == "hit": c["highpass"] = max(c.get("highpass", 0), 150)
C.sort(key=lambda c: c["t"])
out = {"video": sys.argv[1], "keep_audio": "yes", "cues": C}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(len(C), "cues")
