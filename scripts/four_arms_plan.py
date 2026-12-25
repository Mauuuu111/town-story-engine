"""four_arms plan.json generator (screen-left = +x when the camera is on +y)."""
import json, os, shutil
CLIP = '/home/user/town-story-engine/bounce/clips/four_arms/'
if not os.path.exists(CLIP + 'plan_orig.json'): shutil.copy(CLIP + 'plan.json', CLIP + 'plan_orig.json')
P = json.load(open(CLIP + 'plan_orig.json'))
text = ' '.join(b['text'] for b in P['beats'] if b['text'].strip())
P['cast'] = {"kai": "kai", "nora": "nora", "mom": "rosa", "teacher": "teacher", "pizza": "pizza_guy", "ben": "ben", "dex": "dex",
             "zoe": "zoe", "theo": "theo", "jax": "jax", "prin": "principal", "lunch": "lunchlady", "milo": "milo", "tess": "tess"}
P['four_arms'] = ["kai"]; P["no_holes"] = True
SH, CL, BR, KI, DR, FH = "school_hall", "classroom", "bedroom", "kitchen", "driveway", "front_hall"
B = []
def cam(at, frm, to, fov=42, move="push", amount=0.15, **k): return dict({"at": at, "cam": {"from": frm, "to": to, "fov": fov}, "move": move, "amount": amount}, **k)
def face(w, f, at=0.0): return {"who": w, "do": "face", "face": f, "at": at}
def pose(w, p, at=0.0, f=None, **k): return dict({"who": w, "do": "pose", "pose": p, "at": at, "keep": True}, **(dict(face=f) if f else {}), **k)
def go(w, verb, x, y, at=0.0, **k): return dict({"who": w, "do": verb, "to": [x, y], "at": at}, **k)
def look(w, at, turn=0, nod=0): return {"who": w, "do": "look", "turn": turn, "nod": nod, "at": at}
def low(w, at=0.0, **k): return dict({"who": w, "do": "arms4", "at": at}, **k)
def wag(w, t0, t1, a, b, per=0.24):
    out, t, k = [], t0, 0
    while t < t1:
        out.append(low(w, round(t, 3), pose=a if k % 2 == 0 else b, dur=per)); t += per; k += 1
    return out
def add(t, **k):
    b = dict(set=SH, look="hall", place={}, do=[], life=[0, 0]); b.update(k); b["text"] = t; B.append(b)
def L(x, y, z, e, c="#ffffff", r=1.2, keys=None): return dict({"pos": [x, y, z], "color": c, "energy": float(e), "radius": r}, **({"keys": keys} if keys else {}))
HD = "hall_dread"
NIGHT = [{"prop": "room_door", "name": "room door", "pos": [0.0, -9.45, 0.0]}, {"name": "pane", "pos": [7.0, -9.5, 3.4], "size": [4.9, 0.12, 4.4], "color": "#0b1526"}]
# ---- 0-1 hook
HK = {"nora": [0, 0.6, 0], "ben": [3.7, -2.4, 6], "jax": [-3.7, -2.4, -6]}
do = []
for i, w in enumerate(HK):
    do += [face(w, "joy"), pose(w, {"arms.raise": 128}, -0.6), low(w, -0.5, pose=[0, 78, 0, 78], dur=0.05), {"who": w, "do": "backwards", "dist": -5.4 if w == "nora" else -3.4, "dur": 1.0, "at": 0.0}]
    do += [pose(w, {"arms.raise": (142, 112)[j % 2]}, round(0.05 + 0.26 * j + 0.05 * i, 2)) for j in range(11)]
    do += [low(w, round(0.05 + 0.26 * j + 0.05 * i, 2), pose=[0, (56, 88)[j % 2], 0, (56, 88)[j % 2]], dur=0.24) for j in range(11)]
add("In this town, everybody has four arms.", place={k: [v[0], v[1] - (5.4 if k == "nora" else 3.4), v[2]] for k, v in HK.items()}, do=do, contacts=[["nora", "ben", -0.5, "end"], ["nora", "jax", -0.5, "end"], ["ben", "jax", -0.5, "end"]],
    shots=[cam(0.0, [0.4, 17.0, 5.0], [0, -1, 4.2], 50, "push", 0.12), cam("w5", [0.3, 11.0, 4.0], [0, 0.6, 4.3], 52, "push", 0.12)])
add("Except me.", place={"kai": [0, 0, 0]}, do=[face("kai", "sad"), pose("kai", {"arms.swing": 48, "arms.raise": 6}, "w1"), look("kai", "w1", 14, 14), look("kai", "w1+0.45", 0, -4)], shots=[cam(0.0, [0.4, 9.0, 4.6], [0, 0, 3.7], 42, "push", 0.35)])
# ---- 2-5 examples
DESK = [{"name": "desk", "pos": [0, -2.6, 2.35], "size": [5.4, 2.0, 0.3], "color": "#a0673a"}, {"name": "front", "pos": [0, -1.75, 0.0], "size": [5.2, 0.25, 2.4], "color": "#8a5530"}, {"name": "paper", "pos": [0.9, -2.5, 2.65], "size": [1.1, 1.3, 0.05], "color": "#ffffff"}, {"name": "paper", "pos": [-0.9, -2.5, 2.65], "size": [1.1, 1.3, 0.05], "color": "#ffffff"}]
scr = []
for j in range(12): scr.append(pose("teacher", {"arms.swing": (54 + 7 * (j % 2), 61 - 7 * (j % 2)), "arms.twist": (4 - 8 * (j % 2), -4 + 8 * (j % 2))}, round(0.12 * j, 2)))
add("My teacher writes with two hands,", set=CL, props=DESK, place={"teacher": [0, -4.6, 0]}, do=[face("teacher", "smug"), pose("teacher", {"arms.swing": 58, "torso.pitch": 6}, -0.5)] + scr + [low("teacher", reach=[[-2.3, 1.2, -0.25], [2.3, 1.2, -0.25]], items={"UL": "pencil", "UR": "pencil"}), look("teacher", 0.1, 0, 14), look("teacher", "w5", 18, 4)],
    shots=[cam(0.0, [0.4, 8.4, 5.9], [0, -4, 3.6], 46, "push", 0.25)])
add("and steals phones with the other two.", set=CL, props=DESK, place={"teacher": [0, -4.6, 0], "dex": [3.7, -5.4, -20], "ben": [-3.7, -5.4, 20]}, contacts=[["teacher", "dex", -0.5, "end"], ["teacher", "ben", -0.5, "end"]], not_shown={"phones": "in the teacher's two lower hands"},
    do=[face("teacher", "evil"), pose("teacher", {"arms.swing": 58, "torso.pitch": 6}, -0.5), low("teacher", reach=[[-2.2, 0.9, 0.0], [2.2, 0.9, 0.0]], items={"UL": "pencil", "UR": "pencil", "Left Arm": "phone", "Right Arm": "phone"}), low("teacher", "w1", reach=[[-2.3, 0.9, 2.4], [2.3, 0.9, 2.4]], dur=0.22),
        face("dex", "happy"), face("ben", "happy"), {"who": "dex", "do": "shock", "at": "w1+0.1"}, {"who": "ben", "do": "shock", "at": "w1+0.15"}, face("dex", "shock", "w1"), face("ben", "shock", "w1"), look("teacher", "w3", 20, 0), look("teacher", "w5", -20, 0)],
    shots=[cam(0.0, [0.3, 11.4, 5.8], [0, -4.4, 4.0], 52, "push", 0.2)])
PZ = {k: "pizza_pan" for k in ("UL", "UR", "Left Arm", "Right Arm")}
bob = []
for j in range(11): bob.append(pose("pizza", {"torso.roll": 5 * (-1) ** j, "head.tilt": -6 * (-1) ** j}, round(0.05 + 0.24 * j, 2)))
add("The pizza guy carries four pizzas at once.", set=DR, look="day", place={"pizza": [0, 0, 0]}, not_shown={"pizza": "four of them, one in every hand", "pizzas": "four of them, one in every hand"},
    do=[face("pizza", "grin"), pose("pizza", {"arms.swing": 88, "arms.twist": -42}, -0.5), low("pizza", pose=[88, 0, 88, 0], items=PZ), look("pizza", "w4", 20, 0), look("pizza", "w6", -20, 0)],
    shots=[cam(0.0, [0.6, 17.5, 7.4], [0, 0, 3.5], 47, "push", 0.03)])
STOVE = [{"prop": "stove", "name": "stove", "pos": [1.7, 0.9, 0.0]}]
stir = [pose("mom", {"rarm.swing": 62 + 8 * (j % 2), "rarm.twist": 12 - 24 * (j % 2)}, round(0.2 * j, 2)) for j in range(14)]
add("My mom cooks dinner and hugs me at the same time.", set=KI, look="room", props=STOVE, place={"mom": [1.5, -1.5, 0], "kai": [-2.1, -1.1, 0]}, contacts=[["mom", "kai", -0.5, "end"]],
    do=[face("mom", "happy"), face("kai", "happy"), pose("mom", {"larm.swing": 60, "rarm.swing": 62}, -0.5)] + stir + [low("mom", reach=[[-1.6, 0.9, -0.6], [1.3, 1.3, -0.1]], items={"UR": "ladle", "Right Arm": "mug"}), low("mom", "w5+0.05", reach=[[-3.1, 1.05, -0.05], [1.3, 1.3, -0.1]], dur=0.25), face("kai", "joy", "w5"), look("mom", "w5", 24, 0), look("kai", "w5", -22, 0), pose("kai", {"torso.roll": 6}, "w5+0.1")],
    shots=[cam(0.0, [-0.3, 12.4, 5.4], [-0.4, -1, 3.5], 52, "push", 0.12)])
# ---- 6-8 the rule
add("But there's one rule.", place={"kai": [0, 0, 0]}, do=[face("kai", "worried"), pose("kai", {"rarm.swing": 150, "rarm.raise": 10}, "w3"), look("kai", 0.0, 0, 0)], shots=[cam(0.0, [-0.4, 9.6, 4.4], [0, 0, 4.4], 48, "push", 0.35)])
W7 = {"prin": 3.3, "nora": 0.0, "zoe": -3.3}
do = []
for i, w in enumerate(W7):
    do += [face(w, "worried"), pose(w, {"arms.raise": 24}, -0.5), look(w, 0.1 * i, 26 * (-1) ** i, 0), look(w, "w4+%.2f" % (0.06 * i), -26 * (-1) ** i, 0), {"who": w, "do": "backwards", "dist": 1.1, "dur": 0.45, "at": "w4+0.1"}, face(w, "terror", "w5")] + wag(w, 0.3 + 0.05 * i, 1.7, [64, -16, 64, 16], [64, 16, 64, -16])
add("Never look at anybody's back.", place={w: [x, -3.4, 0] for w, x in W7.items()}, do=do, contacts=[["prin", "nora", -0.5, "end"], ["nora", "zoe", -0.5, "end"]], shots=[cam(0.0, [0.6, 13.0, 5.0], [0, -3.6, 3.6], 50, "push", 0.12)])
K8 = {"jax": [2.6, 0.4], "zoe": [-2.6, 0.8], "ben": [0.0, -3.0]}
add("That's why everyone leaves the room backwards.", set=CL, not_shown={"room": "they back out of the classroom"}, place={w: [x, y, 0] for w, (x, y) in K8.items()}, contacts=[["jax", "ben", -0.5, "end"], ["zoe", "ben", -0.5, "end"]],
    do=sum([[face(w, "sus" if i else "worried"), {"who": w, "do": "backwards", "dist": 6.0, "dur": 2.3, "at": 0.05 * i}, look(w, 0.5 + 0.2 * i, 24 * (-1) ** i, 0), look(w, 1.4 + 0.2 * i, -24 * (-1) ** i, 0)] for i, w in enumerate(K8)], []),
    shots=[cam(0.0, [0.4, 13.0, 6.0], [0, -3, 3.0], 48, "push", 0.12)])
# ---- 9-10 ten
add("You get your new arms the night you turn ten.", set=BR, look="undead_in", props=NIGHT, lights=[L(1, 6, 8, 330, "#ffd9b0")], place={"theo": [0.6, -1.0, 0]}, signs=[{"text": "10", "pos": [0.6, -2.6, 8.0], "show": "w9", "color": "#facc15", "size": 1.5}],
    do=[face("theo", "neutral"), low("theo", show=False), pose("theo", {"arms.swing": (30, 30)}, 0.1), look("theo", 0.1, 0, 20), low("theo", "w4", show=True, pose=[0, 6, 0, 6], dur=0.02), low("theo", "w4+0.03", pose=[0, 104, 0, 104], dur=0.2), pose("theo", {"arms.raise": 145, "arms.swing": 0}, "w4"), face("theo", "shock", "w4"), look("theo", "w4", 0, -8), face("theo", "joy", "w9")]
       + [low("theo", "w7+%.2f" % (0.22 * j), pose=[0, (70, 106)[j % 2], 0, (106, 70)[j % 2]], dur=0.22) for j in range(5)],
    fx=[{"kind": "sparkle", "at": "w4", "pos": [0.6, 0.2, 3.2], "n": 9, "area": 2.0}], shots=[cam(0.0, [1.0, 11.5, 5.0], [0.5, -1, 4.5], 52, "push", 0.25)])
add("I turn ten tonight.", place={"kai": [0, 0, 0]}, do=[face("kai", "happy"), look("kai", "w3", 0, 6), face("kai", "worried", "w4")], signs=[{"text": "TONIGHT", "pos": [0.0, -1.8, 6.5], "show": "w3", "color": "#ff4a4a", "size": 0.75}], shots=[cam(0.0, [0.5, 9.4, 4.6], [0, 0, 4.4], 42, "push", 0.35)])
# ---- 11-16 Nora
TWO = {"nora": [-2.1, 0, -8], "kai": [2.7, 0, 8]}
add("My best friend Nora got hers yesterday.", place=TWO, contacts=[["nora", "kai", -0.5, "end"]], do=[face("nora", "sad"), face("kai", "happy"), look("kai", 0.1, 26, 0), pose("nora", {"arms.raise": 12}, -0.5), low("nora", "w4", pose=[0, 60, 0, 60])] + wag("nora", 1.1, 2.1, [0, 74, 0, 40], [0, 40, 0, 74]) + [look("nora", "w6", 0, 16)], shots=[cam(0.0, [0.2, 13.4, 4.8], [0.1, 0, 3.6], 50, "push", 0.12)])
add("Today she whispered,", look=HD, place={"nora": [-1.7, 0.2, -24], "kai": [2.3, 0, 18]}, contacts=[["nora", "kai", -0.5, "end"]], do=[face("nora", "worried"), face("kai", "neutral"), pose("nora", {"torso.roll": 10}, "w1"), look("nora", 0.1, -26, 0), look("kai", 0.1, 22, 0), face("kai", "worried", "w3")], shots=[cam(0.0, [0.0, 10.6, 4.8], [0.2, 0, 3.9], 46, "push", 0.15)])
add('"Don\'t turn ten."', look=HD, place={"nora": [0, 0, 0]}, do=[face("nora", "terror"), look("nora", 0.0, 10, 0), look("nora", "w2", -4, -4), pose("nora", {"torso.pitch": 8, "arms.raise": 14}, "w1")], shots=[cam(0.0, [0.5, 7.4, 4.6], [0, 0, 4.2], 40, "push", 0.45)])
MOUTH = [[-0.17, 1.0, 1.22], [0.17, 1.25, 1.13]]
MOMM = [[-0.30, 1.0, 0.95], [0.30, 1.08, 0.85]]
add("Then her new hands covered her mouth.", look=HD, place={"nora": [0, 0, 0]}, do=[face("nora", "worried"), pose("nora", {"arms.raise": 24}, -0.5), low("nora", "w3", pose=[70, 10, 70, 10], dur=0.3), low("nora", "w5-0.08", reach=MOUTH, dur=0.12), face("nora", "terror", "w5"), pose("nora", {"torso.pitch": -3}, "w5")], quake=[["w5", "w5+0.15", 0.05]], shots=[cam(0.0, [0.5, 8.6, 4.7], [0, 0, 3.9], 42, "push", 0.3)])
add("Her eyes were crying.", look=HD, place={"nora": [0, 0, 0]}, do=[face("nora", "terror"), face("nora", "cry", "w2"), pose("nora", {"arms.raise": 24}, -0.5), low("nora", -0.5, reach=MOUTH, dur=0.05), look("nora", "w4", 10, 4)], shots=[cam(0.0, [0.3, 6.0, 4.9], [0, 0, 4.4], 36, "push", 0.35)])
PULL = [pose("nora", {"arms.swing": (118 + 8 * (j % 2), 126 - 8 * (j % 2)), "arms.raise": (18, 18), "torso.roll": 5 * (-1) ** j, "head.turn": 10 * (-1) ** j}, round(0.05 + 0.2 * j, 2)) for j in range(8)]
add("The hands weren't letting go.", look=HD, place={"nora": [0, 0, 0]}, do=[face("nora", "cry"), low("nora", -0.5, reach=MOUTH, dur=0.05)] + PULL, shots=[cam(0.0, [-0.6, 9.4, 4.7], [0, 0, 3.6], 46, "push", 0.3)])
# ---- 17-22 the back
add("So I broke the rule.", look=HD, place={"kai": [0, 0, 0]}, do=[face("kai", "worried"), face("kai", "angry", "w3"), look("kai", 0.0, -14, 4), look("kai", "w3", 0, 0), pose("kai", {"torso.pitch": 8}, "w3")], shots=[cam(0.0, [-0.4, 7.8, 4.4], [0, 0, 4.0], 40, "push", 0.4)])
add("I looked at her back.", look=HD, place={"nora": [-1.3, 1.2, 0], "kai": [5.4, -1.0, 80]}, do=[face("nora", "cry"), low("nora", -0.5, reach=MOUTH, dur=0.05), pose("nora", {"arms.raise": 24}, -0.5), face("kai", "worried"), go("kai", "walk", 2.3, -2.2, 0.0, stop=True), {"who": "kai", "do": "turn", "yaw": 34, "at": "w4"}, face("kai", "terror", "w5")], shots=[cam(0.0, [0.2, 12.8, 5.0], [0.1, -0.4, 3.7], 48, "push", 0.12)])
RL = [L(2.5, 7, 7, 300, "#dfe8ff"), L(-3, 4, 2.0, 120, "#9fc0ff")]
add("They weren't her arms.", look=HD, lights=RL, place={"nora": [0, 0, 180]}, do=[low("nora", -0.5, pose=[2, 14, 2, 14], dur=0.05), low("nora", "w2", drain=True), pose("nora", {"arms.raise": 40}, -0.5)] + [low("nora", "w2+%.2f" % (0.05 + 0.16 * j), pose=[2, (20, 9)[j % 2], 2, (9, 20)[j % 2]], dur=0.14) for j in range(4)], shots=[cam(0.0, [2.6, 9.4, 3.4], [0, 0, 2.9], 42, "push", 0.3)])
add("Something was holding onto her.", look=HD, lights=RL, place={"nora": [0, 0, 180]}, do=[low("nora", -0.5, rider=True, head=[180, 0, 0], drain=True), pose("nora", {"arms.raise": 40}, -0.5)], shots=[cam(0.0, [1.6, 9.6, 4.6], [0, 0, 3.4], 42, "push", 0.4)])
add("And it had a face.", look=HD, lights=RL, place={"nora": [0, 0, 180]}, do=[low("nora", -0.5, rider=True, head=[180, 0, 0], drain=True), low("nora", "w5-0.12", head=[0, 0, 0]), pose("nora", {"arms.raise": 40}, -0.5)], shots=[cam(0.0, [0.7, 7.6, 4.8], [0, 0, 4.2], 40, "push", 0.35)])
add("It smiled at me.", look=HD, lights=RL, place={"nora": [0, 0, 180]}, do=[low("nora", -0.5, rider=True, head=[0, 0, 0], drain=True), low("nora", "w1", head=[0, 22, 0])], shots=[cam(0.0, [-0.1, 5.4, 4.7], [-0.28, 0.8, 4.45], 38, "push", 0.5)])
# ---- 23-24 the hallway
H = {"teacher": [0.0, -0.4], "ben": [2.9, -3.0], "lunch": [-2.9, -3.0], "prin": [5.0, -5.0], "zoe": [-5.0, -5.0]}
ct = [["ben", "lunch", -0.5, "end"], ["prin", "teacher", -0.5, "end"], ["prin", "ben", -0.5, "end"], ["lunch", "zoe", -0.5, "end"], ["teacher", "ben", -0.5, "end"], ["teacher", "lunch", -0.5, "end"], ["teacher", "prin", -0.5, "end"], ["teacher", "zoe", -0.5, "end"]]
add("Then the whole hallway stopped.", look=HD, place={w: [x, max(-6.4, y - 4.5), 0] for w, (x, y) in H.items()}, contacts=ct, do=sum([[face(w, "happy"), go(w, "walk", x, y, 0.0, stop=True), look(w, 0.1, 24 * (-1) ** i, 0), look(w, "w5", 0, 0), face(w, "blank", "w5")] for i, (w, (x, y)) in enumerate(H.items())], []),
    shots=[cam(0.0, [0.4, 16.0, 5.6], [0, -2, 3.6], 50, "push", 0.1)])
add("And every extra hand pointed at me.", look=HD, not_shown={"pointed": "the grey hands all point at the camera"}, lights=[L(0, 9, 8, 500, "#cfe0ff")], place={w: [x, y, 0] for w, (x, y) in H.items()}, contacts=ct,
    do=sum([[face(w, "blank"), pose(w, {"arms.raise": 16}, -0.5), low(w, -0.5, rider=True, drain=True, head=[0, 0, 0]), low(w, "w2+%.2f" % (0.08 * i), head=[0, -10 * (-1) ** i, (-1) ** i]), low(w, "w4+%.2f" % (0.04 * i), pose=[90, 0, 90, 0], dur=0.14), face(w, "terror", "w4")] for i, w in enumerate(H)], []),
    shots=[cam(0.0, [0.4, 15.5, 5.4], [0, -2, 3.8], 50, "push", 0.1), cam("w4", [0.0, 8.6, 3.5], [0, -0.4, 3.9], 58, "push", 0.15)])
# ---- 25-26 home
add("I ran home.", set=DR, look="dusk", place={"kai": [0.8, -9.0, 0]}, do=[face("kai", "scream"), go("kai", "run", 0.2, 9.0, 0.0, stop=False)], shots=[cam(0.0, [0.4, 13.5, 4.0], [0.2, -5, 3.4], 50, "push", 0.05)])
DOOR = [{"prop": "front_door", "name": "door", "pos": [-6.15, -9.0, 0.0]}, {"prop": "door_curtain", "name": "curtain", "pos": [-6.15, -9.0, 0.0]}]
add("I locked every door.", set=FH, look="undead_in", props=DOOR, lights=[L(-4.4, 1.0, 7.4, 420, "#ffd6a8")], place={"kai": [-4.4, -5.4, 0]}, do=[face("kai", "terror"), {"who": "kai", "do": "backwards", "dist": 2.3, "dur": 0.55, "at": 0.0}, pose("kai", {"arms.raise": 62, "torso.pitch": -4}, "w3"), look("kai", "w4", 20, 0)], shots=[cam(0.0, [-3.8, 3.4, 4.8], [-4.4, -8, 3.7], 46, "push", 0.3)])
# ---- 27-30 the cake
CK = [L(0.8, 9, 7, 330, "#ffd9b0"), L(0.6, 2.4, 5.6, 35, "#ffb050", 0.6)]
def carry(item="cake", until=None): return [pose("mom", {"arms.swing": 84}, -0.6), dict({"who": "mom", "do": "hold", "item": item, "arm": "down", "at": 0.0}, **({"until": until} if until else {}))]
add("At midnight, Mom came in with a cake.", set=BR, look="undead_in", props=NIGHT, lights=CK, not_shown={"cake": "in Mom's hands"}, place={"kai": [2.6, 0.0, 22], "mom": [-1.0, -7.6, 0]}, do=[face("kai", "worried"), face("mom", "teary"), go("mom", "carry", -1.3, -1.6, 0.0, stop=True)] + carry() + [look("kai", 0.2, 24, 0), face("kai", "happy", "w7"), look("mom", "w6", -20, 0)], shots=[cam(0.0, [0.2, 13.0, 6.0], [0.3, -1.4, 3.3], 50, "push", 0.12)])
add("Ten candles.", set=BR, look="undead_in", props=NIGHT, lights=CK, not_shown={"cake": "in Mom's hands", "candles": "ten on the cake"}, place={"mom": [0, -1.4, 0]}, do=[face("mom", "teary")] + carry(), shots=[cam(0.0, [0.8, 7.6, 6.0], [0, 0.2, 3.7], 42, "push", 0.45)])
add("I blew them out.", set=BR, look="undead_in", props=NIGHT, lights=[L(0.8, 9, 7, 330, "#ffd9b0"), L(0.0, 2.4, 5.6, 35, "#ffb050", 0.6, [[0.0, 35.0], ["w3", 35.0], ["w3+0.1", 0.0]])], place={"mom": [-1.5, -1.2, 0], "kai": [2.0, 1.0, 62]}, contacts=[["mom", "kai", -0.5, "end"]],
    do=[face("mom", "teary"), face("kai", "happy"), face("kai", "shock", "w1"), pose("kai", {"torso.pitch": 14}, "w1"), face("kai", "happy", "w3+0.3")] + carry("cake", "w3") + [{"who": "mom", "do": "hold", "item": "cake_out", "arm": "down", "at": "w3"}], shots=[cam(0.0, [0.2, 12.2, 5.8], [-0.1, 0, 3.5], 48, "push", 0.12)])
MOON = lambda e=130: [L(4, 10, 6.5, e * 2.2, "#7fa4ff", 1.8)]
add("The room went dark.", set=BR, look="blackout", props=NIGHT, lights=MOON(170), place={"kai": [0, 0, 0]}, do=[face("kai", "neutral"), look("kai", 0.2, 24, 0), look("kai", "w4", -20, 0)], shots=[cam(0.0, [0.4, 10.0, 4.8], [0, 0, 3.6], 44, "push", 0.25)])
# ---- 31-37 the hug
OPEN = pose("kai", {"arms.raise": 48}, -0.5)
add("And somebody hugged me so tight.", set=BR, not_shown={"hugged": "two arms close around him from behind"}, look="blackout", props=NIGHT, lights=MOON(150), two_arms=[], place={"kai": [0, 0, 0]}, do=[face("kai", "neutral"), OPEN, low("kai", -0.5, show=False, drain=True), low("kai", "w2-0.1", wrap=1, dur=0.35), pose("kai", {"torso.pitch": -5}, "w2+0.1"), face("kai", "shock", "w2"), face("kai", "happy", "w4")], shots=[cam(0.0, [0.4, 8.6, 4.4], [0, 0, 3.4], 42, "push", 0.3)])
add('"Thanks, Mom," I said.', set=BR, look="blackout", props=NIGHT, lights=MOON(170), place={"kai": [0, 0, 0]}, do=[face("kai", "happy"), look("kai", 0.0, 0, 0), pose("kai", {"head.tilt": 12}, "w1")], shots=[cam(0.0, [0.3, 6.0, 4.7], [0, 0, 4.4], 34, "push", 0.3)])
add("Then the lights came on.", set=BR, look="blackout", props=NIGHT, lights=[L(4, 10, 6.5, 370, "#7fa4ff", 1.8, [[0.0, 370.0], ["w4-0.02", 370.0], ["w4+0.03", 0.0]]), L(1, 9, 7, 950, "#ffe2bd", 1.4, [[0.0, 0.0], ["w4-0.02", 0.0], ["w4+0.03", 950.0]])], place={"kai": [0, 0, 0]}, do=[face("kai", "happy"), pose("kai", {"head.tilt": 12}, -0.5), pose("kai", {"head.tilt": 0}, "w4+0.1"), face("kai", "neutral", "w5")], shots=[cam(0.0, [0.3, 6.6, 4.7], [0, 0, 4.5], 34, "push", 0.2)])
MR = [L(1, 9, 7, 650, "#ffe2bd")]
add("Mom was across the room.", set=BR, look="undead_in", props=[dict(p, name="exit") if p.get("name") == "room door" else p for p in NIGHT], lights=MR, not_shown={"room": "the bedroom door and wall are behind Mom"}, place={"mom": [-2.6, -7.4, 0]}, do=[face("mom", "teary")] + carry("cake_out") , shots=[cam(0.0, [0.6, 6.5, 5.4], [-2.3, -7, 4.6], 34, "push", 0.08)])
add("Crying.", set=BR, look="undead_in", props=NIGHT, lights=[L(-1, 0, 7, 420, "#ffe2bd")], place={"mom": [-2.6, -7.0, 0]}, do=[face("mom", "cry"), pose("mom", {"arms.raise": 24}, -0.5), low("mom", -0.5, rider=True, drain=True, reach=MOMM, head=[0, 0, 0], dur=0.05), low("mom", 0.2, head=[0, -8, 1])], shots=[cam(0.0, [-2.2, 1.4, 4.8], [-2.6, -7, 4.2], 38, "push", 0.4)])
add("I looked down.", set=BR, look="undead_in", props=NIGHT, lights=MR, place={"kai": [0, 0, 0]}, do=[face("kai", "worried"), look("kai", "w1", 0, 24), face("kai", "terror", "w2+0.25")], shots=[cam(0.0, [0.3, 5.8, 4.6], [0, 0, 4.5], 34, "push", 0.25)])
add("Now, everybody in this town has four arms.", set=BR, look="undead_in", props=NIGHT, lights=[L(2, 9, 7, 560, "#ffe2bd")], place={"kai": [0, 0, 0]},
    do=[face("kai", "terror"), OPEN, look("kai", -0.5, 0, 18), low("kai", -0.5, wrap=1, rider=True, drain=True, head=[0, 0, 0]), look("kai", "w2", 0, 0), low("kai", "w4", head=[0, -6, -1]), look("kai", "w5", -16, 0), low("kai", "w7", head=[0, -20, -1])],
    shots=[cam(0.0, [0.5, 8.8, 4.2], [0, 0, 3.3], 42, "push", 0.25), cam("w6", [0.0, 6.6, 4.9], [-0.35, 0, 4.2], 42, "push", 0.45)])
P["beats"] = B
got = ' '.join(b['text'] for b in B if b['text']); assert got == text, (got, text)
json.dump(P, open(CLIP + 'plan.json', 'w'), indent=1); print(len(B), "beats")
