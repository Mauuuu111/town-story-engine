"""Kaiju fights and super powers for plan.json (made for zero_power, 2026-12-15). Used by plan_story.build_beat.

BEAT KEYS
  "beasts": [{"id": "m", "at": [x, y, yaw], "scale": 28, "show": "w0", "hide": "w9",
              "walk": [["w1", x, y], ...], "step": 0.8 (s per step), "turn": false (face the walk direction),
              "poses": [["w0", "idle"], ["w3", "roar", 0.3 (blend s)], ...]   (names in BEAST_POSES or a dict
                        {"arm_R": [rx, ry, rz], ..., "lean": deg forward}),
              "move": [{"t": "w5", "x":.., "y":.., "z":.., "yaw":.., "lean":.., "ease": "in|out|smooth|lin"}],
                      (root keys that take over from the walk: knock-backs, launches; missing values carry over)
              "scale_keys": [["w9", 1.0], ["w11", 0.01]],
              "grab": {"who": "nora", "at": "w4", "until": "w9" (then she falls), "side": "R"},
              "stomp": true (sfx + dust + camera quake on every footfall), "quake": 0.03}]
  "air":     {"remy": 12}            hero starts the beat this high (root z), bobbing
  "powers":  {"remy": {"aura": 1.0, "hair": true}}   aura on from the start (0..1), gold hair from the start
  "statues": {"titan": {"statue": "stone"|"gold"|null, "scale": 1.6, "pose": "flex_r", "base": 4.0}}
             frozen in a pose, recoloured, scaled, on a pedestal "base" studs high (a box is added)
  "glows":   [{"shape": "beam"|"orb"|"ring", ...}]  raw glow props (see add_glow)
  "quake":   [["w0", "w4", 0.03], ...]   camera shake on every shot of the beat inside the window

VERBS ({"who": ..., "do": ..., "at": ...})
  float   {"h": 12, "dur": 0.8}              rise (or sink) to h studs, eased, then bob
  aura    {"v": 1.0, "dur": 0.35, "big": true}  aura grows to v (0 = off); big: gold flash + shockwave + powerup sfx
  ssj     {}                                 hair turns gold at "at"
  dash    {"to": [x, y, z] | "m:face", "dur": 0.3, "boom": true}  fist-first flight to a point / beast part
  punch   {"target": [x, y, z] | "m:face", "side": "r", "big": true}   jab with impact + hit sfx
  flurry  {"target": .., "n": 10, "dur": 1.0}   alternating jabs, an impact on every hit
  beam    {"to": [x, y, z] | "m:chest", "until": "w9", "charge": 0.35}  both hands out, charge orb, beam
  launch  {"to": [x, y], "h": 20, "dur": 1.0, "spin": 2, "gone": true}  thrown through the air (swatted)
  bow     {"deg": 45}
  Beast part targets: "<id>:face" | ":chest" | ":belly" | ":paw_R" | ":paw_L" | ":top" (above the head)
"""
import math
import random

import act as A

K = 1 / 12.0

# pivot positions of the beast at scale 1 (must match render/creatures.py beast)
PIV = {"arm_L": (-2.7, 0.8, 6.3), "arm_R": (2.7, 0.8, 6.3), "leg_L": (-1.05, -0.2, 3.1),
       "leg_R": (1.05, -0.2, 3.1), "head": (0, 1.9, 6.95)}
PARTS = {"face": ("head", (0, 2.0, 0.6)), "chest": (None, (0, 1.6, 5.6)), "belly": (None, (0, 1.2, 4.0)),
         "paw_R": ("arm_R", (0.15, 0.9, -5.2)), "paw_L": ("arm_L", (-0.15, 0.9, -5.2)), "top": ("head", (0, 0.5, 3.0))}
BEAST_POSES = {
    "rest": dict(arm_L=(8, 6, 0), arm_R=(8, -6, 0), head=(-8, 0, 0), jaw=(-10, 0, 0), lean=4),
    "idle": dict(arm_L=(25, 14, 0), arm_R=(25, -14, 0), head=(-18, 0, 0), jaw=(-28, 0, 0), lean=8),
    "roar": dict(arm_L=(45, 72, 0), arm_R=(45, -72, 0), head=(28, 0, 0), jaw=(-55, 0, 0), lean=-8),
    "glare": dict(arm_L=(55, 40, 0), arm_R=(55, -40, 0), head=(-28, 0, 0), jaw=(-50, 0, 0), lean=14),
    "reach_r": dict(arm_L=(25, 18, 0), arm_R=(80, -6, 0), head=(-28, 0, 0), jaw=(-40, 0, 0), lean=22),
    "hold_r": dict(arm_L=(35, 30, 0), arm_R=(100, -14, 0), head=(-6, 0, 0), jaw=(-35, 0, 0), lean=6),
    "swat_wind": dict(arm_L=(30, 20, 0), arm_R=(50, -100, 0), head=(-22, 0, 0), jaw=(-45, 0, 0), lean=10),
    "swat": dict(arm_L=(30, 20, 0), arm_R=(70, 25, 0), head=(-22, 0, 0), jaw=(-45, 0, 0), lean=16),
    "hurt": dict(arm_L=(-25, 45, 0), arm_R=(-25, -45, 0), head=(35, 0, 0), jaw=(-60, 0, 0), lean=-22),
    "drop_r": dict(arm_L=(-10, 40, 0), arm_R=(60, -55, 0), head=(30, 0, 0), jaw=(-55, 0, 0), lean=-15),
    "scoop": dict(arm_L=(20, 15, 0), arm_R=(35, 25, 0), head=(-30, 0, 0), jaw=(-45, 0, 0), lean=30),
    "flail": dict(arm_L=(150, 30, 0), arm_R=(150, -30, 0), head=(20, 0, 0), jaw=(-60, 0, 0), lean=-5),
}
JOINTS = ("arm_L", "arm_R", "leg_L", "leg_R", "head", "jaw")
LEG_A = 22.0          # walk: leg swing amplitude (deg)
STRIDE = 2.3          # studs per step at scale 1


def _ease(u, kind="smooth"):
    u = max(0.0, min(1.0, u))
    if kind == "lin":
        return u
    if kind == "in":
        return u * u * u
    if kind == "out":
        return 1 - (1 - u) ** 3
    return u * u * (3 - 2 * u)


def _rot(e, v):
    """Blender Euler XYZ (degrees) applied to v: R = Rz * Ry * Rx."""
    a, b, c = (math.radians(x) for x in e)
    x, y, z = v
    y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
    x, z = x * math.cos(b) + z * math.sin(b), -x * math.sin(b) + z * math.cos(b)
    x, y = x * math.cos(c) - y * math.sin(c), x * math.sin(c) + y * math.cos(c)
    return (x, y, z)


def _pose(spec):
    if isinstance(spec, str):
        return dict(BEAST_POSES[spec])
    out = dict(BEAST_POSES["rest"])
    out.update({k: (tuple(v) if isinstance(v, list) else v) for k, v in spec.items()})
    return out


class Beast:
    def __init__(self, spec, at, dur):
        self.spec, self.dur = spec, dur
        self.id = spec["id"]
        self.x0, self.y0, self.yaw0 = (spec.get("at") or [0, 0, 0])[:3]
        self.scale = spec.get("scale", 1.0)
        self.show = at(spec["show"]) if "show" in spec else 0.0
        self.hide = at(spec["hide"]) if "hide" in spec else None
        st = spec.get("step", 0.8)
        self.step = st
        speed = STRIDE * self.scale / st
        self.legs = []                       # (t0, t1, x0, y0, x1, y1)
        cx, cy, ct = self.x0, self.y0, 0.0
        for w in spec.get("walk", []):
            t, x1, y1 = at(w[0]), w[1], w[2]
            ts = max(t, ct)
            d = math.hypot(x1 - cx, y1 - cy)
            n = max(1, round(d / (STRIDE * self.scale)))        # whole steps: feet land on the last one
            self.legs.append((ts, ts + n * st, cx, cy, x1, y1))
            cx, cy, ct = x1, y1, ts + n * st
        self.turn = spec.get("turn", False)
        self.poses = []
        for p in spec.get("poses", [["0", "idle"]]):
            self.poses.append((at(p[0]) if p[0] != "0" else 0.0, _pose(p[1]), p[2] if len(p) > 2 else 0.3))
        self.poses.sort(key=lambda k: k[0])
        self.moves = []
        last = {}
        for m in spec.get("move", []):
            k = dict(last)
            k.update({q: v for q, v in m.items() if q != "t"})
            k["t"] = at(m["t"])
            self.moves.append(k)
            last = {q: v for q, v in k.items() if q not in ("t", "ease")}
        self.sk = [(at(w), v) for w, v in spec.get("scale_keys", [])]
        self.footfalls = []
        for (a, b, *_r) in self.legs:
            k = 0
            while a + (k + 0.5) * st <= b + 1e-6:
                self.footfalls.append((a + (k + 0.5) * st, "L" if k % 2 == 0 else "R"))
                k += 1

    # ---- root
    def _walk(self, t):
        x, y, yaw = self.x0, self.y0, self.yaw0
        phase, moving = 0.0, False
        for (a, b, x0, y0, x1, y1) in self.legs:
            if t >= b:
                x, y = x1, y1
                if self.turn:
                    yaw = math.degrees(math.atan2(-(x1 - x0), (y1 - y0)))
            elif t >= a:
                u = (t - a) / max(1e-6, b - a)
                x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
                if self.turn:
                    yaw = math.degrees(math.atan2(-(x1 - x0), (y1 - y0)))
                phase, moving = (t - a) / self.step * math.pi, True
                break
        return x, y, yaw, phase, moving

    def root(self, t):
        """(x, y, z, yaw, pitch deg, scale) at t."""
        x, y, yaw, phase, moving = self._walk(t)
        lean = self.pose_at(t).get("lean", 0.0)
        z = -0.06 * self.scale * abs(math.sin(phase)) if moving else 0.0
        if self.moves and t >= self.moves[0]["t"]:
            ks = self.moves
            if t >= ks[-1]["t"]:
                k = ks[-1]
                x, y, z = k.get("x", x), k.get("y", y), k.get("z", z)
                yaw, lean = k.get("yaw", yaw), k.get("lean", lean)
            else:
                for ka, kb in zip(ks, ks[1:]):
                    if ka["t"] <= t <= kb["t"]:
                        u = _ease((t - ka["t"]) / max(1e-6, kb["t"] - ka["t"]), kb.get("ease", "smooth"))
                        cur = dict(x=x, y=y, z=z, yaw=yaw, lean=lean)
                        v = {q: ka.get(q, cur[q]) + (kb.get(q, ka.get(q, cur[q])) - ka.get(q, cur[q])) * u
                             for q in cur}
                        x, y, z, yaw, lean = v["x"], v["y"], v["z"], v["yaw"], v["lean"]
                        break
        s = self.scale * self._scale_mult(t)
        return x, y, z, yaw, -lean, s

    def _scale_mult(self, t):
        ks = self.sk
        if not ks:
            return 1.0
        if t <= ks[0][0]:
            return ks[0][1]
        for (ta, va), (tb, vb) in zip(ks, ks[1:]):
            if ta <= t <= tb:
                return va + (vb - va) * _ease((t - ta) / max(1e-6, tb - ta), "in" if vb < va else "smooth")
        return ks[-1][1]

    # ---- limbs
    def pose_at(self, t):
        cur = dict(BEAST_POSES["rest"])
        for k, (tk, p, bl) in enumerate(self.poses):
            if t < tk:
                break
            u = _ease((t - tk) / max(1e-6, bl))
            frm = dict(cur)
            cur = {}
            for j in set(frm) | set(p):
                a_, b_ = frm.get(j, (0, 0, 0) if j != "lean" else 0.0), p.get(j, frm.get(j))
                if j == "lean":
                    cur[j] = a_ + (b_ - a_) * u
                else:
                    cur[j] = tuple(a_[q] + (b_[q] - a_[q]) * u for q in range(3))
            if u < 1.0:
                # the next key starts from wherever this blend is when it begins: continue evaluating
                nxt = self.poses[k + 1][0] if k + 1 < len(self.poses) else 1e9
                if t < nxt:
                    break
        return cur

    def joints(self, t):
        p = self.pose_at(t)
        out = {j: list(p.get(j, (0, 0, 0))) for j in JOINTS}
        _x, _y, _yaw, phase, moving = self._walk(t)
        if moving and not (self.moves and t >= self.moves[0]["t"]):
            s = math.sin(phase)
            out["leg_L"][0] += LEG_A * s
            out["leg_R"][0] -= LEG_A * s
            out["arm_L"][0] -= 0.5 * LEG_A * s
            out["arm_R"][0] += 0.5 * LEG_A * s
        br = math.sin(t * 2 * math.pi / 2.4)               # breathing / snarling
        out["head"][0] += 2.5 * br
        out["jaw"][0] -= 5 * (0.5 + 0.5 * math.sin(t * 2 * math.pi / 1.3))
        out["arm_L"][1] += 2 * br
        out["arm_R"][1] -= 2 * br
        return {j: tuple(round(v, 3) for v in e) for j, e in out.items()}

    def point(self, t, part):
        """World position of a beast part at t (face, chest, belly, paw_R, paw_L, top)."""
        joint, loc = PARTS[part]
        x, y, z, yaw, pitch, s = self.root(t)
        if joint:
            e = self.joints(t)[joint]
            p = _rot(e, loc)
            pv = PIV[joint]
            p = (pv[0] + p[0], pv[1] + p[1], pv[2] + p[2])
        else:
            p = loc
        p = _rot((pitch, 0, yaw), p)
        return (x + s * p[0], y + s * p[1], z + s * p[2])

    def visible(self, t):
        return t >= self.show and (self.hide is None or t < self.hide)


def beasts_of(b, at, dur):
    return {sp["id"]: Beast(sp, at, dur) for sp in b.get("beasts", [])}


def resolve(target, beasts, t):
    if isinstance(target, str) and ":" in target:
        bid, part = target.split(":", 1)
        return beasts[bid].point(t, part)
    return tuple((list(target) + [0, 0, 0])[:3])


def add_beasts(S, beasts, quakes):
    dur = S.duration
    for bz in beasts.values():
        n = int(dur * 12) + 2
        path, rig = [], []
        for i in range(n):
            t = min(dur, i * K)
            x, y, z, yaw, pitch, s = bz.root(t)
            path.append((round(t, 4), x, y, yaw, z, pitch, s))
            rig.append((round(t, 4), bz.joints(t)))
        vis = [[0.0, bz.visible(0.0)]]
        if bz.show > 0:
            vis.append([bz.show, True])
        if bz.hide is not None:
            vis.append([bz.hide, False])
        S.props.append(dict(kind="turkey", style=bz.spec.get("style", "beast"), pos=(bz.x0, bz.y0, 0.0), yaw=bz.yaw0, scale=bz.scale,
                            path=path, rig=rig, vis=vis, no_hide=True, name="monster"))
        if bz.spec.get("stomp", True):
            for t, side in bz.footfalls:
                if t > dur - 0.05 or not bz.visible(t):
                    continue
                x, y, z, yaw, _p, s = bz.root(t)
                off = _rot((0, 0, yaw), ((-1.05 if side == "L" else 1.05) * s, 0.4 * s, 0))
                S.effect(t, "sfx", name="stomp", gain=0.95)
                S.effect(t, "dust", pos=(x + off[0], y + off[1], 0.0), n=12, size=0.45 * s, spread=1.6 * s,
                         dur=0.9)
                quakes.append((t, t + 0.3, bz.spec.get("quake", 0.035)))
        g = bz.spec.get("grab")
        if g:
            pass                                     # actors are moved in grab_actor (needs the actor list)


def grab_actor(S, bz, a, at, g):
    """Keep actor a in the beast's paw from g["at"] to g["until"] (then fall to the ground)."""
    dur = S.duration
    side = g.get("side", "R")
    t0 = at(g["at"])
    t1 = at(g["until"]) if "until" in g else dur + 1
    px, py, _pz = bz.point(t0, "paw_" + side)
    a.ch["root.x"].default, a.ch["root.y"].default = px, py
    a.nospring("root", 0.0, dur + 1)
    t = t0
    while t <= min(dur, t1) + 1e-6:
        x, y, z = bz.point(t, "paw_" + side)
        a.key(t, {"root.x": x, "root.y": y, "root.z": max(0.0, z - 3.0)}, "linear")
        t += K
    if t1 < dur:
        x, y, z = bz.point(t1, "paw_" + side)
        fall = max(0.4, math.sqrt(max(0.0, 2 * (z - 3.0) / 196.0)))
        a.key(t1 + fall, {"root.x": x, "root.y": y + 2.0, "root.z": 0.0}, "in")
    A.pose(a, t0, {"arms.swing": (165, 165), "arms.raise": (-20, -20), "legs.swing": (12, -18)},
           face=g.get("face", "scream"))
    S.effect(t0, "sfx", name="scream", gain=0.8)


# ---------------------------------------------------------------- glow props (beam / orb / ring)

def add_glow(S, g, at):
    """{"shape": "beam", "from": [x,y,z], "to": [x,y,z], "r": 1.5, "color": "#ffd84a", "show": t, "hide": t,
        "grow": 0.12}  |  {"shape": "orb", "pos": [..], "r": 1.0, "keys": [[t, scale], ...]}
     |  {"shape": "ring", "pos": [..], "normal": [0, 0, 1], "keys": [[t, radius], ...], "r": 0.25}"""
    d = dict(g)
    d["kind"] = "glow"
    show = at(g.get("show", 0.0)) if not isinstance(g.get("show", 0.0), float) else g.get("show", 0.0)
    d["show"] = show
    vis = [[0.0, show <= 0.0]] + ([[show, True]] if show > 0 else [])
    if g.get("hide") is not None:
        hide = at(g["hide"]) if not isinstance(g["hide"], float) else g["hide"]
        vis.append([hide, False])
    d["vis"] = vis
    if "keys" in g:
        d["keys"] = [[at(k[0]) if not isinstance(k[0], float) else k[0]] + list(k[1:]) for k in g["keys"]]
    S.props.append(d)


# ---------------------------------------------------------------- hero verbs

def _hands(a, t, fwd=1.6, up=3.6):
    yw = math.radians(a.value("root.yaw", t))
    return (a.value("root.x", t) - math.sin(yw) * fwd, a.value("root.y", t) + math.cos(yw) * fwd,
            a.value("root.z", t) + up)


def _face_to(a, t, p):
    x, y = a.value("root.x", t), a.value("root.y", t)
    yaw = math.degrees(math.atan2(-(p[0] - x), (p[1] - y)))
    cur = a.value("root.yaw", t)
    while yaw - cur > 180:
        yaw -= 360
    while yaw - cur < -180:
        yaw += 360
    a.key(t, {"root.yaw": yaw})
    return yaw


def _bob_layer(a):
    if getattr(a, "_bob_on", False):
        return
    a._bob_on = True

    @a.layer
    def fn(actor, t):
        z = actor.value("root.z", t)
        if z < 1.0 or getattr(actor, "no_bob", None) and any(t0 <= t <= t1 for t0, t1 in actor.no_bob):
            return {}
        return {"root.z": 0.22 * math.sin(t * 2 * math.pi * 1.2)}


def _aura_key(a, t, v, dur):
    a.fx = getattr(a, "fx", None) or {}
    ks = a.fx.setdefault("aura", [[0.0, 0.0]])
    cur = ks[-1][1]
    for k in ks:
        if k[0] <= t:
            cur = k[1]
    ks.append([round(t, 4), cur])
    ks.append([round(t + dur, 4), v])
    ks.sort()


def handle(verb, d, a, t, S, actors, beasts, at, reactions):
    """Returns True when the verb was one of ours."""
    dur = S.duration
    if verb == "float":
        h, fd = d.get("h", 10.0), d.get("dur", 0.8)
        a.nospring("root.z", 0.0, dur + 1)
        a.key(t, {"root.z": a.value("root.z", t)})
        a.key(t + fd, {"root.z": h}, "out")
        _bob_layer(a)
        A.pose(a, t, {"arms.swing": (12, 12), "arms.raise": (30, 30), "legs.swing": (8, -6), "head.nod": -8},
               face=d.get("face"))
        S.effect(t, "sfx", name=d.get("sfx", "whoosh"), gain=0.6)
        return True
    if verb == "aura":
        v = d.get("v", 1.0)
        _aura_key(a, t, v, d.get("dur", 0.35))
        if d.get("big", v > 0):
            p = (a.value("root.x", t), a.value("root.y", t), a.value("root.z", t) + 3.0)
            S.effect(t, "flash", color="#ffd84a", half=3.0, peak=d.get("flash", 0.75), frames=8)
            S.effect(t, "sfx", name="powerup", gain=1.0)
            S.effect(t, "sparkle", pos=p, n=8, area=3.0)
            add_glow(S, {"shape": "ring", "pos": [p[0], p[1], 0.3], "normal": [0, 0, 1], "r": 0.3,
                         "color": "#ffd84a", "show": t, "hide": t + 0.6,
                         "keys": [[t, 1.0], [t + 0.6, 24.0]]}, at)
        return True
    if verb == "ssj":
        a.fx = getattr(a, "fx", None) or {}
        a.fx["hair_gold"] = round(t, 4)
        return True
    if verb == "dash":
        fd = d.get("dur", 0.3)
        p = resolve(d["to"], beasts, t + fd)
        off = d.get("stop", 0.0)
        sx, sy, sz = a.value("root.x", t), a.value("root.y", t), a.value("root.z", t)
        dx, dy, dz = p[0] - sx, p[1] - sy, p[2] - 3.0 - sz
        L = math.sqrt(dx * dx + dy * dy + dz * dz) or 1.0
        ex, ey, ez = p[0] - dx / L * off, p[1] - dy / L * off, p[2] - 3.0 - dz / L * off
        a.nospring("root", t - 0.01, t + fd + 0.05)
        a.nospring("root.z", 0.0, dur + 1)
        a.key(t, {"root.x": sx, "root.y": sy, "root.z": sz})
        _face_to(a, t, p)
        a.key(t + fd, {"root.x": ex, "root.y": ey, "root.z": max(0.0, ez)}, d.get("ease", "in"))
        a.no_bob = getattr(a, "no_bob", []) + [(t, t + fd)]
        pitch = max(-60, min(80, math.degrees(math.atan2(math.hypot(dx, dy), -dz)) - 90 + 60))
        A.pose(a, t, {"rarm.swing": 172, "rarm.raise": -6, "larm.swing": 15, "larm.raise": 10,
                      "torso.pitch": pitch, "legs.swing": (-12, -22), "head.nod": -25}, face=d.get("face", "furious"))
        _bob_layer(a)
        S.effect(t, "sfx", name=d.get("sfx", "sonic"), gain=0.9)
        if d.get("boom", True):
            q = (sx, sy, sz + 3.0)
            add_glow(S, {"shape": "ring", "pos": list(q), "normal": [dx / L, dy / L, dz / L], "r": 0.35,
                         "color": "#fff6d0", "show": t + 0.04, "hide": t + 0.45,
                         "keys": [[t + 0.04, 2.0], [t + 0.45, 14.0]]}, at)
        return True
    if verb in ("punch", "flurry"):
        n = 1 if verb == "punch" else d.get("n", 10)
        fd = 0.0 if verb == "punch" else d.get("dur", 1.0)
        rng = random.Random(int(t * 1000))
        side0 = d.get("side", "r")
        for k in range(n):
            tk = t + (fd * k / max(1, n - 1) if n > 1 else 0.0)
            arm, other = (side0, "l" if side0 == "r" else "r") if k % 2 == 0 else (
                "l" if side0 == "r" else "r", side0)
            tgt = resolve(d["target"], beasts, tk)
            if k == 0:
                _face_to(a, tk - 0.06, tgt)
            A.pose(a, tk - 0.07, {other + "arm.swing": 55, other + "arm.raise": 8, arm + "arm.swing": 35,
                                  "torso.twist": 18 if arm == "r" else -18, "torso.pitch": 10},
                   face=d.get("face", "furious"))
            A.pose(a, tk, {arm + "arm.swing": 95, arm + "arm.raise": -4, arm + "arm.twist": 0,
                           other + "arm.swing": 45, "torso.twist": -22 if arm == "r" else 22, "torso.pitch": 14})
            r = d.get("radius", 10.0 if d.get("big", verb == "punch") else 5.0)
            j = d.get("spread", 0.0 if verb == "punch" else r * 0.8)
            p = (tgt[0] + rng.uniform(-j, j), tgt[1] + rng.uniform(-0.3, 0.3) * j, tgt[2] + rng.uniform(-j, j))
            S.effect(tk, "impact", pos=p, radius=r, n=9 if verb == "punch" else 7, style="burst", frames=3)
            S.effect(tk, "sfx", name="punch_epic" if (verb == "punch" or k in (0, n - 1)) else "punch",
                     gain=1.0 if verb == "punch" else 0.75)
            if verb == "punch" or k % 3 == 0:
                S.effect(tk, "flash", color="#fff2c0", half=1.5, peak=0.5 if verb == "punch" else 0.25, frames=4)
        if verb == "flurry":
            S.effect(t, "sfx", name="flurry", gain=0.9)
        A.pose(a, t + fd + 0.3, {"arms.swing": (60, 60), "arms.raise": (12, 12), "arms.twist": (30, 30),
                                 "torso.pitch": 6})
        reactions.append((t, a))
        return True
    if verb == "beam":
        t_end = at(d["until"]) if "until" in d else min(dur, t + 1.5)
        ch = d.get("charge", 0.35)
        tgt = resolve(d["to"], beasts, t)
        _face_to(a, t - ch - 0.05, tgt)
        A.pose(a, t - ch, {"arms.swing": (40, 40), "arms.raise": (-30, -30), "arms.twist": (-60, -60),
                           "torso.twist": 25, "torso.pitch": -6}, face="furious")       # cupped at the hip
        A.pose(a, t, {"arms.swing": (92, 92), "arms.raise": (-12, -12), "arms.twist": (0, 0), "torso.twist": 0,
                      "torso.pitch": 10}, face="scream")
        hp = _hands(a, t, 2.0, 3.4)
        add_glow(S, {"shape": "orb", "pos": list(_hands(a, t - ch, 1.0, 2.6)), "r": 1.0, "color": "#fff2b0",
                     "show": t - ch, "hide": t + 0.1, "keys": [[t - ch, 0.2], [t, 1.6]]}, at)
        add_glow(S, {"shape": "orb", "pos": list(hp), "r": 1.6, "color": "#fff6d0", "show": t, "hide": t_end,
                     "keys": [[t, 1.6], [t + 0.2, 1.2], [t_end, 1.3]]}, at)
        add_glow(S, {"shape": "beam", "from": list(hp), "to": list(resolve(d["to"], beasts, t + 0.15)),
                     "r": d.get("r", 2.2), "color": "#ffd84a", "show": t, "hide": t_end, "grow": 0.15}, at)
        S.effect(t - ch, "sfx", name="charge", gain=0.8)
        S.effect(t, "sfx", name="beam", gain=1.0)
        S.effect(t, "flash", color="#fff2c0", half=3.0, peak=0.7, frames=8)
        reactions.append((t, a))
        return True
    if verb == "launch":
        fd, h = d.get("dur", 1.0), d.get("h", 20.0)
        x0, y0, z0 = a.value("root.x", t), a.value("root.y", t), a.value("root.z", t)
        x1, y1 = d["to"][0], d["to"][1]
        z1 = d["to"][2] if len(d["to"]) > 2 else 0.0
        a.nospring("root", t - 0.01, t + fd + 0.1)
        a.nospring("torso", t, t + fd)
        spin = d.get("spin", 2)
        k = 0
        while k * K <= fd + 1e-6:
            u = k * K / fd
            z = z0 + (z1 - z0) * u + 4 * h * u * (1 - u)
            a.key(t + k * K, {"root.x": x0 + (x1 - x0) * u, "root.y": y0 + (y1 - y0) * u, "root.z": z,
                              "torso.pitch": -360 * spin * u}, "linear")
            k += 1
        A.pose(a, t, {"arms.swing": (150, 160), "arms.raise": (-30, -40), "legs.swing": (20, -25)},
               face=d.get("face", "scream"))
        S.effect(t, "sfx", name=d.get("sfx", "scream"), gain=0.7)
        S.effect(t, "impact", pos=(x0, y0, z0 + 3.0), radius=4.0, n=9, style="burst", frames=3)
        if d.get("gone"):
            a.show(t + fd, False)
        reactions.append((t, a))
        return True
    if verb == "bow":
        deg = d.get("deg", 45)
        A.pose(a, t, {"torso.pitch": deg, "head.nod": 18, "arms.swing": (6, 6), "arms.raise": (4, 4)},
               face=d.get("face", "sad"))
        return True
    return False


def setup_beat(b, S, actors):
    """Beat-level keys that must exist before the verbs: air, powers, statues. Returns the frozen actor names."""
    import sit as SI
    dur = S.duration
    for name, h in (b.get("air") or {}).items():
        a = actors[name]
        a.ch["root.z"].default = float(h)
        a.nospring("root.z", 0.0, dur + 1)
        _bob_layer(a)
        A.pose(a, 0.0, {"arms.swing": (12, 12), "arms.raise": (30, 30), "legs.swing": (8, -6)})
    for name, pw in (b.get("powers") or {}).items():
        a = actors[name]
        a.fx = getattr(a, "fx", None) or {}
        if pw.get("aura"):
            a.fx["aura"] = [[0.0, float(pw["aura"])]]
        if pw.get("hair"):
            a.fx["hair_gold"] = 0.0
    frozen = set()
    for name, st in (b.get("statues") or {}).items():
        a = actors[name]
        a.fx = getattr(a, "fx", None) or {}
        if st.get("statue"):
            a.fx["statue"] = st["statue"]
        sc = st.get("scale", 1.0)
        if sc != 1.0:
            a.fx["scale"] = sc
        base = st.get("base", 0.0)
        if base:
            a.ch["root.z"].default = base
            x, y = a.value("root.x", 0), a.value("root.y", 0)
            S.props.append(dict(kind="box", pos=(x, y, 0.0), size=(3.2 * sc + 1.0, 2.4 * sc + 1.0, base),
                                color=st.get("base_color", "#8b8a84"), yaw=a.value("root.yaw", 0),
                                name="pedestal", said=False, bevel=0.15))
        if st.get("pose"):                           # frozen solid: hard keys, no springs
            a.nospring(["root", "torso", "head", "larm", "rarm", "lleg", "rleg"], -1.0, dur + 1)
            a.key(0.0, A._full(st["pose"]))
            if st.get("face"):
                a.face(0.0, st["face"])
        frozen.add(name)
    return frozen
