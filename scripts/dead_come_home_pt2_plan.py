"""dead_home_pt2 plan.json generator (screen-left = +x when the camera is on +y)."""
import json, os, shutil
CLIP = '/home/user/town-story-engine/bounce/clips/dead_home_pt2/'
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
P['cast'].update({"nova": "nova_bit", "dad": "dad_eli", "novah": "nova"})
del P['cast']["novab"]
DW, DI = "undead_dawn", "undead_dawn_in"
GLASS = ["#d9f2ff", "#b7def0", "#ffffff", "#8fc4dc"]
HL = [{"pos": [1.0, 7.0, 7.5], "color": "#ffd6a8", "energy": 520.0, "radius": 1.2}]
SUNK = lambda x, y, zz, e: {"pos": [x, y, zz], "color": "#ffe0c0", "energy": float(e), "radius": 1.5}
RED = lambda x, y, zz, e, ks=None: {"pos": [x, y, zz], "color": "#ff3030", "energy": float(e), "radius": 0.8, "keys": ks or []}
BLUE = lambda x, y, zz, e, ks=None: {"pos": [x, y, zz], "color": "#3060ff", "energy": float(e), "radius": 0.8, "keys": ks or []}
def blink(e, ph, dur=3.2, per=0.5):
    out, t = [], 0.0
    while t < dur:
        on = (int(t / (per / 2)) + ph) % 2 == 0
        out += [[round(t, 3), e if on else 0.0], [round(t + per / 2 - 0.03, 3), e if on else 0.0]]
        t += per / 2
    return out
# 0 the window
add("The window shattered.", set=FH, look=UI, lights=HL + [{"pos": [3.2, -13.0, 7.0], "color": "#bcd8f0", "energy": 900.0, "radius": 1.0}], props=[DOOR(), CUR], place={"eli": [-0.3, -4.6, 0], "nova": [5.5, -4.6, 0], "theoz": [1.6, -13.4, 0], "jaxz": [5.0, -13.6, 0]},
    do=[face("eli", "terror"), face("nova", "worried")] + z("theoz", "zombie_bite", 100) + [go("theoz", "run", 1.6, -10.9, 0.0, stop=True)] + z("jaxz", "zombie_bite", 100) + [go("jaxz", "run", 4.9, -11.0, 0.0, stop=True), face("eli", "scream", "w2"), face("nova", "scream", "w2"), {"who": "eli", "do": "shock", "at": "w2"}, {"who": "nova", "do": "shock", "at": "w2"}],
    fx=[{"kind": "flakes", "at": "w2", "pos": [3.2, -8.2, 5.4], "n": 90, "colors": GLASS, "size": 0.6, "spread": 7.0, "dur": 1.2, "up": 0.7}, {"kind": "flakes", "at": "w2+0.06", "pos": [2.4, -6.0, 5.2], "n": 40, "colors": GLASS, "size": 0.8, "spread": 8.0, "dur": 1.1, "up": 0.9}],
    quake=[["w2", "w2+0.3", 0.09]], shots=[cam(0.0, [2.6, 12.0, 5.2], [2.6, -9, 4.4], 52, "push", 0.15)])
# 1-2 kitchen
KW = [{"name": "night", "pos": [-2.0, -9.38, 5.3], "size": [6.5, 0.12, 3.85], "color": "#0c1626"}, {"name": "bar", "pos": [-2.0, -9.28, 5.3], "size": [0.25, 0.1, 3.85], "color": "#fff8ec"}]
KL = [{"pos": [2, 8, 7.8], "color": "#ffdcb0", "energy": 800.0, "radius": 1.4}]
add("I pulled Nova into the kitchen,", set="kitchen", look=UI, lights=KL, props=KW, place={"eli": [7.4, -2.0, 60], "nova": [10.9, -2.4, 60]}, contacts=[["eli", "nova", 0.0, "end"]],
    do=[face("eli", "terror"), face("nova", "scream"), go("eli", "run", -3.4, 3.0, 0.0, stop=False), go("nova", "run", 0.0, 2.0, 0.0, stop=False)],
    shots=[cam(0.0, [0.6, 13.4, 4.6], [0.9, -1, 3.6], 60, "push", 0.08)])
TBL = [{"name": "table", "pos": [0, 1.5, 0.0], "size": [7.2, 0.32, 2.5], "color": "#a0673a"}] + [{"name": "leg", "pos": [x, 2.6, zz], "size": [0.35, 2.0, 0.35], "color": "#7d4e2a"} for x in (-3.1, 3.1) for zz in (0.25, 1.9)]
add("and we hid behind the table.", set="kitchen", look=UI, lights=KL, props=KW + TBL, place={"eli": [-2.0, -0.4, 0], "nova": [2.0, -0.4, 0]}, contacts=[["eli", "nova", 0.0, "end"]],
    do=[{"who": w, "do": "sit", "quiet": True, "on": "floor", "at": -0.8, "face": "terror"} for w in ("eli", "nova")] + [face("eli", "terror"), face("nova", "worried"), look("eli", "w2", -22, 0), look("nova", "w3", 22, 0)],
    shots=[cam(0.0, [0.3, 12.6, 4.8], [0, 0, 2.8], 52, "push", 0.15)])
# 3-5 dad fights
D0 = [16.0, -26.6, 0]
FIGHT = PORCH + [KEY(13, -16, 9, 900)]
add("Outside, Dad was fighting them.", place={"dadz": [15.6, -25.6, 40], "fogg": [12.4, -20.6, 218], "docz": [20.4, -21.0, 140]}, props=odoor("#7a3a2a"), lights=FIGHT, contacts=[["dadz", "fogg", 0.0, "end"], ["dadz", "docz", 0.0, "end"]],
    do=[face("dadz", "furious"), pose("dadz", {"rarm.swing": 40, "larm.swing": 88, "larm.raise": 6, "torso.pitch": -6}, -0.3, keep=True)] + z("fogg", "zombie_bite", 86) + [go("fogg", "run", 13.0, -23.2, 0.0, stop=True)] + z("docz", "zombie_bite", 86) + [go("docz", "shamble", 19.0, -23.4, 0.2, stop=True),
        pose("dadz", {"larm.swing": 96, "rarm.swing": 10, "torso.pitch": 14}, "w3", keep=True), {"who": "fogg", "do": "fall_back", "at": "w3+0.05"}],
    fx=[{"kind": "dust", "at": "w3+0.35", "pos": [12.6, -20.6, 0.3], "n": 7, "spread": 2.0, "size": 0.35}], quake=[["w3", "w3+0.2", 0.06]],
    shots=[cam(0.0, [16.6, -9.6, 5.0], [15.9, -25.0, 3.8], 50, "push", 0.2)])
add("His own neighbors.", place={"teacher": [13.6, -17.6, 180], "momz": [18.0, -17.4, 180], "fogg": [15.8, -14.6, 180]}, lights=[KEY(16, -24, 8, 900)], do=z("teacher", "zombie_bite", 48) + z("momz", "zombie_bite", 46) + z("fogg", "zombie_bite", 44) + [go(w, "shamble", x, -21.5) for w, x in (("teacher", 13.8), ("momz", 17.8))] + [go("fogg", "shamble", 15.8, -18.4)],
    shots=[cam(0.0, [15.8, -28.0, 5.4], [15.8, -17, 4.0], 58, "push", 0.12)])
add("All night long.", place={"dadz": [16.0, -26.9, 0]}, props=odoor("#7a3a2a"), lights=PORCH + [KEY(15, -12, 12, 1700)], do=[face("dadz", "zombie_sad"), pose("dadz", {"arms.swing": (70, 70), "arms.raise": (34, 34), "torso.pitch": 6}, -0.5, keep=True)],
    horde=[{"area": [7.0, -19.5, 25, -8], "n": 15, "walk": [0, -5], "dist": 3.0, "gap": 4.6, "seed": 5, "face": "zombie_bite", "keep": [[16, -22, 3.0]]}],
    shots=[cam(0.0, [9.5, -7.5, 11.5], [16.0, -26.5, 3.0], 46, "push", 0.2)])
# 6-12 sunrise
add("At sunrise, the pounding stopped.", look=DW, horde=[{"area": [-6, -10, 38, 16], "n": 30, "yaw": 180, "freeze": True, "face": "zombie", "gap": 5.0, "seed": 21}], lights=[],
    shots=[cam(0.0, [15.8, -25.5, 8.5], [16, 14, 5.5], 56, "push", 0.2)])
SW = [[0.0, -6.15, -9.0, 0], ["w1", -6.15, -9.0, 0], ["w1+0.55", -6.15, -9.0, 82]]
add("I opened the front door.", set=FH, look=DI, lights=[{"pos": [-2.4, -15.5, 7.4], "color": "#ffd9b0", "energy": 700.0, "radius": 1.2}], props=[DOOR(path=SW), dict(CUR, path=SW)], place={"eli": [-4.2, -4.9, 180]},
    do=[face("eli", "worried"), pose("eli", {"rarm.swing": 62, "torso.pitch": 6}, 0.0, "worried", keep=True), pose("eli", {"rarm.swing": 8, "torso.pitch": 0}, "w3", "shock", keep=True)],
    shots=[cam(0.0, [-3.6, -18.4, 4.4], [-4.3, -8, 3.8], 56, "push", 0.3)])
DAWN = [SUNK(12, -27, 9, 500)]
add("Dad was still standing there.", look=DW, place={"dadz": [16.0, -21.0, 180]}, lights=[SUNK(13.5, -27.5, 8, 420)], do=[face("dadz", "zombie_sad"), pose("dadz", {"arms.swing": (4, 8), "torso.pitch": 7, "head.nod": 6}, -0.5, keep=True), look("dadz", "w3", 0, -4)],
    shots=[cam(0.0, [15.4, -28.0, 5.2], [16.0, -21, 4.3], 50, "push", 0.2)])
add("And behind him, the whole street was frozen.", look=DW, place={"dadz": [16.0, -19.5, 180]}, lights=[SUNK(13.5, -27.5, 8, 420)], do=[face("dadz", "zombie_sad"), pose("dadz", {"arms.swing": (4, 8), "torso.pitch": 5}, -0.5, keep=True)],
    horde=[{"area": [-4, -11, 38, 18], "n": 34, "yaw": 180, "freeze": True, "face": "zombie", "gap": 4.6, "seed": 21, "keep": [[16, -12, 4.5]]}], shots=[cam(0.0, [15.6, -27.6, 8.6], [16.2, -6, 2.6], 54, "pull", 0.2)])
add("Hundreds of them.", look=DW, horde=[{"area": [-24, -14, 34, 24], "n": 74, "yaw": 180, "freeze": True, "face": "zombie", "gap": 4.4, "seed": 3}], shots=[cam(0.0, [3, -23.4, 15.5], [3, 4, 0], 58, "push", 0.15)])
add("Just standing.", look=DW, place={"teacher": [0.2, -4.2, 180], "zoez": [-3.4, -2.0, 180], "docz": [3.4, -1.2, 180]}, lights=[SUNK(-3, -13, 8, 600)], do=z("teacher", "zombie", 12) + z("zoez", "zombie", 10) + z("docz", "zombie", 14), horde=[{"area": [-12, 4, 12, 18], "n": 12, "yaw": 180, "freeze": True, "face": "zombie", "gap": 4.4, "seed": 8}],
    shots=[cam(0.0, [0.8, -14.6, 4.2], [0.2, -2, 4.2], 46, "push", 0.25)])
add("Waiting.", look=DW, place={"momz": [0, -3, 180]}, lights=[SUNK(-2.5, -10, 7, 380)], do=z("momz", "zombie", 8), shots=[cam(0.0, [0.4, -9.4, 4.7], [0, -3, 4.75], 36, "push", 0.3)])
# 13-15 the walk
def aisle(y0, y1, gap=4.4, half=4.7, who=0, off=0.0):
    return [{"area": [-half - off - 0.1, y0, -half - off + 0.1, y1], "n": 9, "yaw": -90, "freeze": True, "face": "zombie", "gap": 4.0, "gapy": gap, "seed": 4 + who}, {"area": [half - 0.1, y0 + 1, half + 0.1, y1], "n": 9, "yaw": 90, "freeze": True, "face": "zombie", "gap": 4.0, "gapy": gap, "seed": 9 + who}]
WK = [SUNK(3, 16, 9, 1100)]
add("We had to walk right through them.", look=DW, place={"eli": [1.7, -13.0, 0], "nova": [-1.7, -13.0, 0]}, lights=WK, do=[face("eli", "terror"), face("nova", "worried"), go("eli", "walk", 1.6, 6.0, 0.0, stop=False), go("nova", "walk", -1.6, 6.0, 0.0, stop=False), look("eli", 0.4, 26), look("eli", 1.1, -26)],
    horde=aisle(-18, 4, half=6.3, off=0.8), contacts=[["eli", "nova", 0.0, "end"]], shots=[cam(0.0, [0.5, 13.5, 7.0], [0, -7, 2.8], 50, "push", 0.05)])
add("I held Nova's hand.", look=DW, place={"eli": [1.75, -2.0, 0], "nova": [-1.75, -2.0, 0]}, contacts=[["eli", "nova", 0.0, "end"]], lights=WK, do=[face("eli", "worried"), face("nova", "worried"), pose("eli", {"rarm.swing": 0}, -0.5, keep=True), pose("eli", {"larm.swing": 22, "larm.raise": 4}, 0.0, "worried", keep=True), pose("nova", {"rarm.swing": 22, "rarm.raise": 4}, 0.0, "worried", keep=True), look("nova", "w1", -22, 0), look("eli", "w1", 22, 4)],
    horde=aisle(-16, -5, half=5.6), shots=[cam(0.0, [0.3, 12.0, 4.4], [0, -2, 3.5], 50, "push", 0.15)])
add("I held my breath.", look=DW, place={"eli": [0, 0, 0]}, lights=[SUNK(2.5, 7, 7, 420)], do=[face("eli", "worried"), pose("eli", {"torso.pitch": -5, "head.nod": -4, "arms.raise": (10, 10)}, "w1", "terror", keep=True)], horde=aisle(-14, -3, half=4.6), shots=[on(0.0, "eli", "close", 6, amount=0.35)])
# 16-20 STOP
add("Then one of them grabbed me.", look=DW, place={"eli": [-0.6, 0.0, 0], "docz": [4.6, -1.0, 90]}, contacts=[["eli", "docz", 0.0, "end"]], lights=WK, do=[face("eli", "worried"), {"who": "eli", "do": "shock", "at": "w4"}, face("eli", "scream", "w4")] + z("docz", "zombie", 60) + [face("docz", "zombie_bite", "w1"), go("docz", "run", 1.9, -0.4, "w3", stop=True)],
    horde=[{"area": [-9, -14, 9, -5], "n": 9, "yaw": 0, "freeze": True, "face": "zombie", "gap": 4.6, "seed": 5}], quake=[["w4", "w4+0.2", 0.06]], shots=[cam(0.0, [0.9, 12.4, 4.6], [0.8, 0, 3.8], 52, "push", 0.3)])
add("Its mouth opened wide.", look=DW, place={"docz": [0, 0, 0]}, lights=[SUNK(2.5, 7, 6, 360)], do=[face("docz", "zombie"), pose("docz", {"torso.pitch": 4, "arms.swing": (70, 74)}, -0.4, keep=True), pose("docz", {"head.nod": -12, "torso.pitch": 12, "arms.swing": (92, 96), "arms.raise": (16, 16)}, "w2", "zombie_bite", keep=True)],
    shots=[on(0.0, "docz", "close", 4, amount=0.55)])
add('And Nova said, "Stop."', look=DW, place={"nova": [0, 0, 0]}, lights=[SUNK(2.5, 8, 7, 480)], do=[face("nova", "worried"), pose("nova", {"rarm.swing": 100, "rarm.raise": 24, "torso.pitch": -3}, "w3", "furious", keep=True)], horde=[{"area": [-9, -16, 9, -7], "n": 9, "yaw": 0, "freeze": True, "face": "zombie", "gap": 4.6, "seed": 6}],
    shots=[cam(0.0, [0.7, 11.6, 4.8], [0.4, 0, 4.0], 46, "push", 0.2), ])
add("It stopped.", look=DW, place={"eli": [-1.5, 0.0, 0], "docz": [1.9, -0.4, 90]}, contacts=[["eli", "docz", 0.0, "end"]], lights=[SUNK(3, 9, 7, 520)], do=[face("eli", "terror"), look("eli", "w1", -30, 0)] + z("docz", "zombie_bite", 62) + [face("docz", "zombie", "w1")],
    shots=[cam(0.0, [0.3, 11.2, 4.8], [0.3, 0, 4.0], 50, "push", 0.15)])
add("They all did.", look=DW, place={"nova": [0, 1.0, 0]}, lights=WK, do=[face("nova", "shock"), pose("nova", {"rarm.swing": 60, "rarm.raise": 12}, -0.5, "shock", keep=True), look("nova", "w1", 34, 0), look("nova", "w2", -34, 0)],
    horde=[{"area": [-13, -20, 13, -4], "n": 20, "yaw": 0, "freeze": True, "face": "zombie", "gap": 4.4, "seed": 12}], shots=[cam(0.0, [0.3, 13.5, 7.4], [0, -3, 3.0], 52, "pull", 0.2)])
# 21-24 they follow
HB = lambda **k: [dict({"area": [-15, -20, 13, -4.5], "n": 20, "face": "zombie", "gap": 4.5, "seed": 12}, **k)]
add("Nova took one step left.", look=DW, place={"nova": [-1.6, 1.0, 0]}, lights=WK, do=[face("nova", "worried"), go("nova", "walk", 1.5, 1.0, "w2", stop=True), turn("nova", 0, "w4+0.2")], horde=HB(yaw=0, freeze=True), shots=[cam(0.0, [0.0, 12.0, 4.6], [0, -1, 3.6], 48, "push", 0.15)])
add("So did they.", look=DW, place={"nova": [1.5, 1.0, 0]}, lights=WK, do=[face("nova", "shock"), look("nova", "w1", -34, 0)], horde=HB(walk=[5, 0], dist=2.6), shots=[cam(0.0, [0.0, 13.0, 6.6], [0, -4, 3.2], 52, "push", 0.12)])
add("They weren't hunting her.", look=DW, place={"eli": [0, 0, 0]}, lights=[SUNK(2.5, 8, 7, 460)], do=[face("eli", "worried"), look("eli", "w1", -20, 0), face("eli", "shock", "w2")], shots=[on(0.0, "eli", "close", -6, amount=0.4)])
add("They were following her.", look=DW, place={"nova": [0, -5.0, 0]}, lights=[SUNK(3, 18, 9, 1300)], do=[face("nova", "shock"), go("nova", "walk", 0, 12.0, 0.0, stop=False)], horde=[{"area": [-13, -28, 13, -11], "n": 22, "walk": [0, 5], "face": "zombie", "gap": 4.2, "seed": 14}], shots=[cam(0.0, [0.5, 15.5, 3.6], [0, -6, 4.0], 48, "push", 0.03)])
# 25-28 the radio
CAR = {"prop": "police_car", "name": "police", "pos": [-4.0, -5.0, 0.08], "yaw": 24}
def cop(e=900, dur=3.2): return [RED(-1.0, -1.0, 7.4, e, blink(e, 0, dur)), BLUE(-6.4, -1.0, 7.4, e, blink(e, 1, dur)), SUNK(4, 14, 9, 900)]
add("Then a police radio crackled.", look=DW, place={"eli": [4.6, -1.2, 34], "nova": [1.4, -3.2, 26]}, props=[CAR], lights=cop(), do=[face("eli", "worried"), face("nova", "worried"), look("eli", "w3", 24, 0), look("nova", "w3", 24, 0), face("eli", "shock", "w4")],
    shots=[cam(0.0, [2.0, 14.0, 5.0], [0.4, -4, 3.6], 58, "push", 0.2)])
RAD = {"prop": "police_radio", "name": "radio", "pos": [0, 0, 2.72], "yaw": 10}
HOOD = [{"name": "hood", "pos": [0, -1.0, 2.2], "size": [9, 6, 0.5], "color": "#20242c"}]
def rl(e=70, dur=3.2): return [RED(-3.4, 2.5, 6.0, e, blink(e, 0, dur)), BLUE(3.4, 2.5, 6.0, e, blink(e, 1, dur)), SUNK(2, 8, 7, 260)]
add('"This is the hospital.', look=DW, props=[RAD] + HOOD, lights=rl(), not_shown={"hospital": "the voice on the radio"}, quake=[[0.0, 0.9, 0.012]], shots=[cam(0.0, [1.6, 8.6, 5.4], [0, 0, 4.4], 34, "push", 0.35)])
add("We need the girl who got bit and never turned.", look=DW, place={"nova": [0, 0, 0]}, lights=[SUNK(2.5, 8, 7, 420), RED(-4, 4, 6, 160, blink(160, 0)), BLUE(4, 4, 6, 160, blink(160, 1))], do=[face("nova", "worried"), pose("nova", {"rarm.swing": 52, "rarm.raise": 14, "head.nod": 14}, "w4", "sad", keep=True), look("nova", "w4", 16, 16), look("nova", "w7", 0, -4), face("nova", "terror", "w7")],
    horde=[{"area": [-9, -16, 9, -8], "n": 8, "yaw": 0, "freeze": True, "face": "zombie", "gap": 4.6, "seed": 6}], shots=[cam(0.0, [-0.4, 10.0, 4.4], [-0.1, 0, 3.7], 44, "push", 0.35)])
add("Bring her to us,", set="doctor_office", look="dread_in", props=[], lights=[{"pos": [0, -3.4, 8.4], "color": "#d8fff0", "energy": 420.0, "radius": 0.5}], shots=[cam(0.0, [0.8, 9.8, 5.0], [-1.0, -6, 2.8], 54, "push", 0.45)])
add('and we can fix everyone."', look=DW, horde=[{"area": [-13, -14, 13, 6], "n": 22, "yaw": 0, "freeze": True, "face": "zombie", "gap": 4.4, "seed": 31}], lights=WK, shots=[cam(0.0, [2, 17, 8.5], [0, -4, 2.8], 52, "push", 0.25)])
add("Everyone.", look=DW, place={"eli": [0, 0, 0]}, lights=[SUNK(2.5, 8, 7, 460)], do=[face("eli", "shock"), face("eli", "teary", 0.35), look("eli", 0.3, 20, 0)], shots=[on(0.0, "eli", "close", 8, amount=0.35)])
# 30-33 Dad
add("I looked at Dad.", look=DW, place={"dadz": [0, -4, 0], "teacher": [-4.6, -7.5, 0], "momz": [4.6, -7.8, 0]}, lights=WK, do=[face("dadz", "zombie_sad"), pose("dadz", {"arms.swing": (5, 9), "torso.pitch": 5}, -0.4, keep=True)] + z("teacher", "zombie", 14) + z("momz", "zombie", 10), shots=[cam(0.0, [0.8, 8.6, 4.4], [0, -4, 4.0], 44, "push", 0.4)])
add("We could bring him back.", look="day", place={"dad": [0, 0, 0], "eli": [3.5, 0.6, 14], "novah": [-3.5, 0.6, -14]}, do=[face("dad", "joy"), face("eli", "happy"), face("novah", "joy"), pose("dad", {"arms.swing": (10, 10), "arms.raise": (30, 30)}, -0.5, "joy", keep=True), look("dad", "w2", 22, 4), {"who": "novah", "do": "wave", "at": 0.1, "side": "r", "face": "joy"}], contacts=[["dad", "eli", 0.0, "end"], ["dad", "novah", 0.0, "end"]],
    shots=[cam(0.0, [0.2, 15.0, 4.6], [0, 0, 3.6], 60, "push", 0.08)])
SHK = lambda ts, a: [look("dadz", t, a * (1 if i % 2 == 0 else -1), 3) for i, t in enumerate(ts)]
add("But Dad was shaking his head.", look=DW, place={"dadz": [0, -4, 0]}, lights=[SUNK(2.5, 6, 8, 600)], do=[face("dadz", "zombie_sad"), pose("dadz", {"arms.swing": (5, 9), "torso.pitch": 4}, -0.4, keep=True)] + SHK([0.05, 0.35, 0.65, 0.95, 1.25], 30), horde=[{"area": [-9, -18, 9, -10], "n": 8, "yaw": 0, "freeze": True, "face": "zombie", "gap": 4.6, "seed": 6}],
    shots=[cam(0.0, [0.6, 5.0, 4.6], [0, -4, 4.3], 44, "push", 0.25)])
add("No.", look=DW, place={"dadz": [0, 0, 0]}, lights=[SUNK(2.2, 7, 7, 380)], do=[face("dadz", "zombie_sad")] + SHK([0.0, 0.26], 16) + [look("dadz", 0.5, 0, 6)], shots=[on(0.0, "dadz", "close", 0, amount=0.5)])
# 34-37 she has a name
add("Then the voice said one more thing.", look=DW, props=[RAD] + HOOD, lights=rl(), place={"eli": [3.3, -6.4, 14], "nova": [-3.3, -6.4, -14]}, do=[face("eli", "worried"), face("nova", "worried"), look("eli", "w2", 12, 8), look("nova", "w2", -12, 8)], shots=[cam(0.0, [0.6, 10.4, 5.2], [0, -3, 4.3], 48, "push", 0.4)])
add('"Nova. It\'s time to come home."', look=DW, place={"nova": [0, 0, 0]}, lights=[SUNK(2.5, 8, 7, 360), RED(-4, 4, 6, 200, blink(200, 0)), BLUE(4, 4, 6, 200, blink(200, 1))], do=[face("nova", "shock"), face("nova", "terror", "w2"), face("nova", "blank", "w4")], shots=[on(0.0, "nova", "close", -4, amount=0.6)])
add("Nobody told them her name.", look=DW, place={"eli": [2.2, -1.0, 20], "nova": [-2.0, 0.4, 0]}, lights=[SUNK(3, 10, 8, 700), RED(-6, 5, 6, 240, blink(240, 0)), BLUE(6, 5, 6, 240, blink(240, 1))], do=[face("eli", "worried"), look("eli", "w1", 24, 0), face("eli", "terror", "w3"), face("nova", "blank")], shots=[cam(0.0, [0.2, 13.0, 4.8], [0.1, 0, 3.8], 50, "push", 0.2)])
add("", dur=1.9, look=DW, place={"nova": [0, -9.0, 0]}, lights=[SUNK(3, 18, 9, 900), RED(-6, 9, 7, 500, blink(500, 0)), BLUE(6, 9, 7, 500, blink(500, 1))], do=[face("nova", "blank"), go("nova", "walk", 0, 12.0, 0.15, stop=False)], horde=[{"area": [-13, -30, 13, -14.5], "n": 22, "walk": [0, 5], "at": 0.45, "face": "zombie_bite", "gap": 4.2, "seed": 14}], shots=[cam(0.0, [0.3, 15.0, 3.0], [0, -8, 4.4], 46, "push", 0.05)])
P["cast"]["zoez"] = "zoe_z"
P["beats"] = B; P["no_holes"] = True
got = ' '.join(b['text'] for b in B if b['text']); assert got == text, (got, text)
json.dump(P, open(CLIP + 'plan.json', 'w'), indent=1); print(len(B), "beats")
