"""curly_fries cue sheet for real-sfx mix.py. Times come from the voice's word timings."""
import json, sys, glob
CLIP = '/home/user/town-story-engine/bounce/clips/curly_fries/'
SFX = '/home/user/town-story-engine/assets/sfx/'
P = json.load(open(CLIP + 'plan.json')); T = json.load(open(CLIP + 'timings.json'))
times = T['times']; starts = []; k = 0
for b in P['beats']:
    n = len(b['text'].split()); starts.append(times[k][0] if n else None); k += n
starts[0] = 0.0
starts[-1] = 77.005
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
def step(t, k=0, g=-13): hit(t, "stomp_%d" % (k % 4), g, max_dur=0.4, fade_out=0.15)
def sw(t, k=0, g=-9, **kw): cue(t, "whoosh_%d" % (k % 3), g, role="whoosh", anchor="start", **kw)
# 0-5 the town: marching, sign, ruler, bananas, the felony
sw(b(0, 0.02), 0, -6)
for k in range(7): step(b(0, 0.05 + 0.3 * k), k, -10)
for k in range(3): pop(w(1, 2, 0.07 * k), k, -6)
cl(w(2, 3), 1, -7); hit(w(2, 3, 0.02), "hit_soft_light_1", -10); step(w(2, 3, 0.3), 2)
hit(w(3, 3), "wood_knock_1", -9); pop(w(4, 3), 2, -7); cl(w(4, 1), 2, -11)
hit(b(5, 0.02), "wood_knock_2", -9); boom(w(5, 4), -8, 0.6); cl(w(5, 4), 4, -8)
# 6-10 umbrella, moving, sunset, the punch, the wife
cl(b(6, 0.05), 5, -5); boom(w(6, 3), -10, 0.5); hit(b(7, 0.05), "hit_soft_2", -9); cl(w(8, 5), 3, -11)
sw(w(9, 5, -0.08), 1, -8); hit(w(9, 5, 0.02), "punch_light_1", -7)
cl(w(10, 3), 1, -6); sw(w(10, 8), 2, -6); cl(w(10, 8, 0.04), 4, -6); boom(w(10, 9), -8, 0.6)
# 11-22 dates, poster, texts
cl(w(11, 1), 2, -11); sw(b(13, 0.0), 0, -9)
for k in range(4): hit(b(13, 0.1 + 0.19 * k), "hit_soft_light_%d" % (k % 4), -13)
pop(w(15, 0), 4, -8); pop(w(17, 2), 1, -6, pitch=-4)
sw(w(19, 6, -0.05), 1, -8); pop(w(19, 3), 0, -8); cl(b(20, 0.1), 5, -8); hit(b(20, 0.14), "hit_soft_light_2", -13)
cl(b(21, 0.1), 1, -12); pop(w(21, 3), 2, -5); pop(b(22, 0.05), 3, -5); pop(w(22, 3), 1, -6)
# 23-30 Chad
sw(b(23, 0.0), 2, -7); pop(w(23, 1), 5, -7)
hit(w(24, 2, 0.07), "wood_knock_0", -8); hit(w(24, 2, 0.08), "punch_2", -13); hit(w(24, 2, 0.45), "bodyfall_1", -21)
pop(w(25, 1), 4, -9); pop(w(26, 3), 0, -7); pop(w(26, 4), 2, -7)
hit(w(27, 1, 0.38), "hit_soft_3", -4); hit(w(27, 1, 0.4), "plate_1", -12, max_dur=0.5, fade_out=0.2)
sw(w(28, 2, 0.02), 0, -9); hit(w(28, 2, 0.28), "bodyfall_3", -6); hit(w(28, 2, 0.28), "hit_soft_4", -6)
cl(w(29, 5), 3, -5); hit(w(29, 5, 0.05), "hit_soft_light_0", -10)
hit(b(30, 0.05), "metal_1", -14, max_dur=0.35, fade_out=0.15)
for k in range(3): hit(b(30, 0.4 + 0.28 * k), "wood_knock_3", -24, max_dur=0.15, fade_out=0.05)
# 32-40 cops, the talk, silence
pop(b(32, 0.05), 1, -9); cue(b(33, 0.0), "bus_pass", -6, anchor="start", max_dur=1.2, fade_in=0.05, fade_out=0.35)
cue(w(33, 2, -0.1), "ui_scratch_1", -11, anchor="start", max_dur=0.4, fade_out=0.15); hit(w(33, 2, 0.12), "door_close_1", -8)
boom(b(34, 0.0), -9, 0.6); cl(w(35, 2), 0, -11)
for k in (36, 37): sw(b(k, -0.05), k, -13)
boom(w(38, 1), -4, 0.8); cue(b(39, 0.02), "amb_street", -10, role="ambience", anchor="start", max_dur=0.95, fade_in=0.1, fade_out=0.2)
for k in range(3): cl(b(39, 0.1 + 0.25 * k), k, -19)
sw(b(40, -0.05), 1, -19)
# 41-48 hugs
pop(w(42, 7, 0.3), 3, -8); cl(w(43, 2), 4, -5); hit(w(43, 2, 0.06), "hit_soft_light_3", -8)
cl(w(47, 3), 2, -5); hit(w(47, 3, 0.06), "hit_soft_light_1", -8)
for k in range(3): cl(w(48, 5, 0.12 * k), k + 3, -7)
# 49-52 the hat, the fry, the feast
sw(w(49, 3, -0.05), 2, -8); cl(w(49, 4), 1, -5); pop(w(50, 3), 0, -5); pop(w(50, 4), 2, -5)
sw(w(51, 2, -0.05), 0, -8)
for k in range(5): pop(b(52, 0.04 + 0.11 * k), k, -4)
for k in range(3): step(b(52, 0.35 + 0.22 * k), k, -11)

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
