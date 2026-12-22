"""dead_home_pt1 plan.json generator (screen-left = +x when the camera is on +y)."""
import json, os, shutil
CLIP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bounce', 'clips', 'dead_home_pt1', '')
if not os.path.exists(CLIP + 'plan_orig.json'): shutil.copy(CLIP + 'plan.json', CLIP + 'plan_orig.json')
P = json.load(open(CLIP + 'plan_orig.json'))
text = ' '.join(b['text'] for b in P['beats'] if b['text'].strip())
P['cast'] = {"eli": "eli", "nova": "nova", "novab": "nova_bit", "dad": "dad_eli", "dadz": "dad_eli_z", "fogg": "fogg_z",
             "teacher": "teacher_z", "momz": "mom_z", "jaxz": "jax_z", "theoz": "theo_z", "prin": "principal_z", "ben": "ben",
             "benz": "ben_z", "zoe": "zoe", "grandma": "grandma", "mayor": "mayor", "docz": "doctor_z", "dexz": "dex_z"}
U, UI, DR, FH, CS, SQ = "undead", "undead_in", "driveway", "front_hall", "city_street", "town_square"
B = []
def cam(at, frm, to, fov=42, move="push", amount=0.15, **k): return dict({"at": at, "cam": {"from": frm, "to": to, "fov": fov}, "move": move, "amount": amount}, **k)
def on(at, who, size="medium", az=0, **k): return dict({"at": at, "on": who, "size": size, "az": az, "move": k.pop("move", "push"), "amount": k.pop("amount", 0.15)}, **k)
def face(w, f, at=0.0): return {"who": w, "do": "face", "face": f, "at": at}
def pose(w, p, at=0.0, f=None, **k): return dict({"who": w, "do": "pose", "pose": p, "at": at}, **(dict(face=f) if f else {}), **k)
def z(w, f="zombie", arms=74, at=0.0): return [{"who": w, "do": "undead", "arms": arms, "at": at}, face(w, f, at)]
def go(w, verb, x, y, at=0.0, **k): return dict({"who": w, "do": verb, "to": [x, y], "at": at}, **k)
def turn(w, y, at): return {"who": w, "do": "turn", "yaw": y, "at": at}
def look(w, at, turn=0, nod=0): return {"who": w, "do": "look", "turn": turn, "nod": nod, "at": at}
def add(t, **k):
    b = dict(set=DR, look=U, place={}, do=[], life=[0, 0]); b.update(k); b["text"] = t; B.append(b)
def knock(w, times, up=128, hit=92, arm="rarm"):
    A = arm + ".swing"
    out = [pose(w, {A: up, "torso.pitch": 2}, 0.0, keep=True)]
    for t in times:
        out += [pose(w, {A: hit, "torso.pitch": 8}, t, keep=True), pose(w, {A: up, "torso.pitch": 2}, plus(t, .17), keep=True)]
    return out
def plus(t, d):
    if isinstance(t, str):
        a, _, o = t.partition("+"); return "%s+%.2f" % (a, float(o or 0) + d)
    return round(t + d, 3)
CUR = {"prop": "door_curtain", "name": "curtain", "pos": [-6.15, -9.0, 0.0]}
DOOR = lambda **k: dict({"prop": "front_door", "name": "door", "pos": [-6.15, -9.0, 0.0]}, **k)
def odoor(col): return [*([] if col != "#7a3a2a" else [{"prop": "front_door", "name": "door", "pos": [14.15, -28.3, 0.05]}, {"prop": "door_curtain", "name": "curtain", "pos": [14.15, -28.75, 0.05]}])] or [{"name": "door", "pos": [16.0, -28.36, 0.05], "size": [3.4, 0.14, 6.75], "color": col},
                        {"name": "knob", "pos": [17.3, -28.2, 3.2], "size": [0.3, 0.3, 0.3], "color": "#d9b13b"}]
PORCH = [{"pos": [12.6, -26.4, 8.2], "color": "#ffc27a", "energy": 420.0, "radius": 0.6}]
KEY = lambda x, y, zz, e=500: {"pos": [x, y, zz], "color": "#cfe4ff", "energy": float(e), "radius": 1.2}

# 0 HOOK
add("In this town, the dead always come home.", place={"jaxz": [0.4, 1.5, 180], "momz": [8.0, -26.0, -90]},
    do=z("jaxz", "zombie_bite", 80) + [go("jaxz", "run", 0.2, -13.6, 0.0)] + z("momz", "zombie_bite", 80) + [go("momz", "run", 14.6, -26.3, "w4-0.1", stop=True), look("momz", "w4", 38, 0)],
    horde=[{"area": [-10.2, -8, -2.9, 10], "n": 9, "walk": [0, -5], "seed": 4, "gap": 4.0}, {"area": [3.6, -7, 9.6, 10], "n": 8, "walk": [0, -5], "seed": 11, "gap": 4.1}, {"area": [-0.6, 7, 1, 20], "n": 3, "walk": [0, -5], "seed": 2, "gap": 4}],
    lights=[KEY(0, -14, 9, 900)] + PORCH, props=odoor("#7a3a2a"), not_shown={"dead": "the zombies"},
    shots=[cam(0.0, [0.0, -18.5, 2.6], [0.0, 4, 4.6], 52, "push", 0.3), cam("w4", [14.6, -16.4, 3.6], [15.0, -28, 4.2], 46, "push", 0.2)])
# 1-4 the bite
add("It started on a Monday.", set=CS, look="day", place={"prin": [1.9, -4.5, 0], "ben": [-0.7, 3.0, 0]}, life=[0, 2],
    do=z("prin", "zombie", 60) + [go("prin", "shamble", 1.5, 0.6), {"who": "ben", "do": "face", "face": "happy", "at": 0.0}, look("ben", "w3", 30, 0), face("ben", "worried", "w3")],
    shots=[cam(0.0, [0.0, 13.5, 4.2], [0.4, 0, 4.0], 46, "push", 0.2)])
add("One bite,", set=CS, look="day", place={"prin": [3.7, 1.7, 90], "ben": [-1.0, 2.0, -40]}, contacts=[["prin", "ben", 0.0, "end"]],
    do=z("prin", "zombie_bite", 82) + [go("prin", "run", 1.0, 1.8, 0.0, stop=True), face("ben", "worried", 0.0), {"who": "ben", "do": "shock", "at": 0.12}, face("ben", "scream", 0.15)],
    shots=[cam(0.0, [1.0, 10.0, 3.6], [0.2, 1.8, 4.2], 52, "push", 0.3)])
add("ten seconds,", set=CS, look="day", place={"ben": [0, 2.0, 0]},
    do=[face("ben", "terror"), pose("ben", {"rarm.swing": 60, "rarm.twist": 45, "larm.swing": 30, "torso.pitch": 10, "head.nod": 14}, 0.0, "terror", keep=True)],
    shots=[on(0.0, "ben", "close", 8, amount=0.3)])
add("and you're one of them.", set=CS, look="day", place={"benz": [0, 2.0, 0]},
    do=[face("benz", "zombie"), pose("benz", {"head.nod": 38, "torso.pitch": 12}, 0.0, "zombie", keep=True), pose("benz", {"head.nod": -8, "torso.pitch": 2, "arms.swing": (80, 72)}, "w2", "zombie_bite", keep=True)],
    shots=[on(0.0, "benz", "close", -6, amount=0.4, punch="w2")])
# 5-7
add("But they don't just wander around.", set=SQ, horde=[{"seed": 3, "area": [-13, -9, 13, 8], "n": 10, "gap": 6.0, "gapy": 6.0, "wander": True, "seed": 3}], lights=[KEY(4, 14, 14, 2600)],
    shots=[cam(0.0, [2.5, 17.5, 6.5], [0, -2, 3.0], 52, "push", 0.12)])
add("They remember one thing.", place={"teacher": [0, 0, 0]}, do=z("teacher", "zombie", 40) + [look("teacher", "w1", 26, -4)], lights=[KEY(3, 9, 7, 700)],
    shots=[on(0.0, "teacher", "close", 6, amount=0.35)])
add("Where they lived.", place={}, props=odoor("#7a3a2a"), lights=PORCH + [{"pos": [24, -26, 5.6], "color": "#ffc27a", "energy": 500.0, "radius": 1.0}],
    glows=[], not_shown={"lived": "the house"}, shots=[cam(0.0, [10, 3, 4.0], [16, -28, 6.0], 46, "push", 0.3)])
# 8-10
add("So every night at nine,", set=SQ, horde=[{"area": [-10, -14, 10, -2], "n": 14, "walk": [0.3, 5], "gap": 4.2, "seed": 6}], lights=[KEY(3, 16, 12, 1800)],
    shots=[cam(0.0, [2.0, 21, 3.4], [0, -34, 30.0], 68, "push", 0.12)])
add("they walk back to their own front door.", place={"momz": [11.8, -25.4, -95]}, props=odoor("#c9a13a"), lights=PORCH + [KEY(9, -15, 9)],
    do=z("momz") + [go("momz", "shamble", 14.9, -26.2), look("momz", 0.3, 38, 0)],
    shots=[cam(0.0, [15.4, -15.8, 4.0], [14.6, -28, 4.1], 48, "push", 0.12)])
add("And they knock.", place={"momz": [14.5, -26.5, -120]}, props=odoor("#c9a13a"), lights=PORCH, do=[face("momz", "zombie")] + knock("momz", ["w1", "w2", "w2+0.36"]) + [look("momz", 0.0, 42, 0)],
    shots=[cam(0.0, [17.6, -20.6, 4.7], [15.3, -27.4, 4.5], 44, "push", 0.25)])
# 11-14 the rule
add("So the town made one rule.", set=SQ, look="undead_eve", place={"mayor": [0, 0, 0]}, life=[2, 4], do=[pose("mayor", {"rarm.swing": 150, "rarm.raise": 10}, "w3", "angry", keep=True), face("mayor", "worried")],
    signs=[{"text": "BIT? GET OUT.", "pos": [0, -3, 9.2], "show": "w4", "color": "#b3140c", "size": 0.8}], shots=[cam(0.0, [1.0, 13.5, 3.4], [0, 0, 5.4], 48, "push", 0.2)])
add("If someone in your house gets bit,", set="kitchen", look=UI, lights=[{"pos": [0, 7, 7.5], "color": "#ffe0b8", "energy": 900.0, "radius": 1.4}], place={"grandma": [2.2, 0.6, 20], "zoe": [-2.3, 1.4, -30]},
    do=[face("grandma", "pain"), pose("grandma", {"rarm.swing": 62, "rarm.twist": 48, "larm.swing": 40, "torso.pitch": 8}, 0.0, "pain", keep=True), face("zoe", "worried"),
        {"who": "zoe", "do": "shock", "at": "w5"}, face("zoe", "terror", "w5")], not_shown={"bit": "grandma holding the arm"},
    shots=[cam(0.0, [0.0, 12.5, 4.6], [0, 0.5, 4.0], 54, "push", 0.2)])
add("you leave that house.", look="undead_eve", place={"zoe": [14.6, -25.5, 0]}, props=odoor("#e6ddcd"), do=[face("zoe", "cry"), go("zoe", "run", 10.6, -13.5, 0.0)],
    shots=[cam(0.0, [8.6, -3.5, 3.6], [13.6, -24, 4.2], 50, "push", 0.12)])
BOARDS = [{"name": "board%d" % i, "pos": [16.0, -28.05 + 0.05 * i, zz], "size": [5.4, 0.2, 0.75], "color": c, "yaw": 0} for i, (zz, c) in enumerate(((1.3, "#8a6844"), (3.2, "#a98658"), (5.1, "#7a5a3a")))]
add("Forever.", props=odoor("#e6ddcd") + BOARDS, lights=PORCH, shots=[cam(0.0, [14.5, -19.0, 4.0], [16.0, -28, 3.7], 44, "push", 0.5)])
# 15-18 Thursday
def fence(t=None):
    out = []
    for i, x in enumerate((-12.0, -4.0, 4.0, 12.0)):
        d = {"prop": "fence_panel", "name": "fence", "pos": [x, -4.5, 0.0]}
        if t:
            k = 0.07 * i; d["path"] = [[0.0, x, -4.5, 0, 0.0, 0], [0.3 + k, x, -4.5, 0, 0.0, -4], [0.55 + k, x, -4.5, 0, 0.0, 2], [t, x, -4.5, 0, 0.0, -6 - 2 * i], [plus(t, 0.4 + k), x, -4.5, 0, 0.12, -86 + i]]
        out.append(d)
    return out
add("On Thursday, they broke through the fence.", set=CS, look="undead_eve", lights=[{"pos": [5, 12, 9], "color": "#ffcfa0", "energy": 2600.0, "radius": 1.6}], props=fence("w3"), horde=[{"area": [-14, -21, 14, -8], "n": 20, "walk": [0, 5], "at": "w3+0.15", "seed": 5, "gap": 3.8, "face": "zombie_bite"}],
    fx=[{"kind": "dust", "at": "w3+0.45", "pos": [-5, 1, 0.3], "n": 12, "spread": 5.0, "size": 1.0}, {"kind": "dust", "at": "w3+0.5", "pos": [6, 1, 0.3], "n": 12, "spread": 5.0, "size": 1.0}],
    quake=[["w3+0.4", "w3+0.8", 0.05]], shots=[cam(0.0, [2.0, 13.5, 3.2], [0, -5, 4.2], 54, "push", 0.12), ])
add("Dad held the gate", set=CS, look="undead_eve", lights=[{"pos": [5, 12, 9], "color": "#ffcfa0", "energy": 2600.0, "radius": 1.6}], place={"dad": [0.0, -0.9, 0]}, props=[{"prop": "fence_gate", "name": "gate", "pos": [0, -2.2, 0.0]}, {"prop": "fence_panel", "name": "side", "pos": [-7.7, -2.2, 0]}, {"prop": "fence_panel", "name": "side", "pos": [7.7, -2.2, 0]}],
    horde=[{"area": [-3.6, -8.4, 4.4, -4.9], "n": 5, "yaw": 0, "freeze": True, "face": "zombie_bite", "seed": 2, "gap": 4.0}],
    do=[pose("dad", {"arms.swing": (-20, -20), "arms.raise": (62, 62), "torso.pitch": -10}, -0.3, "furious", keep=True), face("dad", "furious"), pose("dad", {"arms.swing": (-20, -20), "arms.raise": (70, 70), "torso.pitch": -2}, "w1", keep=True), pose("dad", {"arms.swing": (-20, -20), "arms.raise": (62, 62), "torso.pitch": -12}, "w2", "scream", keep=True)],
    quake=[["w1", "w1+0.2", 0.05]], shots=[cam(0.0, [0.8, 9.6, 3.6], [0.1, -2, 4.0], 48, "push", 0.35)])
add("so me and my sister Nova could run.", set=CS, look="undead_eve", lights=[{"pos": [5, 12, 9], "color": "#ffcfa0", "energy": 2600.0, "radius": 1.6}], place={"eli": [1.9, -15, 0], "nova": [-1.6, -13, 0]}, do=[face("eli", "terror"), face("nova", "scream"), go("eli", "run", 1.9, 11.5), go("nova", "run", -1.6, 11.5)],
    shots=[cam(0.0, [-2.5, 20.5, 2.6], [0.4, -4, 3.8], 44, "push", 0.05)])
add("He almost made it.", set=CS, look="undead_eve", lights=[{"pos": [5, 12, 9], "color": "#ffcfa0", "energy": 2600.0, "radius": 1.6}], place={"dad": [0, -8, 0], "docz": [2.0, -14.5, 0], "dexz": [-2.4, -15.5, 0]}, contacts=[["dad", "docz", 0.0, "end"], ["dad", "dexz", 0.0, "end"]],
    do=[face("dad", "terror"), go("dad", "run", 0, 3.0, 0.0, stop=True), pose("dad", {"rarm.swing": 95, "larm.swing": 20, "torso.pitch": 12}, "w2+0.1", "scream", keep=True)] + z("docz", "zombie_bite", 84) + [go("docz", "run", 1.7, 1.0, 0.0, stop=True)] + z("dexz", "zombie_bite", 84) + [go("dexz", "run", -1.8, 0.8, 0.05, stop=True)],
    horde=[{"area": [-11, -22, 11, -19], "n": 6, "gap": 4.0, "walk": [0, 5], "seed": 8}], shots=[cam(0.0, [0.8, 13.5, 3.8], [0, -1, 4.4], 42, "push", 0.35)])
# 19-22 home
HL = [{"pos": [1.0, 7.0, 7.5], "color": "#ffd6a8", "energy": 520.0, "radius": 1.2}]
add("We were supposed to leave.", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"eli": [-2.0, -2.0, 0], "nova": [1.7, -0.6, 0]},
    do=[face("eli", "worried"), face("nova", "sad"), pose("eli", {"rarm.swing": 70, "rarm.raise": 34}, "w2", "worried", keep=True), {"who": "eli", "do": "look", "turn": -30, "at": "w2"}],
    shots=[cam(0.0, [0.2, 11.6, 4.6], [-0.2, -2, 4.0], 53, "push", 0.15)])
add("Nova wouldn't.", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"nova": [2.4, -0.6, 0]}, do=[face("nova", "angry"), look("nova", "w1", 24), look("nova", "w1+0.22", -24), pose("nova", {"arms.swing": (62, 66), "arms.twist": (58, 60)}, 0.0, "angry", keep=True)],
    shots=[on(0.0, "nova", "medium", 4, amount=0.2)])
add("She just kept saying,", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"nova": [-3.6, -4.6, 35]}, do=[{"who": "nova", "do": "sit", "quiet": True, "on": "floor", "at": -0.8, "face": "teary"}, face("nova", "teary")],
    shots=[cam(0.0, [-1.6, 4.6, 3.6], [-3.9, -5.4, 2.6], 44, "push", 0.25)])
add('"Dad\'s coming home."', set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"nova": [-3.6, -4.6, 0]}, do=[{"who": "nova", "do": "sit", "quiet": True, "on": "floor", "at": -0.8, "face": "teary"}, face("nova", "talk", 0.05)],
    shots=[cam(0.0, [-3.3, 1.2, 3.1], [-3.6, -4.6, 2.6], 36, "push", 0.35)], not_shown={"dad": "she is waiting for him"})
# 23-25 nine o'clock
add("At nine, the whole street filled up.", horde=[{"area": [-26, 2, 26, 26], "n": 34, "walk": [0.4, -5], "gap": 4.4, "seed": 12}], shots=[cam(0.0, [5, -19, 12.5], [0, 14, 1.5], 56, "push", 0.12)])
add("The mailman found his door.", place={"fogg": [20.2, -25.4, 95]}, props=odoor("#2f6a9a"), lights=PORCH, do=z("fogg", "zombie", 60) + [go("fogg", "shamble", 17.5, -26.2), look("fogg", 0.3, -38, 0)],
    shots=[cam(0.0, [16.4, -16.0, 4.0], [17.2, -28, 4.1], 48, "push", 0.2)])
add("My teacher found his.", place={"teacher": [17.6, -26.5, 122]}, props=odoor("#3f7a45"), lights=[{"pos": [13.0, -25.6, 8.2], "color": "#ffc27a", "energy": 420.0, "radius": 0.6}], do=[face("teacher", "zombie")] + knock("teacher", ["w2", "w2+0.36", "w3+0.1"], arm="larm") + [look("teacher", 0.0, -42, 0)],
    shots=[cam(0.0, [14.6, -20.6, 4.7], [16.8, -27.4, 4.5], 44, "push", 0.2)])
# 26-31 the knock
add("Then it came.", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"eli": [-1.6, 0.0, 8], "nova": [2.0, 0.6, -5]}, do=[face("eli", "worried"), face("nova", "worried"), look("eli", "w2", 20, -4), look("nova", "w2", -20, -4), face("eli", "terror", "w2")],
    shots=[cam(0.0, [0.4, 11.0, 4.8], [0.2, 0, 4.0], 54, "push", 0.25)])
KN = [0.0, "w0+0.36", "w1+0.12"]
kp = [[0.0, -6.15, -9.0, 0, 0.0, 0]]
for t in ([0.04, "w0+0.36", "w1+0.12"]):
    kp += [[t, -6.15, -9.0, 0, 0.0, 0], [plus(t, .04), -6.15, -8.86, 0, 0.0, 2.2], [plus(t, .13), -6.15, -9.0, 0, 0.0, 0]]
add("Three knocks.", set=FH, look=UI, lights=HL, props=[DOOR(path=kp), CUR], fx=[{"kind": "dust", "at": t, "pos": [-4.3, -8.6, 6.6], "n": 5, "spread": 1.6, "size": 0.35, "color": "#cbbfa8"} for t in (0.04, "w0+0.36", "w1+0.12")],
    quake=[[0.04, 0.16, 0.05], ["w0+0.36", "w0+0.48", 0.05], ["w1+0.12", "w1+0.24", 0.06]], shots=[cam(0.0, [-2.6, 0.5, 4.2], [-4.3, -9, 3.9], 42, "push", 0.3)])
add("Dad's knock.", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"nova": [2.2, 0.6, 0]}, do=[face("nova", "teary"), face("nova", "happy", "w1"), look("nova", "w1", 0, -6)], not_shown={"dad": "only his knock"},
    shots=[on(0.0, "nova", "close", 5, amount=0.3)])
add("I pushed my whole body against the door.", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"eli": [2.2, -6.0, 100]}, contacts=[],
    do=[face("eli", "terror"), go("eli", "run", -4.2, -7.2, 0.0, stop=True), turn("eli", 0, "w3"), pose("eli", {"arms.swing": (-18, -18), "arms.raise": (42, 42), "torso.pitch": -9}, "w4", "terror", keep=True)],
    shots=[cam(0.0, [-1.6, 3.4, 4.4], [-2.6, -7.4, 4.0], 52, "push", 0.2), cam("w4", [-3.2, 0.6, 4.4], [-4.2, -8, 4.2], 42, "push", 0.35)])
ELD = [face("eli", "terror"), pose("eli", {"arms.swing": (-18, -18), "arms.raise": (42, 42), "torso.pitch": -9}, -0.4, "terror", keep=True)]
add("And Nova whispered,", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"eli": [-4.2, -7.2, 0], "nova": [-0.5, -4.4, 25]}, do=ELD + [face("nova", "worried"), pose("nova", {"larm.swing": 60, "larm.raise": 24, "head.nod": 6}, "w1", "worried", keep=True)],
    shots=[cam(0.0, [-1.4, 5.0, 4.4], [-2.4, -6, 3.9], 52, "push", 0.2)])
add('"He\'s not trying to get in."', set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"nova": [0.6, -4.6, 0]}, do=[face("nova", "terror"), look("nova", "w3", 12, 0)], shots=[on(0.0, "nova", "close", -6, amount=0.4)])
# 32-37 the window
def winframe(y=-9.3):
    c = "#efe6d6"
    return [{"name": "win%d" % i, "pos": p, "size": s, "color": c} for i, (p, s) in enumerate((([3.2, y, 2.6], [7.4, 0.4, 0.45]), ([3.2, y, 7.7], [7.4, 0.4, 0.45]), ([-0.3, y, 2.6], [0.45, 0.4, 5.4]), ([6.7, y, 2.6], [0.45, 0.4, 5.4]), ([3.2, y, 2.8], [0.25, 0.3, 5.0])))] + \
           [{"name": "wall%d" % i, "pos": p, "size": s, "color": "#8a5a4a"} for i, (p, s) in enumerate((([3.2, y, 0.0], [30, 0.3, 2.6]), ([3.2, y, 8.1], [30, 0.3, 5.0]), ([-8.0, y, 2.6], [15.0, 0.3, 5.5]), ([14.5, y, 2.6], [15.0, 0.3, 5.5])))]
WL = [{"pos": [5.0, -14.0, 7.6], "color": "#bcd8f0", "energy": 30.0, "radius": 1.0}]
add("So I looked.", set=FH, look=UI, lights=[{"pos": [-3.4, -12.6, 6.4], "color": "#bcd8f0", "energy": 260.0, "radius": 1.0}], props=[DOOR(), dict(CUR, path=[[0.0, -6.15, -9.0, 0], [0.12, -6.15, -9.0, 0], [0.34, -3.75, -9.0, 0]])], place={"eli": [-4.3, -7.6, 180]},
    do=[face("eli", "worried"), face("eli", "shock", "w2")], shots=[cam(0.0, [-3.6, -14.6, 5.3], [-4.28, -9, 5.05], 40, "push", 0.35)])
add("Dad was standing with his back to us.", set=FH, look=UI, props=[DOOR()], place={"dadz": [-4.3, -11.3, 180]}, lights=[{"pos": [-1.5, -13.5, 8.0], "color": "#bcd8f0", "energy": 1300.0, "radius": 1.0}, {"pos": [-3, -17, 11], "color": "#bcd8f0", "energy": 2600.0, "radius": 1.5}],
    do=[face("dadz", "zombie_sad"), pose("dadz", {"arms.swing": (-12, -12), "arms.raise": (58, 58)}, -0.5, keep=True)], horde=[{"area": [-14, -44, 6, -22], "n": 16, "walk": [0, 5], "gap": 4.0, "seed": 4}],
    not_shown={"dad": "Dad, seen from behind through the window"}, shots=[cam(0.0, [-4.0, -2.9, 5.5], [-4.3, -9, 5.05], 40, "push", 0.45)])
DADF = [face("dadz", "zombie_sad"), pose("dadz", {"arms.swing": (-14, -14), "arms.raise": (60, 60)}, -0.5, keep=True)]
add("He was holding the door shut.", place={"dadz": [16.0, -27.25, 0]}, props=odoor("#7a3a2a"), lights=PORCH + [KEY(14, -18, 8, 420)], do=DADF + [look("dadz", "w4", 14, 2)],
    not_shown={}, shots=[cam(0.0, [13.4, -17.2, 4.6], [16.0, -27.2, 4.5], 42, "push", 0.35)])
add("Because the others weren't going home anymore.", place={"fogg": [15.9, -26.3, 120]}, props=odoor("#2f6a9a"), lights=PORCH + [KEY(12, -17, 8, 420)], do=z("fogg", "zombie", 50) + [turn("fogg", 28, "w3"), face("fogg", "zombie_bite", "w4"), go("fogg", "shamble", 12.8, -21.0, "w4+0.3")],
    shots=[cam(0.0, [10.6, -14.6, 4.2], [15.0, -26.5, 4.2], 46, "push", 0.2)])
add("They were all coming to ours.", horde=[{"area": [-20, -10, 44, 22], "n": 36, "walk": [0.3, -5], "gap": 4.8, "seed": 21}], lights=[KEY(14, -8, 14, 1500)], shots=[cam(0.0, [17, -25.5, 11.5], [13, 8, 0.5], 56, "push", 0.15)])
add("And every single one of them was staring at Nova.", place={"theoz": [15.6, -12.0, 180], "momz": [18.5, -10.6, 176], "jaxz": [12.7, -10.4, 184]}, lights=[KEY(16, -19, 8, 800)],
    do=z("theoz", "zombie", 14) + z("momz", "zombie", 10) + z("jaxz", "zombie", 12), horde=[{"area": [2, -6.0, 30, 9], "n": 18, "yaw": 180, "freeze": True, "face": "zombie", "seed": 5, "gap": 4.2}], not_shown={"nova": "next shot: she is at the window"},
    shots=[cam(0.0, [15.8, -22.5, 4.4], [15.7, -11, 4.6], 46, "push", 0.35)])
B[-1]["text"] = "And every single one of them was"
add("staring at Nova.", set=FH, look=UI, lights=WL, props=winframe(), place={"nova": [1.7, -7.0, 180], "eli": [5.0, -7.0, 170]}, do=[face("nova", "worried"), face("eli", "terror"), look("eli", "w2", 25)],
    shots=[cam(0.0, [2.8, -18.6, 5.0], [3.3, -8, 4.7], 44, "push", 0.4)])
# 38-41 the bite
ARM = {"rarm.swing": 64, "rarm.raise": 20, "rarm.twist": 0}
add("That's when I saw her arm.", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"eli": [1.9, -1.8, 20], "novab": [-1.7, -1.4, -10]}, do=[face("eli", "worried"), look("eli", "w2", 20, 14), face("eli", "shock", "w4"), face("novab", "sad"), pose("novab", {"rarm.swing": -42}, -0.6, "worried", keep=True), pose("novab", ARM, "w4-0.1", "sad", keep=True)],
    shots=[cam(0.0, [0.4, 9.6, 4.9], [0.0, -2, 3.7], 48, "push", 0.25)])
add("A bite.", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"novab": [-1.7, -1.4, -10]}, do=[face("novab", "sad"), pose("novab", ARM, -0.6, "sad", keep=True)],
    not_shown={}, shots=[cam(0.0, [0.9, 4.2, 5.6], [-0.05, -0.2, 3.25], 36, "push", 0.25)])
add("Three days old.", set=FH, look=UI, lights=HL, props=[DOOR(), CUR], place={"novab": [-1.7, -1.4, 0]}, do=[face("novab", "sad"), pose("novab", {"head.nod": 22, "rarm.swing": 50}, -0.5, "sad", keep=True), pose("novab", {"head.nod": -4, "rarm.swing": 50}, "w1", "teary", keep=True)],
    shots=[cam(0.0, [-0.6, 5.4, 4.3], [-1.0, -1.4, 3.6], 48, "push", 0.25)])
add("", dur=1.7, set=FH, look=UI, lights=HL + [{"pos": [3.2, -13.0, 7.0], "color": "#bcd8f0", "energy": 700.0, "radius": 1.0}], props=[DOOR(), CUR], place={"eli": [-0.1, -4.2, 0], "novab": [5.7, -4.0, 0], "theoz": [1.6, -17.5, 0], "jaxz": [5.2, -20.5, 0]},
    do=[face("eli", "worried"), face("novab", "sad")] + z("theoz", "zombie_bite", 96) + [go("theoz", "run", 1.6, -11.6, 0.0, stop=True)] + z("jaxz", "zombie_bite", 96) + [go("jaxz", "run", 5.0, -11.9, 0.1, stop=True), face("eli", "scream", 0.8), face("novab", "scream", 0.8), {"who": "eli", "do": "shock", "at": 0.8}, {"who": "novab", "do": "shock", "at": 0.8}],
    quake=[[0.75, 1.1, 0.09]], shots=[cam(0.0, [2.7, 9.0, 5.0], [2.8, -9, 4.5], 54, "push", 0.15)])
P["beats"] = B; P["no_holes"] = True
assert ' '.join(b['text'] for b in B if b['text']) == text, (' '.join(b['text'] for b in B), text)
json.dump(P, open(CLIP + 'plan.json', 'w'), indent=1); print(len(B), "beats")
