"""dead_home_pt3 plan.json generator (screen-left = +x when the camera is on +y)."""
import json, os, shutil
CLIP = '/home/user/town-story-engine/bounce/clips/dead_home_pt3/'
if not os.path.exists(CLIP + 'plan_orig.json'): shutil.copy(CLIP + 'plan.json', CLIP + 'plan_orig.json')
P = json.load(open(CLIP + 'plan_orig.json'))
text = ' '.join(b['text'] for b in P['beats'] if b['text'].strip())
P['cast'] = {"eli": "eli", "elib": "eli_bit", "nova": "nova_bit", "novah": "nova", "novac": "nova_clean", "dadz": "dad_eli_z", "doc": "dr_vane", "foggz": "fogg_z",
             "fogg": "fogg", "teacher": "teacher_z", "momz": "mom_z", "jaxz": "jax_z", "zoez": "zoe_z", "docz": "doctor_z"}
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
    b = dict(set="hospital", look="ward", place={}, do=[], life=[0, 0]); b.update(k); b["text"] = t; B.append(b)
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
DW, HF, HP, HH, BO, WR = "undead_dawn", "hospital_front", "hospital", "hospital_hall", "hospital_booth", "ward_red"
SUNK = lambda x, y, zz, e, **k: dict({"pos": [x, y, zz], "color": "#ffe0c0", "energy": float(e), "radius": 1.5}, **k)
WHT = lambda x, y, zz, e, **k: dict({"pos": [x, y, zz], "color": "#eefaff", "energy": float(e), "radius": 1.2}, **k)
RED = lambda x, y, zz, e, ks=None: {"pos": [x, y, zz], "color": "#ff3030", "energy": float(e), "radius": 0.9, "keys": ks or []}
def pulse(e, dur=3.2, per=0.9, lo=0.25):
    out, t, k = [], 0.0, 0
    while t < dur + per: out.append([round(t, 3), e if k % 2 == 0 else e * lo]); t += per / 2; k += 1
    return out
def alarm(x=0, y=5, zz=8, e=1500): return [RED(x, y, zz, e, pulse(e))]
def doors(y, nm="exit", a=0.0, **k): return [dict({"prop": "hospital_door", "name": nm, "pos": [s * 2.5, y, 0.0], "yaw": 0}, **k) for s in (1, -1)]
DF, DI = doors(-20.0), doors(-11.0)
CAGE = {"prop": "cage", "name": "cage", "pos": [11.0, -5.5, 0]}
PHOTO = {"prop": "wall_photo", "name": "photo", "pos": [-11.5, -10.95, 3.1]}
BED = {"prop": "hospital_bed", "name": "bed", "pos": [-15.0, 7.5, 0], "yaw": 0}
CAB = {"prop": "medical_cabinet", "name": "cabinet", "pos": [6.5, -10.0, 0]}
LOCK = {"prop": "lock_bar", "name": "bar", "pos": [0, -10.45, 2.35]}
GL = {"prop": "glass_wall", "name": "glass", "pos": [0, 3.0, 0]}
ROOM = DI + [CAGE, PHOTO, BED, CAB]
NOF = ["teacher_z", "ben_z", "zoe_z", "theo_z", "principal_z", "lunchlady_z", "mom_z", "grandma_z", "dex_z", "doctor_z", "pizza_guy_z", "jax_z"]
OUT = lambda n=16, **k: [dict({"area": [-9.5, -27, 9.5, -14.5], "n": n, "yaw": 0, "freeze": True, "face": "zombie", "gap": 3.9, "seed": 12}, **k)]
OL = [SUNK(-5, -13.2, 8.6, 900), SUNK(5, -13.2, 8.6, 900)]
TLK = lambda w, ts, f="talk", g="neutral": [face(w, f if i % 2 == 0 else g, t) for i, t in enumerate(ts)]
# ---- 0-4 the walk, the stop
add("The dead walked us to the hospital.", set=HF, look=DW, props=DF, place={"eli": [2.0, -6.0, 0], "nova": [-2.0, -6.0, 0]}, lights=[SUNK(4, 26, 9, 2200)],
    do=[face("eli", "worried"), face("nova", "worried"), go("eli", "walk", 2.0, 14.0, 0.0, stop=False), go("nova", "walk", -2.0, 14.0, 0.0, stop=False), look("eli", 0.3, 24), look("eli", 0.8, -20)],
    horde=[{"area": [-15, -18, 15, -9], "n": 18, "walk": [0, 5], "gap": 4.2, "seed": 14, "face": "zombie"}, {"area": [-15, -5, -7, 6], "n": 6, "walk": [0, 5], "gap": 4.2, "seed": 3}, {"area": [7, -5, 15, 6], "n": 6, "walk": [0, 5], "gap": 4.2, "seed": 4}],
    shots=[cam(0.0, [0.8, 26.0, 2.8], [0, -10, 8.4], 56, "push", 0.05)])
add("Hundreds of them.", set=HF, look=DW, horde=[{"area": [-34, 5, 34, 62], "n": 100, "walk": [0, -5], "gap": 5.0, "seed": 3}], lights=[SUNK(0, -14, 12, 2600)], shots=[cam(0.0, [2, -12.5, 15.5], [0, 16, 0], 60, "push", 0.12)])
add("But at the front doors,", set=HF, look=DW, props=doors(-20.0, "doors"), place={"eli": [1.9, -9.5, 180], "nova": [-1.9, -9.5, 180]}, lights=[SUNK(4, 6, 9, 1300)], contacts=[["eli", "nova", 0.0, "end"]],
    do=[face("eli", "worried"), face("nova", "worried"), go("eli", "walk", 1.9, -16.0, 0.0, stop=False), go("nova", "walk", -1.9, -16.0, 0.0, stop=False)], shots=[cam(0.0, [4.6, 5.5, 3.6], [0, -20, 6.2], 52, "push", 0.25)])
add("they all stopped.", set=HF, look=DW, horde=[{"area": [-13, -6, 13, 16], "n": 26, "walk": [0, -5], "dist": 2.6, "gap": 4.3, "seed": 21, "face": "zombie"}], lights=[SUNK(-3, -14, 8, 3200)], quake=[["w2", "w2+0.18", 0.035]], shots=[cam(0.0, [1.4, -18.6, 2.4], [0, 2, 4.4], 54, "push", 0.12)])
add("Even Dad.", set=HF, look=DW, place={"dadz": [0, -7.0, 180]}, lights=[SUNK(-2.5, -13.5, 7, 1100)], do=[face("dadz", "zombie_sad"), pose("dadz", {"arms.swing": (5, 9), "torso.pitch": 5}, -0.4, keep=True), pose("dadz", {"rarm.swing": 62, "torso.pitch": 7}, "w1", keep=True)],
    horde=[{"area": [-12, 0, 12, 12], "n": 14, "yaw": 180, "freeze": True, "face": "zombie", "gap": 4.4, "seed": 8}], shots=[cam(0.0, [0.7, -14.8, 4.7], [0, -7, 4.4], 42, "push", 0.35)])
# ---- 5-10 the doctor, the mailman, the drop
add("Inside, a doctor was waiting.", props=ROOM, place={"doc": [5.2, 0.0, 28]}, lights=[WHT(0, 8, 8, 700), RED(12, -2, 8, 160)], do=[face("doc", "neutral"), pose("doc", {"arms.swing": (52, 56), "arms.twist": (56, 58)}, -0.5, keep=True), face("doc", "smug", "w3")],
    shots=[cam(0.0, [-1.6, 9.8, 4.6], [6.2, -2.4, 4.0], 48, "push", 0.4)])
add('"Hello, Nova."', props=ROOM, place={"doc": [5.2, 0.0, 20]}, lights=[WHT(2, 6, 7, 330)], do=[face("doc", "smug"), look("doc", 0.0, 0, 4)] + TLK("doc", [0.08, 0.42], "talk", "smug") + [face("doc", "talk", "w1"), face("doc", "smug", "w1+0.34"), look("doc", "w1", 0, 0)], shots=[cam(0.0, [2.6, 7.2, 4.8], [5.2, 0, 4.7], 32, "push", 0.5)])
add("Behind him, in a cage, was our mailman.", props=ROOM, place={"doc": [6.0, 0.6, 30], "foggz": [11.0, -5.4, 38]}, lights=[WHT(4, 7, 8, 520), WHT(8.6, 0.2, 7.5, 520)], do=[face("doc", "smug"), pose("doc", {"arms.swing": (52, 56), "arms.twist": (56, 58)}, -0.5, keep=True), look("doc", "w1", 30, 0)] + z("foggz", "zombie_bite", 66) + [look("foggz", "w3", 18, 0), look("foggz", "w5", -18, 0)],
    quake=[["w4", "w4+0.15", 0.05], ["w6", "w6+0.15", 0.05]], shots=[cam(0.0, [1.4, 9.4, 5.0], [9.0, -4, 4.2], 50, "push", 0.12), cam("w4", [9.75, 2.2, 4.8], [11.0, -5.4, 4.3], 46, "push", 0.3)])
add("The doctor gave him", props=[dict(CAGE, name="bars", yaw=90), CAB], place={"doc": [15.0, -5.3, 90], "foggz": [10.9, -5.5, -62]}, lights=[WHT(13.5, 3, 8, 620), {"pos": [12.9, -4.0, 6.6], "color": "#7dffb0", "energy": 120.0, "radius": 0.4}], contacts=[["doc", "foggz", 0.0, "end"]],
    do=[face("doc", "smug"), {"who": "doc", "do": "hold", "item": "vial", "at": 0.0}, pose("doc", {"rarm.swing": 40}, -0.4, keep=True), pose("doc", {"rarm.swing": 100, "torso.pitch": 3}, 0.25, keep=True), look("doc", 0.0, -30, 0)] + z("foggz", "zombie", 14) + [look("foggz", 0.4, 0, -6)],
    shots=[cam(0.0, [14.4, 5.8, 5.2], [13.0, -5.3, 4.4], 54, "push", 0.2)])
VI = {"prop": "vial", "name": "medicine", "pos": [11.0, -3.7, 6.55], "path": [[0.0, 11.0, -3.7, 0, 6.9, 165], [0.25, 11.0, -3.7, 0, 6.9, 180], ["w1+0.5", 11.0, -3.7, 0, 6.9, 180]]}
add("one drop.", props=[dict(CAGE, name="bars", pos=[11.55, -6.4, 0]), VI, {"prop": "drop", "name": "drop", "pos": [11.0, -3.7, 5.2], "show": 0.12, "hide": "w1+0.34", "path": [[0.0, 11.0, -3.7, 0, 5.1], ["w1", 11.0, -3.7, 0, 5.0], ["w1+0.34", 11.0, -3.9, 0, 3.9]]}],
    place={"foggz": [11.0, -5.2, 0]}, lights=[WHT(8, 2, 8, 380), {"pos": [11.0, -2.8, 6.0], "color": "#7dffb0", "energy": 90.0, "radius": 0.4}], do=z("foggz", "zombie", 4) + [face("foggz", "zombie_bite", 0.1), look("foggz", 0.0, 0, -20), face("foggz", "zombie", "w1+0.36")], shots=[cam(0.0, [11.4, 1.8, 4.9], [11.0, -5, 5.1], 40, "push", 0.12)])
add("Ten seconds later, he blinked.", props=[dict(CAGE, name="bars", pos=[11.75, -5.5, 0]), CAB], place={"foggz": [11.0, -5.2, 24], "fogg": [11.0, -5.2, 24]}, contacts=[["foggz", "fogg", 0.0, "end"]], lights=[WHT(8.5, 2, 8, 520), {"pos": [11, -2.0, 5.0], "color": "#7dffb0", "energy": 0.0, "radius": 0.6, "keys": [[0.0, 0.0], ["w3", 20.0], ["w4", 900.0], ["w4+0.4", 0.0]]}],
    do=z("foggz", "zombie", 8) + [look("foggz", 0.2, 26, 6), look("foggz", 0.45, -24, 4), look("foggz", 0.7, 20, 8), look("foggz", 0.95, -14, 10), {"who": "foggz", "do": "hide", "at": "w4"}, {"who": "fogg", "do": "show", "at": "w4"}, face("fogg", "blank", "w4"), face("fogg", "shock", "w4+0.3")],
    not_shown={"ten": "the wait", "seconds": "the wait"}, shots=[cam(0.0, [8.8, 3.0, 4.8], [10.9, -5, 4.4], 38, "push", 0.45)])
add('"Where am I?"', props=[dict(CAGE, name="bars")], place={"fogg": [11.2, -7.0, 6]}, lights=[WHT(8.5, 2, 8, 620)], do=[face("fogg", "worried"), face("fogg", "talk", 0.1), face("fogg", "worried", "w2+0.3"), look("fogg", 0.05, 22, 0), look("fogg", "w2", -20, 0)], shots=[cam(0.0, [10.8, -2.2, 4.8], [11.2, -7.0, 4.5], 50, "push", 0.1)])
# ---- 11-16 all of her
KN = dict(props=ROOM, place={"eli": [-1.6, 1.2, -18], "nova": [1.9, 1.2, -18]})
add("It worked.", **KN, lights=[WHT(2, 9, 8, 760)], do=[face("eli", "shock"), face("nova", "happy"), face("eli", "joy", "w1"), face("nova", "joy", "w1"), look("eli", "w1", -26, 0), look("nova", "w1", 26, 0)], shots=[cam(0.0, [3.4, 11.4, 4.8], [0.1, 1, 4.0], 54, "push", 0.18)])
add("We could save Dad.", props=DI, place={"dadz": [-3.2, -13.0, 0]}, horde=OUT(8, keep=[[-2.4, -13, 5.0]], area=[-9.5, -28, 9.5, -17]), lights=[WHT(0, -5, 8, 260), SUNK(-1.0, -12.0, 7.0, 900)], do=[face("dadz", "zombie_sad"), pose("dadz", {"rarm.swing": 88, "rarm.raise": 6, "larm.swing": 4, "torso.pitch": 3}, -0.4, keep=True), look("dadz", "w3", -10, 2)], not_shown={"save": "the wish"},
    shots=[cam(0.0, [-1.6, -2.2, 4.9], [-3.0, -12, 4.3], 44, "push", 0.35)])
add('"How much do you need from her?" I asked.', props=ROOM, place={"eli": [-1.9, 1.0, -28], "nova": [2.2, 0.4, -20]}, lights=[WHT(3, 9, 8, 760)], do=[face("eli", "worried"), face("nova", "worried"), pose("eli", {"rarm.swing": 26, "rarm.raise": 40}, "w1", keep=True), look("nova", "w3", 26, 0)] + TLK("eli", [0.05, 0.3, 0.45, 0.7, 0.85, 1.1], "talk", "worried") + [face("nova", "shock", "w6")],
    shots=[cam(0.0, [4.2, 10.6, 4.8], [0.2, 0.8, 4.0], 54, "push", 0.25)])
add("The doctor stopped smiling.", props=ROOM, place={"doc": [5.2, 0.0, 20]}, lights=[WHT(2, 6, 7, 330, keys=[[0.0, 330.0], ["w2", 330.0], ["w3+0.3", 120.0]])], do=[face("doc", "smug"), face("doc", "blank", "w2+0.12"), look("doc", 0.0, 0, 0), look("doc", "w2+0.12", 0, 9)], not_shown={"smiling": "the smile drops"}, shots=[cam(0.0, [2.9, 6.6, 4.7], [5.2, 0, 4.7], 32, "push", 0.45)])
add('"All of her."', props=ROOM, place={"doc": [5.2, 0.0, 14]}, lights=[WHT(8.6, 3.4, 2.2, 120), RED(1.5, 3, 5, 110)], do=[face("doc", "blank"), look("doc", 0.0, 0, 10)] + TLK("doc", [0.05, 0.3, 0.45, 0.72], "talk", "blank"), shots=[cam(0.0, [4.4, 5.0, 3.6], [5.2, 0, 4.7], 32, "push", 0.4)])
# ---- 17-23 the photo
add("Then I saw the photo on the wall.", props=ROOM, place={"eli": [-8.0, -5.6, 0]}, lights=[WHT(-5, 3, 8, 620), WHT(-10.6, -7.6, 8, 220)], do=[face("eli", "worried"), look("eli", "w2", -42, 0), face("eli", "shock", "w4")], shots=[cam(0.0, [-7.6, 6.2, 4.9], [-9.7, -8, 4.5], 44, "push", 0.4)])
PL = [WHT(-9.5, -5.5, 7.5, 260)]
add("Nova.", props=[dict(PHOTO, name="picture")], lights=PL, shots=[cam(0.0, [-11.0, -5.2, 5.4], [-11.5, -10.9, 5.2], 40, "push", 0.25)])
FLB = [{"prop": "hospital_bed", "name": "bed", "pos": [11.0, -9.0, 0], "yaw": 90}, {"prop": "medical_cabinet", "name": "cabinet", "pos": [6.5, -10, 0]}]
FLL = [{"pos": [7, -1, 8], "color": "#fff2dc", "energy": 900.0, "radius": 1.2}]
SITN = [{"who": "novah", "do": "sit", "quiet": True, "on": "floor", "at": -0.8, "face": "worried"}, face("novah", "worried")]
add("In this hospital.", look={"sat": 0.35}, props=FLB, lights=FLL, place={"novah": [8.6, -6.6, 0], "doc": [12.9, -5.2, 34]}, do=SITN + [look("novah", 0.0, 0, 0), look("novah", 0.35, 28, -10), face("doc", "smug"), pose("doc", {"arms.swing": (6, 6)}, -0.4, keep=True)], shots=[cam(0.0, [9.6, 7.0, 4.6], [10.4, -7, 3.5], 52, "push", 0.25)])
add("The day before it started.", props=[dict(PHOTO, name="picture")], lights=PL, not_shown={"day": "SUNDAY under the photo"}, shots=[cam(0.0, [-11.3, -6.6, 4.7], [-11.5, -10.9, 4.35], 32, "push", 0.55)])
add('"That was never a bite," he said.', props=ROOM, place={"doc": [4.6, -0.6, 14], "nova": [0.4, 1.0, 0]}, lights=[WHT(2, 8, 8, 640)], do=[face("doc", "smug"), look("doc", 0.0, 22, 4), pose("doc", {"rarm.swing": 78, "rarm.raise": -16}, "w1", keep=True), pose("nova", {"rarm.swing": 48, "rarm.raise": 14}, "w3", keep=True), face("nova", "worried"), look("nova", "w3", -22, 16), face("nova", "shock", "w4"), ] + TLK("doc", [0.05, 0.3, 0.42, 0.7, 0.85, 1.15], "talk", "smug"),
    shots=[cam(0.0, [1.8, 11.4, 4.7], [2.4, 0, 3.9], 52, "push", 0.22)])
add('"That\'s where we put it in."', look={"sat": 0.35}, props=FLB, lights=FLL + [WHT(12, 0, 8, 500)], place={"novac": [9.4, -5.8, 0], "doc": [13.9, -7.3, 90]}, contacts=[["doc", "novac", 0.0, "end"]],
    do=[{"who": "novac", "do": "sit", "quiet": True, "on": "floor", "at": -0.8, "face": "terror"}, face("novac", "terror"), look("novac", 0.0, 26, 0), face("doc", "smug"), {"who": "doc", "do": "hold", "item": "syringe", "at": 0.0}, pose("doc", {"rarm.swing": 84, "torso.pitch": 2}, -0.4, keep=True), pose("doc", {"rarm.swing": 60, "torso.pitch": 8}, "w4", keep=True), look("doc", 0.0, -34, 8), face("novac", "scream", "w4+0.1")],
    shots=[cam(0.0, [11.6, 6.4, 4.8], [11.6, -6, 3.4], 52, "push", 0.2)])
add("My sister was the first one.", props=DI, place={"nova": [0, -5.4, 0]}, horde=OUT(18), lights=OL + [WHT(2.5, 2.5, 7.5, 380)], do=[face("nova", "sad"), look("nova", 0.0, 0, 14), face("nova", "blank", "w4"), look("nova", "w4", 0, 0)], shots=[cam(0.0, [0.5, 6.4, 5.0], [0, -7, 4.8], 48, "push", 0.3)])
# ---- 24-32 glass
add("The doors locked.", look=WR, props=doors(-11.0, "doors") + [dict(LOCK, path=[[0.0, 0, -10.45, 0, 7.4], ["w2-0.18", 0, -10.45, 0, 7.4], ["w2+0.06", 0, -10.45, 0, 2.35]])], horde=OUT(14), lights=OL + [RED(0, -4, 8, 1100, [[0.0, 0.0], ["w2", 0.0], ["w2+0.06", 1500.0], ["w2+0.5", 400.0]])], quake=[["w2+0.06", "w2+0.3", 0.08]], shots=[cam(0.0, [1.2, 3.0, 4.4], [0, -11, 4.5], 52, "push", 0.25)])
add("They put Nova behind glass.", set=BO, props=[dict(GL, name="pane", path=[[0.0, 0, 3.0, 0, 8.6], ["w3", 0, 3.0, 0, 8.6], ["w4", 0, 3.0, 0, 0.0]])], place={"nova": [0.2, -0.6, 0], "doc": [-3.0, 5.4, -14]}, lights=[WHT(3, 9, 8, 420), RED(-4, 7, 7, 200, pulse(200))], do=[face("nova", "worried"), face("nova", "scream", "w3"), {"who": "nova", "do": "shock", "at": "w3"}, face("doc", "smug"), pose("doc", {"arms.swing": (52, 56), "arms.twist": (56, 58)}, -0.5, keep=True)],
    quake=[["w4", "w4+0.2", 0.06]], shots=[cam(0.0, [0.2, 15.4, 4.6], [-0.9, 1, 4.1], 52, "push", 0.14)])
RM2 = [dict(GL, name="wall", pos=[0, 1.0, 0], yaw=180)]
HIT = lambda ts: [q for t in ts for q in (pose("eli", {"arms.swing": (150, 150), "arms.raise": (12, 12), "torso.pitch": -6}, plus(t, -0.2), keep=True), pose("eli", {"arms.swing": (88, 88), "arms.raise": (8, 8), "torso.pitch": 12}, t, keep=True))]
add("I hit it with everything I had.", look=WR, props=RM2, place={"eli": [0, 3.4, 180]}, lights=[WHT(-3, -3, 8, 520)] + alarm(5, 8, 8, 900), do=[face("eli", "furious"), pose("eli", {"arms.swing": (150, 150), "arms.raise": (12, 12)}, -0.4, keep=True)] + HIT(["w1", "w4", "w6"]) + [face("eli", "scream", "w4")], quake=[[t, t + "+0.16", 0.07] for t in ("w1", "w4", "w6")], shots=[cam(0.0, [0.8, -6.4, 4.4], [0, 3, 4.2], 46, "push", 0.3)])
add("It didn't even crack.", look=WR, props=RM2, place={"eli": [0, 2.75, 180]}, lights=[WHT(-3, -3, 8, 420)] + alarm(5, 8, 8, 700), do=[face("eli", "teary"), pose("eli", {"arms.swing": (92, 92), "arms.raise": (10, 10), "torso.pitch": 4}, -0.4, keep=True), pose("eli", {"arms.swing": (70, 70), "torso.pitch": 9}, "w3", keep=True), look("eli", "w3", 0, 3)], shots=[cam(0.0, [-0.6, -3.6, 4.7], [0, 2.7, 4.3], 42, "push", 0.2)])
add("Then, outside,", look=WR, props=[], place={"eli": [0, 1.0, 14]}, lights=[WHT(3, 7, 7, 300)] + alarm(-4, 6, 8, 700), do=[face("eli", "sad"), look("eli", 0.0, 0, 14), look("eli", "w1", 30, -4), face("eli", "shock", "w1")], not_shown={"outside": "Eli hears it; next shot is outside"}, shots=[on(0.0, "eli", "close", 6, amount=0.3)])
LD = doors(-11.0) + [LOCK]
DKN = ["w0+0.02", "w1", "w1+0.36"]
add("three knocks.", look=WR, props=LD, place={"dadz": [-3.1, -13.2, 0]}, horde=OUT(10, area=[-9.5, -28, 9.5, -17.4], keep=[[-2.4, -13.4, 5.0]]), lights=OL + alarm(0, -4, 8, 500) + [SUNK(-1.0, -12.2, 7.0, 1000)], do=[face("dadz", "zombie_sad")] + knock("dadz", DKN, up=118, hit=90), quake=[[t, plus(t, .1), 0.03] for t in DKN], shots=[cam(0.0, [-1.2, -2.0, 5.2], [-2.4, -12, 4.5], 44, "push", 0.15)])
add("Dad's knock.", look=WR, props=doors(-11.0), place={"dadz": [-2.6, -12.9, 0]}, horde=OUT(8, area=[-9.5, -28, 9.5, -17.4], keep=[[-2.4, -13.4, 5.0]]), lights=[SUNK(-1.4, -12.0, 7.0, 800), WHT(-2, -5, 7, 160)], do=[face("dadz", "zombie_sad"), pose("dadz", {"rarm.swing": 90, "torso.pitch": 4}, -0.4, keep=True), look("dadz", 0.4, 0, 6)], shots=[cam(0.0, [-2.2, -5.2, 4.8], [-2.6, -12.8, 4.7], 36, "push", 0.4)])
BX = dict(set=BO, look=WR)
BLT = [WHT(2.5, 8, 7.5, 420), WHT(0, 1.2, 8, 160), RED(-5, 6, 7, 300, pulse(300))]
add("Nova put her hand on the glass.", **BX, props=[GL], place={"nova": [0.8, 0.9, 0]}, lights=BLT, do=[face("nova", "teary"), look("nova", 0.0, 0, 10), look("nova", "w2", 0, 0), pose("nova", {"rarm.swing": 96, "rarm.raise": 4, "torso.pitch": 3}, "w3", keep=True)], shots=[cam(0.0, [0.4, 10.4, 4.8], [1.4, 0.8, 4.2], 44, "push", 0.25)])
NKN = ["w0+0.04", "w1", "w1+0.36"]
add("And she knocked back.", **BX, props=[GL], place={"nova": [0.8, 0.9, 0]}, lights=BLT, do=[face("nova", "blank")] + knock("nova", ["w2", "w2+0.42"], up=120, hit=94), quake=[["w2", "w2+0.1", 0.03], ["w2+0.42", "w2+0.52", 0.03]], shots=[cam(0.0, [-0.6, 8.8, 4.7], [1.5, 0.8, 4.4], 44, "push", 0.2)])
add("Three times.", **BX, props=[GL], place={"nova": [0.8, 0.9, 0]}, lights=BLT, do=[face("nova", "blank"), face("nova", "furious", "w1")] + knock("nova", NKN, up=120, hit=94), quake=[[t, plus(t, .1), 0.05] for t in NKN], shots=[cam(0.0, [0.6, 8.0, 4.9], [1.6, 0.8, 4.6], 40, "push", 0.25)])
# ---- 33-36 they all knock
add("So did they.", look=WR, props=LD, horde=[{"area": [-4.4, -13.6, 4.6, -13.4], "n": 3, "yaw": 0, "freeze": True, "face": "zombie_bite", "gap": 3.9, "seed": 5, "knock": [0.05, "w2"]}] + OUT(12, area=[-9.5, -28, 9.5, -18.4], knock=[0.05, "w2"]), lights=OL + alarm(0, -4, 8, 700), quake=[[0.05, 0.16, 0.08], ["w2", "w2+0.12", 0.11]], shots=[cam(0.0, [0.4, 1.6, 4.8], [0, -11, 4.8], 50, "push", 0.18)])
add("All of them.", set=HF, look=DW, props=DF, horde=[{"area": [-30, 2, 30, 56], "n": 90, "yaw": 180, "freeze": True, "face": "zombie_bite", "gap": 5.0, "seed": 3, "knock": [0.05, "w2"]}], lights=[SUNK(0, -14, 12, 2600)], quake=[[0.05, 0.16, 0.05], ["w2", "w2+0.12", 0.06]], shots=[cam(0.0, [2, -12.5, 13.5], [0, 16, 0], 60, "push", 0.1)])
add("The whole hospital", set=HF, look=DW, props=DF, horde=[{"area": [-20, -14, 20, 8], "n": 34, "yaw": 180, "freeze": True, "gap": 4.8, "seed": 9, "knock": ["w1", "w2+0.2"]}], lights=[SUNK(6, 22, 12, 2200)], fx=[{"kind": "dust", "at": "w1", "pos": [x, -18.5, 12.0], "n": 8, "spread": 4.0, "size": 0.8} for x in (-9, 9)], quake=[["w1", "w2", 0.16], ["w2", "w2+0.5", 0.26]], shots=[cam(0.0, [2.4, 25.0, 6.0], [0, -20, 12.0], 62, "push", 0.12)])
CF = dict(CAGE, path=[[0.0, 11.0, -5.5, 0, 0.0, 0], [0.12, 11.0, -5.5, 0, 0.0, 3], [0.6, 11.0, -3.0, 0, 0.5, -86]])
add("shook.", look=WR, props=doors(-11.0) + [LOCK, CAB, dict(CF, name="cage")], place={"fogg": [7.4, -3.0, 20]}, horde=OUT(12), lights=OL + alarm(6, 4, 8, 1500) + [WHT(6, 6, 8, 300)], do=[face("fogg", "terror"), {"who": "fogg", "do": "shock", "at": 0.1}], fx=[{"kind": "dust", "at": 0.1, "pos": [x, -4, 10.4], "n": 10, "spread": 3.0, "size": 0.7} for x in (2, 9)], quake=[[0.0, 0.9, 0.3]], shots=[cam(0.0, [5.0, 9.0, 4.8], [7.4, -5, 4.0], 58, "push", 0.12)])
def fall(t, tw=0): return [{"prop": "hospital_door", "name": "doors", "pos": [s * 2.5, -11.0, 0.0], "path": [[0.0, s * 2.5, -11.0, 0, 0.0, 0], [plus(t, -0.5), s * 2.5, -11.0, 0, 0.0, 3], [plus(t, -0.38), s * 2.5, -11.0, 0, 0.0, -2], [plus(t, -0.24), s * 2.5, -11.0, 0, 0.0, -8 - 4 * (s > 0)], [plus(t, 0.08 + 0.05 * (s > 0)), s * 2.5, -10.8, 0, 0.18, -88]]} for s in (1, -1)]
add("And the doors came down.", look=WR, props=fall("w4") + [dict(LOCK, path=[[0.0, 0, -10.45, 0, 2.35], ["w4-0.24", 0, -10.3, 0, 2.35], ["w4+0.1", 1.0, -5.4, 24, 0.0]])], horde=[{"area": [-3.9, -27, 4.1, -16.0], "n": 8, "walk": [0, 10], "at": "w4-0.1", "gait": "run", "gap": 4.0, "seed": 5, "face": "zombie_bite"}], lights=OL + alarm(0, 2, 9, 1400) + [WHT(3, 5, 8, 260)],
    fx=[{"kind": "dust", "at": "w4+0.08", "pos": [x, -4.5, 0.3], "n": 14, "spread": 5.0, "size": 1.0} for x in (-3, 3)] + [{"kind": "flakes", "at": "w4+0.08", "pos": [0, -5, 0.6], "n": 60, "colors": ["#d9f2ff", "#b7def0", "#ffffff"], "size": 0.5, "spread": 7.0, "dur": 1.0, "up": 0.8}], quake=[["w0", "w3", 0.05], ["w4+0.06", "w4+0.4", 0.16]], shots=[cam(0.0, [1.4, 6.5, 3.6], [0, -11, 4.6], 56, "push", 0.12)])
# ---- 37-41 the run
add("I grabbed Nova,", **BX, props=[dict(GL, hide=0.16)] + [{"name": "frame", "pos": [x, 3.0, 0], "size": [0.4, 0.5, 9.0], "color": "#9fb0ba"} for x in (-4.5, 4.5)], place={"nova": [1.6, -0.4, 0], "eli": [-2.2, 5.4, 22]}, contacts=[["eli", "nova", 0.0, "end"]], lights=[WHT(2.5, 11, 7.5, 620), RED(-5, 6, 7, 400, pulse(400))],
    do=[face("nova", "terror"), face("eli", "furious"), look("eli", 0.0, 24, 0), pose("eli", {"rarm.raise": 68, "rarm.swing": -8, "torso.pitch": 4}, "w1-0.1", keep=True), go("nova", "run", 1.9, 4.2, 0.25, stop=True), look("nova", 0.6, -24, 0)], fx=[{"kind": "flakes", "at": 0.16, "pos": [x, 3.2, zz], "n": 34, "colors": ["#d9f2ff", "#b7def0", "#ffffff", "#8fc4dc"], "size": 0.5, "spread": 5.0, "dur": 1.0, "up": 0.5} for x, zz in ((-2.8, 6.5), (0.2, 7.5), (3.0, 6.0))], quake=[[0.16, 0.45, 0.12]], shots=[cam(0.0, [-0.2, 17.0, 4.6], [-0.5, 3, 4.0], 52, "push", 0.12)])
RUNL = [WHT(1.5, 10, 7.5, 420), RED(0, 2, 8, 900, pulse(900, per=0.6))]
add("and we ran.", set=HH, look=WR, place={"eli": [1.8, -14.0, 0], "nova": [-1.8, -13.4, 0]}, contacts=[["eli", "nova", 0.0, "end"]], lights=RUNL, do=[face("eli", "terror"), face("nova", "scream"), go("eli", "run", 1.8, 14.0, 0.0, stop=False), go("nova", "run", -1.8, 14.4, 0.0, stop=False)], horde=[{"area": [-4, -42, 4.2, -24], "n": 9, "walk": [0, 9], "gait": "run", "gap": 4.0, "seed": 6, "face": "zombie_bite"}], shots=[cam(0.0, [0.4, 13.6, 2.8], [0, -10, 4.4], 56, "push", 0.05)])
add("We almost made it.", set=HH, look=WR, place={"eli": [1.7, -11.0, 0], "nova": [-1.9, -9.6, 0]}, contacts=[["eli", "nova", 0.0, "end"]], lights=RUNL + [SUNK(0, 14, 7, 600, keys=[[0.0, 200.0], ["w3", 1500.0]])], do=[face("eli", "worried"), face("nova", "worried"), face("eli", "happy", "w2"), face("nova", "happy", "w2"), go("eli", "run", 1.7, 9.5, 0.0, stop=False), go("nova", "run", -1.9, 10.9, 0.0, stop=False)], not_shown={"made": "the light of the exit on their faces"}, shots=[cam(0.0, [0.0, 22.0, 4.4], [0, -4, 4.1], 44, "push", 0.05)])
FOG = {"rarm.swing": 88, "rarm.raise": -10, "larm.swing": 30, "torso.pitch": 8}
add("Then a hand grabbed my arm.", set=HH, look=WR, place={"eli": [-0.8, 0.0, 0], "fogg": [5.6, -2.6, 70]}, contacts=[["eli", "fogg", 0.0, "end"]], lights=[WHT(1.5, 9, 7.5, 420)] + alarm(-3, 3, 8, 700), do=[go("eli", "run", -0.8, 1.6, 0.0, stop=True), face("eli", "worried"), pose("fogg", FOG, -0.3, keep=True), face("fogg", "blank"), go("fogg", "walk", 2.6, -1.0, "w2-0.1", stop=True), pose("fogg", FOG, "w3+0.05", keep=True), pose("eli", {"rarm.raise": 34, "rarm.swing": 10, "torso.pitch": -5, "larm.raise": 20}, "w3+0.05", keep=True), face("eli", "scream", "w3+0.05"), look("eli", "w4", 34, 0)], quake=[["w3", "w3+0.2", 0.09]], not_shown={},
    shots=[cam(0.0, [0.0, 11.6, 4.5], [0.5, 0.4, 4.0], 50, "push", 0.2)])
FL = [WHT(-2.0, 6, 7, 330)]
add("It was the mailman.", set=HH, look=WR, place={"fogg": [0, 0, 0]}, lights=FL + alarm(4, 3, 8, 500), do=[face("fogg", "blank"), pose("fogg", {"rarm.swing": 66, "torso.pitch": 6}, -0.4, keep=True), look("fogg", 0.0, 0, 16), look("fogg", "w3", 0, 0), face("fogg", "sad", "w3")], shots=[cam(0.0, [0.5, 6.8, 4.6], [0, 0, 4.4], 38, "push", 0.35)])
add("The cure didn't last.", set=HH, look=WR, place={"fogg": [0, 0, 0], "foggz": [0, 0, 0]}, contacts=[["fogg", "foggz", 0.0, "end"]], lights=[WHT(-2.0, 6, 7, 330, keys=[[0.0, 330.0], ["w2+0.1", 330.0], ["w2+0.16", 20.0], ["w2+0.24", 330.0], ["w3-0.02", 330.0], ["w3+0.02", 0.0], ["w3+0.1", 330.0]]), {"pos": [0, 3.5, 5], "color": "#7dffb0", "energy": 0.0, "radius": 0.5, "keys": [[0.0, 0.0], ["w3-0.1", 0.0], ["w3+0.04", 420.0], ["w3+0.5", 60.0]]}],
    do=[face("fogg", "sad"), pose("fogg", {"arms.swing": (20, 30), "torso.pitch": 4}, -0.4, keep=True), look("fogg", 0.2, 14, 8), look("fogg", 0.45, -14, 10), look("fogg", 0.7, 0, 20), {"who": "fogg", "do": "hide", "at": "w3+0.04"}, {"who": "foggz", "do": "show", "at": "w3+0.04"}] + z("foggz", "zombie_bite", 78) + [look("foggz", "w3+0.04", 0, -4)], not_shown={"cure": "the green light leaving the mailman"}, shots=[cam(0.0, [0.4, 7.4, 4.7], [0, 0, 4.4], 40, "push", 0.4)])
# ---- 42-46 ten
add("Nova looked at my arm.", set=HH, look=WR, place={"nova": [-2.0, 1.0, -24], "elib": [2.0, 0.4, 18]}, lights=[WHT(0, 9, 7.5, 480)] + alarm(4, 5, 8, 500), do=[face("nova", "worried"), look("nova", "w1", -26, 16), face("nova", "shock", "w4"), face("elib", "pain"), pose("elib", {"rarm.swing": 46, "rarm.raise": 16, "larm.swing": 18}, 0.1, "pain", keep=True), look("elib", "w2", 0, 14)], shots=[cam(0.0, [0.2, 12.6, 4.6], [0, 0.6, 3.9], 52, "push", 0.18)])
add("A bite.", set=HH, look=WR, place={"elib": [0, 0, 0]}, lights=[WHT(2.5, 6, 6, 300), RED(-3, 4, 6, 160, pulse(160))], do=[face("elib", "shock"), pose("elib", {"rarm.swing": 12, "rarm.raise": 20}, -0.4, keep=True), look("elib", 0.0, -18, 18)], shots=[cam(0.0, [2.6, 5.6, 3.9], [1.3, 0, 3.2], 36, "push", 0.5)])
add("And she started to count.", set=HH, look=WR, place={"nova": [0, 0, 0]}, lights=[WHT(2.5, 7, 7, 330), RED(-4, 4, 6, 260, pulse(260))], do=[face("nova", "worried"), face("nova", "teary", "w2"), look("nova", 0.0, 8, 8), look("nova", "w2", 0, 0), face("nova", "talk", "w4")], not_shown={"count": "she says the first number next"}, shots=[on(0.0, "nova", "close", -5, amount=0.45)])
add('"Ten."', set=HH, look=WR, place={"nova": [0, 0, 0]}, lights=[WHT(2.5, 7, 7, 300), RED(-4, 4, 6, 260, pulse(260))], do=[face("nova", "cry"), face("nova", "talk", 0.04), face("nova", "cry", 0.42)], shots=[on(0.0, "nova", "xclose", -3, amount=0.2)])
add("", dur=1.7, set=HH, look=WR, place={"elib": [0, 0, 0]}, lights=[WHT(2.5, 7, 7, 330, keys=[[0.0, 330.0], [0.9, 330.0], [1.0, 40.0], [1.08, 300.0], [1.25, 300.0], [1.32, 0.0]]), RED(-4, 4, 6, 260, [[0.0, 260.0], [1.25, 200.0], [1.4, 0.0]])], do=[face("elib", "terror"), look("elib", 0.0, 0, 10), look("elib", 0.35, 0, 0), face("elib", "blank", 1.02)], horde=[{"area": [-4, -30, 4.2, -18], "n": 6, "walk": [0, 5], "gap": 4.0, "seed": 6}], shots=[on(0.0, "elib", "close", 4, amount=0.6)])
for b in B:                                        # colour-drained flashbacks keep the ward's light
    if isinstance(b["look"], dict): b["look"] = "ward_past"
    for h_ in b.get("horde", []): h_.setdefault("avatars", NOF)
P["beats"] = B; P["no_holes"] = True
got = ' '.join(b['text'] for b in B if b['text']); assert got == text, (got, text)
json.dump(P, open(CLIP + 'plan.json', 'w'), indent=1); print(len(B), "beats")
